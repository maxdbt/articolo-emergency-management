# -*- coding: utf-8 -*-
"""
C7 del pilota (pilota/PROTOCOLLO_v0.1.md §3.3) attraverso la Brave Search API.

WebSearch in questa installazione risponde «VPCSC», e i motori di ricerca
interrogati come siti o chiedono un CAPTCHA o escludono /search da robots.txt.
Un'API di ricerca e' il canale che il fornitore offre ai programmi: non si
interroga nessun sito comunale e non si scavalca nessun robots.txt. I
risultati che puntano a un sito si aprono poi SOLO con pilota_preleva.py.

La chiave si legge da BRAVE_API_KEY e non si scrive mai su disco.

Per ogni comune salva pilota/ricerca/<Comune>/q<NN>.json (risposta grezza,
con query e data: e' la prova di che cosa il motore restituiva quel giorno) e
stampa i risultati.

Uso:
    BRAVE_API_KEY=... python -I scripts/pilota_cerca.py Trento [Genova ...]
"""
import datetime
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
USCITA = os.path.join(BASE, 'pilota', 'ricerca')
ENDPOINT = 'https://api.search.brave.com/res/v1/web/search'
PAUSA = 1.2      # il piano gratuito ammette 1 richiesta al secondo
RISULTATI = 20

# Le query del protocollo §3.3, nell'ordine: non si modificano qui senza una
# nuova versione del protocollo.
QUERY = [
    '{c} protezione civile opuscolo',
    '{c} protezione civile cosa fare in caso di emergenza',
    '{c} protezione civile video',
    '{c} protezione civile LIS lingua dei segni',
    '{c} protezione civile sottotitoli',
    '{c} protezione civile facile da leggere OR "easy to read"',
    '{c} protezione civile CAA comunicazione aumentativa',
    '{c} protezione civile braille OR audio OR "non vedenti" OR ciechi',
    '{c} protezione civile sordi OR "persone sorde"',
    '{c} protezione civile disabilità emergenza guida',
    '{c} piano di emergenza comunale cittadini informazione',
    '{c} sistema di allertamento SMS iscrizione protezione civile',
]


def cerca(chiave, q):
    url = ENDPOINT + '?' + urllib.parse.urlencode(
        {'q': q, 'country': 'IT', 'search_lang': 'it', 'count': RISULTATI})
    req = urllib.request.Request(url, headers={
        'Accept': 'application/json', 'X-Subscription-Token': chiave})
    for tentativo in range(2):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode('utf-8')), ''
        except urllib.error.HTTPError as e:
            if e.code == 429 and tentativo == 0:
                time.sleep(3)
                continue
            return None, 'HTTP %d' % e.code
        except Exception as e:
            errore = type(e).__name__
    return None, errore


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    chiave = os.environ.get('BRAVE_API_KEY', '').strip()
    if not chiave:
        print('BRAVE_API_KEY non impostata')
        return 1
    for comune in sys.argv[1:]:
        cart = os.path.join(USCITA, re.sub(r'[^A-Za-z0-9_-]', '_', comune))
        os.makedirs(cart, exist_ok=True)
        print('=' * 20, comune)
        for n, modello in enumerate(QUERY, 1):
            q = modello.format(c=comune)
            dati, errore = cerca(chiave, q)
            registro = {'query': q, 'n': n, 'data': datetime.datetime.now().isoformat(timespec='seconds'),
                        'errore': errore, 'risposta': dati}
            with io.open(os.path.join(cart, 'q%02d.json' % n), 'w', encoding='utf-8') as fh:
                json.dump(registro, fh, ensure_ascii=False, indent=1)
            risultati = ((dati or {}).get('web') or {}).get('results') or []
            print('\n[q%02d] %s  -> %d risultati%s' % (n, q, len(risultati), ('  ERRORE ' + errore) if errore else ''))
            for r in risultati:
                print('   %s\n      %s' % (r.get('url', ''), re.sub(r'<[^>]+>', '', r.get('title', ''))[:100]))
            time.sleep(PAUSA)
    return 0


if __name__ == '__main__':
    sys.exit(main())
