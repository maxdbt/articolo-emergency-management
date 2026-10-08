# -*- coding: utf-8 -*-
"""
Prepara i lotti dello Stadio 2.

Raggruppa i comuni ancora da codificare per regione (stesso CMS, stesse linee
guida regionali, stesso portale: l'agente riusa il pattern imparato sui comuni
successivi del lotto) e scrive log/lotti_stadio2.md, pronto da incollare nei
prompt degli agenti.

Uso:
    python -I scripts/lotti.py            # dimensione lotto predefinita 5
    python -I scripts/lotti.py --max 6
"""
import csv
import glob
import io
import json
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRAME = os.path.join(BASE, 'frame.csv')
RACCOLTA = os.path.join(BASE, 'raccolta')
OUT = os.path.join(BASE, 'log', 'lotti_stadio2.md')

# Regioni con repository pubblico dei piani comunali, da codebook.md §7.
# 'no' = verificato assente; None = ancora da verificare.
PORTALE = {
    'Lombardia': 'no (PPC online e riservato agli uffici tecnici)',
    'Emilia-Romagna': 'no (solo piani regionali e provinciali)',
    'Veneto': 'no (solo bandi e linee guida di conformita)',
    'Sardegna': 'no (portale orientato ad allerte)',
    'Molise': 'no (nessuna sezione Pianificazione)',
    'Umbria': 'no',
    'Abruzzo': 'no (linee guida D.G.R. 521/2018)',
    'Calabria': 'no (linee guida D.G.R. 160/2025)',
    'Marche': 'SI - repository reale + linee guida sulla disabilita',
}

# Piattaforme note per cui esiste una ricetta nel codebook §5.
NOTE_PIATTAFORMA = {
    'Veneto': ('MyPortal 3: ogni URL restituisce lo stesso guscio SPA da ~13 KB, '
               'invisibile a fetch, motori e Wayback. SENZA la ricetta API del '
               'codebook §5 questi comuni verrebbero codificati `nr` PER ERRORE. '
               'Usare /build.js -> /myportal/<IPA>/api/content/slug/<slug>'
               '?resolveAttachments=true'),
    'Sardegna': ('Template regionale sardo / Comunweb: allegati in '
                 '/.galleries/doc-<sezione>/; provare sempre il sottodominio '
                 'download.<dominio>, che sopravvive al rifacimento del sito'),
    'Marche': ('Provare PRIMA il repository regionale: '
               'regione.marche.it/portals/0/Protezione_Civile/Piani-Comunali/'),
}


def main():
    maxlotto = 5
    if '--max' in sys.argv:
        maxlotto = int(sys.argv[sys.argv.index('--max') + 1])

    with io.open(FRAME, encoding='utf-8-sig') as fh:
        rows = list(csv.DictReader(fh, delimiter=';'))

    fatti = set()
    for p in glob.glob(os.path.join(RACCOLTA, '*.json')):
        with io.open(p, encoding='utf-8') as fh:
            fatti.add(str(json.load(fh).get('id_comune', '')).zfill(6))

    todo = [r for r in rows if r['id_comune'] not in fatti]

    # raggruppa per regione, poi spezza in lotti; i capoluoghi grandi
    # per primi dentro ogni regione (costano piu' tempo e vanno sorvegliati)
    perregione = {}
    for r in todo:
        perregione.setdefault(r['regione'], []).append(r)
    ordine = {'>250k': 0, '100-250k': 1, '50-100k': 2, '<50k': 3}
    for reg in perregione:
        perregione[reg].sort(key=lambda r: (ordine.get(r['classe_demografica'], 9),
                                            r['comune']))

    lotti = []
    for reg in sorted(perregione):
        gruppo = perregione[reg]
        for i in range(0, len(gruppo), maxlotto):
            lotti.append((reg, gruppo[i:i + maxlotto]))

    # regioni con pochi comuni: accorpa i lotti residui di 1-2 comuni
    # con un altro lotto piccolo, per non sprecare un agente intero
    piccoli = [(r, g) for r, g in lotti if len(g) <= 2]
    grandi = [(r, g) for r, g in lotti if len(g) > 2]
    accorpati, buf, regs = [], [], []
    for r, g in piccoli:
        buf.extend(g)
        regs.append(r)
        if len(buf) >= maxlotto - 1:
            accorpati.append((' + '.join(regs), buf))
            buf, regs = [], []
    if buf:
        accorpati.append((' + '.join(regs), buf))
    lotti = grandi + accorpati

    righe = ['# Lotti dello Stadio 2', '',
             'Generato da `scripts/lotti.py`. Comuni ancora da codificare: '
             '**%d** su 109 (già fatti: %d).' % (len(todo), len(fatti)),
             '', 'Raggruppamento **per regione**: i comuni della stessa regione '
             'condividono CMS, linee guida regionali e portale, quindi l\'agente '
             'riusa il pattern imparato sui comuni successivi del lotto.',
             '', 'Lotti: **%d** (max %d comuni ciascuno). Esecuzione consigliata: '
             '4-6 agenti Sonnet 5.5 in parallelo per ondata.' % (len(lotti), maxlotto),
             '']

    for n, (reg, gruppo) in enumerate(lotti, 1):
        righe.append('## Lotto %02d — %s (%d comuni)' % (n, reg, len(gruppo)))
        righe.append('')
        righe.append('| id_comune | comune | slug | provincia | abitanti | classe | CM |')
        righe.append('|---|---|---|---|---|---|---|')
        for r in gruppo:
            righe.append('| %s | %s | %s | %s | %s | %s | %s |' % (
                r['id_comune'], r['comune'], r['slug'], r['provincia'],
                format(int(r['abitanti']), ','), r['classe_demografica'],
                r['citta_metropolitana']))
        righe.append('')
        for reg_singola in reg.split(' + '):
            p = PORTALE.get(reg_singola)
            if p:
                righe.append('- **Portale regionale (%s):** %s' % (reg_singola, p))
            else:
                righe.append('- **Portale regionale (%s):** da verificare — '
                             'non spendere più di 2 chiamate' % reg_singola)
            nota = NOTE_PIATTAFORMA.get(reg_singola)
            if nota:
                righe.append('- ⚠️ **%s:** %s' % (reg_singola, nota))
        righe.append('')

    if not os.path.isdir(os.path.dirname(OUT)):
        os.makedirs(os.path.dirname(OUT))
    io.open(OUT, 'w', encoding='utf-8').write('\n'.join(righe) + '\n')

    print('Comuni da codificare: %d | lotti: %d' % (len(todo), len(lotti)))
    for n, (reg, g) in enumerate(lotti, 1):
        print('  %02d  %-28s %d  (%s)' % (n, reg, len(g),
                                          ', '.join(x['comune'] for x in g)))
    print('\nScritto: %s' % OUT)


if __name__ == '__main__':
    main()
