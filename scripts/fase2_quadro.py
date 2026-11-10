# -*- coding: utf-8 -*-
"""Rigenera il quadro d'insieme dei comuni codificati in Fase 2 da
`fase2/codifica/*.json`. GENERATO: non si modifica a mano.

Uso:  python -I scripts/fase2_quadro.py
"""
import glob
import io
import json
import os
import sys

FUORI = os.path.join('fase2', 'QUADRO_codifica.md')
REQ = ['req_coordinamento', 'req_reti_supporto', 'req_dati',
       'req_censimento_risorse', 'req_informazione_sul_piano',
       'req_piano_comunicazione', 'req_formazione_esercitazioni',
       'req_valutazione_necessita',
       # ⚠️ Nono requisito dalla v0.7: il decreto nomina i caregiver sei
       # volte in quattro disposizioni e ne definisce la figura nel
       # glossario. La v0.6 lo teneva fuori dalla somma dichiarandolo
       # extra-decreto, e quell'errore sottostimava ogni comune.
       'req_caregiver']
OB = ['ob_accessibilita_informazioni', 'ob_applicabilita_misure',
      'ob_sistemazione_alloggiativa', 'ob_continuita_terapeutica']
FMT = ['fmt_lis', 'fmt_sottotitoli', 'fmt_caa', 'fmt_easy_to_read',
       'fmt_braille', 'fmt_lingua_straniera', 'fmt_pittogrammi',
       'fmt_segnale_sonoro']
TIPI = ['tipo_motoria', 'tipo_uditiva', 'tipo_visiva', 'tipo_intellettiva',
        'tipo_sanitaria']


def codice(d, gruppo, campo):
    v = (d.get(gruppo) or {}).get(campo)
    if isinstance(v, dict):
        return v.get('codice')
    return v


def somma(valori):
    """Somma non pesata, con nr esclusi e il denominatore dichiarato.
    ⚠️ Un nr non e' uno zero: sommarlo come zero attribuirebbe al comune un
    deficit che e' nostro (R11). Si somma su cio' che e' codificato e si
    dichiara su quanti campi."""
    n = [v for v in valori if isinstance(v, int)]
    return (sum(n), len(n)) if n else (None, 0)


def main():
    rec = []
    for p in sorted(glob.glob(os.path.join('fase2', 'codifica', '*.json'))):
        try:
            rec.append(json.load(io.open(p, encoding='utf-8')))
        except Exception as e:
            print('[ILLEGGIBILE] %s: %r' % (p, e))
    if not rec:
        print('nessun record in fase2/codifica/')
        return 1

    r = []
    w = r.append
    w('# Quadro della codifica di Fase 2')
    w('')
    w('**GENERATO** da `scripts/fase2_quadro.py`: non si modifica a mano, '
      'si modificano i JSON in `fase2/codifica/` e si rigenera.')
    w('')
    w('Comuni codificati: **%d**.' % len(rec))
    w('')
    w('> ⚠️ **La somma e\' non pesata e i `nr` sono esclusi, non contati '
      'come zero.** Un `nr` dice che non abbiamo guardato, non che il comune')
    w('> non ha fatto: sommarlo come zero gli attribuirebbe un deficit '
      'nostro, che e\' R11. La colonna `su` dichiara su quanti campi la')
    w('> somma e\' calcolata, e due somme con `su` diverso non sono '
      'confrontabili.')
    w('')
    w('## Requisiti (§5.3), scala 0-3')
    w('')
    intest = ['comune', 'anno', 'p/p', 'F1'] + [
        c.replace('req_', '')[:10] for c in REQ] + ['somma', 'su']
    w('| ' + ' | '.join(intest) + ' |')
    w('|' + '---|' * len(intest))
    for d in sorted(rec, key=lambda x: -(somma([codice(x, 'requisiti', c)
                                                for c in REQ])[0] or -1)):
        v = [codice(d, 'requisiti', c) for c in REQ]
        s, n = somma(v)
        w('| %s | %s | %s | %s | %s | %s | %s |' % (
            d.get('comune'), d.get('piano_anno'),
            (d.get('piano_pre_post_2025') or '')[:4],
            d.get('coinvolgimento_disabili_fase1'),
            ' | '.join(str(x) for x in v),
            ('**%d**' % s) if s is not None else '-', n))
    w('')
    w('## Obiettivi (§5.2), scala 0-3')
    w('')
    intest = ['comune'] + [c.replace('ob_', '')[:12] for c in OB] + ['somma']
    w('| ' + ' | '.join(intest) + ' |')
    w('|' + '---|' * len(intest))
    for d in sorted(rec, key=lambda x: x.get('comune') or ''):
        v = [codice(d, 'obiettivi', c) for c in OB]
        s, n = somma(v)
        w('| %s | %s | %s |' % (d.get('comune'),
                                ' | '.join(str(x) for x in v),
                                ('**%d**' % s) if s is not None else '-'))
    w('')
    w('## Formati accessibili (§5.4)')
    w('')
    w('`pr` = prescritto · `pa` = prescritto_attuato · `as` = assente · '
      '`nr` = non rilevato')
    w('')
    breve = {'prescritto': 'pr', 'prescritto_attuato': 'pa',
             'previsto_futuro': 'pf', 'assente': 'as', 'nr': 'nr'}
    intest = ['comune'] + [c.replace('fmt_', '')[:9] for c in FMT] + ['n. pr']
    w('| ' + ' | '.join(intest) + ' |')
    w('|' + '---|' * len(intest))
    for d in sorted(rec, key=lambda x: x.get('comune') or ''):
        f = d.get('formati') or {}
        v = [breve.get(f.get(c), '?') for c in FMT]
        w('| %s | %s | %d |' % (d.get('comune'), ' | '.join(v),
                                sum(1 for x in v if x in ('pr', 'pa'))))
    w('')
    w('## Tipi di disabilita (§5.4-bis), scala 0-3')
    w('')
    intest = ['comune'] + [c.replace('tipo_', '')[:11] for c in TIPI] + [
        'somma', 'nominati']
    w('| ' + ' | '.join(intest) + ' |')
    w('|' + '---|' * len(intest))
    for d in sorted(rec, key=lambda x: x.get('comune') or ''):
        v = [(d.get('tipi_disabilita') or {}).get(c) for c in TIPI]
        s, n = somma(v)
        nom = sum(1 for x in v if isinstance(x, int) and x > 0)
        w('| %s | %s | %s | %d |' % (
            d.get('comune'), ' | '.join(str(x) for x in v),
            ('**%d**' % s) if s is not None else '-', nom))
    w('')
    w('## Qualita della codifica')
    w('')
    w('| comune | pagine | copertura sonda | confidenza | template |')
    w('|---|---|---|---|---|')
    for d in sorted(rec, key=lambda x: x.get('comune') or ''):
        pt = d.get('pagine_totali') or 0
        pi = d.get('pagine_intercettate_sonda') or 0
        w('| %s | %d | %s | %s | %s |' % (
            d.get('comune'), pt,
            ('%.0f%%' % (100.0 * pi / pt)) if pt else '-',
            d.get('confidenza'), d.get('testo_da_template')))
    w('')

    io.open(FUORI, 'w', encoding='utf-8', newline='\n').write(
        '\n'.join(r) + '\n')
    sys.stdout.buffer.write(('Scritto: %s (%d comuni)\n'
                             % (FUORI, len(rec))).encode('utf-8', 'replace'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
