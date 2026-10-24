# -*- coding: utf-8 -*-
"""
Stadio 4c - OCR delle scansioni gia' acquisite.

Prende i documenti che `fase2_accessibilita.py` ha misurato come scansioni
(`testo_estraibile = no_scansione`) e ne produce il testo con l'OCR di
Windows (`scripts/ocr.ps1`). **Non tocca la rete:** lavora sui file che
abbiamo gia' su disco, quindi non c'e' robots.txt da verificare ne' pause da
rispettare. Gli atti da scaricare sono invece in `ocr_delibere.py`.

Il testo finisce in un file **affiancato** al documento,
`<documento>.ocr.txt`, dove `fase2_accessibilita.py` lo trova da se'.

⚠️ **L'OCR non migliora l'accessibilita' del documento del comune, e non deve
farlo nei nostri numeri.** Un piano in scansione resta inaccessibile a uno
screen reader: il lettore di schermo di un cittadino non ha il nostro OCR.
Il testo serve a NOI per leggere il contenuto; `testo_estraibile` resta
`no_scansione`, e la colonna `testo_da_ocr` dice che il contenuto l'abbiamo
letto per questa via. Confondere le due cose attribuirebbe al comune
un'accessibilita' che gli abbiamo costruito noi -- R11 col segno invertito.

⚠️ **E il testo OCR non si cita alla lettera.** Sbaglia su nomi propri, cifre
e parti manoscritte: nel collaudo «Polizia Municipale» e' uscito «Polizia
IMIunicipale» e un numero di telefono era inventato per meta'. Serve a
trovare dove guardare, non a riempire le virgolette di una citazione.

Uso:
    python -I scripts/ocr_scansioni.py --dry-run     # elenco, non esegue
    python -I scripts/ocr_scansioni.py               # OCR di cio' che manca
    python -I scripts/ocr_scansioni.py --rifai       # anche di cio' che c'e'
    python -I scripts/ocr_scansioni.py --max-pagine 40
"""
import csv
import glob
import io
import os
import subprocess
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PS1 = os.path.join(BASE, 'scripts', 'ocr.ps1')
OUT = os.path.join(BASE, 'log', 'ocr_scansioni.md')
# Quante pagine al massimo per documento. Il tetto esiste perche' il costo e'
# per pagina e una scansione di 288 pagine da sola vale un terzo del lavoro;
# ma un tetto basso taglia il documento in silenzio, percio' il referto dice
# sempre quante pagine sono state lette su quante.
MAX_PAGINE = 400


def scansioni(sorgenti):
    """[(comune, percorso, pagine)] dai referti di accessibilita'."""
    casi, visti = [], set()
    for referto in sorgenti:
        p = os.path.join(BASE, 'fase2', referto)
        if not os.path.isfile(p):
            continue
        cartella = ('materiali' if 'materiali' in referto else 'piani')
        with io.open(p, encoding='utf-8-sig') as fh:
            for r in csv.DictReader(fh, delimiter=';'):
                # ⚠️ `no_mojibake` (voce 41) e' un candidato all'OCR esattamente
                # come `no_scansione`: in entrambi i casi il documento non e'
                # leggibile dal livello testuale e i glifi sono sulla pagina.
                # Senza questa riga il file con i font privi di ToUnicode
                # restava fuori dall'OCR e quindi non letto da nessuno, che e'
                # il modo in cui il difetto 41 sarebbe sopravvissuto alla
                # propria correzione.
                if r['testo_estraibile'] not in ('no_scansione',
                                                 'no_mojibake'):
                    continue
                trovati = glob.glob(os.path.join(BASE, cartella, '*',
                                                 r['file']))
                trovati += glob.glob(os.path.join(BASE, cartella, '*', '*',
                                                  r['file']))
                if not trovati:
                    continue
                percorso = trovati[0]
                # ⚠️ `no_scansione` in `accessibilita.csv` non significa solo
                # «e' una scansione»: vale anche per una pagina HTML senza
                # testo sufficiente. E' un'etichetta per due cose, come
                # `pdf_taggato` (voce 29), e il dry-run l'ha mostrata
                # proponendo l'OCR di 16 pagine HTML di Taranto, Savona e
                # Venezia. Qui si decide dal contenuto, non dalla colonna.
                try:
                    with io.open(percorso, 'rb') as g:
                        if g.read(4) != b'%PDF':
                            continue
                except OSError:
                    continue
                if percorso in visti:
                    continue
                visti.add(percorso)
                casi.append((r['comune'], percorso, int(r['pagine'] or 0)))
    return casi


def ocr(pdf, dest, pagine):
    r = subprocess.run(
        ['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass',
         '-File', PS1, '-In', pdf, '-Out', dest, '-MaxPagine', str(pagine)],
        capture_output=True, text=True, timeout=3600)
    if os.path.isfile(dest):
        with io.open(dest, encoding='utf-8', errors='replace') as fh:
            return fh.read(), ''
    return '', (r.stderr or r.stdout or 'nessun file prodotto').strip()[:200]


def main():
    dry = '--dry-run' in sys.argv
    rifai = '--rifai' in sys.argv
    tetto = MAX_PAGINE
    if '--max-pagine' in sys.argv:
        tetto = int(sys.argv[sys.argv.index('--max-pagine') + 1])

    casi = scansioni(('accessibilita.csv', 'accessibilita_materiali.csv'))
    print('%d scansioni, %d pagine in tutto'
          % (len(casi), sum(p for _, _, p in casi)))

    righe = ['# OCR delle scansioni acquisite', '',
             'Generato da `scripts/ocr_scansioni.py`. Nessuna richiesta di '
             'rete: lavora sui file gia' + chr(39) + ' su disco.', '',
             '> ⚠️ Il testo OCR serve a **leggere** il contenuto, non a '
             'citarlo: sbaglia su nomi propri, cifre e parti manoscritte. E '
             '**non** migliora l' + chr(39) + 'accessibilita' + chr(39) +
             ' del documento del comune, '
             'che per uno screen reader resta una scansione.', '',
             '| Comune | documento | pagine | lette | caratteri | esito |',
             '|---|---|---|---|---|---|']
    fatti = saltati = falliti = 0
    for comune, percorso, pagine in casi:
        dest = percorso + '.ocr.txt'
        nome = os.path.basename(percorso)
        if os.path.isfile(dest) and not rifai:
            saltati += 1
            continue
        lette = min(pagine, tetto) if pagine else tetto
        if dry:
            print('  [DRY] %-14s %4d pp -> %s' % (comune[:14], lette, nome[:48]))
            continue
        testo, errore = ocr(percorso, dest, lette)
        n = len(testo.strip())
        if n > 200:
            fatti += 1
            esito = 'riuscito'
            print('  OK  %-14s %4d pp  %8d car  %s'
                  % (comune[:14], lette, n, nome[:44]))
        else:
            falliti += 1
            esito = 'senza esito: %s' % (errore or 'testo vuoto')
            print('  !!  %-14s %s  %s' % (comune[:14], esito[:50], nome[:40]))
        righe.append('| %s | `%s` | %d | %d | %d | %s |'
                     % (comune, nome, pagine, lette, n, esito))
        if pagine > tetto:
            righe[-1] = righe[-1].replace(
                '| %s |' % esito,
                '| %s — ⚠️ troncato al tetto di %d pagine |' % (esito, tetto))

    if dry:
        print('\nDry run: niente eseguito.')
        return

    righe += ['', '%d riusciti, %d senza esito, %d gia' % (fatti, falliti,
                                                           saltati)
              + chr(39) + ' presenti e non rifatti.', '',
              'I testi stanno accanto ai documenti come `<documento>.ocr.txt` '
              'e `fase2_accessibilita.py` li usa da se' + chr(39) + ' per la '
              'sonda dei termini, lasciando `testo_estraibile = no_scansione` '
              'perche' + chr(39) + ' il documento del comune resta una '
              'scansione.']
    if not os.path.isdir(os.path.dirname(OUT)):
        os.makedirs(os.path.dirname(OUT))
    with io.open(OUT, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(righe) + '\n')
    print('\nReferto: %s' % OUT)
    print('%d riusciti, %d senza esito, %d saltati' % (fatti, falliti, saltati))


if __name__ == '__main__':
    main()
