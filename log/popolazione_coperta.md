# Quanta popolazione italiana copre il censimento

Verificato alla fonte il 18 ottobre 2026, perché la cifra entra nell'abstract e nel paper.

| | |
|---|---|
| Popolazione dei **109 capoluoghi** | **17.507.731** |
| Popolazione italiana al 1.1.2025 | **58.943.464** |
| **Quota coperta** | **29,70%** |
| Comuni coperti | **109 su 7.896** — l'**1,38%** dei comuni italiani |

**Fonte unica:** ISTAT, *Popolazione residente per età, sesso e stato civile al 1° gennaio
2025* (serie POSAS), `demo.istat.it`.

## Perché è stato rifatto

La prima versione divideva per **58.940.000**, una cifra presa da un comunicato e per di
più **provvisoria**. Numeratore e denominatore venivano da fonti diverse: il numeratore da
POSAS (dato definitivo per comune), il denominatore da una stima arrotondata diffusa a
marzo 2025. Un rapporto fra due serie diverse non è un rapporto.

Ora entrambi vengono **dallo stesso file**, `POSAS_2025_it_Comuni.csv`, e il denominatore
è la somma dei 7.896 comuni che esso contiene. La differenza è piccola (58.940.000 contro
58.943.464, lo 0,006%) e non sposta la percentuale, ma la cifra diventa **verificabile**:
chiunque può riscaricare il file e rifare la somma.

## Verifiche eseguite

1. I 109 codici ISTAT dei capoluoghi sono stati cercati nel file POSAS: **tutti e 109
   trovati**, nessuno mancante o disallineato.
2. La somma dei 109 da POSAS dà **17.507.731**, **identico** al valore in `frame.csv`. Il
   numeratore del censimento è confermato alla fonte.
3. Il totale nazionale ricavato dai comuni (58.943.464) **coincide** con quello ricavato
   dal file regionale `POSAS_2025_it_Regioni.csv`, che è un controllo indipendente sulla
   stessa serie.
4. ⚠️ Entrambi i file hanno una riga di **totale per territorio con `Età = 999`**: sommare
   senza escluderla raddoppia il risultato (dava 117.886.928). È il tipo di errore che
   passa inosservato perché il numero resta plausibile come ordine di grandezza.

## Come rifare il conto

```python
import zipfile, csv
# https://demo.istat.it/data/posas/POSAS_2025_it_Comuni.zip
raw = zipfile.ZipFile('POSAS_2025_it_Comuni.zip').read(
    'POSAS_2025_it_Comuni.csv').decode('utf-8-sig').splitlines()
intest = next(csv.reader([raw[1]], delimiter=';'))
tot = {}
for r in csv.reader(raw[2:], delimiter=';'):
    if len(r) == len(intest) and r[2].isdigit() and int(r[2]) == 999:
        tot[r[0].zfill(6)] = int(r[-1])     # Eta=999 = totale del comune
print(sum(tot.values()))                    # 58.943.464
```

`robots.txt` di `demo.istat.it` risponde 404: nessuna restrizione (RFC 9309).

## Come dirlo

- Nell'**abstract**: «home to 17.5 million residents, close to 30% of the Italian
  population (ISTAT, 1 January 2025)».
- Nel **paper**, il dato più eloquente è il paio: **l'1,4% dei comuni italiani ospita il
  29,7% della popolazione**. È la quantificazione esatta dell'affermazione «i capoluoghi
  sono i comuni più grandi», e sostiene l'argomento della stima conservativa.

⚠️ **Avvertenza da riportare in nota.** «Popolazione residente nei capoluoghi» non è
«popolazione protetta da quei piani»: un piano comunale copre chi si trova sul territorio,
quindi anche pendolari, studenti fuori sede e turisti, che nei capoluoghi sono molti.
La cifra è un **limite inferiore** della popolazione effettivamente interessata.
