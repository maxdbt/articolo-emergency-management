# -*- coding: utf-8 -*-
"""
Stadio 3 - Affidabilita' della codifica.

Confronta la codifica dello scout (raccolta/) con la doppia codifica cieca
(verifica/, file con coder che inizia per "doppia") e calcola:
  - Cohen's kappa per le variabili nominali
  - Cohen's kappa pesato quadratico per la scala ordinale 0-3
  - l'elenco puntuale dei disaccordi, da riconciliare a mano

Scrive affidabilita.md. Soglia di accettabilita' adottata: kappa >= 0,70.

Uso:
    python -I scripts/affidabilita.py
    python -I scripts/affidabilita.py --campione 22   # estrae il campione casuale 20%
"""
import csv
import glob
import io
import json
import os
import random
import sys
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RACCOLTA = os.path.join(BASE, 'raccolta')
VERIFICA = os.path.join(BASE, 'verifica')
FRAME = os.path.join(BASE, 'frame.csv')
OUT = os.path.join(BASE, 'affidabilita.md')
SEME = 20261007   # seme fisso: il campione deve essere riproducibile e dichiarabile

NOMINALI = ['piano_presente', 'materiali_comunicativi',
            'coordinamento_locale', 'censimento_persone']
ORDINALI = ['coinvolgimento_disabili']
NUMERICI = ['piano_anno']


def kappa(coppie, categorie=None, pesi=None):
    """Cohen's kappa. Con `pesi` ('quadratico') calcola il kappa pesato."""
    if not coppie:
        return None, 0
    cats = sorted(categorie or {v for c in coppie for v in c})
    idx = {c: i for i, c in enumerate(cats)}
    k = len(cats)
    n = len(coppie)
    obs = [[0] * k for _ in range(k)]
    for a, b in coppie:
        obs[idx[a]][idx[b]] += 1
    ra = [sum(r) for r in obs]
    rb = [sum(obs[i][j] for i in range(k)) for j in range(k)]

    if pesi == 'quadratico' and k > 1:
        def w(i, j):
            return 1.0 - ((i - j) ** 2) / float((k - 1) ** 2)
    else:
        def w(i, j):
            return 1.0 if i == j else 0.0

    po = sum(w(i, j) * obs[i][j] for i in range(k) for j in range(k)) / float(n)
    pe = sum(w(i, j) * ra[i] * rb[j] for i in range(k) for j in range(k)) / float(n * n)
    if abs(1.0 - pe) < 1e-12:
        return None, n
    return (po - pe) / (1.0 - pe), n


def interpreta(k):
    if k is None:
        return 'non calcolabile: nessuna variabilita'
    if k < 0.20:
        return 'molto scarso'
    if k < 0.40:
        return 'scarso'
    if k < 0.60:
        return 'moderato'
    if k < 0.70:
        return 'discreto, SOTTO SOGLIA'
    if k < 0.80:
        return 'buono'
    return 'molto buono'


def leggi(cartella, filtro_coder=None):
    out = {}
    for p in sorted(glob.glob(os.path.join(cartella, '*.json'))):
        with io.open(p, encoding='utf-8') as fh:
            d = json.load(fh)
        if filtro_coder and not str(d.get('coder', '')).startswith(filtro_coder):
            continue
        out[str(d.get('id_comune', '')).zfill(6)] = d
    return out


def estrai_campione(n):
    with io.open(FRAME, encoding='utf-8-sig') as fh:
        ids = [r['id_comune'] for r in csv.DictReader(fh, delimiter=';')]
    rnd = random.Random(SEME)
    camp = sorted(rnd.sample(ids, n))
    print('Campione per la doppia codifica (seme %d, n=%d):' % (SEME, n))
    print(' '.join(camp))
    path = os.path.join(BASE, 'log', 'campione_doppia_codifica.txt')
    if not os.path.isdir(os.path.dirname(path)):
        os.makedirs(os.path.dirname(path))
    io.open(path, 'w', encoding='utf-8').write(
        'seme=%d n=%d\n%s\n' % (SEME, n, '\n'.join(camp)))
    print('Scritto: %s' % path)


def main():
    if '--campione' in sys.argv:
        estrai_campione(int(sys.argv[sys.argv.index('--campione') + 1]))
        return

    a = leggi(RACCOLTA)
    b = leggi(VERIFICA, filtro_coder='doppia')
    comuni = sorted(set(a) & set(b))
    if not comuni:
        print('Nessuna coppia di codifiche da confrontare.')
        print('Prima: python -I scripts/affidabilita.py --campione 22')
        return

    righe = ['# Affidabilita della codifica — Fase 1', '',
             'Doppia codifica cieca su **%d comuni**.' % len(comuni),
             'Soglia di accettabilita adottata: **kappa >= 0,70**.',
             'Campione estratto con seme fisso %d (riproducibile).' % SEME, '',
             '## Coefficienti', '',
             '| Variabile | Tipo | n | kappa | Lettura |', '|---|---|---|---|---|']

    for campo in NOMINALI:
        coppie = [(str(a[c].get(campo, '')), str(b[c].get(campo, ''))) for c in comuni]
        k, n = kappa(coppie)
        righe.append('| `%s` | nominale | %d | %s | %s |' % (
            campo, n, ('%.3f' % k) if k is not None else '—', interpreta(k)))

    for campo in ORDINALI:
        coppie = [(int(a[c].get(campo, 0) or 0), int(b[c].get(campo, 0) or 0))
                  for c in comuni]
        k, n = kappa(coppie, categorie=[0, 1, 2, 3], pesi='quadratico')
        righe.append('| `%s` | ordinale 0-3 | %d | %s | %s (kappa pesato quadratico) |' % (
            campo, n, ('%.3f' % k) if k is not None else '—', interpreta(k)))
        # anche la versione binarizzata, che e' quella usata nei risultati
        cb = [('si' if x >= 2 else 'no', 'si' if y >= 2 else 'no') for x, y in coppie]
        k2, n2 = kappa(cb)
        righe.append('| `coinvolgimento_binario` | derivata | %d | %s | %s |' % (
            n2, ('%.3f' % k2) if k2 is not None else '—', interpreta(k2)))

    for campo in NUMERICI:
        acc = sum(1 for c in comuni
                  if str(a[c].get(campo, '')).strip() == str(b[c].get(campo, '')).strip())
        righe.append('| `%s` | anno | %d | — | concordanza esatta %d/%d |' % (
            campo, len(comuni), acc, len(comuni)))

    righe += ['', '## Disaccordi da riconciliare', '']
    tot = 0
    for c in comuni:
        diff = []
        for campo in NOMINALI + ORDINALI + NUMERICI:
            va, vb = str(a[c].get(campo, '')), str(b[c].get(campo, ''))
            if va != vb:
                diff.append('`%s`: scout=**%s** / doppia=**%s**' % (campo, va, vb))
        if diff:
            tot += 1
            righe.append('- **%s** (%s): %s' % (a[c].get('comune', c), c, '; '.join(diff)))
    if not tot:
        righe.append('Nessun disaccordo.')
    righe += ['', 'Comuni con almeno un disaccordo: **%d su %d**.' % (tot, len(comuni)),
              '', '## Riconciliazione', '',
              'Ogni disaccordo va arbitrato e la regola di decisione emersa va aggiunta',
              'al §1 del `codebook.md`, con incremento di versione. Se un kappa resta',
              'sotto 0,70, la variabile va ricodificata su tutto il campione dopo aver',
              'chiarito la regola, non semplicemente riportata con la sua debolezza.']

    io.open(OUT, 'w', encoding='utf-8').write('\n'.join(righe) + '\n')
    print('\n'.join(righe[:20]))
    print('\nScritto: %s' % OUT)


if __name__ == '__main__':
    main()
