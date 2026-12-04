# -*- coding: utf-8 -*-
"""
Fase 2, §5.5 — Accessibilita' del documento stesso, e sonda di fattibilita'.

Due cose, entrambe SENZA giudizio umano e senza rete:

(a) ACCESSIBILITA' DEL PDF. Il codebook di Fase 2 la indica come «misurabile
    automaticamente, e potenzialmente il risultato piu' efficace del paper»:
    quanto e' accessibile il documento che pianifica l'inclusione. Qui si
    misura, non si stima.

(b) SONDA DI FATTIBILITA' sul resto della Fase 2. Conta, per ogni piano, le
    occorrenze dei termini della disabilita' CON IL NUMERO DI PAGINA. Serve a
    due scopi: dire se la codifica del contenuto e' trattabile (pochi passaggi
    da leggere) o no (centinaia), e produrre l'indice dei passaggi da cui la
    codifica partira', invece di dare 500 pagine a un agente.

Non decide nulla sul contenuto: quello e' lavoro di codifica, con il suo
codebook e la sua doppia codifica cieca.

Uso:
    python -I scripts/fase2_accessibilita.py
    python -I scripts/fase2_accessibilita.py --cartella piani
    python -I scripts/fase2_accessibilita.py --limite 20      # prova rapida
    python -I scripts/fase2_accessibilita.py --ignora-cache   # riestrae tutto

Il testo estratto si tiene in `fase2/_cache/` (non versionata). La prima
passata costa come sempre; da li in avanti cambiare la lista dei termini e
rilanciare dura minuti, e un'esecuzione interrotta riprende da dove era.

Produce:
    fase2/accessibilita.csv   una riga per file: §5.5 piu' le metriche di base
    fase2/termini.csv         una riga per (file, termine): occorrenze e pagine
    fase2/_sonda.md           la lettura dei due file, in prosa
"""
import csv
import glob
import zipfile
import gzip
import io
import json
import logging
import os
import re
import sys


class ContaAvvisi(logging.Handler):
    """pypdf segnala via `logging` i font che non riesce a decodificare bene.
    Lasciarli scorrere sul terminale e' due volte sbagliato: sommergono
    l'output, e soprattutto nascondono che su QUEL file il testo estratto puo'
    essere incompleto — quindi i caratteri contati e i termini cercati sono
    inaffidabili. Qui si catturano, si contano per file e si scrivono nel CSV.
    """

    def __init__(self):
        logging.Handler.__init__(self)
        self.n = 0
        self.font = 0

    def emit(self, record):
        self.n += 1
        if 'fontTools' in record.getMessage():
            self.font += 1

    def azzera(self):
        self.n = self.font = 0


BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIANI = os.path.join(BASE, 'piani')
OUT = os.path.join(BASE, 'fase2')
MANIFEST = os.path.join(PIANI, '_manifest.csv')

# Gli stessi termini del §5.6 della bozza di Fase 2. L'ordine non conta,
# il raggruppamento si': servono a misurare cose diverse.
TERMINI = {
    # `invalid\w*` prendeva anche «la delibera e' stata invalidata» e
    # «patologie invalidanti»: lessico amministrativo e clinico, non persone.
    # Si accettano le sole forme che in italiano designano la persona.
    'disabilita': [r'disabil\w*', r'portator\w+\s+di\s+handicap',
                   r'invalid(?:[oiae]\b|it[àa]\w*)',
                   r'diversamente abil\w*'],
    # Il lessico lo detta la norma, non il senso comune. Il D.Lgs 1/2018,
    # art. 18 c.1 lett. a), dice «persone in condizioni di FRAGILITA' SOCIALE
    # e con disabilita'»: la parola «vulnerabilita'» per le persone non la usa.
    # E nei piani «vulnerabilita'» significa quasi sempre proprieta' SISMICA
    # DEGLI EDIFICI — il codebook lo aveva gia' accertato al §7 (caso Ancona).
    # Era quindi il termine sbagliato due volte, e da solo faceva il 35% del
    # carico di lettura. Spostato in un gruppo suo: si continua a contarlo,
    # perche' qualche occorrenza sociale c'e', ma non inquina piu' il gruppo
    # della fragilita' ne' il totale delle pagine da leggere.
    'fragilita': [r'fragil\w*', r'non autosufficien\w*', r'specifiche necessit\w*'],
    'ambigui_da_disambiguare': [r'vulnerabil\w*', r'accessibil\w*'],
    'formati_accessibili': [r'\bLIS\b', r'lingua dei segni', r'easy[ -]to[ -]read',
                            r'\bCAA\b', r'comunicazione aumentativa', r'braille',
                            r'sottotitol\w*', r'pittogramm\w*'],
    # Stesso problema, stessa cura: nei piani «accessibilita'» e' quasi sempre
    # la RAGGIUNGIBILITA' STRADALE di edifici strategici e aree di emergenza
    # (§7 del codebook, caso Ancona: «le due sole parole che sembrano
    # pertinenti significano altro»). Fa il 14% del carico. Resta contata, ma
    # separata. «barriere architettoniche» invece e' inequivoca e resta qui.
    'accessibilita': [r'barriere architettonich\w*'],
    'altri_gruppi': [r'anzian\w*',
                     r'minor\w+\s+(?:di\s+et[àa]|non\s+accompagnat\w+)',
                     r'stranier\w*'],
    'procedure': [r'evacuazion\w* preventiv\w*', r'rete di prossimit\w*',
                  r'continuit\w* terapeutic\w*', r'\bSVEI\b'],
    # --- I TIPI DI DISABILITA' ---------------------------------------------
    # Fino alla v1 di questo script si cercava solo `disabil*`, `fragil*`,
    # `non autosufficien*`: termini GENERICI. Un piano che scrive «persone
    # sorde» o «non vedenti» senza mai scrivere «disabilita'» era invisibile
    # alla sonda, e un piano che scrive «disabili» e chiude la questione era
    # indistinguibile da uno che nomina i cinque tipi uno per uno. La seconda
    # cosa e' il difetto piu' grave, perche' e' esattamente la differenza che
    # la norma impone.
    #
    # La tassonomia non e' nostra: le Indicazioni 2025 la danno DUE VOLTE, e
    # chiusa. Al §2.1 fra le condizioni da considerare nella pianificazione:
    #   «persone con: - disabilita' MOTORIA; - disabilita' SENSORIALE (visiva,
    #   uditiva); - disabilita' INTELLETTIVA E PSICHICA; - PATOLOGIE CON
    #   EFFETTI INVALIDANTI; - condizioni che richiedono specifico SUPPORTO di
    #   tipo assistenziale, sanitario, TECNOLOGICO»
    # e al §2.2 fra le informazioni di base da acquisire:
    #   «tipologia di disabilita' (motoria, sensoriale - visiva, uditiva-,
    #   cognitiva, intellettiva e psichica)»
    # Si misura quella, non un elenco di senso comune: e' la stessa regola che
    # la voce 15 dei difetti ha stabilito a sue spese — in una ricerca su un
    # oggetto normato i termini di ricerca si ricavano dal testo della norma.
    #
    # Prudenza nei pattern, in direzione del sotto-conteggio (R9): `motor*`,
    # `visiv*` e `uditiv*` da soli in un piano di protezione civile sono
    # «motopompa», «impatto visivo», «segnale uditivo», quindi si richiede il
    # composto. `ciec*` da solo prende «vicolo cieco»: si accettano solo le
    # forme che in italiano si usano per le persone (`ciechi`, `cieche`,
    # `cecita`), perdendo «il cieco» al singolare. Meglio mancare un caso che
    # contarne uno falso.
    'tipo_motoria': [r'(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+motor\w*',
                     r'mobilit\w*\s+ridott\w*', r'deambulant\w*',
                     r'deambulazion\w*', r'carrozzin\w*', r'sedi\w*\s+a\s+rotelle',
                     r'allettat\w*', r'parapleg\w*', r'tetrapleg\w*'],
    'tipo_uditiva': [r'(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+uditiv\w*',
                     r'sord\w*', r'non\s+udent\w*', r'ipoacus\w*',
                     r'audioles\w*'],
    'tipo_visiva': [r'(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+visiv\w*',
                    r'non\s+vedent\w*', r'ipovedent\w*', r'ciech[ie]\b',
                    r'cecit[àa]', r'videoles\w*', r'sordo[- ]?ciec\w*'],
    'tipo_intellettiva': [r'(?:disabilit|disturb|deficit|menomazion)\w*\s+'
                          r'(?:intellettiv|psichic|cognitiv|mental)\w*',
                          r'ritardo\s+mental\w*', r'autism\w*', r'autistic\w*',
                          r'demenz\w*', r'alzheimer'],
    # `elettromedical*` e `salvavita` stavano qui E fra le misure: il gruppo e
    # il canale erano le stesse parole, e l'incrocio si confermava da se'
    # (26 comuni su 31, contro 1 su 20 del gruppo uditivo). Restano contati,
    # ma solo dal lato in cui la norma li mette — «assicurare la FORNITURA
    # e/o il FUNZIONAMENTO di apparecchiature elettromedicali», cioe' la
    # misura. Qui restano le CONDIZIONI, che sono il gruppo. Voce 20.
    'tipo_sanitaria': [r'patologi\w*(?:\s+\w+){0,2}\s+invalidant\w*',
                       r'effett\w*\s+invalidant\w*',
                       r'malatti\w*\s+(?:cronic|rar|degenerativ)\w*',
                       r'ossigeno[\s-]?terapi\w*', r'dialis\w*'],
    # Il lessico datato e' un indicatore in se' (§5.6 del codebook di Fase 2):
    # un piano che scrive «handicappati» nel 2024 dice qualcosa sul proprio
    # aggiornamento. `portator* di handicap`, `invalid*` e `diversamente
    # abil*` restano nel gruppo `disabilita`, dove sono da sempre: si leggono
    # da `termini.csv` per nome, non si duplicano qui.
    'lessico_datato': [r'handicappat\w*', r'sordomut\w*', r'minorat\w*',
                       r'subnormal\w*'],
    # --- LE MISURE CHE LA NORMA ASSOCIA A CIASCUN TIPO --------------------
    # Nominare il gruppo e dargli il canale sono due cose diverse, ed e' la
    # distinzione che il risultato principale della Fase 2 richiede per
    # essere interpretato: «LIS: 2 comuni» non si legge senza sapere quanti
    # comuni nominano le persone sorde. Le misure qui sotto sono quelle che il
    # testo delle Indicazioni attacca espressamente a un tipo.
    # `segnal\w*` prendeva «segnaletica luminosa» e «segnaletica verticale»:
    # segnaletica STRADALE, che in un piano di protezione civile abbonda e
    # non ha nulla a che vedere con un allarme accessibile. `segnal[ei]\b`
    # tiene «segnale/segnali» ed esclude «segnaletica».
    'misure_per_tipo': [r'\bsms\b', r'avvis\w*\s+testual\w*',
                        r'(?:segnal[ei]\b|segnalazion\w*|allarm\w*'
                        r'|avvisator\w*)\s+(?:luminos|visiv)\w*',
                        r'(?:segnal[ei]\b|segnalazion\w*|allarm\w*'
                        r'|avvisator\w*)\s+(?:sonor|acustic)\w*',
                        r'figur\w*\s+di\s+prossimit\w*',
                        r'mezz\w*\s+idone\w*\s+al\s+trasporto',
                        r'trasport\w*\s+(?:special\w*|dedicat\w*|attrezzat\w*)',
                        r'servizi\s+igienic\w*\s+accessibil\w*',
                        r'interpretariato',
                        r'interpret\w*\s+(?:in\s+)?(?:lingua dei segni|LIS)',
                        r'can[ei]\s+guida', r'caregiver', r'care\s+giver',
                        # «interruttore salvavita» e' il differenziale del
                        # quadro elettrico, e nei piani compare davvero.
                        r'telesoccorso', r'elettromedical\w*',
                        r'(?:farmac|terapi|medicinal)\w*\s+salvavita'],
}

# Il gruppo nominato -> (etichetta, le misure che la norma gli associa).
# Serve a produrre l'incrocio «nomina il gruppo» x «gli da' il canale». Ogni
# pattern citato qui deve esistere in TERMINI, altrimenti non viene contato da
# nessuna parte: `verifica_pattern()` lo controlla all'avvio.
TIPO_MISURA = {
    'tipo_motoria': ('trasporto senza barriere, servizi igienici accessibili',
                     [r'mezz\w*\s+idone\w*\s+al\s+trasporto',
                      r'trasport\w*\s+(?:special\w*|dedicat\w*|attrezzat\w*)',
                      r'servizi\s+igienic\w*\s+accessibil\w*']),
    'tipo_uditiva': ('sms o avvisi testuali, segnale luminoso, LIS, sottotitoli',
                     [r'\bsms\b', r'avvis\w*\s+testual\w*',
                      r'(?:segnal[ei]\b|segnalazion\w*|allarm\w*'
                      r'|avvisator\w*)\s+(?:luminos|visiv)\w*', r'\bLIS\b',
                      r'lingua dei segni', r'sottotitol\w*', r'interpretariato']),
    'tipo_visiva': ('segnale sonoro riconoscibile, braille',
                    [r'(?:segnal[ei]\b|segnalazion\w*|allarm\w*'
                     r'|avvisator\w*)\s+(?:sonor|acustic)\w*', r'braille',
                     r'can[ei]\s+guida']),
    'tipo_intellettiva': ('easy to read, CAA, figure di prossimita',
                          [r'easy[ -]to[ -]read', r'\bCAA\b',
                           r'comunicazione aumentativa',
                           r'figur\w*\s+di\s+prossimit\w*']),
    'tipo_sanitaria': ('apparecchiature elettromedicali, farmaci salvavita,'
                       ' continuita terapeutica',
                       [r'elettromedical\w*',
                        r'(?:farmac|terapi|medicinal)\w*\s+salvavita',
                        r'continuit\w* terapeutic\w*']),
}

# I termini del lessico datato che NON stanno nel gruppo `lessico_datato`
# perche' vivono gia' altrove: si citano per nome, e il nome deve restare
# allineato. Stavano scritti a mano dentro il report, e quando i pattern sono
# cambiati in TERMINI nessuno li ha aggiornati: il report ha continuato a
# cercare `invalid\w*`, che non esisteva piu', e ha restituito ZERO IN
# SILENZIO. Voce 23.
LESSICO_DATATO_ALTROVE = (r'portator\w+\s+di\s+handicap',
                          r'invalid(?:[oiae]\b|it[àa]\w*)',
                          r'diversamente abil\w*')

# Ogni pattern citato FUORI da TERMINI va elencato qui: `fase2_autotest.py`
# verifica che esista ancora. Un riferimento morto non da' errore, da' uno
# zero — che e' indistinguibile da un risultato.
RIFERIMENTI_ESTERNI = {
    'TIPO_MISURA': [p for _, patt in TIPO_MISURA.values() for p in patt],
    'LESSICO_DATATO_ALTROVE': list(LESSICO_DATATO_ALTROVE),
}

# I gruppi che nominano PERSONE. Il carico di lettura si misura su questi:
# `ambigui_da_disambiguare` ne sta fuori per costruzione (voce 15 dei
# difetti), e le misure e i formati si leggono comunque ma non definiscono il
# carico.
GRUPPI_PERSONE = ('disabilita', 'fragilita', 'tipo_motoria', 'tipo_uditiva',
                  'tipo_visiva', 'tipo_intellettiva', 'tipo_sanitaria',
                  'lessico_datato', 'altri_gruppi')
GRUPPI_FUORI_CARICO = ('ambigui_da_disambiguare',)

RE_TERMINI = {g: [re.compile(p, re.IGNORECASE) for p in ps]
              for g, ps in TERMINI.items()}


def verifica_pattern():
    """Un pattern citato in TIPO_MISURA ma assente da TERMINI non viene
    contato da nessuna parte, e l'incrocio lo darebbe a zero senza dirlo: uno
    zero che sembra un risultato sul comune ed e' un difetto nostro (R11)."""
    noti = set()
    for ps in TERMINI.values():
        noti.update(ps)
    mancanti = [p for _, ps in TIPO_MISURA.values() for p in ps
                if p not in noti]
    if mancanti:
        print('DIFETTO nello script: questi pattern sono citati in'
              ' TIPO_MISURA ma non\nesistono in TERMINI, quindi non vengono'
              ' contati:')
        for p in mancanti:
            print('    %s' % p)
        return False
    return True


def mb(path):
    try:
        return round(os.path.getsize(path) / (1024.0 * 1024.0), 2)
    except OSError:
        return ''


RE_TAG = re.compile(r'(?s)<(script|style|nav|header|footer)[^>]*>.*?</\1>',
                    re.IGNORECASE)
RE_OGNI_TAG = re.compile(r'<[^>]+>')
RE_LANG = re.compile(r'<html[^>]*\blang\s*=\s*["\']?([A-Za-z-]+)', re.IGNORECASE)
RE_TITOLO = re.compile(r'(?is)<title[^>]*>(.*?)</title>')
RE_INTEST = re.compile(r'(?i)<h[1-6][\s>]')
RE_IMG = re.compile(r'(?i)<img\b[^>]*>')
RE_ALT = re.compile(r'(?i)\balt\s*=')


def ooxml_tipo(path):
    """'.docx', '.xlsx', '.odt', '.ods' o '' guardando l'indice dello ZIP.
    Un documento Office moderno E' uno ZIP: la differenza sta nei nomi che
    contiene.

    L'OpenDocument c'e' perche' senza di lui `Numeri-telefonici-rubrica-diga-
    Ridracoli.ods`, uscito da un archivio di Forli', veniva dichiarato
    «archivio_non_estratto» — un'etichetta che chiede di lanciare `estrai.py`
    su un file che non ha niente da estrarre. Un'etichetta sbagliata manda a
    cercare il difetto dove non e'."""
    try:
        with zipfile.ZipFile(path) as z:
            nomi = set(z.namelist())
            if 'mimetype' in nomi:
                mt = z.read('mimetype').decode('ascii', 'replace')
                for firma, est in (('opendocument.text', '.odt'),
                                   ('opendocument.spreadsheet', '.ods'),
                                   ('opendocument.presentation', '.odp')):
                    if firma in mt:
                        return est
    except (zipfile.BadZipFile, OSError, ValueError, EOFError, KeyError):
        return ''
    if '[Content_Types].xml' not in nomi:
        return ''
    if any(n.startswith('word/') for n in nomi):
        return '.docx'
    if any(n.startswith('xl/') for n in nomi):
        return '.xlsx'
    return ''


RE_PARAGRAFO = re.compile(r'</w:p\s*>', re.IGNORECASE)
RE_CELLA = re.compile(r'<(?:t|si)\b[^>]*>(.*?)</(?:t|si)\s*>',
                      re.IGNORECASE | re.DOTALL)


def analizza_ooxml(path, m, est):
    """Il testo di un .docx o .xlsx, per la sonda dei termini.

    Esistono perche' gli allegati di Forli' e Caserta sono usciti dagli
    archivi come documenti Office e lo strumento li dava per «formato da
    accertare»: sono documenti di piano, e il lessico della disabilita' ci
    sta dentro come in un PDF.

    ⚠️ Le colonne di accessibilita' del PDF restano `nd` e non valgono zero:
    `/StructTreeRoot`, `/Lang` e il titolo nei metadati sono proprieta' di un
    PDF, e un .docx non ne ha di equivalenti misurabili allo stesso modo. Un
    `nd` dice «non applicabile», non «assente»: contarlo come assenza
    gonfierebbe il deficit di accessibilita' con una misura che non abbiamo
    fatto.
    """
    m['formato'] = est.lstrip('.')
    try:
        with zipfile.ZipFile(path) as z:
            nomi = z.namelist()
            pezzi = []
            if est in ('.odt', '.ods', '.odp'):
                for n in nomi:
                    if n in ('content.xml', 'styles.xml'):
                        xml = z.read(n).decode('utf-8', 'replace')
                        xml = re.sub(r'</text:[ph][^>]*>', '\n', xml)
                        pezzi.append(RE_OGNI_TAG.sub(' ', xml))
            elif est == '.docx':
                for n in nomi:
                    if n == 'word/document.xml' or n.startswith(
                            ('word/header', 'word/footer', 'word/footnotes')):
                        xml = z.read(n).decode('utf-8', 'replace')
                        xml = RE_PARAGRAFO.sub('\n', xml)
                        pezzi.append(RE_OGNI_TAG.sub(' ', xml))
            else:
                for n in nomi:
                    if n == 'xl/sharedStrings.xml' or n.startswith(
                            'xl/worksheets/'):
                        xml = z.read(n).decode('utf-8', 'replace')
                        pezzi.extend(RE_CELLA.findall(xml))
            titolo = ''
            if 'docProps/core.xml' in nomi:
                core = z.read('docProps/core.xml').decode('utf-8', 'replace')
                mt = re.search(r'<dc:title[^>]*>(.*?)</dc:title>', core,
                               re.DOTALL)
                titolo = (mt.group(1).strip() if mt else '')
    except (zipfile.BadZipFile, OSError, KeyError, ValueError) as e:
        m['errore'] = 'ooxml_illeggibile: %s' % type(e).__name__
        return m, []

    import html as _html
    testo = _html.unescape(RE_OGNI_TAG.sub(' ', ' '.join(pezzi)))
    testo = re.sub(r'[ \t]+', ' ', testo).strip()
    m['titolo_metadato'] = 'si' if titolo else 'no'
    m['caratteri'] = len(testo)
    m['testo_estraibile'] = 'si' if len(testo) > 200 else 'no'
    # Un documento Office non ha pagine: il numero di pagina che la sonda
    # riporta per questi file significa «il documento intero», e va detto
    # invece di far credere che sia una pagina.
    m['pagine'] = 1
    m['caratteri_per_pagina'] = len(testo)
    if len(testo) <= 200:
        m['errore'] = 'ooxml_senza_testo (%d caratteri)' % len(testo)
        return m, []
    return m, [testo]


ILLEGGIBILI_LECITI = '\n\r\t\x0c'


def quota_illeggibile(testo):
    """Frazione di caratteri che NON sono testo, da 0 a 1.

    Tre forme di mojibake, trovate in tre momenti diversi:

      - il carattere di sostituzione U+FFFD (difetto 41);
      - l'area di uso privato U+E000-U+F8FF (difetto 41);
      - i codici di CONTROLLO C0 (difetto 48), quando un font ha una
        codifica propria e mappa i glifi su 0x01-0x1F;
      - i surrogati UTF-16 SPAIATI U+D800-U+DFFF, che non sono caratteri e
        che `io.open(..., encoding='utf-8')` rifiuta di scrivere. Su questo
        corpus e' un carattere in un comune, e ha fatto cadere una passata
        di dossier su 94: vedi `fase2_dossier.ripulisci()`.

    Le prime due si vedono quando il PDF dichiara un font privo di mappa
    `ToUnicode`. La terza no: il documento estrae caratteri che non sono
    nemmeno caratteri, e un conteggio ingenuo li chiama testo. Su un
    capoluogo erano il 75% di un piano di 94 pagine, con
    `quota_illeggibile = 0.0` e `testo_estraibile = si`.

    ⚠️ A capo, ritorno a capo, tabulazione e form feed sono leciti: in
    un'estrazione separano celle e pagine, e contarli renderebbe
    illeggibile ogni documento tabellare.
    """
    if not testo:
        return 0.0
    n = sum(1 for c in testo
            if c == '�' or 0xE000 <= ord(c) <= 0xF8FF
            or 0xD800 <= ord(c) <= 0xDFFF
            or (ord(c) < 32 and c not in ILLEGGIBILI_LECITI))
    return n / float(len(testo))


def applica_illeggibilita(m, pagine):
    """Ricalcola `quota_illeggibile` dalle pagine e ne tira le conseguenze.

    ⚠️ Esiste come funzione per una ragione precisa, e non estetica. Il calcolo
    era in linea dentro la passata, e la passata legge le metriche DALLA CACHE
    quando il documento non e' cambiato: la cache si invalida sul tag
    dell'estrattore, quindi correggere la MISURA non la invalidava. La
    correzione del difetto 48 e' stata scritta, collaudata, eseguita su 697
    file, e `accessibilita.csv` e' rimasto identico -- il piano da 94 pagine
    continuava a dichiararsi leggibile. La cache serviva la risposta vecchia a
    una domanda nuova.

    La divisione giusta non e' «cache o non cache», e' **estrazione o
    giudizio**: estrarre il testo di un PDF costa minuti e si mette in cache;
    decidere se quel testo sia leggibile costa nulla e **si rifa' sempre**, su
    ogni passata, dalle pagine in cache. Cosi' una misura corretta arriva in
    tabella senza riestrarre niente."""
    tutto = ''.join(pagine or [])
    m['quota_illeggibile'] = round(quota_illeggibile(tutto), 3) if tutto else 0
    if m.get('quota_illeggibile', 0) > 0.25:
        m['testo_estraibile'] = 'no_mojibake'
        m['errore'] = ('testo_illeggibile (%.0f%% di caratteri che non sono '
                       'testo): font privi di mappa ToUnicode, o con una '
                       'codifica propria che mappa i glifi sui codici di '
                       'controllo. Il documento NON e\' stato letto: serve '
                       'OCR, e i caratteri contati non sono testo'
                       % (m['quota_illeggibile'] * 100))
        m['caratteri'] = 0
        m['caratteri_per_pagina'] = 0
    elif m.get('pagine'):
        m['caratteri_per_pagina'] = int(m.get('caratteri', 0)
                                        / float(m['pagine']))
    # ⚠️ Qui NON si decide fra `si`, `parziale` e `no_scansione`. Quella
    # soglia -- sotto 100 caratteri a pagina un documento testuale e' quasi
    # certamente una scansione -- vale per i PDF e sta nel ramo dei PDF, dove
    # era. Averla spostata qui per un attimo ha riclassificato due pagine HTML
    # da `no_scansione` a `si`: un effetto collaterale corretto per caso -- un
    # HTML non e' una scansione -- ma prodotto da una funzione che stava
    # correggendo un'altra cosa. Due valori cambiati di straforo in una
    # passata che doveva cambiarne dodici sono il modo in cui una correzione
    # diventa una ricodifica non dichiarata.


def analizza_non_pdf(path):
    """Un file che non comincia con %PDF puo' essere due cose OPPOSTE, e
    confonderle falsa i risultati in entrambe le direzioni:

    (a) il guscio HTML che il nostro scarico ha preso al posto del documento
        — difetto NOSTRO, lo scarico va rifatto;
    (b) il piano che il comune pubblica davvero come PAGINA HTML — formato
        legittimo, e per l'accessibilita' spesso migliore di un PDF.

    Scartarli tutti come in (a) perderebbe il contenuto di (b) e
    classificherebbe come nostro errore una buona pratica del comune.
    Qui si guarda dentro: se il testo e' sostanziale, il file viene ANALIZZATO
    come documento, con le misure di accessibilita' che per l'HTML sono
    diverse (attributo `lang`, intestazioni, testo alternativo).
    """
    m = {'file': os.path.basename(path), 'peso_mb': mb(path), 'pagine': '',
         'pdf_taggato': 'nd', 'lingua_dichiarata': 'nd',
         'titolo_metadato': 'nd', 'testo_estraibile': 'nd', 'caratteri': 0,
         'caratteri_per_pagina': '', 'avvisi_font': 0, 'errore': ''}
    try:
        with io.open(path, 'rb') as fh:
            grezzo = fh.read(6 * 1024 * 1024)
    except OSError as e:
        m['errore'] = 'non_leggibile: %s' % type(e).__name__
        return m, []
    # «Ne PDF ne HTML» erano 91 file, e non erano una cosa sola: 21
    # contenitori, 26 buste firmate e ~44 documenti Office. Chiamarli tutti
    # «formato da accertare» nascondeva che per tre di quei quattro casi
    # sappiamo benissimo che fare (voce 29).
    if path.lower().endswith('.p7m'):
        m['formato'] = 'p7m'
        m['errore'] = ('p7m_firmato: PDF sotto firma CAdES. Non si sbusta a '
                       'indovinare dove comincia il PDF: voce 28')
        return m, []
    if grezzo[:2] == b'PK':
        est = ooxml_tipo(path)
        if est:
            return analizza_ooxml(path, m, est)
        if os.path.isdir(os.path.splitext(path)[0] + '_estratto'):
            m['formato'] = 'archivio_estratto'
            m['errore'] = ('archivio_estratto: il contenuto e analizzato nei '
                           'file di <nome>_estratto/, il contenitore no')
            return m, []
        m['formato'] = 'archivio'
        m['errore'] = ('archivio_non_estratto: lanciare scripts/estrai.py '
                       'prima di questa passata')
        return m, []

    testo_html = grezzo.decode('utf-8', 'replace')
    if '<html' not in testo_html.lower() and '<!doctype' not in testo_html.lower():
        m['errore'] = ('non_pdf_sconosciuto: ne PDF ne HTML, formato da'
                       ' accertare')
        return m, []

    m['formato'] = 'html'
    mlang = RE_LANG.search(testo_html)
    m['lingua_dichiarata'] = 'si' if mlang else 'no'
    mtit = RE_TITOLO.search(testo_html)
    m['titolo_metadato'] = 'si' if (mtit and mtit.group(1).strip()) else 'no'
    # Per l'HTML l'equivalente del PDF taggato sono le intestazioni: senza,
    # un lettore di schermo non puo' navigare il documento.
    m['pdf_taggato'] = 'si' if RE_INTEST.search(testo_html) else 'no'
    img = RE_IMG.findall(testo_html)
    con_alt = [i for i in img if RE_ALT.search(i)]
    m['alt_immagini'] = ('non_applicabile' if not img else
                         'completa' if len(con_alt) == len(img) else
                         'parziale' if con_alt else 'nessuna')

    nudo = RE_OGNI_TAG.sub(' ', RE_TAG.sub(' ', testo_html))
    import html as _html
    nudo = re.sub(r'\s+', ' ', _html.unescape(nudo)).strip()
    m['caratteri'] = len(nudo)
    m['pagine'] = 1
    m['caratteri_per_pagina'] = len(nudo)
    # Soglia dichiarata: sotto i 3.000 caratteri di testo utile una pagina non
    # e' un piano di emergenza, e' un guscio o un menu. Non si decide che sia
    # colpa nostra: si dice che e' da accertare.
    if len(nudo) < 3000:
        m['testo_estraibile'] = 'no_scansione'
        m['errore'] = ('html_povero (%d caratteri): guscio di SPA o pagina di'
                       ' servizio. Causa DA ACCERTARE: puo essere il nostro'
                       ' scarico o il sito del comune' % len(nudo))
        return m, []
    m['testo_estraibile'] = 'si'
    return m, [nudo]


def analizza(path, avvisi=None):
    """Ritorna (metriche, testo_per_pagina). Non solleva mai: un PDF rotto e'
    un dato sul comune, non un motivo per fermare l'esecuzione."""
    from pypdf import PdfReader
    if avvisi is not None:
        avvisi.azzera()
    # Un file con estensione .pdf non e' un PDF. 131 dei 600 scaricati sono
    # gusci HTML di SPA, pagine di YouTube o viewer di Google Drive: lo
    # Stadio 4 li aveva gia' etichettati `non_pdf` nel manifest e li ha
    # salvati lo stesso con quel nome. Interpretarli come PDF produceva
    # `PdfStreamError` e li faceva sembrare DOCUMENTI ROTTI DEL COMUNE,
    # mentre sono un difetto del nostro scarico (R11). Si riconoscono dai
    # primi byte, senza dipendere dal manifest.
    try:
        with open(path, 'rb') as fh:
            testa = fh.read(5)
    except OSError as e:
        testa = b''
    if not testa.startswith(b'%PDF'):
        return analizza_non_pdf(path)
    m = {'file': os.path.basename(path), 'peso_mb': mb(path),
         'pagine': '', 'pdf_taggato': 'nd', 'lingua_dichiarata': 'no',
         'titolo_metadato': 'no', 'testo_estraibile': 'nd',
         'caratteri': 0, 'caratteri_per_pagina': '', 'avvisi_font': 0,
         'testo_da_ocr': 'no', 'caratteri_ocr': '', 'errore': ''}
    pagine = []
    try:
        lettore = PdfReader(path)
        if getattr(lettore, 'is_encrypted', False):
            try:
                lettore.decrypt('')
            except Exception:
                m['errore'] = 'cifrato'
                return m, pagine
        radice = lettore.trailer['/Root']
        m['pdf_taggato'] = 'si' if '/StructTreeRoot' in radice else 'no'
        m['lingua_dichiarata'] = 'si' if '/Lang' in radice else 'no'
        meta = lettore.metadata or {}
        titolo = (meta.get('/Title') or '').strip()
        m['titolo_metadato'] = 'si' if titolo else 'no'
        m['pagine'] = len(lettore.pages)
        for p in lettore.pages:
            try:
                pagine.append(p.extract_text() or '')
            except Exception:
                pagine.append('')
        m['caratteri'] = sum(len(t) for t in pagine)
        # ⚠️ DIFETTO 41. Contare i caratteri non basta: bisogna guardare se
        # sono LEGGIBILI. Il piano di un capoluogo estraeva 162.129 caratteri
        # ed erano per il 94% caratteri di sostituzione, perche' i font del PDF
        # non hanno una mappa ToUnicode: il testo si disegna sullo schermo e
        # non si estrae. Il censimento lo registrava come `testo_estraibile =
        # si` con 162.129 caratteri, e la sonda dei termini non trovava nulla:
        # il comune sarebbe risultato un piano LEGGIBILE che non nomina mai la
        # disabilita', cioe' uno ZERO DOCUMENTATO, quando in realta' non lo
        # avevamo letto affatto. E' il modo piu' subdolo in cui un limite
        # nostro diventa un dato sul comune (R11), perche' passa attraverso un
        # conteggio che sembra sano.
        tutto = ''.join(pagine)
        if tutto:
            # ⚠️ DIFETTO 48, e il 41 non lo copriva. La prima versione
            # contava il carattere di sostituzione U+FFFD e l'area di uso
            # privato: sono le due forme di mojibake che si vedono quando il
            # PDF dichiara un font senza mappa ToUnicode. Ma ne esiste una
            # terza, e su un capoluogo era il 75% del documento: un font con
            # codifica propria che mappa i glifi sui codici di CONTROLLO C0,
            # da 0x01 a 0x1F. Quel piano estraeva 250.792 caratteri, zero
            # U+FFFD, zero area privata, `quota_illeggibile = 0.0` e
            # `testo_estraibile = si`: 94 pagine dichiarate leggibili di cui
            # non era stata letta una parola. I tre codificatori ciechi non
            # lo hanno visto nel dossier -- il dossier scarta le pagine
            # vuote, non quelle di spazzatura -- e uno di loro se ne e'
            # accorto rifacendo l'OCR per conto proprio.
            #
            # Si contano quindi anche i controlli C0, esclusi a capo,
            # ritorno a capo, tabulazione e form feed, che in
            # un'estrazione sono legittimi. Il calcolo sta in
            # `quota_illeggibile()` perche' `fase2_autotest.py` collauda
            # QUELLA funzione: un collaudo che ricopia la formula verifica
            # l'idea di chi lo scrive, non il codice che gira, ed e' il modo
            # in cui tre controlli sono passati oggi senza guardare nulla.
            pass
        applica_illeggibilita(m, pagine)
        if m.get('testo_estraibile') != 'no_mojibake' and m.get('pagine'):
            cpp = m['caratteri'] / float(m['pagine'])
            # Soglie grossolane ma dichiarate: sotto 100 caratteri a pagina un
            # documento testuale e' quasi certamente una scansione.
            m['testo_estraibile'] = ('no_scansione' if cpp < 100 else
                                     'parziale' if cpp < 500 else 'si')
    except Exception as e:
        m['errore'] = '%s: %s' % (type(e).__name__, str(e)[:120])
    if avvisi is not None:
        m['avvisi_font'] = avvisi.font

    # Il testo prodotto dal nostro OCR, se c'e', per la SONDA DEI TERMINI.
    # ⚠️ `testo_estraibile` NON cambia, e le colonne di accessibilita'
    # nemmeno: per lo screen reader di un cittadino quel documento resta una
    # scansione, perche' il cittadino non ha il nostro OCR. Promuovere il
    # verdetto attribuirebbe al comune un'accessibilita' che gli abbiamo
    # costruito noi -- R11 col segno invertito. `testo_da_ocr` dice che il
    # contenuto l'abbiamo letto per questa via, e che le citazioni da qui
    # vanno riscontrate a vista.
    # ⚠️ Anche `no_mojibake` (04/12/2026): un PDF con un font a codifica
    # propria e' illeggibile come una scansione, e l'OCR delle immagini
    # delle pagine lo legge. Prima il ramo lo escludeva: Venezia (piano 2025,
    # 94 pp.) e sei allegati di Siena avevano il testo OCR accanto, ma non
    # veniva usato, e i due comuni risultavano non leggibili per un limite
    # nostro.
    if m['testo_estraibile'] in ('no_scansione', 'parziale', 'no_mojibake'):
        da_ocr = leggi_ocr(path)
        if da_ocr:
            pagine = da_ocr
            m['testo_da_ocr'] = 'si'
            m['caratteri_ocr'] = sum(len(t) for t in da_ocr)
    return m, pagine


RE_PAGINA_OCR = re.compile(r'^--- pagina \d+ ---$', re.MULTILINE)


def leggi_ocr(path):
    """Le pagine di testo prodotte da `ocr_scansioni.py`, o None.

    Il file sta accanto al documento come `<documento>.ocr.txt` e usa
    `--- pagina N ---` come separatore, cosi' i numeri di pagina della sonda
    restano quelli del documento."""
    f = path + '.ocr.txt'
    if not os.path.isfile(f):
        return None
    try:
        with io.open(f, encoding='utf-8', errors='replace') as fh:
            testo = fh.read()
    except OSError:
        return None
    if len(testo.strip()) < 200:
        return None
    pezzi = RE_PAGINA_OCR.split(testo)
    pezzi = [p for p in pezzi if p.strip()]
    return pezzi or None


CACHE = os.path.join(OUT, '_cache')


def via_cache(path):
    """Il percorso della cache per un documento, SEMPRE dentro fase2/_cache.

    La prima versione faceva `relpath(path, BASE)` e lo attaccava a CACHE. Per
    un documento fuori dall'albero del progetto — una prova, `--cartella` su
    un percorso assoluto — quel relativo comincia con `..`, e la cache veniva
    scritta fuori dalla cartella prevista: la prova end-to-end si e' creata
    `/home/user/tmp/...`, un albero nuovo di zecca, in silenzio. Scrivere dove
    non si crede di scrivere e' il difetto 13 un'altra volta (la passata su
    `snapshot` che sovrascrisse `piani`), e qui aggira anche `.gitignore`.
    Fuori dall'albero si appiattisce il percorso e si tiene tutto sotto
    `_fuori/`.
    """
    ap = os.path.abspath(path)
    rel = os.path.relpath(ap, BASE)
    if rel.startswith(os.pardir) or os.path.isabs(rel):
        rel = os.path.join('_fuori', re.sub(r'[^A-Za-z0-9_.-]', '_',
                                            ap.lstrip(os.sep)))
    f = os.path.normpath(os.path.join(CACHE, rel + '.json.gz'))
    if not f.startswith(os.path.normpath(CACHE) + os.sep):
        return None          # non si scrive mai fuori: meglio senza cache
    return f


# Chi estrae il testo da che cosa, e a quale versione. Si alza il numero
# quando cambia COME si estrae da quel formato: le voci di cache prodotte
# dalla versione precedente si invalidano da se', e solo quelle.
# 'pdf' passa a 2 con la voce 41: il controllo del mojibake cambia
# `testo_estraibile` e `caratteri`, quindi la cache vecchia non vale.
ESTRATTORI = {'pdf': 2, 'pdf+ocr': 2, 'html': 1, 'ooxml': 1,
              'p7m': 1, 'archivio': 1, 'ignoto': 1}
# Gli estrattori che non sono cambiati con la voce 30: una voce di cache
# vecchia, priva di marcatura, resta valida solo per questi.
ESTRATTORI_INVARIATI = ('html/1',)


def tag_estrattore(path):
    """Quale estrattore compete a questo file, al suo numero di versione.
    Legge pochi byte: deve costare meno che riestrarre."""
    try:
        with io.open(path, 'rb') as fh:
            testa = fh.read(1024)
    except OSError:
        return 'ignoto/%d' % ESTRATTORI['ignoto']
    if testa[:4] == b'%PDF':
        # Il testo OCR affiancato cambia CHE COSA si legge da questo file:
        # e' un estrattore diverso, e la cache deve accorgersene (voce 30).
        nome = 'pdf+ocr' if os.path.isfile(path + '.ocr.txt') else 'pdf'
    elif path.lower().endswith('.p7m'):
        nome = 'p7m'
    elif testa[:2] == b'PK':
        nome = 'ooxml' if ooxml_tipo(path) else 'archivio'
    else:
        inizio = testa.lstrip(b'\xef\xbb\xbf \t\r\n').lower()
        nome = ('html' if inizio.startswith((b'<!doctype', b'<html'))
                else 'ignoto')
    return '%s/%d' % (nome, ESTRATTORI[nome])


def leggi_cache(path):
    """Il testo estratto, se e' gia' stato estratto da QUESTO file.

    L'estrazione e' tutto il costo di questo script: ore, su 600 documenti.
    Il conteggio dei termini invece costa secondi. Finche' le due cose stavano
    insieme, cambiare un termine — che e' accaduto tre volte in due giorni e
    accadra' ancora — significava rileggere ventimila pagine di PDF per
    ricontare parole su un testo che non era cambiato. La cache separa il
    costo dalla decisione: la prima passata dopo questa modifica costa come le
    altre, le successive durano minuti. Serve anche da ripresa: un'esecuzione
    interrotta a meta' riparte da dove era, invece di ricominciare.

    La validita' si lega a dimensione e data del file, non al nome: un
    documento riscaricato (i 25 comuni delle voci 11-12) invalida la sua voce
    da se'.

    ⚠️ **E si lega all'ESTRATTORE che l'ha prodotta** (voce 30). Legarla al
    solo file non bastava: aggiungendo la lettura dei .docx e .xlsx, i file
    cambiati non erano i documenti ma il codice, e la cache ha risposto «531
    su 531, nessuna riestrazione» — il codice nuovo non e' girato e la
    passata ha detto di essere andata bene. E' la forma della voce 23: non un
    errore, un numero identico a prima che sembrava una conferma.
    """
    f = via_cache(path)
    if not f or not os.path.isfile(f):
        return None
    try:
        st = os.stat(path)
        with gzip.open(f, 'rt', encoding='utf-8') as fh:
            d = json.load(fh)
        if (d.get('v') != 1 or d.get('peso') != st.st_size
                or d.get('mtime') != int(st.st_mtime)):
            return None
        atteso = tag_estrattore(path)
        marcato = d.get('estrattore')
        if marcato is None:
            # Voce scritta prima della voce 30. Si accetta solo se
            # l'estrattore che le competerebbe oggi e' uno di quelli NON
            # cambiati da allora: per gli altri si riestrae, che e' il punto.
            if atteso not in ESTRATTORI_INVARIATI:
                return None
        elif marcato != atteso:
            return None
        # ⚠️ Il GIUDIZIO di leggibilita' si rifa' sempre, anche sulle voci
        # servite dalla cache: vedi `applica_illeggibilita()`. La cache vale
        # per l'estrazione, che costa minuti; non per una misura che costa
        # nulla e che correggiamo.
        met = dict(d['metriche'])
        applica_illeggibilita(met, d['pagine'])
        return met, d['pagine']
    except Exception:
        return None          # una cache illeggibile e' una cache assente


def scrivi_cache(path, m, pagine):
    f = via_cache(path)
    if not f:
        return
    try:
        d = os.path.dirname(f)
        if not os.path.isdir(d):
            os.makedirs(d)
        st = os.stat(path)
        tmp = f + '.tmp'
        with gzip.open(tmp, 'wt', encoding='utf-8') as fh:
            json.dump({'v': 1, 'peso': st.st_size, 'mtime': int(st.st_mtime),
                       'estrattore': tag_estrattore(path),
                       'metriche': m, 'pagine': pagine}, fh)
        os.replace(tmp, f)   # mai un file di cache a metà
    except Exception as e:
        print('      (cache non scritta per %s: %s)'
              % (os.path.basename(path), e))


def conta_termini(pagine):
    """([(gruppo, termine, occorrenze, pagine_distinte, prime_pagine)],
        {gruppo: set(pagine)}, {termine: set(pagine)})

    Conta PER SINGOLO TERMINE, non per gruppo. La prima versione aggregava, e
    l'aggregato nascondeva il problema: `vulnerabil*` stava nel gruppo
    `fragilita` insieme a `fragil*` e `non autosufficien*`, ma in un piano di
    protezione civile «vulnerabilita» e quasi sempre una proprieta' SISMICA
    DEGLI EDIFICI, non una condizione sociale. Il codebook lo aveva gia'
    documentato (§7, caso Ancona: «`vulnerabilita` e una proprieta' strutturale
    degli edifici») e la lista dei termini ci e' cascata lo stesso.
    Separando i termini il carico di lettura diventa misurabile invece che
    stimato, e si puo' decidere quali termini valga la pena leggere.

    Ritorna anche l'INSIEME delle pagine per gruppo, che serve a sommare le
    pagine una volta sola (voce 17 dei difetti), e l'insieme per singolo
    termine, che serve a chiedere se il gruppo e la misura che gli spetta
    stanno sulla STESSA PAGINA (voce 18).
    """
    # Il testo si normalizza PRIMA di cercare, non pattern per pattern. In un
    # PDF l'a capo cade dove capita, e la sillabazione spezza le parole a fine
    # riga: «specifiche\nnecessita» e «conti-\nnuita terapeutica» non si
    # trovano cercando con uno spazio letterale. Tutti i termini composti
    # erano quindi sotto-contati, e fra loro c'e' `specifiche necessita`, che
    # e' il titolo stesso delle Indicazioni. Si toglie la sillabazione, si
    # riduce ogni sequenza di spazi a uno. Voce 21.
    #
    # Si fa QUI e non in `analizza`: nella cache il testo resta grezzo, cosi'
    # cambiare la normalizzazione non costa una riestrazione.
    pagine = [re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', t or ''))
              for t in pagine]
    out = []
    per_gruppo = {}
    per_termine = {}
    for gruppo, regex in RE_TERMINI.items():
        for r in regex:
            occ, pag = 0, set()
            for i, testo in enumerate(pagine, 1):
                if not testo:
                    continue
                n = len(r.findall(testo))
                if n:
                    occ += n
                    pag.add(i)
            if occ:
                out.append((gruppo, r.pattern, occ, len(pag),
                            ' '.join(str(p) for p in sorted(pag)[:25])))
                per_gruppo.setdefault(gruppo, set()).update(pag)
                per_termine[r.pattern] = pag
    return out, per_gruppo, per_termine


def scrivi(path, righe, campi):
    with io.open(path, 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.DictWriter(fh, fieldnames=campi, delimiter=';',
                           lineterminator='\n', extrasaction='ignore')
        w.writeheader()
        w.writerows(righe)


# I nostri indici: non sono documenti e non si analizzano.
INDICI = ('_manifest.csv', '_cartografie.csv', '_index.csv',
          '_stato.csv', '_sonda.md')
# Cartelle di servizio da potare. `_superati` contiene i 113 file della
# passata rotta del 18/10, gusci compresi: rimetterli nell'analisi
# significherebbe attribuire ai comuni dei PDF malformati che sono nostri
# (R11, voce 11).
POTA = ('_superati', '_cache', '__pycache__')
# Prodotti NOSTRI affiancati ai documenti: non sono documenti del
# comune e analizzarli conterebbe due volte lo stesso contenuto.
SUFFISSI_NOSTRI = ('.ocr.txt',)


def elenca_documenti(cartella):
    """Tutti i file analizzabili sotto `cartella`, a qualunque profondita'.

    Il perimetro era `glob(cartella, '*', '*')`, cioe' esattamente due
    livelli, e i 120 file estratti dagli archivi stanno al terzo: la passata
    si sarebbe spesa senza di loro, che e' il motivo per cui li abbiamo
    estratti (voce 28). Si scende quindi a qualunque profondita' e si potano
    le cartelle di servizio PER NOME, perche' una discesa ricorsiva ingenua
    rimetterebbe dentro `_superati`. Un perimetro deciso dalla profondita'
    decide anche che cosa non vedrai mai (voce 12).
    `fase2_autotest.py` verifica questo perimetro su un albero finto.
    """
    trovati, saltati = [], []
    for radice, cartelle, file in os.walk(cartella):
        cartelle[:] = [c for c in cartelle if c not in POTA]
        if os.path.abspath(radice) == os.path.abspath(cartella):
            continue          # gli indici stanno qui, i documenti no
        for f in file:
            if f in INDICI or f.lower().endswith(SUFFISSI_NOSTRI):
                continue
            p = os.path.join(radice, f)
            if not os.path.isfile(p):
                continue
            # Un contenitore il cui contenuto e' GIA' estratto e' ridondante:
            # i suoi documenti sono qui accanto, in <nome>_estratto/, e
            # contarlo due volte sarebbe contare un allegato come documento
            # proprio piu' come membro. Si salta SOLO se la cartella esiste:
            # un archivio non estratto resta nel perimetro e lo strumento
            # dira' di lanciare estrai.py, perche' nulla di non esaminato
            # deve sparire in silenzio.
            if os.path.isdir(os.path.splitext(p)[0] + '_estratto'):
                saltati.append(p)
                continue
            trovati.append(p)
    if saltati:
        print('%d contenitori saltati perche gia estratti: i loro documenti'
              ' sono nel perimetro come file di <nome>_estratto/.'
              % len(saltati))
    return sorted(trovati)


def main():
    # La dipendenza si verifica UNA VOLTA, prima di cominciare. La prima
    # versione la provava dentro il ciclo e stampava lo stesso errore 437
    # volte: un messaggio ripetuto non e' un messaggio, e' rumore che nasconde
    # l'unica cosa da fare.
    try:
        import pypdf  # noqa: F401
    except ImportError:
        print('Manca la libreria pypdf, che serve a leggere la struttura dei'
              ' PDF (/StructTreeRoot, /Lang, metadati).')
        print('Installala e rilancia:\n')
        print('    python -m pip install pypdf\n')
        print('Poi VERIFICA che sia visibile in modalita isolata:\n')
        print('    python -I -c "import pypdf; print(pypdf.__version__)"\n')
        print('Se questo fallisce ma `python -c` funziona, pypdf e finita nel'
              ' user site,\nche `python -I` ignora di proposito. In quel caso'
              ' serve un ambiente virtuale:\n')
        print('    python -m venv .venv')
        print('    .venv\\Scripts\\python -m pip install pypdf      (Windows)')
        print('    .venv/bin/python -m pip install pypdf           (Linux, macOS)\n')
        print('e poi si lancia lo script con il python del venv.\n')
        return

    # fontTools non e' obbligatoria, ma senza di essa pypdf non decodifica
    # alcuni font CFF Type1 e il testo estratto da quei file e' INCOMPLETO:
    # caratteri contati a vuoto e termini non trovati. Siccome entrambe le
    # misure di questo script dipendono dal testo, l'assenza va detta prima di
    # cominciare, non scoperta leggendo i risultati.
    try:
        import fontTools  # noqa: F401
    except ImportError:
        print('AVVERTENZA: fontTools non e installata.\n')
        print('Senza, pypdf non decodifica alcuni font e il testo estratto da'
              ' quei documenti\nrisulta incompleto: i caratteri contati e i'
              ' termini cercati diventano inaffidabili.\n')
        print('    python -m pip install fonttools\n')
        print('Si puo proseguire lo stesso: i file colpiti sono contati nella'
              ' colonna\n`avvisi_font` di accessibilita.csv. Ctrl-C per'
              ' fermarsi e installarla.\n')

    cartella = PIANI
    if '--cartella' in sys.argv:
        cartella = os.path.join(BASE, sys.argv[sys.argv.index('--cartella') + 1])
    limite = None
    if '--limite' in sys.argv:
        limite = int(sys.argv[sys.argv.index('--limite') + 1])
    ignora_cache = '--ignora-cache' in sys.argv
    if not verifica_pattern():
        return

    if not os.path.isdir(cartella):
        print('Manca %s. Lo Stadio 4 (scripts/scarica.py) o la passata di'
              ' snapshot non sono\nstati eseguiti qui, oppure questa e una'
              ' sessione cloud.' % cartella)
        print('\nCartelle analizzabili: piani (predefinita), materiali,'
              ' snapshot.')
        print('   python -I scripts/fase2_accessibilita.py --cartella snapshot')
        return
    if not os.path.isdir(OUT):
        os.makedirs(OUT)

    # Un file per cartella. Eseguirlo su `snapshot` non deve sovrascrivere i
    # risultati di `piani`: e' lo stesso difetto che `coerenza.py` aveva e che
    # la funzione `out_per` corregge li'. Due esecuzioni, due misure diverse,
    # due file.
    def out_per(nome):
        base = os.path.basename(cartella.rstrip(os.sep)) or 'piani'
        suff = '' if base == 'piani' else '_' + base
        radice, est = os.path.splitext(nome)
        return os.path.join(OUT, radice + suff + est)

    # Il manifest associa file -> comune. Senza, si lavora lo stesso: il nome
    # del file comincia con lo slug del comune.
    per_file = {}
    if os.path.isfile(MANIFEST):
        with io.open(MANIFEST, encoding='utf-8-sig') as fh:
            for r in csv.DictReader(fh, delimiter=';'):
                per_file[os.path.basename(r.get('file', ''))] = r

    avvisi = ContaAvvisi()
    log_pypdf = logging.getLogger('pypdf')
    log_pypdf.addHandler(avvisi)
    log_pypdf.propagate = False      # non ristampare sul terminale

    # NON si cerca per estensione. Lo Stadio 4 salva come `.pdf` qualunque
    # cosa l'URL non dichiari altrimenti, quindi l'estensione non dice il
    # formato: 109 dei file chiamati `.pdf` non lo sono, e 22 documenti veri
    # hanno estensione `.zip` o `.xls` e sarebbero stati saltati in silenzio.
    # Si prendono tutti i file e decide il contenuto (`analizza` guarda i
    # primi byte). Esclusi solo i nostri indici.
    # Guardia: se i file di uscita esistono gia' e vengono da un'ALTRA
    # cartella, ci si ferma. La protezione nasce da un danno reale: la
    # passata su `snapshot` ha sovrascritto quella su `piani` perche' la
    # correzione di `out_per` non era ancora arrivata sulla macchina che
    # eseguiva, e un'ora di elaborazione e' andata persa in silenzio.
    esistente = out_per('accessibilita.csv')
    if os.path.isfile(esistente):
        with io.open(esistente, encoding='utf-8-sig') as fh:
            prima = next(csv.DictReader(fh, delimiter=';'), None)
        if prima and prima.get('file', '').startswith(tuple('0123456789')) \
                and os.path.basename(cartella) != 'snapshot':
            print('ATTENZIONE: %s contiene risultati che sembrano venire da'
                  ' `snapshot`,\nnon da `%s`. Sposta o cancella quel file'
                  ' prima di proseguire, altrimenti\nquesta passata lo'
                  ' sovrascrive.' % (esistente, cartella))
            return

    # ⚠️ Il perimetro era `*/*`, cioe' esattamente due livelli, e due cose
    # sono cambiate sotto i piedi a questa riga il 19/10/2026:
    #   - i 120 file estratti dagli archivi stanno in
    #     `piani/<Comune>/<archivio>_estratto/`, al terzo livello, e un glob
    #     a due livelli non li vede: la passata si sarebbe spesa senza di
    #     loro, che e' il motivo per cui li abbiamo estratti (difetto 28);
    #   - i 113 file superati della passata rotta sono stati spostati in
    #     `piani/_superati/`, e una discesa ricorsiva ingenua li
    #     rimetterebbe nell'analisi: sono i gusci che la voce 11 ha scoperto.
    # Quindi: si scende a qualunque profondita', e si POTANO le cartelle di
    # servizio per nome. Un perimetro deciso dalla profondita' decide anche
    # che cosa non vedrai mai (voce 12).
    pdf = elenca_documenti(cartella)
    if limite:
        pdf = pdf[:limite]
    print('%d PDF da analizzare in %s\n' % (len(pdf), cartella))

    acc, term = [], []
    da_cache = 0
    # L'incrocio «nomina il gruppo» x «gli da' il canale», ai due livelli che
    # vanno tenuti distinti: stessa pagina (stretto) e stesso comune (largo).
    tipo_nominato, canale_pagina = {}, {}
    for i, p in enumerate(pdf, 1):
        pronto = None if ignora_cache else leggi_cache(p)
        if pronto:
            m, pagine = pronto
            da_cache += 1
        else:
            m, pagine = analizza(p, avvisi)
            scrivi_cache(p, m, pagine)
        rif = per_file.get(m['file'], {})
        m['id_comune'] = rif.get('id_comune', '')
        m['comune'] = rif.get('comune') or os.path.basename(os.path.dirname(p))
        righe, per_gruppo, per_termine = conta_termini(pagine)
        # La norma non dice «prevedere gli sms»: dice «invio di sms o avvisi
        # testuali ALLE PERSONE con disabilita' uditiva/sorde». La misura
        # conta se e' legata al gruppo. Contarla a livello di comune
        # significava accettare che le persone sorde siano nominate a pagina
        # 12 e gli sms a pagina 300 per ragioni scollegate: `sms` da solo
        # compare su 450 pagine dei piani, quasi sempre come allertamento
        # generico alla cittadinanza. Qui si chiede la COMPRESENZA SULLA
        # STESSA PAGINA, che e' il legame piu' debole verificabile senza
        # leggere, e si tiene anche il conteggio largo per confronto.
        for g, (_, patt) in TIPO_MISURA.items():
            pag_g = per_gruppo.get(g)
            if not pag_g:
                continue
            tipo_nominato.setdefault(g, set()).add(m['comune'])
            pag_mis = set()
            for p_ in patt:
                pag_mis |= per_termine.get(p_, set())
            if pag_g & pag_mis:
                canale_pagina.setdefault(g, set()).add(m['comune'])
        for gruppo, termine, occ, npag, prime in righe:
            term.append({'id_comune': m['id_comune'], 'comune': m['comune'],
                         'file': m['file'], 'gruppo': gruppo,
                         'termine': termine, 'occorrenze': occ,
                         'pagine_distinte': npag, 'pagine': prime})
        # Le pagine si contano UNA VOLTA. Vedi la voce 16 dei difetti.
        u_pers, u_tutte = set(), set()
        for g, pag in per_gruppo.items():
            if g in GRUPPI_PERSONE:
                u_pers |= pag
            if g not in GRUPPI_FUORI_CARICO:
                u_tutte |= pag
        m['pagine_persone'] = len(u_pers)
        m['pagine_pertinenti'] = len(u_tutte)
        acc.append(m)
        print('  %3d/%d  %-40s %5s pp  %-12s %s%s'
              % (i, len(pdf), m['comune'][:40], m['pagine'],
                 m['testo_estraibile'], m['errore'],
                 ' (da cache)' if pronto else ''))

    if da_cache:
        print('\n%d file su %d letti dalla cache del testo (%s): nessuna'
              ' riestrazione.' % (da_cache, len(pdf), CACHE))

    scrivi(out_per('accessibilita.csv'), acc,
           ['id_comune', 'comune', 'file', 'pagine', 'peso_mb', 'pdf_taggato',
            'lingua_dichiarata', 'titolo_metadato', 'testo_estraibile',
            'caratteri', 'caratteri_per_pagina', 'testo_da_ocr',
            'caratteri_ocr', 'quota_illeggibile', 'pagine_persone',
            'pagine_pertinenti', 'avvisi_font', 'formato',
            'alt_immagini', 'errore'])
    scrivi(out_per('termini.csv'), term,
           ['id_comune', 'comune', 'file', 'gruppo', 'termine', 'occorrenze',
            'pagine_distinte', 'pagine'])

    # --- la lettura, che e' il punto ---
    n = len(acc)
    ok = [a for a in acc if not a['errore']]
    # Tre esiti distinti, e tenerli separati e' il punto: un file che non e'
    # un PDF e' un nostro scarico da rifare, un PDF illeggibile e' un dato
    # sulla pubblicazione del comune.
    html_ok = [a for a in acc if a.get('formato') == 'html' and not a['errore']]
    non_pdf = [a for a in acc if a['errore'].startswith(('html_povero',
                                                         'non_pdf_sconosciuto'))]
    rotti = [a for a in acc if a['errore'] and a not in non_pdf]
    def quota(campo, valore):
        v = sum(1 for a in ok if a.get(campo) == valore)
        return v, (100.0 * v / len(ok) if ok else 0)

    L = ['# Fase 2 — accessibilita dei documenti e sonda di fattibilita', '',
         'Generato da `scripts/fase2_accessibilita.py`. **Non modificare a mano.**', '',
         '%d file esaminati: **%d documenti leggibili**, %d PDF illeggibili, '
         '%d senza contenuto utilizzabile.'
         % (n, len(ok), len(rotti), len(non_pdf)), '',
         ('%d file sono **documenti HTML con contenuto**, analizzati come '
          'tali: per loro l\'accessibilita si misura su `lang`, intestazioni '
          'e testo alternativo, non sui tag del PDF. Un piano pubblicato in '
          'HTML non e un errore: per un lettore di schermo e spesso meglio '
          'di un PDF.' % len(html_ok)) if html_ok else '', '',
         ('⚠️ %d file non sono ne PDF ne HTML con contenuto: gusci di SPA, '
          'pagine di servizio, viewer. **La causa e da accertare caso per '
          'caso** — puo essere il nostro scarico che ha preso la pagina '
          'invece del documento (ricette di piattaforma al §7 del codebook) '
          'oppure il sito del comune. Finche non e accertata, su quei '
          'documenti non si afferma nulla.' % len(non_pdf)) if non_pdf else '', '']
    L += ['## §5.5 Accessibilita del documento', '',
          '| Misura | n | % dei leggibili |', '|---|---|---|']
    for etich, campo, val in (('PDF taggato (`/StructTreeRoot`)', 'pdf_taggato', 'si'),
                              ('lingua dichiarata (`/Lang`)', 'lingua_dichiarata', 'si'),
                              ('titolo nei metadati', 'titolo_metadato', 'si'),
                              ('testo estraibile', 'testo_estraibile', 'si'),
                              ('scansione senza testo', 'testo_estraibile', 'no_scansione')):
        v, pc = quota(campo, val)
        L += ['| %s | %d | %.0f%% |' % (etich, v, pc)]
    pesi = sorted((a['peso_mb'] for a in ok if a['peso_mb'] != ''), reverse=True)
    if pesi:
        L += ['', 'Peso: mediana **%.1f MB**, massimo **%.1f MB**.'
              % (pesi[len(pesi) // 2], pesi[0]), '']
    pag = [a['pagine'] for a in ok if a['pagine'] != '']
    if pag:
        pag = sorted(pag)
        L += ['Pagine: totale **%d**, mediana **%d**, massimo **%d**.'
              % (sum(pag), pag[len(pag) // 2], pag[-1]), '']

    L += ['', '## Sonda di fattibilita della codifica di contenuto', '',
          'Pagine da leggere **per singolo termine**. L\'aggregato per gruppo'
          ' nascondeva che un solo termine puo pesare piu di tutti gli altri'
          ' insieme, e non sempre per la ragione giusta.', '',
          '| Gruppo | Termine | file | occorrenze | pagine | quota |',
          '|---|---|---|---|---|---|']
    # Si aggrega PER TERMINE. La prima versione stampava una riga per ogni
    # coppia (file, termine): 1.019 righe e 49 KB, illeggibili. Il dettaglio
    # per file resta in termini.csv, che e' il posto giusto per averlo.
    per_termine = {}
    for t_ in term:
        k = (t_['gruppo'], t_['termine'])
        v_ = per_termine.setdefault(k, {'occ': 0, 'pag': 0, 'file': set()})
        v_['occ'] += int(t_['occorrenze'])
        v_['pag'] += int(t_['pagine_distinte'])
        v_['file'].add(t_['file'])
    tutte = sum(v_['pag'] for v_ in per_termine.values()) or 1
    for (g, termine), v_ in sorted(per_termine.items(),
                                   key=lambda kv: -kv[1]['pag']):
        L += ['| `%s` | `%s` | %d | %d | **%d** | %.1f%% |'
              % (g, termine, len(v_['file']), v_['occ'], v_['pag'],
                 100.0 * v_['pag'] / tutte)]
    # Il totale NON e' la somma della colonna qui sopra. Quella somma conta
    # una pagina tante volte quanti sono i termini che vi compaiono, e una
    # pagina con «disabili» e «anziani» insieme vale due: e' il difetto 16.
    # Le pagine vere si contano per file, sull'unione degli insiemi.
    somma_termini = sum(t['pagine_distinte'] for t in term)
    tot_pag = sum(a.get('pagine_persone') or 0 for a in acc)
    tot_pert = sum(a.get('pagine_pertinenti') or 0 for a in acc)
    L += ['', '⚠️ **La colonna `pagine` qui sopra non si somma.** Una pagina'
          ' che contiene due termini compare in due righe: sommarle conta la'
          ' stessa pagina due volte. La somma ingenua darebbe **%d**.'
          % somma_termini, '',
          '**Pagine distinte da leggere: %d** — unione degli insiemi, contate'
          ' una volta per file, sui soli gruppi che nominano persone.'
          % tot_pag, '',
          'Comprendendo anche formati accessibili, misure per tipo, procedure'
          ' e barriere architettoniche: **%d pagine**. Resta fuori'
          ' `ambigui_da_disambiguare`.' % tot_pert, '']

    # --- i tipi di disabilita', che e' la domanda che la norma pone ---------
    com_term = {}
    for t_ in term:
        com_term.setdefault(t_['termine'], set()).add(t_['comune'])
    com_gruppo = {}
    for t_ in term:
        com_gruppo.setdefault(t_['gruppo'], set()).add(t_['comune'])
    tutti_com = set(a['comune'] for a in ok)
    L += ['', '## I cinque tipi di disabilita, e se il piano da a ciascuno il'
          ' suo canale', '',
          'Le Indicazioni 2025 elencano i tipi in modo chiuso e, per ognuno,'
          ' nominano la misura che gli serve. Sono due domande distinte:'
          ' **il piano nomina il gruppo?** e **gli da il canale?** Un piano'
          ' che scrive «disabili» e chiude la questione non puo fare ne una'
          ' ne l altra.', '',
          'Comuni con almeno un documento leggibile: **%d**.' % len(tutti_com),
          '',
          '| Tipo (lessico della norma) | comuni che lo nominano | misura che'
          ' la norma gli associa | ...sulla **stessa pagina** | ...da qualche'
          ' parte nel comune |',
          '|---|---|---|---|---|']
    for g in ('tipo_motoria', 'tipo_uditiva', 'tipo_visiva',
              'tipo_intellettiva', 'tipo_sanitaria'):
        etich, patt = TIPO_MISURA[g]
        chi = tipo_nominato.get(g, set())
        con_misura = set()
        for p_ in patt:
            con_misura |= com_term.get(p_, set())
        L += ['| `%s` | **%d** | %s | **%d** | %d |'
              % (g.replace('tipo_', ''), len(chi), etich,
                 len(canale_pagina.get(g, set())), len(chi & con_misura))]
    L += ['', '**Le due ultime colonne sono due domande diverse, e la'
          ' differenza fra loro e un dato.** La penultima chiede che il gruppo'
          ' e la misura compaiano **sulla stessa pagina**: e il legame piu'
          ' debole verificabile senza leggere, e la norma lo richiede'
          ' espressamente («*invio di sms o avvisi testuali ALLE PERSONE con'
          ' disabilita uditiva/sorde*»). L ultima li accetta ovunque nel'
          ' comune, ed e **inaffidabile all insu**: `sms` da solo compare su'
          ' centinaia di pagine dei piani come allertamento generico alla'
          ' cittadinanza, senza alcun rapporto con le persone sorde. **Nel'
          ' paper va la colonna stretta**; l altra serve solo a misurare'
          ' quanto si sarebbe gonfiato il risultato.', '',
          'Entrambe restano conteggi di parole, non verifiche che la misura'
          ' sia operativa: quello e il lavoro di codifica, con la scala del §6'
          ' del codebook di Fase 2.', '']
    # Quanti tipi nomina ciascun comune: e' la domanda da cui e' nata questa
    # misura, e la sua risposta diretta.
    TIPI = ('tipo_motoria', 'tipo_uditiva', 'tipo_visiva',
            'tipo_intellettiva', 'tipo_sanitaria')
    con_tipo = set()
    for g in TIPI:
        con_tipo |= tipo_nominato.get(g, set())
    generico = com_gruppo.get('disabilita', set()) | com_gruppo.get('fragilita', set())
    dist = {}
    for com in tutti_com:
        k = sum(1 for g in TIPI if com in tipo_nominato.get(g, set()))
        dist[k] = dist.get(k, 0) + 1
    L += ['### Quanti tipi nomina ciascun comune', '',
          '| tipi nominati | comuni |', '|---|---|']
    for k in sorted(dist):
        L += ['| %d | %d |' % (k, dist[k])]
    L += ['', '**%d comuni su %d non nominano nemmeno un tipo.** Di questi,'
          ' **%d** usano solo il lessico generico (`disabil*`, `fragil*`) e'
          ' **%d** non nominano affatto la disabilita in questi termini.'
          ' Nominare i tipi non e una raffinatezza lessicale: le misure che'
          ' la norma prescrive sono **diverse per tipo**, e un piano che non'
          ' distingue i gruppi non puo prescrivere misure distinte.'
          % (len(tutti_com - con_tipo), len(tutti_com),
             len((generico - con_tipo) & tutti_com),
             len(tutti_com - generico - con_tipo)), '']
    datati = com_gruppo.get('lessico_datato', set())
    for p_ in LESSICO_DATATO_ALTROVE:
        datati |= com_term.get(p_, set())
    L += ['**Lessico datato:** %d comuni su %d usa almeno una fra'
          ' «handicappati», «portatori di handicap», «invalidi»,'
          ' «sordomuti», «minorati», «diversamente abili». Il lessico e un'
          ' indicatore in se (§5.6 del codebook di Fase 2): non misura la'
          ' qualita della misura, misura l aggiornamento del documento.'
          % (len(datati), len(tutti_com)), '']

    with io.open(out_per('_sonda.md'), 'w', encoding='utf-8',
                 newline='\n') as fh:
        fh.write('\n'.join(L) + '\n')

    colpiti = [a for a in acc if a.get('avvisi_font')]
    if colpiti:
        print('\n%d file su %d hanno font che pypdf non ha decodificato del'
              ' tutto.' % (len(colpiti), len(acc)))
        print('Il loro testo e incompleto: installa fonttools e rilancia, '
              'altrimenti i conteggi\ndi quei file vanno letti con cautela'
              ' (colonna `avvisi_font`).')

    # I nomi vanno chiesti a out_per(), non scritti fissi. Erano fissi, e la
    # passata su `snapshot` annunciava di aver scritto `accessibilita.csv`
    # mentre scriveva `accessibilita_snapshot.csv`: i suoi numeri sono stati
    # letti come se fossero quelli dei piani. Voce 18 dei difetti.
    print('\nScritti in %s:\n    %s\n    %s\n    %s'
          % (OUT, os.path.basename(out_per('accessibilita.csv')),
             os.path.basename(out_per('termini.csv')),
             os.path.basename(out_per('_sonda.md'))))
    print('\nCartella misurata: %s' % cartella)
    print('Pagine distinte da leggere (gruppi che nominano persone): %d'
          % tot_pag)
    print('Comprese misure, formati e procedure: %d' % tot_pert)
    print('La cache del testo e in %s: la prossima passata, se i documenti'
          ' non cambiano,\ndura minuti. Non va su GitHub.' % CACHE)


if __name__ == '__main__':
    main()
