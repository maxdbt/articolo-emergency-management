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

# Regioni con repository pubblico dei piani comunali, da codebook.md §7.2 e §7.4.
# 'no' = verificato assente; voce mancante = ancora da verificare.
# ⚠️ Allineato al codebook v1.10: la voce 'Marche' diceva «SI - repository reale»,
# che il §7.4 ha corretto in modo esplicito (la cartella regionale contiene gli
# indirizzi PER REDIGERE i piani, non i piani). Mandava l'agente su una pista morta.
PORTALE = {
    # verificate assenti (§7.4)
    'Lombardia': 'no (PPC online e riservato agli uffici tecnici)',
    'Emilia-Romagna': 'no (solo piani regionali e provinciali)',
    'Veneto': 'no (solo bandi e linee guida di conformita)',
    'Sardegna': 'no (portale orientato ad allerte)',
    'Molise': 'no (nessuna sezione Pianificazione)',
    'Umbria': 'no',
    'Abruzzo': 'no (linee guida D.G.R. 521/2018)',
    'Calabria': 'no (linee guida D.G.R. 160/2025)',
    'Marche': 'no (la cartella regionale contiene gli indirizzi per REDIGERE i '
              'piani, non i piani: §7.4). Nota: www.regione.marche.it serve un '
              'CAPTCHA Radware, usare static.regione.marche.it',
    'Piemonte': 'no (§7.4)',
    'Liguria': 'no (§7.4)',
    'Lazio': 'no (§7.4)',
    'Basilicata': 'no (§7.4)',
    'Sicilia': 'no (§7.4)',
    "Valle d'Aosta/Vallée d'Aoste": 'no (§7.4)',
    'Trentino-Alto Adige/Südtirol': 'P.A. Bolzano no; P.A. Trento da riverificare (§7.4)',
    # esistenti, con lo statuto che il codebook gli assegna
    'Friuli-Venezia Giulia': "SI — pianiemergenza.protezionecivile.fvg.it/"
                             "municipalities/<ISTAT>/sections.pdf scarica il piano "
                             "senza autenticazione; /sections/attachments da' gli "
                             "estremi della delibera. L'unico vero repository "
                             "pubblico d'Italia, porta al rango `delibera` (§7.2)",
    'Campania': "SI — elenco regionale 20260608elencoPiani.pdf, con numero e data "
                "della delibera piu' il link per ogni comune: rango `delibera` "
                "(§7.2). Attenzione a R6-ter: prevale la fonte comunale, e le date "
                "tipo 01/01/<anno> sono SEGNAPOSTO, non date reali",
    'Toscana': 'SOLO CONTROLLO INCROCIATO — Google My Map estraibile in KML, 273 '
               'comuni con anno, stato istruttorio e URL. NON entra nella gerarchia '
               'di `piano_anno_fonte` (§7.4): se concorda con la fonte trovata '
               'aumenta la confidenza, se discorda il caso va allo Stadio 3 e la '
               'discordanza si registra in `note`',
    'Puglia': "elenco regionale INCOMPLETO — mancano 4 capoluoghi su 8 benche' il "
              "DPC dia la Puglia al 100%: MAI usarlo come prova di assenza (§7.4)",
}

# Piattaforme note per cui esiste una ricetta nel codebook §5.
NOTE_PIATTAFORMA = {
    # ⚠️ Riscritta sulla v1.6/v1.7: la formulazione precedente era quella che il
    # codebook marca come «vecchia, da usare solo in fallback», e sovrastimava il
    # problema attribuendolo a tutti i capoluoghi veneti. Verificato falso: fra i
    # veneti solo Belluno e' su MyPortal 3 (Verona e' Opencontent/eZ, Padova SPA
    # Angular con backend Drupal JSON:API, Venezia Drupal 7 server-side).
    'Veneto': ('guscio SPA costante — un sito che restituisce lo stesso guscio a '
               'qualunque URL NON autorizza mai a codificare `nr`: e\' il segnale '
               'che serve scavare. Regola diagnostica in 3 passi (§5): GET /build.js '
               '-> 200 = MyPortal 3, 404/410 = altra piattaforma; poi '
               '/myportal/<IPA>/api/portal/info; poi grep dell\'IPA nel bundle JS '
               '(pattern C_[A-Z][0-9]{3}). Se e\' MyPortal usare la ricetta '
               'COLLAUDATA v1.7: POST /api/search-advanced per trovare gli slug, e '
               'POST /myportal/<IPA>/content/contents?resolveAttachments=true '
               'SENZA il segmento /api/ per risolvere gli allegati'),
    'Sardegna': ('Template regionale sardo / Comunweb: allegati in '
                 '/.galleries/doc-<sezione>/; provare sempre il sottodominio '
                 'download.<dominio>, che sopravvive al rifacimento del sito'),
    'Toscana': ('il KML regionale e\' un controllo incrociato, non una fonte: la '
                'rilevazione va fatta comunque sul sito comunale'),
}

# Comuni per cui il registro DPC 2022 dice qualcosa che cambia l'attesa a priori.
# Serve perche' R4 ammette `piano_presente = no` solo dove una fonte attesta
# l'assenza, e il registro DPC e' l'unica fonte di quel tipo esistente.
DPC_AVVERTENZA = {
    'no': ("⚠️ **ASSENZA ATTESTATA DAL DPC.** E' uno dei soli 5 capoluoghi per cui "
           "esiste una fonte ufficiale che attesta l'assenza del piano, e quindi "
           "uno dei soli candidati legittimi a `piano_presente = no` ai sensi di "
           "R4. Su tutti gli altri comuni l'esito negativo e' `nr`. Verificare "
           "comunque sul sito comunale: il registro e' del 21/07/2022"),
    'cella_vuota': ("⚠️ **CELLA VUOTA NEL REGISTRO DPC — NON equivale ad assenza.** "
                    "E' una lacuna di rilevazione regionale (tutte e 8 le celle "
                    "vuote dei 109 sono piemontesi) e va trattata come DATO "
                    "MANCANTE, non come prova. Nessuna attesa a priori: la "
                    "rilevazione decide da sola"),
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
        # avvertenze sul registro DPC: toccano R4, quindi vanno in testa alle note
        # di regione. Raggruppate per avvertenza, perche' in Piemonte valgono per
        # tutti e 8 i comuni e ripeterle 5 volte rende il lotto illeggibile.
        per_avvertenza = {}
        for r in gruppo:
            av = DPC_AVVERTENZA.get(r['dpc_piano_2022'].strip())
            if av:
                per_avvertenza.setdefault(av, []).append(r['comune'])
        for av, comuni in per_avvertenza.items():
            righe.append('- **%s** — %s' % (', '.join(comuni), av))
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
