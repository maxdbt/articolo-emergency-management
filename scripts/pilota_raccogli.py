# -*- coding: utf-8 -*-
"""
Raccolta meccanica del protocollo v0.2 (pilota/PROTOCOLLO_v0.2.md §1).

Nel pilota v0.1 gli agenti navigavano i siti da se': la maggior parte del
lavoro era meccanica, e due lotti su quattro si sono fermati per limiti
tecnici. Qui la parte meccanica e' di uno script deterministico, ripetibile e
uguale per tutti i comuni; l'agente legge il dossier e giudica.

Per ogni comune:
  C1  sitemap (anche gli indici e le Sitemap: di robots.txt), filtrata per
      parole chiave, poi esplorazione della sezione di protezione civile
      fino a PROFONDITA livelli e MAX_PAGINE richieste, solo link pertinenti
      sullo stesso sito; i PDF si aprono e se ne misura il testo estraibile;
  C7  le 12 query del protocollo via Brave Search API (si riusano le risposte
      gia' salvate in pilota/ricerca/); si aprono i risultati sul sito del
      comune, gli altri si elencano;
  C2  due ricerche YouTube Data API + i video incorporati nelle pagine;
      per ogni video la traccia di sottotitoli (che NON dice nulla di quelli
      impressi: protocollo v0.2 §3).
Ogni richiesta a un sito passa da pilota_preleva (robots.txt, ritmo per host,
From, due tentativi). Le chiavi si leggono da BRAVE_API_KEY e YOUTUBE_API_KEY.

Uscita: pilota/dossier/<Comune>.json (grezzo) e <Comune>.md (per l'agente).
Nel dossier non entrano i frammenti che nominano aree di emergenza (regola 3
del CLAUDE.md: i loro indirizzi non si riportano).

Uso:
    BRAVE_API_KEY=... YOUTUBE_API_KEY=... python -I scripts/pilota_raccogli.py Cagliari [Trento ...]
"""
import collections
import datetime
import glob
import hashlib
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pilota_preleva as pp
import pilota_cerca as pc

BASE = pp.BASE
PILOTA = pp.PILOTA
USCITA = os.path.join(PILOTA, 'dossier')
PROFONDITA = 3
MAX_PAGINE = 80
MAX_SITEMAP = 25

# host dei siti comunali che i record di Fase 1 non permettono di ricavare,
# o dove il piu' frequente non e' il portale (Milano: servizicrm)
# (gli undici senza portale nei record sono scritti a mano: se robots.txt non
# risponde, il dossier lo dice e l'host va corretto qui)
HOST = {
    'Milano': 'www.comune.milano.it',
    'Andria': 'www.comune.andria.bt.it', 'Chieti': 'www.comune.chieti.it',
    'Cuneo': 'www.comune.cuneo.it', 'Fermo': 'www.comune.fermo.it',
    'Grosseto': 'www.comune.grosseto.it', 'Imperia': 'www.comune.imperia.it',
    'Monza': 'www.comune.monza.it', 'Taranto': 'www.comune.taranto.it',
    'Teramo': 'www.comune.teramo.it', 'Trieste': 'www.comune.trieste.it',
    'Varese': 'www.comune.varese.it',
    # qui il piu' frequente nei record e' un sottosito (atti, consiglio, SIT)
    'Prato': 'www.comune.prato.it', 'Cremona': 'www.comune.cremona.it',
    'Massa': 'www.comune.massa.ms.it', 'Benevento': 'www.comune.benevento.it',
    'Torino': 'www.comune.torino.it', 'Firenze': 'www.comune.fi.it',
}

PERTINENTE = re.compile(
    r'protezion\w*[-_ ]?civil|emergenz|allert|allarm|rischi|evacuaz|autoprotez|vademecum|opuscol|'
    r'pianificazione[-_ ]?di[-_ ]?emergenza|piano[-_ ]?(comunale[-_ ]?)?di[-_ ]?protezione|'
    # niente 'disabil', 'sord', 'ciechi': aprivano le pagine dei servizi sociali,
    # che non sono materiali sull'emergenza (prova su Trento, un terzo del dossier)
    r'\blis\b|lingua[-_ ]dei[-_ ]segni|'
    r'alluvion|terremot|sism|incendi|ondat\w*[-_ ]di[-_ ]calore|io[-_ ]?non[-_ ]?rischio', re.I)
ACCESSIBILE = re.compile(
    r'\bLIS\b|lingua (italiana )?dei segni|sottotitol|audiodescri|\bsord[oiae]\b|non udent|ipoudent|'
    r'non vedent|ipovedent|\bciech[ie]\b|\bcieco\b|braille|easy[- ]to[- ]read|facile da leggere|'
    r'linguaggio (semplice|facile)|\bCAA\b|comunicazione aumentativa|simbol[io] (pittografic|wls)|'
    r'disabilit|non autosufficien|fragil|bisogni specifici|specifiche necessit', re.I)
EMERGENZA = re.compile(r'protezion\w* civil|emergenz|allert|allarm|evacuaz|calamit|'
                       r'rischio (idro|sismic|incend|alluvion)|autoprotez|io non rischio', re.I)
ALLERTA = re.compile(r'allert\w*|\bSMS\b|telegram|whatsapp|\bapp\b|iscri(viti|zione|versi)|'
                     r'notific|chiamat\w* vocal|it-?alert', re.I)
AREE = re.compile(r'aree? di (attesa|accoglienza|ammassamento|ricovero|raccolta)|'
                  r'punt[oi] di (raccolta|attesa)', re.I)
DOC = re.compile(r'\.(pdf|docx?|odt|pptx?|jpe?g|png)(?:[?#]|$)', re.I)
SOCIAL = re.compile(r'(facebook|instagram|twitter|x|tiktok|linkedin|threads)\.com$', re.I)
NON_HTML = re.compile(r'\.(zip|rar|7z|xlsx?|ods|csv|kmz|kml|shp|dwg|mp4|mp3|avi|mov)(?:[?#]|$)', re.I)


# ---------------------------------------------------------------- host

def host_da_raccolta(comune):
    """Il portale comunale dai record di Fase 1: l'host piu' frequente che
    contiene 'comune', esclusi trasparenza e albo."""
    for f in glob.glob(os.path.join(BASE, 'raccolta', '*.json')):
        d = json.load(io.open(f, encoding='utf-8'))
        if d.get('comune') != comune:
            continue
        conta = collections.Counter(
            urllib.parse.urlsplit(u).netloc.lower()
            for u in re.findall(r'https?://[^\s"\'<>]+', json.dumps(d, ensure_ascii=False)))
        buoni = [(n, h) for h, n in conta.items()
                 if 'comune' in h and not re.search(r'trasparen|albo|servizicrm|portale', h)]
        if buoni:
            # il portale www.comune.* prima di qualunque frequenza: a Prato il piu'
            # citato era pubblicazioneatti, a Parma il sottodominio della protezione civile
            buoni.sort(key=lambda x: (not x[1].startswith('www.comune.'), -x[0]))
            return buoni[0][1]
    return ''


def host_da_ricerca(comune, risposte):
    """Fallback: il primo dominio comune.* fra i risultati di C7 che nomini
    il comune nell'host."""
    chiave = re.sub(r'[^a-z]', '', comune.lower().split()[0].replace("'", ''))[:6]
    for r in risposte:
        h = urllib.parse.urlsplit(r.get('url', '')).netloc.lower()
        if 'comune' in h and chiave in h.replace('-', ''):
            return h
    return ''


# ---------------------------------------------------------------- accesso ai siti

class Sessione:
    def __init__(self, comune):
        self.comune = comune
        self.slug = re.sub(r'[^A-Za-z0-9_-]', '_', comune)
        self.richieste = 0
        self.ostacoli = []

    def apri(self, url):
        """dict con esito, testo, link, titolo, pdf. Passa da robots.txt."""
        ora = datetime.datetime.now().isoformat(timespec='seconds')
        ok, motivo = pp.permesso(url)
        if not ok:
            pp.registra(self.slug, [ora, url, '', motivo, '', '', '', ''])
            self.ostacoli.append({'url': url, 'esito': motivo})
            return {'url': url, 'esito': motivo}
        self.richieste += 1
        http, ctype, dati, errore, finale = pp.preleva(url)
        if dati is None:
            pp.registra(self.slug, [ora, url, finale, errore or 'vuoto', http, '', '', ''])
            self.ostacoli.append({'url': url, 'esito': errore or 'vuoto', 'http': http})
            return {'url': url, 'esito': errore or 'vuoto', 'http': http}
        sha = hashlib.sha256(dati).hexdigest()
        ext = '.pdf' if dati[:5] == b'%PDF-' else pp.estensione(ctype, finale)
        nome = sha[:12] + '_' + re.sub(r'[^A-Za-z0-9._-]+', '-',
                                       urllib.parse.urlsplit(finale).path)[-60:].strip('-')
        if not nome.endswith(ext):
            nome += ext
        cart = os.path.join(PILOTA, 'archivio', self.slug)
        os.makedirs(cart, exist_ok=True)
        with open(os.path.join(cart, nome), 'wb') as fh:
            fh.write(dati)
        pp.registra(self.slug, [ora, url, finale, 'ok', http, len(dati), sha, nome])
        out = {'url': url, 'finale': finale, 'esito': 'ok', 'http': http, 'sha256': sha,
               'file': nome, 'bytes': len(dati), 'tipo': ext.lstrip('.')}
        if ext == '.pdf':
            n, t = pp.testo_pdf(dati)
            out['pagine'] = n
            out['testo'] = t
            # 15 pagine al massimo lette da testo_pdf: la media e' su quelle
            lette = min(n, 15) or 1
            media = len(re.sub(r'\s', '', t)) / lette
            out['testo_estraibile'] = 'no' if media < 40 else ('parziale' if media < 400 else 'si')
            return out
        s = dati.decode('utf-8', errors='replace')
        if ext == '.xml':
            out['loc'] = re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', s)
            out['indice'] = '<sitemapindex' in s[:2000]
            return out
        if ext != '.html':
            return out
        p = pp.Testo(finale)
        try:
            p.feed(s)
        except Exception:
            pass
        testo = re.sub(r'\n\s*\n+', '\n', ''.join(p.parti))
        out['titolo'] = ' '.join(p.titolo.split())
        out['testo'] = re.sub(r'[ \t]+', ' ', testo).strip()
        out['link'] = p.link
        return out


def stesso_sito(url, host):
    h = urllib.parse.urlsplit(url).netloc.lower()
    # il sito e' l'intero dominio comune.<x>.it: a Parma l'host dei record e'
    # il sottodominio della protezione civile, e www restava fuori
    i = host.find('comune.')
    radice = host[i:] if i >= 0 else (host[4:] if host.startswith('www.') else host)
    return h == host or h.endswith('.' + radice) or h == radice


def normalizza(url):
    u = urllib.parse.urldefrag(url)[0]
    return u.rstrip('/') if u.count('/') > 3 else u


# ---------------------------------------------------------------- C1

def sitemap(s, host):
    """URL pertinenti dalle sitemap del sito, indici compresi."""
    code = ['https://%s/sitemap.xml' % host]
    testo, _ = pp._cache_robots.get(host, (None, ''))
    if testo is None:
        pp.permesso('https://%s/' % host)
        testo, _ = pp._cache_robots.get(host, (None, ''))
    for m in re.finditer(r'(?im)^\s*sitemap:\s*(\S+)', testo or ''):
        if m.group(1) not in code:
            code.insert(0, m.group(1))
    visti, trovati, n = set(), [], 0
    while code and n < MAX_SITEMAP:
        u = code.pop(0)
        if u in visti:
            continue
        visti.add(u)
        n += 1
        r = s.apri(u)
        if r.get('esito') != 'ok':
            continue
        for loc in r.get('loc', []):
            if r.get('indice') or loc.lower().endswith(('.xml', '.xml.gz')):
                # gli indici per tipo di contenuto: prima quelli che sembrano pertinenti
                if not loc.endswith('.gz'):
                    (code.insert(0, loc) if PERTINENTE.search(loc) else code.append(loc))
            elif PERTINENTE.search(urllib.parse.unquote(loc)):
                trovati.append(loc)
    return trovati, n


def esplora(s, host, semi):
    """Visita in ampiezza: semi a profondita' 0, poi i link pertinenti."""
    coda = collections.deque((u, 0, 'seme') for u in semi)
    visti, pagine = set(), []
    while coda and s.richieste < MAX_PAGINE:
        url, prof, da = coda.popleft()
        k = normalizza(url)
        if k in visti or NON_HTML.search(url):
            continue
        visti.add(k)
        r = s.apri(url)
        r['profondita'], r['da'] = prof, da
        pagine.append(r)
        if r.get('esito') != 'ok' or prof >= PROFONDITA:
            continue
        for lu, lt in r.get('link', []):
            if lu.startswith(('mailto:', 'tel:', 'javascript:')):
                continue
            if not stesso_sito(lu, host) or normalizza(lu) in visti:
                continue
            # un documento si apre se il link o il suo testo e' pertinente,
            # o se sta in una pagina pertinente; una pagina solo se pertinente
            testo_link = urllib.parse.unquote(lu) + ' ' + lt
            pagina_pertinente = PERTINENTE.search(r.get('titolo', '') + ' ' + url)
            if PERTINENTE.search(testo_link) or (DOC.search(lu) and pagina_pertinente):
                coda.append((lu, prof + 1, url))
    return pagine


# ---------------------------------------------------------------- C7

def c7(comune, chiave):
    cart = os.path.join(PILOTA, 'ricerca', re.sub(r'[^A-Za-z0-9_-]', '_', comune))
    os.makedirs(cart, exist_ok=True)
    risultati, errori = [], []
    for n, modello in enumerate(pc.QUERY, 1):
        f = os.path.join(cart, 'q%02d.json' % n)
        if os.path.exists(f):
            reg = json.load(io.open(f, encoding='utf-8'))
        elif not chiave or QUOTA['brave']:
            errori.append('q%02d: %s' % (n, 'quota Brave esaurita in questa esecuzione' if chiave
                                         else 'BRAVE_API_KEY non impostata'))
            continue
        else:
            q = modello.format(c=comune)
            dati, errore = pc.cerca(chiave, q)
            reg = {'query': q, 'n': n, 'data': datetime.datetime.now().isoformat(timespec='seconds'),
                   'errore': errore, 'risposta': dati}
            # una risposta in errore non si salva: la prossima esecuzione la rifa'
            if not errore:
                with io.open(f, 'w', encoding='utf-8') as fh:
                    json.dump(reg, fh, ensure_ascii=False, indent=1)
            elif errore in ('HTTP 401', 'HTTP 402', 'HTTP 403', 'HTTP 429'):
                # chiave o credito esauriti: non si brucia il resto delle query
                errori.append('q%02d: %s — Brave fermato' % (n, errore))
                QUOTA['brave'] = True
                break
            time.sleep(pc.PAUSA)
        if reg.get('errore'):
            errori.append('q%02d: %s' % (n, reg['errore']))
        for r in ((reg.get('risposta') or {}).get('web') or {}).get('results') or []:
            risultati.append({'q': n, 'url': r.get('url', ''),
                              'titolo': re.sub(r'<[^>]+>', '', r.get('title', '')),
                              'descrizione': re.sub(r'<[^>]+>', '', r.get('description', '')),
                              'data': r.get('page_age', '') or r.get('age', '')})
    return risultati, errori


# ---------------------------------------------------------------- C2

ID_YT = re.compile(r'(?:youtube(?:-nocookie)?\.com/(?:watch\?v=|embed/|shorts/|live/)|youtu\.be/)'
                   r'([A-Za-z0-9_-]{11})')


QUOTA = {'brave': False, 'youtube': False}


def yt(percorso, parametri, chiave):
    if QUOTA['youtube']:
        return None, 'quota YouTube esaurita in questa esecuzione'
    u = 'https://www.googleapis.com/youtube/v3/%s?%s' % (
        percorso, urllib.parse.urlencode(dict(parametri, key=chiave)))
    for tentativo in range(2):
        try:
            with urllib.request.urlopen(u, timeout=30) as r:
                time.sleep(1)
                return json.loads(r.read().decode('utf-8')), ''
        except urllib.error.HTTPError as e:
            errore = 'HTTP %d' % e.code
            if e.code == 403:
                corpo = e.read().decode('utf-8', 'replace')
                if 'quota' in corpo.lower():
                    QUOTA['youtube'] = True
                    errore = 'HTTP 403 quota esaurita'
            if e.code < 500:
                break
        except Exception as e:
            errore = type(e).__name__
    time.sleep(1)
    return None, errore


def c2(comune, ids_pagine, chiave):
    if not chiave:
        return [], ['YOUTUBE_API_KEY non impostata']
    errori, ids, da = [], list(ids_pagine), {i: 'pagina' for i in ids_pagine}
    # una ricerca costa 100 unita' di quota contro 1 di videos.list: le
    # risposte si conservano e non si ripetono (pilota/youtube/cerca/);
    # per i comuni del pilota vale la ricerca gia' fatta il 31/10
    slug = re.sub(r'[^A-Za-z0-9_-]', '_', comune)
    cart = os.path.join(PILOTA, 'youtube', 'cerca')
    os.makedirs(cart, exist_ok=True)
    vecchia = os.path.join(PILOTA, 'youtube', 'ricerca_%s.json' % slug)
    trovati = []
    if os.path.exists(vecchia):
        trovati = list(json.load(io.open(vecchia, encoding='utf-8')).get('ricerca', {}))
    else:
        for n, q in enumerate(('%s protezione civile' % comune,
                               '%s protezione civile LIS lingua dei segni' % comune), 1):
            f = os.path.join(cart, '%s_s%d.json' % (slug, n))
            if os.path.exists(f):
                d = json.load(io.open(f, encoding='utf-8'))
            else:
                d, e = yt('search', {'part': 'snippet', 'q': q, 'type': 'video', 'maxResults': 25,
                                     'regionCode': 'IT', 'relevanceLanguage': 'it'}, chiave)
                if e:
                    errori.append('search «%s»: %s' % (q, e))
                    continue
                with io.open(f, 'w', encoding='utf-8') as fh:
                    json.dump(dict(d, query=q), fh, ensure_ascii=False, indent=1)
            trovati += [(it.get('id') or {}).get('videoId') for it in d.get('items', [])]
    for i in trovati:
        if i and i not in ids:
            ids.append(i)
            da[i] = 'ricerca'
    video = []
    for k in range(0, len(ids), 50):
        d, e = yt('videos', {'id': ','.join(ids[k:k + 50]), 'part': 'snippet,contentDetails'}, chiave)
        if e:
            errori.append('videos: %s' % e)
        for v in (d or {}).get('items', []):
            sn = v['snippet']
            video.append({'id': v['id'], 'da': da.get(v['id'], ''), 'canale': sn.get('channelTitle', ''),
                          'data': sn.get('publishedAt', '')[:10], 'titolo': sn.get('title', ''),
                          'descrizione': sn.get('description', '')[:600],
                          'durata': v['contentDetails'].get('duration', ''),
                          'sottotitoli_traccia': v['contentDetails'].get('caption') == 'true'})
    return video, errori


# ---------------------------------------------------------------- dossier

def frammenti(testo, regex, n=4, raggio=160):
    out = []
    for m in regex.finditer(testo or ''):
        a, b = max(0, m.start() - raggio), min(len(testo), m.end() + raggio)
        f = ' '.join(testo[a:b].split())
        if AREE.search(f) or any(f[:60] in x for x in out):
            continue
        out.append(f)
        if len(out) >= n:
            break
    return out


def nomina_comune(comune, testo):
    return comune.lower() in (testo or '').lower()


def raccogli(comune, brave, youtube):
    t0 = time.time()
    s = Sessione(comune)
    risultati, err7 = c7(comune, brave)
    host = HOST.get(comune) or host_da_raccolta(comune) or host_da_ricerca(comune, risultati)
    d = {'comune': comune, 'host': host, 'data': datetime.datetime.now().isoformat(timespec='seconds'),
         'protocollo': 'v0.2', 'canali': {}}
    if not host:
        d['canali']['C1'] = 'non_eseguito: host del sito comunale non determinato'
        pagine, n_sm, da_sitemap = [], 0, []
    else:
        da_sitemap, n_sm = sitemap(s, host)
        semi = ['https://%s/' % host]
        # i risultati di C7 sul sito del comune entrano come semi
        semi += [r['url'] for r in risultati if stesso_sito(r['url'], host)]
        semi += da_sitemap
        pagine = esplora(s, host, semi)
        d['canali']['C1'] = {'sitemap_lette': n_sm, 'url_pertinenti_da_sitemap': len(da_sitemap),
                             'richieste': s.richieste, 'tetto_raggiunto': s.richieste >= MAX_PAGINE}
    # C7: risultati fuori dal sito che nominano il comune e un formato accessibile
    esterni = []
    for r in risultati:
        h = urllib.parse.urlsplit(r['url']).netloc.lower()
        if host and stesso_sito(r['url'], host):
            continue
        testo = r['titolo'] + ' ' + r['descrizione']
        # serve il comune E il tema dell'emergenza: con il solo formato
        # accessibile entrano i corsi di LIS e le biblioteche (prova su Cagliari)
        if nomina_comune(comune, testo + ' ' + r['url']) and EMERGENZA.search(testo):
            r['social'] = bool(SOCIAL.search(h.replace('www.', '')))
            r['accessibile'] = bool(ACCESSIBILE.search(testo))
            if all(x['url'] != r['url'] for x in esterni):
                esterni.append(r)
    for r in esterni:
        # si aprono solo quelli con un segnale di accessibilita', non i social
        if r['accessibile'] and not r['social'] and s.richieste < MAX_PAGINE + 20:
            a = s.apri(r['url'])
            r['apertura'] = a.get('esito')
            r['testo_estraibile'] = a.get('testo_estraibile', '')
            r['frammenti'] = frammenti(a.get('testo', ''), ACCESSIBILE, 3)
            if a.get('esito') == 'ok':
                pagine.append(dict(a, profondita=0, da='C7 esterno q%d' % r['q']))
    d['canali']['C7'] = {'query': len(pc.QUERY), 'risultati': len(risultati), 'errori': err7,
                         'esterni_pertinenti': len(esterni)}
    ids = []
    for p in pagine:
        for lu, lt in p.get('link', []):
            for m in ID_YT.finditer(lu):
                if m.group(1) not in ids:
                    ids.append(m.group(1))
    video, err2 = c2(comune, ids, youtube)
    d['canali']['C2'] = {'id_da_pagine': len(ids), 'video': len(video), 'errori': err2}

    # sintesi per pagina: il testo intero resta nell'archivio, non nel dossier
    righe, hash_visti = [], set()
    for p in pagine:
        if p.get('esito') != 'ok' or p.get('sha256') in hash_visti:
            continue
        hash_visti.add(p.get('sha256'))
        t = p.get('testo', '')
        doc = [(lu, lt) for lu, lt in p.get('link', [])
               if DOC.search(lu) and (PERTINENTE.search(lu + ' ' + lt) or PERTINENTE.search(p.get('titolo', '')))]
        righe.append({
            'url': p.get('finale', p['url']), 'da': p.get('da'), 'profondita': p.get('profondita'),
            'tipo': p.get('tipo'), 'titolo': p.get('titolo', ''), 'pagine_pdf': p.get('pagine'),
            'testo_estraibile': p.get('testo_estraibile', ''), 'caratteri': len(t),
            'file': p.get('file'),
            'accessibilita': frammenti(t, ACCESSIBILE), 'allerta': frammenti(t, ALLERTA, 2, 120),
            'inizio': ' '.join(t.split())[:350] if not AREE.search(t[:350]) else '[omesso: nomina aree di emergenza]',
            'documenti_linkati': [{'url': lu, 'testo': lt[:100]} for lu, lt in doc][:30],
            'video_linkati': [m.group(1) for lu, _ in p.get('link', []) for m in ID_YT.finditer(lu)],
        })
    d['pagine'] = righe
    d['esterni_c7'] = esterni
    d['altri_c7'] = [r for r in risultati if not (host and stesso_sito(r['url'], host))
                     and all(x['url'] != r['url'] for x in esterni)]
    d['video'] = video
    d['ostacoli'] = s.ostacoli
    d['secondi'] = int(time.time() - t0)
    return d


def pertinenza(r):
    """Ordine nel dossier: prima le pagine sull'emergenza con segnali di
    accessibilita', poi le altre con segnali, poi il resto."""
    emerg = bool(EMERGENZA.search((r['titolo'] or '') + ' ' + r['url']))
    return (-(bool(r['accessibilita']) * (1 + emerg)), -len(r['accessibilita']), r['profondita'] or 0)


def markdown(d):
    L = ['# Dossier — %s' % d['comune'], '',
         'Raccolto il %s con `pilota_raccogli.py` (protocollo %s). Host: `%s`. Tempo: %d s.' % (
             d['data'], d['protocollo'], d['host'] or '—', d['secondi']), '',
         '## Canali', '', '```', json.dumps(d['canali'], ensure_ascii=False, indent=1), '```', '']
    if d['ostacoli']:
        conta = collections.Counter(o['esito'].split(' (')[0] for o in d['ostacoli'])
        L += ['## Ostacoli (%d richieste non riuscite o non fatte)' % len(d['ostacoli']), '',
              ', '.join('%s × %d' % kv for kv in conta.most_common()), '']
        for o in d['ostacoli'][:15]:
            L.append('- `%s` — %s' % (o['url'], o['esito']))
        L.append('')
    pag = sorted(d['pagine'], key=pertinenza)
    # le pagine senza segnali e senza documenti stanno in una riga ciascuna, in fondo:
    # nella prova su Trento erano un terzo del dossier
    mute = [r for r in pag if not r['accessibilita'] and not r['documenti_linkati'] and r['tipo'] != 'pdf']
    pag = [r for r in pag if r not in mute]
    L += ['## C1 — pagine e documenti aperti (%d con segnali o documenti, %d senza)' % (len(pag), len(mute)), '']
    for r in pag:
        testa = '### %s' % (r['titolo'] or r['url'].rsplit('/', 1)[-1] or r['url'])
        L += [testa, '', '`%s` · %s · da: %s · prof. %s · %d car.' % (
            r['url'], r['tipo'], (r['da'] or '')[:90], r['profondita'], r['caratteri'])]
        if r['tipo'] == 'pdf':
            L.append('PDF, %s pagine, **testo estraibile: %s**' % (r['pagine_pdf'], r['testo_estraibile']))
        if r['accessibilita']:
            L.append('- accessibilità/disabilità: ' + ' ‖ '.join('«%s»' % f for f in r['accessibilita']))
        if r['allerta']:
            L.append('- allerta: ' + ' ‖ '.join('«%s»' % f for f in r['allerta']))
        if not r['accessibilita'] and r['tipo'] == 'pdf':
            L.append('- inizio: «%s»' % r['inizio'][:250])
        if r['documenti_linkati']:
            L.append('- documenti linkati: ' + ' · '.join(
                '[%s](%s)' % (x['testo'] or x['url'].rsplit('/', 1)[-1], x['url']) for x in r['documenti_linkati'][:12]))
        if r['video_linkati']:
            L.append('- video incorporati: ' + ', '.join(r['video_linkati']))
        L.append('')
    if mute:
        L += ['Pagine aperte senza segnali né documenti:', '']
        L += ['- %s — `%s`' % (r['titolo'][:90], r['url']) for r in mute]
        L.append('')
    acc7 = [r for r in d['esterni_c7'] if r.get('accessibile')]
    L += ['## C7 — risultati fuori dal sito su comune ed emergenza (%d, %d con segnali di accessibilità)' % (
        len(d['esterni_c7']), len(acc7)), '']
    for r in d['esterni_c7']:
        if not r.get('accessibile'):
            continue
        L.append('- [q%d] %s%s — `%s`%s' % (
            r['q'], r['titolo'][:110], ' **[social, non aperto]**' if r.get('social') else '',
            r['url'], (' · aperto: %s' % r['apertura']) if r.get('apertura') else ''))
        L.append('  «%s»' % r['descrizione'][:260])
        for f in r.get('frammenti', []):
            L.append('  → «%s»' % f)
    L += ['', 'Senza segnali di accessibilità:', '']
    L += ['- [q%d] %s — `%s`' % (r['q'], r['titolo'][:100], r['url'])
          for r in d['esterni_c7'] if not r.get('accessibile')]
    L += ['', '## C2 — video (%d)' % len(d['video']), '',
          'La traccia di sottotitoli è quella caricata a parte; i sottotitoli **impressi** non sono '
          'rilevabili dall\'API (protocollo v0.2 §3).', '',
          '| id | da | canale | data | traccia | titolo |', '|---|---|---|---|---|---|']
    for v in sorted(d['video'], key=lambda v: (not nomina_comune(d['comune'], v['canale']), v['canale'])):
        L.append('| %s | %s | %s | %s | %s | %s |' % (
            v['id'], v['da'], v['canale'][:30].replace('|', '/'), v['data'],
            'sì' if v['sottotitoli_traccia'] else 'no', v['titolo'][:90].replace('|', '/')))
    acc = [v for v in d['video'] if ACCESSIBILE.search(v['titolo'] + ' ' + v['descrizione'])]
    if acc:
        L += ['', 'Video con segnali di accessibilità nel titolo o nella descrizione:', '']
        gia = set()
        for v in acc:
            desc = ' '.join(v['descrizione'].split())[:300]
            # le serie hanno la stessa descrizione: la si riporta una volta
            L.append('- `%s` %s%s' % (v['id'], v['titolo'][:90], '' if desc in gia else ' — «%s»' % desc))
            gia.add(desc)
    L += ['', '## Altri risultati di C7 (solo titolo, %d)' % len(d['altri_c7']), '']
    for r in d['altri_c7'][:30]:
        L.append('- [q%d] %s — `%s`' % (r['q'], r['titolo'][:100], r['url']))
    return '\n'.join(L) + '\n'


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    brave = os.environ.get('BRAVE_API_KEY', '').strip()
    youtube = os.environ.get('YOUTUBE_API_KEY', '').strip()
    os.makedirs(USCITA, exist_ok=True)
    for comune in sys.argv[1:]:
        slug = re.sub(r'[^A-Za-z0-9_-]', '_', comune)
        if os.path.exists(os.path.join(USCITA, slug + '.md')):
            print('==', comune, 'dossier gia\' presente, saltato (cancellarlo per rifarlo)')
            continue
        print('==', comune, flush=True)
        d = raccogli(comune, brave, youtube)
        if QUOTA['brave'] or QUOTA['youtube']:
            # un dossier senza C7 o C2 per quota esaurita farebbe un E4 che e'
            # solo nostro: non si scrive, si riprende con la quota rinnovata
            print('   QUOTA ESAURITA (%s): dossier non scritto, esecuzione fermata' %
                  ', '.join(k for k, v in QUOTA.items() if v))
            return 3
        with io.open(os.path.join(USCITA, slug + '.json'), 'w', encoding='utf-8') as fh:
            json.dump(d, fh, ensure_ascii=False, indent=1)
        md = markdown(d)
        with io.open(os.path.join(USCITA, slug + '.md'), 'w', encoding='utf-8') as fh:
            fh.write(md)
        print('   host %s, %d pagine, %d esterni C7, %d video, %d ostacoli, %d s, dossier %d caratteri' % (
            d['host'] or '—', len(d['pagine']), len(d['esterni_c7']), len(d['video']),
            len(d['ostacoli']), d['secondi'], len(md)), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
