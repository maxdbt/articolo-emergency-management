# -*- coding: utf-8 -*-
"""Controlli sullo STRUMENTO di Fase 2, da eseguire PRIMA di una passata.

    python -I scripts/fase2_autotest.py

Dura meno di un secondo e non tocca nessun PDF: lavora su frasi costruite
apposta. Esiste perche' il modo in cui i difetti dello strumento venivano
trovati era sbagliato — si guardavano i numeri usciti, cioe' si pagava una
passata per ogni svista. Cinque passate su `piani/` sono state spese cosi',
e tre erano evitabili. Gli invarianti che seguono erano tutti verificabili
senza eseguire niente.

Che cosa verifica:

  A. ogni pattern ha almeno una frase che DEVE trovarlo;
  B. la trova anche se un a capo o una sillabazione la spezza — e' il modo
     in cui un PDF presenta il testo, non un caso limite (voce 21);
  C. nessuna frase-trappola produce un falso positivo;
  D. per ogni tipo, i termini che identificano il GRUPPO e quelli che
     identificano la MISURA non si intersecano, altrimenti l'incrocio si
     conferma da solo (voce 20);
  E. ogni pattern citato in TIPO_MISURA esiste in TERMINI;
  F. i gruppi nominati in GRUPPI_PERSONE e GRUPPI_FUORI_CARICO esistono;
  G. nessun pattern compare identico in due gruppi.

Una frase positiva nuova si aggiunge quando si aggiunge un termine: il
controllo A fallisce finche' non c'e', ed e' voluto.
"""
import importlib.util
import io
import os
import re
import sys

QUI = os.path.dirname(os.path.abspath(__file__))


def carica():
    s = importlib.util.spec_from_file_location(
        'fase2mod', os.path.join(QUI, 'fase2_accessibilita.py'))
    mod = importlib.util.module_from_spec(s)
    s.loader.exec_module(mod)
    return mod


def carica_dossier():
    """`oscura()` vive in `fase2_dossier.py`, perche' sta sul PERCORSO DI
    LETTURA condiviso: dossier, `fase2_cerca.py` e `fase2_classifica.py`
    passano tutti da `pagine_di()`, e oscurare la' copre i tre con una
    chiamata. Oscurarlo invece in ogni punto in cui un passo viene stampato
    e' cio' che la prima correzione ha fatto, e la credenziale e' ricomparsa
    al primo punto di uscita che avevo dimenticato."""
    s = importlib.util.spec_from_file_location(
        'fase2dossier', os.path.join(QUI, 'fase2_dossier.py'))
    mod = importlib.util.module_from_spec(s)
    s.loader.exec_module(mod)
    return mod


# Una frase per pattern: deve essere trovata da QUEL pattern. Sono scritte
# come comparirebbero in un piano, non come esempi di laboratorio.
POSITIVI = {
    r'disabil\w*': 'assistenza alle persone con disabilita',
    r'portator\w+\s+di\s+handicap': 'i portatori di handicap residenti',
    r'invalid(?:[oiae]\b|it[àa]\w*)': 'gli invalidi civili del territorio',
    r'diversamente abil\w*': 'i cittadini diversamente abili',
    r'fragil\w*': 'persone in condizioni di fragilita sociale',
    r'non autosufficien\w*': 'anziani non autosufficienti',
    r'specifiche necessit\w*': 'persone con specifiche necessita',
    r'vulnerabil\w*': 'vulnerabilita sismica degli edifici',
    r'accessibil\w*': 'accessibilita stradale delle aree',
    r'\bLIS\b': 'interpreti LIS presenti al centro',
    r'lingua dei segni': 'traduzione in lingua dei segni italiana',
    r'easy[ -]to[ -]read': 'materiali in easy to read',
    r'\bCAA\b': 'strumenti di CAA per la comunicazione',
    r'comunicazione aumentativa': 'ricorso alla comunicazione aumentativa',
    r'braille': 'opuscolo stampato in braille',
    r'sottotitol\w*': 'video sottotitolati per la popolazione',
    r'pittogramm\w*': 'legenda con pittogrammi',
    r'barriere architettonich\w*': 'assenza di barriere architettoniche',
    r'anzian\w*': 'gli anziani soli del quartiere',
    r'minor\w+\s+(?:di\s+et[àa]|non\s+accompagnat\w+)':
        'minori non accompagnati',
    r'stranier\w*': 'cittadini stranieri residenti',
    r'evacuazion\w* preventiv\w*': 'procedura di evacuazione preventiva',
    r'rete di prossimit\w*': 'attivazione della rete di prossimita',
    r'continuit\w* terapeutic\w*': 'garantire la continuita terapeutica',
    r'\bSVEI\b': 'compilazione della scheda SVEI',
    r'(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+motor\w*':
        'persone con disabilita motoria',
    r'mobilit\w*\s+ridott\w*': 'persone a mobilita ridotta',
    r'deambulant\w*': 'soggetti non deambulanti',
    r'deambulazion\w*': 'difficolta di deambulazione',
    r'carrozzin\w*': 'utenti in carrozzina',
    r'sedi\w*\s+a\s+rotelle': 'trasporto con sedia a rotelle',
    r'allettat\w*': 'pazienti allettati al domicilio',
    r'parapleg\w*': 'persone paraplegiche',
    r'tetrapleg\w*': 'persone tetraplegiche',
    r'(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+uditiv\w*':
        'persone con disabilita uditiva',
    r'sord\w*': 'le persone sorde del territorio',
    r'non\s+udent\w*': 'i non udenti residenti',
    r'ipoacus\w*': 'soggetti ipoacusici',
    r'audioles\w*': 'persone audiolese',
    r'(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+visiv\w*':
        'persone con disabilita visiva',
    r'non\s+vedent\w*': 'i non vedenti del comune',
    r'ipovedent\w*': 'persone ipovedenti',
    r'ciech[ie]\b': 'le persone cieche assistite',
    r'cecit[àa]': 'condizione di cecita totale',
    r'videoles\w*': 'persone videolese',
    r'sordo[- ]?ciec\w*': 'persone sordocieche',
    r'(?:disabilit|disturb|deficit|menomazion)\w*\s+'
    r'(?:intellettiv|psichic|cognitiv|mental)\w*':
        'persone con disabilita intellettiva',
    r'ritardo\s+mental\w*': 'soggetti con ritardo mentale',
    r'autism\w*': 'persone con autismo',
    r'autistic\w*': 'bambini autistici',
    r'demenz\w*': 'anziani con demenza senile',
    r'alzheimer': 'malati di alzheimer',
    r'patologi\w*(?:\s+\w+){0,2}\s+invalidant\w*':
        'patologie con effetti invalidanti',
    r'effett\w*\s+invalidant\w*': 'con effetti invalidanti permanenti',
    r'malatti\w*\s+(?:cronic|rar|degenerativ)\w*': 'malattie croniche gravi',
    r'ossigeno[\s-]?terapi\w*': 'pazienti in ossigenoterapia',
    r'dialis\w*': 'pazienti in dialisi',
    r'handicappat\w*': 'le persone handicappate del comune',
    r'sordomut\w*': 'i sordomuti residenti',
    r'minorat\w*': 'i minorati sensoriali',
    r'subnormal\w*': 'soggetti subnormali',
    r'\bsms\b': 'invio di SMS alla popolazione',
    r'avvis\w*\s+testual\w*': 'avvisi testuali dedicati',
    r'(?:segnal[ei]\b|segnalazion\w*|allarm\w*|avvisator\w*)\s+'
    r'(?:luminos|visiv)\w*': 'allarme luminoso nelle strutture',
    r'(?:segnal[ei]\b|segnalazion\w*|allarm\w*|avvisator\w*)\s+'
    r'(?:sonor|acustic)\w*': 'segnale sonoro riconoscibile',
    r'figur\w*\s+di\s+prossimit\w*': 'individuazione delle figure di prossimita',
    r'mezz\w*\s+idone\w*\s+al\s+trasporto': 'mezzi idonei al trasporto di persone',
    r'trasport\w*\s+(?:special\w*|dedicat\w*|attrezzat\w*)':
        'servizio di trasporto attrezzato',
    r'servizi\s+igienic\w*\s+accessibil\w*': 'servizi igienici accessibili',
    r'interpretariato': 'servizio di interpretariato',
    r'interpret\w*\s+(?:in\s+)?(?:lingua dei segni|LIS)':
        'impiego di interpreti in lingua dei segni',
    r'can[ei]\s+guida': 'ammessi i cani guida',
    r'caregiver': 'presenza del caregiver familiare',
    r'care\s+giver': 'presenza del care giver',
    r'telesoccorso': 'servizio di telesoccorso attivo',
    r'elettromedical\w*': 'apparecchiature elettromedicali salvavita',
    r'(?:farmac|terapi|medicinal)\w*\s+salvavita':
        'fornitura di farmaci salvavita',
}

# Frasi che NON devono produrre alcun riscontro, salvo i gruppi dichiarati.
# Vengono dal linguaggio reale dei piani di protezione civile: sono le
# parole che somigliano alle nostre e significano altro.
TRAPPOLE = [
    ('la motopompa e il gruppo elettrogeno di riserva', set()),
    ('il vicolo cieco a nord del centro storico', set()),
    ('prova in cieco sulla doppia codifica', set()),
    ('impatto visivo dell opera sul paesaggio', set()),
    ('segnale uditivo della sirena di allarme', set()),
    ('la segnaletica luminosa di cantiere', set()),
    ('la segnaletica verticale e orizzontale', set()),
    ('la delibera e stata invalidata dal TAR', set()),
    ('interruttore salvavita del quadro elettrico', set()),
    ('la proposta e allettante per il Comune', set()),
    ('trasporto pubblico locale su gomma', set()),
    ('il rumore sordo di un crollo', {'tipo_uditiva'}),   # noto e accettato
    ('vulnerabilita sismica degli edifici strategici',
     {'ambigui_da_disambiguare'}),
    ('accessibilita stradale delle aree di attesa',
     {'ambigui_da_disambiguare'}),
]

# Sillabazione a fine riga: come il PDF spezza davvero le parole.
SILLABATI = [
    ('garantire la conti-\nnuita terapeutica', r'continuit\w* terapeutic\w*'),
    ('persone con spe-\ncifiche necessita', r'specifiche necessit\w*'),
    ('le persone sor-\nde del territorio', r'sord\w*'),
]


def main():
    m = carica()
    d = carica_dossier()
    err = []

    # I — le tre forme di mojibake devono essere tutte contate.
    #
    # Il difetto 41 copriva il carattere di sostituzione U+FFFD e l'area di
    # uso privato. Il difetto 48 ha mostrato la terza: un font con codifica
    # propria che mappa i glifi sui codici di CONTROLLO C0. Su un capoluogo
    # era il 75% di un piano di 94 pagine, con `quota_illeggibile = 0.0` e
    # `testo_estraibile = si`: un documento dichiarato leggibile di cui non
    # era stata letta una parola, cioe' un limite nostro travestito da zero
    # documentato del comune (R11).
    #
    # Si collauda la funzione di conteggio sulle tre forme e, al verso
    # opposto, su un testo italiano normale con a capo e tabulazioni: quelli
    # in un'estrazione sono legittimi e contarli renderebbe illeggibile ogni
    # documento tabellare.
    for nome, testo, atteso_alto in [
        ('sostituzione U+FFFD', '����������������������������������������piano', True),
        ('area di uso privato', '\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000\ue000piano', True),
        ('controlli C0', '\x01\x07\x0b\x15' * 10 + 'p', True),
        ('surrogato UTF-16 spaiato', '\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83d\ud83dpiano', True),
        ('testo italiano con a capo e tabulazioni',
         'Funzione 2\tSanita e assistenza sociale\nIl Sindaco provvede alla costituzione del COC.\r\nProcedure\tallegato 3\x0c', False),
    ]:
        q = m.quota_illeggibile(testo)
        if atteso_alto and q <= 0.25:
            err.append('I: il mojibake per %s non e rilevato (quota %.2f)'
                       % (nome, q))
        if not atteso_alto and q > 0.25:
            err.append('I: falso positivo di illeggibilita su %s (quota %.2f)'
                       % (nome, q))

    # J — un surrogato spaiato non deve sopravvivere a `ripulisci()`, e il
    # risultato deve essere SCRIVIBILE in utf-8. Il collaudo prova proprio
    # la codifica, perche' e' li' che l'errore si manifestava: in memoria
    # Python tiene il surrogato senza protestare, e la passata cadeva
    # all'ultima riga, dopo aver fatto tutto il lavoro.
    sporco = 'Funzione 2\ud83d sanita'
    pulito = d.ripulisci(sporco)
    if any(0xD800 <= ord(c) <= 0xDFFF for c in pulito):
        err.append('J: ripulisci() lascia un surrogato spaiato')
    try:
        pulito.encode('utf-8')
    except UnicodeEncodeError:
        err.append('J: il testo ripulito non e scrivibile in utf-8')
    # E i controlli C0 sparsi: non sono mai contenuto, e una citazione che ne
    # contiene uno e' illeggibile nel punto in cui si vorrebbe citarla.
    if any(ord(c) < 32 and c not in CONTROLLI_LECITI
           for c in d.ripulisci('Funzione ' + chr(7) + ' sanita')):
        err.append('J: ripulisci() lascia caratteri di controllo')
    leciti = 'riga uno\nriga due\tcella'
    if d.ripulisci(leciti) != leciti:
        err.append('J: ripulisci() tocca a capo o tabulazioni, che sono leciti')
    if d.ripulisci('testo normale') != 'testo normale':
        err.append('J: ripulisci() altera un testo normale')

    CONTROLLI_LECITI = '\n\r\t'

    # H — le credenziali trovate nei piani non devono uscire dagli strumenti.
    #
    # Caso d'origine, 27 ottobre 2026: un piano comunale conteneva in chiaro
    # l'ID e la password di una casella PEC della protezione civile, e il
    # dossier l'ha ricopiata in un file versionato (difetto 46). La prima
    # correzione NON FUNZIONAVA e il controllo non c'era: nel passare le regex
    # attraverso uno script di patch, `\b` e' diventato un byte di BACKSPACE
    # vero, 0x08, e i tre pattern chiedevano un carattere di controllo che in
    # un PDF non esiste. Compilavano, non sollevavano nulla, e non mordevano
    # mai. Senza questo controllo l'unica prova era rigenerare un dossier e
    # cercare la password a mano, che e' precisamente il modo di lavorare che
    # questo file esiste per sostituire.
    for frase, resti in [
        ('ZEROGIS con ID: tizio.caio@postecert.it e PW: Segreta1), su',
         ['postecert', 'Segreta1']),
        ('accesso al portale con username: comune2024 e PASSWORD: abc.123',
         ['comune2024', 'abc.123']),
        ('username = operatore01 per il software', ['operatore01']),
    ]:
        uscita = d.oscura(frase)
        for r in resti:
            if r in uscita:
                err.append('H: `%s` sopravvive a oscura(): %r' % (r, uscita))
        # ⚠️ E nessun carattere di CONTROLLO nell'uscita. Tre volte in due
        # giorni un backslash di questi pattern e' diventato il byte che
        # denotava: quello di confine di parola in 0x08 dentro il pattern, e
        # quello del primo gruppo in 0x01 dentro la sostituzione. In entrambi
        # i casi le regex compilavano senza una parola -- la prima volta non
        # mordevano mai, la seconda inserivano spazzatura nel dossier al posto
        # dell'etichetta. Un carattere di controllo in un'uscita di testo e'
        # sempre un errore di questa famiglia, e costa una riga vederlo.
        if any(ord(c) < 32 and c not in CONTROLLI_LECITI for c in uscita):
            err.append('H: oscura() emette caratteri di controllo: %r'
                       % uscita)
        if 'CREDENZIALE OSCURATA' not in uscita:
            err.append('H: oscura() non ha oscurato nulla in %r' % frase)
    # ⚠️ E il verso opposto: non deve mangiare prosa che non e' una credenziale.
    for innocua in [
        "la password di accesso va richiesta all ufficio",
        "il responsabile e identificato dal codice funzione 2",
        "Popolazione Bacino di Utenza: 1240 abitanti",
        "utenze sensibili: scuole, RSA, impianti",
        'ID della scheda: vedi allegato',
    ]:
        if 'CREDENZIALE OSCURATA' in d.oscura(innocua):
            err.append('H: falso positivo di oscura() su %r' % innocua)

    # E, F, G, D — gli invarianti strutturali
    noti = set()
    doppi = []
    for g, ps in m.TERMINI.items():
        for p in ps:
            if p in noti:
                doppi.append(p)
            noti.add(p)
    if doppi:
        err.append('G: pattern ripetuti in piu gruppi: %s' % doppi)
    # E: ogni pattern citato fuori da TERMINI deve esistere ancora. Un
    # riferimento morto non da' errore: da' uno zero, indistinguibile da un
    # risultato. La prima versione controllava solo TIPO_MISURA, e i tre
    # termini del lessico datato scritti a mano dentro il report sono rimasti
    # a puntare a pattern che non esistevano piu' (voce 23). Ora si legge il
    # registro, cosi' un riferimento nuovo e' coperto appena lo si dichiara.
    for dove, patt in m.RIFERIMENTI_ESTERNI.items():
        for p in patt:
            if p not in noti:
                err.append('E: `%s` citato in %s ma assente da TERMINI'
                           % (p, dove))
    for g in list(m.GRUPPI_PERSONE) + list(m.GRUPPI_FUORI_CARICO):
        if g not in m.TERMINI:
            err.append('F: il gruppo `%s` non esiste in TERMINI' % g)
    # D: il controllo che la voce 20 e' costata. Un termine che sta sia nel
    # gruppo sia nella sua misura rende l'incrocio una tautologia.
    for g, (_, patt) in m.TIPO_MISURA.items():
        comune = set(m.TERMINI.get(g, [])) & set(patt)
        if comune:
            err.append('D: `%s` ha gli stessi termini come gruppo e come '
                       'misura, l incrocio si conferma da solo: %s'
                       % (g, sorted(comune)))

    # A, B — ogni pattern trovato dalla sua frase, anche spezzata
    for g, ps in m.TERMINI.items():
        for p in ps:
            frase = POSITIVI.get(p)
            if frase is None:
                err.append('A: nessuna frase positiva per `%s` (gruppo %s)'
                           % (p, g))
                continue
            for etich, testo in (('piana', frase),
                                 ('con a capo', frase.replace(' ', '\n'))):
                trovati = [t for _, t, _, _, _ in m.conta_termini([testo])[0]]
                if p not in trovati:
                    err.append('B: `%s` non trova la propria frase %s: %r'
                               % (p, etich, testo))
    for testo, p in SILLABATI:
        trovati = [t for _, t, _, _, _ in m.conta_termini([testo])[0]]
        if p not in trovati:
            err.append('B: `%s` non trova la frase sillabata %r' % (p, testo))

    # C — le trappole
    for testo, attesi in TRAPPOLE:
        gruppi = set(g for g, _, _, _, _ in m.conta_termini([testo])[0])
        di_troppo = gruppi - attesi
        if di_troppo:
            det = [(g, t) for g, t, _, _, _ in m.conta_termini([testo])[0]
                   if g in di_troppo]
            err.append('C: falso positivo su %r -> %s' % (testo, det))

    # D — il perimetro dei file. Il controllo nasce da un difetto reale: il
    # perimetro era un glob a due livelli, e i 120 file estratti dagli
    # archivi stanno al terzo (difetto 28). Una passata sarebbe stata spesa
    # senza di loro, e nulla l'avrebbe segnalato -- lo strumento avrebbe
    # detto "N file analizzati" e il numero sarebbe sembrato giusto. Qui si
    # verifica il perimetro su un albero finto, senza toccare `piani/`.
    import shutil
    import tempfile
    prova = tempfile.mkdtemp(prefix='fase2_perimetro_')
    try:
        atteso = set()
        for rel in ('Comune/documento.pdf',
                    'Comune/archivio_estratto/allegato.pdf',
                    'Comune/archivio_estratto/giu/ancora.pdf'):
            p = os.path.join(prova, rel.replace('/', os.sep))
            os.makedirs(os.path.dirname(p), exist_ok=True)
            io.open(p, 'w').close()
            atteso.add(p)
        for rel in ('_manifest.csv', '_superati/Comune/guscio.pdf',
                    '_cache/Comune/testo.txt', 'Comune/_index.csv',
                    'Comune/documento.pdf.ocr.txt'):
            p = os.path.join(prova, rel.replace('/', os.sep))
            os.makedirs(os.path.dirname(p), exist_ok=True)
            io.open(p, 'w').close()
        visti = set(m.elenca_documenti(prova))
        if visti != atteso:
            err.append('D: il perimetro dei file non e\' quello atteso. '
                       'Mancano %r, di troppo %r'
                       % (sorted(atteso - visti), sorted(visti - atteso)))
    finally:
        shutil.rmtree(prova, ignore_errors=True)

    if err:
        print('STRUMENTO DIFETTOSO: %d controlli falliti.\n' % len(err))
        for e in err:
            print('  - %s' % e)
        print('\nNon lanciare una passata finche non sono a zero: una passata'
              '\nspesa su uno strumento difettoso va rifatta.')
        return 1
    print('Strumento di Fase 2: %d pattern, %d frasi positive, %d trappole,'
          ' %d sillabati.' % (len(noti), len(POSITIVI), len(TRAPPOLE),
                              len(SILLABATI)))
    print('Tutti i controlli passati.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
