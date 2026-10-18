# Stato di raggiungibilità degli URL citati — 18 ottobre 2026

Prodotto da `scripts/snapshot.py` **da una rete domestica**, in cinque passate: una
completa e quattro di ritentativo mirato. Il registro riga per riga è in
`snapshot/_stato.csv`, versionato apposta: è la prova di **che cosa era raggiungibile, e
quando**.

Perimetro: i **368 URL citati come prova** nei 109 record (`piano_url`,
`coinvolgimento_url`, `impegno_url`, `materiali_url`, `archivio_url` e gli elenchi dei
materiali), non il corpus documentale dei piani, che è compito dello Stadio 4
(`scripts/scarica.py`).

---

## Il quadro

| Esito | n | % dei 368 |
|---|---|---|
| **200** | **341** | **93%** |
| escluso da `robots.txt` (`Disallow: /`) | 20 | 5% |
| `robots.txt` irraggiungibile → divieto per RFC 9309 | 4 | 1% |
| 403 — il server risponde e nega | 1 | — |
| 404 — documento rimosso | 1 | — |
| nessuna risposta | 1 | — |

**Dei 344 URL che era lecito interrogare, 341 rispondono: il 99,1%.**
**280 sono archiviati localmente con hash SHA-256.**

## Le tre cifre, e il perché di ciascuna

**341 raggiungibili.** La base probatoria del censimento regge. Non è un numero ottenuto
al primo colpo: la prima passata ne dava 291, e quattro giri di ritentativo più
l'allineamento del nostro strumento allo standard hanno recuperato i restanti cinquanta.
Nessuno di quei cinquanta era un documento rimosso: erano limiti nostri.

**20 URL esclusi, in 6 comuni.** `Disallow: /` nel `robots.txt`: **Alessandria, Asti,
Macerata, Novara, Prato, Torino** escludono deliberatamente dall'accesso automatico i
documenti di protezione civile che pubblicano. È l'unico dato di questo file che riguardi
una scelta delle amministrazioni, e si chiude con una verifica umana: una persona che apre
il sito con il proprio browser non viola alcun `robots.txt`.

**4 URL vietati dallo standard, non da noi.** Tre di **Roma** e uno di **Savona**, i cui
`robots.txt` rispondono `HTTP 500` o non rispondono affatto. L'RFC 9309 tratta lo stato
«irraggiungibile» come divieto completo. Non è una scelta del comune né una nostra
prudenza: è la regola.

## I tre URL che non rispondono

| Comune | Esito | Lettura |
|---|---|---|
| **Viterbo** | **404** | Stabile su cinque tentativi. ⚠️ Conferma indipendente che il record va rifatto: il piano 2020 non è dove il comune dice che sia. Era già segnalato come internamente contraddittorio |
| **Milano** | **403** | Stabile. Coerente con il record (`attestato_non_pubblicato`): il server risponde e nega. È un fatto sulla pubblicazione, non un link marcito |
| **Potenza** | nessuna risposta | `http://` semplice con `?page_id=`: sa di sito molto vecchio. Da chiudere con il browser |

## Il decadimento dei link è trascurabile

**Un solo 404 accertato su 368 URL**, e per di più su un record già segnalato come da
rifare. È un risultato in sé, e va detto con il suo perimetro: i collegamenti citati
reggono *oggi*, a pochi giorni dalla rilevazione. Nulla dice che reggeranno fra un anno —
ed è esattamente per questo che esistono le copie locali.

## Che cosa si può affermare nel paper

- **La base probatoria è solida**: 341 URL su 368 raggiungibili, 280 archiviati con
  impronta crittografica.
- **Sei capoluoghi su 109 escludono deliberatamente** i propri documenti di protezione
  civile dall'accesso automatico. Un dato modesto ma pulito.
- **Il decadimento dei collegamenti è trascurabile** nel breve periodo.

⚠️ **Che cosa NON si può affermare, e perché.** Le prime stesure di questo file dicevano
«il 6% dei link è morto» e «un quarto dei documenti è invisibile a qualunque verifica
automatica». Erano entrambe false, prodotte da esiti diversi raccolti sotto la stessa
etichetta, e **entrambe sbagliavano nella direzione che rafforza la tesi della ricerca**.
La storia delle correzioni è in `log/difetti_strumenti.md`, voci 3 e 7-10. Vale la pena
riportarla nei metodi: in un lavoro che misura la trasparenza altrui, mostrare come si è
corretto il proprio strumento è parte dell'argomento.

## Perché le copie contano

280 copie con hash SHA-256 in `snapshot/<id_comune>/`, con un `_index.csv` per comune. Il
registro riassuntivo è versionato; le copie no, perché sono molte e si rigenerano.

Quando fra un anno un revisore aprirà una nota e troverà un 404, la differenza fra «il
comune non lo pubblicava» e «il comune l'ha tolto dopo» la fa solo una copia datata e con
impronta. È l'intero scopo di **R7**.

Il registro riassuntivo si ricostruisce dagli indici per comune senza toccare la rete:

```
python -I scripts/snapshot.py --ricostruisci-stato
```

Esiste perché un `git pull` lo ha già sovrascritto una volta, quando era un file ignorato
(`log/difetti_strumenti.md`, voce 6). Ora è tracciato.

## Che cosa resta

```
python -I scripts/snapshot.py --solo-verifica --riprova-falliti   # Potenza
python -I scripts/snapshot.py                                     # salva le copie aggiornate
```

E con il browser, a mano: i **20 URL dei sei comuni che ci escludono**, più **Potenza**,
**Milano** e **Viterbo**. Sono 23 verifiche umane, ed è l'ultimo miglio che nessuno
strumento automatico può percorrere al posto nostro — per scelta, non per limite.
