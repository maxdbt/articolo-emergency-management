# Campione interim per la doppia codifica cieca

Generato da `scripts/campione_interim.py`, seme fisso **20261010**.

Estratto dai **34 comuni gia codificati** (non dai 109: il kappa si calcola sulle coppie). Stratificato per lotto di provenienza. Il secondo codificatore e sempre di modello **diverso** dal primo, perche un kappa fra due istanze dello stesso modello misurerebbe il bias condiviso e non la chiarezza del codebook.

| # | ISTAT | Comune | lotto di origine | 1o coder | **2o coder** |
|---|---|---|---|---|---|
| 1 | `015146` | Milano | pilota | opus | **sonnet55** |
| 2 | `027042` | Venezia | stadio2-VenetoA-sonnet55 | sonnet55 | **opus** |
| 3 | `032006` | Trieste | stadio2-FVG-sonnet55 | sonnet55 | **opus** |
| 4 | `041044` | Pesaro | stadio2-Marche-sonnet55 | sonnet55 | **opus** |
| 5 | `042002` | Ancona | stadio2-Marche-sonnet55 | sonnet55 | **opus** |
| 6 | `054039` | Perugia | pilota | opus | **sonnet55** |
| 7 | `064008` | Avellino | stadio2-Campania-sonnet55 | sonnet55 | **opus** |
| 8 | `065116` | Salerno | stadio2-Campania-sonnet55 | sonnet55 | **opus** |
| 9 | `079023` | Catanzaro | pilota | opus | **sonnet55** |
| 10 | `082053` | Palermo | stadio2-Sicilia-sonnet55 | sonnet55 | **opus** |
| 11 | `087015` | Catania | stadio2-Sicilia-sonnet55 | sonnet55 | **opus** |
| 12 | `094023` | Isernia | pilota | opus | **sonnet55** |

**Carico:** opus 8 comuni, sonnet55 4 comuni

## Protocollo

1. Il secondo codificatore riceve **solo** `codebook.md` e la lista degli ID qui sopra. Non vede `raccolta/`, ne il CSV, ne il report: rifa la ricerca da zero.
2. Scrive un JSON per comune in `verifica/`, stesso schema di `raccolta/`, con `coder` che inizia per **`doppia`** (e cosi che `scripts/affidabilita.py` lo riconosce).
3. `python -I scripts/affidabilita.py` calcola il kappa (pesato quadratico sulla scala ordinale) e la lista dei disaccordi.
4. Ogni disaccordo va arbitrato, e la regola di decisione emersa va scritta nel §1 del codebook con incremento di versione.

## Limite da dichiarare

Nessuno dei due codificatori e umano. Il kappa misura quanto il **codebook** e non ambiguo quando lo applicano modelli diversi; non certifica che un ricercatore umano otterrebbe gli stessi codici. Per quello serve una ricodifica a mano su una decina di casi.

