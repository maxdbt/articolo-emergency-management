# -*- coding: utf-8 -*-
"""Tabella per comune dei parametri dell'abstract (109 capoluoghi).

Uso: python -I scripts/tabella_comuni.py
Scrive TABELLA_comuni.md e TABELLA_comuni.csv, entrambi GENERATI: non si modificano a mano.

Fonti, tutte nel repository:
- censimento_fase1.csv            presenza e anno del piano, prima/dopo il decreto, coinvolgimento
                                  (scala 0-3), impegno inclusivo
- fase2/accessibilita.csv         accessibilita' tecnica dei file del piano
- fase2/codifica_v07/*.json       misure di inclusione nel piano (Fase 2, codebook v0.7)
- pilota/materiali_v034/*.json    materiali comunicativi, con le verifiche umane applicate
  + pilota/verifiche_umane_v034.json

Regole:
- 'nr' non e' zero: nella tabella compare come «n.r.» e non entra nelle medie (R11);
- l'indice di inclusione e' la media dei codici dei nove requisiti codificati (scala 0-3),
  con il numero di requisiti codificati accanto;
- i formati dei materiali sono quelli VISTI (non solo dichiarati) in materiali PROPRI del comune;
- i materiali sopra soglia si separano in PROPRI e di ALTRI ENTI linkati dal comune; l'asterisco *
  segna la campagna nazionale «Io non rischio» fra quei materiali (decisione dell'utente del
  05/12/2026). Nei propri vuol dire un adattamento locale della campagna.
"""
import collections
import csv
import glob
import importlib.util
import io
import json
import os
import re
import unicodedata

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)


def norm(s):
    s = unicodedata.normalize('NFKD', s or '')
    return ''.join(c for c in s.lower() if c.isalnum())


def carica_pilota():
    spec = importlib.util.spec_from_file_location('pr', os.path.join(QUI, 'pilota_risultati_v034.py'))
    pr = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pr)
    ciechi = [json.load(io.open(f, encoding='utf-8'))
              for f in sorted(glob.glob(os.path.join(RADICE, 'pilota', 'materiali_v034', '*.json')))]
    ver = json.load(io.open(os.path.join(RADICE, 'pilota', 'verifiche_umane_v034.json'), encoding='utf-8'))
    dati, _ = pr.applica_verifiche(ciechi, ver)
    return pr, {norm(d['comune']): d for d in dati}


FMT_MAT = [('fmt_lis', 'LIS', {'si'}), ('fmt_sottotitoli', 'sottotitoli', {'impressi', 'traccia_comune'}),
           ('fmt_easy_to_read', 'facile da leggere', {'si'}), ('fmt_caa', 'CAA', {'si'}),
           ('fmt_braille_audio', 'braille/audio', {'si'}), ('fmt_audiodescrizione', 'audiodescrizione', {'si'})]
FMT_PIANO = [('fmt_lis', 'LIS'), ('fmt_sottotitoli', 'sottotitoli'), ('fmt_caa', 'CAA'),
             ('fmt_easy_to_read', 'facile da leggere'), ('fmt_braille', 'braille'),
             ('fmt_lingua_straniera', 'lingue straniere'), ('fmt_pittogrammi', 'pittogrammi'),
             ('fmt_segnale_sonoro', 'segnale sonoro')]
# Comuni il cui materiale pubblico NON e' il piano completo (verificato in Fase 2 e nei recuperi
# dell'utente del 04/12/2026; vedi consegne/sessione_fase2_censimento.md).
SOLO_IN_PARTE = {
    norm('Bolzano'): 'solo un estratto',
    norm('Lecco'): 'solo un estratto',
    norm('Perugia'): 'solo una sintesi',
    norm('Caltanissetta'): 'solo una parte',
    norm('Potenza'): 'solo il regolamento',
}
# «Io non rischio»: si cerca nei campi che descrivono il materiale, non nelle motivazioni, dove la
# campagna compare anche come rinvio indiretto (il sito del DPC «che contiene» Io non rischio:
# Caltanissetta, Ragusa) o come ipotesi (Biella: «potrebbe essere materiale Io non rischio»).
INR = re.compile(r'io\s*non\s*rischio|iononrischio', re.I)
INR_CAMPI = ('titolo', 'url', 'ente', 'provenienza', 'evidenza')
# Materiali propri che dichiarano la matrice Io non rischio solo nella motivazione, verificati a mano:
INR_AGGIUNTI = {
    norm('Bari'): 'opuscolo «Bari non rischia», detto parte della campagna nazionale',
    norm('Arezzo'): 'pagine di rischio che ricalcano in larga parte i testi di Io non rischio',
}


def inr(a):
    return bool(INR.search(' '.join(str(a.get(c) or '') for c in INR_CAMPI)))


ESITO = {'E1_sopra_soglia': 'sì', 'E2_solo_sotto_soglia': 'solo sotto soglia',
         'E3_assenza_documentata': 'no', 'E4_non_verificabile': 'n.v.'}


def main():
    os.chdir(RADICE)
    f1 = list(csv.DictReader(io.open('censimento_fase1.csv', encoding='utf-8-sig'), delimiter=';'))
    acc = collections.defaultdict(list)
    for r in csv.DictReader(io.open(os.path.join('fase2', 'accessibilita.csv'), encoding='utf-8-sig'),
                            delimiter=';'):
        acc[norm(r['comune'])].append(r)
    f2 = {}
    for p in glob.glob(os.path.join('fase2', 'codifica_v07', '*.json')):
        d = json.load(io.open(p, encoding='utf-8'))
        f2[norm(d['comune'])] = d
    pr, mat = carica_pilota()

    righe = []
    for r in sorted(f1, key=lambda x: (x['regione'], x['comune'])):
        k = norm(r['comune'])
        x = collections.OrderedDict()
        x['comune'] = r['comune']
        x['regione'] = r['regione']
        x['abitanti'] = r['abitanti']
        # 1. il piano: stato ATTUALE, compresi i piani recuperati dopo la Fase 1 (decisione
        # dell'utente del 04/12/2026). Il segno † marca un cambiamento rispetto alla Fase 1.
        pubblicato = r['piano_presente'] == 'si' and r['piano_reperimento'] not in (
            'attestato_non_pubblicato', 'nessuno')
        fase1 = ('pubblicato' if pubblicato else
                 'non pubblicato' if r['piano_presente'] == 'si' else 'nessuna traccia')
        d2 = f2.get(k)
        if k in SOLO_IN_PARTE:
            ora = SOLO_IN_PARTE[k]
        elif d2 is not None and d2['fase2_eleggibile'] == 'si':
            ora = 'pubblicato'
        else:
            ora = fase1
        x['piano_fase1'] = fase1
        x['piano'] = ora + (' †' if ora != fase1 else '')
        x['anno_piano'] = r['piano_anno']
        x['prima_dopo_decreto'] = r['piano_pre_post_2025'] or 'n.d.'
        # 2. accessibilita' tecnica dei file del piano
        fs = [a for a in acc.get(k, []) if a['formato'] in ('pdf', '') or a['file'].lower().endswith('.pdf')]
        if fs:
            leg = sum(1 for a in fs if a['testo_estraibile'] in ('si', 'parziale'))
            tag = sum(1 for a in fs if a['pdf_taggato'] == 'si')
            x['pdf_testo_leggibile'] = f'{leg}/{len(fs)}'
            x['pdf_taggati'] = f'{tag}/{len(fs)}'
        else:
            x['pdf_testo_leggibile'] = x['pdf_taggati'] = '-'
        # 3. coinvolgimento delle persone con disabilita' nella redazione (Fase 1, scala 0-3)
        x['coinvolgimento'] = r['coinvolgimento_disabili']
        x['impegno_inclusivo'] = 'sì' if r['impegno_inclusivo'] == 'si' else '-'
        # 4. misure di inclusione nel piano (Fase 2)
        d = f2.get(k)
        if d is None:
            x['inclusione_media'] = x['inclusione_su'] = '-'
            x['fase2'] = 'senza piano utilizzabile'
            x['obiettivi_procedura'] = '-'
            x['formati_nel_piano'] = '-'
        elif d['fase2_eleggibile'] != 'si':
            x['inclusione_media'] = 'n.r.'
            x['inclusione_su'] = '0'
            x['fase2'] = 'non valutabile'
            x['obiettivi_procedura'] = '-'
            x['formati_nel_piano'] = '-'
        else:
            v = [y['codice'] for y in d['requisiti'].values() if isinstance(y['codice'], int)]
            x['inclusione_media'] = f'{sum(v) / len(v):.2f}' if v else 'n.r.'
            x['inclusione_su'] = str(len(v))
            x['fase2'] = 'valutato' + (' (corpus parziale)' if d['fonte_contenuto'] != 'piano_completo' else '')
            ob = [y['codice'] for y in d['obiettivi'].values()]
            x['obiettivi_procedura'] = f"{sum(1 for c in ob if isinstance(c, int) and c >= 2)}/4"
            fp = [e for c, e in FMT_PIANO if d['formati'].get(c) in ('prescritto', 'prescritto_attuato')]
            x['formati_nel_piano'] = ', '.join(fp) or 'nessuno'
        # 5. materiali comunicativi
        m = mat.get(k)
        if m is None:
            x['materiali'] = x['materiali_propri'] = x['materiali_altri_enti'] = '-'
            x['io_non_rischio'] = x['formati_materiali'] = '-'
        else:
            sopra = [a for a in m['artefatti'] if a['sopra_soglia'] == 'si']
            propri = [a for a in sopra if pr.proprio(a)]
            altri = [a for a in sopra if not pr.proprio(a)]
            inr_p = bool(propri) and (any(inr(a) for a in propri) or k in INR_AGGIUNTI)
            inr_a = any(inr(a) for a in altri)
            x['materiali'] = ESITO.get(m['esito'], m['esito'])
            x['materiali_propri'] = ('sì' if propri else 'no') + (' *' if inr_p else '')
            x['materiali_altri_enti'] = ('sì' if altri else 'no') + (' *' if inr_a else '')
            x['io_non_rischio'] = ('propri e altri enti' if inr_p and inr_a else 'propri' if inr_p
                                   else 'altri enti' if inr_a else 'no')
            fm = [e for c, e, visti in FMT_MAT
                  if any(pr.proprio(a) and a.get(c) in visti for a in sopra)]
            x['formati_materiali'] = ', '.join(fm) or 'nessuno'
        righe.append(x)

    with io.open('TABELLA_comuni.csv', 'w', encoding='utf-8-sig', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(righe[0]), delimiter=';')
        wr.writeheader()
        wr.writerows(righe)

    out = ['# Tabella per comune: i parametri dell\'abstract\n',
           '**GENERATO** da `scripts/tabella_comuni.py`: non si modifica a mano. '
           'La stessa tabella, con gli abitanti, è in `TABELLA_comuni.csv`.\n',
           'Legenda:',
           '- **Piano:** stato attuale: pubblicato / pubblicato solo in parte (estratto, sintesi, una parte, '
           'il regolamento) / non pubblicato (esistenza attestata, testo non online) / nessuna traccia. '
           '**†** = diverso da quanto rilevato in Fase 1 (ottobre 2026): piano trovato dopo, anche con '
           'recupero manuale dai siti pubblici, oppure riconosciuto come incompleto. '
           '**Anno**, e **prima/dopo** il decreto del 10/03/2025, dalla Fase 1.',
           '- **PDF leggibili / taggati:** file del piano con testo estraibile, e file con struttura per lettori '
           'di schermo, sul totale dei file del piano.',
           '- **Coinv.:** coinvolgimento delle persone con disabilità o delle loro associazioni nella redazione, '
           'scala 0-3 (0 nessuna evidenza, 1 menzione generica, 2 documentato, 3 strutturato). '
           '**Imp.:** impegno inclusivo deliberato.',
           '- **Inclusione:** media dei nove requisiti delle Indicazioni operative, scala 0-3 (0 assente, '
           '1 gruppo nominato senza misura operativa, 2 procedura con soggetto e modalità, 3 piena). '
           '«su» = requisiti codificati; «n.r.» = non rilevabile, mai contato come zero.',
           '- **Ob. ≥2:** obiettivi del decreto (accessibilità delle informazioni, applicabilità delle misure, '
           'sistemazione alloggiativa, continuità terapeutica) con una procedura (codice ≥ 2).',
           '- **Formati nel piano:** formati di comunicazione accessibile che il piano prescrive.',
           '- **Materiali:** materiali comunicativi sopra soglia (sì / solo sotto soglia / no / n.v. non verificabile); '
           '**propri:** prodotti dal comune, anche in coproduzione; **altri enti:** materiali di altri enti '
           '(Dipartimento, Regione, Prefettura, associazioni) linkati dal comune; `*` = fra quei materiali c\'è '
           'la campagna nazionale «Io non rischio» (nei propri: un adattamento locale della campagna); '
           '**formati:** formati accessibili visti nei materiali propri.\n',
           '| comune | piano | anno | prima/dopo | PDF leggibili | PDF taggati | coinv. | imp. '
           '| inclusione | su | ob. ≥2 | formati nel piano | materiali | propri | altri enti | formati nei materiali |',
           '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    reg = None
    for x in righe:
        if x['regione'] != reg:
            reg = x['regione']
            out.append(f'| **{reg}** | | | | | | | | | | | | | | | |')
        out.append('| ' + ' | '.join([x['comune'], x['piano'], x['anno_piano'], x['prima_dopo_decreto'],
                                      x['pdf_testo_leggibile'], x['pdf_taggati'], x['coinvolgimento'],
                                      x['impegno_inclusivo'], x['inclusione_media'], x['inclusione_su'],
                                      x['obiettivi_procedura'], x['formati_nel_piano'], x['materiali'],
                                      x['materiali_propri'], x['materiali_altri_enti'],
                                      x['formati_materiali']]) + ' |')
    io.open('TABELLA_comuni.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')

    c = collections.Counter
    print(f'{len(righe)} comuni -> TABELLA_comuni.md, TABELLA_comuni.csv')
    print('piano', dict(c(x['piano'] for x in righe)))
    print('cambiati rispetto alla Fase 1', [(x['comune'], x['piano_fase1'], x['piano']) for x in righe if '†' in x['piano']])
    print('fase2', dict(c(x['fase2'].split(' (')[0] for x in righe)))
    print('coinvolgimento', dict(c(x['coinvolgimento'] for x in righe)))
    print('materiali', dict(c(x['materiali'] for x in righe)), 'propri', dict(c(x['materiali_propri'] for x in righe)))
    print('altri enti', dict(c(x['materiali_altri_enti'] for x in righe)))
    print('io non rischio', dict(c(x['io_non_rischio'] for x in righe)))
    print('solo altri enti', [x['comune'] for x in righe
                              if x['materiali_propri'] == 'no' and x['materiali_altri_enti'].startswith('sì')])
    print('formati materiali propri non nessuno', sum(1 for x in righe if x['formati_materiali'] not in ('nessuno', '-')))
    print('formati nel piano non nessuno', sum(1 for x in righe if x['formati_nel_piano'] not in ('nessuno', '-')))
    print('PDF tutti taggati', sum(1 for x in righe if '/' in x['pdf_taggati'] and x['pdf_taggati'].split('/')[0] == x['pdf_taggati'].split('/')[1] != '0'))


if __name__ == '__main__':
    main()
