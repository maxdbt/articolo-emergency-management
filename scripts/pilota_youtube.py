# -*- coding: utf-8 -*-
"""
C2 del pilota: verifica dei video YouTube attraverso la YouTube Data API v3.

youtube.com e' rediretto dal proxy aziendale; l'API ufficiale e' il canale
che Google offre ai programmi. Per ogni video registra canale, titolo,
descrizione e contentDetails.caption, che vale "true" solo se esistono
sottotitoli caricati dall'autore: quelli generati automaticamente non
contano, ed e' la stessa regola del brief (§C2: i sottotitoli automatici
non sono una scelta del comune).

Gli ID si raccolgono dai record degli agenti (pilota/materiali/<Comune>.json)
e dalle pagine archiviate (pilota/archivio/<Comune>/), dove i video sono
incorporati. La chiave si legge da YOUTUBE_API_KEY e non si scrive su disco.

Uso:
    YOUTUBE_API_KEY=... python -I scripts/pilota_youtube.py Trento Genova ...
"""
import glob
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PILOTA = os.path.join(BASE, 'pilota')
ID_YT = re.compile(r'(?:youtube(?:-nocookie)?\.com/(?:watch\?v=|embed/|shorts/|live/)|youtu\.be/)'
                   r'([A-Za-z0-9_-]{11})')
LIS = re.compile(r'\bLIS\b|lingua (italiana )?dei segni|sottotitol|audiodescri|sord', re.I)


def raccogli(comune):
    ids = []
    fonti = [os.path.join(PILOTA, 'materiali', comune + '.json')]
    fonti += glob.glob(os.path.join(PILOTA, 'archivio', comune, '*.html'))
    for f in fonti:
        try:
            testo = io.open(f, encoding='utf-8', errors='replace').read()
        except OSError:
            continue
        for m in ID_YT.finditer(testo):
            if m.group(1) not in ids:
                ids.append(m.group(1))
    return ids


def videos(chiave, ids):
    out = []
    for i in range(0, len(ids), 50):
        u = 'https://www.googleapis.com/youtube/v3/videos?' + urllib.parse.urlencode(
            {'id': ','.join(ids[i:i + 50]), 'part': 'snippet,contentDetails', 'key': chiave})
        try:
            with urllib.request.urlopen(u, timeout=30) as r:
                out += json.loads(r.read().decode('utf-8')).get('items', [])
        except urllib.error.HTTPError as e:
            print('  HTTP', e.code, 'sul lotto', i)
        time.sleep(1)
    return out


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    chiave = os.environ.get('YOUTUBE_API_KEY', '').strip()
    if not chiave:
        print('YOUTUBE_API_KEY non impostata')
        return 1
    os.makedirs(os.path.join(PILOTA, 'youtube'), exist_ok=True)
    for comune in sys.argv[1:]:
        ids = raccogli(comune)
        items = videos(chiave, ids) if ids else []
        trovati = {v['id'] for v in items}
        with io.open(os.path.join(PILOTA, 'youtube', comune + '.json'), 'w', encoding='utf-8') as fh:
            json.dump({'comune': comune, 'id_raccolti': ids,
                       'non_restituiti': [i for i in ids if i not in trovati], 'video': items},
                      fh, ensure_ascii=False, indent=1)
        print('== %s: %d ID raccolti, %d restituiti dall\'API' % (comune, len(ids), len(items)))
        for v in items:
            s = v['snippet']
            segnale = ' [LIS/sordi nel testo]' if LIS.search(s['title'] + ' ' + s.get('description', '')) else ''
            print('   %s | %-28s | sottotitoli caricati: %-5s | %s%s' % (
                v['id'], s['channelTitle'][:28], v['contentDetails'].get('caption'), s['title'][:70], segnale))
    return 0


if __name__ == '__main__':
    sys.exit(main())
