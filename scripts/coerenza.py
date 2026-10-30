# -*- coding: utf-8 -*-
"""
Controllo di coerenza interna dei JSON di codifica.

`consolida.py` valida gli enum a valore singolo, ma NON controlla:
  - i tre campi **multi-valore** (`ostacoli_tecnici`, `coordinamento_componenti`,
    `materiali_tipo`), che non sono nel suo dizionario ENUM: e' cosi' che
    `robots_blocco_host_atti` e' entrato nel dataset senza essere segnalato;
  - le regole **fra campi** del codebook, che sono la maggior parte delle regole:
    R3 (ogni codice non nullo richiede una prova), R4 (`no` solo dove una fonte
    attesta l'assenza), la soglia di `piano_presente`, lo zero documentato del §3,
    le esclusioni del §2.5 e del §2.6.

Questo script copre quel buco. Va eseguito su `raccolta/` prima di ogni commit di
dati, e su `verifica/` durante la doppia codifica.

Severita':
  [ERRORE]  viola una regola scritta del codebook: va corretto
  [AVVISO]  combinazione sospetta che richiede un giudizio umano

Uso:
    python -I scripts/coerenza.py
    python -I scripts/coerenza.py verifica
"""
import csv
import glob
import io
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRAME = os.path.join(BASE, 'frame.csv')

def out_per(cartella):
    """Un report per cartella: eseguirlo su verifica/ non deve sovrascrivere
    quello di raccolta/, che e' il controllo sul dataset."""
    suffisso = '' if cartella == 'raccolta' else '_' + cartella
    return os.path.join(BASE, 'log', 'coerenza%s.md' % suffisso)

# I tre campi multi-valore, separatore '|'. Assenti dall'ENUM di consolida.py.
MULTI = {
    'ostacoli_tecnici': {'nessuno', 'http_5xx', 'tls_invalido', 'sito_in_migrazione',
                         'robots_blocco', 'pdf_non_estraibile', 'spa_javascript',
                         'spa_javascript_risolto', 'waf_403', 'captcha',
                         # v1.12, tutti e tre ostacoli DEL COMUNE (R11):
                         # l'origine non restituisce byte; il contenuto e' stato
                         # rimosso o messo fuori pubblicazione; il documento e' in
                         # busta di firma digitale .p7m, che un cittadino senza
                         # software di verifica non apre
                         'origine_non_risponde', 'contenuto_rimosso',
                         'busta_firma_digitale',
                         # v1.19: documento pubblicato ma dietro login. Il
                         # contenuto c'e', e' l'accesso a essere riservato:
                         # `contenuto_rimosso` significherebbe un'altra cosa.
                         'richiede_autenticazione'},
    'coordinamento_componenti': {'sanitario_sociale', 'terzo_settore',
                                 'associazioni_rappresentanza', 'non_applicabile'},
    'materiali_tipo': {'nessuno', 'opuscolo', 'brochure', 'infografica', 'video',
                       'pagina_web', 'app_informativa', 'lis', 'sottotitoli', 'caa',
                       'easy_to_read', 'braille', 'lingua_straniera', 'altro'},
}

DATA_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')


def vuoto(v):
    if v is None:
        return True
    if isinstance(v, (list, tuple, dict)):
        return len(v) == 0
    return not str(v).strip()


def intero(v):
    try:
        return int(str(v).strip() or 0)
    except ValueError:
        return None



# --- integrita' delle citazioni (v1.25, caso Trieste) ---------------------
RE_CITAZIONE = re.compile(r'«(.+?)»', re.DOTALL)
# Le congiunzioni che aprono una concessiva: annunciano che la frase NON e'
# finita, e che cio' che segue puo' rovesciare quanto detto fin li'.
_CONCESSIVE = (r'pur\s+non', 'pur', 'benche', 'benché', 'sebbene',
               'nonostante', 'ancorche', 'ancorché', r'fermo\s+restando',
               r'anche\s+se', 'quantunque', 'malgrado')
RE_CONCESSIVA = re.compile(
    r'\b(?:%s)\b' % '|'.join(_CONCESSIVE),
    re.IGNORECASE)
# La principale che la concessiva regge: una virgola seguita da un verbo o da
# un ausiliare. Grossolana e dichiarata -- serve a non gridare su ogni
# citazione, non a fare analisi grammaticale.
_VERBI = ("è", "e'", "era", "sono", r"si\b", r"ha\b", "hanno", "viene",
          "vengono", r"fu\b", "venne", "risulta", "resta", "rimane",
          r"è\s+stat", r"e'\s+stat")
RE_PRINCIPALE = re.compile(r',\s*(?:%s)' % '|'.join(_VERBI), re.IGNORECASE)


def controlla(d, dpc_assenza_attestata):
    """Ritorna una lista di (severita, regola, messaggio)."""
    e = []

    def err(regola, msg):
        e.append(('ERRORE', regola, msg))

    def avv(regola, msg):
        e.append(('AVVISO', regola, msg))

    g = lambda k: d.get(k, '')

    # --- A0. tipo dei campi di lista ------------------------------------------
    # Lo schema dichiara questi tre campi come liste, ma il QA non lo verificava
    # e 26 record su 109 avevano una stringa: `consolida.py` serializza le liste
    # in JSON e lascia passare le stringhe grezze, quindi la colonna del CSV era
    # eterogenea (a volte un array, a volte testo libero). Difetto del pacchetto
    # di replica, non dei dati: normalizzato in v1.22 e qui reso non ripetibile.
    for campo in ('soggetti_consultati', 'piano_file_elenco', 'materiali_elenco',
                  'query_log'):
        v = d.get(campo)
        if v is not None and not isinstance(v, list):
            err('schema', '`%s` deve essere una lista, non %s'
                % (campo, type(v).__name__))

    # --- A. enum multi-valore -------------------------------------------------
    for campo, ammessi in MULTI.items():
        raw = g(campo)
        if vuoto(raw):
            continue
        for tok in [t.strip() for t in str(raw).split('|') if t.strip()]:
            if tok not in ammessi:
                err('§2.7/§2.6', 'valore fuori enum in `%s`: `%s`' % (campo, tok))
        toks = [t.strip() for t in str(raw).split('|') if t.strip()]
        if 'nessuno' in toks and len(toks) > 1:
            err('§2.7', '`%s` combina `nessuno` con altri valori: %s'
                % (campo, raw))
        if 'non_applicabile' in toks and len(toks) > 1:
            err('§2.6', '`%s` combina `non_applicabile` con altri valori: %s'
                % (campo, raw))

    # --- B. R3: ogni codice non nullo richiede una prova ----------------------
    cod = intero(g('coinvolgimento_disabili'))
    if cod is None:
        err('§3', '`coinvolgimento_disabili` non e un intero: %r'
            % g('coinvolgimento_disabili'))
    elif cod > 0:
        if vuoto(g('coinvolgimento_evidenza')):
            err('R3', 'codice %d senza `coinvolgimento_evidenza`' % cod)
        if vuoto(g('coinvolgimento_url')):
            err('R3', 'codice %d senza `coinvolgimento_url`' % cod)
        if len(str(g('coinvolgimento_evidenza'))) > 300:
            avv('R3', '`coinvolgimento_evidenza` supera i 300 caratteri (%d)'
                % len(str(g('coinvolgimento_evidenza'))))

    if g('impegno_inclusivo') == 'si':
        if vuoto(g('impegno_evidenza')):
            err('R3', '`impegno_inclusivo = si` senza `impegno_evidenza`')
        if vuoto(g('impegno_url')) and vuoto(g('impegno_atto')):
            err('R3', '`impegno_inclusivo = si` senza ne `impegno_url` ne '
                      '`impegno_atto`')
        if g('impegno_tipo') == 'nessuno':
            err('§2.4', '`impegno_inclusivo = si` con `impegno_tipo = nessuno`')
    elif g('impegno_tipo') not in ('nessuno', ''):
        avv('§2.4', '`impegno_tipo = %s` ma `impegno_inclusivo = %s`'
            % (g('impegno_tipo'), g('impegno_inclusivo')))

    # --- C. piano -------------------------------------------------------------
    nfile = intero(g('piano_n_file'))
    pres = g('piano_presente')

    if g('piano_anno_fonte') == 'delibera' and vuoto(g('piano_data_approvazione')):
        err('§2.2', '`piano_anno_fonte = delibera` senza `piano_data_approvazione`')
    if not vuoto(g('piano_data_approvazione')) \
            and not DATA_RE.match(str(g('piano_data_approvazione'))):
        err('§2.2', '`piano_data_approvazione` non e in formato AAAA-MM-GG: %r'
            % g('piano_data_approvazione'))

    if str(g('piano_anno')).strip() == 's.d.' \
            and g('piano_anno_fonte') != 'non_determinabile':
        err('§2.2', '`piano_anno = s.d.` impone `piano_anno_fonte = '
                    'non_determinabile`, trovato `%s`' % g('piano_anno_fonte'))

    if pres == 'si' and nfile == 0:
        if g('piano_reperimento') not in ('attestato_non_pubblicato',
                                          'pagina_viva_link_rotti',
                                          'documenti_vivi_pagina_non_reperita',
                                          # v1.21: zero NON verificato, non zero constatato
                                          'non_verificato'):
            avv('§2.2', '`piano_presente = si` con 0 file ma `piano_reperimento '
                        '= %s`: la soglia del §2.2 prevede '
                        '`attestato_non_pubblicato`' % g('piano_reperimento'))
        if g('piano_tipo_documento') != 'non_determinabile':
            err('§2.2', 'piano non pubblicato (0 file) ma `piano_tipo_documento '
                        '= %s`: il §2.2 impone `non_determinabile`, non si '
                        'attribuisce un tipo sulla fiducia'
                % g('piano_tipo_documento'))

    if pres in ('no', 'nr') and nfile:
        err('§2.2', '`piano_presente = %s` ma `piano_n_file = %d`' % (pres, nfile))

    if pres == 'no' and d.get('id_comune') not in dpc_assenza_attestata:
        err('R4', '`piano_presente = no` senza fonte che attesti l assenza: R4 '
                  'ammette `no` solo per i 5 capoluoghi con assenza attestata dal '
                  'registro DPC, altrove l esito negativo e `nr`')

    if g('piano_tipo_documento') == 'piano_speditivo' and g('confidenza') == 'alta':
        err('§2.2', '`piano_speditivo` forza `confidenza` a non superare `media`')

    # --- D. §2.6 coordinamento e censimento ----------------------------------
    comp = str(g('coordinamento_componenti'))
    if g('coordinamento_locale') in ('no', 'nr'):
        if comp.strip() and comp.strip() != 'non_applicabile':
            err('§2.6', '`coordinamento_locale = %s` impone '
                        '`coordinamento_componenti = non_applicabile`, trovato `%s`'
                % (g('coordinamento_locale'), comp))
    elif g('coordinamento_locale') in ('si', 'parziale'):
        if vuoto(comp) or comp.strip() == 'non_applicabile':
            err('§2.6', '`coordinamento_locale = %s` richiede di specificare le '
                        'componenti' % g('coordinamento_locale'))
        if g('coordinamento_locale') == 'si' and comp.strip() != 'non_applicabile':
            mancanti = {'sanitario_sociale', 'terzo_settore',
                        'associazioni_rappresentanza'} - set(
                            t.strip() for t in comp.split('|'))
            if mancanti:
                err('§2.6', '`coordinamento_locale = si` richiede TUTTE le '
                            'componenti; mancano: %s. Con una parte vale '
                            '`parziale`' % ', '.join(sorted(mancanti)))

    if g('censimento_tipo') in ('acquisto_deliberato', 'segnalazione_mono_rischio') \
            and g('censimento_persone') != 'nr':
        err('§2.6', '`censimento_tipo = %s` non e valorizzante: `censimento_persone`'
                    ' deve essere `nr`, trovato `%s`'
            % (g('censimento_tipo'), g('censimento_persone')))
    if g('censimento_persone') == 'si' and vuoto(g('censimento_tipo')):
        err('R3', '`censimento_persone = si` senza `censimento_tipo`')

    # --- E. §2.5 materiali ----------------------------------------------------
    mat = g('materiali_comunicativi')
    nmat = intero(g('materiali_n'))
    if mat == 'si':
        if vuoto(g('materiali_url')):
            err('R3', '`materiali_comunicativi = si` senza `materiali_url`')
        if not nmat:
            err('R3', '`materiali_comunicativi = si` con `materiali_n = 0`')
        if g('materiali_livello') == 'nessuno':
            err('§2.5', '`materiali_comunicativi = si` con '
                        '`materiali_livello = nessuno`')
        if g('materiali_ambito') == 'non_applicabile':
            err('§2.5', '`materiali_comunicativi = si` con '
                        '`materiali_ambito = non_applicabile`')
    if mat == 'nr' and nmat:
        avv('§2.5', '`materiali_comunicativi = nr` («nulla trovato») ma '
                    '`materiali_n = %d`: se un prodotto e stato trovato e non '
                    'supera la soglia, la regola v1.7 vuole `no`' % nmat)

    # invariante livello <-> soglia (v1.12). Era la variabile con l'affidabilita
    # piu' bassa della doppia codifica: i tre disaccordi cadevano tutti qui.
    liv = g('materiali_livello')
    if liv and (liv == 'nessuno') != (mat == 'nr'):
        err('§2.5/v1.12', 'invariante violato: `materiali_livello = nessuno` deve '
                          'equivalere a `materiali_comunicativi = nr` («nulla '
                          'trovato»). Trovato livello `%s` con soglia `%s`: se un '
                          'prodotto comunale e stato trovato il livello lo registra '
                          'e la soglia non puo essere `nr`; se non e stato trovato '
                          'nulla il livello e `nessuno`' % (liv, mat))
    if mat == 'si' and liv not in ('opuscolo_dedicato',
                                   'pieghevole_template_sovracomunale'):
        err('§2.5/v1.12', '`materiali_comunicativi = si` con `materiali_livello = '
                          '%s`: il §2.5 dichiara `pagina_web_divulgativa` e '
                          '`modulistica_autoprotezione` livelli SOTTO soglia. '
                          'Sopra soglia solo `opuscolo_dedicato`, e '
                          '`pieghevole_template_sovracomunale` nel solo caso in cui '
                          'il comune lo pubblichi come proprio (caso Gorizia)' % liv)

    # --- F. §3 v1.9, lo zero documentato -------------------------------------
    forza = g('coinvolgimento_evidenza_forza')
    if forza == 'atto' and g('delibera_stato') != 'letta':
        err('§3/v1.10', '`coinvolgimento_evidenza_forza = atto` richiede '
                        '`delibera_stato = letta`, trovato `%s`'
            % g('delibera_stato'))
    # v1.13: la regola precedente dava ERRORE per `letta` + soggetti vuoti, ma R12
    # (v1.12) prevede esattamente quel caso: un atto letto che NON dichiara
    # soggetti. Il vincolo giusto non e' «compila i soggetti», e' «dichiara che
    # l'atto era muto», cioe' forza = nessuna. Caso d'origine: Genova e La Spezia,
    # le cui delibere nominano solo l'ufficio istruttore.
    if g('delibera_stato') == 'letta' and vuoto(g('soggetti_consultati')) \
            and forza != 'nessuna':
        err('§3/R12', '`delibera_stato = letta` con `soggetti_consultati` vuoto '
                      'richiede `coinvolgimento_evidenza_forza = nessuna`: se '
                      'l atto e stato letto e non dichiara soggetti, per R12 non '
                      'documenta il processo. Trovato `%s`' % (forza or 'vuoto'))
    if cod == 0 and forza == 'atto' and vuoto(g('coinvolgimento_evidenza')):
        err('§3/v1.9', 'zero documentato da un atto senza `coinvolgimento_evidenza`:'
                       ' la citazione dell istruttoria e obbligatoria')
    if cod and cod > 0 and forza == 'nessuna':
        err('§3', 'codice %d con `coinvolgimento_evidenza_forza = nessuna`' % cod)

    # --- G. metadati ----------------------------------------------------------
    if vuoto(g('data_accesso')):
        err('R8', '`data_accesso` mancante')
    elif not DATA_RE.match(str(g('data_accesso'))):
        err('R8', '`data_accesso` non e in formato AAAA-MM-GG: %r'
            % g('data_accesso'))
    if vuoto(g('coder')):
        err('§2.7', '`coder` mancante')
    if vuoto(g('query_log')) and 'nr' in (pres, mat, g('coordinamento_locale'),
                                          g('censimento_persone')):
        err('R5', 'esito `nr` senza `query_log`: R5 chiede di dimostrare la '
                  'diligenza della ricerca')
    if vuoto(g('note')):
        avv('§2.7', '`note` vuoto')

    # --- Y. forza e fonte del coinvolgimento (v1.26) --------------------------
    # Due codificatori ciechi hanno letto in modo opposto la v1.12, che impone
    # `fonte_tipo = nessuna` «quando il codice e 0 e non esiste una fonte». Uno
    # zero DOCUMENTATO una fonte ce l'ha -- l'atto che elenca i soggetti senza
    # associazioni -- ed e' la prova dell'assenza, non la sua mancanza. La
    # v1.26 fissa l'invariante; qui si controlla.
    forza = g('coinvolgimento_evidenza_forza')
    fonte = g('coinvolgimento_fonte_tipo')
    if forza == 'nessuna' and fonte not in ('nessuna', ''):
        avv('v1.26', '`coinvolgimento_evidenza_forza = nessuna` ma '
                     '`coinvolgimento_fonte_tipo = %r`: se nessuna fonte '
                     'documenta il processo, non ce ne puo essere una per il '
                     'codice' % fonte)
    if forza not in ('nessuna', '') and fonte in ('nessuna', ''):
        avv('v1.26', '`coinvolgimento_evidenza_forza = %s` ma '
                     '`coinvolgimento_fonte_tipo = %r`: una fonte che '
                     'documenta il processo e una fonte, e va nominata'
                     % (forza, fonte))

    # --- Z. integrita' delle citazioni (v1.25) --------------------------------
    # Il controllo nasce da un caso reale: la citazione della delibera di
    # TRIESTE era troncata a meta' frase, ed era troncata esattamente dove il
    # senso si rovescia. L'atto diceva che la consultazione non era
    # obbligatoria E CHE il piano era stato trasmesso lo stesso; citata fino a
    # «del Regolamento» diceva il contrario, e il codebook §1 la portava come
    # «il caso piu' forte del dataset». Nessuna eccezione, nessun errore: una
    # frase a meta' che si legge benissimo.
    for campo in ('coinvolgimento_evidenza', 'impegno_evidenza',
                  'impegno_atto', 'soggetti_consultati'):
        v = d.get(campo)
        for t in (v if isinstance(v, list) else [v]):
            if not isinstance(t, str) or '«' not in t:
                continue
            if t.count('«') != t.count('»'):
                err('R3', '`%s`: virgolette caporali sbilanciate (%d aperte, '
                          '%d chiuse). Una citazione non chiusa non e\' '
                          'verificabile' % (campo, t.count('«'),
                                            t.count('»')))
            for cit in RE_CITAZIONE.findall(t):
                c = cit.strip()
                if not RE_CONCESSIVA.search(c):
                    continue
                # Una concessiva REGGE una principale: se la citazione finisce
                # dentro la subordinata, il senso che manca e' proprio quello
                # che la principale porterebbe.
                if not RE_PRINCIPALE.search(c):
                    avv('R3', '`%s`: la citazione contiene una concessiva '
                              '(«%s») e sembra finire prima della principale. '
                              'E\' la forma del difetto di Trieste: '
                              'verificare sulla fonte che il seguito non '
                              'cambi il senso. Citazione: «...%s»'
                        % (campo, RE_CONCESSIVA.search(c).group(0),
                           c[-90:]))

    return e


# --- la riserva di verifica (20/10/2026) -----------------------------------
RISERVA = os.path.join(BASE, 'log', 'riserva_verifica.md')
CODEBOOK_MD = os.path.join(BASE, 'codebook.md')
RE_RISERVATO = re.compile(r'^[|]\s*`(\d{6})`\s*\|\s*([^|]+?)\s*\|\s*$',
                          re.MULTILINE)


def file_di_piano_acquisiti():
    """Quanti file di piano il manifest riconosce, per comune normalizzato.

    ⚠️ La normalizzazione serve: il manifest nomina le cartelle senza accenti
    e con il trattino (`Forli`, `Reggio-nell-Emilia`) mentre i record usano il
    nome vero. Un primo tentativo di questo conteggio, fatto indovinando i
    nomi di cartella, dichiarava zero file su cinque comuni che ne hanno
    centinaia di pagine."""
    import csv
    import unicodedata

    def chiave(n):
        n = unicodedata.normalize('NFD', str(n))
        n = ''.join(c for c in n if unicodedata.category(c) != 'Mn')
        return re.sub(r'[^a-z0-9]', '', n.lower())

    conta = {}
    percorso = os.path.join('piani', '_manifest.csv')
    if not os.path.isfile(percorso):
        return None
    with io.open(percorso, encoding='utf-8-sig') as fh:
        for r in csv.DictReader(fh, delimiter=';'):
            f = (r.get('file') or '').replace('\\', '/')
            if r.get('esito') != 'pubblicato' or not f.startswith('piani/'):
                continue
            parti = f.split('/')
            if len(parti) < 3:
                continue
            k = chiave(parti[1])
            conta[k] = conta.get(k, 0) + 1
    return conta


def controlla_acquisizione():
    """Un comune con file di piano ENUMERATI e NULLA acquisito deve dichiarare
    un ostacolo. Vedi il verbale del 25/10/2026: senza questo controllo, tre
    comuni affermavano insieme di non avere ostacoli e di non avere documenti,
    e in nessuna tabella si distinguevano da un comune letto davvero."""
    import unicodedata

    def chiave(n):
        n = unicodedata.normalize('NFD', str(n))
        n = ''.join(c for c in n if unicodedata.category(c) != 'Mn')
        return re.sub(r'[^a-z0-9]', '', n.lower())

    import glob
    record = []
    for p in sorted(glob.glob(os.path.join('raccolta', '*.json'))):
        try:
            with io.open(p, encoding='utf-8') as fh:
                record.append(json.load(fh))
        except Exception:
            continue
    acq = file_di_piano_acquisiti()
    if acq is None:
        return [('AVV', 'acquisizione_senza_manifest',
                 'piani/_manifest.csv assente: il controllo '
                 'enumerati-contro-acquisiti non e\' stato esercitato')]
    esiti = []
    for d in record:
        n = intero(d.get('piano_n_file'))
        if not n or n <= 0:
            continue
        if acq.get(chiave(d.get('comune')), 0) > 0:
            continue
        ost = (d.get('ostacoli_tecnici') or '').strip()
        if ost in ('', 'nessuno'):
            esiti.append(('ERR', 'enumerati_senza_ostacolo',
                          '%s: piano_n_file = %d ma nessun file di piano nel '
                          'manifest e ostacoli_tecnici = %r. Se non abbiamo '
                          'acquisito nulla, l\'ostacolo va dichiarato: '
                          'altrimenti un limite nostro si traveste da dato '
                          'sul comune (R11).'
                          % (d.get('comune'), n, ost or 'vuoto')))

    # ⚠️ E IL VERSO OPPOSTO, che mancava: file acquisiti e `piano_n_file = 0`.
    #
    # Caso d'origine, 30 ottobre 2026. Il recupero manuale porta i file, il
    # manifest li registra, e il campo che dice quanti file il comune ENUMERA
    # resta a zero perche' nessuno lo aggiorna. Dieci comuni erano in questo
    # stato -- sette trovati misurando l'eleggibilita', tre fra i comuni con
    # `piano_presente = nr` -- e le conseguenze non erano cosmetiche:
    #
    #   - il §2 del codebook di Fase 2 continuava a dire che il piano di
    #     Pescara non e' scaricabile, mentre ne abbiamo quattro file;
    #   - tre comuni avevano un dossier di Fase 2 **senza essere eleggibili**,
    #     perche' l'eleggibilita' si calcola su `piano_presente` e il dossier
    #     sui file che esistono;
    #   - la cifra «97 piani su 109» era in parte un campo vecchio.
    #
    # Il controllo e' asimmetrico rispetto a quello sopra, e deve esserlo: il
    # primo verso e' un ERRORE perche' attribuisce al comune un'assenza che e'
    # nostra; questo e' un AVVISO, perche' un file in piu' di quanti il comune
    # ne enumeri e' possibile e legittimo -- un allegato scaricato da un'altra
    # pagina, un atto. Diventa un problema quando `piano_n_file` e' ZERO e i
    # file ci sono: allora il campo non e' impreciso, e' non aggiornato.
    for d in record:
        n = intero(d.get('piano_n_file'))
        a = acq.get(chiave(d.get('comune')), 0)
        if a > 0 and not n:
            esiti.append(('AVV', 'acquisiti_senza_enumerati',
                          '%s: %d file di piano nel manifest ma '
                          'piano_n_file = %r. Il campo non e\' stato '
                          'aggiornato dopo l\'acquisizione: l\'eleggibilita\' '
                          'di Fase 2 e le cifre sul corpus lo leggono.'
                          % (d.get('comune'), a, d.get('piano_n_file'))))
    return esiti


def controlla_chiavi_ignote():
    """Un nome di campo sbagliato in un record non deve passare in silenzio.

    ⚠️ Caso d'origine, 30 ottobre 2026, e l'ho fatto io. Correggendo l'anno del
    piano di un comune ho scritto la data in `piano_data`, un campo **che non
    esiste**: quello vero e' `piano_data_approvazione`. Il record e' passato da
    `coerenza.py` a **0 errori** con la chiave inventata dentro, e
    `statistiche.py` ha continuato a leggere la data vecchia: il comune restava
    contato fra i piani PRE decreto mentre la nota accanto diceva che e' post.

    E' il modo piu' pulito di produrre un dato sbagliato: la frase accanto al
    numero afferma la correzione, il numero non la riceve, e nulla protesta.
    Corretto il nome, i piani post-decreto sono passati da 19 a 20 -- cioe' la
    variabile indipendente centrale della ricerca.

    L'autorita' sui nomi e' `consolida.py`, che li usa per le colonne del CSV:
    si leggono da la', cosi' il controllo non ha una lista propria da tenere
    aggiornata."""
    import glob
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import consolida
    except Exception as e:
        return [('ERR', 'chiavi_ignote_non_eseguito',
                 'consolida.py non importabile, quindi i nomi dei campi non '
                 'sono stati verificati: %r' % e)]
    # Campi che vivono nei JSON per disegno e NON sono colonne del CSV:
    # sono elenchi e tracce, che in una tabella non starebbero. Si dichiarano
    # qui perche' il controllo resti severo su tutto il resto: un allowlist di
    # tre nomi scritti a mano e' meglio di un controllo che accetta qualunque
    # cosa. Ci sono su tutti e 109 i record.
    FUORI_CSV = {'materiali_elenco', 'piano_file_elenco', 'query_log'}
    noti = set(FUORI_CSV)
    for nome in ('CAMPI_FRAME', 'CAMPI_CODIFICA', 'CAMPI_DERIVATI',
                 'CAMPI_V1'):
        noti |= set(getattr(consolida, nome, []) or [])
    if len(noti) < 20:
        return [('ERR', 'chiavi_ignote_senza_schema',
                 'lette solo %d colonne da consolida.py: il controllo sui '
                 'nomi dei campi non e\' esercitabile' % len(noti))]
    esiti = []
    for p in sorted(glob.glob(os.path.join('raccolta', '*.json'))):
        try:
            with io.open(p, encoding='utf-8') as fh:
                d = json.load(fh)
        except Exception:
            continue
        ignote = sorted(k for k in d if k not in noti)
        if ignote:
            esiti.append(('ERR', 'chiavi_ignote',
                          '%s: campi che non esistono nello schema di '
                          'consolida.py: %s. Un nome sbagliato non viene '
                          'letto da nessuno script e il dato resta quello '
                          'vecchio.'
                          % (d.get('comune') or os.path.basename(p),
                             ', '.join('`%s`' % k for k in ignote))))
    return esiti


def controlla_atto_muto():
    """Un atto LETTO con `forza = nessuna` deve dichiarare R12.

    E' la coppia di valori che dice: l'atto c'era, lo abbiamo letto, e non
    documenta il processo. E' legittima — R12 esiste per questo — ma e' anche
    indistinguibile, in una tabella, da una semplice dimenticanza di
    valorizzare `forza` dopo aver letto l'atto.

    ⚠️ Il controllo nasce da Savona il 27/10/2026. Il suo
    `soggetti_consultati` contiene tre voci, la terza delle quali dice alla
    lettera che l'atto non elenca consultazioni esterne: la condizione della
    v1.9 per uno zero documentato sembrava soddisfatta, e per qualche minuto
    l'ho trattata come un errore da correggere verso `atto`. E' invece R12
    applicato bene — l'atto nomina soltanto l'iter di approvazione, non la
    redazione — ma il record non lo diceva, e la quota di «zeri documentati da
    un atto» e' la cifra principale dei risultati: una correzione in quella
    direzione fa sempre comodo alla tesi, ed e' per questo che la ragione va
    scritta nel record e non nella testa di chi codifica."""
    import glob
    esiti = []
    for p in sorted(glob.glob(os.path.join('raccolta', '*.json'))):
        try:
            with io.open(p, encoding='utf-8') as fh:
                d = json.load(fh)
        except Exception:
            continue
        if d.get('delibera_stato') != 'letta':
            continue
        if (d.get('coinvolgimento_evidenza_forza') or 'nessuna') != 'nessuna':
            continue
        testo = '%s %s' % (d.get('note') or '', d.get('coinvolgimento_evidenza')
                           or '')
        if 'R12' in testo:
            continue
        esiti.append(('ERR', 'atto_letto_forza_nessuna',
                      '%s: delibera_stato = letta e '
                      'coinvolgimento_evidenza_forza = nessuna, ma ne\' le '
                      'note ne\' coinvolgimento_evidenza citano R12. Se '
                      'l\'atto e\' muto sul processo va detto; altrimenti e\' '
                      'un\'omissione, e uno zero documentato e\' stato '
                      'contato come osservato (o viceversa).'
                      % d.get('comune')))
    return esiti


def controlla_riserva():
    """I comuni della riserva non devono comparire per nome nel codebook.

    E' il controllo che rende la riserva una regola invece di un proposito. Il
    codebook cita il caso d'origine di ogni regola -- ed e' la sua forza -- ma
    ogni nome citato toglie un comune da quelli su cui la chiarezza si puo'
    misurare in cieco: il bacino era 58, poi 38, e l'arbitraggio del 20/10 lo
    porta a 26. Senza una riserva protetta, fra qualche versione la verifica
    piu' importante sullo strumento diventa impossibile proprio perche' lo
    strumento e' migliorato.

    Un comune riservato puo' benissimo essere un caso d'origine: il codebook
    descrive il caso SENZA nominarlo, e il nome vive in log/arbitraggio.md,
    che il prompt del secondo codificatore vieta di leggere.
    """
    if not (os.path.isfile(RISERVA) and os.path.isfile(CODEBOOK_MD)):
        return []
    testo_riserva = io.open(RISERVA, encoding='utf-8').read()
    i = testo_riserva.find('## I ')
    riservati = RE_RISERVATO.findall(testo_riserva[i:] if i >= 0
                                     else testo_riserva)
    if not riservati:
        return [('ERRORE', 'riserva', 'log/riserva_verifica.md non elenca '
                 'nessun comune: la riserva esiste come file e non come dato')]
    cb = io.open(CODEBOOK_MD, encoding='utf-8').read()
    fuori = []
    for cid, nome in riservati:
        confine = (r'(?<![A-Za-zÀ-ÿ])%s(?![A-Za-zÀ-ÿ])'
                   % re.escape(nome))
        if re.search(confine, cb):
            fuori.append(('ERRORE', 'riserva',
                          '`codebook.md` nomina **%s** (%s), che sta nella '
                          'riserva di verifica. Un comune riservato puo '
                          'benissimo essere un caso di origine, ma il '
                          'codebook deve descriverlo SENZA nominarlo: il nome '
                          'va in log/arbitraggio.md, che il secondo '
                          'codificatore non puo leggere. Vedi '
                          'log/riserva_verifica.md'
                          % (nome, cid)))
    return fuori


def main():
    cartella = sys.argv[1] if len(sys.argv) > 1 else 'raccolta'
    percorso = os.path.join(BASE, cartella)
    out = out_per(cartella)

    with io.open(FRAME, encoding='utf-8-sig') as fh:
        frame = list(csv.DictReader(fh, delimiter=';'))
    dpc_assenza = {r['id_comune'] for r in frame
                   if r['dpc_piano_2022'].strip() == 'no'}
    nomi = {r['id_comune']: r['comune'] for r in frame}

    files = sorted(glob.glob(os.path.join(percorso, '*.json')))
    if not files:
        print('Nessun JSON in %s/' % cartella)
        return 0

    tot_err = tot_avv = 0
    righe = ['# Coerenza interna della codifica', '',
             'Generato da `scripts/coerenza.py` su `%s/` (%d comuni).'
             % (cartella, len(files)), '',
             'Copre i controlli che `consolida.py` non fa: i tre campi multi-valore '
             'fuori dal suo dizionario ENUM, e le regole **fra campi** del codebook '
             '(R3, R4, R5, R8, soglia del §2.2, §2.5, §2.6, zero documentato del §3).',
             '']
    dettaglio = []

    for p in files:
        with io.open(p, encoding='utf-8') as fh:
            d = json.load(fh)
        cid = str(d.get('id_comune', '')).zfill(6)
        esiti = controlla(d, dpc_assenza)
        if not esiti:
            continue
        nerr = sum(1 for s, _, _ in esiti if s == 'ERRORE')
        navv = len(esiti) - nerr
        tot_err += nerr
        tot_avv += navv
        dettaglio.append('### %s — %s (%d errori, %d avvisi)'
                         % (cid, nomi.get(cid, d.get('comune', '?')), nerr, navv))
        dettaglio.append('')
        for sev, regola, msg in esiti:
            dettaglio.append('- **[%s]** `%s` — %s' % (sev, regola, msg))
        dettaglio.append('')

    # La riserva e' un vincolo sul CODEBOOK, non sui record: si controlla una
    # volta, non per comune, e solo quando si guarda la codifica vera.
    if cartella == 'raccolta':
        esiti_acq = controlla_acquisizione()
        if esiti_acq:
            dettaglio.append('### Acquisizione: enumerati e non acquisiti')
            dettaglio.append('')
            for sev, regola, msg in esiti_acq:
                if sev == 'ERR':
                    tot_err += 1
                else:
                    tot_avv += 1
                dettaglio.append('- **[%s]** `%s` - %s' % (sev, regola, msg))
            dettaglio.append('')
        # ⚠️ `python -I` implica `-P`, quindi la cartella dello script NON
        # entra in sys.path e l'import va reso esplicito. Senza questa riga
        # l'import falliva e il controllo delle cifre degradava a un avviso:
        # un controllo che non parte e' un controllo che non c'e', e per questo
        # l'esito di un import fallito e' ERR e non AVV.
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        try:
            import cifre_prosa
            esiti_cifre = cifre_prosa.controlla()
        except Exception as e:
            esiti_cifre = [('ERR', 'cifre_prosa_non_eseguito',
                            'scripts/cifre_prosa.py non eseguibile, quindi le '
                            'cifre delle analisi NON sono state verificate: '
                            '%r' % e)]
        if esiti_cifre:
            dettaglio.append('### Cifre scritte a mano nelle analisi')
            dettaglio.append('')
            for sev, regola, msg in esiti_cifre:
                if sev == 'ERR':
                    tot_err += 1
                else:
                    tot_avv += 1
                dettaglio.append('- **[%s]** `%s` - %s' % (sev, regola, msg))
            dettaglio.append('')
        esiti_chiavi = controlla_chiavi_ignote()
        if esiti_chiavi:
            dettaglio.append('### Nomi di campo che non esistono nello schema')
            dettaglio.append('')
            for sev, regola, msg in esiti_chiavi:
                if sev == 'ERR':
                    tot_err += 1
                else:
                    tot_avv += 1
                dettaglio.append('- **[%s]** `%s` - %s'
                                 % (sev, regola, msg))
            dettaglio.append('')
        esiti_muto = controlla_atto_muto()
        if esiti_muto:
            dettaglio.append('### Atti letti che non documentano il processo')
            dettaglio.append('')
            for sev, regola, msg in esiti_muto:
                if sev == 'ERR':
                    tot_err += 1
                else:
                    tot_avv += 1
                dettaglio.append('- **[%s]** `%s` - %s' % (sev, regola, msg))
            dettaglio.append('')
        for sev, regola, msg in controlla_riserva():
            tot_err += 1
            dettaglio.append('### Riserva di verifica')
            dettaglio.append('')
            dettaglio.append('- **[%s]** `%s` — %s' % (sev, regola, msg))
            dettaglio.append('')

    righe.append('**Esito: %d errori e %d avvisi su %d comuni.**'
                 % (tot_err, tot_avv, len(files)))
    righe.append('')
    if not dettaglio:
        righe.append('Nessuna incoerenza rilevata.')
    else:
        righe.append('## Dettaglio')
        righe.append('')
        righe += dettaglio

    if not os.path.isdir(os.path.dirname(out)):
        os.makedirs(os.path.dirname(out))
    io.open(out, 'w', encoding='utf-8').write('\n'.join(righe) + '\n')

    print('%s/: %d errori, %d avvisi su %d comuni'
          % (cartella, tot_err, tot_avv, len(files)))
    print('Scritto: %s' % out)
    return 1 if tot_err else 0


if __name__ == '__main__':
    sys.exit(main())
