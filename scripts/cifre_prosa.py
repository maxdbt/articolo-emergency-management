# -*- coding: utf-8 -*-
"""Le cifre scritte a mano nelle analisi devono corrispondere ai dati generati.

Il problema. `RISULTATI_fase1.md` e `SINTESI_esecutiva.md` sono scritti a mano —
e devono esserlo, perche' sono argomentazioni, non tabelle. Ma contengono
decine di cifre che vengono dai 109 JSON, e ogni ri-codifica le invalida in
silenzio. `coerenza.py` controlla i record fra loro, `statistiche.py` rigenera
le distribuzioni: nessuno dei due guarda la prosa, e la prosa e' cio' che un
revisore legge.

⚠️ Caso d'origine, 27 ottobre 2026. Cercando di correggere un denominatore ho
trovato che `RISULTATI_fase1.md` dichiarava «32 `si`, 25 `no`» sui materiali
comunicativi dove i dati dicevano 31 e 26: un comune si era spostato in un
arbitraggio e l'analisi non lo sapeva. Cercando quell'una ne sono emerse altre
sei, fra cui **«103 zeri» dove gli zeri sono 102** e **«42 atti» dove sono 43**
— ripetute in entrambi i file e in alcune delle frasi di testa.

Come funziona. Non analizza la prosa: tiene un REGISTRO ESPLICITO di cifre, una
riga per cifra, con il file, l'espressione che la cattura e la funzione che la
ricalcola dai record. Una cifra non nel registro non e' controllata, e questo e'
dichiarato: il registro cresce quando si trova una deriva, non si pretende
completo. Il valore di un registro esplicito e' che una cifra, una volta
verificata, resta verificata.

Uso:  python -I scripts/cifre_prosa.py        (chiamato anche da coerenza.py)
"""
import glob
import collections
import io
import json
import os
import re
import sys

RACCOLTA = os.path.join('raccolta', '*.json')


def record():
    fuori = []
    for p in sorted(glob.glob(RACCOLTA)):
        try:
            with io.open(p, encoding='utf-8') as fh:
                fuori.append(json.load(fh))
        except Exception:
            continue
    return fuori


def _zeri(r):
    return [d for d in r
            if d.get('coinvolgimento_disabili') in (0, '0')]


def _conta(r, campo, valore):
    return sum(1 for d in r if d.get(campo) == valore)


# --- sorgenti oltre a raccolta/. Le cifre della sintesi completa vengono anche
# dalla misura di accessibilita' e dal censimento dei materiali: si ricalcolano
# con la STESSA regola dei file generati, non con una riscritta qui.
def _acc():
    """(base, tutti leggibili, almeno uno illeggibile, tutti taggati, nessuno taggato).

    Filtro identico a scripts/tabella_comuni.py: contano i soli file PDF, percio'
    il guscio di SPA salvato come .html non fa media (caso Rimini)."""
    import csv
    per = collections.defaultdict(list)
    with io.open(os.path.join('fase2', 'accessibilita.csv'), encoding='utf-8-sig') as fh:
        for r in csv.DictReader(fh, delimiter=';'):
            per[r['comune']].append(r)
    base = leg_t = ill = tag_t = tag_0 = 0
    for rs in per.values():
        fs = [a for a in rs
              if a['formato'] in ('pdf', '') or a['file'].lower().endswith('.pdf')]
        if not fs:
            continue
        base += 1
        leg = sum(1 for a in fs if a['testo_estraibile'] in ('si', 'parziale'))
        tag = sum(1 for a in fs if a['pdf_taggato'] == 'si')
        leg_t += leg == len(fs)
        ill += leg != len(fs)
        tag_t += tag == len(fs)
        tag_0 += tag == 0
    return base, leg_t, ill, tag_t, tag_0


def _mat():
    """(propri, sopra soglia, linkano altri enti, Io non rischio presente, la adattano).

    Importa scripts/pilota_risultati_v034.py: la composizione fra i JSON dei
    revisori e verifiche_umane_v034.json, e la regola di «Io non rischio», stanno
    li' e non si riscrivono. Averne una seconda copia e' gia' costato una giornata."""
    import importlib.util
    sp = importlib.util.spec_from_file_location(
        'pr_cifre', os.path.join('scripts', 'pilota_risultati_v034.py'))
    pr = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(pr)
    dati, _ = pr.applica_verifiche(
        [json.load(io.open(f, encoding='utf-8')) for f in sorted(pr.DIR.glob('*.json'))],
        json.load(io.open(pr.BASE / 'verifiche_umane_v034.json', encoding='utf-8')))
    sopra = [(d, a) for d in dati for a in d['artefatti'] if a['sopra_soglia'] == 'si']
    propri = {d['comune'] for d, a in sopra if pr.proprio(a)}
    altri = {d['comune'] for d, a in sopra if not pr.proprio(a)}
    inr_a = {d['comune'] for d, a in sopra if pr.proprio(a) and pr.inr(a)}
    # le due eccezioni verificate a mano valgono solo dove il comune ha davvero un
    # materiale proprio sopra soglia, e la chiave di INR_AGGIUNTI e' normalizzata:
    # prenderla cruda aggiungeva due nomi inesistenti. Stessa guardia del generatore.
    inr_a |= {d['comune'] for d in dati
              if pr.norm_comune(d['comune']) in pr.INR_AGGIUNTI
              and any(pr.proprio(a) for a in d['artefatti'] if a['sopra_soglia'] == 'si')}
    inr_l = {d['comune'] for d, a in sopra if not pr.proprio(a) and pr.inr(a)}
    return (len(propri), len({d['comune'] for d, _ in sopra}), len(altri),
            len(inr_a | inr_l), len(inr_a))


# Il registro. Ogni voce: (file, etichetta, regex con un gruppo per cifra,
# funzione che restituisce la tupla attesa).
#
# ⚠️ La regex deve essere ANCORATA a parole che non cambiano con il numero,
# altrimenti smette di corrispondere invece di segnalare, e un controllo che
# non corrisponde e' un controllo che non c'e'. Per questo ogni voce fallisce
# rumorosamente se la regex non morde.
def _fase2():
    """(eleggibili, con almeno un obiettivo a 2, formazione a 2, LIS prescritta).

    Si ricalcola dalle codifiche in fase2/codifica_v07/, che sono il dato; il
    numero di piani «pre» e «post» invece si legge dal file generato (_f2prepost),
    perche' la classificazione per anno la fa fase2_risultati_v07.py e qui
    rifarla introdurrebbe una seconda definizione di «post decreto»."""
    el = []
    for p in glob.glob(os.path.join('fase2', 'codifica_v07', '*.json')):
        d = json.load(io.open(p, encoding='utf-8'))
        if d.get('fase2_eleggibile') == 'si':
            el.append(d)
    def c(q):
        return q.get('codice') if isinstance(q, dict) else q
    ob2 = sum(1 for d in el if any(c(q) == 2 for q in d['obiettivi'].values()))
    fo2 = sum(1 for d in el
              if c(d['requisiti']['req_formazione_esercitazioni']) == 2)
    lis = sum(1 for d in el if d['formati'].get('fmt_lis') == 'prescritto')
    return len(el), ob2, fo2, lis


def _ob_applicabilita_quota():
    """La quota di piani con l'applicabilita' delle misure in procedura (%).

    Scritta a mano nella prosa della sintesi e da nessuna parte altrove: il
    generato della Fase 2 la stampa in tabella, ma la prosa la ripete e nel
    12/2026 la ricodifica di Rimini l'ha spostata senza che niente mordesse."""
    due = cod = 0
    for p in glob.glob(os.path.join('fase2', 'codifica_v07', '*.json')):
        d = json.load(io.open(p, encoding='utf-8'))
        if d.get('fase2_eleggibile') != 'si':
            continue
        q = d['obiettivi']['ob_applicabilita_misure']
        v = q.get('codice') if isinstance(q, dict) else q
        if not isinstance(v, int):
            continue
        cod += 1
        if v >= 2:
            due += 1
    return int(round(100.0 * due / cod))


def _f2prepost():
    """(pre, post) come li conta il file generato della Fase 2."""
    testo = io.open(os.path.join('fase2', 'RISULTATI_fase2_v07.md'),
                    encoding='utf-8').read()
    def riga(nome):
        m = re.search(r'\|\s*%s\s*\|\s*(\d+)\s*\|' % nome, testo)
        if not m:
            raise AssertionError('riga %s assente dai risultati di Fase 2' % nome)
        return int(m.group(1))
    return riga('pre'), riga('post')


REGISTRO = [
    ('RISULTATI_fase1.md', 'materiali comunicativi',
     r'(\d+) `si`, (\d+) `no` \(sotto soglia\), (\d+) `nr`',
     lambda r: (_conta(r, 'materiali_comunicativi', 'si'),
                _conta(r, 'materiali_comunicativi', 'no'),
                _conta(r, 'materiali_comunicativi', 'nr'))),
    ('RISULTATI_fase1.md', 'zeri del coinvolgimento (titolo del §3)',
     r'## 3\. Il processo: (\d+) zeri su 109',
     lambda r: (len(_zeri(r)),)),
    ('RISULTATI_fase1.md', 'zeri di cui si distribuisce l\'evidenza',
     r"Dei (\d+) zeri, la qualit\w\w? dell'evidenza",
     lambda r: (len(_zeri(r)),)),
    ('RISULTATI_fase1.md', 'atti letti in cui nessuno motiva l\'esclusione',
     r'### E in (\d+) atti letti, nessuno motiva l\'esclusione',
     lambda r: (_conta(r, 'coinvolgimento_evidenza_forza', 'atto'),)),
    ('SINTESI_esecutiva.md', 'zeri (intestazione della tabella)',
     r'\| Natura dei (\d+) zeri \| n \| % degli zeri \|',
     lambda r: (len(_zeri(r)),)),
    ('SINTESI_esecutiva.md', 'zeri documentati da un atto letto',
     r"che elenca i soggetti dell'istruttoria \| \*\*(\d+)\*\*",
     lambda r: (sum(1 for d in _zeri(r)
                    if d.get('coinvolgimento_evidenza_forza') == 'atto'),)),
    ('SINTESI_esecutiva.md', 'record che poggiano su un atto',
     r'I (\d+) record che poggiano su un atto',
     lambda r: (_conta(r, 'coinvolgimento_evidenza_forza', 'atto'),)),
    ('SINTESI_esecutiva.md', 'atti letti che non motivano l\'esclusione',
     r'E in \*\*(\d+) atti letti nessuno motiva',
     lambda r: (_conta(r, 'coinvolgimento_evidenza_forza', 'atto'),)),
    ('SINTESI_esecutiva.md', 'delibere lette',
     r"\*\*La delibera di approvazione è stata letta in (\d+) comuni su "
     r"109\*\*",
     lambda r: (_conta(r, 'delibera_stato', 'letta'),)),
    # --- SINTESI_esecutiva_completa.md: e' il documento che legge il coautore, e
    # fino al 28/12/2026 nessuna delle sue cifre era controllata. Tre sono derivate
    # in silenzio appena Rimini e' stata recuperata a mano.
    ('SINTESI_esecutiva_completa.md', 'comuni con almeno un file illeggibile',
     r'In (\d+) dei (\d+) comuni di cui abbiamo i file',
     lambda r: (_acc()[2], _acc()[0])),
    ('SINTESI_esecutiva_completa.md', 'tutti i file taggati / nessuno taggato (prosa)',
     r'\*\*Solo (\d+) comuni\*\* pubblicano tutti i file[\s\S]*?'
     r'in \*\*(\d+) nessun file\*\*',
     lambda r: (_acc()[3], _acc()[4])),
    ('SINTESI_esecutiva_completa.md', 'tabella: tutti i file con testo leggibile',
     r'\| tutti i file con testo leggibile \| (\d+) \| (\d+) comuni con file \|',
     lambda r: (_acc()[1], _acc()[0])),
    ('SINTESI_esecutiva_completa.md', 'tabella: tutti i file taggati',
     r'\| tutti i file taggati per lettori di schermo \| \*\*(\d+)\*\* \| (\d+) \|',
     lambda r: (_acc()[3], _acc()[0])),
    ('SINTESI_esecutiva_completa.md', 'tabella: nessun file taggato',
     r'\| nessun file taggato \| (\d+) \| (\d+) \|',
     lambda r: (_acc()[4], _acc()[0])),
    ('SINTESI_esecutiva_completa.md', 'materiali propri (prosa)',
     r'\*\*(\d+) capoluoghi su 109\*\* producono materiali comunicativi propri',
     lambda r: (_mat()[0],)),
    ('SINTESI_esecutiva_completa.md', 'materiali propri o di altri enti (prosa)',
     r'altri enti linkati dal comune si arriva a \*\*(\d+)\*\*',
     lambda r: (_mat()[1],)),
    ('SINTESI_esecutiva_completa.md', 'tabella: materiali propri',
     r'\| materiali propri del comune sopra soglia \| \*\*(\d+)\*\* \| 109 \|',
     lambda r: (_mat()[0],)),
    ('SINTESI_esecutiva_completa.md', 'tabella: materiali propri o di altri enti',
     r'\| materiali sopra soglia, propri o di altri enti \| (\d+) \| 109 \|',
     lambda r: (_mat()[1],)),
    ('SINTESI_esecutiva_completa.md', 'tabella: materiali di altri enti',
     r'\| materiali di altri enti linkati dal comune \| (\d+) \| 109 \|',
     lambda r: (_mat()[2],)),
    ('SINTESI_esecutiva_completa.md', '«Io non rischio»: comuni in cui compare',
     r'compare in \*\*(\d+) comuni\*\*',
     lambda r: (_mat()[3],)),
    ('SINTESI_esecutiva_completa.md', '«Io non rischio»: comuni che la adattano',
     r'in (\d+) come adattamento locale prodotto dal comune',
     lambda r: (_mat()[4],)),
    ('SINTESI_esecutiva_completa.md', 'Fase 2: piani valutabili (prosa)',
     r'Su \*\*(\d+) piani valutabili\*\*',
     lambda r: (_fase2()[0],)),
    ('SINTESI_esecutiva_completa.md', 'Fase 2: piani valutabili (tabella)',
     r'\| \*\*Misure di inclusione nel piano\*\* \| piani valutabili \| (\d+) \| 109 \|',
     lambda r: (_fase2()[0],)),
    ('SINTESI_esecutiva_completa.md', 'Fase 2: base dell\'indice mediano',
     r'\| \| indice mediano \(scala 0-3\) \| \*\*0,33\*\* \| (\d+) \|',
     lambda r: (_fase2()[0],)),
    ('SINTESI_esecutiva_completa.md', 'Fase 2: almeno un obiettivo in procedura',
     r'\| \| piani con almeno un obiettivo tradotto in procedura \| (\d+) \| (\d+) \|',
     lambda r: (_fase2()[1], _fase2()[0])),
    ('SINTESI_esecutiva_completa.md', 'Fase 2: procedura per formazione ed esercitazioni',
     r'\| \| piani con una procedura per formazione ed esercitazioni \| \*\*(\d+)\*\* \| (\d+) \|',
     lambda r: (_fase2()[2], _fase2()[0])),
    ('SINTESI_esecutiva_completa.md', 'Fase 2: piani che prescrivono la LIS',
     r'\| \| piani che prescrivono la LIS \| (\d+) \| (\d+) \|',
     lambda r: (_fase2()[3], _fase2()[0])),
    ('SINTESI_esecutiva_completa.md',
     'Fase 2: applicabilita\' delle misure in procedura (prosa)',
     r'l\'\*\*applicabilit\w+ delle misure\*\*: il (\d+)% dei piani',
     lambda r: (_ob_applicabilita_quota(),)),
    ('SINTESI_esecutiva_completa.md', 'Fase 2: piani post e pre decreto (prosa)',
     r'\*\*0,50 nei (\d+) piani successivi\*\* al decreto e \*\*0,33 nei (\d+) anteriori\*\*',
     lambda r: (_f2prepost()[1], _f2prepost()[0])),
    ('SINTESI_esecutiva_completa.md', 'Fase 2: pre / post nella tabella',
     r'\| \| prima / dopo il decreto \(mediana\) \| 0,33 / 0,50 \(p = 0,058\) \| (\d+) / (\d+) \|',
     lambda r: (_f2prepost()[0], _f2prepost()[1])),
]


def controlla():
    r = record()
    if len(r) < 100:
        return [('AVV', 'cifre_prosa_senza_record',
                 'letti %d record da %s: il controllo delle cifre non e\' '
                 'stato esercitato' % (len(r), RACCOLTA))]
    esiti = []
    cache = {}
    for nomefile, etichetta, pattern, atteso in REGISTRO:
        if nomefile not in cache:
            if not os.path.isfile(nomefile):
                esiti.append(('AVV', 'cifre_prosa_file_assente',
                              '%s non esiste: le sue cifre non sono '
                              'controllate' % nomefile))
                cache[nomefile] = None
                continue
            cache[nomefile] = io.open(nomefile, encoding='utf-8').read()
        testo = cache[nomefile]
        if testo is None:
            continue
        m = re.search(pattern, testo)
        if not m:
            esiti.append(('ERR', 'cifre_prosa_regex_muta',
                          '%s, %s: l\'espressione del registro non '
                          'corrisponde piu\'. La frase e\' stata riscritta: '
                          'va riscritta anche la voce del registro, perche\' '
                          'un controllo che non morde e\' un controllo che '
                          'non c\'e\'.' % (nomefile, etichetta)))
            continue
        trovato = tuple(int(x) for x in m.groups())
        vero = tuple(atteso(r))
        if trovato != vero:
            esiti.append(('ERR', 'cifre_prosa_deriva',
                          '%s, %s: la prosa dice %s, i record dicono %s.'
                          % (nomefile, etichetta,
                             ' / '.join(str(x) for x in trovato),
                             ' / '.join(str(x) for x in vero))))
    return esiti


def main():
    esiti = controlla()
    for sev, regola, msg in esiti:
        sys.stdout.buffer.write(('[%s] %s - %s\n' % (sev, regola, msg))
                                .encode('utf-8', 'replace'))
    n = sum(1 for s, _, _ in esiti if s == 'ERR')
    sys.stdout.buffer.write(
        ('cifre nel registro: %d, derive: %d\n' % (len(REGISTRO), n))
        .encode('utf-8', 'replace'))
    return 1 if n else 0


if __name__ == '__main__':
    sys.exit(main())
