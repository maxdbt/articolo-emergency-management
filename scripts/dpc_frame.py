# -*- coding: utf-8 -*-
"""
Arricchisce frame.csv con il dato ufficiale DPC sulla pianificazione comunale.

Fonte: Dipartimento della Protezione Civile, "Piani di protezione civile
comunali: dati di dettaglio", file `pianicomunali-21072022-pubblicazione-su-
sito-dpc.xlsx`. Il dettaglio per comune e' aggiornato al 21/07/2022 (la data e'
nel nome del file); la tabella aggregata sulla pagina dichiara settembre 2024 e
i totali divergono, quindi le due vanno citate come fonti distinte.

Perche' precompilarlo invece di farlo cercare agli agenti:
  1) e' gratuito e copre tutti i 109 capoluoghi;
  2) da' agli agenti un'attesa a priori, quindi un `nr` su un comune che il DPC
     dava come dotato di piano e' un segnale forte di deficit di trasparenza,
     non un probabile errore di ricerca;
  3) **l'accordo fra il registro DPC 2022 e la nostra rilevazione 2026 e' esso
     stesso un risultato**: un piano che esisteva nel 2022 e oggi non e'
     reperibile online misura il decadimento della pubblicazione.

NB: il dato DPC non sostituisce la rilevazione e non vale come `piano_presente`.
Resta una variabile di confronto.

Uso:
    python -I scripts/dpc_frame.py            # usa la copia in cache, se c'e'
    python -I scripts/dpc_frame.py --scarica  # riscarica l'XLSX
"""
import csv
import io
import os
import re
import sys
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

NS = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRAME = os.path.join(BASE, 'frame.csv')
CACHE = os.path.join(BASE, 'log', 'dpc_pianicomunali_21072022.xlsx')
URL = ('https://servizio-nazionale.protezionecivile.gov.it/static/'
       '5fc1eb8ec6950246c3860e63e2ba9cee/'
       'pianicomunali-21072022-pubblicazione-su-sito-dpc.xlsx')
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'


def norm(s):
    s = ''.join(ch for ch in unicodedata.normalize('NFKD', s or '')
                if not unicodedata.combining(ch))
    s = s.lower()
    # i fogli regionali usano a volte la forma bilingue o con articolo
    s = s.split('/')[0]
    return re.sub(r'[^a-z0-9]', '', s)


def scarica():
    if not os.path.isdir(os.path.dirname(CACHE)):
        os.makedirs(os.path.dirname(CACHE))
    req = urllib.request.Request(URL, headers={'User-Agent': UA,
                                               'From': 'max.dbt@gmail.com'})
    with urllib.request.urlopen(req, timeout=180) as r:
        dati = r.read()
    with open(CACHE, 'wb') as fh:
        fh.write(dati)
    print('Scaricato: %s (%.1f KB)' % (CACHE, len(dati) / 1024.0))


def celle(z, ss, path):
    root = ET.fromstring(z.read(path).decode('utf8'))
    for row in root.iter(NS + 'row'):
        r = {}
        for c in row.iter(NS + 'c'):
            m = re.match(r'[A-Z]+', c.get('r') or '')
            v = c.find(NS + 'v')
            if not m:
                continue
            if v is None or v.text is None:
                r[m.group(0)] = ''
            elif c.get('t') == 's':
                r[m.group(0)] = ss[int(v.text)].strip()
            else:
                r[m.group(0)] = v.text.strip()
        yield r


def main():
    if '--scarica' in sys.argv or not os.path.isfile(CACHE):
        scarica()

    z = zipfile.ZipFile(CACHE)
    ss = [''.join(t.text or '' for t in si.iter(NS + 't'))
          for si in ET.fromstring(
              z.read('xl/sharedStrings.xml').decode('utf8')).iter(NS + 'si')]

    wb = ET.fromstring(z.read('xl/workbook.xml').decode('utf8'))
    rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels').decode('utf8'))
    rid2t = {r.get('Id'): r.get('Target') for r in rels}
    fogli = []
    for sh in wb.iter(NS + 'sheet'):
        rid = [v for k, v in sh.attrib.items() if k.endswith('}id')][0]
        t = rid2t[rid].lstrip('/')
        fogli.append((sh.get('name'), t if t.startswith('xl/') else 'xl/' + t))

    # (comune normalizzato) -> (regione del foglio, stato dichiarato)
    dati = {}
    totali = {}
    for nome, path in fogli:
        if nome == 'Riepilogo':
            continue
        visto_header = False
        for r in celle(z, ss, path):
            a, b, c = r.get('A', ''), r.get('B', ''), r.get('C', '')
            if a == 'Provincia' and b == 'Comune':
                visto_header = True
                continue
            if a == 'Comuni' and b.isdigit():
                totali.setdefault(nome, {})['comuni'] = int(b)
                continue
            if a.startswith('Comuni con pianificazione') and b.isdigit():
                totali.setdefault(nome, {})['con_piano'] = int(b)
                continue
            if not visto_header or not b:
                continue
            dati[norm(b)] = (nome, c.strip())

    with io.open(FRAME, encoding='utf-8-sig') as fh:
        righe = list(csv.DictReader(fh, delimiter=';'))

    campi = list(righe[0].keys())
    for nuovo in ('dpc_piano_2022', 'dpc_stato_testuale'):
        if nuovo not in campi:
            campi.append(nuovo)

    esiti = {'si': 0, 'no': 0, 'vuoto': 0, 'assente': 0}
    assenti = []
    for r in righe:
        k = norm(r['comune'])
        if k not in dati:
            r['dpc_piano_2022'] = 'assente_dal_foglio'
            r['dpc_stato_testuale'] = ''
            esiti['assente'] += 1
            assenti.append(r['comune'])
            continue
        _reg, stato = dati[k]
        r['dpc_stato_testuale'] = stato
        s = norm(stato)
        if s in ('si', 'x', 'sì'):
            r['dpc_piano_2022'] = 'si'
            esiti['si'] += 1
        elif s == 'no':
            r['dpc_piano_2022'] = 'no'
            esiti['no'] += 1
        elif s == '':
            r['dpc_piano_2022'] = 'cella_vuota'
            esiti['vuoto'] += 1
        else:
            r['dpc_piano_2022'] = 'altro'

    with io.open(FRAME, 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.DictWriter(fh, fieldnames=campi, delimiter=';', lineterminator='\n',
                           extrasaction='ignore')
        w.writeheader()
        w.writerows(righe)

    print('\n--- Esito del join sui 109 capoluoghi ---')
    print('  DPC dichiara piano (si):        %d' % esiti['si'])
    print('  DPC dichiara ASSENZA (no):      %d' % esiti['no'])
    print('  cella vuota nel foglio:         %d' % esiti['vuoto'])
    print('  comune assente dal foglio:      %d  %s' % (esiti['assente'], assenti))

    no = [r for r in righe if r['dpc_piano_2022'] == 'no']
    if no:
        print('\n  I soli capoluoghi per cui una fonte ufficiale ATTESTA '
              'l\'assenza di piano\n  (unici candidati a `piano_presente = no` '
              'ai sensi di R4):')
        for r in no:
            print('    - %-18s %-22s %9s ab.' % (r['comune'], r['regione'],
                                                 format(int(r['abitanti']), ',')))
    vuote = [r for r in righe if r['dpc_piano_2022'] == 'cella_vuota']
    if vuote:
        print('\n  Celle vuote (NON equivalgono a assenza, vanno trattate come '
              'dato mancante):')
        for r in vuote:
            print('    - %-18s %s' % (r['comune'], r['regione']))

    print('\n  Nota: dettaglio per comune al 21/07/2022. La nostra rilevazione '
          'e\' del 2026:\n  l\'accordo fra le due e\' una variabile, non un '
          'controllo di qualita\'.')
    print('\nframe.csv aggiornato con dpc_piano_2022 e dpc_stato_testuale.')


if __name__ == '__main__':
    main()
