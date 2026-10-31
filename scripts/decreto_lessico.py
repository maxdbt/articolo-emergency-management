# -*- coding: utf-8 -*-
"""Il lessico del decreto, estratto dal decreto, e il confronto con le nostre liste.

⚠️ **Perché questo script esiste, e perché arriva tardi.** Questa ricerca misura
l'aderenza dei piani a un atto. I termini con cui si cerca nei piani sono
quindi parte dello strumento di misura, e l'unica fonte legittima è **l'atto**.
Le liste del progetto sono invece nate da inferenza e memoria, e il risultato è
il **difetto 40** di `log/difetti_strumenti.md`: la sonda non cercava la parola
«disabilità» — cioè il termine più frequente del decreto dopo «assistenza» — e
per tre giorni ha prodotto zeri che erano nostri e non dei comuni.

Un difetto così non si chiude correggendo la lista: si chiude rendendo la lista
**derivabile dall'atto e verificabile a comando**. È ciò che fa questo file.

Che cosa fa:
  1. estrae il testo del decreto archiviato in `bibliografia/fonti/`;
  2. conta le espressioni con cui l'atto designa le PERSONE e le loro
     condizioni, e i canali e formati che prescrive;
  3. confronta con le liste in uso — `fase2_screening.GRUPPO`,
     `fase2_dossier.REQUISITI/FORMATI/TIPI`, `fase2_accessibilita.TERMINI` —
     e stampa **che cosa il decreto nomina e noi non cerchiamo.**

Scrive `log/decreto_lessico.md`. Uso:  python -I scripts/decreto_lessico.py
"""
import collections
import io
import os
import re
import subprocess
import sys

PDF = os.path.join('bibliografia', 'fonti',
                   'indicazioni_operative_2025-03-10.pdf')
FUORI = os.path.join('log', 'decreto_lessico.md')

# Le espressioni da cercare nel decreto: non una lista di ciò che ci aspettiamo
# di trovare, ma il vocabolario con cui un atto italiano puo' designare persone,
# condizioni, canali e formati. Ciò che non c'è si stampa fra gli assenti, ed è
# informazione quanto ciò che c'è.
CANDIDATI = [
    # persone e condizioni
    'specifiche necessita', 'esigenze specifiche', 'disabil', 'handicap',
    'invalid', 'fragilita sociale', 'condizioni di fragilita', 'fragil',
    'vulnerabil', 'non autosufficien', 'autosufficien', 'autonomia',
    'deambul', 'allettat', 'intensita di sostegno', 'livello di sostegno',
    'caregiver', 'persona di supporto', 'supporto familiare',
    'rete di supporto', 'rete di prossimita', 'sensorial', 'intellettiv',
    'cognitiv', 'psichic', 'motori', 'sord', 'ciec', 'ipovedent', 'ipoacus',
    'elettromedical', 'dialisi', 'ossigen', 'terapeutic', 'protes', 'ausil',
    'cane guida', 'minor', 'anzian', 'bambin', 'donn', 'stranier',
    'familiar', 'tutore', 'amministratore di sostegno',
    # canali, formati, accessibilita'
    'lingua dei segni', 'lis', 'braille', 'caa', 'comunicazione aumentativa',
    'sottotitol', 'easy', 'lettura facile', 'linguaggio semplice',
    'pittogramm', 'barriere architettoniche', 'barriere',
    'accessibilita', 'alternativ', 'sms', 'app ', 'sito web', 'sirena',
    'altoparlant', 'segnaletica',
    # processo
    'associazion', 'rappresentanza', 'terzo settore', 'volontariato',
    'consulta', 'coinvolgiment', 'partecipa', 'co-progettazione',
    'formazione', 'esercitazion', 'censimento', 'banca dati', 'anagrafe',
    'auto segnalazione', 'autosegnalazione', 'svei',
    'presidio', 'evacuazion', 'alloggiativa', 'continuita terapeutica',
]


def testo_decreto():
    if not os.path.isfile(PDF):
        return None, 'PDF assente: %s' % PDF
    try:
        import pymupdf
        d = pymupdf.open(PDF)
        return '\n'.join(p.get_text() for p in d), 'pymupdf, %d pagine' % len(d)
    except Exception:
        pass
    try:
        r = subprocess.run(['pdftotext', '-enc', 'UTF-8', PDF, '-'],
                           capture_output=True, text=True, timeout=180)
        if r.stdout.strip():
            return r.stdout, 'pdftotext'
    except Exception as e:
        return None, 'ne pymupdf ne pdftotext: %r' % e
    return None, 'estrazione vuota'


def senza_accenti(s):
    import unicodedata
    s = unicodedata.normalize('NFD', s)
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn')


def nostre_liste():
    """Tutti i termini che il progetto cerca oggi, da dovunque li cerchi."""
    qui = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, qui)
    fuori = collections.defaultdict(set)
    try:
        import fase2_dossier as D
        for nome, (_e, termini) in D.REQUISITI.items():
            fuori['fase2_dossier.REQUISITI'] |= set(termini)
        for d in ('POPOLAZIONE', 'OBIETTIVI', 'FORMATI', 'TIPI'):
            g = getattr(D, d, None) or {}
            for v in g.values():
                t = v[1] if isinstance(v, tuple) else v
                fuori['fase2_dossier.%s' % d] |= set(t)
        fuori['fase2_dossier.LESSICO_DATATO'] |= set(D.LESSICO_DATATO)
    except Exception as e:
        print('  [fase2_dossier non importabile: %r]' % e)
    try:
        import fase2_screening as S
        fuori['fase2_screening.GRUPPO'] |= {t for t, _p, _m in S.GRUPPO}
        fuori['fase2_screening.AMBIGUO'] |= set(S.GRUPPO_AMBIGUO)
    except Exception as e:
        print('  [fase2_screening non importabile: %r]' % e)
    try:
        import fase2_accessibilita as A
        for ps in (getattr(A, 'TERMINI', None) or {}).values():
            fuori['fase2_accessibilita.TERMINI'] |= set(ps)
    except Exception as e:
        print('  [fase2_accessibilita non importabile: %r]' % e)
    return fuori


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    testo, come = testo_decreto()
    if not testo:
        print('impossibile leggere il decreto: %s' % come)
        return 2
    t = senza_accenti(re.sub(r'\s+', ' ', testo)).lower()
    print('decreto letto (%s): %d caratteri' % (come, len(t)))

    freq = collections.OrderedDict()
    for c in CANDIDATI:
        freq[c] = len(re.findall(re.escape(senza_accenti(c).lower()), t))
    presenti = [(c, n) for c, n in freq.items() if n]
    assenti = [c for c, n in freq.items() if not n]

    liste = nostre_liste()
    tutti_nostri = senza_accenti(' | '.join(
        sorted(set().union(*liste.values()) if liste else set()))).lower()

    # ⚠️ Un termine del decreto e' «coperto» se una qualunque nostra lista
    # contiene una stringa che lo intercetterebbe: il confronto si fa sulla
    # radice, perche' le nostre liste usano i prefissi con l'asterisco.
    def coperto(c):
        rad = senza_accenti(c).lower().rstrip('* ')
        if rad in tutti_nostri:
            return True
        # «disabil» copre «disabilita»; si prova anche il troncamento
        for k in range(len(rad), max(4, len(rad) - 4), -1):
            if rad[:k] in tutti_nostri:
                return True
        return False

    scoperti = [(c, n) for c, n in presenti if not coperto(c)]

    R = []
    w = R.append
    w('# Il lessico del decreto, e che cosa non cerchiamo')
    w('')
    w('**GENERATO** da `scripts/decreto_lessico.py`: non si modifica a mano.')
    w('')
    w('⚠️ Questa ricerca misura l\'aderenza dei piani a un atto, quindi i '
      'termini con cui si cerca nei piani sono **parte dello strumento di '
      'misura** e l\'unica fonte legittima è l\'atto. Le liste del progetto '
      'sono invece nate da inferenza, e il risultato è il **difetto 40**: la '
      'sonda non cercava la parola «disabilità» — il termine più frequente '
      'del decreto dopo «assistenza» — e per tre giorni ha prodotto zeri che '
      'erano nostri e non dei comuni. Questo file rende la verifica '
      'eseguibile a comando invece che affidata alla memoria.')
    w('')
    w('Decreto: `%s` (%s).' % (PDF.replace(os.sep, '/'), come))
    w('')
    w('## ⚠️ Nominato dal decreto e non cercato da noi')
    w('')
    if scoperti:
        w('| espressione | occorrenze nel decreto |')
        w('|---|---|')
        for c, n in sorted(scoperti, key=lambda x: -x[1]):
            w('| `%s` | **%d** |' % (c, n))
        w('')
        w('⚠️ **Ogni riga è un candidato difetto 40.** Va guardata una per '
          'una: alcune saranno irrilevanti al nostro oggetto, altre sono '
          'buchi. Una riga con molte occorrenze e nessuna copertura è un '
          'buco quasi certo.')
    else:
        w('**Nessuna.** Tutte le espressioni che il decreto usa e che questo '
          'script cerca sono coperte da almeno una lista del progetto.')
    w('')
    w('## Il lessico del decreto, per frequenza')
    w('')
    w('| espressione | occorrenze | coperta |')
    w('|---|---|---|')
    for c, n in sorted(presenti, key=lambda x: -x[1]):
        w('| `%s` | %d | %s |' % (c, n, 'sì' if coperto(c) else '⚠️ **no**'))
    w('')
    w('## Cercate e assenti dal decreto')
    w('')
    w('*Informazione quanto le presenti: un termine che l\'atto non usa non '
      'può essere un requisito dell\'atto, e se sta in una nostra lista ci '
      'sta per decisione nostra — che va dichiarata.*')
    w('')
    w(', '.join('`%s`' % c for c in assenti) or '—')
    w('')
    w('## Le liste confrontate')
    w('')
    for k in sorted(liste):
        w('- `%s`: %d termini' % (k, len(liste[k])))
    w('')

    if not os.path.isdir('log'):
        os.makedirs('log')
    io.open(FUORI, 'w', encoding='utf-8', newline='\n').write(
        '\n'.join(R) + '\n')
    print()
    print('espressioni del decreto trovate: %d, assenti: %d'
          % (len(presenti), len(assenti)))
    print('⚠️ NOMINATE DAL DECRETO E NON CERCATE: %d' % len(scoperti))
    for c, n in sorted(scoperti, key=lambda x: -x[1]):
        print('   %-28s %3d occorrenze' % (c, n))
    print()
    print('Scritto %s' % FUORI)
    return 0


if __name__ == '__main__':
    sys.exit(main())
