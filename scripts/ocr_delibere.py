# -*- coding: utf-8 -*-
"""
Passata OCR sulle delibere in scansione.

Per ogni `delibera_url` dei JSON di raccolta/: scarica il documento, misura
quanto testo e' estraibile con pdftotext e, se e' sotto soglia, lo passa
all'OCR di Windows (scripts/ocr.ps1), che non richiede installazioni.

Perche' serve: molte delibere comunali sono scansioni. Senza OCR l'atto
risulta "reperito ma non estraibile" e lo zero sul coinvolgimento resta
osservato invece di documentato - che e' la differenza fra un dato
difendibile e uno attaccabile.

I file restano nello staging fuori da Google Drive; qui dentro si scrive
solo il referto in log/ocr_delibere.md.

Uso:
    python -I scripts/ocr_delibere.py            # analizza e fa OCR dove serve
    python -I scripts/ocr_delibere.py --solo-test # misura, senza OCR
"""
import glob
import io
import json
import os
import re
import subprocess
import time
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STAGING = os.path.join(os.environ.get('TEMP', BASE), 'em_delibere')
OUT = os.path.join(BASE, 'log', 'ocr_delibere.md')
CONTATTO = 'max.dbt@gmail.com'
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/124.0 Safari/537.36')
SOGLIA = 600    # caratteri sotto i quali il PDF e' da considerare scansione
PAUSA = 1.1     # secondi tra richieste allo stesso dominio

# --- conformita' a robots.txt -------------------------------------------
# ⚠️ Questo controllo MANCAVA, e la sua assenza qui e' la QUARTA occorrenza
# dello stesso difetto in questo progetto: `scarica.py` (voce 2), `snapshot.py`
# (voce 2), la ricerca bibliografica (voce 14), e questo script. Lo user-agent
# di browser qui sopra e' ammesso dal codebook §5 -- alcuni WAF bloccano un
# user-agent di ricerca -- ma SOLO DOPO aver verificato robots.txt, e con
# l'header From che rende la richiesta attribuibile. Senza la verifica non e'
# una scelta tecnica, e' un aggiramento.
# In un paper che misura la trasparenza altrui, un protocollo rispettato solo
# finche' nessuno controlla non e' un protocollo.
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


def normalizza(u):
    p = urllib.parse.urlsplit(u)
    return urllib.parse.urlunsplit((
        p.scheme, p.netloc,
        urllib.parse.quote(p.path, safe="/%:@&=+$,;~*'()!"),
        urllib.parse.quote(p.query, safe="/?&=%+:@,;~*'()!"), p.fragment))


def preleva(u, dest):
    """Scarica, dopo aver verificato robots.txt e con la pausa di protocollo.
    Solleva Vietato se il percorso e' escluso o non verificabile."""
    ok, motivo = permesso(u)
    if not ok:
        raise Vietato(motivo)
    req = urllib.request.Request(normalizza(u), headers={
        'User-Agent': UA, 'From': CONTATTO})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            dati = r.read(60 * 1024 * 1024)
            ctype = (r.headers.get('Content-Type') or '').lower()
    finally:
        time.sleep(PAUSA)
    with open(dest, 'wb') as fh:
        fh.write(dati)
    return dati, ctype


class Vietato(Exception):
    """Il protocollo dice di non scaricare. Non e' un errore di rete, e non
    si ritenta: si registra e si cerca l'atto altrove."""


def estrai(pdf):
    """Caratteri estraibili con pdftotext, provando -layout poi -raw."""
    migliore = ''
    for modo in ('-layout', '-raw'):
        txt = pdf + modo + '.txt'
        try:
            subprocess.run(['pdftotext', modo, pdf, txt],
                           capture_output=True, timeout=120)
        except (OSError, subprocess.SubprocessError):
            continue
        if os.path.isfile(txt):
            t = io.open(txt, encoding='utf-8', errors='replace').read()
            if len(t.strip()) > len(migliore.strip()):
                migliore = t
    return migliore


def ocr(pdf, dest, pagine=12):
    ps = os.path.join(BASE, 'scripts', 'ocr.ps1')
    r = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass',
                        '-File', ps, '-In', pdf, '-Out', dest,
                        '-MaxPagine', str(pagine)],
                       capture_output=True, text=True, timeout=900)
    if os.path.isfile(dest):
        return io.open(dest, encoding='utf-8', errors='replace').read()
    return ''


def main():
    solo_test = '--solo-test' in sys.argv
    if not os.path.isdir(STAGING):
        os.makedirs(STAGING)

    casi = []
    for p in sorted(glob.glob(os.path.join(BASE, 'raccolta', '*.json'))):
        with io.open(p, encoding='utf-8') as fh:
            d = json.load(fh)
        for u in (d.get('delibera_url') or '').split('|'):
            u = u.strip()
            if u.lower().startswith('http'):
                casi.append((str(d.get('id_comune', '')).zfill(6),
                             d.get('comune'), d.get('delibera_stato'), u))

    print('URL di delibere da controllare: %d' % len(casi))
    righe = ['# Passata OCR sulle delibere', '',
             'Generato da `scripts/ocr_delibere.py`. Soglia di estraibilita: '
             '%d caratteri.' % SOGLIA, '',
             '| Comune | esito | caratteri da pdftotext | dopo OCR | nota |',
             '|---|---|---|---|---|']
    fatti = []
    for cid, com, stato, u in casi:
        base = re.sub(r'[^A-Za-z0-9]+', '-', '%s_%s' % (cid, u))[-70:]
        dest = os.path.join(STAGING, base + '.bin')
        try:
            dati, ctype = preleva(u, dest)
        except Vietato as e:
            # ⚠️ NON e' un dato sul comune e non produce nr: e' il protocollo
            # che ci ferma, e per R11 va distinto da un documento assente.
            print('  -- %-16s NON SCARICATO: %s' % (com, e))
            righe.append('| %s | non scaricato (protocollo) | — | — | %s |'
                         % (com, e))
            continue
        except Exception as e:
            print('  !! %-16s %s' % (com, type(e).__name__))
            righe.append('| %s | non scaricabile | — | — | %s |'
                         % (com, type(e).__name__))
            continue
        if not (dati[:4] == b'%PDF' or 'pdf' in ctype):
            righe.append('| %s | non e un PDF | — | — | pagina HTML: '
                         'l\'atto va raggiunto da li |' % com)
            print('  -- %-16s non PDF (%s)' % (com, ctype[:30]))
            continue
        pdf = dest + '.pdf'
        os.replace(dest, pdf)
        testo = estrai(pdf)
        n = len(testo.strip())
        if n >= SOGLIA:
            righe.append('| %s | nativo | %d | — | gia leggibile |' % (com, n))
            print('  ok %-16s nativo, %d caratteri' % (com, n))
            continue
        print('  OCR %-16s solo %d caratteri da pdftotext...' % (com, n))
        if solo_test:
            righe.append('| %s | **da OCR** | %d | (non eseguito) | |' % (com, n))
            continue
        t = ocr(pdf, os.path.join(STAGING, base + '.ocr.txt'))
        m = len(t.strip())
        esito = '**OCR riuscito**' if m > max(n, SOGLIA) else 'OCR senza esito'
        righe.append('| %s | %s | %d | **%d** | %s |' % (
            com, esito, n, m, 'da leggere' if m > n else 'illeggibile anche con OCR'))
        if m > n:
            fatti.append((cid, com, os.path.join(STAGING, base + '.ocr.txt'), m))

    righe += ['', '## Testi OCR prodotti', '']
    if fatti:
        for cid, com, path, m in fatti:
            righe.append('- **%s** (%s): `%s` — %d caratteri' % (com, cid, path, m))
        righe += ['', 'Vanno **letti** per estrarne l\'istruttoria e i soggetti '
                  'consultati. L\'OCR sbaglia su nomi propri, cifre e parti '
                  'manoscritte: le citazioni letterali richiedono un riscontro '
                  'visivo prima di finire nel paper.']
    else:
        righe.append('Nessuno.')

    if not os.path.isdir(os.path.dirname(OUT)):
        os.makedirs(os.path.dirname(OUT))
    io.open(OUT, 'w', encoding='utf-8').write('\n'.join(righe) + '\n')
    print('\nReferto: %s' % OUT)
    print('OCR riusciti: %d' % len(fatti))


if __name__ == '__main__':
    main()
