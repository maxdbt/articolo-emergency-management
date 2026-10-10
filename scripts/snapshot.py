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
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RACCOLTA = os.path.join(BASE, 'raccolta')
SNAP = os.path.join(BASE, 'snapshot')

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/124.0 Safari/537.36')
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

    if not os.path.isdir(SNAP):
        os.makedirs(SNAP)

    stato, tot, morti, salvati = [], 0, 0, 0
    for p in sorted(glob.glob(os.path.join(RACCOLTA, '*.json'))):
        with io.open(p, encoding='utf-8') as fh:
            d = json.load(fh)
        cid = str(d.get('id_comune', '')).zfill(6)
        if uno and cid != uno:
            continue
        comune = d.get('comune') or cid
        lista = urls_di(d)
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

    if stato:
        scrivi(os.path.join(SNAP, '_stato.csv'), stato)

    print('\n--- R7: archiviazione locale ---')
    print('  URL controllati: %d' % tot)
    print('  copie salvate:   %d' % salvati)
    print('  NON piu 200:     %d  (%.0f%%)' % (morti, 100.0 * morti / tot if tot else 0))
    if morti:
        print('\n  URL non piu raggiungibili — decadimento fra rilevazione e oggi:')
        for r in stato:
            if r['http'] != 200:
                print('    %-16s %-10s http=%-3s %s' % (
                    r['comune'], r['campo'], r['http'], r['url'][:92]))
        print('\n  Questi vanno sostituiti o documentati come morti: sono la misura')
        print('  diretta del decadimento della pubblicazione comunale.')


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
