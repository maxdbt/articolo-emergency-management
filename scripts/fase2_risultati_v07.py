# -*- coding: utf-8 -*-
"""Risultati della Fase 2 alla v0.7 (domanda 1: misure di inclusione nei piani).

Uso: python -I scripts/fase2_risultati_v07.py
Legge fase2/codifica_v07/*.json e censimento_fase1.csv (piano prima/dopo il decreto) e scrive
fase2/RISULTATI_fase2_v07.md. GENERATO: non si modifica a mano.

Regole di calcolo, dichiarate perche' decidono i numeri:
- i `nr` sono esclusi, non contati come zero (R11), e ogni somma dichiara su quanti campi e';
- i comuni non eleggibili (`fase2_eleggibile` != si) non entrano nelle distribuzioni;
- confronto prima/dopo il decreto (10/03/2025) sul campo `piano_pre_post_2025` della Fase 1;
- `tipi_disabilita` non si riporta (decisione dell'utente del 27/11/2026).
"""
import collections
import csv
import glob
import io
import json
import math
import os
import statistics
import unicodedata

REQ = ['req_coordinamento', 'req_reti_supporto', 'req_dati', 'req_censimento_risorse',
       'req_informazione_sul_piano', 'req_piano_comunicazione',
       'req_formazione_esercitazioni', 'req_valutazione_necessita', 'req_caregiver']
OB = ['ob_accessibilita_informazioni', 'ob_applicabilita_misure',
      'ob_sistemazione_alloggiativa', 'ob_continuita_terapeutica']
FMT = ['fmt_lis', 'fmt_sottotitoli', 'fmt_caa', 'fmt_easy_to_read', 'fmt_braille',
       'fmt_lingua_straniera', 'fmt_pittogrammi', 'fmt_segnale_sonoro']
VAL = [0, 1, 2, 3, 'nr']


def norm(s):
    # senza accenti, apostrofi, spazi: «Forlì» = «Forli», «Reggio nell'Emilia» = «Reggio_nell_Emilia»
    s = unicodedata.normalize('NFKD', s)
    return ''.join(c for c in s.lower() if c.isalnum())


def mann_whitney(a, b):
    """U di Mann-Whitney per a contro b, approssimazione normale con correzione per i pareggi.
    Restituisce U di a, z e p a due code."""
    tutti = sorted([(x, 0) for x in a] + [(x, 1) for x in b])
    ranghi = [0.0] * len(tutti)
    i = 0
    while i < len(tutti):
        j = i
        while j + 1 < len(tutti) and tutti[j + 1][0] == tutti[i][0]:
            j += 1
        for k in range(i, j + 1):
            ranghi[k] = (i + j) / 2 + 1
        i = j + 1
    n1, n2 = len(a), len(b)
    n = n1 + n2
    u1 = sum(r for r, (_, g) in zip(ranghi, tutti) if g == 0) - n1 * (n1 + 1) / 2
    pareggi = collections.Counter(x for x, _ in tutti)
    corr = sum(t ** 3 - t for t in pareggi.values()) / (n * (n - 1))
    sd = math.sqrt(n1 * n2 / 12 * ((n + 1) - corr))
    z = (u1 - n1 * n2 / 2) / sd if sd else 0.0
    return u1, z, math.erfc(abs(z) / math.sqrt(2))


def main():
    rec = [json.load(io.open(p, encoding='utf-8'))
           for p in sorted(glob.glob(os.path.join('fase2', 'codifica_v07', '*.json')))]
    prepost = {}
    with io.open('censimento_fase1.csv', encoding='utf-8-sig') as f:
        for r in csv.DictReader(f, delimiter=';'):
            prepost[norm(r['comune'])] = r['piano_pre_post_2025'] or 'ignoto'
    el = [d for d in rec if d['fase2_eleggibile'] == 'si']
    out = []
    w = out.append
    w('# Fase 2 alla v0.7: risultati\n')
    w('**GENERATO** da `scripts/fase2_risultati_v07.py`: non si modifica a mano.\n')
    n_dossier = len(glob.glob(os.path.join('fase2', 'dossier', '*.md')))
    w(f'Comuni codificati: **{len(rec)}** su {n_dossier} con un dossier (109 capoluoghi). Eleggibili: **{len(el)}**; '
      f'non eleggibili (piano non nel corpus o non leggibile, quindi tutto `nr`): {len(rec) - len(el)} '
      f'({", ".join(sorted(d["comune"] for d in rec if d not in el)) or "nessuno"}).\n')
    if len(rec) < 95:
        w(f'> ⚠️ Censimento incompleto: mancano {95 - len(rec)} comuni. Cifre provvisorie.\n')
    w('Strumento: codebook v0.7, copia redatta. Affidabilità (doppia codifica cieca, 10/11/2026, 6 comuni): '
      'accordo esatto sul confine 1/2 **0,731**, intervallo di Wilson [0,615-0,823]. '
      'I `nr` sono esclusi dalle somme, non contati come zero.\n')

    def tabella(campi, titolo):
        w(f'## {titolo}: distribuzione dei codici (comuni eleggibili)\n')
        w('| campo | 0 | 1 | 2 | 3 | nr | quota ≥2 sui codificati |')
        w('|---|---|---|---|---|---|---|')
        for k in campi:
            c = collections.Counter(d[g][k]['codice'] for d in el
                                    for g in ('obiettivi', 'requisiti') if k in d[g])
            cod = sum(c[v] for v in (0, 1, 2, 3))
            q = f'{(c[2] + c[3]) / cod:.0%}' if cod else '-'
            w(f'| {k} | ' + ' | '.join(str(c[v]) for v in VAL) + f' | {q} |')
        w('')

    tabella(REQ, 'Requisiti (§5.3)')
    tabella(OB, 'Obiettivi (§5.2)')

    def somma(d):
        v = [x['codice'] for x in d['requisiti'].values() if isinstance(x['codice'], int)]
        return sum(v), len(v)

    w('## Somma dei nove requisiti, per comune\n')
    w('Somma non pesata; massimo teorico 27. «su» è il numero di requisiti codificati (non `nr`): '
      'somme con «su» diversi non sono confrontabili alla lettera, per questo si riporta anche la media per requisito.\n')
    righe = sorted(((somma(d), d['comune'], prepost.get(norm(d['comune']), 'ignoto')) for d in el),
                   key=lambda x: (-(x[0][0] / x[0][1] if x[0][1] else 0), x[1]))
    w('| comune | somma | su | media per requisito | piano |\n|---|---|---|---|---|')
    for (s, n), c, pp in righe:
        w(f'| {c} | {s} | {n} | {s / n:.2f} | {pp} |' if n else f'| {c} | - | 0 | - | {pp} |')
    medie = [s / n for (s, n), _, _ in righe if n]
    if medie:
        w(f'\nMedia per requisito: mediana **{statistics.median(medie):.2f}** su una scala 0-3; '
          f'massimo {max(medie):.2f}. Comuni con almeno un codice 3: '
          f'{sum(1 for d in el if any(x["codice"] == 3 for g in ("obiettivi", "requisiti") for x in d[g].values()))}.\n')

    w('## Prima e dopo il decreto (10/03/2025)\n')
    grp = collections.defaultdict(list)
    for (s, n), c, pp in righe:
        if n:
            grp[pp].append(s / n)
    w('| piano | comuni | mediana della media per requisito | media |\n|---|---|---|---|')
    for k in sorted(grp):
        v = grp[k]
        w(f'| {k} | {len(v)} | {statistics.median(v):.2f} | {statistics.mean(v):.2f} |')
    if grp.get('pre') and grp.get('post'):
        u, z, p = mann_whitney(grp['post'], grp['pre'])
        w(f'\nMann-Whitney, post contro pre, sulla media per requisito: U = {u:.0f}, z = {z:.2f}, '
          f'p (due code, approssimazione normale) = {p:.3f}.')
    w('\n> Confronto descrittivo: i gruppi sono piccoli e non casuali. I piani «post» sono quelli approvati '
      'dopo il decreto secondo la Fase 1. Il test non dice che il decreto sia la causa: un piano recente '
      'è anche più aggiornato per ragioni sue.\n')
    w('### Quota di codici ≥2 per requisito, prima e dopo\n')
    w('| requisito | pre | post |\n|---|---|---|')
    for k in REQ:
        cells = []
        for g in ('pre', 'post'):
            cod = [d['requisiti'][k]['codice'] for d in el
                   if prepost.get(norm(d['comune'])) == g and isinstance(d['requisiti'][k]['codice'], int)]
            cells.append(f'{sum(1 for x in cod if x >= 2)}/{len(cod)}' if cod else '-')
        w(f'| {k} | ' + ' | '.join(cells) + ' |')
    w('')

    w('## Formati di comunicazione accessibile prescritti dal piano\n')
    w('| formato | prescritto_attuato | prescritto | previsto_futuro | assente | nr |\n|---|---|---|---|---|---|')
    for k in FMT:
        c = collections.Counter(d['formati'][k] for d in el)
        w(f'| {k} | ' + ' | '.join(str(c[v]) for v in
                                     ('prescritto_attuato', 'prescritto', 'previsto_futuro', 'assente', 'nr')) + ' |')
    w('')
    w('## Controlli\n')
    w(f'- Misure generiche su requisiti (capacità presente senza nominare il gruppo, §6.1): mediana '
      f'{statistics.median([d["misure_generiche_su_requisiti"] for d in el]) if el else "-"}.')
    w(f'- Comuni con campi da riaprire: {sum(1 for d in el if d["da_riaprire"])}.')
    w(f'- Confidenza: {dict(collections.Counter(d["confidenza"] for d in el))}.')
    io.open(os.path.join('fase2', 'RISULTATI_fase2_v07.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print(f'{len(rec)} comuni ({len(el)} eleggibili) -> fase2/RISULTATI_fase2_v07.md')


if __name__ == '__main__':
    main()
