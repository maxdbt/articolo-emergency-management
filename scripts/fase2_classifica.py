# -*- coding: utf-8 -*-
"""Classifica TUTTE le occorrenze di un termine in un piano, per senso.

Perche' serve. Su un piano di 1.415 pagine il termine `accessibilita` compare
130 volte. Leggerne tre e decidere e' un campionamento non dichiarato; leggerle
tutte a mano non e' praticabile. Ma la domanda che conta non e' «quante volte
compare» -- e' «in che senso», e il senso si riconosce dalle parole vicine.

Questo script prende un termine e una serie di INSIEMI DI PAROLE SPIA, e per
ogni occorrenza dice a quale insieme appartiene il suo contesto. Il risultato
e' una distribuzione invece di un aneddoto: «su 130 occorrenze, 118 sono in un
contesto viario, 4 in un contesto informativo, 8 non classificate».

⚠️ Non decide il codice. Dice su quale frazione del conteggio poggerebbe, e
stampa per esteso le occorrenze della categoria che interessa, perche' quelle
si leggono una per una. Le non classificate si leggono sempre.

Uso:
    python -I scripts/fase2_classifica.py Lecce accessibilita
    python -I scripts/fase2_classifica.py Taranto pittogramm --mostra informativo
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase2_dossier as fd      # noqa: E402

# Gli insiemi di parole spia. Dove un senso e' ambiguo si preferisce NON
# classificare: una categoria sbagliata e' peggio di una mancante.
SENSI = collections.OrderedDict([
    ('viario_o_logistico', [
        'strada', 'strade', 'viabilita', 'viario', 'mezzi', 'veicol',
        'carreggiata', 'percorribilita', 'raggiungibil', 'autocarr',
        'ingombro', 'larghezza', 'transito', 'varco', 'cancell',
        'ubicazione', 'area di ammassamento', 'elicotter', 'pavimentazione']),
    ('informativo_o_comunicativo', [
        'informazione', 'informativ', 'comunicazione', 'comunicat',
        'sito', 'web', 'documento', 'documenti', 'contenut', 'testo',
        'linguaggio', 'leggibil', 'comprensibil', 'formato', 'pubblicazion',
        'opuscol', 'brochure', 'volantino', 'video', 'messagg']),
    ('edilizio_o_strutturale', [
        'edificio', 'edifici', 'barriere architettoniche', 'rampa',
        'ascensore', 'servizi igienici', 'ingresso', 'scala', 'gradin',
        'struttura', 'palestra', 'locale', 'immobile']),
    ('persone_con_disabilita', [
        'disabil', 'non deambulant', 'carrozzina', 'sedia a rotelle',
        'ipovedent', 'non vedent', 'ciech', 'sord', 'non udent',
        'specifiche necessita', 'ridotta autonomia', 'fragilita',
        'non autosufficien', 'lis', 'braille', 'caa']),
    ('informatico_o_dati', [
        'banca dati', 'database', 'piattaforma', 'online', 'informatic',
        'digitale', 'portale', 'cartografia numerica', 'gis', 'layer',
        'interoperabil', 'agid', 'cad']),
])
FINESTRA = 260


def main(argv):
    voci, mostra = [], None
    i = 1
    while i < len(argv):
        a = argv[i]
        if a == '--mostra' and i + 1 < len(argv):
            mostra = argv[i + 1]
            i += 2
            continue
        if a.startswith('--'):
            i += 2
            continue
        voci.append(a)
        i += 1
    if len(voci) < 2:
        sys.stdout.buffer.write(__doc__.encode('utf-8', 'replace'))
        print('sensi disponibili per --mostra: %s' % ', '.join(SENSI))
        return 1
    comune, termine = voci[0], voci[1]

    cartella = os.path.join(fd.CACHE, comune)
    if not os.path.isdir(cartella):
        cartella = os.path.join(fd.CACHE, comune.replace(' ', '-'))
    if not os.path.isdir(cartella):
        print('cache assente per %s' % comune)
        return 2
    pagine = fd.pagine_di(cartella, comune.replace('-', ' '))
    pat = fd.pattern(termine)
    if pat is None:
        print('termine vuoto')
        return 1

    conta = collections.Counter()
    esempi = collections.defaultdict(list)
    tot = 0
    for nome, n, testo in pagine:
        norm = fd.normalizza(testo)
        for m in re.finditer(pat, norm):
            tot += 1
            a = max(0, m.start() - FINESTRA)
            ctx = norm[a:m.end() + FINESTRA]
            punteggi = {s: sum(1 for p in parole if p in ctx)
                        for s, parole in SENSI.items()}
            vinc = max(punteggi, key=lambda s: punteggi[s])
            if punteggi[vinc] == 0:
                vinc = 'NON_CLASSIFICATA'
            else:
                # se due sensi pareggiano, non si decide
                ordinati = sorted(punteggi.values(), reverse=True)
                if len(ordinati) > 1 and ordinati[0] == ordinati[1]:
                    vinc = 'AMBIGUA'
            conta[vinc] += 1
            if len(esempi[vinc]) < 6:
                est = re.sub(r'\s+', ' ',
                             testo[max(0, m.start() - FINESTRA):
                                   m.end() + FINESTRA]).strip()
                esempi[vinc].append((n, nome, est))

    sys.stdout.buffer.write(
        ('%s - termine %r (pattern %s)\npagine lette: %d\n'
         'OCCORRENZE TOTALI: %d\n\n' % (comune, termine, pat, len(pagine), tot)
         ).encode('utf-8', 'replace'))
    for s, k in conta.most_common():
        q = 100.0 * k / tot if tot else 0
        sys.stdout.buffer.write(('  %-28s %4d  (%4.1f%%)\n' % (s, k, q)
                                 ).encode('utf-8', 'replace'))
    print()
    da_mostrare = [mostra] if mostra else ['persone_con_disabilita',
                                           'informativo_o_comunicativo',
                                           'NON_CLASSIFICATA', 'AMBIGUA']
    for s in da_mostrare:
        if not esempi.get(s):
            continue
        print('=' * 72)
        print('ESEMPI: %s  (%d occorrenze in tutto)' % (s, conta[s]))
        print('=' * 72)
        for n, nome, est in esempi[s]:
            sys.stdout.buffer.write(('p. %-5d %s\n   %s\n\n'
                                     % (n, nome[:52], est)
                                     ).encode('utf-8', 'replace'))
    print('⚠️ Le categorie NON_CLASSIFICATA e AMBIGUA si leggono sempre: '
          'sono quelle')
    print('   su cui la classificazione non ha deciso, non quelle senza '
          'contenuto.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
