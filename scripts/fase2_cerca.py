# -*- coding: utf-8 -*-
"""Cerca un termine nelle pagine di un comune e ne stampa il contesto.

Serve durante la codifica, quando il dossier solleva una domanda precisa: «il
piano distingue i dati aggregati da quelli personali?», «nomina le associazioni
di rappresentanza?». Il dossier da' l'indice; questo da' il passo.

⚠️ Usa lo stesso filtro di `fase2_dossier.py`: legge soltanto i file che
`fase2/accessibilita.csv` riconosce, mai la cache a vista (difetto 37).

Uso:
    python -I scripts/fase2_cerca.py Ascoli-Piceno "garante" "profilazione"
    python -I scripts/fase2_cerca.py Ancona "associazioni di rappresentanza" --finestra 800
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase2_dossier as fd      # noqa: E402  (riuso il filtro e la cache)


def main(argv):
    # ⚠️ DIFETTO 42. La prima versione prendeva come termini tutti gli
    # argomenti che non iniziano con '--', e quindi includeva anche il VALORE
    # di `--finestra`: `--finestra 500` faceva cercare «500» come parola, con
    # risultati che sembravano veri e non lo erano. L'ha segnalato il secondo
    # codificatore cieco del lotto B («compare TERMINE: 700 nell'output») e io
    # non l'ho corretto; me ne sono accorto una seconda volta ricontrollando
    # il pilota, quando una ricerca di «disabil» ha restituito passi pieni di
    # «2.500» e «VIA ... 500».
    # Lezione: un difetto segnalato e non corretto torna, e la seconda volta
    # costa piu' della prima perche' nel frattempo ci si e' fidati dei suoi
    # risultati.
    salta = set()
    for i, a in enumerate(argv):
        if a.startswith('--') and i + 1 < len(argv):
            salta.add(i + 1)
    voci = [a for i, a in enumerate(argv)
            if i >= 1 and not a.startswith('--') and i not in salta]
    if len(voci) < 2:
        sys.stdout.buffer.write(__doc__.encode('utf-8', 'replace'))
        return 1
    comune, termini = voci[0], voci[1:]
    finestra = 600
    for a in argv:
        if a.startswith('--finestra'):
            try:
                finestra = int(argv[argv.index(a) + 1])
            except (IndexError, ValueError):
                pass
    cartella = os.path.join(fd.CACHE, comune)
    if not os.path.isdir(cartella):
        cartella = os.path.join(fd.CACHE, comune.replace(' ', '-'))
    if not os.path.isdir(cartella):
        print('cache assente per %s' % comune)
        return 2
    pagine = fd.pagine_di(cartella, comune.replace('-', ' '))
    print('pagine lette: %d\n' % len(pagine))
    for t in termini:
        pat = fd.pattern(t)
        print('=' * 72)
        print('TERMINE: %s   (pattern: %s)' % (t, pat))
        print('=' * 72)
        if pat is None:
            print('  termine vuoto, salto\n')
            continue
        n_tot = 0
        for nome, n, testo in pagine:
            norm = fd.normalizza(testo)
            for m in re.finditer(pat, norm):
                a = max(0, m.start() - finestra // 3)
                est = re.sub(r'\s+', ' ', testo[a:a + finestra]).strip()
                sys.stdout.buffer.write(
                    ('p. %-4d %s\n   %s\n\n' % (n, nome[:56], est)
                     ).encode('utf-8', 'replace'))
                n_tot += 1
                break
        if not n_tot:
            print('  nessuna occorrenza\n')
        else:
            print('  (%d pagine)\n' % n_tot)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
