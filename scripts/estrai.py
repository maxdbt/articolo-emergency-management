# -*- coding: utf-8 -*-
"""
Stadio 4b - Estrazione degli archivi acquisiti.

Un archivio ZIP e' un documento che abbiamo e non possiamo leggere: il
manifest lo marca `archivio` e la Fase 2 lo salta. Questo script lo apre,
riconosce il formato VERO di ogni file che contiene e registra il contenuto
nel manifest, cosi' che per la Fase 2 quei documenti esistano.

Vale la stessa regola dello scarico: **il formato lo decide il contenuto, non
il nome** (difetti 11, 12, 24-27). Un `.doc` dentro uno ZIP che in realta' e'
un PDF viene salvato come PDF.

Protezioni. Gli archivi sono dati scaricati da terzi e non si aprono con
fiducia: ogni membro con percorso assoluto, lettera di unita' o `..` viene
RIFIUTATO e messo a verbale (zip-slip), ogni archivio viene estratto in una
cartella propria, e valgono i tetti per file e per archivio.

Non si tenta di aprire un `.p7m`: e' un PDF avvolto in una firma CAdES, e
tirarne fuori il documento richiede di interpretare l'ASN.1. Si registra come
`p7m_firmato` e si dichiara, invece di indovinare dove comincia e dove
finisce il PDF dentro la busta.

Uso:
    python -I scripts/estrai.py --dry-run     # elenca cosa farebbe
    python -I scripts/estrai.py               # estrae e aggiorna il manifest
"""
import csv
import hashlib
import io
import os
import re
import sys
import time
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scarica as sc

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(BASE, 'piani', '_manifest.csv')
LOG = os.path.join(BASE, 'log', 'download.log')

TETTO_MEMBRO = sc.TETTO_FILE                  # 150 MB per file estratto
TETTO_ARCHIVIO = 500 * 1024 * 1024            # 500 MB estratti per archivio


def sicuro(nome):
    """Il nome del membro se si puo' estrarre senza uscire dalla cartella,
    altrimenti ''. Non si normalizza un percorso ostile: si rifiuta."""
    if not nome or nome.endswith('/'):
        return ''
    n = nome.replace('\\', '/')
    if n.startswith('/') or re.match(r'^[A-Za-z]:', n):
        return ''
    if any(p in ('..', '') for p in n.split('/')):
        return ''
    return n


def main():
    dry = '--dry-run' in sys.argv
    with io.open(MANIFEST, encoding='utf-8-sig') as fh:
        lettore = csv.DictReader(fh, delimiter=';')
        campi = list(lettore.fieldnames or [])
        righe = list(lettore)

    log, nuove = [], []
    corretti = estratti = rifiutati = firmati = 0

    for r in righe:
        if r['estensione'] != '.zip' or r['esito'] != 'pubblicato':
            continue
        percorso = os.path.join(BASE, r['file'])
        if not os.path.isfile(percorso):
            log.append('ESTRAZIONE: file assente, saltato: %s' % r['file'])
            continue
        with open(percorso, 'rb') as fh:
            dati = fh.read()

        # 1. non e' un archivio, e' un documento che si presentava come tale
        est = sc.dentro_il_contenitore(dati)
        if est:
            nuovo = os.path.splitext(percorso)[0] + est
            print('  OOXML  %s -> %s' % (os.path.basename(r['file']),
                                         os.path.basename(nuovo)))
            if not dry:
                os.replace(percorso, nuovo)
                r['file'] = os.path.relpath(nuovo, BASE).replace('\\', '/')
                r['estensione'] = est
                r['formato'] = 'documento'
            corretti += 1
            continue

        # 2. e' un archivio: si apre in una cartella propria
        cartella = os.path.splitext(percorso)[0] + '_estratto'
        try:
            z = zipfile.ZipFile(percorso)
        except zipfile.BadZipFile:
            log.append('ESTRAZIONE: archivio illeggibile: %s' % r['file'])
            continue
        with z:
            membri = [i for i in z.infolist() if not i.is_dir()]
            totale = sum(i.file_size for i in membri)
            if totale > TETTO_ARCHIVIO:
                log.append('ESTRAZIONE: %s si espande a %.1f MB, oltre il '
                           'tetto per archivio: non estratto'
                           % (r['file'], totale / 1048576.0))
                continue
            if not dry and not os.path.isdir(cartella):
                os.makedirs(cartella)
            print('  %-9s %s (%d voci)' % (r['comune'][:9],
                                           os.path.basename(r['file']),
                                           len(membri)))
            for i in membri:
                n = sicuro(i.filename)
                if not n:
                    rifiutati += 1
                    log.append('ESTRAZIONE RIFIUTATA (percorso ostile) in '
                               '%s: %r' % (r['file'], i.filename))
                    continue
                if i.file_size > TETTO_MEMBRO:
                    log.append('ESTRAZIONE: %s/%s oltre il tetto per file '
                               '(%.1f MB), saltato'
                               % (r['file'], n, i.file_size / 1048576.0))
                    continue
                try:
                    contenuto = z.read(i)
                except (RuntimeError, zipfile.BadZipFile, OSError) as e:
                    log.append('ESTRAZIONE: %s/%s illeggibile: %s'
                               % (r['file'], n, e))
                    continue

                radice = re.sub(r'[^A-Za-z0-9]+', '-',
                                os.path.splitext(os.path.basename(n))[0])
                radice = radice.strip('-')[:60] or 'Documento'
                if n.lower().endswith('.p7m'):
                    # PDF avvolto in una firma CAdES: si conserva e si
                    # dichiara, non si prova a sbustare
                    ext, famiglia = '.p7m', 'firmato'
                    formato = 'p7m_firmato'
                    firmati += 1
                else:
                    ext, famiglia = sc.formato_vero(contenuto, '')
                    formato = (sc.pdf_tipo(contenuto) if ext == '.pdf'
                               else famiglia)
                nome = radice + ext
                dest = os.path.join(cartella, nome)
                k = 2
                while dest in [x['_dest'] for x in nuove]:
                    nome = '%s_%02d%s' % (radice, k, ext)
                    dest = os.path.join(cartella, nome)
                    k += 1
                if not dry:
                    with open(dest, 'wb') as fh:
                        fh.write(contenuto)
                estratti += 1
                nuove.append({
                    '_dest': dest,
                    'id_comune': r['id_comune'], 'comune': r['comune'],
                    'genere': r['genere'],
                    'file': os.path.relpath(dest, BASE).replace('\\', '/'),
                    'titolo': '%s [da %s]' % (os.path.basename(n),
                                              os.path.basename(r['file'])),
                    'url': r['url'], 'url_scaricato': r['url_scaricato'],
                    'ricetta': 'estratto da %s' % os.path.basename(r['file']),
                    'bytes': len(contenuto),
                    'sha256': hashlib.sha256(contenuto).hexdigest(),
                    'formato': formato, 'estensione': ext,
                    'esito': 'pubblicato',
                    'data_download': r['data_download'],
                })

    for x in nuove:
        del x['_dest']

    print()
    print('%d archivi che erano documenti OOXML, rinominati' % corretti)
    print('%d file estratti, di cui %d .p7m firmati (da sbustare a parte)'
          % (estratti, firmati))
    if rifiutati:
        print('%d membri RIFIUTATI per percorso ostile: vedi il log'
              % rifiutati)
    if dry:
        print('\nDry run: niente scritto.')
        return

    unite = sorted(righe + nuove, key=lambda x: (x['id_comune'], x['file']))
    sc.scrivi_csv(MANIFEST, unite, campi)
    with io.open(LOG, 'a', encoding='utf-8') as fh:
        for riga in log:
            fh.write(riga + '\n')
    print('Manifest: %d righe -> %d' % (len(righe), len(unite)))
    print('%d anomalie in log/download.log' % len(log))


if __name__ == '__main__':
    main()
