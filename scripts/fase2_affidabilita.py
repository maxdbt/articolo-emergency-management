# -*- coding: utf-8 -*-
"""Accordo fra i due codificatori della Fase 2, e il confine 1/2 a parte.

Primo codificatore:  `fase2/codifica/*.json`      (Opus 5)
Secondo, cieco:      `fase2/verifica_cieca/*.json` (modello diverso)

Riusa `concordanza()` di `scripts/affidabilita.py`, cosi' i coefficienti sono
gli stessi della Fase 1 e i due numeri sono confrontabili: concordanza
osservata, kappa di Cohen, AC1 di Gwet e Brennan-Prediger, con i pesi
quadratici sulle scale ordinali 0-3.

⚠️ **Il confine fra 1 e 2 e' il discriminante del paper** -- separa
l'adempimento formale dalla pianificazione -- e un coefficiente calcolato su
tutta la scala lo nasconde: due codificatori che concordano su tutti gli zeri e
divergono sistematicamente fra 1 e 2 possono avere un AC1 alto e uno strumento
inservibile. Per questo il §3 di questo rapporto isola i soli casi in cui
almeno un codificatore ha detto 1 o 2 e li analizza da solo.

Scrive `log/fase2_affidabilita.md`. GENERATO: non si modifica a mano.

⚠️ **La tornata del 24 ottobre e' inutilizzabile, e il rapporto lo dichiara.** Lo
strumento cieco di quel giorno era stato prodotto da una redazione che
cancellava gli enunciati di regola insieme ai verdetti (difetto 44): il §7.1 —
che e' la regola del gradino 1/2 — e il §6.1 erano in bianco. L'accordo
misurato era fra un codificatore che aveva la regola e uno che non l'aveva.

Uso:  python -I scripts/fase2_affidabilita.py [--secondo CARTELLA] [--fuori FILE]
"""
import argparse
import collections
import glob
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from affidabilita import concordanza, interpreta      # noqa: E402

PRIMO = os.path.join('fase2', 'codifica')
SECONDO = os.path.join('fase2', 'verifica_cieca')
FUORI = os.path.join('log', 'fase2_affidabilita.md')

ORDINALI = (
    ['ob_accessibilita_informazioni', 'ob_applicabilita_misure',
     'ob_sistemazione_alloggiativa', 'ob_continuita_terapeutica'],
    ['req_coordinamento', 'req_reti_supporto', 'req_dati',
     'req_censimento_risorse', 'req_informazione_sul_piano',
     'req_piano_comunicazione', 'req_formazione_esercitazioni',
     'req_valutazione_necessita', 'req_caregiver'],
    ['tipo_motoria', 'tipo_uditiva', 'tipo_visiva', 'tipo_intellettiva',
     'tipo_sanitaria'],
)
GRUPPI = [('obiettivi', ORDINALI[0], 'obiettivi'),
          ('requisiti', ORDINALI[1], 'requisiti'),
          ('tipi_disabilita', ORDINALI[2], 'tipi_disabilita')]
FORMATI = ['fmt_lis', 'fmt_sottotitoli', 'fmt_caa', 'fmt_easy_to_read',
           'fmt_braille', 'fmt_lingua_straniera', 'fmt_pittogrammi',
           'fmt_segnale_sonoro']


def carica(cartella):
    fuori = {}
    for p in sorted(glob.glob(os.path.join(cartella, '*.json'))):
        try:
            d = json.load(io.open(p, encoding='utf-8'))
        except Exception as e:
            print('[ILLEGGIBILE] %s: %r' % (p, e))
            continue
        fuori[d.get('comune') or os.path.basename(p)] = d
    return fuori


def valore(d, gruppo, campo):
    v = (d.get(gruppo) or {}).get(campo)
    if isinstance(v, dict):
        v = v.get('codice')
    return v


def fmt(x, cifre=3):
    return '-' if x is None else ('%.*f' % (cifre, x)).replace('.', ',')


VIZIATA = os.path.join('fase2', 'verifica_cieca')
AVVISO_VIZIATA = (
    '> ⚠️⚠️ **QUESTA TORNATA NON MISURA LA RIPRODUCIBILITA\' DELLA SCALA.** Lo '
    'strumento cieco con cui e\' stata prodotta era redatto da uno script che\n'
    '> cancellava gli **enunciati di regola** insieme ai verdetti sui casi '
    '(difetto 44 in `log/difetti_strumenti.md`): il §7.1 — che dice che un '
    'testo\n'
    '> di indirizzo privo di soggetto e procedura vale 1 e non 2, cioe' + ' '
    '**la regola del gradino 1/2** — e il §6.1 per intero erano in bianco, '
    'come\n'
    '> «il CODICE-OMESSO e\' come 2, piu\'...». L\'accordo qui sotto e\' quindi '
    'fra un codificatore che aveva la regola e uno che non l\'aveva, e **non '
    'va\n'
    '> citato come affidabilita\' dello strumento**. La tornata valida e\' '
    'quella fatta con la copia redatta da '
    '`scripts/fase2_redigi_strumento.py`.')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--secondo', default=SECONDO,
                    help='cartella del secondo codificatore (cieco)')
    ap.add_argument('--fuori', default=FUORI)
    ap.add_argument('--escludi', default='',
                    help='comuni da togliere dal confronto, separati da '
                         'virgola. Serve all analisi di sensibilita quando un '
                         'comune e noto per avere un corpus difettoso: se '
                         'l accordo non cambia togliendolo, non e lui la '
                         'causa.')
    arg = ap.parse_args()
    secondo, fuori_md = arg.secondo, arg.fuori

    a, b = carica(PRIMO), carica(secondo)
    comuni = sorted(set(a) & set(b))
    fuori_campione = [x.strip() for x in arg.escludi.split(',') if x.strip()]
    if fuori_campione:
        comuni = [c for c in comuni if c not in fuori_campione]
    if not comuni:
        print('nessun comune in comune fra %s e %s' % (PRIMO, secondo))
        print('primo: %s' % sorted(a))
        print('secondo: %s' % sorted(b))
        return 1

    r = []
    w = r.append
    w('# Affidabilita della Fase 2 — doppia codifica cieca')
    w('')
    w('**GENERATO** da `scripts/fase2_affidabilita.py`: non si modifica a '
      'mano.')
    w('')
    w('Secondo codificatore: `%s`.' % secondo.replace(os.sep, '/'))
    w('')
    if os.path.normpath(secondo) == os.path.normpath(VIZIATA):
        w(AVVISO_VIZIATA)
        w('')
    w('Comuni confrontati: **%d** (%s).' % (len(comuni), ', '.join(comuni)))
    if fuori_campione:
        w('')
        w('⚠️ **Esclusi su richiesta** (analisi di sensibilita): %s.'
          % ', '.join(fuori_campione))
    solo_a = sorted(set(a) - set(b))
    solo_b = sorted(set(b) - set(a))
    if solo_a or solo_b:
        w('')
        w('⚠️ Codificati da uno solo e quindi esclusi: primo codificatore %s; '
          'secondo %s.' % (solo_a or 'nessuno', solo_b or 'nessuno'))
    w('')
    w('> ⚠️ **Perche tre coefficienti e non il solo kappa.** Il kappa di Cohen '
      'stima la concordanza attesa dai marginali dei due codificatori: quando')
    w('> un codificatore usa una sola categoria su tutti i casi, la '
      'concordanza attesa coincide con quella osservata e il kappa collassa a '
      '0')
    w('> **qualunque sia l\'accordo reale**. Su questi dati non e\' '
      'un\'ipotesi: nel pilota `ob_applicabilita_misure` vale 2 in nove casi '
      'su nove')
    w('> per il primo codificatore. Si riportano quindi anche **AC1 di Gwet** '
      'e **Brennan-Prediger**, costruiti per resistere alla prevalenza')
    w('> estrema, e la colonna `deg.` segnala i marginali degeneri, dove il '
      'kappa **non va letto**.')
    w('')
    w('> ⚠️⚠️ **E un avvertimento sui pesi quadratici, che su QUESTO strumento '
      'rendono i coefficienti ingannevoli.** Con quattro categorie il peso di')
    w('> un disaccordo di un passo e 1 - 1/9 = **0,889**: un codificatore che '
      'dice 1 dove l\'altro dice 2 conta quasi come un accordo. Ma il §6 del')
    w('> codebook dice che **proprio quel passo** separa l\'adempimento '
      'formale dalla pianificazione ed e «il discriminante del paper». I pesi')
    w('> quadratici attenuano quindi esattamente l\'errore che qui conta piu '
      'di tutti, e un AC1 «molto buono» puo convivere con un accordo esatto')
    w('> del 40%. **La colonna da leggere su questo strumento e `esatto`**, e '
      'il §3 di questo rapporto; il coefficiente pesato va riportato ma non')
    w('> puo essere il numero di testa. Questo e il rovescio del paradosso di '
      'Cohen: la' + ' dove il caso faceva sembrare cattivo un accordo '
      'buono, qui il peso fa sembrare buono un accordo cattivo.')
    w('')

    # ---- 1. per gruppo e per variabile, scala ordinale
    disaccordi = []
    for titolo, campi, gruppo in GRUPPI:
        w('## %s — scala 0-3, pesi quadratici' % titolo.capitalize())
        w('')
        w('| Variabile | n | accordo | esatto | Cohen | Gwet AC1 | '
          'Brennan-Prediger | deg. | Lettura |')
        w('|---|---|---|---|---|---|---|---|---|')
        tutte = []
        for campo in campi:
            coppie = []
            for c in comuni:
                va, vb = (valore(a[c], gruppo, campo),
                          valore(b[c], gruppo, campo))
                if isinstance(va, int) and isinstance(vb, int):
                    coppie.append((va, vb))
                    tutte.append((va, vb))
                    if va != vb:
                        disaccordi.append((c, gruppo, campo, va, vb))
            st = concordanza(coppie, categorie={0, 1, 2, 3},
                             pesi='quadratico')
            esatto = (sum(1 for x, y in coppie if x == y) / float(len(coppie))
                      if coppie else None)
            w('| `%s` | %d | %s | %s | %s | %s | %s | %s | %s |' % (
                campo, st['n'], fmt(st['po'], 3), fmt(esatto, 3),
                fmt(st['cohen']), fmt(st['ac1']), fmt(st['bp']),
                st['degenere'] or '', interpreta(st['ac1'])))
        st = concordanza(tutte, categorie={0, 1, 2, 3}, pesi='quadratico')
        esatto = (sum(1 for x, y in tutte if x == y) / float(len(tutte))
                  if tutte else None)
        w('| **tutte insieme** | **%d** | **%s** | **%s** | %s | **%s** | '
          '%s | %s | %s |' % (
              st['n'], fmt(st['po'], 3), fmt(esatto, 3), fmt(st['cohen']),
              fmt(st['ac1']), fmt(st['bp']), st['degenere'] or '',
              interpreta(st['ac1'])))
        w('')

    # ---- 2. formati, nominale
    w('## Formati accessibili — nominale')
    w('')
    w('| Variabile | n | accordo | Cohen | Gwet AC1 | Brennan-Prediger | '
      'deg. |')
    w('|---|---|---|---|---|---|---|')
    tutte = []
    for campo in FORMATI:
        coppie = []
        for c in comuni:
            va = (a[c].get('formati') or {}).get(campo)
            vb = (b[c].get('formati') or {}).get(campo)
            if isinstance(va, str) and isinstance(vb, str):
                coppie.append((va, vb))
                tutte.append((va, vb))
                if va != vb:
                    disaccordi.append((c, 'formati', campo, va, vb))
        st = concordanza(coppie)
        w('| `%s` | %d | %s | %s | %s | %s | %s |' % (
            campo, st['n'], fmt(st['po'], 3), fmt(st['cohen']),
            fmt(st['ac1']), fmt(st['bp']), st['degenere'] or ''))
    st = concordanza(tutte)
    w('| **tutti insieme** | **%d** | **%s** | %s | **%s** | %s | %s |' % (
        st['n'], fmt(st['po'], 3), fmt(st['cohen']), fmt(st['ac1']),
        fmt(st['bp']), st['degenere'] or ''))
    w('')

    # ---- 3. IL CONFINE 1/2
    w('## ⚠️ Il confine fra 1 e 2, isolato')
    w('')
    w('*Il §6 del codebook dice che questo gradino «e il discriminante del '
      'paper»: separa il requisito nominato come principio da quello con un')
    w('*soggetto responsabile e una procedura. Un coefficiente su tutta la '
      'scala lo nasconde, perche gli zeri concordi lo diluiscono.*')
    w('')
    ordinali_tutti = [c for _, campi, _ in GRUPPI for c in campi]
    coppie12, matrice = [], collections.Counter()
    casi12 = []
    for titolo, campi, gruppo in GRUPPI:
        for campo in campi:
            for c in comuni:
                va, vb = (valore(a[c], gruppo, campo),
                          valore(b[c], gruppo, campo))
                if not (isinstance(va, int) and isinstance(vb, int)):
                    continue
                if va in (1, 2) or vb in (1, 2):
                    coppie12.append((va, vb))
                    matrice[(va, vb)] += 1
                    if va != vb:
                        casi12.append((c, campo, va, vb))
    if coppie12:
        acc = sum(1 for x, y in coppie12 if x == y) / float(len(coppie12))
        st = concordanza(coppie12, categorie={0, 1, 2, 3}, pesi='quadratico')
        w('Casi in cui **almeno un codificatore** ha assegnato 1 o 2: '
          '**%d** su %d codifiche ordinali confrontate.'
          % (len(coppie12), len(comuni) * len(ordinali_tutti)))
        w('')
        w('- accordo esatto su questi casi: **%s**' % fmt(acc, 3))
        w('- AC1 di Gwet (pesi quadratici): **%s** — %s'
          % (fmt(st['ac1']), interpreta(st['ac1'])))
        w('')
        stretti = [(x, y) for x, y in coppie12 if x in (1, 2) and y in (1, 2)]
        if stretti:
            acc_s = sum(1 for x, y in stretti if x == y) / float(len(stretti))
            w('**Il caso stretto:** le codifiche in cui *entrambi* hanno detto '
              '1 o 2 sono **%d**, e l\'accordo fra loro e **%s**.'
              % (len(stretti), fmt(acc_s, 3)))
            w('')
        w('### Matrice, limitata alle righe/colonne 1 e 2')
        w('')
        w('| primo \\ secondo | 0 | 1 | 2 | 3 |')
        w('|---|---|---|---|---|')
        for i in range(4):
            w('| **%d** | %s |' % (i, ' | '.join(
                str(matrice.get((i, j), 0)) for j in range(4))))
        w('')
        if casi12:
            w('### I disaccordi che coinvolgono 1 o 2')
            w('')
            w('| comune | variabile | primo | secondo |')
            w('|---|---|---|---|')
            for c, campo, va, vb in sorted(casi12):
                w('| %s | `%s` | %s | %s |' % (c, campo, va, vb))
            w('')
    else:
        w('Nessun caso con 1 o 2: il confronto non e esercitabile.')
        w('')

    # ---- 4. tutti i disaccordi, per l'arbitraggio
    w('## Tutti i disaccordi, da arbitrare')
    w('')
    if not disaccordi:
        w('Nessun disaccordo.')
    else:
        w('**%d** su %d confronti.' % (len(disaccordi), len(comuni) * (
            len(ordinali_tutti) + len(FORMATI))))
        w('')
        per_comune = collections.Counter(d[0] for d in disaccordi)
        w('Per comune: %s.' % ', '.join(
            '%s %d' % (c, n) for c, n in per_comune.most_common()))
        w('')
        per_campo = collections.Counter(d[2] for d in disaccordi)
        w('Per variabile: %s.' % ', '.join(
            '`%s` %d' % (c, n) for c, n in per_campo.most_common()))
        w('')
        w('| comune | gruppo | variabile | primo | secondo | distanza |')
        w('|---|---|---|---|---|---|')
        for c, gruppo, campo, va, vb in sorted(disaccordi):
            dist = (abs(va - vb) if isinstance(va, int) and isinstance(vb, int)
                    else '-')
            w('| %s | %s | `%s` | %s | %s | %s |'
              % (c, gruppo, campo, va, vb, dist))
    w('')

    if not os.path.isdir('log'):
        os.makedirs('log')
    io.open(fuori_md, 'w', encoding='utf-8', newline='\n').write(
        '\n'.join(r) + '\n')
    sys.stdout.buffer.write(('Scritto: %s\ncomuni: %d, disaccordi: %d\n'
                             % (fuori_md, len(comuni), len(disaccordi))
                             ).encode('utf-8', 'replace'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
