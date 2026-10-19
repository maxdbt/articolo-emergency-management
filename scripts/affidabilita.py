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
import re
import sys
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RACCOLTA = os.path.join(BASE, 'raccolta')
# ⚠️ Le due tornate di doppia codifica NON si sommano: la prima (campione
# interim, cecita' parziale) e la seconda (campione cieco dai non nominati)
# misurano cose diverse, e metterle nello stesso calcolo darebbe un numero che
# non significa niente. Vivono in cartelle diverse e scrivono referti diversi.
# E' la lezione della voce 13: due sorgenti, due uscite, mai una sola.
TORNATE = {
    'verifica': ('affidabilita.md',
                 'campione interim (cecita PARZIALE: il codebook nomina 11 '
                 'dei 12 comuni)'),
    'verifica_cieca': ('affidabilita_cieca.md', 'campione cieco estratto dal '
                       'bacino dei comuni che il codebook non nomina'),
}
_cart = 'verifica'
if '--verifica' in sys.argv:
    _cart = sys.argv[sys.argv.index('--verifica') + 1].strip('/' + chr(92))
if _cart not in TORNATE:
    raise SystemExit('Cartella di verifica sconosciuta: %r. Attese: %s'
                     % (_cart, ', '.join(TORNATE)))
VERIFICA = os.path.join(BASE, _cart)
FRAME = os.path.join(BASE, 'frame.csv')
OUT = os.path.join(BASE, TORNATE[_cart][0])
TORNATA = TORNATE[_cart][1]
SEME = 20261007   # seme fisso: il campione deve essere riproducibile e dichiarabile

NOMINALI = ['piano_presente', 'materiali_comunicativi',
            'coordinamento_locale', 'censimento_persone']
ORDINALI = ['coinvolgimento_disabili']
NUMERICI = ['piano_anno']


def concordanza(coppie, categorie=None, pesi=None):
    """Statistiche di concordanza fra due codificatori.

    Ritorna un dizionario con:
      n          numero di coppie
      po         concordanza osservata (pesata, se richiesto)
      cohen      kappa di Cohen, oppure None se non definito
      ac1        AC1 di Gwet
      bp         coefficiente di Brennan-Prediger
      degenere   'prima' / 'seconda' / 'entrambe' / None, se un marginale e' costante

    **Perche' non basta il kappa di Cohen.** Il kappa usa i marginali dei due
    codificatori per stimare la concordanza attesa per caso. Quando un
    codificatore assegna la stessa categoria a TUTTI i casi - cioe' il suo
    marginale e' degenere - la concordanza attesa diventa uguale a quella
    osservata e il kappa collassa a 0 **qualunque sia l'accordo reale**. E' il
    paradosso di Cohen (Feinstein & Cicchetti 1990), e su questo dataset non e'
    un'ipotesi: tre variabili su quattro hanno il 92% di accordo e kappa 0,000,
    perche' la prima codifica assegna lo stesso valore a tutti e 12 i comuni.
    Riportare «molto scarso» sarebbe un'affermazione falsa.

    Si riportano quindi tre coefficienti corretti per il caso piu' la
    concordanza osservata:
      - **Cohen**: lo standard, da riportare ma inutilizzabile sui marginali degeneri;
      - **AC1 di Gwet**: costruito per essere robusto alla prevalenza estrema;
      - **Brennan-Prediger**: concordanza attesa uniforme, 1/k, indipendente dai marginali.
    """
    if not coppie:
        return {'n': 0, 'po': None, 'cohen': None, 'ac1': None, 'bp': None,
                'degenere': None}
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

    # marginale degenere: un codificatore ha usato una sola categoria
    usate_a = sum(1 for x in ra if x)
    usate_b = sum(1 for x in rb if x)
    if usate_a <= 1 and usate_b <= 1:
        degenere = 'entrambe'
    elif usate_a <= 1:
        degenere = 'prima'
    elif usate_b <= 1:
        degenere = 'seconda'
    else:
        degenere = None

    # Cohen
    pe_c = sum(w(i, j) * ra[i] * rb[j]
               for i in range(k) for j in range(k)) / float(n * n)
    cohen = None if abs(1.0 - pe_c) < 1e-12 else (po - pe_c) / (1.0 - pe_c)

    # Gwet AC1: pi_i = (ra_i + rb_i) / 2n, pe = somma pesata di pi_i (1 - pi_i)
    pi = [(ra[i] + rb[i]) / (2.0 * n) for i in range(k)]
    if k > 1:
        pe_g = sum(pi[i] * (1.0 - pi[i]) for i in range(k)) / float(k - 1)
        ac1 = None if abs(1.0 - pe_g) < 1e-12 else (po - pe_g) / (1.0 - pe_g)
    else:
        ac1 = 1.0 if po > 0.999 else None

    # Brennan-Prediger: concordanza attesa uniforme
    if k > 1:
        pe_b = 1.0 / k
        bp = (po - pe_b) / (1.0 - pe_b)
    else:
        bp = 1.0 if po > 0.999 else None

    return {'n': n, 'po': po, 'cohen': cohen, 'ac1': ac1, 'bp': bp,
            'degenere': degenere}


def interpreta(k):
    if k is None:
        return 'non definito'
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


def lettura(st):
    """Lettura complessiva, che tiene conto del paradosso."""
    if st['degenere'] == 'entrambe' and st['po'] is not None and st['po'] > 0.999:
        return ('concordanza totale su un unico valore: nessuna varianza da ' +
                'spiegare, kappa non definito')
    if st['degenere']:
        return ('**paradosso di Cohen**: marginale della %s codifica costante, '
                'kappa non informativo - leggere AC1 e BP' % st['degenere'])
    base = st['cohen'] if st['cohen'] is not None else st['ac1']
    return interpreta(base)


def leggi(cartella, filtro_coder=None):
    out = {}
    for p in sorted(glob.glob(os.path.join(cartella, '*.json'))):
        with io.open(p, encoding='utf-8') as fh:
            d = json.load(fh)
        if filtro_coder and not str(d.get('coder', '')).startswith(filtro_coder):
            continue
        out[str(d.get('id_comune', '')).zfill(6)] = d
    return out


SEME_CIECO = 20261019   # seconda estrazione, dal bacino dei non nominati
CODEBOOK = os.path.join(BASE, 'codebook.md')


def bacino_non_nominati():
    """(non_nominati, nominati): i comuni che il codebook NON cita.

    Il campione interim aveva un difetto strutturale e non riparabile: il
    codebook **nomina 11 dei suoi 12 comuni** nei propri esempi, quindi il
    secondo codificatore non era cieco e il kappa misurava la memoria degli
    esempi invece della chiarezza delle regole.

    ⚠️ Il bacino si **restringe a ogni versione del codebook**, perche' ogni
    regola nuova cita il suo caso d'origine: era 58 quando il RUNBOOK lo
    scrisse, ed e' 38 alla v1.25. E' una tensione strutturale da dichiarare:
    il codebook diventa piu' chiaro nominando casi, e ogni caso nominato
    toglie un comune da quelli su cui la chiarezza si puo' misurare in cieco.
    Per questo il bacino si **ricalcola** a ogni estrazione invece di essere
    scritto a mano da qualche parte.

    Il confronto e' su parola intera: senza, «Reggio» farebbe scattare sia
    Reggio nell'Emilia sia Reggio di Calabria. In dubbio si considera
    NOMINATO, cioe' si esclude dal bacino: e' la direzione conservativa."""
    testo = io.open(CODEBOOK, encoding='utf-8').read()
    with io.open(FRAME, encoding='utf-8-sig') as fh:
        righe = list(csv.DictReader(fh, delimiter=';'))
    nominati, liberi = [], []
    for r in righe:
        confine = (r'(?<![A-Za-zÀ-ÿ])%s(?![A-Za-zÀ-ÿ])'
                   % re.escape(r['comune']))
        (nominati if re.search(confine, testo) else liberi).append(
            (r['id_comune'], r['comune']))
    return liberi, nominati


def estrai_campione(n):
    liberi, nominati = bacino_non_nominati()
    if n > len(liberi):
        print('Il bacino dei non nominati e\' di %d comuni: non se ne possono '
              'estrarre %d.' % (len(liberi), n))
        return
    rnd = random.Random(SEME_CIECO)
    camp = sorted(rnd.sample(liberi, n))
    print('Bacino: %d comuni non nominati dal codebook (su 109; %d nominati).'
          % (len(liberi), len(nominati)))
    print('Campione cieco (seme %d, n=%d):' % (SEME_CIECO, n))
    for cid, nome in camp:
        print('   %s  %s' % (cid, nome))
    path = os.path.join(BASE, 'log', 'campione_doppia_codifica.txt')
    if not os.path.isdir(os.path.dirname(path)):
        os.makedirs(os.path.dirname(path))
    with io.open(path, 'w', encoding='utf-8') as fh:
        fh.write('# Campione per la doppia codifica cieca\n')
        fh.write('# Estratto da scripts/affidabilita.py --campione %d\n' % n)
        fh.write('# seme=%d  bacino=%d non nominati dal codebook (v. '
                 'bacino_non_nominati())\n' % (SEME_CIECO, len(liberi)))
        fh.write('# I %d comuni nominati dal codebook sono esclusi: su di '
                 'loro la cecita\' non e\' ottenibile.\n#\n' % len(nominati))
        for cid, nome in camp:
            fh.write('%s\t%s\n' % (cid, nome))
        fh.write('#\n# BACINO COMPLETO (per chi volesse rifare l\'estrazione):\n')
        for cid, nome in liberi:
            fh.write('# %s\t%s\n' % (cid, nome))
    print('Scritto: %s' % path)


def avvertenza_cohen(a, b, comuni):
    """L'avvertenza sul paradosso di Cohen: la SPIEGAZIONE e' generale, i
    NUMERI sono di questa tornata e si calcolano.

    Erano scritti a mano con i valori del campione interim -- «tutti e 12 i
    comuni», «92%», «kappa 0,000» -- e sulla tornata cieca sarebbero stati
    numeri di un altro campione sotto l'etichetta di questo."""
    degeneri = []
    for campo in NOMINALI + ORDINALI:
        coppie = [(str(a[c].get(campo, '')), str(b[c].get(campo, '')))
                  for c in comuni]
        st = concordanza(coppie)
        if st['degenere']:
            degeneri.append((campo, st))
    testa = ('> **1. Il kappa di Cohen non e affidabile quando un marginale e '
             'costante**, e non per un difetto dei dati. Il kappa stima la '
             'concordanza attesa per caso dai marginali dei due codificatori; '
             'quando un codificatore assegna la stessa categoria a **tutti** i '
             'casi, la concordanza attesa diventa uguale a quella osservata e '
             'il coefficiente collassa a 0 qualunque sia l\'accordo reale. E '
             'il **paradosso di Cohen**. Si riportano percio sempre anche '
             '**AC1 di Gwet** e **Brennan-Prediger**, costruiti per resistere '
             'alla prevalenza estrema, e la concordanza osservata grezza.')
    if not degeneri:
        return testa + ('\n>\n> In questa tornata **nessun marginale e '
                        'degenere**: il kappa e interpretabile su tutte le '
                        'variabili, e concorda con gli altri due coefficienti.')
    voci = ', '.join('`%s` (accordo %.0f%%, kappa %s)'
                     % (c, 100 * st['po'],
                        ('%.3f' % st['cohen']) if st['cohen'] is not None
                        else 'non definito')
                     for c, st in degeneri)
    return testa + ('\n>\n> In questa tornata il marginale e costante su '
                    '**%d variabili su %d**: %s. Su quelle il kappa **non va '
                    'letto**.' % (len(degeneri), len(NOMINALI) + len(ORDINALI),
                                  voci))


def intestazione_tornata():
    """Come e' stato estratto il campione di QUESTA tornata, dai dati."""
    if _cart == 'verifica':
        return ('Campione interim estratto con seme fisso **20261010** dai '
                'comuni gia codificati (`log/campione_interim.md`).')
    liberi, nominati = bacino_non_nominati()
    return ('Campione estratto con seme **%d** dal bacino dei **%d comuni che '
            'il codebook NON nomina** (su 109; ne nomina %d). Bacino completo '
            'e campione in `log/campione_doppia_codifica.txt`, rifacibile. '
            'Primi codificatori: Sonnet; secondi codificatori: Opus — un '
            'coefficiente fra due istanze dello stesso modello misurerebbe il '
            'bias condiviso, non la chiarezza del codebook.'
            % (SEME_CIECO, len(liberi), len(nominati)))


def avvertenza_cecita(comuni):
    """L'avvertenza 2 dice cose OPPOSTE nelle due tornate, e va detta giusta.

    Nella prima la cecita' era parziale e i coefficienti sono gonfiati verso
    l'alto; nella seconda e' piena, ed e' tutto il punto della tornata."""
    if _cart == 'verifica':
        return ('> **2. La cecita di questo campione e parziale, per un '
                'difetto di disegno.** Il protocollo impone al secondo '
                'codificatore di leggere integralmente il codebook, ma il '
                'codebook documenta i propri casi d\'origine e nomina **11 dei '
                '12 comuni** del campione, in alcuni casi col codice '
                'assegnato. I coefficienti sono quindi **gonfiati verso '
                'l\'alto** in misura disomogenea. Dettaglio e rimedio in '
                '`log/arbitraggio.md`.')
    liberi, nominati = bacino_non_nominati()
    nomi_campione = set(c for c in comuni)
    dentro = [n for i, n in nominati if i in nomi_campione]
    if dentro:
        return ('> **2. ⚠️ La cecita e COMPROMESSA**: il codebook nomina %d '
                'comuni di questo campione (%s). Non doveva succedere: il '
                'campione e estratto dal bacino dei non nominati, quindi o il '
                'codebook e cambiato dopo l\'estrazione, o il bacino e stato '
                'calcolato male. **Rifare l\'estrazione prima di usare questi '
                'numeri.**' % (len(dentro), ', '.join(sorted(dentro))))
    return ('> **2. La cecita di questo campione e PIENA**, ed e il motivo per '
            'cui esiste questa tornata. Nessuno dei %d comuni e nominato dal '
            'codebook, verificato al momento del calcolo. La prima tornata '
            'aveva il difetto opposto — il codebook nominava 11 dei suoi 12 '
            'comuni — e i suoi coefficienti erano gonfiati verso l\'alto.\n>\n'
            '> ⚠️ **Tensione strutturale da dichiarare nel paper:** il bacino '
            'si restringe a ogni versione del codebook, perche ogni regola '
            'nuova cita il suo caso d\'origine. Era 58 comuni quando il RUNBOOK '
            'lo scrisse, e **%d** alla v1.25. Il codebook diventa piu chiaro '
            'nominando casi, e ogni caso nominato toglie un comune da quelli '
            'su cui la chiarezza si puo misurare in cieco.\n>\n'
            '> ⚠️ **n = %d e un campione sottile.** Con cosi pochi casi '
            'l\'intervallo di confidenza di un coefficiente e largo e un solo '
            'disaccordo lo sposta di molto: serve a decidere se ricodificare, '
            'non a essere citato come se fosse stabile.'
            % (len(comuni), len(liberi), len(comuni)))


def main():
    if '--campione' in sys.argv:
        estrai_campione(int(sys.argv[sys.argv.index('--campione') + 1]))
        return

    # ⚠️ Presidio contro un errore metodologico facile e invisibile.
    # L'affidabilita si misura sulle due codifiche INDIPENDENTI. Dopo
    # l'arbitraggio la prima codifica e' stata spostata verso la seconda sui
    # disaccordi dove la seconda aveva ragione, quindi ricalcolare i coefficienti
    # misura la nostra riconciliazione e non la concordanza fra codificatori: su
    # questo dataset `piano_presente` passerebbe da 0,917 a 1,000 di accordo
    # perfetto, che e' accordo PER COSTRUZIONE. Il report valido e' lo snapshot
    # pre-arbitraggio, congelato.
    if os.path.exists(OUT) and '--forza' not in sys.argv:
        with io.open(OUT, encoding='utf-8') as fh:
            if 'SNAPSHOT PRE-ARBITRAGGIO' in fh.read(2000):
                print('%s e congelato allo stato PRE-ARBITRAGGIO.' % OUT)
                print('Rigenerarlo dopo l\'arbitraggio produce numeri privi di '
                      'significato: misurerebbero la riconciliazione, non la')
                print('concordanza fra codificatori. Vedi l\'avvertenza in testa '
                      'al file e log/arbitraggio.md.')
                print('')
                print('Per una NUOVA tornata di doppia codifica: rimuovere il file '
                      'e rieseguire. Per forzare comunque: --forza')
                return

    a = leggi(RACCOLTA)
    b = leggi(VERIFICA, filtro_coder='doppia')
    comuni = sorted(set(a) & set(b))
    if not comuni:
        print('Nessuna coppia di codifiche da confrontare.')
        print('Prima: python -I scripts/affidabilita.py --campione 22')
        return

    def num(x):
        return ('%.3f' % x) if x is not None else '—'

    def riga(nome, tipo, st):
        return '| `%s` | %s | %d | %s | %s | %s | %s | %s |' % (
            nome, tipo, st['n'], num(st['po']), num(st['cohen']),
            num(st['ac1']), num(st['bp']), lettura(st))

    # ⚠️ L'intestazione e le avvertenze descrivono LA TORNATA ESEGUITA, e si
    # ricavano dai dati invece di essere scritte a mano. Erano fisse sulla
    # prima tornata — seme 20261010, `campione_interim.md`, «la cecita' e'
    # parziale» — e sulla tornata cieca avrebbero prodotto numeri corretti
    # sotto un'etichetta falsa. E' la voce 29: il dato giusto con il nome di
    # un altro.
    righe = ['# Affidabilita della codifica — Fase 1', '',
             'Tornata: **%s**.' % TORNATA,
             'Doppia codifica cieca su **%d comuni**.' % len(comuni),
             intestazione_tornata(),
             'Soglia di accettabilita adottata: **0,70**.', '',
             '> ⚠️ **Due avvertenze da leggere prima dei numeri.**',
             '>',
             avvertenza_cohen(a, b, comuni),
             '>',
             avvertenza_cecita(comuni), '',
             '## Coefficienti', '',
             '| Variabile | Tipo | n | accordo | Cohen | Gwet AC1 | Brennan-Prediger | Lettura |',
             '|---|---|---|---|---|---|---|---|']

    for campo in NOMINALI:
        coppie = [(str(a[c].get(campo, '')), str(b[c].get(campo, ''))) for c in comuni]
        righe.append(riga(campo, 'nominale', concordanza(coppie)))

    for campo in ORDINALI:
        coppie = [(int(a[c].get(campo, 0) or 0), int(b[c].get(campo, 0) or 0))
                  for c in comuni]
        righe.append(riga(campo, 'ordinale 0-3 (pesi quadratici)',
                          concordanza(coppie, categorie=[0, 1, 2, 3],
                                      pesi='quadratico')))
        # anche la versione binarizzata, che e' quella usata nei risultati
        cb = [('si' if x >= 2 else 'no', 'si' if y >= 2 else 'no') for x, y in coppie]
        righe.append(riga('coinvolgimento_binario', 'derivata', concordanza(cb)))

    for campo in NUMERICI:
        # l'anno non e' una scala categoriale: si riporta la concordanza esatta,
        # non un coefficiente corretto per il caso
        acc = sum(1 for c in comuni
                  if str(a[c].get(campo, '')).strip() == str(b[c].get(campo, '')).strip())
        righe.append('| `%s` | anno (concordanza esatta) | %d | %.3f | — | — | — | '
                     '%d/%d identici |' % (campo, len(comuni),
                                           acc / float(len(comuni)), acc, len(comuni)))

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
