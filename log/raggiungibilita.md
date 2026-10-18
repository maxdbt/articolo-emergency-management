# Stato di raggiungibilità degli URL citati — 18 ottobre 2026

Prodotto da `python -I scripts/snapshot.py --solo-verifica`, poi
`--riprova-falliti`. Il registro riga per riga è in `snapshot/_stato.csv`, che è
versionato apposta: è la prova di **che cosa era raggiungibile, e quando**.

Perimetro: i **368 URL citati** come prova nei 109 record (`piano_url`,
`coinvolgimento_url`, `impegno_url`, `materiali_url`, `archivio_url` e gli
elenchi dei materiali), non il corpus documentale dei piani, che è compito dello
Stadio 4 (`scripts/scarica.py`).

---

## Il quadro

| Esito | n | % dei 368 | che cosa significa |
|---|---|---|---|
| **200** | **261** | 71% | la prova regge oggi |
| **robots** | **97** | 26% | non interrogati: il `robots.txt` dell'host esclude il nostro agente |
| 403 | 1 | — | il server risponde, ma nega il documento |
| 429 | 6 | — | limite di frequenza imposto **a noi** |
| 0 (timeout) | 3 | — | nessuna risposta dopo due tentativi |

**Dei 271 URL effettivamente interrogati, 261 rispondono: il 96%.**

## Perché quattro righe e non un numero solo

La prima versione dello script stampava tutto ciò che non era `200` sotto
l'etichetta «non più raggiungibili — decadimento della pubblicazione comunale».
Erano **17 URL, il 6%**. È un numero falso, e nel modo peggiore: gonfia il
risultato nella direzione che fa comodo alla tesi del paper.

- **97 esclusi da `robots.txt` non sono morti.** Sono URL che non abbiamo il
  diritto di chiedere. Contarli come decadimento attribuirebbe al comune un
  limite che è nostro — è **R11** — su un quarto del campione.
- **I 429 sono nostri.** Sei video YouTube di Trento: il limite di frequenza lo
  impone la piattaforma a noi, non il comune ai cittadini. Al secondo tentativo
  uno dei sette è tornato `200`, il che conferma la diagnosi.
- **Un solo tentativo non basta.** Il protocollo prescrive due tentativi e lo
  script ne faceva uno. Ritentando, **7 dei 17 falliti sono tornati `200`**:
  Modena, Ancona, Perugia, Caltanissetta, Bergamo e due video. Senza il secondo
  tentativo avremmo pubblicato sette comuni come «link morto» per un timeout.

Il decadimento misurabile oggi, dopo il secondo tentativo, è **4 URL su 271
interrogati, l'1,5%** — e di quei quattro, tre sono timeout che vanno ritentati
ancora prima di chiamarli morti.

## I quattro casi aperti

| Comune | Campo | Esito | Lettura |
|---|---|---|---|
| **Milano** | `piano_url` | 403 | Coerente con il record: il piano è `attestato_non_pubblicato`. Il server risponde e nega. È un fatto sulla pubblicazione, non un link marcito |
| **Savona** | `materiali_url` | timeout ×2 | Lo stesso host aveva già dato problemi in raccolta (catena TLS incompleta). Da ritentare da rete diversa |
| **Forlì** | `piano_url` | timeout ×2 | ⚠️ **Il più importante da chiudere**: Forlì è l'esemplare dei risultati, il comune post-decreto che consultò cinque categorie di soggetti e nessuna associazione di disabilità. La sua prova principale deve reggere |
| **Trani** | `piano_url` | timeout ×2 | Da ritentare |

I tre timeout vanno ritentati **in locale**, da una rete diversa dalla nostra: se
rispondono, il decadimento reale è **zero su 271**.

## I 97 esclusi da robots.txt, che sono il dato più interessante

Un quarto degli URL che citiamo come prova **non è verificabile da un agente
automatico**, perché il `robots.txt` del comune lo esclude. Gli host coinvolti
comprendono fra gli altri Torino, Palermo, Catania, Ragusa, Siracusa, Pordenone,
Prato, Lodi, Enna e il portale regionale FVG.

Non è un difetto della nostra rilevazione: è un **fatto sull'accessibilità
automatica dei documenti di protezione civile italiani**, misurato senza volerlo.
Quei documenti sono pubblici e leggibili da una persona con un browser, ma
invisibili a qualunque indicizzazione, verifica o riuso automatico — comprese le
tecnologie assistive che si appoggiano a servizi automatici.

In un paper sull'inclusività della comunicazione di emergenza merita un
paragrafo, non una nota a piè di pagina.

## Che cosa fare, in locale

```
python -I scripts/snapshot.py --riprova-falliti   # chiude Savona, Forlì, Trani
python -I scripts/snapshot.py                     # salva le COPIE, non solo lo stato
git add snapshot/_stato.csv && git commit
```

La passata fatta qui è `--solo-verifica`: ha accertato lo stato **senza salvare
le copie**. Le copie sono il punto di R7 — quando fra un anno un revisore aprirà
una nota e troverà un 404, la differenza fra «il comune non lo pubblicava» e «il
comune l'ha tolto dopo» la fa solo una copia datata e con hash.
