"""Che cosa abbiamo in copia locale dei materiali dei comuni con piano post-decreto.

Uso: python -I scripts/materiali_post_decreto.py [--copia]

Genera `materiali/MATERIALI_post_decreto.md` e `.csv`: un elenco per il controllo a
mano del coautore, con il link di ogni artefatto e che cosa ne e' stato della copia.
Il perimetro e' il sottoinsieme piu' informativo della ricerca, i comuni che avevano
le Indicazioni operative a disposizione quando hanno approvato il piano (soglia
22/03/2025, la stessa di `scripts/statistiche.py`).

Le fonti, tutte gia' nel repository:
  raccolta/*.json              la data di approvazione del piano
  pilota/materiali_v034/*.json gli artefatti censiti, con URL e titolo
  pilota/archivio/<C>/_index.csv che cosa e' stato chiesto a un server, quando, e con
                               quale esito e hash: e' la prova dell'acquisizione

Attenzione a non confondere due cose che si chiamano quasi allo stesso modo:
`materiali/` e' l'archivio della FASE 1, indicizzato dalle righe `genere=materiale`
di `piani/_manifest.csv`; le copie degli artefatti del pilota stanno invece in
`pilota/archivio/<Comune>/`. Questo file descrive le seconde e vive nella prima
cartella solo perche' e' li' che il coautore va a cercarlo.
"""

import collections
import csv
import glob
import io
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOGLIA = '2025-03-22'
VIDEO = re.compile(r'youtube\.com|youtu\.be|vimeo\.com', re.I)
USCITA_MD = os.path.join(BASE, 'materiali', 'MATERIALI_post_decreto.md')
USCITA_CSV = os.path.join(BASE, 'materiali', 'MATERIALI_post_decreto.csv')


def leggi(p):
    return json.load(io.open(p, encoding='utf-8'))


def post_decreto():
    """I comuni il cui piano e' stato approvato dopo la pubblicazione in G.U."""
    out = {}
    for p in sorted(glob.glob(os.path.join(BASE, 'raccolta', '*.json'))):
        d = leggi(p)
        data = str(d.get('piano_data_approvazione') or '').strip()
        anno = str(d.get('piano_anno') or '').strip()
        if len(data) == 10 and data[4] == '-':
            if data >= SOGLIA:
                out[d['comune']] = data
        elif anno[:4].isdigit() and int(anno[:4]) > 2025:
            out[d['comune']] = anno + ' (solo anno)'
    return out


def schede():
    """comune -> percorso della sua scheda. Indicizzata sul CAMPO `comune`, non sul
    nome del file: su disco i nomi sono traslitterati (`Forl_.json`, `La_Spezia.json`)
    e costruire il percorso dal nome del comune produce zeri falsi. E' successo, qui."""
    out = {}
    for p in sorted(glob.glob(os.path.join(BASE, 'pilota', 'materiali_v034', '*.json'))):
        out[leggi(p)['comune']] = p
    return out


def cartella(comune):
    """La cartella del comune nell'archivio, con il nome che ha gia' sul disco."""
    c1 = re.sub(r'[^A-Za-z0-9]+', '_', comune or '')
    d = os.path.join(BASE, 'pilota', 'archivio')
    if os.path.isdir(os.path.join(d, c1)):
        return c1
    for nome in sorted(os.listdir(d)):
        if re.sub(r'[^A-Za-z0-9]+', '_', nome) == c1 or nome.startswith(c1[:5]):
            return nome
    return c1


def indice(comune):
    """url -> la riga piu' informativa fra i tentativi su quell'indirizzo."""
    cart = os.path.join(BASE, 'pilota', 'archivio', cartella(comune))
    p = os.path.join(cart, '_index.csv')
    out = {}
    if not os.path.isfile(p):
        return out
    with io.open(p, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter=';'):
            r['_file_su_disco'] = bool(r.get('file')) and os.path.isfile(
                os.path.join(cart, r['file']))
            for u in (r.get('url'), r.get('url_finale')):
                if not u:
                    continue
                v = out.get(u)
                # L'ultimo tentativo in ordine di tempo, qualunque esito abbia avuto:
                # serve a dire se una riacquisizione e' gia' stata provata e com'e'
                # andata, invece di consigliarla a vuoto.
                if v is None or str(r.get('data') or '') >= str(v.get('_ultima_data') or ''):
                    ultimo = (str(r.get('esito') or ''), str(r.get('data') or '')[:10])
                else:
                    ultimo = (v.get('_ultimo_esito'), v.get('_ultima_data'))
                # Ordine di preferenza fra i tentativi sullo stesso indirizzo: una copia
                # che c'e' ancora, poi una acquisita, poi un fallimento.
                def peso(x):
                    return (2 if x.get('_file_su_disco') else 0) + (1 if x.get('sha256') else 0)
                if v is None or peso(r) > peso(v):
                    out[u] = r
                out[u]['_ultimo_esito'], out[u]['_ultima_data'] = ultimo
    return out


def indirizzi(u):
    """Gli indirizzi che il campo contiene davvero: puo' essercene piu' d'uno."""
    return [t for t in re.split(r'\s+', str(u or '').strip())
            if t.lower().startswith('http')]


def stato(a, idx):
    """Che cosa e' successo alla copia di questo artefatto. (codice, dettaglio)"""
    u = str(a.get('url') or '').strip()
    # Un indirizzo e' un token solo: se dentro c'e' uno spazio, il campo contiene due
    # URL o un commento, e non e' interrogabile (difetto 57).
    if not u.lower().startswith('http') or re.search(r'\s', u):
        ind = indirizzi(u)
        if len(ind) > 1:
            det = 'il campo contiene %d indirizzi: vanno aperti tutti' % len(ind)
        elif ind:
            det = 'indirizzo seguito da un commento: aprire il primo'
        else:
            det = 'il campo `url` non e\' un indirizzo'
        return 'url inutilizzabile', det
    if VIDEO.search(u):
        return 'video non scaricato', 'piattaforma video: si guarda in linea'
    r = idx.get(u)
    if r is None:
        return 'mai tentato', 'nessuna riga nell\'indice di acquisizione'
    if r.get('sha256'):
        kb = int(r.get('bytes') or 0) // 1024
        det = '%s, %d KB, sha256 %s' % (r.get('data', '')[:10], kb, r['sha256'][:12])
        # Acquisito non vuol dire presente: l'indice e' versionato, i byte no, e quelli
        # presi in sessione cloud sono andati via con il container.
        if r.get('_file_su_disco'):
            return 'in copia', det
        det += ' (byte non piu\' sul disco'
        ue, ud = r.get('_ultimo_esito'), r.get('_ultima_data')
        if ue and ue != 'ok':
            det += '; riacquisizione tentata il %s: %s' % (ud, ue)
        return 'copia non conservata', det + ')'
    e = str(r.get('esito') or '')
    if e.startswith('robots'):
        return 'robots_blocco', 'robots.txt ci esclude: non si aggira (regola 2)'
    return 'non riuscito', '%s %s' % (e, r.get('http') or '')


ORD = ['in copia', 'copia non conservata', 'video non scaricato', 'robots_blocco',
       'non riuscito', 'url inutilizzabile', 'mai tentato']
CARTELLA = os.path.join(BASE, 'materiali', 'post_decreto')


def nome_leggibile(i, a, orig):
    """<nn>_<titolo>.<est>: il numero e' quello della tabella, cosi' una persona che
    guarda la cartella e l'elenco sa sempre quale riga sta aprendo."""
    est = os.path.splitext(orig)[1] or '.bin'
    t = re.sub(r'[^A-Za-z0-9]+', '_', str(a.get('titolo') or 'senza_titolo'))
    return '%02d_%s%s' % (i, t.strip('_')[:70], est)


def copia(per_comune, idx_di):
    """Mette in `materiali/post_decreto/` le copie che esistono ancora, con nomi
    leggibili e un indice per comune. I byte restano fuori da git (`materiali/*`):
    questa cartella serve a essere messa su Drive, non nel repository."""
    import shutil
    if not os.path.isdir(CARTELLA):
        os.makedirs(CARTELLA)
    fatti = 0
    for c in sorted(per_comune):
        data, voci, cc, esito, _ = per_comune[c]
        if not cc['in copia']:
            continue
        # Qui il nome del comune si tiene com'e' (`Forli`+accento, non `Forl_`): la
        # cartella la legge una persona. Si sostituiscono solo i caratteri che Windows
        # non ammette in un nome di file.
        dest = os.path.join(CARTELLA, re.sub(r'[\\/:*?"<>|]+', '-', c).strip())
        if not os.path.isdir(dest):
            os.makedirs(dest)
        righe = []
        for i, (a, cod, det) in enumerate(voci, 1):
            if cod != 'in copia':
                continue
            r = idx_di[c][str(a.get('url')).strip()]
            src = os.path.join(BASE, 'pilota', 'archivio', cartella(c), r['file'])
            nome = nome_leggibile(i, a, r['file'])
            shutil.copyfile(src, os.path.join(dest, nome))
            fatti += 1
            righe.append({'n': i, 'file': nome, 'titolo': a.get('titolo'),
                          'data': a.get('data'), 'tipo': a.get('tipo'),
                          'canale': a.get('canale'), 'sopra_soglia': a.get('sopra_soglia'),
                          'acquisito': r.get('data', '')[:10], 'sha256': r.get('sha256'),
                          'url': a.get('url')})
        with io.open(os.path.join(dest, '_indice.csv'), 'w', encoding='utf-8',
                     newline='') as f:
            campi = ['n', 'file', 'titolo', 'data', 'tipo', 'canale', 'sopra_soglia',
                     'acquisito', 'sha256', 'url']
            s = csv.DictWriter(f, fieldnames=campi, delimiter=';')
            s.writeheader()
            for r in righe:
                s.writerow(r)
    return fatti


def leggimi(per_comune, tot, n):
    """La spiegazione per chi apre la cartella su Drive senza avere il repository."""
    import shutil
    L = []
    w = L.append
    acq = tot['in copia'] + tot['copia non conservata']
    w('# Materiali dei comuni con piano post-decreto\n')
    w('Cartella preparata per il controllo a mano, da leggere senza bisogno del '
      'repository. **Generata** da `scripts/materiali_post_decreto.py --copia`: se la '
      'modifichi a mano, la prossima esecuzione sovrascrive.\n')
    w('## Che cosa c\'e\' qui dentro\n')
    w('Una sottocartella per comune, con dentro i documenti che abbiamo ancora in copia e '
      'un `_indice.csv` che per ogni file dice titolo, data, tipo, canale, se e\' sopra '
      'soglia, quando lo abbiamo acquisito, il suo sha256 e **l\'indirizzo da cui viene**. '
      'Il numero in testa al nome del file e\' lo stesso della colonna `#` '
      'nell\'elenco generale, cosi\' si sa sempre quale riga si sta aprendo.\n')
    w('`MATERIALI_post_decreto.md` e\' l\'elenco **completo**: tutti i %d artefatti dei %d '
      'comuni, anche quelli che qui non ci sono, ciascuno con il suo link. '
      '`MATERIALI_post_decreto.csv` e\' lo stesso in forma filtrabile.\n'
      % (n, len(per_comune)))
    w('## Perche\' i file sono molti meno degli artefatti\n')
    w('Dei %d artefatti censiti, **%d sono stati acquisiti** con hash e data, ma **solo %d '
      'sono ancora in copia**: i byte presi nelle sessioni cloud sono andati via con il '
      'container, mentre l\'indice che li documenta e\' versionato ed e\' rimasto. '
      'Degli altri, %d sono video su YouTube o Vimeo (non si scaricano, si guardano dal '
      'link), %d hanno dato un errore HTTP, %d sono vietati dal `robots.txt` del sito e %d '
      'hanno un campo indirizzo malformato nel censimento.\n'
      % (n, acq, tot['in copia'], tot['video non scaricato'], tot['non riuscito'],
         tot['robots_blocco'], tot['url inutilizzabile']))
    w('**Una copia che manca non e\' un deficit del comune.** E\' una perdita nostra, e '
      'nell\'elenco si chiama `copia non conservata`: il documento c\'era ed e\' '
      'documentato. Quello che il comune non ha fatto si legge nella colonna `esito` del '
      'censimento, non nella presenza di un file in questa cartella.\n')
    w('## Due avvertenze\n')
    w('1. **I link muoiono.** Un indirizzo che oggi risponde 404 non vuol dire che il '
      'documento non sia mai esistito: spesso il sito e\' stato rifatto. E\' gia\' '
      'successo con Alessandria.\n')
    w('2. **Dove `robots.txt` ci esclude non si insiste.** Non cambiamo user-agent e non '
      'aggiriamo i blocchi: quei documenti li deve aprire una persona, ed e\' uno dei '
      'motivi per cui questa cartella esiste.\n')
    io.open(os.path.join(CARTELLA, 'LEGGIMI.md'), 'w', encoding='utf-8',
            newline=chr(10)).write('\n'.join(L) + '\n')
    for f in (USCITA_MD, USCITA_CSV):
        shutil.copyfile(f, os.path.join(CARTELLA, os.path.basename(f)))


def main():
    comuni = post_decreto()
    sch = schede()
    mancanti = [c for c in comuni if c not in sch]
    if mancanti:
        raise SystemExit('nessuna scheda del pilota per: %s' % ', '.join(mancanti))
    righe = []
    tot = collections.Counter()
    per_comune = {}
    idx_di = {}
    for c, data in sorted(comuni.items()):
        d = leggi(sch[c])
        art = d.get('artefatti') or []
        idx = indice(c)
        idx_di[c] = idx
        cc = collections.Counter()
        voci = []
        for a in art:
            cod, det = stato(a, idx)
            cc[cod] += 1
            tot[cod] += 1
            voci.append((a, cod, det))
            righe.append({
                'comune': c, 'piano_approvato': data, 'canale': a.get('canale'),
                'titolo': a.get('titolo'), 'data_artefatto': a.get('data'),
                'tipo': a.get('tipo'), 'autore': a.get('autore'),
                'sopra_soglia': a.get('sopra_soglia'), 'stato_copia': cod,
                'dettaglio': det, 'url': a.get('url'),
            })
        per_comune[c] = (data, voci, cc, d.get('esito') or '—',
                         str(d.get('motivazione_esito') or ''))

    with io.open(USCITA_CSV, 'w', encoding='utf-8', newline='') as f:
        campi = ['comune', 'piano_approvato', 'canale', 'titolo', 'data_artefatto',
                 'tipo', 'autore', 'sopra_soglia', 'stato_copia', 'dettaglio', 'url']
        s = csv.DictWriter(f, fieldnames=campi, delimiter=';')
        s.writeheader()
        for r in righe:
            s.writerow(r)

    L = []
    w = L.append
    n = sum(tot.values())
    w('# Materiali dei comuni con piano post-decreto: che cosa abbiamo in copia\n')
    w('**GENERATO** da `scripts/materiali_post_decreto.py`: non si modifica a mano. '
      'Per il controllo a mano del coautore, con il link di ogni artefatto.\n')
    w('Perimetro: i **%d comuni** il cui piano e\' stato approvato dal %s in poi, cioe\' '
      'quelli che avevano le Indicazioni operative a disposizione. Sono il sottoinsieme '
      'su cui il confronto prima/dopo il decreto poggia, ed e\' per questo che vale la '
      'pena controllarne i materiali a mano.\n' % (len(comuni), SOGLIA))
    acq = tot['in copia'] + tot['copia non conservata']
    w('**%d artefatti in tutto. %d sono stati acquisiti** con il loro hash e la loro data '
      '(%.0f%%), ma **solo %d sono ancora in copia sul disco**: i byte presi nelle sessioni '
      'cloud sono andati via con il container, mentre l\'indice che li documenta e\' '
      'versionato ed e\' rimasto. Il resto si apre dal link: la colonna «stato» dice per '
      'ciascuno che cosa c\'e\' e che cosa no.\n'
      % (n, acq, 100.0 * acq / n if n else 0, tot['in copia']))
    w('| stato della copia | artefatti | che cosa vuol dire |')
    w('|---|---|---|')
    SPIEGA = {
        'in copia': 'byte sul disco in `pilota/archivio/<Comune>/`, con hash e data '
                    'nell\'indice: si apre senza rete, ed e\' quello che finisce in '
                    '`materiali/post_decreto/`',
        'copia non conservata': 'l\'indice prova che e\' stato acquisito, con hash, data e '
                                'dimensione, ma il file non e\' piu\' sul disco. **Non e\' un '
                                'deficit del comune**: e\' una perdita nostra. Si riacquisisce '
                                'con `scripts/pilota_acquisisci.py`',
        'video non scaricato': 'YouTube o Vimeo. Non si scarica: si guarda dal link '
                               '(e l\'analisi dei formati accessibili li tratta a parte)',
        'robots_blocco': '`robots.txt` esclude gli agenti Claude da quel percorso. '
                         '**Non si aggira**: e\' la seconda regola del progetto. '
                         'Va aperto da una persona',
        'non riuscito': 'il server ha risposto con un errore (404, 403, ...). Spesso '
                        'il documento e\' stato spostato: cercarlo dal sito',
        'url inutilizzabile': 'il campo `url` del censimento non e\' un indirizzo: '
                              'difetto nostro, segnalato (difetto 57)',
        'mai tentato': 'nessuna riga nell\'indice: l\'acquisizione non ha mai chiesto '
                       'quell\'indirizzo',
    }
    for k in ORD:
        if tot[k]:
            w('| **%s** | %d | %s |' % (k, tot[k], SPIEGA[k]))
    w('')
    w('> **Che cosa non e\' questo file.** `materiali/` e\' l\'archivio della **Fase 1**, '
      'indicizzato dalle righe `genere=materiale` di `piani/_manifest.csv`. Le copie '
      'elencate qui stanno invece in `pilota/archivio/<Comune>/`, con il loro '
      '`_index.csv`. Il file vive qui solo perche\' e\' qui che si va a cercarlo.\n')
    w('> I byte non stanno su GitHub (si rigenerano con `scripts/pilota_acquisisci.py`); '
      'questo elenco e l\'indice di acquisizione si\', perche\' sono la prova di che cosa '
      'e\' stato acquisito e quando.\n')

    w('## Il quadro per comune\n')
    w('La colonna `esito` e\' quella del censimento, non dell\'acquisizione. '
      '**`E4_non_verificabile` vuol dire che lo zero e\' nostro**, non del comune: il sito '
      'e\' in JavaScript o escluso da `robots.txt`, e noi non ci siamo arrivati. Quei comuni '
      'non vanno letti come «non ha prodotto materiali» (R11): sono i primi da guardare a '
      'mano, perche\' e\' li\' che la verifica umana puo\' aggiungere cio\' che lo strumento '
      'non vede.\n')
    w('| comune | piano approvato | esito censimento | artefatti | in copia ora | da aprire a mano |')
    w('|---|---|---|---|---|---|')
    for c in sorted(per_comune):
        data, voci, cc, esito, _ = per_comune[c]
        mano = sum(cc[k] for k in ORD if k != 'in copia')
        w('| %s | %s | %s | %d | %d | %s |'
          % (c, data, esito, sum(cc.values()), cc['in copia'], mano or '—'))
    w('')

    w('## Gli artefatti, uno per uno\n')
    w('L\'ordine e\' quello del censimento. `sopra soglia` dice se l\'artefatto e\' '
      'posteriore alle Indicazioni operative: quelli marcati `si` sono i piu\' '
      'interessanti da controllare, perche\' sono stati prodotti quando la norma c\'era '
      'gia\'.\n')
    for c in sorted(per_comune):
        data, voci, cc, esito, perche = per_comune[c]
        w('### %s — piano approvato il %s\n' % (c, data))
        if not voci:
            w('**Nessun artefatto censito**, esito `%s`. Motivazione del codificatore: '
              '%s\n' % (esito, perche[:600]))
            continue
        w('%d artefatti, %d in copia sul disco. Esito del censimento: `%s`.\n'
          % (len(voci), cc['in copia'], esito))
        w('| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |')
        w('|---|---|---|---|---|---|---|---|')
        for i, (a, cod, det) in enumerate(voci, 1):
            t = str(a.get('titolo') or '').replace('|', '/')
            ind = indirizzi(a.get('url'))
            if ind:
                link = ' '.join('[apri%s](%s)' % ('' if len(ind) == 1 else ' %d' % (j + 1), x)
                                for j, x in enumerate(ind))
            else:
                link = '`%s`' % str(a.get('url') or '')[:40]
            w('| %d | %s | %s | %s | %s | %s | %s | %s |'
              % (i, a.get('canale') or '—', t[:110], a.get('data') or 's.d.',
                 a.get('sopra_soglia') or '—', cod, det, link))
        w('')

    io.open(USCITA_MD, 'w', encoding='utf-8', newline=chr(10)).write('\n'.join(L) + '\n')
    sys.stdout.write('Scritto: %s\n' % USCITA_MD)
    sys.stdout.write('Scritto: %s\n' % USCITA_CSV)
    sys.stdout.write('%d comuni post-decreto, %d artefatti, %d in copia (%.0f%%)\n'
                     % (len(comuni), n, tot['in copia'],
                        100.0 * tot['in copia'] / n if n else 0))
    for k in ORD:
        if tot[k]:
            sys.stdout.write('  %-22s %d\n' % (k, tot[k]))
    if '--copia' in sys.argv:
        fatti = copia(per_comune, idx_di)
        leggimi(per_comune, tot, n)
        sys.stdout.write('Copiati %d file in %s\n' % (fatti, CARTELLA))


if __name__ == '__main__':
    main()
