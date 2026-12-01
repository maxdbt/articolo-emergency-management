# -*- coding: utf-8 -*-
"""
Canali YouTube per i comuni il cui dossier non ne ha trovato nessuno.

Nella raccolta v0.3 un canale entra se e' linkato dal sito o se compare fra i
risultati delle due ricerche di video. In 26 comuni su 109 nessuno dei due:
senza una ricerca per canale non si distingue un'assenza vera da un limite
nostro, e un E3 poggerebbe su quel vuoto (il caso di Teramo nella prova v0.2).

Per ogni comune: una ricerca type=channel «Comune di <X>» (100 unita' di quota,
risposta conservata in pilota/youtube/cerca/<slug>_canale.json); si tengono i
canali il cui titolo nomina il comune come ente («Comune di», «Citta' di»); se
ce ne sono, se ne leggono i caricamenti e si aggiorna SOLO la parte C2 del
dossier, rigenerando il .md. Il sito non si riapre.

Uso:
    YOUTUBE_API_KEY=... python -I scripts/pilota_canali.py Agrigento [...]
"""
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pilota_raccogli as pr


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    chiave = os.environ.get('YOUTUBE_API_KEY', '').strip()
    if not chiave:
        print('YOUTUBE_API_KEY non impostata')
        return 1
    cart = os.path.join(pr.PILOTA, 'youtube', 'cerca')
    for comune in [c.strip() for c in sys.argv[1:] if c.strip()]:
        slug = re.sub(r'[^A-Za-z0-9_-]', '_', comune)
        fd = os.path.join(pr.USCITA, slug + '.json')
        d = json.load(io.open(fd, encoding='utf-8'))
        if d['canali']['C2'].get('canali_ufficiali'):
            print('==', comune, 'ha gia\' un canale, saltato')
            continue
        f = os.path.join(cart, slug + '_canale.json')
        if os.path.exists(f):
            r = json.load(io.open(f, encoding='utf-8'))
        else:
            q = 'Comune di %s' % comune
            r, e = pr.yt('search', {'part': 'snippet', 'q': q, 'type': 'channel', 'maxResults': 10,
                                    'regionCode': 'IT', 'relevanceLanguage': 'it'}, chiave)
            if e:
                print('==', comune, 'ERRORE', e)
                if pr.QUOTA['youtube']:
                    return 3
                continue
            with io.open(f, 'w', encoding='utf-8') as fh:
                json.dump(dict(r, query=q), fh, ensure_ascii=False, indent=1)
        nomi = [comune] + pr.ALIAS.get(comune, [])
        ente = re.compile(r'(comune|citt[aà])\s+(di\s+)?(%s)\b' % '|'.join(re.escape(n) for n in nomi), re.I)
        trovati = {'id:' + it['snippet']['channelId']: 'ricerca_canale'
                   for it in r.get('items', []) if ente.search(it['snippet'].get('title', ''))}
        candidati = [it['snippet'].get('title', '') for it in r.get('items', [])]
        if not trovati:
            d['canali']['C2']['ricerca_canale'] = {'esito': 'nessun canale dell\'ente', 'candidati': candidati}
            print('==', comune, 'nessun canale dell\'ente fra:', candidati[:5])
        else:
            # i video da ricerca si ricaricano dalla cache di c2, con la loro etichetta
            ids = [v['id'] for v in d['video'] if v['da'] == 'pagina']
            video, errori, canali = pr.c2(comune, ids, chiave, trovati)
            d['video'] = video
            d['canali']['C2'].update({'video': len(video), 'canali_ufficiali': canali,
                                      'errori': d['canali']['C2']['errori'] + errori,
                                      'ricerca_canale': {'esito': 'trovato', 'candidati': candidati}})
            print('==', comune, [(c['titolo'], c['video_caricati_letti']) for c in canali])
        with io.open(fd, 'w', encoding='utf-8') as fh:
            json.dump(d, fh, ensure_ascii=False, indent=1)
        with io.open(fd[:-5] + '.md', 'w', encoding='utf-8') as fh:
            fh.write(pr.markdown(d))
    return 0


if __name__ == '__main__':
    sys.exit(main())
