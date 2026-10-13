# -*- coding: utf-8 -*-
"""
Stadio 5 - Consolidamento e QA.

Legge frame.csv + raccolta/*.json (+ verifica/*.json se presenti),
valida, calcola i campi derivati e scrive censimento_fase1.csv.
Nessun agente scrive sulla tabella finale: lo fa solo questo script.

Uso:
    python -I scripts/consolida.py            # consolida e stampa il report QA
    python -I scripts/consolida.py --strict   # esce con codice 1 se ci sono errori bloccanti
"""
import csv
import io
import json
import os
import sys
import glob
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRAME = os.path.join(BASE, 'frame.csv')
RACCOLTA = os.path.join(BASE, 'raccolta')
VERIFICA = os.path.join(BASE, 'verifica')
OUT = os.path.join(BASE, 'censimento_fase1.csv')

# Data di pubblicazione in G.U. delle Indicazioni operative 2025
SOGLIA_ANNO = 2025

CAMPI_FRAME = ['id_comune', 'comune', 'slug', 'sigla', 'provincia', 'tipo_ente',
               'regione', 'ripartizione', 'citta_metropolitana', 'abitanti',
               'abitanti_data_rif', 'classe_demografica', 'fonte_abitanti']

CAMPI_CODIFICA = [
    # piano
    'piano_presente', 'piano_reperimento', 'piano_tipo_documento',
    'piano_anno', 'piano_data_approvazione', 'piano_anno_fonte',
    'piano_anno_incerto', 'piano_anno_ultimo_stralcio', 'piano_anno_min',
    'piano_url', 'piano_n_file', 'piano_n_fascicoli',
    'piano_cartografie', 'cartografie_stato', 'piano_formato',
    # coinvolgimento (processo)
    'coinvolgimento_disabili', 'coinvolgimento_evidenza', 'coinvolgimento_url',
    'coinvolgimento_fonte_tipo', 'coinvolgimento_evidenza_forza',
    'coinvolgimento_soggetti',
    'delibera_url', 'delibera_stato', 'soggetti_consultati',
    # impegno formale (intenzione dichiarata) - campo nuovo v1.0
    'impegno_inclusivo', 'impegno_tipo', 'impegno_evidenza', 'impegno_url',
    'impegno_atto',
    # materiali
    'materiali_comunicativi', 'materiali_livello', 'materiali_tipo',
    'materiali_url', 'materiali_n', 'materiali_ambito',
    # requisiti Indicazioni 2025
    'coordinamento_locale', 'coordinamento_componenti',
    'censimento_persone', 'censimento_tipo',
    # qualita
    'confidenza', 'ostacoli_tecnici', 'data_accesso', 'note', 'coder']

CAMPI_DERIVATI = ['piano_pre_post_2025', 'coinvolgimento_binario', 'stato_codifica']

ENUM = {
    'piano_presente': {'si', 'no', 'nr'},
    'piano_reperimento': {'pagina_viva', 'pagina_viva_link_rotti',
                          'dominio_esterno_non_collegato',
                          'documenti_vivi_pagina_morta',
                          'documenti_vivi_pagina_non_reperita',
                          'attestato_non_pubblicato',
                          'solo_archivio', 'portale_regionale',
                          # v1.21: soglia raggiunta per attestazione ma
                          # reperibilita' NON accertata per ostacolo di accesso.
                          # Separa la constatazione dalla mancata verifica.
                          'non_verificato',
                          'nessuno'},
    'piano_tipo_documento': {'piano_completo', 'piano_speditivo', 'estratto_sintesi',
                             'piano_stralcio_per_rischio', 'settoriale_multiplo',
                             'non_determinabile'},
    'cartografie_stato': {'nessuna', 'pubblicate', 'citate_non_pubblicate',
                          'interattive', 'misto', 'non_censibili',
                          # v1.12: le cartografie esistono ma non sono isolabili
                          # (figure in un PDF unico, tavole dentro archivi)
                          'esistenti_non_isolabili'},
    'materiali_comunicativi': {'si', 'no', 'nr'},
    'materiali_livello': {'opuscolo_dedicato', 'pagina_web_divulgativa',
                          'modulistica_autoprotezione',
                          'pieghevole_template_sovracomunale', 'nessuno'},
    'materiali_ambito': {'piano_generale', 'per_evento', 'per_rischio',
                         'non_applicabile'},
    'impegno_inclusivo': {'si', 'no', 'nr'},
    # v1.1: l'impegno non e' solo consiliare
    'impegno_tipo': {'atto_indirizzo', 'progetto_finanziato', 'convenzione',
                     'nessuno'},
    # v1.0: ammette 'parziale', che il pilota indica come caso modale
    'coordinamento_locale': {'si', 'parziale', 'no', 'nr'},
    'censimento_persone': {'si', 'no', 'nr'},
    'censimento_tipo': {'banca_dati', 'auto_mappatura', 'misto',
                        'segnalazione_mono_rischio', 'acquisto_deliberato',
                        'nessuno', ''},   # v1.12: mancava il valore vuoto
    'coinvolgimento_evidenza_forza': {'atto', 'piano_capitolo_redazione',
                                      'comunicato_comunale', 'stampa', 'nessuna'},
    'coinvolgimento_fonte_tipo': {'delibera', 'news_comunale', 'verbale', 'stampa',
                                  'sito_associazione', 'altro', 'nessuna', ''},
    'delibera_stato': {'letta', 'reperita_non_estraibile', 'bloccata_da_waf',
                       # v1.13: l'atto esiste ma sta su un host il cui robots.txt
                       # lo esclude. Non si aggira: si registra.
                       'bloccata_da_robots',
                       # v1.16: gli estremi dell'atto sono noti ma il documento non
                       # si e' potuto recuperare. Il MECCANISMO sta in
                       # ostacoli_tecnici (http_5xx, spa_javascript, robots_blocco):
                       # serve per non far passare per `non_reperibile`, che per R4
                       # suona come trasparenza carente, un atto che invece esiste
                       # ed e' attestato. Casi d'origine: Piacenza (portale 503),
                       # Ferrara (portale a portlet JavaScript).
                       'attestata_non_raggiungibile',
                       'non_reperibile', 'non_cercata'},
    'confidenza': {'alta', 'media', 'bassa'},
    'piano_anno_incerto': {'si', 'no'},
    # v1.0: 'frontespizio' e 'metadati_pdf' rimossi (richiedono di aprire il PDF,
    # vietato da R1). Riservati alla Fase 2.
    'piano_anno_fonte': {'delibera', 'titolo_piano', 'titolo_file',
                         'dichiarazione_in_pagina', 'data_pubblicazione_pagina',
                         'non_determinabile', ''},
}

# campi introdotti dalla v1.0: assenti nei JSON del pilota, che va integrato
CAMPI_V1 = ['piano_reperimento', 'piano_tipo_documento', 'piano_anno_incerto',
            'coinvolgimento_evidenza_forza',
            'piano_n_fascicoli', 'cartografie_stato', 'impegno_inclusivo',
            'impegno_tipo', 'materiali_livello', 'materiali_ambito',
            'coordinamento_componenti', 'ostacoli_tecnici']


def leggi_frame():
    with io.open(FRAME, encoding='utf-8-sig') as fh:
        return {r['id_comune']: r for r in csv.DictReader(fh, delimiter=';')}


def leggi_json(cartella):
    out = {}
    for p in sorted(glob.glob(os.path.join(cartella, '*.json'))):
        try:
            with io.open(p, encoding='utf-8') as fh:
                d = json.load(fh)
        except Exception as e:
            print('  [ERRORE JSON] %s: %s' % (os.path.basename(p), e))
            continue
        cid = str(d.get('id_comune', '')).zfill(6)
        if not cid.strip('0'):
            print('  [ERRORE] %s: id_comune mancante' % os.path.basename(p))
            continue
        out[cid] = d
    return out


# Indicazioni operative: firmate il 10/03/2025, in G.U. il 22/03/2025.
# La soglia adottata e' la pubblicazione in Gazzetta.
SOGLIA_DATA = '2025-03-22'


def derivati(d):
    """Campi calcolati, non codificati a mano."""
    # v1.4: se la data esatta della delibera e' nota, decide lei. Calcolare
    # sull'anno mandava tutti i piani del 2025 in '2025_indeterminato',
    # cancellando la distinzione nell'anno in cui e' piu' informativa.
    data = str(d.get('piano_data_approvazione', '')).strip()
    anno = str(d.get('piano_anno', '')).strip()
    prepost = ''
    if len(data) == 10 and data[4] == '-':
        prepost = 'pre' if data < SOGLIA_DATA else 'post'
    elif not anno or anno in ('s.d.', 'None'):
        prepost = ''
    else:
        try:
            a = int(anno[:4])
            if a < SOGLIA_ANNO:
                prepost = 'pre'
            elif a > SOGLIA_ANNO:
                prepost = 'post'
            else:
                prepost = '2025_indeterminato'
        except ValueError:
            prepost = ''
    try:
        c = int(d.get('coinvolgimento_disabili', 0) or 0)
    except (ValueError, TypeError):
        c = 0
    return {
        'piano_pre_post_2025': prepost,
        # binarizzazione a posteriori della scala ordinale: 0-1 -> no, 2-3 -> si
        'coinvolgimento_binario': 'si' if c >= 2 else 'no',
    }


def qa(riga, errori, avvisi):
    cid, com = riga['id_comune'], riga['comune']

    def err(m):
        errori.append('%s %s: %s' % (cid, com, m))

    def avv(m):
        avvisi.append('%s %s: %s' % (cid, com, m))

    # enum
    for campo, valori in ENUM.items():
        v = (riga.get(campo) or '').strip()
        if campo in ('piano_anno_fonte',) and v == '':
            continue
        if v and v not in valori:
            err('%s = "%s" non ammesso' % (campo, v))

    # scala coinvolgimento
    try:
        c = int(riga.get('coinvolgimento_disabili') or 0)
        if c not in (0, 1, 2, 3):
            err('coinvolgimento_disabili = %s fuori scala 0-3' % c)
    except (ValueError, TypeError):
        err('coinvolgimento_disabili non numerico')
        c = 0

    # R3: ogni codice > 0 richiede prova
    if c > 0:
        if not (riga.get('coinvolgimento_url') or '').strip():
            err('coinvolgimento_disabili = %d senza URL (viola R3)' % c)
        if not (riga.get('coinvolgimento_evidenza') or '').strip():
            err('coinvolgimento_disabili = %d senza citazione (viola R3)' % c)
    if (riga.get('materiali_comunicativi') or '') == 'si' and not (riga.get('materiali_url') or '').strip():
        err('materiali_comunicativi = si senza URL (viola R3)')

    # coerenza interna
    if riga.get('piano_presente') in ('no', 'nr') and (riga.get('piano_url') or '').strip():
        err('piano_presente = %s ma piano_url valorizzato' % riga['piano_presente'])
    if riga.get('piano_presente') == 'si' and not (riga.get('piano_url') or '').strip():
        err('piano_presente = si senza piano_url')
    if riga.get('piano_presente') == 'si' and not (riga.get('piano_anno') or '').strip():
        avv('piano presente ma anno non determinato')

    # anno plausibile
    anno = (riga.get('piano_anno') or '').strip()
    if anno and anno not in ('s.d.',):
        try:
            a = int(anno[:4])
            if not (2000 <= a <= 2026):
                err('piano_anno = %s fuori range 2000-2026' % anno)
        except ValueError:
            err('piano_anno = "%s" non interpretabile' % anno)

    # R4 / tracciabilita
    if riga.get('piano_presente') == 'nr' and not (riga.get('note') or '').strip():
        avv('esito nr senza note sulle query effettuate (viola R5)')
    if not (riga.get('data_accesso') or '').strip():
        err('data_accesso mancante (viola R7)')

    # v1.0: vincolo critico su piano_anno_incerto.
    # data_pubblicazione_pagina non basta mai a produrre 'post' o '2025_indeterminato'
    if (riga.get('piano_anno_fonte') == 'data_pubblicazione_pagina'
            and riga.get('piano_pre_post_2025') in ('post', '2025_indeterminato')
            and riga.get('piano_anno_incerto') != 'si'):
        err('anno da data_pubblicazione_pagina produce "%s": serve s.d. + '
            'piano_anno_incerto = si' % riga.get('piano_pre_post_2025'))

    # v1.4: con fonte 'delibera' la data esatta va compilata, altrimenti
    # si perde la distinzione pre/post per i piani del 2025
    if (riga.get('piano_anno_fonte') == 'delibera'
            and not (riga.get('piano_data_approvazione') or '').strip()):
        avv('fonte = delibera senza piano_data_approvazione: '
            'pre/post 2025 resta approssimato all\'anno')
    if riga.get('piano_pre_post_2025') == '2025_indeterminato':
        avv('piano del 2025 senza data esatta -> determinare la data della '
            'delibera, e\' la variabile indipendente centrale')

    # v1.0: coerenza anno / fonte
    if (riga.get('piano_anno') or '').strip() in ('s.d.', '') and riga.get('piano_presente') == 'si':
        if riga.get('piano_anno_fonte') not in ('non_determinabile', ''):
            avv('anno non determinato ma piano_anno_fonte = "%s"'
                % riga.get('piano_anno_fonte'))

    # v1.0: un documento solo in archivio non e' un piano pubblicato
    if riga.get('piano_reperimento') == 'solo_archivio' and riga.get('piano_presente') == 'si':
        err('piano_reperimento = solo_archivio impone piano_presente = nr')

    # v1.0: il piano speditivo non puo' avere confidenza alta
    if riga.get('piano_tipo_documento') == 'piano_speditivo' and riga.get('confidenza') == 'alta':
        err('piano_speditivo: confidenza non puo superare "media"')

    # v1.0: impegno/coordinamento dichiarati richiedono prova (R3)
    if riga.get('impegno_inclusivo') == 'si' and not (riga.get('impegno_url') or '').strip():
        err('impegno_inclusivo = si senza URL (viola R3)')
    if riga.get('impegno_inclusivo') == 'si' and riga.get('impegno_tipo') in (None, '', 'nessuno'):
        err('impegno_inclusivo = si senza impegno_tipo')
    if riga.get('coordinamento_locale') == 'parziale' and not (riga.get('coordinamento_componenti') or '').strip():
        err('coordinamento parziale senza componenti specificate')

    # v1.1: 'nessuno' e' un valore legittimo e non attiva il ritentativo
    ost = (riga.get('ostacoli_tecnici') or '').strip()
    # v1.7: 'spa_javascript_risolto' e' un ostacolo superato: non si ritenta
    if ost and ost not in ('nessuno', 'spa_javascript_risolto'):
        avv('ostacoli tecnici (%s) -> ritentare a distanza di giorni' % ost)

    # v1.0: campi introdotti dopo il pilota e rimasti vuoti
    mancanti = [c for c in CAMPI_V1 if not str(riga.get(c, '')).strip()]
    if mancanti and riga.get('stato_codifica') != 'da_fare':
        avv('campi v1.0 non compilati: %s' % ', '.join(mancanti))

    # v1.9: la forza 'atto' presuppone che l'atto sia stato letto
    if (riga.get('coinvolgimento_evidenza_forza') == 'atto'
            and riga.get('delibera_stato') not in ('letta', '', None)):
        avv('evidenza dichiarata "atto" ma delibera_stato = "%s"'
            % riga.get('delibera_stato'))
    # v1.9: lo zero e' documentato solo se l'istruttoria e' stata letta
    if (str(riga.get('coinvolgimento_disabili')) == '0'
            and riga.get('delibera_stato') == 'letta'
            and not (riga.get('soggetti_consultati') or '').strip()):
        avv('delibera letta ma soggetti_consultati vuoto: lo zero resta '
            'osservato, non documentato')

    # casi da rimandare allo Stadio 3
    if riga.get('confidenza') == 'bassa':
        avv('confidenza bassa -> verifica obbligatoria')
    if riga.get('piano_presente') in ('no', 'nr') and riga.get('classe_demografica') in ('>250k', '100-250k'):
        avv('capoluogo grande senza piano reperibile -> ricontrollare')


def main():
    strict = '--strict' in sys.argv
    frame = leggi_frame()
    print('Frame: %d comuni' % len(frame))

    print('Lettura raccolta/ ...')
    racc = leggi_json(RACCOLTA)
    print('  %d file' % len(racc))
    ver = {}
    if os.path.isdir(VERIFICA):
        print('Lettura verifica/ ...')
        tutti = leggi_json(VERIFICA)
        # ⚠️ `verifica/` contiene DUE cose diverse, e solo una va fusa nel dataset:
        #   - i record dello Stadio 3, che CORREGGONO la prima codifica e quindi
        #     hanno legittimamente la precedenza;
        #   - la DOPPIA CODIFICA CIECA (`coder` che inizia per `doppia`), che e'
        #     una misura INDIPENDENTE dello stesso comune, serve solo a calcolare
        #     il kappa in `affidabilita.py` e NON deve entrare nel censimento.
        # Fonderla significherebbe sovrascrivere in silenzio i valori arbitrati
        # con quelli del secondo codificatore, rendendo `censimento_fase1.csv` un
        # ibrido di due codifiche. Accaduto davvero: prima di questo filtro il CSV
        # dava Catania come `attestato_non_pubblicato`, Catanzaro come
        # `documenti_vivi_pagina_non_reperita` e Avellino come
        # `dominio_esterno_non_collegato` - tutti valori della doppia codifica che
        # nessun JSON di `raccolta/` conteneva.
        doppie = sorted(c for c, d in tutti.items()
                        if str(d.get('coder', '')).startswith('doppia'))
        ver = {c: d for c, d in tutti.items() if c not in doppie}
        print('  %d file, di cui %d di doppia codifica ESCLUSI dal censimento'
              % (len(tutti), len(doppie)))
        if doppie:
            print('  (doppia codifica: %s -> solo per scripts/affidabilita.py)'
                  % ' '.join(doppie))

    ignoti = [c for c in racc if c not in frame]
    if ignoti:
        print('  [ERRORE] id_comune non nel frame: %s' % ignoti)

    righe, errori, avvisi = [], [], []
    for cid, f in sorted(frame.items(), key=lambda kv: (kv[1]['regione'], kv[1]['comune'])):
        # la verifica, se presente, ha la precedenza sulla raccolta
        d = dict(racc.get(cid, {}))
        d.update({k: v for k, v in ver.get(cid, {}).items() if v not in (None, '')})

        riga = {k: f[k] for k in CAMPI_FRAME}
        for k in CAMPI_CODIFICA:
            v = d.get(k, '')
            if isinstance(v, (list, dict)):
                v = json.dumps(v, ensure_ascii=False)
            riga[k] = '' if v is None else v
        riga.update(derivati(d))
        riga['stato_codifica'] = ('verificato' if cid in ver
                                  else 'codificato' if cid in racc
                                  else 'da_fare')
        riga.update(derivati(d))
        if riga['stato_codifica'] != 'da_fare':
            qa(riga, errori, avvisi)
        righe.append(riga)

    campi = CAMPI_FRAME + CAMPI_CODIFICA + CAMPI_DERIVATI
    with io.open(OUT, 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.DictWriter(fh, fieldnames=campi, delimiter=';', lineterminator='\n', extrasaction='ignore')
        w.writeheader()
        w.writerows(righe)

    fatte = [r for r in righe if r['stato_codifica'] != 'da_fare']
    print('\n--- Avanzamento ---')
    print('  codificati: %d / %d' % (len(fatte), len(righe)))

    if fatte:
        print('\n--- Descrittive sui codificati ---')
        for campo in ('piano_presente', 'piano_reperimento', 'piano_tipo_documento',
                      'piano_pre_post_2025', 'coinvolgimento_disabili',
                      'coinvolgimento_binario', 'impegno_inclusivo',
                      'materiali_comunicativi', 'materiali_livello',
                      'coordinamento_locale', 'censimento_persone',
                      'coinvolgimento_evidenza_forza', 'confidenza'):
            c = Counter(str(r.get(campo, '')) for r in fatte)
            print('  %-24s %s' % (campo, dict(sorted(c.items()))))

    print('\n--- QA: %d errori, %d avvisi ---' % (len(errori), len(avvisi)))
    for e in errori:
        print('  [ERR] %s' % e)
    for a in avvisi:
        print('  [AVV] %s' % a)

    print('\nScritto: %s' % OUT)
    if strict and errori:
        sys.exit(1)


if __name__ == '__main__':
    main()
