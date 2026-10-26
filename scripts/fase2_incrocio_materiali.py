# -*- coding: utf-8 -*-
"""Incrocia i formati accessibili del PIANO (Fase 2) con quelli dei MATERIALI
(Fase 1), e segnala le discrepanze.

Perche' esiste. Il 26 ottobre 2026 l'utente ha segnalato che Trento e La Spezia
hanno contenuti in LIS, dopo che avevo scritto che Roma era «l'unico comune del
corpus con un formato accessibile attivo». Era sbagliato, e l'errore non era di
lettura: avevo confrontato Roma soltanto dentro i record di Fase 2, **ignorando
che la Fase 1 ha una rilevazione dei materiali che misura gli stessi formati**.
Trento ha otto video in LIS del proprio piano, con otto URL nel record, e il
record dice alla lettera che e' l'«unico lis dei 109».

⚠️ Le due fasi misurano cose diverse e devono restare separate: il PIANO che
prescrive un formato non e' il COMUNE che lo produce. Ma un'affermazione del
tipo «questo comune e' l'unico che ha la LIS» attraversa le due fasi, e va
verificata su entrambe prima di scriverla. Questo script e' il controllo che
mancava.

Uso:  python -I scripts/fase2_incrocio_materiali.py
"""
import glob
import io
import json
import os
import re
import sys

FORMATI = {
    'fmt_lis': r'\blis\b|lingua[_ ]dei[_ ]segni',
    'fmt_sottotitoli': r'sottotitol',
    'fmt_caa': r'\bcaa\b|comunicazione[_ ]aumentativa',
    'fmt_easy_to_read': r'easy[_ -]?to[_ -]?read|alta[_ ]leggibilita',
    'fmt_braille': r'braille',
    'fmt_lingua_straniera': r'lingua[_ ]straniera|lingue[_ ]straniere|'
                            r'lingua_straniera',
    'fmt_pittogrammi': r'pittogramm',
}
ATTUATO = ('prescritto_attuato',)
PRESCRITTO = ('prescritto', 'previsto_futuro')


def carica_fase1():
    fuori = {}
    for p in sorted(glob.glob(os.path.join('raccolta', '*.json'))):
        try:
            d = json.load(io.open(p, encoding='utf-8'))
        except Exception:
            continue
        fuori[d.get('comune')] = d
    return fuori


def main():
    f1 = carica_fase1()
    f2 = {}
    for p in sorted(glob.glob(os.path.join('fase2', 'codifica', '*.json'))):
        try:
            d = json.load(io.open(p, encoding='utf-8'))
        except Exception as e:
            print('[ILLEGGIBILE] %s: %r' % (p, e))
            continue
        f2[d.get('comune')] = d

    # chi, in FASE 1, ha prodotto davvero un formato accessibile
    prodotti = {}
    for c, d in f1.items():
        tipo = str(d.get('materiali_tipo') or '')
        trovati = [k for k, pat in FORMATI.items()
                   if re.search(pat, tipo, re.I)]
        if trovati:
            prodotti[c] = {'formati': trovati,
                           'livello': d.get('materiali_livello'),
                           'n': d.get('materiali_n'),
                           'url': d.get('materiali_url')}

    righe = []
    w = righe.append
    w('# Incrocio fra i formati del PIANO e quelli dei MATERIALI')
    w('')
    w('**GENERATO** da `scripts/fase2_incrocio_materiali.py`.')
    w('')
    w('> ⚠️ **Le due fasi misurano cose diverse.** Il piano che PRESCRIVE un '
      'formato non e il comune che lo PRODUCE, e i due dati stanno in campi')
    w('> diversi per questo. Ma un\'affermazione del tipo «questo comune e '
      'l\'unico che ha la LIS» attraversa le due fasi, e va verificata su')
    w('> entrambe. Questo referto esiste perche una volta non l\'ho fatto.')
    w('')
    w('## Comuni che in Fase 1 hanno PRODOTTO un formato accessibile')
    w('')
    if not prodotti:
        w('Nessuno.')
    else:
        w('| comune | formati | livello | n. materiali |')
        w('|---|---|---|---|')
        for c in sorted(prodotti):
            v = prodotti[c]
            w('| **%s** | %s | %s | %s |'
              % (c, ', '.join('`%s`' % x for x in v['formati']),
                 v['livello'], v['n']))
    w('')
    w('⚠️ **Questo e il dato di riferimento per qualunque affermazione sul '
      '«chi ha la LIS».** Un comune che prescrive la LIS nel piano e non')
    w('compare in questa tabella la prescrive e non la produce, o la produce e '
      'non lo abbiamo trovato: in entrambi i casi non si puo scrivere che')
    w('«ha la LIS» senza dirlo.')
    w('')
    w('## Discrepanze fra piano e materiali, comune per comune')
    w('')
    w('| comune | formato | nel PIANO (Fase 2) | nei MATERIALI (Fase 1) | '
      'lettura |')
    w('|---|---|---|---|---|')
    n_disc = 0
    for c in sorted(f2):
        fmt2 = (f2[c].get('formati') or {})
        prod = prodotti.get(c, {}).get('formati', [])
        mat_c = f1.get(c, {}).get('materiali_comunicativi')
        for k in FORMATI:
            v2 = fmt2.get(k)
            if v2 in (None, 'nr') and k not in prod:
                continue
            nel_piano = v2 or '-'
            nei_mat = ('prodotto' if k in prod else
                       ('non rilevato' if mat_c == 'si' else
                        'non valutabile (materiali %s)' % mat_c))
            if v2 in ATTUATO and k in prod:
                # ⚠️ Il caso piu' forte possibile, e la prima versione di
                # questo script NON lo stampava: cadeva nel ramo finale e
                # veniva saltato. Il controllo scritto per non perdere la
                # catena chiusa perdeva proprio quella completa.
                lettura = ('✅✅ **CATENA PIENA**: il piano lo dichiara '
                           'ATTUATO e i materiali lo confermano prodotto')
            elif v2 in ATTUATO and k not in prod:
                lettura = ('⚠️ il piano lo dichiara ATTUATO e i materiali non '
                           'lo trovano: va declassato o dichiarato')
            elif k in prod and v2 in PRESCRITTO:
                lettura = ('✅ prescritto nel piano E prodotto: e la catena '
                           'chiusa')
            elif k in prod and v2 in (None, 'assente'):
                lettura = ('⚠️ prodotto dal comune e NON previsto dal piano: '
                           'il prodotto esiste fuori dalla pianificazione')
            elif v2 in PRESCRITTO:
                lettura = 'prescritto e non riscontrato fra i materiali'
            else:
                continue
            n_disc += 1
            w('| %s | `%s` | %s | %s | %s |'
              % (c, k, nel_piano, nei_mat, lettura))
    if not n_disc:
        w('| - | - | - | - | nessuna |')
    w('')
    w('Righe: **%d**.' % n_disc)
    w('')

    fuori = os.path.join('log', 'fase2_incrocio_materiali.md')
    if not os.path.isdir('log'):
        os.makedirs('log')
    io.open(fuori, 'w', encoding='utf-8', newline='\n').write(
        '\n'.join(righe) + '\n')
    sys.stdout.buffer.write(
        ('Scritto: %s\ncomuni con un formato PRODOTTO: %d  -  righe di '
         'discrepanza: %d\n' % (fuori, len(prodotti), n_disc)
         ).encode('utf-8', 'replace'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
