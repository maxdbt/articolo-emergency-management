# Fase 2, primo risultato: l'accessibilità dei documenti e la sonda sui termini

Misurato il 18/10/2026 da `scripts/fase2_accessibilita.py` su `piani/`. **Nessun giudizio
umano**: sono misure sulla struttura dei file e conteggi di occorrenze.

---

## ⚠️ Il perimetro, che va dichiarato prima di ogni cifra

| | n |
|---|---|
| File esaminati | 459 |
| Documenti leggibili | **402** |
| File senza contenuto utilizzabile (gusci di SPA, viewer, pagine di servizio) | 57 |
| **Comuni con almeno un documento leggibile** | **72 su 109** |

**I 37 comuni mancanti non sono un risultato sui comuni.** Dodici non hanno un piano
reperibile (Fase 1); **venticinque hanno il piano ma il nostro scarico non lo ha preso** —
Agrigento, Alessandria, Ancona, Bari, Barletta, Caltanissetta, Cosenza, Enna, Firenze,
Foggia, Imperia, L'Aquila, La Spezia, Lecce, Macerata, Novara, Pescara, Potenza, Reggio
nell'Emilia, Rieti, Rimini, Salerno, Taranto, Torino, Vibo Valentia. È il difetto dello
Stadio 4 registrato nelle voci 11-12 di `log/difetti_strumenti.md`, e **va corretto prima
di pubblicare qualunque percentuale**.

Tutte le cifre che seguono valgono quindi su **72 comuni**, non su 109, e sono da rifare
dopo il riscarico.

---

## 1. Il risultato principale: i formati accessibili non esistono nei testi

Su **21.614 pagine** di piani, in 72 comuni, le parole che nominano i formati di
comunicazione accessibile compaiono così:

| Formato | occorrenze | comuni |
|---|---|---|
| **LIS** / lingua dei segni | **2** | Roma, Trento |
| **braille** | **2** | Padova, Trento |
| **easy-to-read** | **1** | Bergamo |
| **sottotitoli** | **1** | Trapani *(in un piano del 2006)* |
| **CAA** / comunicazione aumentativa | **0** | — |
| pittogrammi | 35 | 9 comuni |

**Cinque comuni su 72 nominano un formato accessibile**, per un totale di **sei occorrenze
in ventunmila pagine**. Il sesto formato, la CAA, non compare mai.

⚠️ *I 35 «pittogrammi» sono quasi certamente legende cartografiche — compaiono in relazioni
generali e modelli di intervento — ma **non l'ho verificato aprendo le pagine**: va fatto
prima di escluderli.*

**Perché conta.** Le Indicazioni operative del 2025 prescrivono espressamente «*impiego di
interpreti in Lingua dei segni-LIS/LIS tattile; utilizzo della CAA […] e del linguaggio
"Easy to read"*». Il formato che la norma nomina per primo compare due volte in tutto il
corpus; quello che nomina per secondo, mai.

⚠️ **Limite da dichiarare:** è un conteggio di parole sul testo estratto, non un'analisi del
contenuto. Un piano potrebbe prevedere l'interpretariato senza usare l'acronimo. E i 23
documenti che sono scansioni (sotto) sono **invisibili a questo conteggio**: il loro testo
non esiste. La cifra è quindi un **limite inferiore**.

## 2. L'accessibilità del documento che pianifica l'inclusione

| Misura | n | % dei 402 leggibili |
|---|---|---|
| struttura di tag (`/StructTreeRoot`) | 206 | 51% |
| lingua dichiarata (`/Lang`) | 216 | 54% |
| titolo nei metadati | 140 | **35%** |
| testo estraibile | 368 | 92% |
| **scansione senza testo** | **23** | **6%** |

Peso mediano 1,6 MB, massimo **39 MB**. Pagine: mediana 25, massimo **704**.

**Il dato che regge meglio è quello per comune**: dei 72 comuni, **54 non hanno nemmeno un
documento** che soddisfi i tre minimi insieme (tag, lingua e titolo). **Cinque** li
soddisfano su tutti i propri documenti.

⚠️ **Il 51% di «taggati» non significa 51% accessibili.** La `/StructTreeRoot` è condizione
necessaria e non sufficiente: Word e LibreOffice la inseriscono da sé. La quota è uniforme
fra documenti di 5 e di 700 pagine, il che indica che misura **quale software ha generato
il file**. Per affermare qualcosa sull'accessibilità vera servono ordine di lettura, testo
alternativo, marcatura delle tabelle — vedi `bibliografia/comunicazione_e_accessibilita.md`.

### Le 23 scansioni: undici comuni, e un caso che vale da solo

**L'intero piano di Avellino è una scansione**: otto documenti, 257 pagine, zero testo. Una
persona che usa un lettore di schermo non ne ricava nulla — nemmeno il titolo. Seguono
Fermo (fra cui il «Manuale norme comportamentali», cioè proprio il documento divulgativo),
Caserta, Ferrara e altri sette.

Questo non è un difetto di forma: **l'art. 1 par. 4 della direttiva UE 2016/2102 non esenta
i documenti anteriori al 2018 se servono a processi amministrativi attivi**, e le Linee
guida AgID impongono, per un documento non accessibile, un sommario accessibile **e** un
canale di contatto. Un piano in scansione senza nessuno dei due è una doppia inadempienza.

## 3. La sonda: quante pagine resta da leggere davvero

**4.379 pagine** in totale. Ma la metà non riguarda le persone:

| Termine | pagine | quota | |
|---|---|---|---|
| `vulnerabil*` | 1.536 | **35,1%** | ⚠️ in un piano di protezione civile è quasi sempre **vulnerabilità sismica degli edifici** |
| `accessibil*` | 624 | **14,2%** | ⚠️ il codebook l'ha già accertato al §7 (caso Ancona): qui significa **raggiungibilità stradale** |
| `anzian*` | 574 | 13,1% | pertinente |
| `disabil*` | 529 | 12,1% | pertinente, ed è il termine centrale |
| `fragil*` | 384 | 8,8% | pertinente |
| `stranier*` | 234 | 5,3% | pertinente |
| `non autosufficien*` | 229 | 5,2% | pertinente |
| `portator* di handicap` | 101 | 2,3% | pertinente, e lessicalmente datato |
| gli altri undici termini | 168 | 3,8% | |

**Togliendo i due termini ambigui il carico scende da 4.379 a circa 2.200 pagine.** È
lavoro di settimane, non di mesi: **la codifica del contenuto entro gennaio è fattibile**,
delegando in parallelo e partendo dai documenti più densi.

Due termini valgono una nota a sé: **`SVEI`** compare 26 volte in 14 file e
**`evacuazion* preventiv*`** 27 volte in 15 — entrambe procedure che le Indicazioni 2025
richiedono. Sono fra i pochi segnali che qualche piano le recepisce, e vanno guardati per
primi.

E **`specifiche necessità`**, che è il termine esatto del titolo delle Indicazioni, compare
**56 volte in 20 file**.

## Che cosa va fatto prima di pubblicare queste cifre

1. **Riscaricare i 25 comuni** il cui piano non è stato preso (voci 11-12 dei difetti), e
   rifare questa misura su 97 comuni invece di 72.
2. **Verificare i 35 «pittogrammi»**: se sono legende cartografiche, i formati accessibili
   nominati scendono a sei occorrenze in cinque comuni.
3. **OCR sulle 23 scansioni**, altrimenti quei piani restano fuori da ogni conteggio di
   testo e le cifre sui formati accessibili sono sottostimate.
4. **Affinare la misura di accessibilità** oltre la presenza dei tag, se si vuole affermare
   qualcosa sull'accessibilità vera e non solo sulla struttura.
