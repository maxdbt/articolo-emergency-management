# -*- coding: utf-8 -*-
"""Lo screening si può usare per produrre zeri? Lo dicono i 32 record a mano.

`fase2_screening.py` propone di risparmiare il lettore dove il requisito e il
gruppo non si incontrano su nessuna pagina. La proposta regge **solo** se i
suoi zeri sono veri, e la prova esiste già: 32 comuni sono stati codificati da
agenti che hanno letto i piani, e quei codici sono la verità a terra.

I due errori non sono simmetrici.

  ⚠️ **FALSO ZERO** — lo screening dice «niente da giudicare» e il lettore
  aveva assegnato 1 o 2. È l'errore grave: significa che la lista dei termini
  ha un buco, e che lo script produrrebbe uno zero **nostro** spacciato per
  zero del comune. È la forma esatta del difetto 40. Un solo caso basta a
  vietare l'uso dello screening per produrre zeri.

  **Sovra-inclusione** — lo screening dice «da giudicare» e il lettore aveva
  assegnato 0. Non è un errore: è il costo del margine. La coesistenza è
  cercata sulla stessa pagina mentre la regola chiede lo stesso passo, quindi
  lo screening deve sovra-includere. Si misura per sapere quanto lavoro resta.

Uso:  python -I scripts/fase2_screening_collaudo.py
"""
import collections
import csv
import glob
import io
import json
import os
import re
import sys
import unicodedata

REQ = ['req_coordinamento', 'req_reti_supporto', 'req_dati',
       'req_censimento_risorse', 'req_informazione_sul_piano',
       'req_piano_comunicazione', 'req_formazione_esercitazioni',
       'req_valutazione_necessita', 'req_caregiver']


def chiave(n):
    n = unicodedata.normalize('NFD', str(n))
    n = ''.join(c for c in n if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]', '', n.lower())


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    p = os.path.join('fase2', 'screening.csv')
    if not os.path.isfile(p):
        print('manca %s: esegui prima fase2_screening.py --tutti' % p)
        return 2
    scr = {}
    for r in csv.DictReader(io.open(p, encoding='utf-8-sig'), delimiter=';'):
        scr[chiave(r['comune'])] = r

    cod = {}
    for f in sorted(glob.glob(os.path.join('fase2', 'codifica', '*.json'))):
        d = json.load(io.open(f, encoding='utf-8'))
        cod[chiave(d.get('comune') or os.path.basename(f)[:-5])] = d

    comuni = sorted(set(scr) & set(cod))
    falsi_zero, sovra, accordo, nr = [], [], 0, 0
    per_req = collections.defaultdict(collections.Counter)
    for c in comuni:
        d, s = cod[c], scr[c]
        for req in REQ:
            v = (d.get('requisiti') or {}).get(req)
            if isinstance(v, dict):
                v = v.get('codice')
            stato = s.get('%s_stato' % req)
            if not isinstance(v, int):
                nr += 1
                per_req[req]['nr'] += 1
                continue
            if stato == 'zero' and v > 0:
                falsi_zero.append((d.get('comune'), req, v))
                per_req[req]['FALSO_ZERO'] += 1
            elif stato in ('da_giudicare', 'ambiguo') and v == 0:
                sovra.append((d.get('comune'), req, stato))
                per_req[req]['sovra'] += 1
            else:
                accordo += 1
                per_req[req]['accordo'] += 1

    n = accordo + len(falsi_zero) + len(sovra)
    print('comuni confrontati: %d · celle con un codice numerico: %d '
          '(nr esclusi: %d)' % (len(comuni), n, nr))
    print()
    print('  accordo             %4d  (%.1f%%)' % (accordo,
                                                   100.0 * accordo / n if n
                                                   else 0))
    print('  sovra-inclusione    %4d  (%.1f%%)  <- costo del margine, non un '
          'errore' % (len(sovra), 100.0 * len(sovra) / n if n else 0))
    print('  ⚠️ FALSI ZERO        %4d  (%.1f%%)  <- se > 0, lo screening NON '
          'puo produrre zeri' % (len(falsi_zero),
                                 100.0 * len(falsi_zero) / n if n else 0))
    print()
    if falsi_zero:
        print('⚠️ I FALSI ZERO, uno per uno. Ognuno e un buco nella lista dei '
              'termini:')
        for com, req, v in falsi_zero:
            print('   %-22s %-30s il lettore aveva %d' % (com, req, v))
        print()
        print('VERDETTO: lo screening si usa solo per ORDINARE il lavoro, non '
              'per produrre zeri.')
    else:
        print('VERDETTO: nessun falso zero su %d celle. Gli zeri dello '
              'screening sono utilizzabili come zeri documentati, e il %.0f%% '
              'del lavoro di lettura non va comprato.'
              % (n, 100.0 * sum(1 for c in comuni for req in REQ
                                if scr[c].get('%s_stato' % req) == 'zero')
                 / (len(comuni) * len(REQ)) if comuni else 0))
    print()
    print('per requisito:')
    for req in REQ:
        c = per_req[req]
        print('  %-30s accordo %2d · sovra %2d · falsi zero %d · nr %d'
              % (req, c['accordo'], c['sovra'], c['FALSO_ZERO'], c['nr']))
    return 1 if falsi_zero else 0


if __name__ == '__main__':
    sys.exit(main())
