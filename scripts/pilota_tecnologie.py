# -*- coding: utf-8 -*-
"""
Sonda delle tecnologie assistive nei piani (pilota/PROTOCOLLO_v0.1.md §4).

Non codifica: trova le occorrenze, con file e pagina, e le stampa nel loro
contesto perche' una persona le legga. La codifica 0/1/2 per categoria si fa
dopo, a mano, eliminando i falsi positivi noti del §7 del codebook di Fase 2.

Fonti, entrambe in SOLA LETTURA:
  - la cache dei testi della cartella originale (fase2/_cache/piani/<Comune>/);
  - per i comuni senza cache, i PDF di recupero_manuale/<Comune>/, il cui
    testo estratto si conserva qui in pilota/_testi/ e non la'.

Uso:
    python -I scripts/pilota_tecnologie.py Trento Genova ...
"""
import glob
import gzip
import hashlib
import io
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGINALE = r'C:\Users\07500932\Articolo Inclusive Emergency Plans\articolo-emergency-management'
CACHE = os.path.join(ORIGINALE, 'fase2', '_cache', 'piani')
MANUALE = os.path.join(ORIGINALE, 'recupero_manuale')
TESTI = os.path.join(BASE, 'pilota', '_testi')
USCITA = os.path.join(BASE, 'pilota', 'tecnologie')

CATEGORIE = {
    'T1_allerta': [
        r'\bsms\b', r'avvis\w* testual', r'messagg\w* di testo', r'notific\w* (visiv|push|sonor)',
        r'\bapp\b', r'applicazion\w* (per |su )?(smartphone|mobile|cellular)', r'vibraz',
        r'segnal\w* luminos', r'chiamat\w* (vocal|automatic)', r'telefonat\w* automatic',
        r'risponditor\w* automatic', r'alert ?system',
    ],
    'T1_solo_sonoro': [r'\bsiren[ae]\b', r'altoparlant', r'megafon'],
    'T2_comunicazione': [
        r'\bLIS\b', r'lingua dei segni', r'interpret\w* (LIS|della lingua|dei segni)',
        r'video ?(interpret|chiamat)', r'\b112\b', r'where ?are ?u', r'\bCAA\b',
        r'comunicazione aumentativa', r'pittogramm',
    ],
    'T3_supporto_vitale': [
        r'elettromedical', r'ventilo?terap', r'ventilazion\w* (meccanic|assistit|domiciliar)',
        r'ossigen', r'dialisi', r'salvavita', r'apparecchiatur\w* (medic|sanitar|elettromed)',
        r'gravi condizioni di salute',
    ],
    'T4_ausili': [
        r'pedan[ae]', r'sollevator', r'carrozzin', r'sedi[ae] a rotelle',
        r'sedi[ae] (di|da|per) evacuazione', r'tel[io] (di|da|per) evacuazione',
        r'mezz\w* (attrezzat|accessibil|per (il )?trasporto (di )?(disabil|persone con))',
        r'\bausili\b',
    ],
    'T5_teleassistenza': [r'telesoccors', r'teleassistenz', r'telemonitor', r'telemedicin'],
    'X_it_alert': [r'it[- ]?alert'],
}
# un'occorrenza «in contesto» ha un riferimento alla disabilita' entro 300 caratteri
CONTESTO = re.compile(r'disabil|fragil|specifiche necessit|non autosufficien|sord|ciech|'
                      r'non veden|non udent|invalid|handicap|vulnerabil', re.I)
FINESTRA = 300
MAX_CONTESTI = 12


def pagine_cache(comune):
    cart = os.path.join(CACHE, comune.replace(' ', '-'))
    # ricorsivo: gli archivi estratti stanno in sottocartelle <archivio>_estratto/,
    # ed e' il difetto 44 del registro (810 pagine invisibili al dossier)
    for f in sorted(glob.glob(os.path.join(cart, '**', '*.json.gz'), recursive=True)):
        try:
            d = json.load(gzip.open(f, 'rt', encoding='utf-8'))
        except Exception as e:
            yield os.path.basename(f), None, '[illeggibile: %s]' % type(e).__name__
            continue
        nome = os.path.basename(f)[:-len('.json.gz')]
        for i, p in enumerate(d.get('pagine') or [], 1):
            yield nome, i, p or ''


def pagine_manuale(comune):
    import pypdf
    os.makedirs(TESTI, exist_ok=True)
    for f in sorted(glob.glob(os.path.join(MANUALE, comune, '*.pdf'))):
        h = hashlib.sha256(open(f, 'rb').read()).hexdigest()[:16]
        conservato = os.path.join(TESTI, '%s_%s.json.gz' % (comune, h))
        if os.path.exists(conservato):
            pagine = json.load(gzip.open(conservato, 'rt', encoding='utf-8'))
        else:
            try:
                pagine = [(p.extract_text() or '') for p in pypdf.PdfReader(f).pages]
            except Exception as e:
                pagine = ['[illeggibile: %s]' % type(e).__name__]
            with gzip.open(conservato, 'wt', encoding='utf-8') as fh:
                json.dump(pagine, fh)
        for i, p in enumerate(pagine, 1):
            yield os.path.basename(f), i, p


def sonda(comune):
    fonte = 'cache'
    pagine = list(pagine_cache(comune))
    if not pagine:
        fonte = 'recupero_manuale'
        pagine = list(pagine_manuale(comune))
    # Lo stesso testo pubblicato due volte -- il volume intero e i suoi capitoli
    # a Milano -- raddoppierebbe le occorrenze: si tiene la prima copia di ogni
    # pagina. Le pagine quasi vuote non si deduplicano, sono tutte uguali.
    visti, unici, doppie = set(), [], 0
    for nome, pag, testo in pagine:
        chiave = ' '.join(testo.split())
        if pag and len(chiave) > 200:
            h = hashlib.sha1(chiave.encode('utf-8', 'surrogatepass')).hexdigest()
            if h in visti:
                doppie += 1
                continue
            visti.add(h)
        unici.append((nome, pag, testo))
    pagine = unici
    fonte += ', %d pagine doppie escluse' % doppie if doppie else ''
    n_pag = sum(1 for _, i, _ in pagine if i)
    n_car = sum(len(t) for _, i, t in pagine if i)
    trovati = {c: [] for c in CATEGORIE}
    for nome, pag, testo in pagine:
        if not pag:
            continue
        piatto = ' '.join(testo.split())
        for cat, pattern in CATEGORIE.items():
            for pat in pattern:
                for m in re.finditer(pat, piatto, re.I):
                    a, b = max(0, m.start() - FINESTRA), m.end() + FINESTRA
                    finestra = piatto[a:b]
                    trovati[cat].append({
                        'file': nome, 'pagina': pag, 'termine': m.group(0),
                        'in_contesto': bool(CONTESTO.search(finestra)),
                        'testo': finestra})
    return fonte, n_pag, n_car, trovati


def scrivi(comune, fonte, n_pag, n_car, trovati):
    os.makedirs(USCITA, exist_ok=True)
    out = io.StringIO()
    out.write('# Sonda tecnologie assistive — %s\n\n' % comune)
    out.write('**GENERATO** da `scripts/pilota_tecnologie.py`. Fonte: `%s`, %d pagine, %d caratteri.\n\n'
              % (fonte, n_pag, n_car))
    out.write('Un\'occorrenza **non** è un codice: va letta. «in contesto» = riferimento alla disabilità '
              'entro %d caratteri.\n\n' % FINESTRA)
    out.write('| categoria | occorrenze | in contesto |\n|---|---|---|\n')
    for cat, occ in trovati.items():
        out.write('| %s | %d | %d |\n' % (cat, len(occ), sum(o['in_contesto'] for o in occ)))
    for cat, occ in trovati.items():
        if not occ:
            continue
        # prima quelle in contesto: sono le candidate a un codice
        occ = sorted(occ, key=lambda o: (not o['in_contesto'], o['file'], o['pagina']))
        out.write('\n## %s\n\n' % cat)
        for o in occ[:MAX_CONTESTI]:
            out.write('- **%s** p. %d — `%s`%s\n  > %s\n'
                      % (o['file'], o['pagina'], o['termine'],
                         ' · in contesto' if o['in_contesto'] else '',
                         o['testo'].replace('\n', ' ')))
        if len(occ) > MAX_CONTESTI:
            out.write('- … altre %d occorrenze non mostrate\n' % (len(occ) - MAX_CONTESTI))
    with io.open(os.path.join(USCITA, 'sonda_%s.md' % comune.replace(' ', '_')), 'w',
                 encoding='utf-8') as fh:
        fh.write(out.getvalue())


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    print('comune'.ljust(10), 'fonte'.ljust(17), 'pagine'.rjust(6), '  ',
          '  '.join(c.split('_')[0] + ('s' if 'sonoro' in c else '') for c in CATEGORIE),
          '  (occorrenze / in contesto)')
    for comune in sys.argv[1:]:
        fonte, n_pag, n_car, trovati = sonda(comune)
        scrivi(comune, fonte, n_pag, n_car, trovati)
        celle = ['%d/%d' % (len(o), sum(x['in_contesto'] for x in o)) for o in trovati.values()]
        print(comune.ljust(10), fonte.ljust(17), str(n_pag).rjust(6), '  ', '  '.join(c.ljust(5) for c in celle))


if __name__ == '__main__':
    main()
