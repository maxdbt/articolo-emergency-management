# -*- coding: utf-8 -*-
"""
Triage dei materiali comunicativi — NON decide, smista.

`materiali_comunicativi` ha fallito la verifica di affidabilita' due volte
(0,750 nella tornata interim, 0,667 con AC1 0,533 in quella cieca), e i
disaccordi non cadono sulla soglia ma su che cosa sia un **prodotto del
comune**. Questo strumento raccoglie le prove che servono a deciderlo, e le
mette in quattro gruppi.

⚠️ **E' un triage, non un classificatore, e la differenza e' il punto.** Il
classificatore precedente cercava i nomi di altre istituzioni nel testo e
chiamava «ospitato» tutto cio' che li conteneva: sbagliava 3 casi su 3
verificati a mano, perche' un opuscolo che cita lo stato di emergenza
nazionale non e' per cio' stesso pubblicato dalla Presidenza del Consiglio.
E' stato scartato senza applicarlo. Qui un gruppo si chiama **da leggere**
proprio perche' lo strumento non deve decidere quando le prove non bastano.

Due segnali, in ordine di forza:

1. **il colophon** — una dichiarazione di edizione («Pubblicazione realizzata
   da…», «a cura di…», «©», «edito da…») e chi nomina. E' dirimente in
   entrambe le direzioni, e ⚠️ **esiste su 6 file su 142**: decide poco, ma
   dove c'e' decide;
2. **la specificita' territoriale** — l'artefatto nomina il proprio comune. E'
   il criterio che il §2.5 enuncia da sempre, ed e' l'unico applicabile alla
   maggioranza del corpus.

⚠️ **L'assenza del nome del comune NON e' prova di materiale generico.** Nel
corpus un comune ha sei opuscoli che non lo nominano mai e rimandano al «Piano
di Protezione Civile Comunale» — che e' pero' la formula con cui anche un
opuscolo nazionale rimanda al piano del lettore. Il rimando si stampa come
indizio e **non decide**: il caso va in lettura.

Uso:
    python -I scripts/materiali_triage.py
    python -I scripts/materiali_triage.py --collaudo   # solo i casi di prova
"""
import collections
import csv
import glob
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase2_accessibilita as f2
import scarica as sc

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RACCOLTA = os.path.join(BASE, 'raccolta')
MATERIALI = os.path.join(BASE, 'materiali')

# Le dichiarazioni di edizione che il corpus contiene davvero: ricavate
# cercandole, non immaginandole.
RE_COLOPHON = re.compile(
    r'(?:pubblicazione\s+realizzat\w+|realizzat\w+\s+(?:da|a\s+cura)'
    r'|a\s+cura\s+di|edit\w+\s+da|edizione\s+a\s+cura|stampa\s+a\s+cura'
    r'|testi\s+a\s+cura|progetto\s+editoriale|©|copyright)'
    r'([^.\n]{0,130})', re.IGNORECASE)

# Chi il colophon puo' nominare al posto del comune.
ALTRE_ISTITUZIONI = (
    ('dipartimento della protezione civile', 'DPC nazionale'),
    ('presidenza del consiglio', 'Presidenza del Consiglio'),
    ('regione', 'Regione'),
    ('provincia', 'Provincia'),
    ('prefettura', 'Prefettura'),
    ('ministero', 'Ministero'),
    ('agenzia', 'Agenzia'),
    ('anci', 'ANCI'),
)

# Rimando al piano del lettore: indizio, mai verdetto (v. docstring).
RE_PROPRIO_PIANO = re.compile(
    r'piano\s+(?:comunale\s+)?di\s+protezione\s+civile(?:\s+comunale)?'
    r'|piano\s+di\s+emergenza\s+comunale|il\s+tuo\s+comune', re.IGNORECASE)

TESTA = 9000      # dove stanno copertina, impressum e colophon


def slug(nome):
    return re.sub(r'[^A-Za-z0-9]+', '-', nome).strip('-')


def varianti(nome):
    """I modi in cui un comune nomina se stesso, oltre a come lo chiama il
    frame: «Reggio nell'Emilia» si firma «Reggio Emilia», «Reggio di
    Calabria» si firma «Reggio Calabria»."""
    fuori = [nome]
    corto = re.sub(r"\s+(?:nell'|nella\s+|nel\s+|di\s+|del\s+|della\s+"
                   r"|sul\s+|sulla\s+|in\s+)", ' ', nome).strip()
    if corto != nome:
        fuori.append(corto)
    pezzi = nome.split()
    if len(pezzi) > 1 and len(pezzi[0]) > 4:
        fuori.append(pezzi[0])
    return fuori


def testo(percorso):
    """Il testo del documento, da dove si riesce a prenderlo.

    ⚠️ La cache della Fase 2 non restituisce le pagine dei file marcati
    `html_povero` — sotto i 3.000 caratteri — perche' per l'ANALISI DI
    CONTENUTO quel testo non basta. Per il triage pero' basta eccome: a
    stabilire se un opuscolo nomina il proprio comune servono poche righe,
    non tremila caratteri. Senza questo ripiego diciassette record finivano
    in «non valutabile» per una soglia che riguarda un'altra domanda."""
    pronto = f2.leggi_cache(percorso)
    if pronto and pronto[1]:
        return ' '.join(pronto[1])[:TESTA]
    try:
        _, pagine = f2.analizza(percorso)
        if pagine:
            return ' '.join(pagine)[:TESTA]
    except Exception:
        pass
    try:
        with io.open(percorso, 'rb') as fh:
            grezzo = fh.read(2 * 1024 * 1024)
    except OSError:
        return ''
    if grezzo[:4] == b'%PDF' or grezzo[:2] == b'PK':
        return ''
    return sc.testo_visibile(grezzo)[:TESTA]


def colophon(testo_file, comune):
    """(chi, frase) se l'artefatto dichiara un editore, altrimenti (None, '')."""
    for m in RE_COLOPHON.finditer(testo_file):
        coda = re.sub(r'\s+', ' ', m.group(1)).strip()
        if not coda:
            continue
        basso = coda.lower()
        if re.search(r'comune\s+di\s+%s|citt[aà]\s+di\s+%s'
                     % (re.escape(comune.lower()), re.escape(comune.lower())),
                     basso):
            return 'comune', coda[:110]
        for ago, nome in ALTRE_ISTITUZIONI:
            if ago in basso:
                return nome, coda[:110]
    return None, ''


def esamina(d):
    comune = d['comune']
    cartella = os.path.join(MATERIALI, slug(comune))
    file = []
    if os.path.isdir(cartella):
        file = [x for x in sorted(glob.glob(os.path.join(cartella, '*')))
                if os.path.isfile(x) and not x.endswith('.ocr.txt')]
    if not file:
        return 'non valutabile', 'nessun file su disco', ''

    letti = 0
    territoriali = 0
    rimandi = 0
    chi_colophon = collections.Counter()
    prova_colophon = ''
    # ⚠️ Il nome di `frame.csv` non e' sempre quello con cui il comune nomina
    # se stesso: i documenti dicono «Reggio Emilia» dove il frame dice «Reggio
    # nell'Emilia», e il test falliva sul nome proprio del soggetto che doveva
    # riconoscere, mandando in «da leggere» cinque opuscoli che lo nominano.
    rc = re.compile('|'.join(
        r'comune\s+di\s+%s|citt[aà]\s+di\s+%s|\b%s\b'
        % (re.escape(v), re.escape(v), re.escape(v))
        for v in varianti(comune)), re.IGNORECASE)
    for x in file:
        t = testo(x)
        if not t:
            continue
        letti += 1
        if rc.search(t):
            territoriali += 1
        if RE_PROPRIO_PIANO.search(t):
            rimandi += 1
        chi, frase = colophon(t, comune)
        if chi:
            chi_colophon[chi] += 1
            if not prova_colophon:
                prova_colophon = '%s: «%s»' % (chi, frase)

    if not letti:
        return ('non valutabile',
                'nessun testo estratto da %d file (scansioni o pagine)' % len(file),
                '')

    # ⚠️ Quanti file si sono potuti LEGGERE, non solo quanti ne parlano: il
    # collaudo ha mostrato un caso deciso su 1 file leggibile su 2, con la
    # nota che scriveva «1/1» e nascondeva l'altro. Decidere su meta' del
    # materiale e' una decisione piu' debole, e deve vedersi.
    nota = ('%d/%d file nominano il comune (%d file su %d leggibili)'
            % (territoriali, letti, letti, len(file)))
    if rimandi:
        nota += '; %d rimandano a un piano comunale (indizio, non decide)' % rimandi

    # 1. il colophon e' dirimente in entrambe le direzioni
    if chi_colophon:
        altri = [k for k in chi_colophon if k != 'comune']
        if 'comune' in chi_colophon and not altri:
            return 'deciso: comunale', 'colophon del comune. ' + nota, prova_colophon
        if altri and 'comune' not in chi_colophon:
            return 'deciso: ospitato', 'colophon di terzi. ' + nota, prova_colophon
        return ('da leggere', 'colophon contraddittorio (%s). %s'
                % (', '.join(sorted(chi_colophon)), nota), prova_colophon)

    # 2. altrimenti la specificita' territoriale, ma solo se e' netta E se si
    # e' potuta leggere la maggioranza del materiale: un verdetto su una
    # minoranza dei file non e' un verdetto sul materiale del comune.
    if territoriali == letti and letti * 2 >= len(file):
        return 'deciso: comunale', nota, ''
    if territoriali == letti:
        return ('da leggere',
                'tutti i file leggibili nominano il comune, ma se ne sono '
                'letti solo %d su %d: ' % (letti, len(file)) + nota, '')
    return 'da leggere', nota, ''


def main():
    solo_collaudo = '--collaudo' in sys.argv
    # ⚠️ L'attesa su Mantova era «da leggere» e il collaudo l'ha smentita: il
    # suo unico file leggibile nomina il comune. L'attesa l'avevo scritta a
    # memoria invece che dalla prova -- lo stesso errore, in piccolo, che il
    # 23/10 mi aveva fatto mettere nel codebook un esempio di seconda mano.
    # Corretta DOPO aver letto la prova, non per far passare il collaudo.
    ATTESI = {'Brescia': 'deciso: comunale', 'Lecco': 'da leggere',
              'Napoli': 'deciso: comunale', 'Mantova': 'deciso: comunale'}

    gruppi = collections.OrderedDict(
        (k, []) for k in ('deciso: comunale', 'deciso: ospitato',
                          'da leggere', 'non valutabile'))
    for p in sorted(glob.glob(os.path.join(RACCOLTA, '*.json'))):
        with io.open(p, encoding='utf-8') as fh:
            d = json.load(fh)
        if d.get('materiali_comunicativi') not in ('si', 'no'):
            continue
        if solo_collaudo and d['comune'] not in ATTESI:
            continue
        gruppo, motivo, prova = esamina(d)
        gruppi[gruppo].append((d['comune'], d.get('materiali_comunicativi'),
                               d.get('materiali_livello'), motivo, prova))

    scrivi = sys.stdout.buffer.write
    if solo_collaudo:
        scrivi(b'COLLAUDO sui casi verificati a mano il 23/10/2026\n\n')
        ok = True
        for gruppo, voci in gruppi.items():
            for com, cod, lv, motivo, prova in voci:
                atteso = ATTESI[com]
                esito = 'OK ' if gruppo == atteso else '!! '
                if gruppo != atteso:
                    ok = False
                scrivi(('  %s%-10s atteso %-18s ottenuto %-18s  %s\n'
                        % (esito, com, atteso, gruppo, motivo)
                        ).encode('utf-8', 'replace'))
                if prova:
                    scrivi(('        %s\n' % prova).encode('utf-8', 'replace'))
        scrivi((('\nTUTTI I CASI AL LORO POSTO.\n' if ok else
                 '\n!! COLLAUDO FALLITO: lo strumento NON si applica.\n')
                ).encode())
        return 0 if ok else 1

    tot = sum(len(v) for v in gruppi.values())
    scrivi(('%d record con un artefatto\n\n' % tot).encode())
    for gruppo, voci in gruppi.items():
        scrivi(('== %s (%d)\n' % (gruppo, len(voci))).encode('utf-8'))
        for com, cod, lv, motivo, prova in sorted(voci):
            scrivi(('   %-20s %-3s %-28s %s\n' % (com, cod, lv, motivo)
                    ).encode('utf-8', 'replace'))
            if prova:
                scrivi(('        %s\n' % prova).encode('utf-8', 'replace'))
        scrivi(b'\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
