# -*- coding: utf-8 -*-
"""Estrae il testo degli atti in `atti/` e dice quali nominano l'ISTRUTTORIA.

A che serve. Il limite principale dichiarato nei risultati della Fase 1 e' che
**un terzo degli zeri e' osservato e non documentato**: nessuna fonte sul
processo e' stata letta, quindi lo zero dice «non abbiamo trovato prove», non
«il comune non ha coinvolto nessuno». Sessanta comuni su 109 hanno
`delibera_stato != letta`. Ogni atto che diventa leggibile puo' spostare uno
zero da osservato a documentato, ed e' l'unico modo di stringere quel limite
senza cambiare una riga di codifica.

⚠️ Questo script NON assegna codici e NON modifica i record. Produce un
referto: per ogni atto, se il testo e' estraibile e quali formule di
istruttoria contiene. La codifica la fa una persona leggendo l'atto, perche' il
§3 del codebook chiede di distinguere **chi ha contribuito alla redazione** da
**chi ha soltanto deliberato**, e quella distinzione non si fa per parole
chiave: la rilettura a mano dei 42 record con `forza = atto` (v1.23) e' nata
proprio dal fatto che lo screening automatico non e' affidabile.

Uso:  python -I scripts/leggi_atti.py
"""
import collections
import csv
import io
import os
import re
import sys

MANIFEST = os.path.join('piani', '_manifest.csv')
FUORI = os.path.join('log', 'atti_referto.md')

# Formule con cui un atto nomina chi ha CONTRIBUITO, non chi ha deliberato.
# Il discriminante del §3: organo o ufficio.
ISTRUTTORIA = [
    ('redazione affidata', r'redatto da|redazione (?:e\' |e |è )?(?:stata )?'
                           r'affidat|incaricat[oa] (?:della|per la) '
                           r'redazione|a cura di|elaborato da|predisposto da'),
    ('professionista esterno', r'ing\.|arch\.|dott\.|geol\.|studio '
                               r'associato|societa\'? |s\.r\.l|incarico '
                               r'professionale|affidamento'),
    ('ufficio estensore', r'servizio protezione civile|ufficio protezione '
                          r'civile|settore|direzione|u\.?o\.?c?\.?|dirigente'),
    ('ASL o sanita', r'a\.?s\.?l|azienda sanitaria|a\.?s\.?p|distretto '
                     r'sanitario|a\.?s\.?t\b'),
    ('terzo settore', r'terzo settore|organizzazioni? di volontariato|'
                      r'associazion|o\.?d\.?v|e\.?t\.?s'),
    ('DISABILITA', r'disabil|specifiche necessita|handicap|'
                   r'non autosufficien|fragil'),
    ('partecipazione', r'consultazion|partecipat|concertazion|tavolo|'
                       r'osservazioni|consulta'),
    ('parere di rito', r'parere (?:di )?regolarita|parere favorevole|'
                       r'revisore|collegio dei revisori'),
]


def testo_pdf(percorso):
    try:
        import pypdf
    except ImportError:
        try:
            import PyPDF2 as pypdf
        except ImportError:
            return None, 'pypdf assente'
    try:
        r = pypdf.PdfReader(percorso)
        pagine = [(p.extract_text() or '') for p in r.pages]
        return pagine, None
    except Exception as e:
        return None, repr(e)


def main():
    if not os.path.isfile(MANIFEST):
        print('manifest assente')
        return 2
    atti = []
    with io.open(MANIFEST, encoding='utf-8-sig') as fh:
        for r in csv.DictReader(fh, delimiter=';'):
            if r.get('genere') == 'atto' and r.get('file'):
                atti.append(r)
    if not atti:
        print('nessun atto nel manifest')
        return 1

    r = []
    w = r.append
    w('# Referto sugli atti recuperati')
    w('')
    w('**GENERATO** da `scripts/leggi_atti.py`: non si modifica a mano.')
    w('')
    w('> ⚠️ **Questo referto non assegna codici.** Dice quali atti sono '
      'leggibili e quali formule contengono. La codifica la fa una persona:')
    w('> il §3 del codebook distingue **chi ha contribuito alla redazione** '
      'da **chi ha soltanto deliberato**, e quella distinzione non si fa per')
    w('> parole chiave. La rilettura a mano dei 42 record con `forza = atto` '
      '(v1.23) e nata proprio perche lo screening automatico non basta:')
    w('> «Servizio Protezione Civile della Regione» e «Servizio Protezione '
      'Civile del Comune» si distinguono leggendo, non cercando.')
    w('')
    w('Atti nel manifest: **%d**.' % len(atti))
    w('')
    conta = collections.Counter()
    for a in atti:
        pagine, errore = testo_pdf(a['file'])
        w('---')
        w('')
        w('## %s — `%s`' % (a['comune'], os.path.basename(a['file'])))
        w('')
        if pagine is None:
            w('⚠️ **testo non estraibile**: %s. Serve OCR, o la lettura '
              'a vista.' % errore)
            w('')
            conta['non_estraibile'] += 1
            continue
        tutto = '\n'.join(pagine)
        car = len(re.sub(r'\s+', ' ', tutto).strip())
        w('Pagine: **%d** · caratteri estraibili: **%d**'
          % (len(pagine), car))
        w('')
        if car < 200 * max(1, len(pagine)) // 10:
            w('⚠️ Testo molto scarso per il numero di pagine: probabile '
              'scansione. Da OCRizzare prima di codificare.')
            w('')
            conta['scansione'] += 1
        norm = re.sub(r'\s+', ' ',
                      tutto.lower().replace('’', "'"))
        trovate = []
        for etichetta, pat in ISTRUTTORIA:
            n = len(re.findall(pat, norm))
            if n:
                trovate.append((etichetta, n))
        if trovate:
            w('Formule trovate: %s' % ', '.join(
                '**%s** (%d)' % (e, n) for e, n in trovate))
        else:
            w('Nessuna delle formule cercate.')
        w('')
        # i passi attorno alle formule che contano per il processo
        for etichetta, pat in ISTRUTTORIA:
            if etichetta == 'parere di rito':
                continue
            for m in list(re.finditer(pat, norm))[:2]:
                a0 = max(0, m.start() - 260)
                est = norm[a0:m.end() + 300].strip()
                w('- *%s*: …%s…' % (etichetta, est))
        w('')
        conta['letto'] += 1

    w('---')
    w('')
    w('## Riepilogo')
    w('')
    w('- atti con testo letto: **%d**' % conta['letto'])
    w('- atti che sembrano scansioni: **%d**' % conta['scansione'])
    w('- atti con testo non estraibile: **%d**' % conta['non_estraibile'])
    w('')
    w('⚠️ **Che cosa NON e ancora cambiato.** Nessun `delibera_stato`, '
      'nessun `coinvolgimento_disabili`, nessun '
      '`coinvolgimento_evidenza_forza`.')
    w('Spostare uno zero da «osservato» a «documentato» cambia la cifra '
      'principale dei risultati della Fase 1, e richiede la lettura dell\'atto')
    w('piu un verbale in `log/arbitraggio.md`: va fatto caso per caso, non in '
      'blocco.')
    w('')

    if not os.path.isdir('log'):
        os.makedirs('log')
    io.open(FUORI, 'w', encoding='utf-8', newline='\n').write(
        '\n'.join(r) + '\n')
    sys.stdout.buffer.write(
        ('Scritto: %s\nletti %d, scansioni %d, non estraibili %d\n'
         % (FUORI, conta['letto'], conta['scansione'],
            conta['non_estraibile'])).encode('utf-8', 'replace'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
