# -*- coding: utf-8 -*-
"""
Campione interim per la doppia codifica diagnostica.

Il campione di log/campione_doppia_codifica.txt e' estratto dai 109 comuni
dell'universo: serve per il kappa dichiarato nel paper, a Fase 1 chiusa. Ma
il kappa si calcola sulle COPPIE, quindi un comune entra nel conto solo se
e' gia' stato codificato una prima volta -- e di quei 22 solo 6 ricadono fra
i 34 codificati. Su 6 casi l'indice non significa nulla.

Questo script estrae un campione diverso, dai SOLI comuni gia' codificati,
stratificato per provenienza della prima codifica (il campo `coder`): serve
a diagnosticare le regole ambigue del codebook PRIMA di scalare ai 75
comuni rimanenti, quando una regola rotta costa 34 ricodifiche e non 109.

La stratificazione conta perche' 27 dei 34 comuni sono stati codificati da
agenti Sonnet 5.5 e 7 dal pilota (Opus): se il secondo codificatore fosse
dello stesso modello del primo, il kappa misurerebbe l'accordo fra due
istanze dello stesso modello, non la chiarezza del codebook. Il campione
tiene dentro entrambe le provenienze e il referto assegna a ogni comune il
modello del secondo codificatore, scelto DIVERSO dal primo.

Uso:
    python -I scripts/campione_interim.py            # n = 12
    python -I scripts/campione_interim.py --n 34     # tutti i codificati
"""
import glob
import io
import json
import os
import random
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RACCOLTA = os.path.join(BASE, 'raccolta')
OUT = os.path.join(BASE, 'log', 'campione_interim.md')
SEME = 20261010   # seme fisso, diverso da quello del campione dei 109


def famiglia(coder):
    """Modello che ha prodotto la PRIMA codifica."""
    return 'opus' if str(coder).startswith('pilota') else 'sonnet55'


def strato(coder):
    """Lotto di provenienza, per stratificare."""
    c = str(coder).split('|')[0].split('+')[0]
    return c or 'ignoto'


def main():
    n = 12
    if '--n' in sys.argv:
        n = int(sys.argv[sys.argv.index('--n') + 1])

    codificati = []
    for p in sorted(glob.glob(os.path.join(RACCOLTA, '*.json'))):
        with io.open(p, encoding='utf-8') as fh:
            d = json.load(fh)
        codificati.append({
            'id': str(d.get('id_comune', '')).zfill(6),
            'comune': d.get('comune', ''),
            'coder': d.get('coder', ''),
            'strato': strato(d.get('coder', '')),
            'primo': famiglia(d.get('coder', '')),
            'coinv': d.get('coinvolgimento_disabili', ''),
        })
    if n > len(codificati):
        n = len(codificati)

    # estrazione stratificata proporzionale, con seme fisso
    strati = {}
    for r in codificati:
        strati.setdefault(r['strato'], []).append(r)
    rnd = random.Random(SEME)
    scelti = []
    for s in sorted(strati):
        gruppo = sorted(strati[s], key=lambda r: r['id'])
        quota = max(1, int(round(n * len(gruppo) / float(len(codificati)))))
        rnd.shuffle(gruppo)
        scelti += gruppo[:quota]
    # aggiusta all'n richiesto senza rompere la riproducibilita'
    scelti = sorted(scelti, key=lambda r: r['id'])
    while len(scelti) > n:
        scelti.pop(rnd.randrange(len(scelti)))
    restanti = [r for r in codificati if r not in scelti]
    rnd.shuffle(restanti)
    while len(scelti) < n and restanti:
        scelti.append(restanti.pop())
    scelti = sorted(scelti, key=lambda r: r['id'])

    for r in scelti:
        r['secondo'] = 'sonnet55' if r['primo'] == 'opus' else 'opus'

    L = ['# Campione interim per la doppia codifica cieca', '',
         'Generato da `scripts/campione_interim.py`, seme fisso **%d**.' % SEME, '',
         'Estratto dai **%d comuni gia codificati** (non dai 109: il kappa si '
         'calcola sulle coppie). Stratificato per lotto di provenienza. '
         'Il secondo codificatore e sempre di modello **diverso** dal primo, '
         'perche un kappa fra due istanze dello stesso modello misurerebbe il '
         'bias condiviso e non la chiarezza del codebook.'
         % len(codificati), '',
         '| # | ISTAT | Comune | lotto di origine | 1o coder | **2o coder** |',
         '|---|---|---|---|---|---|']
    for i, r in enumerate(scelti, 1):
        L.append('| %d | `%s` | %s | %s | %s | **%s** |' % (
            i, r['id'], r['comune'], r['strato'], r['primo'], r['secondo']))

    da = {}
    for r in scelti:
        da[r['secondo']] = da.get(r['secondo'], 0) + 1
    L += ['', '**Carico:** ' + ', '.join('%s %d comuni' % (k, v)
                                         for k, v in sorted(da.items())), '',
          '## Protocollo', '',
          '1. Il secondo codificatore riceve **solo** `codebook.md` e la lista '
          'degli ID qui sopra. Non vede `raccolta/`, ne il CSV, ne il report: '
          'rifa la ricerca da zero.',
          '2. Scrive un JSON per comune in `verifica/`, stesso schema di '
          '`raccolta/`, con `coder` che inizia per **`doppia`** (e cosi che '
          '`scripts/affidabilita.py` lo riconosce).',
          '3. `python -I scripts/affidabilita.py` calcola il kappa (pesato '
          'quadratico sulla scala ordinale) e la lista dei disaccordi.',
          '4. Ogni disaccordo va arbitrato, e la regola di decisione emersa '
          'va scritta nel §1 del codebook con incremento di versione.', '',
          '## Limite da dichiarare', '',
          'Nessuno dei due codificatori e umano. Il kappa misura quanto il '
          '**codebook** e non ambiguo quando lo applicano modelli diversi; '
          'non certifica che un ricercatore umano otterrebbe gli stessi '
          'codici. Per quello serve una ricodifica a mano su una decina di '
          'casi.', '']

    if not os.path.isdir(os.path.dirname(OUT)):
        os.makedirs(os.path.dirname(OUT))
    io.open(OUT, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L))
    print('Scritto: %s' % OUT)


if __name__ == '__main__':
    main()
