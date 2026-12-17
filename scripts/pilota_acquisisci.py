# -*- coding: utf-8 -*-
"""Acquisizione dei documenti degli artefatti del pilota (domanda 3).

Uso:
    python -I scripts/pilota_acquisisci.py --gruppo post --dry-run
    python -I scripts/pilota_acquisisci.py --gruppo post
    python -I scripts/pilota_acquisisci.py --comune Lucca

PERCHE' ESISTE. `scripts/scarica.py` legge `raccolta/*.json` (`piano_file_elenco`,
`materiali_elenco`): acquisisce i documenti della FASE 1 e li mette in `piani/` e
`materiali/`. Gli artefatti della domanda 3 — i 1093 record di
`pilota/materiali_v034/*.json` — non sono nel suo input, e non lo sono mai stati: la
loro acquisizione passa da `pilota/archivio/<Comune>/_index.csv`, dove ogni prelievo
e' registrato con URL, esito, byte e sha256. Questo script riprende quella strada per
gli artefatti che nell'indice non hanno un hash, cioe' quelli di cui non abbiamo una
copia locale.

Decisione dell'utente del 08/12/2026: riacquisire i soli comuni con piano POSTERIORE
al decreto del 10/03/2025 (`piano_pre_post_2025 == post` in `censimento_fase1.csv`).

LE REGOLE DEL PROTOCOLLO, QUI DENTRO (CLAUDE.md, regola 2):
- `robots.txt` si verifica PRIMA di ogni host. Se il percorso e' escluso non si
  procede e si registra `robots_blocco`. Se il `robots.txt` non e' raggiungibile vale
  come divieto (`robots_non_verificabile`), come fa il resto del progetto.
- Non si cambia user-agent, non si usano alias dell'host, non si aggirano i blocchi.
  Un artefatto gia' registrato come `robots_*` non si ritenta.
- Una richiesta al secondo per host, timeout espliciti, due tentativi poi si passa
  oltre.
- I video di YouTube non si scaricano: non sono documenti e il loro prelievo non e'
  previsto dal protocollo. Restano documentati da URL e dalla verifica umana.
- L'estensione non si indovina dall'URL: la decide il `Content-Type` ricevuto.
- I JSON dei codificatori NON si toccano: qui si scrive solo in `pilota/archivio/`.

CONTATTO. Il protocollo vuole che ci presentiamo con un indirizzo (`From:`). Questo
script lo invia solo se la persona lo mette lei in `EM_CONTATTO`; senza quella
variabile si invia un nome di client generico e nessun indirizzo.
"""
import argparse
import csv
import datetime
import glob
import hashlib
import io
import json
import os
import re
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PILOTA = os.path.join(BASE, 'pilota')
DIR = os.path.join(PILOTA, 'materiali_v034')
ARCHIVIO = os.path.join(PILOTA, 'archivio')
CENSIMENTO = os.path.join(BASE, 'censimento_fase1.csv')

UA = 'articolo-emergency-management/1.0 (ricerca accademica; robots.txt rispettato)'
# I nomi con cui un sito puo' vietare un agente Claude. Siamo uno di questi: se il
# robots.txt ne vieta uno, il divieto vale per noi anche quando `User-agent: *` passa.
AGENTI = ['ClaudeBot', 'anthropic-ai', 'Claude-SearchBot', 'Claude-User', 'Claude-Web']
PAUSA = 1.0
TIMEOUT = 30
TENTATIVI = 2
TETTO_FILE = 150 * 1024 * 1024
VIDEO = re.compile(r'youtube\.com|youtu\.be|vimeo\.com', re.I)
INTESTAZIONI = ['data', 'url', 'url_finale', 'esito', 'http', 'bytes', 'sha256', 'file']

EXT = {
    'application/pdf': '.pdf',
    'text/html': '.html',
    'application/xhtml+xml': '.html',
    'text/plain': '.txt',
    'application/msword': '.doc',
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document': '.docx',
    'application/vnd.ms-excel': '.xls',
    'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': '.xlsx',
    'application/vnd.ms-powerpoint': '.ppt',
    'application/vnd.openxmlformats-officedocument.presentationml.presentation': '.pptx',
    'image/jpeg': '.jpg',
    'image/png': '.png',
    'image/gif': '.gif',
    'image/webp': '.webp',
    'application/zip': '.zip',
    'application/xml': '.xml',
    'text/xml': '.xml',
    'application/json': '.json',
    'video/mp4': '.mp4',
    'video/quicktime': '.mov',
    'video/x-msvideo': '.avi',
    'audio/mpeg': '.mp3',
    'application/rss+xml': '.rss.xml',
    'application/octet-stream': '.bin',
}

# Niente caratteri fuori da cp1252 nei messaggi: la console di Windows non li
# codifica e il processo muore a meta' lavoro. E' gia' costato un'esecuzione.
ATT = 'ATTENZIONE:'


def norm(s):
    s = unicodedata.normalize('NFKD', s or '')
    return ''.join(c for c in s.lower() if c.isalnum())


def slug(s, n=48):
    s = unicodedata.normalize('NFKD', s or '')
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r'[^A-Za-z0-9]+', '_', s).strip('_')
    return (s[:n] or 'documento')


def cartella(comune):
    """La cartella del comune nell'archivio, con il nome che ha GIA'.

    La convenzione del pilota non toglie gli accenti, li sostituisce: Forli' e'
    `Forl_`. Il mio slug, che decompone e toglie i segni, darebbe `Forli` e
    spaccherebbe in due l'indice di quel comune senza che nessuno se ne accorga.
    Quindi: si cerca la cartella che esiste, e solo se non c'e' si crea.
    """
    c1 = re.sub(r'[^A-Za-z0-9]+', '_', comune or '')
    for nome in (c1, slug(comune, 64)):
        if os.path.isdir(os.path.join(ARCHIVIO, nome)):
            return nome
    print('   %s %s: nessuna cartella nell\'archivio, la creo come %s' % (ATT, comune, c1))
    return c1


def intestazioni():
    """Chi siamo. L'indirizzo solo se la persona lo mette lei in EM_CONTATTO."""
    h = {'User-Agent': UA, 'Accept': '*/*'}
    contatto = os.environ.get('EM_CONTATTO', '').strip()
    if contatto:
        h['From'] = contatto
    return h


class Robots(object):
    """Una verifica per host, tenuta in memoria. Irraggiungibile = divieto."""

    def __init__(self):
        self.cache = {}

    def permesso(self, url):
        p = urllib.parse.urlparse(url)
        chiave = (p.scheme, p.netloc)
        if chiave not in self.cache:
            self.cache[chiave] = self._leggi('%s://%s/robots.txt' % chiave)
        rp, nota = self.cache[chiave]
        if rp is None:
            return False, nota
        # CLAUDE.md, regola 2: il percorso e' escluso anche «per esclusione nominale
        # di un agente Claude», e NON si cambia user-agent per sfuggirgli. Siamo un
        # agente Claude: se il sito vieta uno di questi nomi, il divieto vale per noi,
        # qualunque stringa mandi questo script. Senza questo controllo il mio
        # user-agent generico scavalcava in silenzio i siti che bloccano
        # `ClaudeBot`/`anthropic-ai` ma lasciano passare `*` — ed e' la terza volta che
        # questo difetto compare nel progetto (difetti 59, e prima gli script di
        # acquisizione e di snapshot).
        for agente in AGENTI:
            if not rp.can_fetch(agente, url):
                return False, 'robots_blocco (nome: %s)' % agente
        if rp.can_fetch(UA, url) and rp.can_fetch('*', url):
            return True, ''
        return False, 'robots_blocco'

    def _leggi(self, url):
        req = urllib.request.Request(url, headers=intestazioni())
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                testo = r.read(512 * 1024).decode('utf-8', 'replace')
            rp = urllib.robotparser.RobotFileParser()
            rp.parse(testo.splitlines())
            time.sleep(PAUSA)
            return rp, ''
        except urllib.error.HTTPError as e:
            time.sleep(PAUSA)
            if e.code in (401, 403):
                return None, 'robots_non_verificabile (HTTP %d: divieto)' % e.code
            if e.code == 404:
                rp = urllib.robotparser.RobotFileParser()
                rp.parse([])            # nessun robots.txt = nessun divieto
                return rp, ''
            return None, 'robots_non_verificabile (HTTP %d: irraggiungibile, divieto)' % e.code
        except Exception as e:
            time.sleep(PAUSA)
            return None, 'robots_non_verificabile (%s: divieto)' % type(e).__name__


def bersagli(gruppo, solo_comune):
    """Gli artefatti senza copia locale, con il motivo di ogni esclusione."""
    idx = {}
    for p in glob.glob(os.path.join(ARCHIVIO, '*', '_index.csv')):
        cart = os.path.dirname(p)
        com = norm(os.path.basename(cart))
        d = idx.setdefault(com, {})
        for r in csv.DictReader(io.open(p, encoding='utf-8-sig'), delimiter=';'):
            # Un hash nell'indice prova che il documento E' STATO scaricato, non che il
            # file sia ancora qui: i byte presi in sessione cloud se ne sono andati con
            # il container, gli indici no. La copia c'e' solo se il file c'e' (difetto
            # 61). La riga con il file in carne e ossa ha la precedenza sulle altre.
            r['_su_disco'] = bool(r.get('file')) and os.path.isfile(
                os.path.join(cart, r['file']))
            u = (r['url'] or '').strip()
            v = d.get(u)
            if v is None or (r['_su_disco'] and not v.get('_su_disco')):
                d[u] = r
    pp = {}
    for r in csv.DictReader(io.open(CENSIMENTO, encoding='utf-8-sig'), delimiter=';'):
        pp[norm(r['comune'])] = r.get('piano_pre_post_2025', '')
    da, scarti = [], []
    for p in sorted(glob.glob(os.path.join(DIR, '*.json'))):
        d = json.load(io.open(p, encoding='utf-8'))
        k = norm(d['comune'])
        if solo_comune and k != norm(solo_comune):
            continue
        if gruppo and pp.get(k) != gruppo:
            continue
        for i, a in enumerate(d.get('artefatti') or []):
            u = (a.get('url') or '').strip()
            r = idx.get(k, {}).get(u)
            if r and r.get('_su_disco'):
                scarti.append((d['comune'], u, 'copia locale gia presente'))
                continue
            if VIDEO.search(u):
                scarti.append((d['comune'], u, 'video: non si scarica'))
                continue
            if not re.match(r'^https?://\S+$', u):
                scarti.append((d['comune'], u, 'url non pulito nel JSON: non si indovina'))
                continue
            if 'robots' in (r or {}).get('esito', ''):
                scarti.append((d['comune'], u, 'robots: non si ritenta'))
                continue
            da.append({'comune': d['comune'], 'indice': i, 'url': u,
                       'titolo': a.get('titolo'), 'tipo': a.get('tipo')})
    return da, scarti


def scrivi(cart, riga):
    """Una riga nell'indice del comune, appesa subito dopo il prelievo."""
    d = os.path.join(ARCHIVIO, cart)
    if not os.path.isdir(d):
        os.makedirs(d)
    p = os.path.join(d, '_index.csv')
    nuovo = not os.path.exists(p)
    with io.open(p, 'a', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=INTESTAZIONI, delimiter=';',
                           lineterminator='\n')
        if nuovo:
            w.writeheader()
        w.writerow(riga)


def preleva(url):
    """(esito, http, byte, content_type, url_finale). Due tentativi, poi si passa."""
    ultimo = ''
    for t in range(TENTATIVI):
        req = urllib.request.Request(url, headers=intestazioni())
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                dati = r.read(TETTO_FILE + 1)
                if len(dati) > TETTO_FILE:
                    return 'troppo_grande', r.status, None, '', r.url
                return 'ok', r.status, dati, (r.headers.get('Content-Type') or ''), r.url
        except urllib.error.HTTPError as e:
            ultimo = 'HTTP %d' % e.code
            if e.code in (404, 410, 403, 401):
                return ultimo, e.code, None, '', url
        except Exception as e:
            ultimo = type(e).__name__
        if t + 1 < TENTATIVI:
            time.sleep(PAUSA * 2)
    return ultimo or 'errore', '', None, '', url


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--gruppo', default='post', help="post, pre, o '' per tutti")
    ap.add_argument('--comune', default='')
    ap.add_argument('--dry-run', action='store_true')
    arg = ap.parse_args()

    da, scarti = bersagli(arg.gruppo, arg.comune)
    import collections
    print('Da acquisire: %d artefatti in %d comuni, su %d host.'
          % (len(da), len({b['comune'] for b in da}),
             len({urllib.parse.urlparse(b['url']).netloc for b in da})))
    for motivo, n in collections.Counter(m for _, _, m in scarti).most_common():
        print('  esclusi, %-38s %d' % (motivo, n))
    if arg.dry_run:
        for b in da:
            print('   %-12s %s' % (b['comune'], b['url'][:110]))
        return

    rob = Robots()
    ultimo_host = {}
    esiti = collections.Counter()
    nuove = collections.defaultdict(list)
    for b in da:
        host = urllib.parse.urlparse(b['url']).netloc
        attesa = PAUSA - (time.time() - ultimo_host.get(host, 0))
        if attesa > 0:
            time.sleep(attesa)
        ok, nota = rob.permesso(b['url'])
        ultimo_host[host] = time.time()
        riga = {'data': datetime.datetime.now().replace(microsecond=0).isoformat(),
                'url': b['url'], 'url_finale': '', 'esito': '', 'http': '',
                'bytes': '', 'sha256': '', 'file': ''}
        if not ok:
            riga['esito'] = nota or 'robots_blocco'
            esiti[riga['esito'].split(' (')[0]] += 1
        else:
            esito, http, dati, ctype, finale = preleva(b['url'])
            ultimo_host[host] = time.time()
            riga.update({'esito': esito, 'http': http, 'url_finale': finale})
            esiti[esito] += 1
            if esito == 'ok' and dati is not None:
                h = hashlib.sha256(dati).hexdigest()
                base = ctype.split(';')[0].strip().lower()
                ext = EXT.get(base, '.bin')
                nome = '%s_%s%s' % (h[:12], slug(b['titolo'] or b['tipo']), ext)
                cart = os.path.join(ARCHIVIO, cartella(b['comune']))
                if not os.path.isdir(cart):
                    os.makedirs(cart)
                io.open(os.path.join(cart, nome), 'wb').write(dati)
                riga.update({'bytes': len(dati), 'sha256': h, 'file': nome})
                if base not in EXT:
                    print('   %s %s: Content-Type non mappato (%s), salvato come .bin'
                          % (ATT, b['comune'], base))
        print('   %-12s %-34s %s' % (b['comune'], riga['esito'][:34], b['url'][:70]))
        # La riga si scrive SUBITO, non a fine lotto: se il processo muore a meta'
        # non restano byte su disco senza il loro record. Lezione gia' pagata.
        scrivi(cartella(b['comune']), riga)
        nuove[cartella(b['comune'])].append(riga)

    print('\nEsiti: %s' % dict(esiti))
    print('Indici aggiornati: %d (%s)' % (len(nuove), ', '.join(sorted(nuove))))


if __name__ == '__main__':
    main()
