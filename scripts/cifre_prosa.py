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


# Il registro. Ogni voce: (file, etichetta, regex con un gruppo per cifra,
# funzione che restituisce la tupla attesa).
#
# ⚠️ La regex deve essere ANCORATA a parole che non cambiano con il numero,
# altrimenti smette di corrispondere invece di segnalare, e un controllo che
# non corrisponde e' un controllo che non c'e'. Per questo ogni voce fallisce
# rumorosamente se la regex non morde.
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
