# -*- coding: utf-8 -*-
"""Costruisce il DOSSIERO DI EVIDENZE di un comune per la codifica di Fase 2.

A che serve, e che cosa NON fa. Leggere 25.059 pagine una per una non e'
praticabile, ma scegliere le pagine con una sonda lessicale introduce un
rischio preciso: **si trova solo cio' che il lessico prevede**, e un piano che
usa parole diverse appare vuoto quando non lo e'. Per questo il dossier:

 - riporta i passi ALLA LETTERA con il numero di pagina, perche' la citazione
   sia verificabile e non riassunta da noi (R3 della Fase 1);
 - dichiara in testa quante pagine ha intercettato e quante no, cosi' chi
   codifica sa su che frazione del documento sta lavorando;
 - per i requisiti in cui NON trova nulla stampa comunque la voce, con la
   dicitura «nessun riscontro lessicale»: un requisito assente dal dossier
   sarebbe indistinguibile da un requisito non cercato, ed e' la differenza
   fra `no` e `nr` (R4);
 - NON assegna codici. Il codice lo mette una persona (o un codificatore
   dichiarato) leggendo i passi.

⚠️ Il dossier non sostituisce la lettura del piano nei casi dubbi: e' un
indice ragionato, e il §9 del codebook di Fase 2 impone che ogni codice non
nullo poggi su una citazione che chi codifica ha letto nel suo contesto.

Uso:
    python -I scripts/fase2_dossier.py Ancona
    python -I scripts/fase2_dossier.py --pilota
"""
import collections
import csv
import glob
import gzip
import io
import json
import os
import re
import sys
import unicodedata

CACHE = os.path.join('fase2', '_cache', 'piani')
FUORI = os.path.join('fase2', 'dossier')
FINESTRA = 420          # caratteri di contesto attorno al termine trovato
MAX_PASSI = 6           # passi per requisito, per non annegare chi legge

# I termini NON sono inventati: vengono dalle parole del decreto, paragrafo per
# paragrafo, piu' i sinonimi che i piani italiani usano di fatto per la stessa
# cosa. Dove un sinonimo e' nostro e non del decreto, e' marcato con (*): se un
# codice poggia SOLO su un termine marcato, va riletto nel contesto, perche'
# potrebbe essere un falso positivo.
REQUISITI = collections.OrderedDict([
    ('req_coordinamento', (
        '2.1.2 - coordinamento locale costituito dal Sindaco',
        ['coordinamento locale', 'funzione di supporto', 'sanita e assistenza '
         'sociale', 'assistenza sociale', 'servizi sociali',
         'terzo settore', 'associazioni di rappresentanza',
         'medici di medicina generale', 'pediatri di libera scelta',
         'medico di medicina generale', 'volontariato socioassistenziale',
         'c.o.c', 'coc', 'centro operativo comunale'])),
    ('req_reti_supporto', (
        '2.1.3 - reti di supporto e ambiti di prossimita',
        ['rete di supporto', 'reti di supporto', 'rete di prossimita',
         'reti di prossimita', 'prossimita', 'vicinato', 'caregiver',
         'capacita sociale', 'figure di prossimita', 'rete di vicinato',
         'amministratore di condominio'])),
    ('req_dati', (
        '2.2 - informazioni sulla popolazione: aggregate in pianificazione, '
        'personali in emergenza; auto segnalazione',
        ['auto segnalazione', 'autosegnalazione', 'auto-segnalazione',
         'dato aggregato', 'dati aggregati', 'forma aggregata', 'anonim*',
         'dati personali', 'dati sensibili', 'privacy', 'gdpr',
         'regolamento 679', 'garante', 'anagrafe della fragilita',
         'anagrafe delle fragilita', 'banca dati', 'censimento della '
         'popolazione', 'elenco delle persone', 'non deambulant*',
         'registro', 'schedatura'])),
    ('req_censimento_risorse', (
        '2.3 - ricognizione delle risorse: strutture sociosanitarie, '
        'alloggi senza barriere, mezzi accessibili',
        ['struttura sociosanitaria', 'strutture sociosanitarie',
         'residenza sanitaria', 'r.s.a', 'rsa', 'casa di riposo',
         'case di riposo', 'case-famiglia', 'casa famiglia',
         'intensita di sostegno', 'barriere architettoniche',
         'privi di barriere', 'struttura alberghiera',
         'strutture alberghiere', 'albergo', 'campeggi', 'villaggi turistici',
         'alloggio provvisorio', 'mezzi idonei al trasporto',
         'trasporto di persone con disabilita', 'automezzi attrezzati',
         'pedana', 'sollevatore', 'servizi igienici accessibili'])),
    ('req_informazione_sul_piano', (
        '2.4 - diffusione del Piano e accessibilita della sua pubblicazione',
        ['diffusione del piano', 'conoscenza del piano',
         'pubblicazione del piano', 'pubblicato sul sito',
         'sito web', 'sito istituzionale', 'applicazioni mobili',
         'app', 'accessibilita dei contenuti', 'alternativa testuale',
         'formato accessibile', 'legge 4/2004', 'legge n. 4',
         'linee guida sull accessibilita', 'agid',
         'segnaletica', 'incontri con la popolazione',
         'assemblee pubbliche', 'prodotti specifici per le scuole',
         'scuole', 'pubblicazioni dedicate', 'presentazioni pubbliche'])),
    ('req_piano_comunicazione', (
        '3 - comunicazione e informazione in ordinario e in emergenza',
        ['piano di comunicazione', 'piano della comunicazione',
         'comunicazione in emergenza', 'comunicazione in ordinario',
         'informazione alla popolazione', 'informazione preventiva',
         'ufficio stampa', 'portavoce', 'addetto stampa',
         'contact center', 'sportello', 'numero verde', 'social',
         'sms', 'app di allertamento', 'allertamento',
         'canali di ascolto', 'indagini conoscitive'])),
    ('req_formazione_esercitazioni', (
        '2.5 - formazione e esercitazioni, con le persone con disabilita',
        ['formazione', 'percorso formativo', 'percorsi formativi',
         'corso di formazione', 'corsi di formazione', 'addestramento',
         'esercitazione', 'esercitazioni', 'prova di evacuazione',
         'sensibilizzazione', 'io non rischio'])),
    ('req_valutazione_necessita', (
        '4 - presidi di valutazione delle necessita assistenziali',
        ['svei', 'valutazione delle esigenze', 'valutazione delle necessita',
         'esigenze immediate', 'triage', 'presidio',
         'presidio sanitario', 'presidio medico', 'infermieri',
         'infermiere', 'assistenti sociali', 'assistente sociale',
         'servizi domiciliari', 'assistenza domiciliare',
         'area di accoglienza', 'aree di accoglienza'])),
])

# ⚠️ DIFETTO 40. Il §8.2 del codebook prescrive un elenco di termini di
# ricerca, e nella prima implementazione -- 231 termini organizzati per
# requisito -- erano andati persi proprio i piu' importanti: su 231 nessuno era
# `disabil*`, `specifiche necessita`, `fragil*`, `inclusiv*`, `anzian*` o
# `vulnerabil*` come termine a se. La sonda non cercava la parola che nomina la
# popolazione che questa ricerca studia, e i dossier risultavano muti proprio
# sui piani che la trattano. Questo gruppo e' l'elenco del §8.2, alla lettera:
# non si organizza per requisito, perche' serve a dire DOVE il piano parla
# delle persone, prima di chiedersi che cosa preveda.
POPOLAZIONE = collections.OrderedDict([
    ('pop_disabilita', (
        '8.2 - dove il piano nomina le persone, in qualunque forma',
        ['disabil*', 'specifiche necessita', 'specifiche esigenze',
         'esigenze specifiche', 'fragil*', 'non autosufficien*',
         'inclusiv*', 'anzian*', 'minor*', 'vulnerabil*',
         'persone con ridotta autonomia', 'ridotta autonomia',
         'categorie vulnerabili', 'soggetti vulnerabili',
         'popolazione vulnerabile', 'portatori di interesse'])),
])

OBIETTIVI = collections.OrderedDict([
    ('ob_accessibilita_informazioni', [
        'accessibilita', 'informazione accessibile', 'comprensibile',
        'linguaggio semplice', 'semplificazione dei contenuti',
        'comportamenti corretti', 'norme di comportamento']),
    ('ob_applicabilita_misure', [
        'misure di tutela', 'evacuazione', 'soccorso',
        'assistenza alla popolazione', 'allontanamento',
        'messa in sicurezza', 'non autosufficient*', 'allettat*']),
    ('ob_sistemazione_alloggiativa', [
        'sistemazione alloggiativa', 'alloggio', 'area di accoglienza',
        'aree di accoglienza', 'tendopoli', 'struttura ricettiva',
        'ricovero', 'accoglienza', 'posti letto']),
    ('ob_continuita_terapeutica', [
        'protocollo terapeutico', 'continuita terapeutica',
        'farmaci salvavita', 'farmaci', 'elettromedical',
        'dialisi', 'ossigenoterapia', 'apparecchiature',
        'riabilitativ*', 'terapi*']),
])

FORMATI = collections.OrderedDict([
    ('fmt_lis', ['lis', 'lingua dei segni', 'interprete lis',
                 'lis tattile', 'interpretariato']),
    ('fmt_sottotitoli', ['sottotitol*']),
    ('fmt_caa', ['caa', 'comunicazione aumentativa']),
    ('fmt_easy_to_read', ['easy to read', 'easy-to-read', 'lettura facile',
                          'linguaggio facile', 'alta leggibilita']),
    ('fmt_braille', ['braille']),
    ('fmt_lingua_straniera', ['lingua straniera', 'lingue straniere',
                              'inglese', 'stranieri', 'mediatore culturale']),
    ('fmt_pittogrammi', ['pittogramm*', 'simboli', 'icone']),
    ('fmt_segnale_sonoro', ['segnale sonoro', 'avviso sonoro', 'sirena',
                            'allarme acustico']),
])

TIPI = collections.OrderedDict([
    ('tipo_motoria', ['disabilita motoria', 'motoria', 'carrozzina',
                      'sedia a rotelle', 'deambulazione', 'non deambulant',
                      'allettat*', 'ridotta mobilita']),
    ('tipo_uditiva', ['disabilita uditiva', 'uditiva', 'sord*', 'ipoacus*',
                      'non udenti']),
    ('tipo_visiva', ['disabilita visiva', 'visiva', 'ciech*', 'ipovedent*',
                     'non vedenti']),
    ('tipo_intellettiva', ['disabilita intellettiva', 'intellettiva',
                           'cognitiv*', 'psichica', 'autism*',
                           'disturbo dello spettro', 'demenza',
                           'alzheimer']),
    ('tipo_sanitaria', ['elettromedical*', 'dialisi', 'ossigen*',
                        'salvavita', 'patologie con effetti invalidanti',
                        'malati cronici', 'terapia intensiva',
                        'supporto tecnologico']),
])

LESSICO_DATATO = ['handicappat*', 'sordomut*', 'minorat*', 'invalidi', 'invalido',
                  'portatori di handicap', 'portatore di handicap',
                  'diversamente abil*', 'subnormal*', 'inabil*']


def senza_accenti(s):
    s = unicodedata.normalize('NFD', s)
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()


def normalizza(s):
    """abbassa, toglie accenti e comprime gli spazi: la ricerca deve trovare
    'disabilità' scritto 'disabilita', 'DISABILITÀ' e 'disabilitÃ '."""
    return re.sub(r'\s+', ' ', senza_accenti(s))


CREDENZIALI = [
    # ⚠️ Un piano comunale conteneva, a una pagina sulle procedure di allerta,
    # l'ID e la PASSWORD di una casella PEC della protezione civile, in
    # chiaro. Il dossier l'ha ricopiata e il repository l'ha versionata: tre
    # commit. Il repository e' privato, quindi l'esposizione e' rimasta quella
    # dell'account, ma il meccanismo non dipendeva da questo -- e un
    # repository di replicazione nasce per diventare pubblico.
    #
    # La regola del §6 del codebook di Fase 1 vieta di conservare elenchi
    # nominativi; una credenziale operativa non e' un elenco nominativo, e
    # per questo non era coperta. Lo e' ora: un segreto trovato in un
    # documento pubblico resta un segreto, e ricopiarlo in un file piu'
    # indicizzabile dell'originale e' un danno che aggiungiamo noi.
    (re.compile(r'(\b(?:PW|PWD|PASSWORD|PASS|P\.?W\.?)\s*[:=]\s*)\S+',
                re.I), r'\1[CREDENZIALE OSCURATA]'),
    (re.compile(r'(\bID\s*[:=]\s*)[\w.+-]+@[\w.-]+', re.I),
     r'\1[CREDENZIALE OSCURATA]'),
    # ⚠️ `utenza` NON sta in questa lista, e la prima versione ce la metteva.
    # In un piano di protezione civile «utenza» non vuol dire «account»: vuol
    # dire bacino di utenza, utenze idriche, utenze sensibili. Su un comune ha
    # cancellato una cifra di POPOLAZIONE -- «Popolazione Bacino di Utenza:
    # [n]» diventato «Popolazione Bacino di [CREDENZIALE OSCURATA]» -- e
    # cancellare un dato credendo di proteggerlo e' il modo in cui una misura
    # di riservatezza diventa una perdita di dati. Il collaudo H copre ora
    # anche questo verso.
    (re.compile(r'(\b(?:username|user|login|codice di accesso)\s*[:=]\s*)'
                r'\S+', re.I), r'\1[CREDENZIALE OSCURATA]'),
]


def ripulisci(testo):
    """Toglie i surrogati UTF-16 SPAIATI, che non si possono scrivere.

    Un PDF puo' consegnare un surrogato alto senza il suo basso: Python lo
    tiene in memoria senza protestare, e poi `io.open(..., encoding='utf-8')`
    solleva «surrogates not allowed» **al momento di scrivere il dossier**,
    cioe' dopo aver fatto tutto il lavoro.

    ⚠️ Su questo corpus e' **un carattere solo**, in un comune, e ha fatto
    cadere l'intera passata su 94: i dossier dei comuni successivi in ordine
    alfabetico non sono stati rigenerati, fra cui uno dei tre il cui corpus
    era appena cambiato. Un singolo byte di spazzatura che annulla una passata
    e' il motivo per cui si ripulisce alla sorgente e non si cattura
    l'eccezione a valle: catturarla avrebbe prodotto un dossier mancante al
    posto di un errore, che e' peggio.

    Non e' censura di contenuto: un surrogato spaiato non e' un carattere, e
    `fase2_accessibilita.quota_illeggibile()` lo conta fra i caratteri che non
    sono testo.

    Dalla stessa passata si neutralizzano anche i **caratteri di controllo C0**
    sparsi dentro un testo per il resto leggibile: su nove dossier erano fra 1
    e 78 caratteri, al massimo lo 0,49%, quindi **non falsano nessun
    conteggio** e la correzione e' cosmetica. Si fa perche' un carattere di
    controllo non e' mai contenuto, e perche' una citazione che ne contiene uno
    e' illeggibile nel punto in cui si vorrebbe citarla. Il giudizio sul
    documento resta a `quota_illeggibile()`, che lavora sull'intero file: qui
    si ripulisce una citazione, non si assolve un documento."""
    if not testo:
        return testo
    return ''.join(
        '�' if (0xD800 <= ord(c) <= 0xDFFF
                     or (ord(c) < 32 and c not in '\n\r\t')) else c
        for c in testo)


def oscura(testo):
    """Toglie dai passi le credenziali operative trovate nei piani.

    ⚠️ Non e' una misura di sicurezza: e' una misura di non-amplificazione. Il
    segreto resta nel PDF del comune, e li' non possiamo farci nulla; quello
    che possiamo non fare e' ricopiarlo in un dossier versionato, cercabile e
    piu' leggibile dell'originale. Vale per i dossier e, poiche'
    `fase2_cerca.py` importa da qui, anche per le ricerche puntuali."""
    for rx, sost in CREDENZIALI:
        testo = rx.sub(sost, testo)
    return testo


def pattern(termine):
    """Il pattern di ricerca di UN termine, normalizzato.

    ⚠️ Unica in tutto il progetto: `fase2_cerca.py` la importa da qui. Prima
    aveva una regola propria -- sottostringa nuda -- e cercava nello stesso
    corpus con criteri diversi dal dossier: 'LIS' vi corrispondeva a
    'Legislazione' (difetto 39, trovato dal secondo codificatore cieco, che per
    aggirarlo si era scritto uno script proprio). Due strumenti che interrogano
    lo stesso corpus con due regole diverse sono un difetto in se'.

    Regola: un termine che finisce con '*' e' un PREFISSO voluto ('sord*' deve
    prendere sordo, sordi, sordita'); ogni altro si chiude con \\b, cosi' 'app'
    prende "APP, ecc." e non "approvvigionamento" (difetto 38). Ritorna None
    per un termine vuoto.
    """
    tn = normalizza(termine)
    prefisso = tn.endswith('*')
    nudo = tn.rstrip('* ').strip()
    if not nudo:
        return None
    pat = re.escape(nudo)
    if re.match(r'^[a-z0-9]', nudo):
        pat = r'\b' + pat
    if not prefisso and nudo[-1].isalnum():
        pat = pat + r'\b'
    return pat


def file_ammessi():
    """I file che la passata corrente di fase2_accessibilita.py riconosce.

    ⚠️ Non si legge la cache a vista. La cache conserva anche le voci dei file
    SUPERATI, che non sono piu' nel manifest e sono stati spostati in
    `_superati/`: leggerle significa contare lo stesso documento piu' volte.
    Caso d'origine, Fermo: in cache ci sono quattro file da 164 pagine --
    `01_Relazione`, `02_File1`, `03_File2`, `04_ManualeFilePianoEmer` -- e i
    tre ultimi sono copie del primo sotto altro nome. Senza questo filtro il
    dossier leggeva 760 pagine invece di 271 e ogni passo compariva quattro
    volte, cioe' una prova sola travestita da quattro.
    E' lo stesso difetto di `--pubblica` di scarica.py, che pubblicava 595 file
    perche' si fidava del disco invece del manifest.

    ⚠️ **E si escludono i file ILLEGGIBILI**, cioe' quelli che la passata
    marca `no_mojibake`. Senza questa esclusione il dossier presentava come
    contenuto pagine che non sono testo: su un comune il piano principale, 94
    pagine su 94, con il 70% di caratteri che non sono caratteri. La sonda non
    vi trovava termini -- e `pagine_di()` scarta le pagine vuote, non quelle
    di spazzatura -- quindi quelle 94 pagine entravano nel conteggio delle
    pagine lette e in nessun passo: il dossier dichiarava una copertura che
    non aveva, e i codici di quel comune poggiavano sugli allegati, uno dei
    quali e' un PEE fuori perimetro. Un documento che non abbiamo letto deve
    essere ASSENTE dal dossier, non silenzioso dentro di esso, perche' e' la
    differenza fra `nr` e 0 (R11)."""
    amm = collections.defaultdict(set)
    p = os.path.join('fase2', 'accessibilita.csv')
    if not os.path.isfile(p):
        return None
    for r in csv.DictReader(io.open(p, encoding='utf-8-sig'), delimiter=';'):
        # ...salvo che il testo venga dal nostro OCR (04/12/2026): in quel
        # caso la cache contiene le pagine OCR, non la spazzatura del font.
        if ((r.get('testo_estraibile') or '') == 'no_mojibake'
                and (r.get('testo_da_ocr') or '') != 'si'):
            continue
        amm[r['comune']].add(r['file'])
    return amm


AMMESSI = file_ammessi()


def pagine_di(comune_cartella, comune):
    """restituisce [(nome_file, n_pagina_1based, testo)] dai soli file che il
    manifest corrente riconosce"""
    fuori = []
    attesi = (AMMESSI or {}).get(comune)
    scartati = []
    # ⚠️ RICORSIVO, e per un difetto costato 810 pagine (difetto 45). Gli
    # archivi estratti da `scripts/estrai.py` finiscono in sottocartelle
    # `<file>_estratto/`, e un glob di un solo livello non le vedeva: su un
    # comune le pagine invisibili erano PIU' di quelle lette -- 210 contro
    # 133 -- e il piano vero, una relazione in quattro volumi, era tutto la'
    # dentro. I file erano regolarmente nel manifest: non era un problema di
    # acquisizione, era il dossier che non li cercava.
    percorsi = sorted(glob.glob(os.path.join(comune_cartella, '*.json.gz'))
                      + glob.glob(os.path.join(comune_cartella, '*', '*.json.gz')))
    for g in percorsi:
        try:
            d = json.load(gzip.open(g, 'rt', encoding='utf-8'))
        except Exception as e:
            print('  [ATTENZIONE] cache illeggibile %s: %r' % (g, e))
            continue
        nome = (d.get('metriche') or {}).get('file') or os.path.basename(g)
        if attesi is not None and nome not in attesi:
            scartati.append(nome)
            continue
        for i, t in enumerate(d.get('pagine') or [], 1):
            if t and t.strip():
                # ⚠️ Si oscura ALLA SORGENTE, non a ogni punto di uscita.
                # La prima versione chiamava oscura() sui due punti in cui il
                # dossier stampa un passo, e la credenziale e' ricomparsa:
                # i punti di uscita sono piu' di due, e ne nascono altri.
                # Qui passa TUTTO cio' che gli strumenti leggono -- dossier,
                # fase2_cerca, fase2_classifica -- e una sola chiamata li copre.
                fuori.append((nome, i, oscura(ripulisci(t))))
    if scartati:
        print('  [superati, esclusi dal dossier] %s: %d file -> %s'
              % (comune, len(scartati),
                 ', '.join(s[:44] for s in scartati[:4])))
    if attesi is None:
        print('  [ATTENZIONE] %s: accessibilita.csv assente, la cache e\' '
              'letta a vista e puo\' contenere file superati' % comune)
    return fuori


def cerca(pagine, termini):
    """(passi, pagine_toccate). Un passo e' (file, pagina, termine, estratto)"""
    passi, toccate = [], set()
    for nome, n, testo in pagine:
        norm = normalizza(testo)
        for t in termini:
            tn = normalizza(t)
            # ⚠️ DIFETTO 38. La versione precedente faceva `tn.strip()` e
            # apriva soltanto il confine SINISTRO: `\bapp` intercettava
            # "approvvigionamento", "apposite", "appositi", e
            # req_informazione_sul_piano risultava con 31 riscontri del
            # termine 'app' quando ne aveva due veri. Lo spazio finale che
            # doveva distinguerli era proprio quello che strip() buttava via.
            # Regola attuale: un termine che finisce con '*' e' un PREFISSO
            # voluto ('sord*' deve prendere sordo, sordi, sordita'); tutti
            # gli altri si chiudono con \b, cosi' 'app' prende "APP, ecc." e
            # non "approvvigionamento".
            pat = pattern(tn)
            if pat is None:
                continue
            for m in re.finditer(pat, norm):
                a = max(0, m.start() - FINESTRA // 2)
                estratto = re.sub(r'\s+', ' ',
                                  testo[a:a + FINESTRA]).strip()
                passi.append((nome, n, t.strip(), estratto))
                toccate.add((nome, n))
                break        # un passo per termine per pagina
    return passi, toccate


def scrivi_dossier(comune, cartella):
    pagine = pagine_di(cartella, comune)
    if not pagine:
        print('  %s: nessuna pagina in cache, salto' % comune)
        return None
    tot = len(pagine)
    righe = []
    w = righe.append
    w('# Dossier di evidenze - Fase 2')
    w('## %s' % comune)
    w('')
    w('Pagine con testo in cache: **%d**, su %d file.'
      % (tot, len(set(p[0] for p in pagine))))
    w('')
    w('> ⚠️ **Come si legge.** Ogni passo e\' citato ALLA LETTERA con il suo')
    w('> numero di pagina: la citazione del codebook si copia da qui, non si')
    w('> riassume. Una voce con «nessun riscontro lessicale» significa che il')
    w('> termine non c\'e\', **non** che il requisito e\' assente: prima di')
    w('> codificare `no` invece di `nr` va verificato che il documento parli')
    w('> davvero di quel tema con altre parole. I termini marcati (*) sono')
    w('> nostri e non del decreto: un codice che poggia solo su quelli va')
    w('> riletto nel contesto.')
    w('')

    toccate_tutte = set()
    for titolo, gruppo in [
            ('Dove il piano nomina le persone (§8.2)', POPOLAZIONE),
            ('Requisiti operativi (§5.3)', REQUISITI),
                           ('Obiettivi (§5.2)', OBIETTIVI),
                           ('Formati accessibili (§5.4)', FORMATI),
                           ('Tipi di disabilita (§5.4-bis)', TIPI)]:
        w('---')
        w('')
        w('## %s' % titolo)
        w('')
        for campo, valore in gruppo.items():
            etichetta, termini = (valore if isinstance(valore, tuple)
                                  else ('', valore))
            passi, toccate = cerca(pagine, termini)
            toccate_tutte |= toccate
            w('### `%s`' % campo)
            if etichetta:
                w('*%s*' % etichetta)
            w('')
            if not passi:
                w('**nessun riscontro lessicale** su %d termini cercati.'
                  % len(termini))
                w('')
                continue
            quali = collections.Counter(p[2] for p in passi)
            w('riscontri: **%d** su %d pagine distinte - termini: %s'
              % (len(passi), len(toccate),
                 ', '.join('%s (%d)' % (t, n)
                           for t, n in quali.most_common(8))))
            w('')
            # i passi piu' informativi: quelli dove compaiono piu' termini
            scelti = sorted(passi, key=lambda p: -len(p[3]))[:MAX_PASSI]
            for nome, n, t, estratto in scelti:
                w('- **p. %d** (`%s`) - *%s*' % (n, nome[:52], t))
                w('  > %s' % estratto.replace('\n', ' '))
            w('')

    w('---')
    w('')
    w('## Lessico datato (§5.4-bis)')
    w('')
    passi, toccate = cerca(pagine, LESSICO_DATATO)
    if passi:
        quali = collections.Counter(p[2] for p in passi)
        w('**presente**: %s' % ', '.join('%s (%d)' % (t, n)
                                         for t, n in quali.most_common()))
        w('')
        for nome, n, t, estratto in passi[:4]:
            w('- **p. %d** - *%s*' % (n, t))
            w('  > %s' % estratto.replace('\n', ' '))
    else:
        w('nessuno dei %d termini datati compare.' % len(LESSICO_DATATO))
    w('')
    w('---')
    w('')
    w('## Copertura della sonda')
    w('')
    w('Pagine intercettate da almeno un termine: **%d su %d** (%.0f%%).'
      % (len(toccate_tutte), tot, 100.0 * len(toccate_tutte) / tot))
    w('')
    w('⚠️ Il complemento - **%d pagine** - non e\' stato letto da nessuna'
      % (tot - len(toccate_tutte)))
    w('sonda. In un piano di protezione civile e\' in gran parte cartografia,')
    w('tabelle di risorse e procedure per rischio, ma **non si puo\' dare per')
    w('scontato**: se i requisiti risultano quasi tutti a zero, la prima')
    w('ipotesi da escludere e\' che il piano usi un lessico diverso dal')
    w('nostro, non che il piano sia vuoto.')
    w('')

    if not os.path.isdir(FUORI):
        os.makedirs(FUORI)
    fuori = os.path.join(FUORI, '%s.md' % comune.replace(' ', '_'))
    io.open(fuori, 'w', encoding='utf-8', newline='\n').write(
        '\n'.join(righe) + '\n')
    return fuori, tot, len(toccate_tutte)


# Il pilota: massima varianza, non un campione casuale. Vedi il verbale in
# log/arbitraggio.md. Rimini era stato scelto come caso degenere (1 pagina) ma
# in cache ha 0 caratteri -- i suoi "PDF" erano gusci, giustamente spostati in
# _superati/ -- quindi non e' codificabile e il suo posto va a Lecco, che e' il
# piano con testo piu' piccolo del corpus (11 pagine).
PILOTA = ['Ancona', 'Ascoli-Piceno', 'Pesaro', 'Fermo', 'Genova',
          'La-Spezia', 'Napoli', 'Lecco', 'Avellino', 'Trieste']


def main(argv):
    if not os.path.isdir(CACHE):
        print('Cache assente: %s' % CACHE)
        print('La cache si ricrea con python -I scripts/fase2_accessibilita.py')
        return 2
    disponibili = {os.path.basename(p): p
                   for p in glob.glob(os.path.join(CACHE, '*'))
                   if os.path.isdir(p)}
    if '--pilota' in argv:
        voluti = PILOTA
    elif '--tutti' in argv:
        voluti = sorted(disponibili)
    else:
        voluti = [a for a in argv[1:] if not a.startswith('--')]
    if not voluti:
        sys.stdout.buffer.write(__doc__.encode('utf-8', 'replace'))
        print('disponibili: %s' % ', '.join(sorted(disponibili)))
        return 1
    fatti = 0
    for v in voluti:
        chiave = v if v in disponibili else v.replace(' ', '-')
        if chiave not in disponibili:
            print('  [NON TROVATO] %s' % v)
            continue
        esito = scrivi_dossier(chiave.replace('-', ' '), disponibili[chiave])
        if esito:
            fuori, tot, toc = esito
            print('  %-18s %5d pagine, %4d intercettate (%2.0f%%)  -> %s'
                  % (chiave, tot, toc, 100.0 * toc / tot, fuori))
            fatti += 1
    print('\ndossier scritti: %d' % fatti)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
