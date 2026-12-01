# -*- coding: utf-8 -*-
"""Controllo di schema delle codifiche di Fase 2 alla v0.7 (fase2/codifica_v07/).

Uso: python -I scripts/fase2_valida_v07.py [Comune ...]
Senza argomenti controlla tutti i file. Stampa una riga per difetto ed esce con 1 se ce ne sono.
Controlla la forma (campi, valori ammessi, citazioni presenti), non i giudizi.
"""
import glob
import io
import json
import os
import sys

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fase2', 'codifica_v07')
OB = ['ob_accessibilita_informazioni', 'ob_applicabilita_misure',
      'ob_sistemazione_alloggiativa', 'ob_continuita_terapeutica']
REQ = ['req_coordinamento', 'req_reti_supporto', 'req_dati', 'req_censimento_risorse',
       'req_informazione_sul_piano', 'req_piano_comunicazione',
       'req_formazione_esercitazioni', 'req_valutazione_necessita', 'req_caregiver']
FMT = ['fmt_lis', 'fmt_sottotitoli', 'fmt_caa', 'fmt_easy_to_read', 'fmt_braille',
       'fmt_lingua_straniera', 'fmt_pittogrammi', 'fmt_segnale_sonoro']
TIPI = ['tipo_motoria', 'tipo_uditiva', 'tipo_visiva', 'tipo_intellettiva', 'tipo_sanitaria']
RADICE = {'comune', 'codificatore', 'data_codifica', 'codebook_versione', 'fase2_eleggibile',
          'fonte_contenuto', 'obiettivi', 'requisiti', 'componenti_decreto_nominate',
          'misure_generiche_su_requisiti', 'formati', 'tipi_disabilita', 'confidenza',
          'da_riaprire', 'ostacoli_tecnici', 'note'}
CODICI = {0, 1, 2, 3, 'nr'}
VFMT = {'prescritto_attuato', 'prescritto', 'previsto_futuro', 'assente', 'nr'}
ELEGG = {'si', 'no_non_pubblicato', 'no_non_estraibile', 'no_parziale'}
FONTE = {'piano_completo', 'piano_parziale', 'dispositivo_delibera', 'estratto'}


def controlla(p):
    dif = []
    try:
        d = json.load(io.open(p, encoding='utf-8'))
    except Exception as e:
        return ['illeggibile: %r' % e]
    for k in sorted(RADICE - set(d)):
        dif.append('manca il campo %s' % k)
    for k in sorted(set(d) - RADICE):
        dif.append('campo fuori schema: %s' % k)
    if d.get('fase2_eleggibile') not in ELEGG:
        dif.append('fase2_eleggibile = %r' % d.get('fase2_eleggibile'))
    if d.get('fonte_contenuto') not in FONTE:
        dif.append('fonte_contenuto = %r' % d.get('fonte_contenuto'))
    if d.get('confidenza') not in {'alta', 'media', 'bassa'}:
        dif.append('confidenza = %r' % d.get('confidenza'))
    for gruppo, campi in (('obiettivi', OB), ('requisiti', REQ)):
        g = d.get(gruppo) or {}
        for k in sorted(set(g) - set(campi)):
            dif.append('%s: campo fuori schema %s' % (gruppo, k))
        for k in campi:
            v = g.get(k)
            if not isinstance(v, dict):
                dif.append('%s.%s mancante' % (gruppo, k))
                continue
            if set(v) != {'codice', 'motivo', 'citazioni'}:
                dif.append('%s.%s chiavi %s' % (gruppo, k, sorted(v)))
            c = v.get('codice')
            if c not in CODICI or isinstance(c, bool):
                dif.append('%s.%s codice = %r' % (gruppo, k, c))
            if not str(v.get('motivo') or '').strip():
                dif.append('%s.%s senza motivo' % (gruppo, k))
            cit = v.get('citazioni')
            if not isinstance(cit, list):
                dif.append('%s.%s citazioni non e\' una lista' % (gruppo, k))
            elif c in (1, 2, 3) and not cit:
                dif.append('%s.%s codice %s senza citazioni' % (gruppo, k, c))
            else:
                for x in cit:
                    if not isinstance(x, dict) or 'pagina' not in x or not str(x.get('testo') or '').strip():
                        dif.append('%s.%s citazione senza pagina o testo' % (gruppo, k))
                        break
    f = d.get('formati') or {}
    for k in FMT:
        if f.get(k) not in VFMT:
            dif.append('formati.%s = %r' % (k, f.get(k)))
    for k in sorted(set(f) - set(FMT)):
        dif.append('formati: campo fuori schema %s' % k)
    t = d.get('tipi_disabilita') or {}
    for k in TIPI:
        if t.get(k) not in CODICI or isinstance(t.get(k), bool):
            dif.append('tipi_disabilita.%s = %r' % (k, t.get(k)))
    for k in sorted(set(t) - set(TIPI)):
        dif.append('tipi_disabilita: campo fuori schema %s' % k)
    for k, hi in (('componenti_decreto_nominate', None), ('misure_generiche_su_requisiti', 9)):
        v = d.get(k)
        if not isinstance(v, int) or isinstance(v, bool) or v < 0 or (hi is not None and v > hi):
            dif.append('%s = %r' % (k, v))
    if not isinstance(d.get('da_riaprire'), list):
        dif.append('da_riaprire non e\' una lista')
    if d.get('fase2_eleggibile', 'si') != 'si':
        cod = [v.get('codice') for g in ('obiettivi', 'requisiti') for v in (d.get(g) or {}).values()
               if isinstance(v, dict)]
        if any(c != 'nr' for c in cod):
            dif.append('non eleggibile ma con codici diversi da nr (R11)')
    return dif


def main(argv):
    if argv:
        files = [os.path.join(DIR, a if a.endswith('.json') else a + '.json') for a in argv]
    else:
        files = sorted(glob.glob(os.path.join(DIR, '*.json')))
    tot = 0
    for p in files:
        for x in controlla(p):
            print('%s: %s' % (os.path.basename(p), x))
            tot += 1
    print('%d file, %d difetti' % (len(files), tot))
    return 1 if tot else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
