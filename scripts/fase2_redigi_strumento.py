# -*- coding: utf-8 -*-
"""Costruisce la COPIA REDATTA del codebook di Fase 2 per la doppia codifica cieca.

Il problema. Il §7 del codebook e' scritto SUI casi gia' codificati, e quindi
riporta i conteggi osservati, le distribuzioni dei codici e gli esiti della Fase
1. Darlo al secondo codificatore non sarebbe una doppia codifica cieca: sarebbe
un dettato.

La soluzione, e perche' questa e non un'altra. Si potrebbe togliere il §7 del
tutto, ma allora i due codificatori userebbero strumenti DIVERSI e l'accordo non
misurerebbe piu' la riproducibilita' della scala: misurerebbe la differenza fra
avere e non avere la lista dei falsi positivi. Quindi si tiene il §7 e si toglie
cio' che identifica il caso o suggerisce il codice. I MECCANISMI restano --
«accessibilita' puo' significare raggiungibilita' viaria», «un termine dentro un
nome proprio non e' lessico del piano» -- perche' quelli sono lo strumento.

Si togliono le sezioni che riportano esiti: il §1 e il §2 (esiti e ipotesi della
Fase 1), il §7.6 (distribuzioni osservate dei codici), il §7.7 (l'incrocio fra le
fasi, che dichiara quanti comuni producono un formato accessibile: su 200 celle
una sola, ed e' il prior piu' forte del documento) e il §9.

⚠️ Il §7.7 e' il motivo per cui questo script esiste come script. Nella v0.2 non
c'era; e' nato il 26/10 e porta la riga che riassume il risultato della Fase 2.
Una redazione fatta a mano, o uno script di lavoro riscritto a ogni tornata, lo
avrebbe lasciato passare alla prima occasione.

Uso:  python -I scripts/fase2_redigi_strumento.py [--uscita PERCORSO]
"""
import argparse
import glob
import io
import json
import os
import re
import sys

SORGENTE = 'FASE2_codebook_bozza.md'
RACCOLTA = os.path.join('raccolta', '*.json')

# Nomi che non sono comuni del campione ma identificano un caso o una regione.
# I 109 nomi dei comuni si leggono da `raccolta/`: una lista battuta a mano
# dimentica un comune e quel comune resta in chiaro nello strumento.
ALTRI_NOMI = [
    'Urbino', 'Osimo', 'Marche', 'marchigian', 'marchigiani', 'marchigiane',
    'marchigiano', 'Friuli', 'FVG', 'Liguria', 'ligure', 'Campania',
    'Lombardia', 'Abruzzo', 'Piemonte', 'Veneto', 'Toscana', 'Umbria',
    'Sicilia', 'Sardegna', 'Calabria', 'Puglia', 'Basilicata', 'Molise',
    'Lazio', 'Emilia',
]


def nomi_comuni():
    """I nomi dei 109, nelle forme in cui possono comparire nel testo."""
    fuori = set()
    for p in sorted(glob.glob(RACCOLTA)):
        n = (json.load(io.open(p, encoding='utf-8')) or {}).get('comune')
        if not n:
            continue
        fuori.add(n)
        fuori.add(n.replace(' ', '-'))
        fuori.add(n.replace(' ', '_'))
        # «Reggio nell'Emilia» va cancellato anche come «Reggio»
        for pezzo in re.split(r"[ \-']", n):
            if len(pezzo) > 3 and pezzo[0].isupper():
                fuori.add(pezzo)
    assert len(fuori) > 100, 'letti troppo pochi nomi da %s: %d' % (
        RACCOLTA, len(fuori))
    return sorted(fuori | set(ALTRI_NOMI), key=len, reverse=True)


def taglia(testo, inizio, fine, sostituto):
    """⚠️ Fallisce invece di tagliare a vuoto.

    La prima versione, quando non trovava il marcatore di FINE, poneva
    j = len(testo) e cancellava tutto da `inizio` alla fine del file: un
    marcatore accentato non corrispondente («Unita» contro «Unità») ha ridotto
    lo strumento da 42.761 caratteri a 2.526. Uno strumento di misura troncato
    in silenzio e' peggio di uno sbagliato, perche' il secondo codificatore non
    saprebbe che gli manca."""
    i = testo.find(inizio)
    assert i >= 0, 'marcatore di inizio non trovato: %r' % inizio[:60]
    if fine is None:
        return testo[:i] + sostituto
    j = testo.find(fine, i + 10)
    assert j > i, 'marcatore di fine non trovato: %r' % fine[:60]
    return testo[:i] + sostituto + testo[j:]


OMESSA = ('*(Sezione omessa in questa copia: riporta esiti osservati.)*\n\n'
          '---\n\n')

INTESTAZIONE = """> # ⚠️ COPIA REDATTA PER LA DOPPIA CODIFICA CIECA
>
> Questa non e' la versione di lavoro del codebook. E' una copia da cui sono
> stati rimossi: i nomi dei comuni e delle regioni, i numeri di pagina, i casi
> d'origine delle regole, ogni codice assegnato e ogni distribuzione osservata.
>
> Le regole e i meccanismi dei falsi positivi sono INTATTI, perche' sono lo
> strumento di misura e togliere quelli renderebbe la doppia codifica un
> confronto fra strumenti diversi invece che fra codificatori.
>
> Dove leggi `[comune]`, `[pagina]`, `[conteggio]`, `[quota]` o `[somma]`,
> c'era un'informazione che ti identificherebbe il caso o ti suggerirebbe il
> codice. **Non cercarla.**
>
> I codici che trovi enunciati nelle REGOLE — «vale 2, mai 3», «vale codice 1,
> mai 2» — non sono verdetti su casi: sono lo strumento, e sono intatti.

"""


def redigi(t, comuni):
    # 1. le sezioni che riportano esiti
    #    ⚠️ 7.6 E 7.7 insieme: il 7.7 dichiara che su 200 celle una sola
    #    registra un formato accessibile. Non c'e' prior piu' forte.
    # ⚠️ Il preambolo del §6 e' la fuga piu' grave che questo script possa
    # lasciare passare, e la v0.4 l'ha introdotta. Spiega perche' la scala e'
    # stata riscritta, e per spiegarlo cita l'accordo misurato (0,306) e la
    # DIREZIONE dell'errore dell'autore: «2 dove i ciechi 1 in 38 casi contro
    # 7», «dei 14 codici 3 nessuno dei tre ne ha assegnato uno». Darlo al
    # codificatore della tornata successiva equivale a dirgli «codifica piu'
    # basso dell'autore e non usare il 3»: non e' un prior sul caso, e' un
    # prior sulla scala intera. Le regole che seguono restano tutte.
    t = taglia(t, '> ⚠️ **Perché questa sezione è stata riscritta',
               '### 6.1',
               '*(Preambolo omesso in questa copia.)*' + chr(10)*2)
    # ⚠️ E il motivo della v0.5 dentro il §6.1, che e' la stessa fuga in forma
    # peggiore: dice che leggere la regola in un modo «gonfia tutte le somme di
    # circa 3-4 punti» e che un solo valore ha preso quattro casi su cinque.
    # E' un prior sulla DISTRIBUZIONE, cioe' sul risultato. La REGOLA resta --
    # «non concorre al codice: vale 0», la scala monotona nel recepimento, il
    # campo nuovo -- e sparisce soltanto il racconto di come ci siamo arrivati.
    t = taglia(t, '⚠️ **E «vale 0» è una correzione alla v0.4',
               '> **La scala è monotona nel *recepimento*',
               '')
    t = taglia(t, '### 7.6', '## 8. Protocollo di lettura', OMESSA)
    t = taglia(t, '## 9. Che cosa serve decidere', None,
               '*(Sezione omessa in questa copia.)*\n')
    t = taglia(t, '## 2. Unità di analisi', '## 3. Regole della Fase 1',
               '## 2. Unita di analisi\n\n**Unita di analisi:** il singolo '
               'piano comunale, nella versione che la Fase 1 ha codificato: '
               'un solo piano per comune, il vigente, non l\'adottato.\n\n'
               + OMESSA)
    t = taglia(t, '## 1. La domanda', '## 2. Unita di analisi',
               '## 1. La domanda\n\nLa Fase 1 ha misurato il **processo**: '
               'chi ha partecipato alla redazione del piano. La Fase 2 misura '
               'il **contenuto**: che cosa il piano prevede per le persone '
               'con specifiche necessita\'. Le due domande sono '
               'indipendenti.\n\n' + OMESSA)

    # ⚠️ La riga della VERSIONE racconta la storia dello strumento, e la
    # storia di questo strumento include che una sua versione e' collassata:
    # «la v0.4 applicata ai 29 comuni ha fatto collassare la scala a una
    # costante». Al codificatore cieco serve sapere QUALE versione sta
    # applicando, non come ci si e' arrivati.
    t = re.sub(r'(?m)^\*\*Versione ([0-9.]+) — BOZZA.*$',
               r'**Versione \1 — BOZZA, non congelata** '
               r'*(cronologia omessa in questa copia)*', t, count=1)

    # 2. le colonne «caso d'origine» delle tabelle del §7
    righe = []
    for r in t.split('\n'):
        if (r.startswith('|') and r.count('|') >= 4
                and any(c in r for c in comuni)):
            celle = r.split('|')
            r = '|'.join(celle[:-2] + [''])
        righe.append(r)
    t = '\n'.join(righe)
    t = t.replace('| Trappola | Perche non vale |  |',
                  '| Trappola | Perche non vale |')

    # 3. i nomi di comune e regione residui
    for c in comuni:
        t = re.sub(r'\b%s\b' % re.escape(c), '[comune]', t)

    # 4. i riferimenti di pagina, i conteggi e le quote
    #
    # ⚠️ Qui NON si cancellano i codici enunciati nelle regole, e la prima
    # versione lo faceva. La regex
    #     (?:vale|valgono|codice|codici)\s+[0-3]
    # era pensata per i verdetti su casi identificabili — «[comune], pp. 238
    # ... codice 1» — ma nel codebook v0.3 non esiste piu' un verdetto del
    # genere: i nomi sono fuori e la colonna «caso d'origine» e' tagliata.
    # Restano invece sette ENUNCIATI DI REGOLA, e la regex li cancellava tutti:
    # «il codice 0 richiede che il piano sia stato letto per intero», «vale
    # codice 1, mai 2» del §7.4, «Nessun soggetto, nessuna procedura: vale 1»
    # del §7.1 — che e' precisamente la regola del gradino 1/2 — e il §6.1 per
    # intero, dove «il codice 3 e' come 2, piu'...» diventava «il
    # CODICE-OMESSO e' come 2, piu'...».
    #
    # ⚠️⚠️ Lo strumento della doppia codifica cieca del 24 ottobre e' stato
    # prodotto con quella regex: il secondo codificatore ha letto un codebook
    # con sei enunciati di regola in bianco, fra cui quello del §7.1.
    # L'accordo di 0,438 sul confine 1/2 e' quindi stato misurato fra un
    # codificatore che aveva la regola del gradino e uno che non l'aveva. Non
    # misurava la riproducibilita' della scala.
    t = re.sub(r'\bpp?\.\s*\d+(\s*-\s*\d+)?', '[pagina]', t)
    unita = (r'schede|riscontri|pagine|occorrenze|file|comuni|casi|volte|'
             r'piani|termini|celle|video')
    t = re.sub(r'\b\d{1,4}\s+(?:%s)\s+(?:su|di)\s+\d{1,4}\b' % unita,
               '[conteggio]', t)
    t = re.sub(r'\b\d{1,4}\s*(?:su|di)\s*\d{1,4}\b', '[conteggio]', t)
    t = re.sub(r'\b\d{1,4}\s+(?:%s)\b' % unita, '[conteggio]', t)
    t = re.sub(r'\bsomma\s+\d+', '[somma]', t)
    t = re.sub(r'\b\d{1,4}(?:[.,]\d+)?\s*%', '[quota]', t)
    t = re.sub(r'\bx\s*\d+\b', '', t)
    t = re.sub(r'\n{4,}', '\n\n\n', t)
    return INTESTAZIONE + t


def collaudo(t):
    """Che cosa NON deve essere sopravvissuto. Un controllo in coda, perche' la
    redazione e' una serie di sostituzioni e una regex che non morde non si
    vede: lo strumento esce comunque, solo con dentro il codice."""
    guai = []
    for frase, perche in [
        ('### 7.6', 'la sezione delle distribuzioni osservate'),
        ('### 7.7', 'la sezione dell\'incrocio fra le fasi'),
        ('prescritto_attuato`** |', 'la riga del risultato in una riga'),
        ('## 9. Che cosa serve decidere', 'le decisioni aperte'),
        ('172 `assente`', 'la distribuzione dei formati'),
        ('nel 92% dei casi', 'la modale di ob_applicabilita_misure'),
    ]:
        if frase in t:
            guai.append('%s (%s)' % (frase, perche))
    # ⚠️ Gli esiti della tornata di affidabilita' precedente: un coefficiente
    # o una direzione dell'errore dell'autore sono un prior sulla scala
    # intera, non su un caso, e sono quindi peggiori di un verdetto.
    for frase, perche in [
        ('0,306', 'l\'accordo misurato sul confine 1/2'),
        ('0,282', 'l\'accordo dell\'analisi di sensibilita'),
        ('0,000', 'l\'accordo su un singolo requisito'),
        ('casi contro 7', 'la direzione dell\'errore dell\'autore'),
        ('gonfia tutte le somme', 'di quanto una lettura sposti i punteggi'),
        ('quattro casi su cinque', 'la distribuzione osservata'),
        ('collassare la scala', 'che una versione precedente e collassata'),
        ('82%', 'la quota del codice modale'),
        ('PARTE V', 'un caso identificabile del corpus'),
        ('il caso piu' + chr(39) + ' ricco del corpus',
         'quale caso e il piu ricco, cioe dove cercare'),
        ('tornata precedente', 'il comportamento di un altro codificatore'),
        ('nessuno dei tre ha mai assegnato 3',
         'che i codificatori non usano il 3'),
        ('nessuno dei tre ne ha mai assegnato',
         'che i codificatori non usano il 3'),
    ]:
        if frase in t:
            guai.append('%s (%s)' % (frase, perche))

    residui = re.findall(r'\b(?:0:|1:|2:|3:)\s*\d+', t)
    if residui:
        guai.append('distribuzioni in forma «1:11 · 2:9»: %s'
                    % ', '.join(residui[:6]))

    # ⚠️ E il verso opposto: gli enunciati di regola che DEVONO sopravvivere.
    # La redazione e' una serie di sostituzioni, e una regex che morde troppo
    # non si vede: lo strumento esce comunque, solo mutilato nel punto che la
    # doppia codifica deve mettere alla prova.
    # ⚠️ Il registro va aggiornato quando il §6 cambia, e la v0.4 lo ha
    # dimostrato: riscritto il §6, questo collaudo ha fallito su «Il codice 0
    # richiede che il piano sia stato letto per intero», che non esiste piu'.
    # E' il comportamento voluto -- il controllo ha segnalato che non sapeva
    # piu' che cosa stava proteggendo, invece di lasciar passare uno strumento
    # mutilato -- ma va rifatto a ogni versione, e per questo le frasi sono
    # scelte fra quelle che PORTANO la regola e non fra quelle che la
    # commentano.
    # ⚠️ Ogni frase sta su UNA riga del sorgente: il markdown e' a capo
    # fisso a 100 colonne, e due dei primi frammenti che avevo scelto
    # cadevano a cavallo di un ritorno a capo. Il collaudo li dava per
    # cancellati, cioe' segnalava un guasto della redazione dove il guasto
    # era nel collaudo.
    for frase in [
        # §6.5, la misura programmata
        'il codice 3 è «come 2, più…» e il codice 2 chiede una misura',
        'una periodicità non è un termine, per questa regola',
        # §6.1, la pertinenza: il cuore della v0.4
        '**non concorre al codice: vale 0.**',
        'La scala è monotona nel *recepimento*',
        # §6.3, i quattro test
        '**Il codice 2 richiede che passino',
        '**Non sono soggetti**',
        'per gli organismi, la procedura è la composizione',
        # §7, falsi positivi
        'è orientamento `autoprotettivo`, e vale **codice 1**, mai 2',
        'Nessun soggetto, nessuna procedura',
    ]:
        if frase not in t:
            guai.append('CANCELLATO un enunciato di regola: «%s»' % frase)
    if 'CODICE-OMESSO' in t:
        guai.append('un codice di regola e\' stato cancellato come verdetto')
    return guai


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--sorgente', default=SORGENTE)
    ap.add_argument('--uscita', required=True,
                    help='percorso della copia redatta (fuori dal repo: non '
                         'si versiona uno strumento derivato)')
    a = ap.parse_args()

    sorgente = io.open(a.sorgente, encoding='utf-8').read()
    comuni = nomi_comuni()
    t = redigi(sorgente, comuni)

    guai = collaudo(t)
    if guai:
        sys.stderr.write('REDAZIONE INCOMPLETA, non scrivo nulla:\n')
        for g in guai:
            sys.stderr.write('  - %s\n' % g)
        return 1

    io.open(a.uscita, 'w', encoding='utf-8', newline='\n').write(t)
    sys.stdout.buffer.write(
        ('Scritto: %s\n%d caratteri (da %d), %d nomi cancellati\n'
         % (a.uscita, len(t), len(sorgente), len(comuni))
         ).encode('utf-8', 'replace'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
