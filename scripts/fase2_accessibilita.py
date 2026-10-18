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

Produce:
    fase2/accessibilita.csv   una riga per file: §5.5 piu' le metriche di base
    fase2/termini.csv         una riga per (file, termine): occorrenze e pagine
    fase2/_sonda.md           la lettura dei due file, in prosa
"""
import csv
import glob
import io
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
    'disabilita': [r'disabil\w*', r'portator\w+ di handicap', r'invalid\w*',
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
    'altri_gruppi': [r'anzian\w*', r'minor\w+ (?:di eta|non accompagnat\w+)',
                     r'stranier\w*'],
    'procedure': [r'evacuazion\w* preventiv\w*', r'rete di prossimit\w*',
                  r'continuit\w* terapeutic\w*', r'\bSVEI\b'],
}

RE_TERMINI = {g: [re.compile(p, re.IGNORECASE) for p in ps]
              for g, ps in TERMINI.items()}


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
         'errore': ''}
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
        if m['pagine']:
            cpp = m['caratteri'] / float(m['pagine'])
            m['caratteri_per_pagina'] = int(cpp)
            # Soglie grossolane ma dichiarate: sotto 100 caratteri a pagina un
            # documento testuale e' quasi certamente una scansione.
            m['testo_estraibile'] = ('no_scansione' if cpp < 100 else
                                     'parziale' if cpp < 500 else 'si')
    except Exception as e:
        m['errore'] = '%s: %s' % (type(e).__name__, str(e)[:120])
    if avvisi is not None:
        m['avvisi_font'] = avvisi.font
    return m, pagine


def conta_termini(pagine):
    """[(gruppo, termine, occorrenze, pagine_distinte, prime_pagine)]

    Conta PER SINGOLO TERMINE, non per gruppo. La prima versione aggregava, e
    l'aggregato nascondeva il problema: `vulnerabil*` stava nel gruppo
    `fragilita` insieme a `fragil*` e `non autosufficien*`, ma in un piano di
    protezione civile «vulnerabilita» e quasi sempre una proprieta' SISMICA
    DEGLI EDIFICI, non una condizione sociale. Il codebook lo aveva gia'
    documentato (§7, caso Ancona: «`vulnerabilita` e una proprieta' strutturale
    degli edifici») e la lista dei termini ci e' cascata lo stesso.
    Separando i termini il carico di lettura diventa misurabile invece che
    stimato, e si puo' decidere quali termini valga la pena leggere.
    """
    out = []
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
    return out


def scrivi(path, righe, campi):
    with io.open(path, 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.DictWriter(fh, fieldnames=campi, delimiter=';',
                           lineterminator='\n', extrasaction='ignore')
        w.writeheader()
        w.writerows(righe)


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
    INDICI = ('_manifest.csv', '_cartografie.csv', '_index.csv',
              '_stato.csv', '_sonda.md')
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

    pdf = sorted(f for f in glob.glob(os.path.join(cartella, '*', '*'))
                 if os.path.isfile(f) and os.path.basename(f) not in INDICI)
    if limite:
        pdf = pdf[:limite]
    print('%d PDF da analizzare in %s\n' % (len(pdf), cartella))

    acc, term = [], []
    for i, p in enumerate(pdf, 1):
        m, pagine = analizza(p, avvisi)
        rif = per_file.get(m['file'], {})
        m['id_comune'] = rif.get('id_comune', '')
        m['comune'] = rif.get('comune') or os.path.basename(os.path.dirname(p))
        acc.append(m)
        for gruppo, termine, occ, npag, prime in conta_termini(pagine):
            term.append({'id_comune': m['id_comune'], 'comune': m['comune'],
                         'file': m['file'], 'gruppo': gruppo,
                         'termine': termine, 'occorrenze': occ,
                         'pagine_distinte': npag, 'pagine': prime})
        print('  %3d/%d  %-40s %5s pp  %-12s %s'
              % (i, len(pdf), m['comune'][:40], m['pagine'],
                 m['testo_estraibile'], m['errore']))

    scrivi(out_per('accessibilita.csv'), acc,
           ['id_comune', 'comune', 'file', 'pagine', 'peso_mb', 'pdf_taggato',
            'lingua_dichiarata', 'titolo_metadato', 'testo_estraibile',
            'caratteri', 'caratteri_per_pagina', 'avvisi_font', 'formato',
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
    tot_pag = sum(t['pagine_distinte'] for t in term)
    L += ['', '**Totale pagine da leggere: %d.** E questa, non il numero di'
          ' piani, la misura del lavoro che resta.' % tot_pag, '']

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

    print('\nScritti in %s: accessibilita.csv, termini.csv, _sonda.md' % OUT)
    print('Pagine da leggere per la codifica di contenuto: %d' % tot_pag)


if __name__ == '__main__':
    main()
