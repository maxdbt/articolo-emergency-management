# -*- coding: utf-8 -*-
"""
Stadio 4 - Acquisizione dei documenti.

Legge raccolta/*.json (campi piano_file_elenco e materiali_elenco),
scarica i soli documenti TESTUALI in una cartella di staging locale,
li rinomina secondo la convenzione, calcola l'hash e scrive il manifest.
Le cartografie non vengono scaricate: finiscono in piani/_cartografie.csv.

Convenzione:  <Slug>_<anno>[_<NN>]_<Argomento>.pdf

Lo staging e' FUORI da Google Drive: si sincronizza solo cio' che e' validato.

Uso:
    python -I scripts/scarica.py --dry-run          # mostra cosa farebbe
    python -I scripts/scarica.py                    # scarica in staging
    python -I scripts/scarica.py --comune 058091    # un solo comune
    python -I scripts/scarica.py --pubblica         # staging -> piani/ e materiali/
"""
import csv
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
import urllib.error
import urllib.parse
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RACCOLTA = os.path.join(BASE, 'raccolta')
STAGING = os.path.join(os.environ.get('TEMP', os.path.join(BASE, '_staging')),
                       'em_piani_staging')
PIANI = os.path.join(BASE, 'piani')
MATERIALI = os.path.join(BASE, 'materiali')
MANIFEST = os.path.join(PIANI, '_manifest.csv')
CARTOGRAFIE = os.path.join(PIANI, '_cartografie.csv')
LOG = os.path.join(BASE, 'log', 'download.log')

TETTO_COMUNE = 300 * 1024 * 1024      # 300 MB per comune (politica A.5)
# Tetto per singolo file. Oltre questa soglia un PDF non e' un testo da
# analizzare ma una raccolta di tavole: nella prima esecuzione un singolo
# file di Treviso pesava 321 MB. Si censisce senza scaricare.
TETTO_FILE = 40 * 1024 * 1024
PAUSA = 1.1                           # secondi tra richieste allo stesso dominio
UA = ('Ricerca-accademica-piani-emergenza/1.0 '
      '(censimento inclusivita piani di protezione civile; contatto: max.dbt@gmail.com)')

# titoli che indicano cartografia: non si scaricano, si censiscono
RE_CARTOGRAFIA = re.compile(
    r'(carta|carte|cartograf|tavola|tavole|tav\.|allegato cartograf|'
    r'inquadramento territoriale|shapefile|\bshp\b|ortofoto|planimetri|'
    # aggiunti dopo la prima esecuzione reale: sono prodotti cartografici
    # che il filtro per titolo non riconosceva, e pesavano da soli l'80%
    r"monografi|scenario|scenari\b|aree di attesa|aree d'attesa|"
    r'aree di emergenza|aree emergenza|ammassamento|corografi|'
    r'mappa|mappe|zonizzazion)',
    re.IGNORECASE)


def slugifica(s):
    s = (s or '').replace("'", '-').replace(' ', '-')
    s = ''.join(c for c in unicodedata.normalize('NFKD', s)
                if not unicodedata.combining(c))
    return ''.join(c for c in s if c.isalnum() or c == '-')


def camel(s, maxlen=40):
    s = (s or '').strip()
    s = ''.join(c for c in unicodedata.normalize('NFKD', s)
                if not unicodedata.combining(c))
    parti = re.split(r'[^A-Za-z0-9]+', s)
    out = ''.join(p[:1].upper() + p[1:] for p in parti if p)
    return out[:maxlen] or 'Documento'


def estensione(url, default='.pdf'):
    m = re.search(r'\.([A-Za-z0-9]{2,5})(?:[?#]|$)', url or '')
    if m and m.group(1).lower() in ('pdf', 'doc', 'docx', 'odt', 'zip', 'rtf',
                                    'htm', 'html', 'txt', 'xls', 'xlsx'):
        return '.' + m.group(1).lower()
    return default


# --- conformita' a robots.txt -------------------------------------------
# Questo controllo mancava nella prima versione e lo script ha scaricato 12
# PDF da un comune il cui robots.txt li esclude, e che vieta del tutto i
# crawler di IA. Il codebook prescrive il rispetto di robots.txt: ora lo
# applica anche il codice, non solo le istruzioni agli agenti.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_robots as _rb

_cache_robots = {}


def permesso(url):
    """(consentito, motivo). In dubbio NON si scarica: senza un robots.txt
    leggibile non si afferma la conformita'."""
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


def e_cartografia(voce):
    if (voce.get('tipo') or '').lower().startswith('cartograf'):
        return True
    return bool(RE_CARTOGRAFIA.search(voce.get('titolo') or ''))


def normalizza(url):
    """Codifica i caratteri non ASCII: http.client incodifica in ascii e
    un trattino lungo nell'URL faceva morire l'intera esecuzione."""
    p = urllib.parse.urlsplit(url)
    return urllib.parse.urlunsplit((
        p.scheme, p.netloc.encode('idna').decode('ascii') if any(
            ord(c) > 127 for c in p.netloc) else p.netloc,
        urllib.parse.quote(p.path, safe="/%:@&=+$,;~*'()!"),
        urllib.parse.quote(p.query, safe="/?&=%+:@,;~*'()!"),
        p.fragment))


def scarica(url, dest):
    """Restituisce (dati, estensione_effettiva) o solleva Troppo_grande."""
    req = urllib.request.Request(normalizza(url), headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        ctype = (r.headers.get('Content-Type') or '').lower()
        lung = r.headers.get('Content-Length')
        if lung and int(lung) > TETTO_FILE:
            raise Troppo_grande('%.1f MB' % (int(lung) / 1048576.0))
        dati = r.read(TETTO_FILE + 1)
        if len(dati) > TETTO_FILE:
            raise Troppo_grande('oltre %d MB, troncato e scartato'
                                % (TETTO_FILE // 1048576))
    # l'estensione dichiarata dal server prevale su quella indovinata:
    # diversi allegati erano archivi ZIP che venivano salvati come .pdf
    vera = None
    if 'zip' in ctype or dati[:2] == b'PK':
        vera = '.zip'
    elif 'pdf' in ctype or dati[:4] == b'%PDF':
        vera = '.pdf'
    with open(dest, 'wb') as fh:
        fh.write(dati)
    return dati, vera


class Troppo_grande(Exception):
    pass


def pdf_tipo(percorso):
    """PDF con testo estraibile o scansione. Euristica senza dipendenze:
    cerca gli operatori di testo nei flussi non compressi e il font embedded."""
    try:
        with open(percorso, 'rb') as fh:
            blob = fh.read(3 * 1024 * 1024)
    except OSError:
        return ''
    if not blob.startswith(b'%PDF'):
        return 'non_pdf'
    ha_font = b'/Font' in blob
    ha_testo = b'/Tj' in blob or b'BT' in blob
    solo_immagini = blob.count(b'/Image') > 0 and not ha_font
    if solo_immagini:
        return 'pdf_scansione'
    if ha_font and ha_testo:
        return 'pdf_testo'
    return 'pdf_incerto'


def main():
    dry = '--dry-run' in sys.argv
    solo = None
    if '--comune' in sys.argv:
        solo = sys.argv[sys.argv.index('--comune') + 1].zfill(6)

    if '--pubblica' in sys.argv:
        pubblica()
        return

    for d in (STAGING, PIANI, MATERIALI, os.path.dirname(LOG)):
        if not os.path.isdir(d):
            os.makedirs(d)

    manifest, carto, log = [], [], []
    for p in sorted(glob.glob(os.path.join(RACCOLTA, '*.json'))):
        with io.open(p, encoding='utf-8') as fh:
            d = json.load(fh)
        cid = str(d.get('id_comune', '')).zfill(6)
        if solo and cid != solo:
            continue
        comune = d.get('comune') or cid
        sl = slugifica(comune)
        anno = str(d.get('piano_anno') or 's.d.').strip() or 's.d.'

        gruppi = [('piano', d.get('piano_file_elenco') or [], PIANI),
                  ('materiale', d.get('materiali_elenco') or [], MATERIALI)]

        testuali = []
        for genere, voci, _ in gruppi:
            for v in voci:
                if not isinstance(v, dict) or not (v.get('url') or '').strip():
                    continue
                if genere == 'piano' and e_cartografia(v):
                    carto.append({'id_comune': cid, 'comune': comune,
                                  'titolo': v.get('titolo', ''), 'url': v['url']})
                else:
                    testuali.append((genere, v))

        multi = sum(1 for g, _ in testuali if g == 'piano') > 1
        tot_comune = 0
        n = 0
        for genere, v in testuali:
            if genere == 'piano':
                n += 1
            radice = STAGING if not dry else STAGING
            sub = os.path.join(radice, 'piani' if genere == 'piano' else 'materiali', sl)
            nn = ('_%02d' % n) if (genere == 'piano' and multi) else ''
            nome = '%s_%s%s_%s%s' % (sl, anno, nn, camel(v.get('titolo')),
                                     estensione(v['url']))
            dest = os.path.join(sub, nome)

            if dry:
                print('  [DRY] %s  <-  %s' % (os.path.join(
                    'piani' if genere == 'piano' else 'materiali', sl, nome), v['url']))
                continue

            if tot_comune >= TETTO_COMUNE:
                log.append('%s %s: tetto 300 MB raggiunto, saltato %s' % (cid, comune, nome))
                continue
            if not os.path.isdir(sub):
                os.makedirs(sub)
            ok, motivo = permesso(v['url'])
            if not ok:
                log.append('%s %s: NON SCARICATO, %s -> %s'
                           % (cid, comune, motivo, v['url']))
                carto.append({'id_comune': cid, 'comune': comune,
                              'titolo': '[%s] %s' % (motivo, v.get('titolo', '')),
                              'url': v['url']})
                continue

            try:
                dati, vera = scarica(v['url'], dest)
            except Troppo_grande as e:
                # non e' un errore: e' la politica. Si censisce senza scaricare.
                carto.append({'id_comune': cid, 'comune': comune,
                              'titolo': '[oltre il tetto: %s] %s' % (
                                  e, v.get('titolo', '')),
                              'url': v['url']})
                log.append('%s %s: oltre il tetto per file (%s), censito: %s'
                           % (cid, comune, e, nome))
                if os.path.isfile(dest):
                    os.remove(dest)
                time.sleep(PAUSA)
                continue
            except (urllib.error.URLError, urllib.error.HTTPError, OSError,
                    UnicodeError) as e:
                log.append('%s %s: ERRORE %s -> %s' % (cid, comune, v['url'], e))
                time.sleep(PAUSA)
                continue
            time.sleep(PAUSA)

            # un archivio non e' un documento testuale: si conserva ma si
            # segnala, perche' va aperto prima di poter essere analizzato
            if vera and not nome.lower().endswith(vera):
                nuovo = os.path.splitext(dest)[0] + vera
                os.replace(dest, nuovo)
                dest, nome = nuovo, os.path.basename(nuovo)
            if vera == '.zip':
                log.append('%s %s: archivio ZIP, da estrarre prima '
                           'dell\'analisi: %s' % (cid, comune, nome))

            tot_comune += len(dati)
            manifest.append({
                'id_comune': cid, 'comune': comune, 'genere': genere,
                'file': os.path.relpath(dest, STAGING).replace('\\', '/'),
                'titolo': v.get('titolo', ''), 'url': v['url'],
                'bytes': len(dati), 'sha256': hashlib.sha256(dati).hexdigest(),
                'formato': pdf_tipo(dest), 'data_download': time.strftime('%Y-%m-%d'),
            })
            print('  OK %8.1f KB  %s' % (len(dati) / 1024.0, nome))

    if dry:
        print('\nDry run: nessun file scaricato.')
        return

    scrivi_csv(MANIFEST, manifest, ['id_comune', 'comune', 'genere', 'file', 'titolo',
                                    'url', 'bytes', 'sha256', 'formato', 'data_download'])
    scrivi_csv(CARTOGRAFIE, carto, ['id_comune', 'comune', 'titolo', 'url'])
    with io.open(LOG, 'a', encoding='utf-8') as fh:
        for r in log:
            fh.write(r + '\n')
    print('\n%d file in staging (%s)' % (len(manifest), STAGING))
    print('%d cartografie censite e non scaricate' % len(carto))
    print('%d anomalie in log/download.log' % len(log))
    print('\nControlla lo staging, poi: python -I scripts/scarica.py --pubblica')


def scrivi_csv(path, righe, campi):
    if not os.path.isdir(os.path.dirname(path)):
        os.makedirs(os.path.dirname(path))
    with io.open(path, 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.DictWriter(fh, fieldnames=campi, delimiter=';', lineterminator='\n', extrasaction='ignore')
        w.writeheader()
        w.writerows(righe)


def pubblica():
    """Sposta lo staging validato nella cartella di lavoro sincronizzata."""
    n = 0
    for genere, dest_base in (('piani', PIANI), ('materiali', MATERIALI)):
        src_base = os.path.join(STAGING, genere)
        if not os.path.isdir(src_base):
            continue
        for radice, _, file in os.walk(src_base):
            for f in file:
                src = os.path.join(radice, f)
                rel = os.path.relpath(src, src_base)
                dst = os.path.join(dest_base, rel)
                if not os.path.isdir(os.path.dirname(dst)):
                    os.makedirs(os.path.dirname(dst))
                shutil.copy2(src, dst)
                n += 1
    print('%d file pubblicati in piani/ e materiali/' % n)


if __name__ == '__main__':
    main()
