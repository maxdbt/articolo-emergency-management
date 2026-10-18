# -*- coding: utf-8 -*-
"""
R7 — Archiviazione locale delle pagine citate.

Il codebook (R7) prescrive di conservare una copia locale dell'HTML di ogni
pagina citata, perche' Wayback non e' utilizzabile in scrittura (429 sull'API
di disponibilita', timeout su /save/) e perche' i siti comunali marciscono:
in questo stesso censimento abbiamo documentato link rot, portali in
migrazione, domini dismessi e sezioni commentate nell'HTML.

Ogni giorno di attesa perde prove. Questo script e' il rimedio.

Per ogni URL citato nei JSON di raccolta/ salva:
  snapshot/<id_comune>/<n>_<slug>.html   (o .pdf, .bin)
  snapshot/<id_comune>/_index.csv        (url, campo, http, bytes, sha256, data)
  snapshot/_stato.csv                    (riepilogo, con gli URL ormai morti)

Gli URL che NON rispondono piu' sono il dato piu' interessante: misurano il
decadimento della pubblicazione fra la rilevazione e oggi.

Uso:
    python -I scripts/snapshot.py                 # tutti i comuni codificati
    python -I scripts/snapshot.py --comune 058091
    python -I scripts/snapshot.py --solo-verifica  # non salva, solo stato HTTP
"""
import csv
import glob
import hashlib
import io
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

# --- conformita' a robots.txt -------------------------------------------
# Stesso difetto che scarica.py aveva alla prima versione, e stessa cura: il
# controllo c'era nelle istruzioni agli agenti ma non nel codice. Qui pesa di
# piu', perche' 17 comuni su 109 hanno `robots_blocco` registrato: sapevamo
# gia' che quegli host ci escludono. In dubbio NON si interroga.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_robots as _rb

_cache_robots = {}


def permesso(url):
    """(consentito, motivo). Senza un robots.txt leggibile non si afferma la
    conformita', quindi non si procede."""
    host = urllib.parse.urlsplit(url).netloc
    if host not in _cache_robots:
        _cache_robots[host] = _rb.scarica_robots(host)
    testo, nota = _cache_robots[host]
    if testo is None:
        return False, 'robots.txt non verificabile (%s)' % nota
    percorso = urllib.parse.urlsplit(url).path or '/'
    ok, regola = _rb.consentito(_rb.regole(testo), percorso)
    if ok:
        return True, ''
    return False, 'escluso da robots.txt (regola: %s)' % (regola or '/')


BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RACCOLTA = os.path.join(BASE, 'raccolta')
SNAP = os.path.join(BASE, 'snapshot')

# Lo user-agent dichiara chi siamo. La versione precedente si spacciava per
# Chrome: su un host che esclude i crawler di IA sarebbe stato un aggiramento
# dell'esclusione, cioe' esattamente cio' che il codebook (§5, v1.14) vieta.
# Un protocollo che vale solo finche' nessuno lo verifica non e' un protocollo,
# e in un paper che misura la trasparenza altrui sarebbe insostenibile.
UA = ('Ricerca-accademica-piani-emergenza/1.0 '
      '(censimento inclusivita piani di protezione civile; contatto: max.dbt@gmail.com)')
CONTATTO = 'max.dbt@gmail.com'
TIMEOUT = 45
PAUSA = 1.1
MAX_BYTES = 8 * 1024 * 1024   # oltre questo si registra solo l'header

# campi che contengono URL da conservare
CAMPI_URL = ['piano_url', 'coinvolgimento_url', 'impegno_url', 'materiali_url',
             'archivio_url']
# R7 archivia le PAGINE CITATE come prova, non il corpus documentale del
# piano: quello e' compito dello Stadio 4 (scripts/scarica.py), che ha
# convenzione di nomi, manifest, hash e tetto per comune. Pescare anche da
# piano_file_elenco significherebbe scaricare 2.357 file per Messina.
CAMPI_ELENCO = [('materiali_elenco', 'materiale')]
MAX_URL_COMUNE = 15   # oltre, si archiviano i primi e si annota


def slug(s, maxlen=60):
    s = re.sub(r'^https?://', '', s or '')
    s = ''.join(c for c in unicodedata.normalize('NFKD', s)
                if not unicodedata.combining(c))
    s = re.sub(r'[^A-Za-z0-9._-]+', '-', s).strip('-')
    return s[:maxlen] or 'pagina'


def estensione(ctype, url):
    ct = (ctype or '').lower()
    if 'html' in ct:
        return '.html'
    if 'pdf' in ct:
        return '.pdf'
    if 'json' in ct:
        return '.json'
    if 'xml' in ct:
        return '.xml'
    m = re.search(r'\.([A-Za-z0-9]{2,5})(?:[?#]|$)', url or '')
    if m:
        return '.' + m.group(1).lower()
    return '.bin'


def preleva(url):
    """Restituisce (http, ctype, dati o None, errore)."""
    req = urllib.request.Request(url, headers={
        'User-Agent': UA, 'From': CONTATTO,
        'Accept': 'text/html,application/xhtml+xml,application/pdf,*/*'})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            ctype = r.headers.get('Content-Type', '')
            lung = r.headers.get('Content-Length')
            if lung and int(lung) > MAX_BYTES:
                return r.status, ctype, None, 'troppo grande (%s byte)' % lung
            dati = r.read(MAX_BYTES + 1)
            if len(dati) > MAX_BYTES:
                # senza Content-Length ci si accorge solo qui: un file
                # troncato e' un archivio corrotto travestito da prova
                return r.status, ctype, None, 'troppo grande (troncato, scartato)'
            return r.status, ctype, dati, ''
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get('Content-Type', '') if e.headers else '', None, 'HTTPError'
    except Exception as e:
        return 0, '', None, type(e).__name__


def urls_di(d):
    """[(campo, url)] senza duplicati, nell'ordine di importanza."""
    out, visti = [], set()

    def agg(campo, u):
        u = (u or '').strip()
        if not u.lower().startswith(('http://', 'https://')):
            return
        if u in visti:
            return
        visti.add(u)
        out.append((campo, u))

    for c in CAMPI_URL:
        v = d.get(c)
        if isinstance(v, str):
            for u in v.split('|'):
                agg(c, u)
    for campo, et in CAMPI_ELENCO:
        v = d.get(campo)
        if isinstance(v, list):
            for voce in v:
                if isinstance(voce, dict):
                    agg(et, voce.get('url'))
    return out


def main():
    solo_verifica = '--solo-verifica' in sys.argv
    uno = None
    if '--comune' in sys.argv:
        uno = sys.argv[sys.argv.index('--comune') + 1].zfill(6)
    # Ritenta solo gli URL che l'ultima passata non ha risolto, leggendoli da
    # _stato.csv. Una seconda passata completa rifarebbe 271 richieste per
    # controllarne 15: scortese verso i server comunali e inutile per noi.
    # Ricostruisce _stato.csv dai _index.csv per comune, senza rete. Serve
    # perche' _stato.csv e' un file che git puo' sovrascrivere in silenzio
    # (vedi log/difetti_strumenti.md): gli hash delle copie salvate vivono
    # anche negli indici per comune, quindi la prova non e' persa.
    if '--ricostruisci-stato' in sys.argv:
        righe = []
        for ix in sorted(glob.glob(os.path.join(SNAP, '*', '_index.csv'))):
            with io.open(ix, encoding='utf-8-sig') as fh:
                righe.extend(csv.DictReader(fh, delimiter=';'))
        if not righe:
            print('Nessun _index.csv in %s: niente da ricostruire.' % SNAP)
            return
        scrivi(os.path.join(SNAP, '_stato.csv'), righe)
        con_copia = sum(1 for r in righe if r.get('sha256'))
        print('Ricostruito _stato.csv da %d indici: %d righe, %d con copia e hash.'
              % (len(glob.glob(os.path.join(SNAP, '*', '_index.csv'))),
                 len(righe), con_copia))
        return

    solo_falliti = '--riprova-falliti' in sys.argv
    da_riprovare = set()
    if solo_falliti:
        vecchio = os.path.join(SNAP, '_stato.csv')
        if not os.path.isfile(vecchio):
            print('--riprova-falliti richiede un %s gia prodotto.' % vecchio)
            return
        with io.open(vecchio, encoding='utf-8-sig') as fh:
            precedenti = list(csv.DictReader(fh, delimiter=';'))
        # `robots` NON e' un esito unico: un `robots.txt` che non siamo riusciti
        # a LEGGERE non e' un'esclusione, e una riga del genere va ritentata
        # come qualunque altro fallimento. Solo `escluso da robots` e' definitivo
        # — e si chiude con un browser, non con un ritentativo.
        # Caso d'origine: i 5 URL di Rimini, passati da `http=0` a `robots` per
        # un robots.txt irraggiungibile, che il filtro escludeva dai ritentativi
        # trattandoli come esclusioni.
        def definitivo(r):
            if str(r['http']) == '200':
                return True
            return 'escluso da robots' in (r['nota'] or '')

        da_riprovare = {r['url'] for r in precedenti if not definitivo(r)}
        print('Ritento %d URL non risolti dalla passata precedente.\n'
              % len(da_riprovare))

    if not os.path.isdir(SNAP):
        os.makedirs(SNAP)

    stato, tot, morti, salvati, esclusi = [], 0, 0, 0, 0
    for p in sorted(glob.glob(os.path.join(RACCOLTA, '*.json'))):
        with io.open(p, encoding='utf-8') as fh:
            d = json.load(fh)
        cid = str(d.get('id_comune', '')).zfill(6)
        if uno and cid != uno:
            continue
        comune = d.get('comune') or cid
        lista = urls_di(d)
        if solo_falliti:
            lista = [(c, u) for c, u in lista if u in da_riprovare]
        if not lista:
            continue
        if len(lista) > MAX_URL_COMUNE:
            print('   (%d URL, archiviati i primi %d)' % (len(lista), MAX_URL_COMUNE))
            lista = lista[:MAX_URL_COMUNE]

        sub = os.path.join(SNAP, cid)
        if not solo_verifica and not os.path.isdir(sub):
            os.makedirs(sub)
        righe = []
        print('%s %s — %d URL' % (cid, comune, len(lista)))
        for i, (campo, url) in enumerate(lista, 1):
            tot += 1
            ok_robots, motivo = permesso(url)
            if not ok_robots:
                # NON e' un URL morto: e' un URL che non abbiamo il diritto di
                # chiedere. Confonderlo con un 404 attribuirebbe al comune un
                # difetto che e' nostro (R11), e gonfierebbe il decadimento.
                esclusi += 1
                print('   -- %-3s %-10s %s  [%s]' % ('', campo, url[:70], motivo))
                r = {'id_comune': cid, 'comune': comune, 'campo': campo,
                     'url': url, 'http': 'robots', 'content_type': '',
                     'bytes': 0, 'sha256': '', 'file': '', 'nota': motivo,
                     'data_snapshot': time.strftime('%Y-%m-%d')}
                righe.append(r)
                stato.append(r)
                continue
            http, ctype, dati, err = preleva(url)
            time.sleep(PAUSA)
            nome, sha = '', ''
            if dati and not solo_verifica:
                nome = '%02d_%s%s' % (i, slug(url), estensione(ctype, url))
                with open(os.path.join(sub, nome), 'wb') as fh:
                    fh.write(dati)
                sha = hashlib.sha256(dati).hexdigest()
                salvati += 1
            if http != 200:
                morti += 1
            simbolo = 'OK ' if http == 200 else '!! '
            print('   %s%-3s %-10s %s' % (simbolo, http, campo, url[:88]))
            r = {'id_comune': cid, 'comune': comune, 'campo': campo, 'url': url,
                 'http': http, 'content_type': ctype,
                 'bytes': len(dati) if dati else 0, 'sha256': sha,
                 'file': nome, 'nota': err,
                 'data_snapshot': time.strftime('%Y-%m-%d')}
            righe.append(r)
            stato.append(r)
        if righe and not solo_verifica:
            scrivi(os.path.join(sub, '_index.csv'), righe)

    if stato and solo_falliti:
        # Il registro e' il documento, non l'ultima esecuzione: una passata
        # parziale AGGIORNA le righe ritentate e conserva tutte le altre.
        # Scriverci sopra i soli 15 URL ritentati distruggerebbe la prova dei
        # 254 che rispondevano.
        # Un secondo tentativo puo' essere MENO informativo del primo: a Rimini
        # la prima passata aveva raggiunto gli URL (http=0, TimeoutError) e la
        # seconda non ha nemmeno letto il robots.txt, cioe' http=robots. Se la
        # riga nuova rimpiazzasse e basta, il registro direbbe «bloccato da
        # robots» di un host che invece avevamo interrogato. L'esito precedente
        # si conserva sempre nella nota.
        aggiornate = {}
        vecchie = {r['url']: r for r in precedenti}
        for r in stato:
            prima = vecchie.get(r['url'])
            if prima is not None and str(prima['http']) != str(r['http']):
                coda = ' [1o tentativo: http=%s %s]' % (
                    prima['http'], (prima['nota'] or '').strip())
                r = dict(r, nota=(r.get('nota') or '') + coda)
            aggiornate[r['url']] = r
        unione = [aggiornate.get(r['url'], r) for r in precedenti]
        noti = {r['url'] for r in precedenti}
        unione += [r for r in stato if r['url'] not in noti]
        scrivi(os.path.join(SNAP, '_stato.csv'), unione)
        print('\nRegistro aggiornato: %d righe, di cui %d ritentate.'
              % (len(unione), len(stato)))
    elif stato:
        scrivi(os.path.join(SNAP, '_stato.csv'), stato)

    print('\n--- R7: archiviazione locale ---')
    # Il denominatore del decadimento sono gli URL INTERROGATI, non quelli
    # censiti: gli esclusi da robots non sono stati chiesti, quindi non si sa
    # se siano vivi o morti e non possono entrare nella percentuale.
    chiesti = tot - esclusi
    print('  URL censiti:     %d' % tot)
    print('  esclusi da robots.txt (non interrogati): %d' % esclusi)
    print('  URL interrogati: %d' % chiesti)
    print('  copie salvate:   %d' % salvati)
    if solo_falliti:
        # Su una passata parziale la percentuale e' priva di senso: il
        # denominatore sono i soli URL gia' falliti, quindi dira' sempre una
        # cifra alta. Si stampa il conteggio, non il tasso.
        print('  NON piu 200:     %d  (su %d ritentati: non e un tasso di'
              ' decadimento)' % (morti, chiesti))
    else:
        print('  NON piu 200:     %d  (%.0f%% degli interrogati)'
              % (morti, 100.0 * morti / chiesti if chiesti else 0))
    # Tre esiti diversi che la prima versione stampava insieme sotto
    # «non piu raggiungibili». Confonderli produce un numero falso: un 429 del
    # nostro proxy e un 404 del comune non misurano la stessa cosa (R11).
    def quelli(f):
        return [r for r in stato if f(r)]

    nostri = quelli(lambda r: str(r['http']) in ('429',))
    incerti = quelli(lambda r: str(r['http']) == '0')
    loro = quelli(lambda r: str(r['http']) not in ('200', 'robots', '429', '0'))

    if loro:
        print('\n  [COMUNE] Il server risponde, ma non con il documento —'
              ' e un fatto sulla pubblicazione:')
        for r in loro:
            print('    %-16s %-10s http=%-4s %s' % (
                r['comune'], r['campo'], r['http'], r['url'][:88]))
    if incerti:
        print('\n  [DA RITENTARE] Nessuna risposta (timeout o errore di rete).'
              ' Un solo tentativo non basta:')
        for r in incerti:
            print('    %-16s %-10s %-14s %s' % (
                r['comune'], r['campo'], r['nota'], r['url'][:84]))
    if nostri:
        print('\n  [NOSTRO] Limite di frequenza imposto a noi, NON un difetto del'
              ' comune (R11): %d URL' % len(nostri))
        print('    host: %s' % ', '.join(sorted({
            urllib.parse.urlsplit(r['url']).netloc for r in nostri})))
    if esclusi:
        # Separare le due cause: dire «l'host ci esclude» quando in realta' non
        # siamo riusciti a LEGGERE il robots.txt e' lo stesso errore che la
        # voce 7 di log/difetti_strumenti.md documenta, ripetuto nel riepilogo.
        esclusi_veri = quelli(lambda r: str(r['http']) == 'robots'
                              and 'escluso da robots' in (r['nota'] or ''))
        illeggibili = quelli(lambda r: str(r['http']) == 'robots'
                             and 'escluso da robots' not in (r['nota'] or ''))
        if esclusi_veri:
            print('\n  [ESCLUSI] %d URL: il robots.txt dell host **esclude** il'
                  ' nostro agente. E una scelta del comune.' % len(esclusi_veri))
            print('    Non sono URL morti: sono URL che non abbiamo il diritto di'
                  ' chiedere. Li verifica una persona con il proprio browser.')
        if illeggibili:
            print('\n  [ROBOTS IRRAGGIUNGIBILE] %d URL: il robots.txt risponde'
                  ' 5xx o non risponde.' % len(illeggibili))
            print('    Non e una scelta del comune ne una nostra prudenza:'
                  ' l RFC 9309 tratta lo stato «irraggiungibile» come divieto'
                  ' completo. Il campo `nota` dice la causa esatta.')


def scrivi(path, righe):
    campi = ['id_comune', 'comune', 'campo', 'url', 'http', 'content_type',
             'bytes', 'sha256', 'file', 'nota', 'data_snapshot']
    with io.open(path, 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.DictWriter(fh, fieldnames=campi, delimiter=';', lineterminator='\n',
                           extrasaction='ignore')
        w.writeheader()
        w.writerows(righe)


if __name__ == '__main__':
    main()
