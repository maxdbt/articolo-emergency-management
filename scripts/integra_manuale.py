# -*- coding: utf-8 -*-
"""Integra nel manifest i documenti recuperati A MANO da una persona.

Perche' esiste. Ventuno capoluoghi su 109 hanno un `robots_blocco` e di undici
la nota documenta un'esclusione NOMINALE di agenti Claude: su quegli host il
nostro protocollo non va, e non ci va per scelta. Una persona che apre un sito
pubblico col proprio browser non e' un crawler: il recupero manuale e' la via
legittima, e questo script la registra.

⚠️ **Il recupero manuale NON cancella il fatto che il protocollo si e'
fermato.** La ricerca misura anche quanto i piani sono raggiungibili in modo
automatico: confondere un documento preso a mano con uno raggiunto dallo
scarico falserebbe proprio quella misura. Percio' ogni riga porta
`ricetta = recupero_manuale`, `url_scaricato` resta VUOTO, e
`ostacoli_tecnici` nel record **non si tocca**: `robots_blocco` resta vero.

Tre generi, e il terzo e' nuovo:
  `piano`     -> piani/<Comune>/      il documento di piano e i suoi allegati
  `materiale` -> materiali/<Comune>/  opuscoli, vademecum, campagne, pieghevoli
  `atto`      -> atti/<Comune>/       delibere e determine
⚠️ `atto` e' aggiunto il 25/10/2026. Finora gli atti finivano sotto `piano`
perche' arrivavano come allegati, ma le delibere recuperate a mano sono la
fonte che documenta il PROCESSO -- chi ha partecipato alla redazione, cioe' la
variabile dipendente della Fase 1 -- e metterle nel corpus dei piani le
renderebbe invisibili proprio dove contano. Sessanta comuni su 109 hanno
`delibera_stato != letta`: ogni delibera recuperata puo' spostare uno zero da
«osservato» a «documentato».

Si esegue in due tempi, di proposito:
    python -I scripts/integra_manuale.py              # scrive la PROPOSTA
    python -I scripts/integra_manuale.py --esegui     # copia e scrive il manifest

La proposta va in `log/integra_manuale_proposta.csv` e va GUARDATA: la
classificazione per nome di file e' un'euristica, e in questo progetto
un'euristica applicata senza guardare ha gia' prodotto piu' di un difetto.
"""
import csv
import collections
import glob
import hashlib
import io
import json
import os
import re
import shutil
import sys
import time
import unicodedata

SORGENTE = 'recupero_manuale'
MANIFEST = os.path.join('piani', '_manifest.csv')
PROPOSTA = os.path.join('log', 'integra_manuale_proposta.csv')
COLONNE = ['id_comune', 'comune', 'genere', 'file', 'titolo', 'url',
           'url_scaricato', 'ricetta', 'bytes', 'sha256', 'formato',
           'estensione', 'esito', 'data_download']
DESTINAZIONE = {'piano': 'piani', 'materiale': 'materiali', 'atto': 'atti'}

# Euristiche di classificazione. Ordine: la prima che corrisponde vince.
# ⚠️ Sono indizi, non verdetti: la proposta si guarda.
REGOLE = [
    # ⚠️ `deter` da solo non prendeva «Determinazione_Dirigenziale», perche' la
    # regola chiedeva una cifra subito dopo il prefisso. Trovato guardando la
    # proposta: e' il motivo per cui questo script si esegue in due tempi.
    ('atto', r'(^|[^a-z])(del|dcc|dgc|dgr|decreto|ordinanza)[-_ .]?\d|'
             r'delibera|deliberazion|determinazion|determina[-_ ]?dirig|'
             r'testo[-_ ]?atto|_atto\b|atto[-_ ]?consiliare'),
    ('materiale', r'vademecum|opuscol|pieghevol|volantin|brochure|depliant|'
                  r'locandin|campagna|norme[-_ ]?di[-_ ]?comportamento|'
                  r'cosa[-_ ]?fare|consigli|io[-_ ]?non[-_ ]?rischio|'
                  r'manuale[-_ ]?utente|presentazione|infografic|poster|'
                  r'per[-_ ]?famiglie|per[-_ ]?bambini|scuol|didattic'),
    ('cartografia', r'\btav(ola|\.|_|\d)|carta[-_ ]?(di|del|della)|'
                    r'cartografi|planimetri|microzonaz|\bmzs\b|pericolosit|'
                    r'\bshp\b|\bdwg\b|\bkmz\b'),
]


def chiave(n):
    n = unicodedata.normalize('NFD', str(n))
    n = ''.join(c for c in n if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]', '', n.lower())


def camel(s, lung=46):
    """Il titolo normalizzato come lo scrive scarica.py: parole attaccate con
    l'iniziale maiuscola, senza accenti ne' punteggiatura."""
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    pezzi = re.split(r'[^0-9A-Za-z]+', s)
    fuori = ''.join(p[:1].upper() + p[1:] for p in pezzi if p)
    return fuori[:lung] or 'Documento'


def classifica(nome):
    n = nome.lower()
    for genere, pat in REGOLE:
        if re.search(pat, n):
            return genere
    return 'piano'


def formato_di(ext):
    return {'.pdf': 'pdf_testo', '.html': 'html', '.htm': 'html',
            '.docx': 'ooxml', '.doc': 'doc_legacy', '.xlsx': 'ooxml',
            '.zip': 'archivio', '.p7m': 'p7m_firmato',
            '.jpg': 'immagine', '.jpeg': 'immagine', '.png': 'immagine',
            '.ppsx': 'ooxml', '.pptx': 'ooxml'}.get(ext, 'ignoto')


def sha(percorso):
    h = hashlib.sha256()
    with io.open(percorso, 'rb') as fh:
        for blocco in iter(lambda: fh.read(1 << 20), b''):
            h.update(blocco)
    return h.hexdigest()


def carica_record():
    fuori = {}
    for p in sorted(glob.glob(os.path.join('raccolta', '*.json'))):
        try:
            d = json.load(io.open(p, encoding='utf-8'))
        except Exception:
            continue
        fuori[chiave(d.get('comune'))] = d
    return fuori


def carica_manifest():
    righe, hash_noti = [], {}
    if os.path.isfile(MANIFEST):
        with io.open(MANIFEST, encoding='utf-8-sig') as fh:
            for r in csv.DictReader(fh, delimiter=';'):
                righe.append(r)
                if r.get('sha256'):
                    hash_noti[r['sha256']] = r.get('file')
    return righe, hash_noti


# ⚠️ Cartelle di `recupero_manuale/` che NON si integrano come piano comunale,
# con la ragione accanto. Il §2.2 del codebook esclude i documenti di altri
# enti, e il classificatore per nome di file non puo' vederlo: i 17 PDF di
# Milano si chiamano `Volume1-Capitolo1.pdf` e hanno in testa a ogni pagina
# «Citta' metropolitana di Milano».
#
# Il caso ricorda perche' serve una lista dichiarata e non un controllo
# automatico: due documenti di altri enti sono gia' ENTRATI nel manifest come
# piani comunali il 24/10 -- il Piano Provinciale della Provincia di Chieti e
# il documento speditivo della Prefettura di Campobasso -- e nessuno strumento
# se ne e' accorto. Qui la ragione si scrive, cosi' il prossimo che integra
# sa che e' una decisione e non una dimenticanza.
ALTRI_ENTI = {
    'Milano': 'piano della CITTA\' METROPOLITANA di Milano (v2.00, nov. 2025), '
              'non del Comune: §2.2. Il piano comunale resta da trovare.',
}


def main(argv):
    esegui = '--esegui' in argv
    escludi = dict(ALTRI_ENTI)
    for a in argv:
        if a.startswith('--escludi='):
            for n in a.split('=', 1)[1].split(','):
                if n.strip():
                    escludi.setdefault(n.strip(), 'escluso da riga di comando')
    if not os.path.isdir(SORGENTE):
        print('cartella %s assente' % SORGENTE)
        return 2
    record = carica_record()
    righe_man, hash_noti = carica_manifest()
    nuove, salti = [], []
    contatori = collections.Counter()

    for comune_dir in sorted(os.listdir(SORGENTE)):
        d = os.path.join(SORGENTE, comune_dir)
        if not os.path.isdir(d):
            continue
        if comune_dir in escludi:
            salti.append((comune_dir, '-',
                          'ESCLUSO: %s' % escludi[comune_dir]))
            contatori['altro_ente'] += 1
            continue
        rec = record.get(chiave(comune_dir))
        if rec is None:
            salti.append((comune_dir, '-', 'comune non in raccolta/'))
            continue
        anno = str(rec.get('piano_anno') or 's.d.').replace('.', '')
        cid = str(rec.get('id_comune', '')).zfill(6)
        file = []
        for radice, _, nomi in os.walk(d):
            for x in sorted(nomi):
                file.append(os.path.join(radice, x))
        if not file:
            salti.append((comune_dir, '-', 'cartella vuota'))
            continue
        n_per_genere = collections.Counter()
        for src in file:
            base = os.path.basename(src)
            ext = os.path.splitext(base)[1].lower()
            genere = classifica(base)
            if genere == 'cartografia':
                salti.append((comune_dir, base,
                              'cartografia: non si acquisisce'))
                contatori['cartografia'] += 1
                continue
            h = sha(src)
            if h in hash_noti:
                salti.append((comune_dir, base,
                              'duplicato di %s' % hash_noti[h]))
                contatori['duplicato'] += 1
                continue
            n_per_genere[genere] += 1
            titolo = os.path.splitext(base)[0]
            nome = '%s_%s_%02d_%s%s' % (
                comune_dir.replace(' ', '-'), anno,
                n_per_genere[genere], camel(titolo), ext)
            dest = '%s/%s/%s' % (DESTINAZIONE[genere],
                                 comune_dir.replace(' ', '-'), nome)
            nuove.append({
                'id_comune': cid, 'comune': comune_dir, 'genere': genere,
                'file': dest, 'titolo': titolo,
                'url': rec.get('piano_url') or '',
                'url_scaricato': '',
                'ricetta': 'recupero_manuale',
                'bytes': str(os.path.getsize(src)), 'sha256': h,
                'formato': formato_di(ext), 'estensione': ext,
                'esito': 'pubblicato',
                'data_download': time.strftime(
                    '%Y-%m-%d', time.localtime(os.path.getmtime(src))),
                '_sorgente': src,
            })
            hash_noti[h] = dest
            contatori[genere] += 1

    if not os.path.isdir('log'):
        os.makedirs('log')
    with io.open(PROPOSTA, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=COLONNE + ['_sorgente'],
                           delimiter=';')
        w.writeheader()
        for r in nuove:
            w.writerow(r)

    print('%s' % ('ESECUZIONE' if esegui else 'PROPOSTA (nessun file copiato)'))
    print()
    print('da integrare: %d file' % len(nuove))
    for g in ('piano', 'materiale', 'atto'):
        print('   %-11s %3d' % (g, contatori[g]))
    print('saltati: %d  (cartografie %d, duplicati %d)'
          % (len(salti), contatori['cartografia'], contatori['duplicato']))
    per_comune = collections.Counter(r['comune'] for r in nuove)
    print()
    for c, n in sorted(per_comune.items()):
        generi = collections.Counter(r['genere'] for r in nuove
                                     if r['comune'] == c)
        sys.stdout.buffer.write(
            ('   %-18s %3d  %s\n' % (c, n, dict(generi))
             ).encode('utf-8', 'replace'))
    if salti:
        print()
        print('--- saltati, con la ragione ---')
        for c, b, perche in salti[:40]:
            sys.stdout.buffer.write(('   %-14s %-44s %s\n'
                                     % (c, b[:44], perche)
                                     ).encode('utf-8', 'replace'))
        if len(salti) > 40:
            print('   ... e altri %d' % (len(salti) - 40))
    print()
    sys.stdout.buffer.write(('Proposta scritta in %s\n' % PROPOSTA
                             ).encode('utf-8', 'replace'))

    if not esegui:
        print()
        print('GUARDA la proposta, poi rilancia con --esegui.')
        return 0

    # ---- esecuzione: copia e scrittura del manifest
    copiati = 0
    for r in nuove:
        dest = r['file']
        cartella = os.path.dirname(dest)
        if not os.path.isdir(cartella):
            os.makedirs(cartella)
        if os.path.exists(dest):
            print('   [ESISTE GIA, non sovrascrivo] %s' % dest)
            continue
        shutil.copy2(r['_sorgente'], dest)
        copiati += 1
    nuovo_manifest = righe_man + [
        {k: r[k] for k in COLONNE} for r in nuove]
    with io.open(MANIFEST, 'w', encoding='utf-8-sig', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=COLONNE, delimiter=';')
        w.writeheader()
        for r in nuovo_manifest:
            w.writerow({k: r.get(k, '') for k in COLONNE})
    print()
    print('file copiati: %d' % copiati)
    print('manifest: %d righe -> %d' % (len(righe_man), len(nuovo_manifest)))
    print()
    print('Ora: coerenza.py, poi fase2_autotest.py e fase2_accessibilita.py,')
    print('poi fase2_dossier.py sui comuni toccati.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
