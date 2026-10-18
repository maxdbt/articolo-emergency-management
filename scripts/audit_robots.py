# -*- coding: utf-8 -*-
"""
Audit di conformita' a robots.txt sui file gia' scaricati.

Nasce da una violazione reale: lo Stadio 4 (scripts/scarica.py) non
controllava robots.txt, e ha scaricato 12 PDF da www.comune.macerata.it, il
cui robots.txt contiene `Disallow: /*.pdf` per `User-agent: *`. Il codebook
prescrive il rispetto di robots.txt; lo script no. Questo audit trova tutti
i casi, non solo quello segnalato.

Per ogni URL del manifest: scarica il robots.txt dell'host, applica le
regole del gruppo `User-agent: *` (piu' quelle dei gruppi che nominano
Claude) e dice se il percorso era consentito.

Uso:
    python -I scripts/audit_robots.py              # referto, non cancella
    python -I scripts/audit_robots.py --rimuovi    # rimuove i file non conformi
"""
import collections
import csv
import io
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(BASE, 'piani', '_manifest.csv')
OUT = os.path.join(BASE, 'log', 'audit_robots.md')
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/124.0 Safari/537.36')
# gruppi che ci riguardano: il generico e quelli che nominano questo client
NOSTRI = ('*', 'claudebot', 'anthropic-ai', 'claude-web', 'claude-searchbot')


def scarica_robots(host):
    for schema in ('https', 'http'):
        try:
            req = urllib.request.Request(
                '%s://%s/robots.txt' % (schema, host),
                headers={'User-Agent': UA, 'From': 'max.dbt@gmail.com'})
            with urllib.request.urlopen(req, timeout=30) as r:
                if r.status != 200:
                    continue
                ct = (r.headers.get('Content-Type') or '').lower()
                testo = r.read(300 * 1024).decode('utf-8', 'replace')
                # Un robots.txt servito come pagina HTML non contiene regole
                # valide. L'RFC 9309 prescrive di interpretare ciò che è
                # interpretabile: da una pagina HTML non si ricava alcuna
                # direttiva, quindi nessuna restrizione. Rifiutare equivarrebbe
                # a inventare un divieto che il comune non ha espresso.
                if 'html' in ct or testo.lstrip()[:1] == '<':
                    return '', 'robots.txt servito come HTML: nessuna regola valida'
                return testo, ''
        except urllib.error.HTTPError as e:
            # RFC 9309 §2.3.1.3 «Unavailable»: con uno stato 4xx il file e'
            # indisponibile e il crawler PUO' accedere alle risorse. Vale per il
            # 404 e vale per il 403, che e' il comportamento normale di un
            # bucket S3 o di un CDN, non una scelta del comune.
            # Eccezione: il 429 e' una richiesta di rallentare, non un permesso.
            if e.code == 429:
                return None, 'HTTP 429 sul robots.txt: rallentare, non procedere'
            if 400 <= e.code < 500:
                return '', 'robots.txt indisponibile (HTTP %s): RFC 9309, consentito' % e.code
            # §2.3.1.4 «Unreachable»: con uno stato 5xx si assume il divieto
            # completo. Qui restiamo severi perche' lo dice lo standard.
            return None, 'HTTP %s sul robots.txt: irraggiungibile, divieto' % e.code
        except Exception as e:
            ultimo = type(e).__name__
    # Errore di rete: il file non e' raggiungibile. Divieto, come per il 5xx.
    return None, 'robots.txt non raggiungibile (%s)' % ultimo


def regole(testo):
    """{user-agent: [(tipo, pattern)]} dai gruppi che ci riguardano."""
    gruppi = collections.defaultdict(list)
    correnti = []
    atteso_ua = True
    for riga in testo.splitlines():
        riga = riga.split('#', 1)[0].strip()
        if not riga or ':' not in riga:
            continue
        chiave, valore = riga.split(':', 1)
        chiave = chiave.strip().lower()
        valore = valore.strip()
        if chiave == 'user-agent':
            if not atteso_ua:
                correnti = []
            correnti.append(valore.lower())
            atteso_ua = True
        elif chiave in ('disallow', 'allow'):
            atteso_ua = False
            for ua in correnti:
                gruppi[ua].append((chiave, valore))
    return gruppi


def a_regex(p):
    out = ''
    for ch in p:
        if ch == '*':
            out += '.*'
        elif ch == '$':
            out += '$'
        else:
            out += re.escape(ch)
    return re.compile('^' + out)


def consentito(gruppi, percorso):
    """Regola piu' specifica vince; Allow batte Disallow a pari lunghezza."""
    applicabili = []
    for ua in NOSTRI:
        applicabili += gruppi.get(ua, [])
    if not applicabili:
        return True, ''
    migliore = None
    for tipo, pattern in applicabili:
        if pattern == '' and tipo == 'disallow':
            continue   # 'Disallow:' vuoto significa tutto consentito
        if a_regex(pattern).match(percorso):
            lung = len(pattern.rstrip('$'))
            if migliore is None or lung > migliore[0] or (
                    lung == migliore[0] and tipo == 'allow'):
                migliore = (lung, tipo, pattern)
    if migliore is None:
        return True, ''
    return migliore[1] == 'allow', migliore[2]


def main():
    rimuovi = '--rimuovi' in sys.argv
    if not os.path.isfile(MANIFEST):
        print('Manifest assente: niente da controllare.')
        return
    with io.open(MANIFEST, encoding='utf-8-sig') as fh:
        righe = list(csv.DictReader(fh, delimiter=';'))

    cache = {}
    esiti = []
    for r in righe:
        host = urllib.parse.urlsplit(r['url']).netloc
        if host not in cache:
            cache[host] = scarica_robots(host)
            print('  robots di %-42s %s' % (host, cache[host][1] or 'letto'))
        testo, nota = cache[host]
        if testo is None:
            # prudenza: senza robots.txt leggibile non si afferma la conformita'
            esiti.append((r, 'indeterminato', nota))
            continue
        p = urllib.parse.urlsplit(r['url']).path or '/'
        ok, pattern = consentito(regole(testo), p)
        esiti.append((r, 'conforme' if ok else 'NON CONFORME',
                      ('regola: %s' % pattern) if pattern else nota))

    viol = [e for e in esiti if e[1] == 'NON CONFORME']
    ind = [e for e in esiti if e[1] == 'indeterminato']

    L = ['# Audit di conformita\' a robots.txt', '',
         'Generato da `scripts/audit_robots.py`.', '',
         '**Motivo.** Lo Stadio 4 ha scaricato i documenti **senza controllare '
         '`robots.txt`**, mentre il codebook ne prescrive il rispetto. La '
         'violazione e\' stata segnalata per Macerata; questo audit copre tutti '
         'gli host del manifest.', '',
         '| File controllati | Conformi | **Non conformi** | Indeterminati |',
         '|---|---|---|---|',
         '| %d | %d | **%d** | %d |' % (len(esiti), len(esiti) - len(viol) - len(ind),
                                        len(viol), len(ind)), '']

    if viol:
        L += ['## Non conformi — da rimuovere', '',
              '| Comune | host | regola violata | file |', '|---|---|---|---|']
        for r, _, nota in viol:
            L.append('| %s | %s | `%s` | `%s` |' % (
                r['comune'], urllib.parse.urlsplit(r['url']).netloc,
                nota.replace('regola: ', ''), r['file']))
        L.append('')
    if ind:
        L += ['## Indeterminati — `robots.txt` non leggibile', '',
              'Non si afferma la conformita\' dove la regola non e\' verificabile. '
              'Vanno trattati con prudenza e dichiarati.', '',
              '| Comune | host | motivo |', '|---|---|---|']
        visti = set()
        for r, _, nota in ind:
            h = urllib.parse.urlsplit(r['url']).netloc
            if (r['comune'], h) in visti:
                continue
            visti.add((r['comune'], h))
            L.append('| %s | %s | %s |' % (r['comune'], h, nota))
        L.append('')

    rimossi = 0
    if rimuovi and viol:
        for r, _, _ in viol:
            # il campo `file` del manifest e' gia' relativo alla radice del
            # progetto e include piani/ o materiali/
            p = os.path.join(BASE, r['file'].replace('/', os.sep))
            if os.path.isfile(p):
                os.remove(p)
                rimossi += 1
        # il manifest va ripulito delle righe rimosse
        tenuti = [r for r, s, _ in esiti if s != 'NON CONFORME']
        campi = list(righe[0].keys())
        with io.open(MANIFEST, 'w', newline='', encoding='utf-8-sig') as fh:
            w = csv.DictWriter(fh, fieldnames=campi, delimiter=';', lineterminator='\n',
                               extrasaction='ignore')
            w.writeheader()
            w.writerows(tenuti)
        L += ['## Rimozione eseguita', '',
              '%d file rimossi e altrettante righe eliminate dal manifest. '
              'I documenti non sono stati aperti ne\' usati per la codifica.'
              % rimossi, '']

    if not os.path.isdir(os.path.dirname(OUT)):
        os.makedirs(os.path.dirname(OUT))
    io.open(OUT, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\nControllati %d file su %d host.' % (len(esiti), len(cache)))
    print('NON CONFORMI: %d' % len(viol))
    for r, _, nota in viol:
        print('   %-14s %s  [%s]' % (r['comune'], r['file'], nota))
    print('Indeterminati: %d' % len(ind))
    if rimuovi:
        print('Rimossi: %d' % rimossi)
    print('Referto: %s' % OUT)


if __name__ == '__main__':
    main()
