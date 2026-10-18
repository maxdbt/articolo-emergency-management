# Stato di raggiungibilità degli URL citati — 18 ottobre 2026

Prodotto da `python -I scripts/snapshot.py --solo-verifica`, poi
`--riprova-falliti`. Il registro riga per riga è in `snapshot/_stato.csv`, che è
versionato apposta: è la prova di **che cosa era raggiungibile, e quando**.

Perimetro: i **368 URL citati** come prova nei 109 record (`piano_url`,
`coinvolgimento_url`, `impegno_url`, `materiali_url`, `archivio_url` e gli
elenchi dei materiali), non il corpus documentale dei piani, che è compito dello
Stadio 4 (`scripts/scarica.py`).

---

## Il quadro — dal registro locale, che è quello autorevole

I numeri qui sotto vengono dalla passata eseguita **da una rete domestica**. La
passata in cloud dava cifre peggiori su tutta la linea, perché il nostro proxy
non raggiungeva decine di host: era un limite nostro, non dei comuni (**R11**).
La differenza fra i due registri è essa stessa la prova, ed è documentata come
settima voce in `log/difetti_strumenti.md`.

| Esito | n | % dei 368 | che cosa significa |
|---|---|---|---|
| **200** | **291** | **79%** | la prova regge oggi, e **280 sono archiviate con hash** |
| `robots` | 65 | 18% | non interrogati — ma per **tre cause diverse**, qui sotto |
| 0 (nessuna risposta) | 10 | 3% | da ritentare |
| 403 | 1 | — | il server risponde e nega |
| 404 | 1 | — | documento rimosso |

## Le tre cause dietro i 65 «robots», che non sono la stessa cosa

| n | causa | comuni | di chi è il limite |
|---|---|---|---|
| **20** | `Disallow: /` — **esclusione vera** | **6**: Alessandria, Asti, Macerata, Novara, Prato, Torino | **del comune**, ed è una scelta |
| 22 | il `robots.txt` è servito come **pagina HTML** | 12: Ascoli Piceno, Belluno, Enna, Foggia, Forlì, Lodi, Messina, Palermo, Pistoia, Ragusa, Rovigo, Treviso | **del comune**, ma è una configurazione sbagliata, non una scelta |
| 20 | il `robots.txt` risponde 403, 500 o non risponde | 10: Ancona, Aosta, Forlì, Livorno, Mantova, Napoli, Pistoia, Roma, Siracusa, Trani | **ambiguo** — può essere il WAF del comune o la nostra rete |

**L'esclusione deliberata riguarda 6 capoluoghi su 109.** Non un quarto, non 41.

Dove la regola «in dubbio non si interroga» ci ferma senza che il comune abbia
scelto nulla, l'URL resta da verificare **a mano, con un browser**: una persona
non viola alcun `robots.txt`.

## I dodici URL che non rispondono

| Comune | Campo | Esito | Lettura |
|---|---|---|---|
| **Viterbo** | `piano_url` | **404** | ⚠️ Conferma indipendente che il record va rifatto: l'URL del piano non esiste più. Era già segnalato come internamente contraddittorio |
| **Milano** | `piano_url` | 403 | Coerente con il record (`attestato_non_pubblicato`): il server risponde e nega |
| **Rimini** | 5 materiali | nessuna risposta | Cinque `node/` dello stesso sito: probabile indisponibilità temporanea, da ritentare |
| **Forlì** | `piano_url` | nessuna risposta | ⚠️ **Il più importante da chiudere**: Forlì è l'esemplare dei risultati, il comune post-decreto che consultò cinque categorie di soggetti e nessuna associazione di disabilità |
| **Savona** (×2), **Mantova**, **Potenza** | | nessuna risposta | Da ritentare |

```
python -I scripts/snapshot.py --solo-verifica --riprova-falliti
```

## Che cosa si può dire nel paper, e con quale perimetro

- **291 URL su 368 rispondono, e 280 sono archiviati con hash.** La base
  probatoria regge.
- **Sei capoluoghi escludono deliberatamente** i propri documenti di protezione
  civile da qualunque accesso automatico.
- **Dodici servono un `robots.txt` rotto.** Non è una scelta, è trascuratezza
  tecnica — ma l'effetto sull'accessibilità automatica è lo stesso.
- **Il decadimento dei link è basso**: un solo 404 accertato in tutto il
  censimento, e per di più su un record già segnalato come da rifare.

Non è il paragrafo che la prima stesura di questo file annunciava. È quello che
i dati sostengono.

## Perché le copie contano

La passata locale ha salvato **280 copie con hash SHA-256**, in
`snapshot/<id_comune>/`, con un `_index.csv` per comune. Il registro riassuntivo
`snapshot/_stato.csv` è versionato; le copie no, perché sono molte e si
rigenerano.

Quando fra un anno un revisore aprirà una nota e troverà un 404, la differenza
fra «il comune non lo pubblicava» e «il comune l'ha tolto dopo» la fa solo una
copia datata e con impronta. È l'intero scopo di **R7**.

⚠️ Il registro riassuntivo è ricostruibile dagli indici per comune senza
toccare la rete:

```
python -I scripts/snapshot.py --ricostruisci-stato
```

Esiste perché un `git pull` lo ha già sovrascritto una volta, quando era un file
ignorato (`log/difetti_strumenti.md`, voce 6). Ora è tracciato, quindi git
segnalerebbe il conflitto invece di scrivere sopra.
