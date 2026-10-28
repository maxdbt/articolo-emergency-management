# -*- coding: utf-8 -*-
"""Decide, PRIMA di codificare, se cio' che abbiamo in `piani/` di un comune e'
davvero il piano. Serve perche' il contrario produce zeri e li attribuisce al
comune, che e' l'errore che R11 esiste per impedire.

⚠️ Caso d'origine: **Lecco**. In `piani/Lecco` ci sono sei file da 11 pagine
totali, e sono gli STESSI URL dei sei file in `materiali/Lecco`: volantini di
norme di comportamento per il cittadino. Codificati come piano avrebbero dato
otto zeri su otto requisiti. Non e' un piano povero: e' un piano che non
abbiamo.

Le quattro bandiere, in ordine di gravita':

 1. `piano_e_materiale`  - gli URL dei file di piano coincidono con quelli dei
    materiali: cio' che abbiamo non e' il piano ma i suoi volantini.
 2. `nessun_testo`       - zero caratteri estraibili su tutti i file: non c'e'
    niente da leggere (gusci, scansioni non OCRizzate).
 3. `troppo_corto`       - meno di 40 pagine con testo E meno di 60.000
    caratteri: soglia prudenziale, non una condanna. Un piano comunale sotto
    quella soglia esiste (Pistoia, 31 pagine) ma va GUARDATO prima di
    codificarlo.
 4. `solo_norme`         - tutti i nomi di file contengono soltanto parole da
    materiale informativo (norme di comportamento, opuscolo, pieghevole,
    volantino, brochure, vademecum): indizio della sindrome di Lecco anche
    quando gli URL non coincidono.

Lo script NON decide da solo l'esclusione: stampa le bandiere e lascia il
giudizio a chi codifica, perche' una soglia che esclude in silenzio e' lo
stesso difetto di `superati.py` (voce 36) in un'altra forma.

Uso:  python -I scripts/fase2_eleggibilita.py
"""
import collections
import csv
import glob
import io
import json
import os
import re
import sys

MANIFEST = os.path.join('piani', '_manifest.csv')
ACCESS = os.path.join('fase2', 'accessibilita.csv')

NOMI_MATERIALE = ('normedicomportamento', 'normecomportament', 'opuscolo',
                  'pieghevole', 'volantino', 'brochure', 'vademecum',
                  'depliant', 'locandina', 'cosafarein', 'avvisidicomport')

SOGLIA_PAGINE = 40
SOGLIA_CARATTERI = 60000


def num(x, d=0):
    try:
        return int(float(x))
    except Exception:
        return d


def chiave(nome):
    """⚠️ Il manifest nomina le cartelle con il trattino e senza accenti
    ('Ascoli-Piceno', 'Forli', 'Reggio-nell-Emilia'), mentre
    accessibilita.csv usa il nome vero ('Ascoli Piceno', 'Forli'').
    La prima versione di questo script non le riconciliava e dichiarava
    `nessun_testo` su cinque comuni che hanno centinaia di pagine di testo,
    fra cui Ascoli Piceno con 199.813 caratteri. Una bandiera falsa su un
    diagnostico di eleggibilita' e' peggio di nessun diagnostico, perche'
    inviterebbe a mettere nr dove il testo c'e'."""
    import unicodedata
    n = unicodedata.normalize('NFD', nome)
    n = ''.join(c for c in n if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]', '', n.lower())


def carica():
    """url dei file, separati fra piani/ e materiali/, dal manifest corrente"""
    piano, materiale = collections.defaultdict(dict), collections.defaultdict(set)
    if not os.path.isfile(MANIFEST):
        print('manifest assente: %s' % MANIFEST)
        return None, None
    for r in csv.DictReader(io.open(MANIFEST, encoding='utf-8-sig'),
                            delimiter=';'):
        f = (r.get('file') or '').replace('\\', '/')
        u = (r.get('url') or '').strip()
        if r.get('esito') != 'pubblicato' or not f or '/' not in f:
            continue
        parti = f.split('/')
        if len(parti) < 3:
            continue
        dove, comune, nome = parti[0], parti[1], parti[-1]
        if dove == 'piani':
            piano[comune][nome] = u
        elif dove == 'materiali':
            materiale[comune].add(u)
    return piano, materiale


def main():
    piano, materiale = carica()
    if piano is None:
        return 2
    metriche = collections.defaultdict(lambda: [0, 0, 0])
    # ⚠️ Le pagine ILLEGGIBILI si contano a parte, e sono il caso che questo
    # script ha mancato. Un documento mojibake ha pagine e caratteri che il
    # censimento registra, e le tre metriche sopra lo fanno sembrare un piano
    # lungo e leggibile: su un capoluogo erano 94 pagine su 94. Nessuna delle
    # bandiere esistenti lo intercettava, perche' tutte guardano se il testo
    # c'e' e non se e' testo.
    illeggibili = collections.defaultdict(lambda: [0, 0])   # [file, pagine]
    if os.path.isfile(ACCESS):
        for r in csv.DictReader(io.open(ACCESS, encoding='utf-8-sig'),
                                delimiter=';'):
            k = chiave(r['comune'])
            m = metriche[k]
            m[0] += num(r['pagine'])
            m[1] += num(r['caratteri'])
            m[2] += num(r['caratteri_ocr'])
            if (r.get('testo_estraibile') or '') == 'no_mojibake':
                illeggibili[k][0] += 1
                illeggibili[k][1] += num(r['pagine'])

    # ⚠️ E il corpus PARZIALE, l'altro caso mancato. `piano_n_file` dice
    # quanti file di piano il comune ENUMERA; il manifest dice quanti ne
    # abbiamo. Quando il secondo e' molto piu' piccolo del primo, ogni zero su
    # quel comune e' un minimo dichiarato e non un accertamento (§7.5 del
    # codebook di Fase 2), e il dossier non lo dice: mostra con sicurezza i
    # file che ha.
    enumerati = {}
    for p in sorted(glob.glob(os.path.join('raccolta', '*.json'))):
        try:
            with io.open(p, encoding='utf-8') as fh:
                d = json.load(fh)
        except Exception:
            continue
        n = d.get('piano_n_file')
        if isinstance(n, int) and n > 0:
            enumerati[chiave(d.get('comune'))] = n

    righe = []
    for comune in sorted(piano):
        url_piano = piano[comune]
        bandiere = []
        comuni_url = set(url_piano.values()) & materiale.get(comune, set())
        if url_piano and comuni_url and len(comuni_url) >= len(url_piano):
            bandiere.append('piano_e_materiale')
        elif comuni_url:
            bandiere.append('parzialmente_materiale(%d/%d)'
                            % (len(comuni_url), len(url_piano)))
        pag, car, ocr = metriche.get(chiave(comune), [0, 0, 0])
        if car + ocr == 0:
            bandiere.append('nessun_testo')
        elif pag < SOGLIA_PAGINE and (car + ocr) < SOGLIA_CARATTERI:
            bandiere.append('troppo_corto(%dp,%dc)' % (pag, car + ocr))
        nill, pill = illeggibili.get(chiave(comune), [0, 0])
        if nill and pag and pill >= 0.30 * pag:
            bandiere.append('mojibake(%df,%dp su %dp)' % (nill, pill, pag))
        elif nill:
            bandiere.append('mojibake(%df,%dp)' % (nill, pill))
        # ⚠️ Soglia al 25%, e NON al 60% come nella prima versione, dove la
        # bandiera si accendeva su 28 comuni su 94 e quindi non diceva piu'
        # niente. La ragione non e' la taratura: e' che non so che cosa conti
        # il denominatore. `piano_n_file` include le tavole cartografiche, che
        # sono deliberatamente fuori perimetro, e su un comune vale **2357**
        # mentre `piani/_cartografie.csv` gliene attribuisce 171: la
        # differenza non e' spiegata, e sottrarre le cartografie non la
        # chiude. Una bandiera il cui denominatore non e' compreso e' peggio
        # di nessuna bandiera, perche' viene tarata invece che capita. Al 25%
        # resta accesa dove il segnale e' comunque netto, e il confondimento
        # e' dichiarato in coda al rapporto.
        enun = enumerati.get(chiave(comune))
        if enun and len(url_piano) < 0.25 * enun:
            bandiere.append('corpus_molto_parziale(%d/%d file enumerati)'
                            % (len(url_piano), enun))
        chiavi = [re.sub(r'[^a-z]', '', n.lower()) for n in url_piano]
        if chiavi and all(any(k in c for k in NOMI_MATERIALE) for c in chiavi):
            bandiere.append('solo_norme')
        if bandiere:
            righe.append((comune, len(url_piano), pag, car + ocr, bandiere))

    print('Comuni da GUARDARE prima di codificare: %d\n' % len(righe))
    print('%-22s %5s %7s %10s  %s' % ('comune', 'file', 'pagine',
                                      'caratteri', 'bandiere'))
    print('-' * 100)
    ordine = {'piano_e_materiale': 0, 'nessun_testo': 1, 'solo_norme': 2}
    righe.sort(key=lambda r: (min(ordine.get(b.split('(')[0], 9)
                                  for b in r[4]), r[0]))
    for comune, nf, pag, car, bandiere in righe:
        sys.stdout.buffer.write(
            ('%-22s %5d %7d %10d  %s\n'
             % (comune[:22], nf, pag, car, ' + '.join(bandiere))
             ).encode('utf-8', 'replace'))
    coda = ('\n⚠️ `corpus_molto_parziale` confronta i file di piano che '
            'abbiamo con `piano_n_file`,\nche include le tavole '
            'cartografiche: e\' un indizio, non una misura della lacuna.\n'
            'Su un comune il denominatore vale 2357 mentre '
            '`piani/_cartografie.csv` gliene\nattribuisce 171, e la '
            'differenza non e\' spiegata. La soglia e\' al 25% per questo:\n'
            'al 60% la bandiera si accendeva su 28 comuni su 94 e non diceva '
            'piu\' niente.\n'
            '\nNessuna di queste bandiere e\' una condanna. Dicono soltanto '
            'che il comune\nva APERTO prima di codificarlo, perche\' gli zeri '
            'che produrrebbe\npotrebbero essere nostri e non suoi (R11).\n')
    sys.stdout.buffer.write(coda.encode('utf-8', 'replace'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
