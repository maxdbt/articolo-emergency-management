# -*- coding: utf-8 -*-
"""
Stadio 4 - Acquisizione dei documenti.

Legge raccolta/*.json (campi piano_file_elenco e materiali_elenco),
scarica i soli documenti TESTUALI in una cartella di staging locale,
li rinomina secondo la convenzione, calcola l'hash e scrive il manifest.
Le cartografie non vengono scaricate: finiscono in piani/_cartografie.csv.

Convenzione:  <Slug>_<anno>[_<NN>]_<Argomento><estensione del formato ricevuto>

L'estensione non si indovina dall'URL: la decide il contenuto. Un file che
arriva come pagina HTML dove si attendeva un documento non e' il documento, e
finisce in quarantena invece che in piani/ -- ma una pagina di CONTENUTO in
HTML e' un documento legittimo e si conserva (difetti 11, 12, 24).

Lo staging e' FUORI da Google Drive: si sincronizza solo cio' che e' validato.

Uso:
    python -I scripts/scarica.py --dry-run          # mostra cosa farebbe
    python -I scripts/scarica.py                    # scarica in staging
    python -I scripts/scarica.py --comune 058091    # un solo comune
    python -I scripts/scarica.py --pubblica         # staging -> piani/ e materiali/
"""
import csv
import glob
import hashlib
import io
import json
import os
import re
import shutil
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import zipfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RACCOLTA = os.path.join(BASE, 'raccolta')
STAGING = os.path.join(os.environ.get('TEMP', os.path.join(BASE, '_staging')),
                       'em_piani_staging')
PIANI = os.path.join(BASE, 'piani')
MATERIALI = os.path.join(BASE, 'materiali')
QUARANTENA = os.path.join(STAGING, 'quarantena')
MANIFEST = os.path.join(PIANI, '_manifest.csv')
PARZIALE = os.path.join(PIANI, '_manifest_parziale.csv')
CARTOGRAFIE = os.path.join(PIANI, '_cartografie.csv')
LOG = os.path.join(BASE, 'log', 'download.log')

TETTO_COMUNE = 300 * 1024 * 1024      # 300 MB per comune (politica A.5)
# Tetto per singolo file, alzato da 40 a 150 MB il 19/10/2026.
#
# La motivazione dei 40 MB era che oltre quella soglia un PDF non e' un testo
# da analizzare ma una raccolta di tavole, e nasceva da un file di Treviso che
# pesava 321 MB. A 47 MB quella motivazione non regge: la passata completa ha
# mostrato che il tetto escludeva il piano di Ancona (47,5 MB), Bari (57,7),
# Como (47,8), Ragusa (41,3), Reggio di Calabria (64) e Foggia (110) -- e Bari
# e Foggia erano contati fra i comuni "senza URL da cui scaricare".
# ⚠️ Per R11 un piano non acquisito per una nostra soglia non e' un piano non
# pubblicato: la soglia misurava noi e lo attribuiva a loro. 150 MB tiene
# fuori i casi come il file da 321 MB di Treviso, che resta una raccolta di
# tavole, senza escludere un piano di mezzo centinaio di megabyte.
TETTO_FILE = 150 * 1024 * 1024
PAUSA = 1.1                           # secondi tra richieste allo stesso dominio
CONTATTO = 'max.dbt@gmail.com'
UA = ('Ricerca-accademica-piani-emergenza/1.0 '
      '(censimento inclusivita piani di protezione civile; contatto: %s)'
      % CONTATTO)

# titoli che indicano cartografia: non si scaricano, si censiscono
RE_CARTOGRAFIA = re.compile(
    r'(carta|carte|cartograf|tavola|tavole|tav\.|allegato cartograf|'
    r'inquadramento territoriale|shapefile|\bshp\b|ortofoto|planimetri|'
    # aggiunti dopo la prima esecuzione reale: sono prodotti cartografici
    # che il filtro per titolo non riconosceva, e pesavano da soli l'80%
    r"monografi|scenario|scenari\b|aree di attesa|aree d'attesa|"
    r'aree di emergenza|aree emergenza|ammassamento|corografi|'
    r'mappa|mappe|zonizzazion)',
    re.IGNORECASE)


def slugifica(s):
    s = (s or '').replace("'", '-').replace(' ', '-')
    s = ''.join(c for c in unicodedata.normalize('NFKD', s)
                if not unicodedata.combining(c))
    return ''.join(c for c in s if c.isalnum() or c == '-')


def camel(s, maxlen=40):
    s = (s or '').strip()
    s = ''.join(c for c in unicodedata.normalize('NFKD', s)
                if not unicodedata.combining(c))
    parti = re.split(r'[^A-Za-z0-9]+', s)
    out = ''.join(p[:1].upper() + p[1:] for p in parti if p)
    return out[:maxlen] or 'Documento'


# Estensioni che nell'URL annunciano un documento. Servono a una sola cosa:
# se il percorso finisce cosi' e il server risponde con una pagina HTML, quella
# pagina NON e' il documento. E' il test deterministico del guscio.
EST_DOCUMENTO = ('.pdf', '.doc', '.docx', '.odt', '.rtf', '.xls', '.xlsx',
                 '.ods', '.ppt', '.pptx', '.odp')


def estensione_annunciata(url):
    """L'estensione che l'URL dichiara, o '' se non ne dichiara nessuna.
    Non decide il formato del file: quello lo decide il contenuto ricevuto."""
    m = re.search(r'(\.[A-Za-z0-9]{2,5})(?:[?#]|$)', url or '')
    return m.group(1).lower() if m else ''


def dentro_il_contenitore(dati):
    """L'estensione di un OOXML o di un ODF riconosciuta dall'indice dello
    ZIP, o '' se e' un archivio qualunque. Un documento Office moderno E' uno
    ZIP: la differenza sta nei nomi che contiene, non nell'header."""
    try:
        with zipfile.ZipFile(io.BytesIO(dati)) as z:
            nomi = set(z.namelist())
    except (zipfile.BadZipFile, OSError, ValueError, EOFError):
        return ''
    if 'mimetype' in nomi:                     # OpenDocument
        for firma, est in (('opendocument.text', '.odt'),
                           ('opendocument.spreadsheet', '.ods'),
                           ('opendocument.presentation', '.odp')):
            try:
                with zipfile.ZipFile(io.BytesIO(dati)) as z:
                    if firma in z.read('mimetype').decode('ascii', 'replace'):
                        return est
            except (KeyError, zipfile.BadZipFile, OSError):
                break
    if '[Content_Types].xml' not in nomi:
        return ''
    for prefisso, est in (('word/', '.docx'), ('xl/', '.xlsx'),
                          ('ppt/', '.pptx')):
        if any(n.startswith(prefisso) for n in nomi):
            return est
    return ''


def formato_vero(dati, ctype):
    """(estensione, famiglia). Famiglia: 'documento', 'archivio', 'pagina',
    'testo', 'ignoto'.

    Decide dai primi byte, e usa il Content-Type soltanto per disambiguare
    cio' che i byte non distinguono (gli OOXML sono tutti ZIP). Il difetto
    12(a) nasceva dall'avere un default '.pdf': qui non c'e' alcun default,
    e cio' che non si riconosce resta '.bin' con famiglia 'ignoto', quindi
    si vede."""
    c = (ctype or '').lower()
    testa = dati[:8]
    if testa[:4] == b'%PDF':
        return '.pdf', 'documento'
    if testa[:5] == b'{\\rtf':
        return '.rtf', 'documento'
    if testa[:4] == b'\xd0\xcf\x11\xe0':      # contenitore OLE2: doc/xls/ppt
        for firma, est in (('excel', '.xls'), ('powerpoint', '.ppt')):
            if firma in c:
                return est, 'documento'
        return '.doc', 'documento'
    if testa[:2] == b'PK':
        for firma, est in (('wordprocessingml', '.docx'),
                           ('spreadsheetml', '.xlsx'),
                           ('presentationml', '.pptx'),
                           ('opendocument.text', '.odt'),
                           ('opendocument.spreadsheet', '.ods'),
                           ('opendocument.presentation', '.odp')):
            if firma in c:
                return est, 'documento'
        # Il Content-Type non basta: tre allegati di Ragusa sono un .xlsx e
        # due .docx che il server serviva senza dichiararlo, e li avevamo
        # presi per archivi da estrarre. Un OOXML o un ODF E' uno ZIP, ma
        # dice dentro di se' che cos'e': si guarda, invece di fidarsi
        # dell'header.
        est = dentro_il_contenitore(dati)
        if est:
            return est, 'documento'
        return '.zip', 'archivio'             # da estrarre prima dell'analisi
    if dati[4:8] == b'ftyp' or testa[:3] == b'ID3' or testa[:4] == b'RIFF':
        # un audiovisivo non e' un documento testuale, e va detto: a Forli'
        # un MP4 era stato salvato come .pdf (difetto 24)
        return '.mp4' if dati[4:8] == b'ftyp' else '.bin', 'media'
    inizio = dati[:1024].lstrip(b'\xef\xbb\xbf \t\r\n').lower()
    if (inizio.startswith(b'<!doctype html') or inizio.startswith(b'<html')
            or ('text/html' in c and b'<' in inizio)):
        return '.html', 'pagina'
    if inizio.startswith(b'<?xml'):
        return '.xml', 'testo'
    if 'text/plain' in c:
        return '.txt', 'testo'
    return '.bin', 'ignoto'


# --- guscio o contenuto -------------------------------------------------
# Il difetto 12(b) era un perimetro deciso dall'estensione, che escludeva
# documenti veri. Mettere in quarantena tutto cio' che non e' un PDF sarebbe
# lo stesso errore col segno invertito: le schede di autoprotezione di
# infoalert365 ("Assistenza ai disabili", "Disabile cognitivo", "Disabile
# motorio", "Disabile sensoriale") sono HTML perche' il comune le pubblica in
# HTML, e sono esattamente il materiale che la ricerca misura. Il
# discriminante non e' "non e' un PDF": e' "e' il documento, o e' il guscio
# che ne fa le veci".
# Servizi terzi la cui pagina E' l'interfaccia del servizio, non il documento:
# il discriminante e' l'HOST dell'URL, non un marcatore nel corpo. Cercare il
# marcatore nel corpo era sbagliato e il collaudo l'ha dimostrato: metteva in
# quarantena la scheda "Come comportarsi in caso di alluvione" di Rimini --
# 8.063 caratteri di contenuto vero -- soltanto perche' incorpora un video di
# YouTube. Una pagina di contenuto che incorpora un player resta contenuto;
# e' la pagina *del* servizio che non e' il documento.
HOST_VIEWER = {
    'drive.google.com': 'viewer di Google Drive',
    'docs.google.com': 'viewer di Google Docs',
    'drive.usercontent.google.com': 'viewer di Google Drive',
    'www.youtube.com': 'pagina di YouTube',
    'youtube.com': 'pagina di YouTube',
    'youtu.be': 'pagina di YouTube',
    'onedrive.live.com': 'viewer di OneDrive',
    '1drv.ms': 'viewer di OneDrive',
    'www.scribd.com': 'viewer di Scribd',
    'issuu.com': 'viewer di Issuu',
    'www.calameo.com': 'viewer di Calameo',
}

# Soglia di testo visibile sotto la quale una pagina non dice nulla. Non e' un
# giudizio sul contenuto, e' il pavimento. Misurata sui casi noti: i gusci di
# Plone stanno a 1.589-1.753 caratteri (la sola cornice del sito), il viewer
# di Drive a 72-93, e la pagina di contenuto piu' povera del corpus a 4.141.
# A 300 la soglia cattura "la pagina e' vuota" e non "la pagina e' breve" --
# i gusci di Plone li prende la regola deterministica, non questa.
TESTO_MINIMO = 300


def testo_visibile(dati):
    """Il testo che un lettore vedrebbe. Il taglio di uno <script> a meta'
    farebbe contare il codice come testo, e il collaudo ha mostrato che
    questo bastava a far passare per contenuto una pagina di YouTube da 178
    caratteri: percio' si lavora su tutto il corpo e si butta via anche
    l'ultimo blocco non chiuso."""
    s = dati.decode('utf-8', 'replace')
    s = re.sub(r'(?is)<(script|style|noscript|template)\b.*?</\1\s*>', ' ', s)
    s = re.sub(r'(?is)<(script|style|noscript|template)\b.*\Z', ' ', s)
    s = re.sub(r'(?s)<[^>]*\Z', ' ', s)
    s = re.sub(r'(?s)<[^>]+>', ' ', s)
    s = re.sub(r'&[a-zA-Z#0-9]{2,8};', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()


def guscio(dati, url):
    """Il motivo per cui questa pagina non e' il documento, o '' se lo e'
    (o se e' un documento legittimamente pubblicato in HTML).

    Tre regole, in ordine: le prime due si decidono sull'URL e sono
    deterministiche, la terza e' una rete di sicurezza per i gusci che non
    conosciamo ancora."""
    est = estensione_annunciata(url)
    if est in EST_DOCUMENTO:
        # il percorso annuncia un file e il server ha risposto con una pagina:
        # e' un catch-all. Prova inequivocabile, nessuna soglia di mezzo.
        return 'percorso %s servito come pagina HTML' % est
    host = urllib.parse.urlsplit(url).netloc.lower()
    if host in HOST_VIEWER:
        return HOST_VIEWER[host]
    t = testo_visibile(dati[:2 * 1024 * 1024])
    if len(t) < TESTO_MINIMO:
        return 'pagina senza testo (%d caratteri)' % len(t)
    return ''


# Il guscio di Plone/Volto porta con se' il link al file vero, e il nome del
# campo NON va indovinato: e' "file" alla Spezia e "file_principale" a Reggio
# nell'Emilia, dove /@@download/file risponde 404. Si legge dal guscio.
RE_PLONE = re.compile(rb"""["'](?P<u>[^"'<>\s]*?/@@download/[A-Za-z0-9_.-]+)["']""")


def riscatta(dati, url):
    """L'URL di download che il guscio dichiara, o None. E' la ricetta del
    codebook §7 per Plone 6/Volto, applicata leggendo la pagina invece di
    codificare a mano il nome del campo."""
    candidati = []
    for m in RE_PLONE.finditer(dati[:400 * 1024]):
        u = urllib.parse.urljoin(url, m.group('u').decode('utf-8', 'replace'))
        if u not in candidati:
            candidati.append(u)
    if not candidati:
        return None
    # fra piu' candidati si preferisce quello che prolunga il percorso
    # chiesto: gli altri sono i download degli allegati elencati a margine.
    percorso = urllib.parse.urlsplit(url).path
    for u in candidati:
        if urllib.parse.urlsplit(u).path.startswith(percorso):
            return u
    return candidati[0]


# --- conformita' a robots.txt -------------------------------------------
# Questo controllo mancava nella prima versione e lo script ha scaricato 12
# PDF da un comune il cui robots.txt li esclude, e che vieta del tutto i
# crawler di IA. Il codebook prescrive il rispetto di robots.txt: ora lo
# applica anche il codice, non solo le istruzioni agli agenti.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_robots as _rb

_cache_robots = {}


def permesso(url):
    """(consentito, motivo). In dubbio NON si scarica: senza un robots.txt
    leggibile non si afferma la conformita'."""
    host = urllib.parse.urlsplit(url).netloc
    if host not in _cache_robots:
        _cache_robots[host] = _rb.scarica_robots(host)
    testo, nota = _cache_robots[host]
    if testo is None:
        return False, 'robots.txt non verificabile (%s)' % nota
    percorso = urllib.parse.urlsplit(url).path or '/'
    ok, regola = _rb.consentito(_rb.regole(testo), percorso)
    if ok:
        return True, ''
    return False, 'escluso da robots.txt (regola: %s)' % (regola or '/')


def e_cartografia(voce):
    if (voce.get('tipo') or '').lower().startswith('cartograf'):
        return True
    return bool(RE_CARTOGRAFIA.search(voce.get('titolo') or ''))


def normalizza(url):
    """Codifica i caratteri non ASCII: http.client incodifica in ascii e
    un trattino lungo nell'URL faceva morire l'intera esecuzione."""
    p = urllib.parse.urlsplit(url)
    return urllib.parse.urlunsplit((
        p.scheme, p.netloc.encode('idna').decode('ascii') if any(
            ord(c) > 127 for c in p.netloc) else p.netloc,
        urllib.parse.quote(p.path, safe="/%:@&=+$,;~*'()!"),
        urllib.parse.quote(p.query, safe="/?&=%+:@,;~*'()!"),
        p.fragment))


def scarica(url):
    """(dati, content_type), oppure solleva Troppo_grande. Non scrive nulla e
    non decide un nome: il nome lo decide il formato ricevuto, dopo."""
    req = urllib.request.Request(normalizza(url),
                                 headers={'User-Agent': UA, 'From': CONTATTO})
    with urllib.request.urlopen(req, timeout=120) as r:
        ctype = (r.headers.get('Content-Type') or '').lower()
        lung = r.headers.get('Content-Length')
        if lung and int(lung) > TETTO_FILE:
            raise Troppo_grande('%.1f MB' % (int(lung) / 1048576.0))
        dati = r.read(TETTO_FILE + 1)
        if len(dati) > TETTO_FILE:
            raise Troppo_grande('oltre %d MB, troncato e scartato'
                                % (TETTO_FILE // 1048576))
    return dati, ctype


def prendi(url):
    """('ok', dati, ctype) | ('grande', motivo, None) | ('errore', motivo, None).
    Applica sempre la pausa di protocollo, qualunque sia l'esito."""
    try:
        dati, ctype = scarica(url)
    except Troppo_grande as e:
        time.sleep(PAUSA)
        return 'grande', str(e), None
    except (urllib.error.URLError, urllib.error.HTTPError, OSError,
            UnicodeError) as e:
        time.sleep(PAUSA)
        return 'errore', str(e), None
    time.sleep(PAUSA)
    return 'ok', dati, ctype


class Troppo_grande(Exception):
    pass


def pdf_tipo(blob):
    """PDF con testo estraibile o scansione. Euristica senza dipendenze: cerca
    gli operatori di testo nei flussi non compressi e il font embedded.

    Prende i byte e non un percorso, perche' ora il nome del file si decide
    dopo aver riconosciuto il formato, e qui il file non e' ancora scritto."""
    blob = blob[:3 * 1024 * 1024]
    if not blob.startswith(b'%PDF'):
        return 'non_pdf'
    ha_font = b'/Font' in blob
    ha_testo = b'/Tj' in blob or b'BT' in blob
    solo_immagini = blob.count(b'/Image') > 0 and not ha_font
    if solo_immagini:
        return 'pdf_scansione'
    if ha_font and ha_testo:
        return 'pdf_testo'
    return 'pdf_incerto'


def main():
    dry = '--dry-run' in sys.argv
    solo = None
    if '--comune' in sys.argv:
        # piu' id separati da virgola: una ricetta si collauda su tutti i
        # comuni che la usano, non su uno alla volta
        solo = set(x.strip().zfill(6) for x in
                   sys.argv[sys.argv.index('--comune') + 1].split(',')
                   if x.strip())

    if '--pubblica' in sys.argv:
        pubblica()
        return

    if '--integra' in sys.argv:
        integra()
        return

    for d in (STAGING, PIANI, MATERIALI, os.path.dirname(LOG)):
        if not os.path.isdir(d):
            os.makedirs(d)

    manifest, carto, log = [], [], []
    visti = {}        # (comune, genere) -> {sha256: nome}
    usati = set()     # percorsi gia' assegnati: due documenti
                      # diversi non condividono un nome
    impronte = {}     # host -> [(bytes, nome)], per la diagnosi
                      # dei gusci di dimensione quasi identica
    for p in sorted(glob.glob(os.path.join(RACCOLTA, '*.json'))):
        with io.open(p, encoding='utf-8') as fh:
            d = json.load(fh)
        cid = str(d.get('id_comune', '')).zfill(6)
        if solo and cid not in solo:
            continue
        comune = d.get('comune') or cid
        sl = slugifica(comune)
        anno = str(d.get('piano_anno') or 's.d.').strip() or 's.d.'

        gruppi = [('piano', d.get('piano_file_elenco') or [], PIANI),
                  ('materiale', d.get('materiali_elenco') or [], MATERIALI)]

        testuali = []
        for genere, voci, _ in gruppi:
            for v in voci:
                if not isinstance(v, dict) or not (v.get('url') or '').strip():
                    continue
                if genere == 'piano' and e_cartografia(v):
                    carto.append({'id_comune': cid, 'comune': comune,
                                  'titolo': v.get('titolo', ''), 'url': v['url']})
                else:
                    testuali.append((genere, v))

        multi = sum(1 for g, _ in testuali if g == 'piano') > 1
        tot_comune = 0
        n = 0
        for genere, v in testuali:
            if genere == 'piano':
                n += 1
            sub = os.path.join(STAGING, 'piani' if genere == 'piano'
                               else 'materiali', sl)
            nn = ('_%02d' % n) if (genere == 'piano' and multi) else ''
            # il nome NON porta ancora un'estensione: la mette il formato
            # realmente ricevuto. E' la cura del difetto 12(a).
            base = '%s_%s%s_%s' % (sl, anno, nn, camel(v.get('titolo')))

            if dry:
                print('  [DRY] %s.<formato ricevuto>  <-  %s' % (os.path.join(
                    'piani' if genere == 'piano' else 'materiali', sl, base),
                    v['url']))
                continue

            if tot_comune >= TETTO_COMUNE:
                log.append('%s %s: tetto 300 MB raggiunto, saltato %s'
                           % (cid, comune, base))
                continue
            ok, motivo = permesso(v['url'])
            if not ok:
                log.append('%s %s: NON SCARICATO, %s -> %s'
                           % (cid, comune, motivo, v['url']))
                carto.append({'id_comune': cid, 'comune': comune,
                              'titolo': '[%s] %s' % (motivo, v.get('titolo', '')),
                              'url': v['url']})
                continue

            esito, dati, ctype = prendi(v['url'])
            if esito == 'grande':
                # non e' un errore: e' la politica. Si censisce senza scaricare.
                carto.append({'id_comune': cid, 'comune': comune,
                              'titolo': '[oltre il tetto: %s] %s' % (
                                  dati, v.get('titolo', '')),
                              'url': v['url']})
                log.append('%s %s: oltre il tetto per file (%s), censito: %s'
                           % (cid, comune, dati, base))
                continue
            if esito == 'errore':
                log.append('%s %s: ERRORE %s -> %s' % (cid, comune, v['url'], dati))
                continue

            url_usato, ricetta = v['url'], ''
            ext, famiglia = formato_vero(dati, ctype)
            motivo_guscio = guscio(dati, url_usato) if famiglia == 'pagina' else ''

            # Riscatto: il guscio di Plone dichiara il link al file vero.
            # Un solo tentativo, e il suo URL passa per robots.txt come
            # qualunque altro -- il riscatto non e' una scorciatoia al
            # protocollo.
            if motivo_guscio:
                alt = riscatta(dati, url_usato)
                if alt and alt != url_usato:
                    ok2, m2 = permesso(alt)
                    if not ok2:
                        log.append('%s %s: riscatto escluso da robots.txt (%s)'
                                   ' -> %s' % (cid, comune, m2, alt))
                    else:
                        e2, d2, c2 = prendi(alt)
                        if e2 != 'ok':
                            log.append('%s %s: riscatto fallito su %s -> %s'
                                       % (cid, comune, alt, d2))
                        else:
                            x2, f2 = formato_vero(d2, c2)
                            g2 = guscio(d2, alt) if f2 == 'pagina' else ''
                            if g2:
                                motivo_guscio = g2
                            else:
                                dati, ctype, url_usato = d2, c2, alt
                                ext, famiglia, motivo_guscio = x2, f2, ''
                                ricetta = 'plone_@@download'
                                log.append('%s %s: riscattato con la ricetta '
                                           'Plone: %s' % (cid, comune, alt))

            tot_comune += len(dati)
            sha = hashlib.sha256(dati).hexdigest()
            impronte.setdefault(urllib.parse.urlsplit(url_usato).netloc,
                                []).append((len(dati), base))

            # Deduplica ESPLICITA. Il RUNBOOK la dava per esistente e non
            # c'era: a Rimini cinque gusci identici erano stati pubblicati
            # tutti e cinque. Ora un doppione si registra e non si pubblica.
            chiave = (cid, genere)
            if sha in visti.setdefault(chiave, {}):
                nome = base + ext
                stato = 'duplicato di %s' % visti[chiave][sha]
                percorso_rel = ''
                print('  == %8.1f KB  %s  [%s]'
                      % (len(dati) / 1024.0, nome, stato))
            else:
                if motivo_guscio:
                    stato = 'quarantena: %s' % motivo_guscio
                    cartella = os.path.join(QUARANTENA, 'piani'
                                            if genere == 'piano'
                                            else 'materiali', sl)
                elif famiglia in ('media', 'ignoto'):
                    stato = ('quarantena: contenuto audiovisivo'
                             if famiglia == 'media'
                             else 'quarantena: formato non riconosciuto')
                    cartella = os.path.join(QUARANTENA, 'piani'
                                            if genere == 'piano'
                                            else 'materiali', sl)
                else:
                    stato = 'pubblicato'
                    cartella = sub
                visti[chiave][sha] = base + ext
                if not os.path.isdir(cartella):
                    os.makedirs(cartella)
                # ⚠️ Due documenti diversi non possono finire sullo stesso
                # nome. Il contatore _NN si applicava ai soli piani, e
                # `camel()` tronca il titolo a 40 caratteri: i SEI opuscoli
                # "Norme di comportamento del cittadino in caso di..." di
                # Lecco collassavano su un unico file e si sovrascrivevano,
                # lasciandone uno. Cinque documenti perduti in silenzio, e
                # c'erano anche nella passata del 18/10.
                nome = base + ext
                dest = os.path.join(cartella, nome)
                k = 2
                while dest in usati:
                    nome = '%s_%02d%s' % (base, k, ext)
                    dest = os.path.join(cartella, nome)
                    k += 1
                usati.add(dest)
                with open(dest, 'wb') as fh:
                    fh.write(dati)
                percorso_rel = os.path.relpath(dest, STAGING).replace('\\', '/')
                print('  %-2s %8.1f KB  %s%s'
                      % ('OK' if stato == 'pubblicato' else '!!',
                         len(dati) / 1024.0, nome,
                         '' if stato == 'pubblicato' else '  [%s]' % stato))

            if ext == '.zip':
                log.append('%s %s: archivio ZIP, da estrarre prima '
                           'dell\'analisi: %s' % (cid, comune, base + ext))

            manifest.append({
                'id_comune': cid, 'comune': comune, 'genere': genere,
                'file': percorso_rel,
                'titolo': v.get('titolo', ''), 'url': v['url'],
                'url_scaricato': url_usato, 'ricetta': ricetta,
                'bytes': len(dati), 'sha256': sha,
                'formato': pdf_tipo(dati) if ext == '.pdf' else famiglia,
                'estensione': ext, 'esito': stato,
                'data_download': time.strftime('%Y-%m-%d'),
            })

    if dry:
        print('\nDry run: nessun file scaricato.')
        return

    # ⚠️ Una passata su un solo comune NON riscrive il manifest generale.
    # Prima lo faceva, e con --comune lo riduceva alle righe di quel comune
    # cancellando le altre senza dire niente: e' la forma di difetto della
    # voce 23 -- non un errore, un impoverimento silenzioso. Il manifest
    # generale e' il prodotto di una passata completa, e solo di quella.
    campi = ['id_comune', 'comune', 'genere', 'file', 'titolo', 'url',
             'url_scaricato', 'ricetta', 'bytes', 'sha256', 'formato',
             'estensione', 'esito', 'data_download']
    if solo:
        scrivi_csv(PARZIALE, manifest, campi)
        scrivi_csv(os.path.join(PIANI, '_cartografie_parziale.csv'), carto,
                   ['id_comune', 'comune', 'titolo', 'url'])
        print('\nPassata su un solo comune: scritto %s.' % os.path.basename(PARZIALE))
        print('%s NON e\' stato toccato: lo riscrive solo una passata completa.'
              % os.path.basename(MANIFEST))
    else:
        scrivi_csv(MANIFEST, manifest, campi)
        scrivi_csv(CARTOGRAFIE, carto, ['id_comune', 'comune', 'titolo', 'url'])

    # Diagnosi dei gusci che nessuna regola ha preso. La firma del difetto 11
    # era questa e nessuno la cercava: i 17 file della Spezia pesavano tutti
    # fra 411.310 e 411.450 byte, cioe' la stessa pagina con nomi diversi.
    # Non produce quarantena -- sarebbe un giudizio su una coincidenza -- ma
    # non puo' piu' passare in silenzio.
    sospetti = []
    for host, voci in sorted(impronte.items()):
        if len(voci) < 3:
            continue
        for i in range(len(voci)):
            vicini = [v for v in voci
                      if abs(v[0] - voci[i][0]) <= max(1, voci[i][0] // 200)]
            if len(vicini) >= 3:
                sospetti.append((host, len(vicini), min(v[0] for v in vicini),
                                 max(v[0] for v in vicini)))
                break
    for host, quanti, lo, hi in sospetti:
        log.append('SOSPETTO GUSCIO: %s, %d file fra %d e %d byte (scarto '
                   'sotto lo 0,5%%): verificare che non sia la stessa pagina '
                   'con nomi diversi' % (host, quanti, lo, hi))

    with io.open(LOG, 'a', encoding='utf-8') as fh:
        for r in log:
            fh.write(r + '\n')

    pubbl = sum(1 for r in manifest if r['esito'] == 'pubblicato')
    quar = sum(1 for r in manifest if r['esito'].startswith('quarantena'))
    dupl = sum(1 for r in manifest if r['esito'].startswith('duplicato'))
    risc = sum(1 for r in manifest if r['ricetta'])
    print('\n%d URL trattati: %d in staging, %d in quarantena, %d duplicati'
          % (len(manifest), pubbl, quar, dupl))
    print('%d recuperati con una ricetta di piattaforma' % risc)
    print('%d cartografie censite e non scaricate' % len(carto))
    print('%d anomalie in log/download.log' % len(log))
    if sospetti:
        print('%d host con file di dimensione quasi identica: '
              'cerca SOSPETTO GUSCIO nel log' % len(sospetti))
    print('\nControlla lo staging, poi: python -I scripts/scarica.py --pubblica')


def scrivi_csv(path, righe, campi):
    if not os.path.isdir(os.path.dirname(path)):
        os.makedirs(os.path.dirname(path))
    with io.open(path, 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.DictWriter(fh, fieldnames=campi, delimiter=';', lineterminator='\n', extrasaction='ignore')
        w.writeheader()
        w.writerows(righe)


def integra():
    """Porta le righe di `_manifest_parziale.csv` nel manifest generale,
    sostituendo quelle dei comuni che la passata parziale ha ri-trattato.

    Esiste perche' l'alternativa era peggiore in due modi opposti: lasciare
    che `--comune` riscrivesse il manifest generale (e cancellasse gli altri
    108 comuni in silenzio), o rifare una passata completa su 87 host per
    correggere i file di un comune solo. Qui la sostituzione e' esplicita,
    circoscritta ai comuni della passata parziale, e dichiara i conteggi
    prima e dopo: un merge che non si puo' verificare non vale piu' di una
    sovrascrittura."""
    if not os.path.isfile(PARZIALE):
        print('Nessun %s da integrare.' % os.path.basename(PARZIALE))
        return
    if not os.path.isfile(MANIFEST):
        print('Nessun manifest generale: una passata completa lo crea.')
        return
    with io.open(PARZIALE, encoding='utf-8-sig') as fh:
        nuove = list(csv.DictReader(fh, delimiter=';'))
    with io.open(MANIFEST, encoding='utf-8-sig') as fh:
        lettore = csv.DictReader(fh, delimiter=';')
        campi = list(lettore.fieldnames or [])
        vecchie = list(lettore)
    if set(campi) != set(nuove[0].keys() if nuove else campi):
        print('Le colonne dei due manifest non coincidono: il generale '
              'precede la correzione dello scarico. Rifai una passata '
              'completa invece di integrare.')
        return
    comuni = sorted(set(r['id_comune'] for r in nuove))
    tenute = [r for r in vecchie if r['id_comune'] not in set(comuni)]
    unite = sorted(tenute + nuove, key=lambda r: (r['id_comune'], r['file']))
    print('Comuni ri-trattati: %s' % ', '.join(
        sorted(set(r['comune'] for r in nuove))))
    print('Manifest generale: %d righe -> %d (%d sostituite da %d nuove)'
          % (len(vecchie), len(unite), len(vecchie) - len(tenute), len(nuove)))
    scrivi_csv(MANIFEST, unite, campi)
    print('Scritto %s.' % os.path.basename(MANIFEST))

    # ⚠️ Il censimento delle cartografie va integrato insieme al manifest.
    # Finche' non lo faceva, una passata su un comune lasciava le sue
    # cartografie nel file parziale e il censimento generale restava quello
    # vecchio: le 13 tavole di un comune ri-trattato sparivano dal conto
    # senza che nessuno se ne accorgesse, perche' nessuno guarda un file che
    # si chiama "parziale".
    cart_parz = os.path.join(PIANI, '_cartografie_parziale.csv')
    if os.path.isfile(cart_parz) and os.path.isfile(CARTOGRAFIE):
        with io.open(cart_parz, encoding='utf-8-sig') as fh:
            nuove_c = list(csv.DictReader(fh, delimiter=';'))
        with io.open(CARTOGRAFIE, encoding='utf-8-sig') as fh:
            lettore = csv.DictReader(fh, delimiter=';')
            campi_c = list(lettore.fieldnames or [])
            vecchie_c = list(lettore)
        tenute_c = [r for r in vecchie_c if r['id_comune'] not in set(comuni)]
        unite_c = sorted(tenute_c + nuove_c,
                         key=lambda r: (r['id_comune'], r.get('titolo', '')))
        print('Cartografie censite: %d righe -> %d (%d sostituite da %d)'
              % (len(vecchie_c), len(unite_c),
                 len(vecchie_c) - len(tenute_c), len(nuove_c)))
        scrivi_csv(CARTOGRAFIE, unite_c, campi_c)


def pubblica():
    """Sposta lo staging validato nella cartella di lavoro sincronizzata.

    La quarantena vive in STAGING/quarantena/ e non viene toccata: non e' una
    dimenticanza, e' il difetto (c). Un file che non e' il documento non va in
    piani/ accanto ai documenti veri, perche' a valle nessuno rilegge la
    colonna del manifest che lo dichiarava -- e' la lezione della voce 11."""
    # ⚠️ Si pubblica SOLO cio' di cui il manifest di questa passata risponde.
    # Prima si pubblicava tutto cio' che si trovava nello staging, e lo
    # staging sopravvive alle passate: una copia con --pubblica ha ricopiato
    # 595 file di una passata precedente quando quella corrente ne aveva
    # trattati 42. E' il meccanismo con cui i 131 gusci della voce 11 sono
    # arrivati in piani/. Ora la pubblicazione e' legata al registro:
    # nessuna riga, nessuna pubblicazione.
    # Fra manifest generale e parziale vince il piu' RECENTE, e lo si dice.
    # Dare la precedenza al parziale era sbagliato: dopo una passata completa
    # il parziale resta sul disco, e la pubblicazione si e' limitata ai 42
    # file di tre comuni mentre la passata ne aveva validati 564. Un criterio
    # di precedenza fisso non sa quale passata e' l'ultima; la data lo sa.
    candidati = [p for p in (MANIFEST, PARZIALE) if os.path.isfile(p)]
    ammessi = {}
    if candidati:
        percorso = max(candidati, key=os.path.getmtime)
        print('Manifest di riferimento: %s (%s)'
              % (os.path.basename(percorso),
                 time.strftime('%Y-%m-%d %H:%M',
                               time.localtime(os.path.getmtime(percorso)))))
        with io.open(percorso, encoding='utf-8-sig') as fh:
            for r in csv.DictReader(fh, delimiter=';'):
                if r.get('esito') == 'pubblicato' and r.get('file'):
                    ammessi[r['file']] = percorso
    if not ammessi:
        print('Nessun manifest con la colonna "esito" da cui attingere.')
        print('Rilancia lo scarico: solo una passata del codice corrente '
              'sa distinguere un documento da un guscio.')
        return
    n, mancanti = 0, 0
    for genere, dest_base in (('piani', PIANI), ('materiali', MATERIALI)):
        src_base = os.path.join(STAGING, genere)
        if not os.path.isdir(src_base):
            continue
        for radice, _, file in os.walk(src_base):
            for f in file:
                src = os.path.join(radice, f)
                rel = os.path.relpath(src, src_base)
                chiave = os.path.join(genere, rel).replace('\\', '/')
                if chiave not in ammessi:
                    mancanti += 1
                    continue
                dst = os.path.join(dest_base, rel)
                if not os.path.isdir(os.path.dirname(dst)):
                    os.makedirs(os.path.dirname(dst))
                shutil.copy2(src, dst)
                n += 1
    if mancanti:
        print('%d file nello staging non sono nel manifest di questa '
              'passata: NON pubblicati (residuo di una passata precedente).'
              % mancanti)
    q = 0
    for radice, _, file in os.walk(QUARANTENA):
        q += len(file)
    print('%d file pubblicati in piani/ e materiali/' % n)
    if q:
        print('%d file in quarantena, NON pubblicati: %s' % (q, QUARANTENA))
        print('Sono gusci, viewer o formati non riconosciuti. La colonna '
              '"esito" del manifest dice per ciascuno il perche\'.')


if __name__ == '__main__':
    main()
