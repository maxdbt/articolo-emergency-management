# -*- coding: utf-8 -*-
"""
Prelievo conforme per il pilota materiali/tecnologie (pilota/PROTOCOLLO_v0.1.md).

OGNI accesso a un sito durante il pilota passa da qui, perche' il vincolo del
§5 del protocollo -- robots.txt prima di ogni richiesta, ~1 richiesta al
secondo per host, From dichiarato, due tentativi -- deve stare nel codice e
non nelle istruzioni: scarica.py e snapshot.py lo violavano entrambi quando
stava solo nelle istruzioni.

Per ogni URL:
  - verifica robots.txt (regole '*' e degli agenti Claude, audit_robots.py);
    escluso o non verificabile -> NESSUNA richiesta, esito registrato;
  - rispetta il ritmo per host anche fra processi paralleli (pilota/_ritmo/);
  - salva la copia in pilota/archivio/<comune>/ con sha256 e data in _index.csv;
  - stampa titolo, testo visibile (troncato) e link, per chi sta esplorando.

Uso:
    python -I scripts/pilota_preleva.py --comune Trento URL
    python -I scripts/pilota_preleva.py --comune Trento --link "protezione|emergenz" URL
    python -I scripts/pilota_preleva.py --comune Trento --sitemap https://www.comune.trento.it
"""
import argparse
import csv
import datetime
import hashlib
import html
import html.parser
import io
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_robots as _rb

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PILOTA = os.path.join(BASE, 'pilota')
RITMO = os.path.join(PILOTA, '_ritmo')

UA = ('Ricerca-accademica-piani-emergenza/1.0 '
      '(censimento inclusivita piani di protezione civile; contatto: max.dbt@gmail.com)')
CONTATTO = 'max.dbt@gmail.com'
TIMEOUT = 30
PAUSA = 1.1
TENTATIVI = 2
MAX_BYTES = 40 * 1024 * 1024

_cache_robots = {}


def sicuro(url):
    """Codifica spazi e caratteri non ASCII: a Caserta 34 link con spazi
    finivano come InvalidURL, un difetto nostro registrato come ostacolo."""
    return urllib.parse.quote(url.strip(), safe=":/?#[]@!$&'()*+,;=%~")


def permesso(url):
    """(consentito, motivo). Senza robots.txt leggibile non si procede."""
    url = sicuro(url)
    parti = urllib.parse.urlsplit(url)
    host = parti.netloc
    if host not in _cache_robots:
        attendi(host)
        _cache_robots[host] = _rb.scarica_robots(host)
    testo, nota = _cache_robots[host]
    if testo is None:
        return False, 'robots_non_verificabile (%s)' % nota
    percorso = parti.path or '/'
    if parti.query:
        percorso += '?' + parti.query
    ok, regola = _rb.consentito(_rb.regole(testo), percorso)
    return (True, '') if ok else (False, 'robots_blocco (regola: %s)' % (regola or '/'))


def attendi(host):
    """Ritmo per host condiviso fra processi: un file con l'ultimo istante,
    protetto da un lucchetto O_EXCL. Un lucchetto orfano oltre 30 s si rompe."""
    os.makedirs(RITMO, exist_ok=True)
    nome = re.sub(r'[^A-Za-z0-9.-]', '_', host)
    lock = os.path.join(RITMO, nome + '.lock')
    stamp = os.path.join(RITMO, nome + '.t')
    while True:
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.close(fd)
            break
        except FileExistsError:
            try:
                if time.time() - os.path.getmtime(lock) > 30:
                    os.remove(lock)
            except OSError:
                pass
            time.sleep(0.2)
    try:
        try:
            with open(stamp) as fh:
                ultimo = float(fh.read().strip() or 0)
        except (OSError, ValueError):
            ultimo = 0
        resto = PAUSA - (time.time() - ultimo)
        if resto > 0:
            time.sleep(resto)
        with open(stamp, 'w') as fh:
            fh.write(str(time.time()))
    finally:
        try:
            os.remove(lock)
        except OSError:
            pass


def preleva(url):
    """(http, ctype, dati o None, errore, url_finale)."""
    errore = ''
    url = sicuro(url)
    for tentativo in range(TENTATIVI):
        attendi(urllib.parse.urlsplit(url).netloc)
        req = urllib.request.Request(url, headers={
            'User-Agent': UA, 'From': CONTATTO,
            'Accept': 'text/html,application/xhtml+xml,application/pdf,*/*'})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                ctype = r.headers.get('Content-Type', '')
                dati = r.read(MAX_BYTES + 1)
                if len(dati) > MAX_BYTES:
                    return r.status, ctype, None, 'troppo_grande', r.geturl()
                return r.status, ctype, dati, '', r.geturl()
        except urllib.error.HTTPError as e:
            # un 4xx non cambia al secondo tentativo: non si insiste
            ctype = e.headers.get('Content-Type', '') if e.headers else ''
            if e.code < 500:
                return e.code, ctype, None, 'HTTP %d' % e.code, url
            errore = 'HTTP %d' % e.code
        except Exception as e:
            errore = type(e).__name__
    return 0, '', None, errore, url


class Testo(html.parser.HTMLParser):
    SALTA = {'script', 'style', 'noscript', 'svg'}

    def __init__(self, base):
        super().__init__(convert_charrefs=True)
        self.base, self.parti, self.link, self.titolo = base, [], [], ''
        self._salta, self._in_titolo, self._a = 0, False, None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.SALTA:
            self._salta += 1
        elif tag == 'title':
            self._in_titolo = True
        elif tag == 'a' and a.get('href'):
            self._a = [urllib.parse.urljoin(self.base, a['href']), '']
        elif tag in ('iframe', 'video', 'source', 'embed') and a.get('src'):
            self.link.append((urllib.parse.urljoin(self.base, a['src']), '[%s]' % tag))
        if tag in ('p', 'br', 'div', 'li', 'h1', 'h2', 'h3', 'h4', 'tr'):
            self.parti.append('\n')

    def handle_endtag(self, tag):
        if tag in self.SALTA and self._salta:
            self._salta -= 1
        elif tag == 'title':
            self._in_titolo = False
        elif tag == 'a' and self._a:
            self.link.append((self._a[0], ' '.join(self._a[1].split())))
            self._a = None

    def handle_data(self, d):
        if self._salta:
            return
        if self._in_titolo:
            self.titolo += d
        self.parti.append(d)
        if self._a is not None:
            self._a[1] += d


def testo_pdf(dati):
    try:
        import pypdf
        r = pypdf.PdfReader(io.BytesIO(dati))
        pagine = [(p.extract_text() or '') for p in r.pages[:15]]
        return len(r.pages), '\n'.join(pagine)
    except Exception as e:
        return 0, '[pdf non leggibile: %s]' % type(e).__name__


def testo_office(dati):
    """Testo di .docx/.pptx/.ppsx/.odt/.odp: sono archivi zip di XML. Lo
    strumento stampava il binario grezzo (segnalato dal lotto C della prova v0.2)."""
    import zipfile
    try:
        z = zipfile.ZipFile(io.BytesIO(dati))
    except Exception:
        return ''
    parti = []
    nomi = sorted(n for n in z.namelist() if re.match(
        r'(word/document|ppt/slides/slide\d+|content)\.xml$', n))
    for n in sorted(nomi, key=lambda x: int(re.sub(r'\D', '', x) or 0)):
        x = z.read(n).decode('utf-8', 'replace')
        x = re.sub(r'</(a:p|w:p|text:p|text:h)>', '\n', x)
        parti.append(re.sub(r'<[^>]+>', '', x))
    return html.unescape('\n'.join(parti)).strip()


def estensione(ctype, url):
    ct = (ctype or '').lower()
    for k, e in (('html', '.html'), ('pdf', '.pdf'), ('xml', '.xml'), ('json', '.json')):
        if k in ct:
            return e
    m = re.search(r'\.([A-Za-z0-9]{2,5})(?:[?#]|$)', urllib.parse.urlsplit(url).path)
    return '.' + m.group(1).lower() if m else '.bin'


def registra(comune, riga):
    cart = os.path.join(PILOTA, 'archivio', comune)
    os.makedirs(cart, exist_ok=True)
    idx = os.path.join(cart, '_index.csv')
    nuovo = not os.path.exists(idx)
    with io.open(idx, 'a', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh, delimiter=';')
        if nuovo:
            w.writerow(['data', 'url', 'url_finale', 'esito', 'http', 'bytes', 'sha256', 'file'])
        w.writerow(riga)


def main():
    # la console di Windows non e' UTF-8: senza questo chi legge l'output
    # vede «men�» e non sa se il guasto e' nella pagina o nel terminale
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser()
    ap.add_argument('url')
    ap.add_argument('--comune', required=True)
    ap.add_argument('--link', default='', help='regex: stampa solo i link il cui url o testo corrisponde')
    ap.add_argument('--max-testo', type=int, default=4000)
    ap.add_argument('--sitemap', action='store_true', help='url = radice del sito; legge /sitemap.xml')
    a = ap.parse_args()

    comune = re.sub(r'[^A-Za-z0-9_-]', '_', a.comune)
    url = a.url.strip()
    if a.sitemap:
        url = url.rstrip('/') + '/sitemap.xml'
    ora = datetime.datetime.now().isoformat(timespec='seconds')

    ok, motivo = permesso(url)
    if not ok:
        registra(comune, [ora, url, '', motivo, '', '', '', ''])
        print('BLOCCATO:', motivo, '— nessuna richiesta inviata a', url)
        return 2

    http, ctype, dati, errore, finale = preleva(url)
    if dati is None:
        registra(comune, [ora, url, finale, errore or 'vuoto', http, '', '', ''])
        print('ERRORE:', http, errore, url)
        return 1

    sha = hashlib.sha256(dati).hexdigest()
    # il formato lo decide il contenuto, non l'intestazione: con un Content-Type
    # 'force-download' un PDF veniva stampato come byte grezzi (segnalato dal
    # lotto Genova-Parma-Pisa del pilota)
    ext = '.pdf' if dati[:5] == b'%PDF-' else estensione(ctype, finale)
    nome = sha[:12] + '_' + re.sub(r'[^A-Za-z0-9._-]+', '-', urllib.parse.urlsplit(finale).path)[-60:].strip('-')
    if not nome.endswith(ext):
        nome += ext
    cart = os.path.join(PILOTA, 'archivio', comune)
    os.makedirs(cart, exist_ok=True)
    with open(os.path.join(cart, nome), 'wb') as fh:
        fh.write(dati)
    registra(comune, [ora, url, finale, 'ok', http, len(dati), sha, nome])

    print('OK', http, ctype, len(dati), 'byte  sha256', sha[:16], ' ->', 'pilota/archivio/%s/%s' % (comune, nome))
    if finale != url:
        print('REDIRECT ->', finale)
    if ext == '.pdf':
        n, t = testo_pdf(dati)
        print('PDF, pagine:', n)
        print(t[:a.max_testo])
        return 0
    if dati[:2] == b'PK':
        t = testo_office(dati)
        print('ARCHIVIO OFFICE/ODF, testo estratto (%d caratteri):' % len(t))
        print(t[:a.max_testo])
        return 0
    s = dati.decode('utf-8', errors='replace')
    if a.sitemap or ext == '.xml':
        locs = re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', s)
        filtro = re.compile(a.link, re.I) if a.link else None
        sel = [u for u in locs if not filtro or filtro.search(u)]
        print('SITEMAP: %d url, %d selezionati' % (len(locs), len(sel)))
        for u in sel[:400]:
            print('  ', u)
        return 0
    p = Testo(finale)
    try:
        p.feed(s)
    except Exception:
        pass
    print('TITOLO:', ' '.join(p.titolo.split()))
    testo = re.sub(r'\n\s*\n+', '\n', ''.join(p.parti))
    testo = re.sub(r'[ \t]+', ' ', testo).strip()
    print('--- TESTO (%d caratteri, troncato a %d) ---' % (len(testo), a.max_testo))
    print(testo[:a.max_testo])
    filtro = re.compile(a.link, re.I) if a.link else None
    visti, righe = set(), []
    for u, t in p.link:
        if u in visti or u.startswith(('mailto:', 'tel:', 'javascript:')):
            continue
        visti.add(u)
        if filtro and not (filtro.search(u) or filtro.search(t)):
            continue
        righe.append('  %s  | %s' % (u, t[:80]))
    print('--- LINK (%d%s) ---' % (len(righe), ', filtrati' if filtro else ''))
    print('\n'.join(righe[:300]))
    return 0


if __name__ == '__main__':
    sys.exit(main())
