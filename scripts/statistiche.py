# -*- coding: utf-8 -*-
"""
Calcola le statistiche descrittive della Fase 1 e le scrive in
log/statistiche.md, pronte da incollare nel report.

Le cifre del report devono venire da qui e non da conti a mano: il censimento
crescera' da 34 a 109 comuni e ogni numero va rigenerato, non riscritto.

Legge direttamente i JSON di raccolta/ (fonte di verita'), non il CSV, che
puo' essere bloccato da un'applicazione aperta.

Uso:
    python -I scripts/statistiche.py
"""
import collections
import csv
import glob
import io
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, 'log', 'statistiche.md')
SOGLIA = '2025-03-22'   # pubblicazione in G.U. delle Indicazioni operative


def carica():
    frame = {}
    with io.open(os.path.join(BASE, 'frame.csv'), encoding='utf-8-sig') as fh:
        for r in csv.DictReader(fh, delimiter=';'):
            frame[r['id_comune']] = r
    righe = []
    for p in sorted(glob.glob(os.path.join(BASE, 'raccolta', '*.json'))):
        with io.open(p, encoding='utf-8') as fh:
            d = json.load(fh)
        cid = str(d.get('id_comune', '')).zfill(6)
        d['_frame'] = frame.get(cid, {})
        righe.append(d)
    return righe, frame


def prepost(d):
    data = str(d.get('piano_data_approvazione') or '').strip()
    anno = str(d.get('piano_anno') or '').strip()
    if len(data) == 10 and data[4] == '-':
        return 'post' if data >= SOGLIA else 'pre'
    if not anno or anno == 's.d.':
        return 'non determinato'
    try:
        a = int(anno[:4])
    except ValueError:
        return 'non determinato'
    return 'pre' if a < 2025 else ('post' if a > 2025 else '2025 indeterminato')


def tab(titolo, contatore, totale, note=''):
    out = ['### %s' % titolo, '']
    if note:
        out += [note, '']
    out += ['| Valore | n | % |', '|---|---|---|']
    for k, v in sorted(contatore.items(), key=lambda x: (-x[1], str(x[0]))):
        out.append('| %s | %d | %.0f%% |' % (k or '(vuoto)', v, 100.0 * v / totale))
    out.append('')
    return out


def main():
    righe, frame = carica()
    n = len(righe)
    L = ['# Statistiche descrittive — Fase 1', '',
         'Generato da `scripts/statistiche.py`. **Non modificare a mano.**', '',
         '**Comuni codificati: %d su %d** (%.0f%% dell\'universo).'
         % (n, len(frame), 100.0 * n / len(frame)), '']

    # Denominatore nazionale: 58.943.464 residenti al 1.1.2025, ricavato
    # sommando i 7.896 comuni di POSAS_2025_it_Comuni, cioe' LA STESSA SERIE da
    # cui viene `abitanti` in frame.csv. Il valore era 58.940.000, preso da un
    # comunicato (dato provvisorio): numeratore e denominatore di fonti diverse.
    # Verifica e procedura in log/popolazione_coperta.md.
    ITALIA_1_1_2025 = 58943464
    ab = sum(int(d['_frame'].get('abitanti', 0) or 0) for d in righe)
    abtot = sum(int(r.get('abitanti', 0) or 0) for r in frame.values())
    L += ['Popolazione coperta: **%s abitanti**, pari al %.0f%% dei capoluoghi '
          'e al **%.1f%%** della popolazione italiana (ISTAT POSAS, 1.1.2025: '
          '%s residenti).'
          % (format(ab, ',').replace(',', '.'), 100.0 * ab / abtot,
             100.0 * ab / ITALIA_1_1_2025,
             format(ITALIA_1_1_2025, ',').replace(',', '.')), '']

    L += ['---', '', '## 1. La variabile dipendente: il coinvolgimento', '']
    c = collections.Counter(str(d.get('coinvolgimento_disabili', '')) for d in righe)
    L += tab('Scala del coinvolgimento (0-3)', c, n)

    zeri = [d for d in righe if str(d.get('coinvolgimento_disabili')) == '0']
    doc = [d for d in zeri if (d.get('coinvolgimento_evidenza') or '').strip()]
    atto = [d for d in zeri if d.get('coinvolgimento_evidenza_forza') == 'atto']
    L += ['### La natura dello zero', '',
          'È la misura più importante per la tenuta del dato: uno zero per '
          'assenza di tracce non è uno zero constatato.', '',
          '| | n | % degli zeri |', '|---|---|---|',
          '| Zeri totali | %d | 100%% |' % len(zeri),
          '| di cui con una qualche evidenza | %d | %.0f%% |'
          % (len(doc), 100.0 * len(doc) / len(zeri) if zeri else 0),
          '| di cui **documentati da un atto** | %d | %.0f%% |'
          % (len(atto), 100.0 * len(atto) / len(zeri) if zeri else 0),
          '| per **assenza di tracce** | %d | %.0f%% |'
          % (len(zeri) - len(doc),
             100.0 * (len(zeri) - len(doc)) / len(zeri) if zeri else 0), '']

    c = collections.Counter(d.get('coinvolgimento_evidenza_forza') or '(vuoto)'
                            for d in righe)
    L += tab('Forza dell\'evidenza', c, n)
    c = collections.Counter(d.get('delibera_stato') or 'non_cercata' for d in righe)
    L += tab('Stato della delibera di approvazione', c, n,
             'La lettura dell\'atto è ciò che converte l\'assenza osservata in '
             'assenza documentata.')

    L += ['---', '', '## 2. Il piano', '']
    for campo, tit in (('piano_presente', 'Presenza del piano'),
                       ('piano_reperimento', 'Reperibilità del piano'),
                       ('piano_tipo_documento', 'Tipo di documento')):
        L += tab(tit, collections.Counter(d.get(campo) or '(vuoto)' for d in righe), n)

    c = collections.Counter(prepost(d) for d in righe)
    L += tab('Rispetto alle Indicazioni operative (soglia 22/03/2025)', c, n,
             '**La variabile indipendente centrale.**')

    post = [d for d in righe if prepost(d) == 'post']
    if post:
        L += ['### I piani post-decreto, uno per uno', '',
              'Il sottoinsieme più informativo: questi comuni avevano le '
              'Indicazioni operative a disposizione.', '',
              '| Comune | Approvazione | Coinvolgimento | Natura dello zero | Materiali |',
              '|---|---|---|---|---|']
        for d in sorted(post, key=lambda x: str(x.get('piano_data_approvazione'))):
            forza = d.get('coinvolgimento_evidenza_forza') or '—'
            nat = 'documentato (%s)' % forza if forza == 'atto' else (
                'osservato' if forza in ('nessuna', '—') else 'parziale (%s)' % forza)
            L.append('| %s | %s | **%s** | %s | %s |' % (
                d.get('comune'), d.get('piano_data_approvazione') or 's.d.',
                d.get('coinvolgimento_disabili'), nat,
                d.get('materiali_comunicativi')))
        L.append('')

    L += ['---', '', '## 3. La comunicazione alla popolazione', '']
    for campo, tit in (('materiali_comunicativi', 'Materiali comunicativi'),
                       ('materiali_livello', 'Livello del materiale'),
                       ('materiali_ambito', 'Ambito del materiale')):
        L += tab(tit, collections.Counter(d.get(campo) or '(vuoto)' for d in righe), n)

    acc = ('lis', 'caa', 'easy_to_read', 'braille', 'sottotitoli')
    tro = collections.Counter()
    for d in righe:
        t = (d.get('materiali_tipo') or '').lower()
        for a in acc:
            if a in t:
                tro[a] += 1
    L += ['### Formati accessibili', '',
          '| Formato | comuni |', '|---|---|']
    for a in acc:
        L.append('| %s | **%d** |' % (a.replace('_', '-'), tro.get(a, 0)))
    L += ['', 'Su %d comuni codificati.' % n, '']

    # formato tecnico dei file, dal manifest
    man = os.path.join(BASE, 'piani', '_manifest.csv')
    if os.path.isfile(man):
        with io.open(man, encoding='utf-8-sig') as fh:
            mr = list(csv.DictReader(fh, delimiter=';'))
        # ⚠️ Solo le righe che hanno prodotto un documento. Prima si contavano
        # tutte, e la tabella elencava `non_pdf 131, 22%` accanto a
        # `pdf_scansione` sotto la frase «una scansione è inaccessibile a uno
        # screen reader»: ma `non_pdf` non è un formato in cui un comune
        # pubblica, è il nostro scarico che ha preso il guscio della pagina.
        # È R11 in una tabella destinata al paper (difetto 25).
        if mr and 'esito' not in mr[0]:
            L += ['> ⚠️ **`_manifest.csv` precede la correzione dei difetti '
                  'dello scarico** (voci 11, 12, 24, 25) e non ha la colonna '
                  '`esito`: non è possibile distinguere i documenti dai gusci '
                  'scaricati al loro posto, e la tabella dei formati è '
                  'perciò omessa. Si rigenera con una passata completa di '
                  '`scripts/scarica.py`.', '']
            mr = []
        buoni = [x for x in mr if x.get('esito') == 'pubblicato']
        quar = [x for x in mr if (x.get('esito') or '').startswith('quarantena')]
        if buoni:
            # ⚠️ La colonna `formato` del manifest viene da `pdf_tipo()` di
            # `scarica.py`, che e' un'euristica e legge **solo i primi 3 MB**:
            # su un PDF grande puo' non incontrare alcun font e dedurne una
            # scansione. Sul piano di Bari (57,7 MB) ha detto `pdf_scansione`
            # mentre il documento ha 1.379 pagine e 933 caratteri a pagina, e
            # le due misure discordano su 46 file su 531. La misura valida e'
            # quella di `fase2_accessibilita.py`, che apre il documento con
            # `pypdf`: si usa quella quando c'e' (difetto 31).
            vera = {}
            acc = os.path.join(BASE, 'fase2', 'accessibilita.csv')
            for p in (acc, os.path.join(BASE, 'fase2',
                                        'accessibilita_materiali.csv')):
                if not os.path.isfile(p):
                    continue
                with io.open(p, encoding='utf-8-sig') as fh:
                    for x in csv.DictReader(fh, delimiter=';'):
                        if x.get('testo_estraibile') in ('si', 'parziale',
                                                         'no_scansione'):
                            vera[x['file']] = {
                                'si': 'pdf_testo', 'parziale': 'pdf_incerto',
                                'no_scansione': 'pdf_scansione',
                            }[x['testo_estraibile']] if x.get('formato') != \
                                'html' else 'pagina_html'
            def f_di(x):
                return vera.get(os.path.basename(x['file']), x['formato'])
            c = collections.Counter(f_di(x) for x in buoni)
            n_vera = sum(1 for x in buoni
                         if os.path.basename(x['file']) in vera)
            L += tab('Formato tecnico dei documenti acquisiti', c, len(buoni),
                     'Rilevato sui %d documenti conservati in `piani/` e '
                     '`materiali/`. Una scansione è inaccessibile a uno screen '
                     'reader. Per %d di essi il formato viene dalla misura di '
                     '`fase2_accessibilita.py`, che apre il documento; per i '
                     'restanti dall\'euristica del manifest, che legge i primi '
                     '3 MB e sui file grandi sbaglia (difetto 31).'
                     % (len(buoni), n_vera))
        if quar:
            L += ['> **%d URL non hanno prodotto un documento** e sono in '
                  'quarantena: gusci di SPA, viewer di servizi terzi, formati '
                  'non testuali. **Non sono un dato sui comuni** — sono il '
                  'perimetro di ciò che il nostro scarico non ha potuto '
                  'acquisire, e la colonna `esito` del manifest dice per '
                  'ciascuno il perché (R11).' % len(quar), '']
        scan = [x for x in buoni if x['formato'] == 'pdf_scansione'
                and x['genere'] == 'materiale']
        if scan:
            L += ['**Materiali divulgativi che sono scansioni** — pensati per i '
                  'cittadini e illeggibili da una macchina:', '']
            for x in scan:
                L.append('- %s — `%s`' % (x['comune'], x['file'].split('/')[-1]))
            L.append('')

    L += ['---', '', '## 4. I requisiti organizzativi delle Indicazioni 2025', '']
    for campo, tit in (('coordinamento_locale', 'Coordinamento locale'),
                       ('censimento_persone', 'Censimento delle persone'),
                       ('impegno_inclusivo', 'Impegno formale all\'inclusione')):
        L += tab(tit, collections.Counter(d.get(campo) or '(vuoto)' for d in righe), n)
    L += ['> Questi tre campi sono quasi costanti su `nr`. **Non è un dato sui '
          'comuni, è un dato sullo strumento:** una struttura di coordinamento '
          'interna o una banca dati non lasciano traccia pubblica, quindi una '
          'ricognizione desk non può vederle. Va dichiarato nei limiti.', '']

    L += ['---', '', '## 5. Qualità della rilevazione', '']
    for campo, tit in (('confidenza', 'Confidenza'),):
        L += tab(tit, collections.Counter(d.get(campo) or '(vuoto)' for d in righe), n)
    ost = collections.Counter()
    for d in righe:
        o = (d.get('ostacoli_tecnici') or '').strip()
        for x in (o.split('|') if o else ['(vuoto)']):
            ost[x.strip() or '(vuoto)'] += 1
    L += tab('Ostacoli tecnici incontrati', ost, n,
             'Un ostacolo tecnico riduce la probabilità di trovare prove '
             '*di qualunque cosa*: è la principale fonte di falsi negativi.')

    L += ['---', '', '## 6. Varianza disponibile per l\'analisi', '',
          'Una variabile costante non può essere né dipendente né predittore.', '',
          '| Variabile | valori distinti | utilizzabile |', '|---|---|---|']
    for campo in ('coinvolgimento_disabili', 'piano_presente', 'piano_reperimento',
                  'materiali_comunicativi', 'materiali_livello',
                  'impegno_inclusivo', 'coordinamento_locale',
                  'censimento_persone'):
        k = len(set(str(d.get(campo)) for d in righe))
        L.append('| `%s` | %d | %s |' % (campo, k, 'sì' if k > 1 else '**NO**'))
    L.append('')
    L += ['| `piano_pre_post_2025` (derivata) | %d | %s |'
          % (len(set(prepost(d) for d in righe)),
             'sì' if len(set(prepost(d) for d in righe)) > 1 else '**NO**'), '']

    if not os.path.isdir(os.path.dirname(OUT)):
        os.makedirs(os.path.dirname(OUT))
    io.open(OUT, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('Scritto: %s  (%d comuni)' % (OUT, n))
    for r in L:
        if r.startswith(('**Comuni', 'Popolazione')):
            print('  ' + r.replace('**', ''))


if __name__ == '__main__':
    main()
