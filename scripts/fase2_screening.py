# -*- coding: utf-8 -*-
"""Stadio 1: dove NON c'è nulla da giudicare, e dove invece sì.

Il problema che risolve. Codificare un comune costa circa 100.000 token, e sui
32 comuni codificati il **36% dei codici requisito è 0**: su `req_formazione_
esercitazioni` lo è in 19 casi su 26. Pagare un lettore per concludere che un
piano non dice nulla su un requisito è il modo più caro di ottenere uno zero.

Che cosa fa. Per ogni comune e per ciascuno degli otto requisiti cerca le
pagine in cui un termine del requisito **coesiste** con un'etichetta che nomina
il gruppo. Dove non coesistono, non c'è nulla da giudicare. Dove coesistono,
dice su quante pagine e quali.

⚠️ **CHE COSA NON FA, ed è il vincolo che lo rende utilizzabile.** Non assegna
mai 1 né 2. Non è un codificatore: è un filtro. Distingue «non c'è niente da
leggere» da «ci sono N pagine da leggere», e la seconda la decide una persona o
un agente. Un codice 1 richiede di stabilire che l'etichetta designa il
destinatario di quella misura (§6.1) e un 2 richiede i quattro test del §6.3:
nessuna delle due cose è una coesistenza di parole.

⚠️ **E perché la direzione dell'errore è quella giusta.** La regola del codebook
chiede la coesistenza «nello stesso passo o nella stessa tabella di funzione»;
qui si guarda la **stessa pagina**, che è più larga. Quindi lo screening
sovra-include: se su nessuna pagina il requisito e il gruppo si incontrano, nel
passo non si incontrano certamente. **Uno zero di questo script è conservativo**,
ed è l'unica ragione per cui può finire in tabella come zero documentato.

⚠️⚠️ **Il precedente che impone prudenza.** Il difetto 40 di
`log/difetti_strumenti.md`: la sonda non cercava la parola «disabilità», e per
tre giorni ha prodotto zeri che erano nostri e non dei comuni. Uno zero
prodotto da uno script è uno zero **documentato** e va nel paper: le liste di
termini qui sotto sono lo strumento di misura, non una comodità.

Le tre classi, e perché la terza esiste. Il §6.1-bis elenca le espressioni che
contano come «nominare il gruppo» e quelle che non contano. **Due casi restano
indecisi nel codebook**, e due codificatori indipendenti li hanno segnalati
come primo punto delle rispettive liste: `fragil*` non compare fra ciò che
conta — fra le esclusioni c'è solo «fragilità riferita al territorio o alla
rete» — e `vulnerabil*` «conta solo quando il contesto riguarda
inequivocabilmente le persone». Su cinque record su dieci di una tornata il
codice poggiava sulla deduzione che «persone fragili» contasse.

Questo script **non decide al loro posto**: tiene le coesistenze ambigue in una
colonna separata, così si vede *quanto* vale la decisione prima di prenderla.

Uso:  python -I scripts/fase2_screening.py [Comune ...]
      python -I scripts/fase2_screening.py --tutti
"""
import collections
import csv
import glob
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase2_dossier as D                                    # noqa: E402

FUORI_MD = os.path.join('fase2', 'SCREENING.md')
FUORI_CSV = os.path.join('fase2', 'screening.csv')

# --------------------------------------------------------------------------
# LE ETICHETTE CHE NOMINANO IL GRUPPO, con la PROVENIENZA di ciascuna.
#
# ⚠️ La provenienza non è pedanteria: questa lista È lo strumento di misura, e
# uno zero che ne deriva finisce nel paper come zero documentato. Un revisore
# deve poter verificare ogni voce, e la domanda che farà è «da dove viene?».
# Tre risposte possibili, e sono tenute separate:
#
#   `decreto`  il termine è nelle Indicazioni operative del 10/03/2025, con la
#              frequenza misurata sul PDF archiviato in `bibliografia/fonti/`;
#   `pratica`  assente dal decreto ma corrente nei piani italiani e nella
#              terminologia clinica e CRPD, e attestato in QUESTO corpus;
#   `progetto` incluso per una decisione del codebook, non perché il decreto lo
#              nomini. ⚠️ È la classe che un revisore contesterà per prima.

GRUPPO = [
    # ---- le formule proprie del decreto, le più pesanti --------------------
    ('specifiche necessita', 'decreto', '43 occorrenze della radice, 15 come '
     'formula piena «persone con specifiche necessità»: è il nome che l\'atto '
     'dà al gruppo'),
    ('esigenze specifiche', 'decreto', '«esigenze» 11 volte'),
    ('specifiche esigenze', 'decreto', 'variante della precedente'),
    ('disabil*', 'decreto', '44 occorrenze; «persone con disabilità» 8 volte, '
     'che è la formula CRPD'),

    # ---- il lessico datato, che il decreto usa esso stesso -----------------
    ('handicap*', 'decreto', '2 occorrenze, fra cui «persone handicappate»: '
     'il §6.1-bis lo ammette come menzione e lo fa annotare come lessico'),
    ('invalid*', 'decreto', '2 occorrenze'),

    # ---- ⚠️ la fragilità sociale, e la distinzione che il decreto impone ---
    #
    # «fragil*» nudo NON è un'etichetta del gruppo: il decreto lo usa anche
    # come tema astratto («il tema della vulnerabilità e della fragilità in
    # relazione ai rischi naturali e antropici è complesso»). Ma nella
    # clausola su cui poggia l'intero studio lo usa per le PERSONE:
    # «con particolare riguardo alle persone in condizioni di fragilità
    # sociale e con disabilità». Quindi conta la LOCUZIONE, non la radice.
    ('fragilita sociale', 'decreto', '⚠️ la clausola dell\'art. 12 D.Lgs '
     '1/2018 che il decreto cita in apertura e su cui poggia la misura. '
     'Risolve il punto che due codificatori indipendenti avevano segnalato '
     'come primo: `fragil*` nudo resta ambiguo, «fragilità sociale» no'),
    ('condizioni di fragilita', 'decreto', 'stessa clausola, altra forma'),

    # ---- autosufficienza e autonomia ---------------------------------------
    ('non autosufficien*', 'decreto', '1 occorrenza, e la tassonomia dei '
     'bisogni elenca «autosufficienza / non autosufficienza»'),
    ('autosufficien*', 'decreto', 'come sopra'),
    ('probabilita di autonomia', 'decreto', '§2.1.3: «persone esposte a '
     'condizioni di maggiore vulnerabilità, con minori probabilità di '
     'autonomia»'),
    ('ridotta autonomia', 'pratica', 'forma corrente nei piani per la stessa '
     'condizione'),
    ('ridotta mobilita', 'pratica', 'idem'),
    ('deambul*', 'decreto', '1 occorrenza; «soggetti non deambulanti» è anche '
     'l\'esempio che il §2.2 dà di «formula generica»'),

    # ---- il sostegno, con il suo lessico quantitativo ----------------------
    ('intensita di sostegno', 'decreto', '§2.3: «capacità di accoglienza di '
     'persone con elevata e molto elevata intensità di sostegno». È il criterio '
     'con cui l\'atto gradua il bisogno'),
    ('livello di sostegno', 'decreto', '§2.1.3: «con indicazione del livello '
     'di sostegno necessario»'),

    # ---- ⚠️ i caregiver, che il decreto nomina sei volte -------------------
    #
    # Non è un termine «extra-decreto»: compare nel §2.1.3, nella tassonomia
    # dei bisogni come categoria propria («necessità di persona di supporto,
    # c.d. "caregiver"»), nel §2.5 sulla formazione e nel §4, dove i
    # caregiver «devono prendere parte attiva» alla valutazione.
    ('caregiver*', 'decreto', '⚠️ 6 occorrenze in quattro disposizioni '
     'distinte. Il requisito `req_caregiver` è quindi fondato sull\'atto, non '
     'sulla domanda di ricerca'),
    ('persona di supporto', 'decreto', 'la tassonomia dei bisogni del §4'),
    ('supporto familiare', 'decreto', '§2.1.3'),
    ('rete di supporto', 'decreto', '2 occorrenze; §2.1.3'),

    # ---- le condizioni, come il decreto le classifica ----------------------
    ('sensorial*', 'decreto', '7 occorrenze'),
    ('intellettiv*', 'decreto', '6 occorrenze'),
    ('cognitiv*', 'decreto', '3 occorrenze'),
    ('psichic*', 'decreto', '2 occorrenze; la tassonomia elenca «intellettiva '
     'e psichica»'),
    ('motori*', 'decreto', '4 occorrenze'),
    ('sord*', 'decreto', '2 occorrenze'),
    ('ciech*', 'decreto', '1 occorrenza'),
    ('elettromedical*', 'decreto', '2 occorrenze; §4, fra le necessità della '
     'sistemazione alloggiativa'),

    # ---- ⚠️ minori e anziani ----------------------------------------------
    ('minor*', 'decreto', '1 occorrenza, più la decisione del §6.1-bis'),
    ('anzian*', 'progetto', '⚠️ **ASSENTE DAL DECRETO.** Entra per decisione '
     'esplicita del §6.1-bis, che si appoggia al §5.3-bis: la tassonomia '
     'dell\'atto è dichiarata aperta. È la voce più esposta a contestazione e '
     'va difesa nel paper, non nascosta'),

    # ---- pratica clinica e corrente, attestata in QUESTO corpus ------------
    ('ipovedent*', 'pratica', 'standard; nei piani del corpus'),
    ('non vedent*', 'pratica', 'standard'),
    ('ipoacus*', 'pratica', 'standard'),
    ('non udent*', 'pratica', 'standard'),
    ('allettat*', 'pratica', 'attestato nel corpus: elenco degli allettati e '
     'dipendenti da dispositivi elettromedicali'),
    ('dializzat*', 'pratica', 'attestato nel corpus in almeno due piani'),
    ('dialisi', 'pratica', 'idem'),
    ('ossigenoterapia', 'pratica', 'attestato nel corpus'),
    ('concentratore di ossigeno', 'pratica', 'attestato nel corpus'),
    ('ventilatore invasivo', 'pratica', 'attestato nel corpus'),
    ('salvavita', 'pratica', 'apparecchiature salvavita'),
    ('autism*', 'pratica', 'CRPD e pratica; assente dal decreto'),
    ('carrozzina', 'pratica', 'pratica'),
    ('cane guida', 'pratica', 'pratica; assente dal decreto'),
    ('ausil*', 'pratica', 'pratica; assente dal decreto'),
]
GRUPPO_CERTO = [t for t, _p, _m in GRUPPO] + list(D.LESSICO_DATATO)
PROVENIENZA = {t: (p, m) for t, p, m in GRUPPO}

# ⚠️ LE DUE CLASSI CHE NON ENTRANO NEL GIUDIZIO.
#
# `fragil*` nudo e `vulnerabil*` sono ambigui PER IL DECRETO STESSO, che li usa
# sia per le persone sia come temi astratti o proprietà del territorio e degli
# edifici. Non vengono mai contati in silenzio: finiscono in una colonna loro,
# e la dimensione di quella colonna è il valore della decisione che resta.
GRUPPO_AMBIGUO = ['fragil*', 'vulnerabil*']

# §6.1-bis, «non contano»: sono tutti, quindi non sono nessuno. Non si cercano
# affatto — stanno qui per essere dichiarati.
GRUPPO_ESCLUSO = ['popolazione', 'cittadini', 'utenza', 'soggetti interessati']


def compila(lista):
    return [(t, re.compile(D.pattern(t), re.I)) for t in lista]


RX_CERTO = compila(GRUPPO_CERTO)
RX_AMBIGUO = compila(GRUPPO_AMBIGUO)
RX_REQ = collections.OrderedDict(
    (nome, compila(termini)) for nome, (_etichetta, termini)
    in D.REQUISITI.items())


def comuni_disponibili():
    if not os.path.isdir(D.CACHE):
        return []
    return sorted(x for x in os.listdir(D.CACHE)
                  if os.path.isdir(os.path.join(D.CACHE, x)))


def trovati(rx_lista, testo):
    return sorted({t for t, rx in rx_lista if rx.search(testo)})


def screening(comune_dir):
    """{requisito: (pagine_certe, pagine_ambigue, pagine_solo_requisito)}"""
    pagine = D.pagine_di(os.path.join(D.CACHE, comune_dir),
                         comune_dir.replace('-', ' ').replace('_', ' '))
    esito = collections.OrderedDict()
    for req in RX_REQ:
        esito[req] = {'certe': [], 'ambigue': [], 'solo_req': 0,
                      'termini': collections.Counter(),
                      'gruppi': collections.Counter()}
    for nome, npag, testo in pagine:
        t = D.normalizza(testo) if hasattr(D, 'normalizza') else testo
        certi = trovati(RX_CERTO, t)
        ambigui = trovati(RX_AMBIGUO, t)
        for req, rx in RX_REQ.items():
            tr = trovati(rx, t)
            if not tr:
                continue
            e = esito[req]
            for x in tr:
                e['termini'][x] += 1
            if certi:
                e['certe'].append((nome, npag))
                for g in certi:
                    e['gruppi'][g] += 1
            elif ambigui:
                e['ambigue'].append((nome, npag))
                for g in ambigui:
                    e['gruppi'][g] += 1
            else:
                e['solo_req'] += 1
    return esito, len(pagine)


def main(argv):
    scelti = [a for a in argv[1:] if not a.startswith('--')]
    disponibili = comuni_disponibili()
    if not scelti and '--tutti' not in argv:
        sys.stdout.buffer.write(
            (__doc__ + '\ndisponibili: %s\n'
             % ', '.join(disponibili)).encode('utf-8', 'replace'))
        return 0
    lista = scelti or disponibili

    righe_csv = []
    R = []
    w = R.append
    w('# Screening dello Stadio 1 — dove non c\'è nulla da giudicare')
    w('')
    w('**GENERATO** da `scripts/fase2_screening.py`: non si modifica a mano.')
    w('')
    w('⚠️ **Questo file non contiene codici.** Dice, per ogni comune e per '
      'ciascuno degli otto requisiti, se esista una pagina in cui un termine '
      'del requisito coesiste con un\'etichetta che nomina il gruppo '
      '(§6.1-bis). Dove non esiste, il codice è **0** e non serve un lettore. '
      'Dove esiste, il codice è **da giudicare** fra 1 e 2, e lo decide una '
      'persona o un agente applicando i quattro test del §6.3.')
    w('')
    w('⚠️ La coesistenza è cercata **sulla stessa pagina**, mentre il codebook '
      'chiede «lo stesso passo o la stessa tabella di funzione»: lo screening '
      'è quindi più largo della regola, e i suoi zeri sono **conservativi**. È '
      'l\'unica ragione per cui possono entrare in tabella.')
    w('')
    w('⚠️⚠️ **La colonna «ambigue» non è un dettaglio.** Raccoglie le '
      'coesistenze in cui l\'unica etichetta presente è `fragil*` o '
      '`vulnerabil*`, che il §6.1-bis **non decide**: la prima non compare fra '
      'le espressioni che contano, della seconda si dice che conta «solo '
      'quando il contesto riguarda inequivocabilmente le persone». Due '
      'codificatori indipendenti le hanno segnalate come primo punto, e su '
      'cinque record su dieci di una tornata il codice poggiava sulla '
      'deduzione che «persone fragili» contasse. **Il numero in quella '
      'colonna è il valore della decisione che resta da prendere.**')
    w('')

    tot = collections.Counter()
    per_req = collections.defaultdict(collections.Counter)
    dettaglio = []
    for com in lista:
        if com not in disponibili:
            w('- ⚠️ `%s` non è in cache: salto.' % com)
            continue
        esito, npagine = screening(com)
        if not npagine:
            w('- ⚠️ `%s`: nessuna pagina leggibile in cache, salto.' % com)
            continue
        riga = {'comune': com, 'pagine': npagine}
        voci = []
        for req, e in esito.items():
            nc, na = len(e['certe']), len(e['ambigue'])
            stato = ('da_giudicare' if nc else
                     ('ambiguo' if na else 'zero'))
            tot[stato] += 1
            per_req[req][stato] += 1
            riga['%s_stato' % req] = stato
            riga['%s_pagine_certe' % req] = nc
            riga['%s_pagine_ambigue' % req] = na
            voci.append((req, stato, nc, na, e))
        righe_csv.append(riga)
        dettaglio.append((com, npagine, voci))
        print('  %-24s %5d pagine  da_giudicare %d, ambiguo %d, zero %d'
              % (com, npagine,
                 sum(1 for _r, s, _c, _a, _e in voci if s == 'da_giudicare'),
                 sum(1 for _r, s, _c, _a, _e in voci if s == 'ambiguo'),
                 sum(1 for _r, s, _c, _a, _e in voci if s == 'zero')))

    n = sum(tot.values())
    w('## Il conto, e che cosa resta da comprare')
    w('')
    w('Comuni passati: **%d**. Celle comune×requisito: **%d**.' %
      (len(righe_csv), n))
    w('')
    w('| esito | celle | % |')
    w('|---|---|---|')
    for k, etichetta in (('zero', '**zero** — nessuna coesistenza, '
                                  'nessun lettore necessario'),
                         ('da_giudicare', '**da giudicare** — 1 o 2, '
                                          'serve un lettore'),
                         ('ambiguo', '⚠️ **ambiguo** — solo `fragil*` o '
                                     '`vulnerabil*`, il §6.1-bis non decide')):
        w('| %s | %d | %.1f%% |' % (etichetta, tot[k],
                                    100.0 * tot[k] / n if n else 0))
    w('')
    if n:
        risparmio = 100.0 * tot['zero'] / n
        w('**Il %.0f%% delle celle non richiede un lettore.** È la quota di '
          'lavoro che lo screening toglie dal conto, e non per '
          'approssimazione: sono celle in cui il requisito e il gruppo non si '
          'incontrano su nessuna pagina del piano.' % risparmio)
        w('')

    w('## Per requisito')
    w('')
    w('| requisito | zero | da giudicare | ambiguo |')
    w('|---|---|---|---|')
    for req in RX_REQ:
        c = per_req[req]
        w('| `%s` | %d | %d | %d |'
          % (req, c['zero'], c['da_giudicare'], c['ambiguo']))
    w('')

    w('## Dove guardare, comune per comune')
    w('')
    w('*Le pagine elencate sono quelle in cui la coesistenza c\'è: sono il '
      'materiale da leggere, non un codice.*')
    w('')
    for com, npagine, voci in dettaglio:
        da = [(r, s, c, a, e) for r, s, c, a, e in voci if s != 'zero']
        if not da:
            w('### %s — %d pagine' % (com, npagine))
            w('')
            w('⚠️ **Nessun requisito ha una coesistenza**: zero su tutti e '
              'otto, senza bisogno di un lettore.')
            w('')
            continue
        w('### %s — %d pagine' % (com, npagine))
        w('')
        for req, stato, nc, na, e in da:
            pag = [p for _f, p in (e['certe'] if nc else e['ambigue'])]
            g = ', '.join('`%s`' % x for x, _v in e['gruppi'].most_common(4))
            t = ', '.join('`%s`' % x for x, _v in e['termini'].most_common(4))
            w('- **`%s`** — %s, %d pagine: %s'
              % (req, stato.replace('_', ' '), nc or na,
                 ', '.join(str(x) for x in sorted(set(pag))[:14])))
            w('  - gruppo: %s · requisito: %s' % (g or '—', t or '—'))
        w('')

    w('---')
    w('')
    w('## Le liste usate, perché sono lo strumento di misura')
    w('')
    w('| etichetta | provenienza | motivo |')
    w('|---|---|---|')
    for term, prov, mot in GRUPPO:
        w('| `%s` | %s | %s |' % (term, prov, mot))
    w('')
    w('Più il lessico datato del §5.6, che il §6.1-bis ammette come menzione: '
      '%s.' % ', '.join('`%s`' % x for x in D.LESSICO_DATATO))
    w('')
    conta = collections.Counter(p for _t, p, _m in GRUPPO)
    w('Provenienza: **%d dal decreto**, %d dalla pratica, %d per decisione '
      'del progetto.' % (conta['decreto'], conta['pratica'], conta['progetto']))
    w('')
    w('⚠️ **Ambigue, il codebook non decide:** %s.'
      % ', '.join('`%s`' % x for x in GRUPPO_AMBIGUO))
    w('')
    w('**Escluse** (§6.1-bis, «sono tutti, quindi non sono nessuno») e quindi '
      'non cercate: %s.' % ', '.join('`%s`' % x for x in GRUPPO_ESCLUSO))
    w('')

    io.open(FUORI_MD, 'w', encoding='utf-8', newline='\n').write(
        '\n'.join(R) + '\n')
    if righe_csv:
        campi = ['comune', 'pagine']
        for req in RX_REQ:
            campi += ['%s_stato' % req, '%s_pagine_certe' % req,
                      '%s_pagine_ambigue' % req]
        with io.open(FUORI_CSV, 'w', encoding='utf-8-sig', newline='') as fh:
            wr = csv.DictWriter(fh, fieldnames=campi, delimiter=';',
                                lineterminator='\n')
            wr.writeheader()
            for r in righe_csv:
                wr.writerow(r)
    sys.stdout.buffer.write(
        ('\nScritti %s e %s\ncomuni %d, celle %d: zero %d, da giudicare %d, '
         'ambiguo %d\n'
         % (FUORI_MD, FUORI_CSV, len(righe_csv), n, tot['zero'],
            tot['da_giudicare'], tot['ambiguo'])).encode('utf-8', 'replace'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
