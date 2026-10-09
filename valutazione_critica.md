# Valutazione critica — stato dei difetti e tenuta del dato

9 ottobre 2026 · su 34 comuni codificati di 109

Documento di autocritica, da rileggere prima di scrivere i risultati. Risponde a due domande: i difetti individuati sono stati risolti, e **che cosa può effettivamente sostenere il dato «coinvolgimento = 0»**.

---

## Parte 1 — Che cosa può sostenere lo zero

### 1.1 I numeri

Su 34 comuni: **32 zeri e 2 codici 1**. `coinvolgimento_binario` è **costante**.

Ma la domanda giusta non è quanti zeri ci sono, è **su che cosa poggiano**:

| | n | % degli zeri |
|---|---|---|
| Zeri **documentati** (una fonte attesta positivamente un processo senza la disabilità) | 9 | **28%** |
| Zeri per **assenza di tracce** (non si è trovato nulla) | 23 | **72%** |

E la rilevazione non è ugualmente solida:

| Confidenza | zeri | di cui documentati |
|---|---|---|
| alta | 5 | 2 |
| media | 21 | 7 |
| bassa | 6 | **0** |

Infine, **19 zeri su 32 presentano almeno un ostacolo tecnico**: sito in migrazione (5), guscio SPA (5), PDF non estraibile (4), WAF (4), errore 5xx (2), robots (1). Solo 13 zeri sono stati rilevati su siti pienamente accessibili.

### 1.2 Che cosa questo significa

**Lo zero, allo stato, non è un risultato: è una misura provvisoria con una debolezza epistemica nota e quantificata.**

Per quasi tre quarti dei casi stiamo affermando *«non abbiamo trovato prove di coinvolgimento»*, che non è *«il coinvolgimento non c'è stato»*. È esattamente la distinzione che il codebook impone fra `no` e `nr` sul piano, e che sulla scala del coinvolgimento **non abbiamo ancora**: il codice 0 confonde l'assenza documentata con l'assenza osservata.

Tre rischi concreti, in ordine di gravità:

1. **Falsi negativi correlati agli ostacoli tecnici.** Se un comune ha il sito in migrazione o dietro un WAF, troviamo meno prove *di qualunque cosa*. Lo zero sarebbe allora in parte un artefatto della qualità del sito, non della pratica amministrativa — e la qualità del sito correla con la dimensione e la ricchezza del comune. È un bias con una direzione prevedibile.
2. **Varianza nulla sulla variabile dipendente.** Con `coinvolgimento_binario` costante **nessun modello è possibile**: né la classe demografica né la città metropolitana né il contesto regionale possono essere testati come predittori. E infatti non si vede alcun gradiente: zero casi positivi fra i sette comuni oltre 250.000 abitanti, uno fra i nove della classe 100-250k, zero fra i dieci della 50-100k, uno fra gli otto sotto i 50.000.
3. **Rivendicazione eccessiva.** Un lettore benevolo leggerebbe «zero su 109 capoluoghi» come una constatazione. Un revisore ostile chiederebbe quanti di quegli zeri sono stati verificati, e la risposta onesta oggi è: poco più di uno su quattro.

### 1.3 Il rimedio decisivo: leggere le delibere

**La via per convertire il 72% di zeri debolissimi in zeri documentati esiste, è a portata di mano e non l'abbiamo ancora battuta sistematicamente: la delibera di approvazione del piano.**

Perché funziona:
- **è l'atto che deve esistere.** Ogni piano approvato ha una delibera, e la delibera riporta in premessa l'istruttoria: chi ha redatto, chi è stato sentito, quali pareri sono stati acquisiti;
- **non è vietata da R1.** R1 vieta di aprire *il piano*; la delibera è un atto amministrativo, e il pilota l'ha già usata con ottimi risultati — è dalla delibera di Gorizia che viene la citazione più forte del progetto, e dalla delibera di Avellino lo zero documentato più solido;
- **trasforma la logica della prova.** Una delibera che elenca i soggetti consultati **senza** associazioni di rappresentanza è un'assenza *documentata*, non un'assenza *osservata*. Lo zero diventa difendibile.

Dove l'abbiamo già fatto ha funzionato: 5 zeri su 34 poggiano su un atto, e sono i cinque più solidi del dataset.

**Proposta operativa:** aggiungere al protocollo un blocco obbligatorio «lettura della delibera» e, dove la delibera non sia reperibile, dichiararlo come tale. Costo stimato: 3-5 chiamate aggiuntive per comune, con OCR dove il PDF è una scansione (già incontrato a Trieste e in diversi atti prefettizi).

### 1.4 Il rimedio forte: accesso civico su un campione

Per un numero limitato di comuni — 20-30, stratificati — si può passare dall'inferenza all'interrogazione diretta: una richiesta di **accesso civico generalizzato** (d.lgs. 33/2013) che chieda quali soggetti siano stati consultati nella redazione del piano e se esista la struttura di coordinamento prevista dalle Indicazioni operative 2025.

È lo strumento che chiude definitivamente la questione, perché la risposta — o il silenzio, che è a sua volta un dato con un termine di legge — è istituzionale. Richiede però tempi lunghi e una decisione tua: non è una cosa che posso fare io.

### 1.5 Dove la varianza c'è davvero

Se la dipendente principale resta costante, l'analisi si sposta su ciò che varia. E qualcosa varia:

- **`piano_reperimento`**, con sei stati distinti: 24 pagina viva, 4 portale regionale, 3 documenti vivi con pagina morta, 2 attestati e non pubblicati, 1 pagina viva con link rotti. È la variabile più ricca del dataset e misura una cosa che il tuo report già individua come criticità.
- **`materiali_comunicativi`**: 13 sì, 7 no, 14 non reperibili — e nessun gradiente demografico pulito (4 sì su 7 comuni grandi, 2 su 9, 3 su 10, 4 su 8).
- **`piano_pre_post_2025`**: 25 pre, 4 post, 1 indeterminato.
- **`impegno_inclusivo`**: 4 sì su 34.
- **L'accessibilità dei materiali è però essa stessa costante**: zero LIS, zero CAA, zero easy-to-read, zero braille, zero sottotitoli su tutti i comuni codificati. Questa costante è però di tipo diverso dallo zero sul coinvolgimento, perché è **verificata direttamente**: i materiali sono stati aperti e ispezionati (eccezione R1c). È un'assenza osservata su un oggetto presente, non un'assenza di tracce.

**Questa asimmetria è il punto metodologico centrale del paper.** L'accessibilità dei materiali è un'assenza *dimostrata*; il coinvolgimento è, per ora, un'assenza *non dimostrata*. Vanno scritti in modo diverso.

### 1.6 I quattro piani post-decreto

Il sottoinsieme più informativo: Ancona (10/07/2025), Venezia (26/03/2026), Udine (25/05/2026), Vicenza (02/07/2026). **Tutti e quattro coinvolgimento 0.** Due hanno materiali, due no.

Qui lo zero pesa più che altrove, perché questi comuni avevano le Indicazioni operative da 4 a 16 mesi. Ma con n = 4 è un'indicazione, non un risultato: **va ricontrollato quando il campione sarà completo, e su questi quattro la lettura della delibera è prioritaria**, perché sono i casi in cui un'assenza documentata avrebbe il massimo valore probatorio.

---

## Parte 2 — Stato dei difetti individuati

### 2.1 Risolti

| Difetto | Esito |
|---|---|
| Universo ambiguo (107 / 112) | risolto: **109** da elenco ISTAT verificato |
| Conformità misurata a un atto successivo ai piani | riformulato come *baseline* pre-decreto, con pre/post come variabile |
| Variabili binarie troppo grossolane | scala ordinale 0-3, più `materiali_livello`, `coordinamento` con `parziale`, `impegno_tipo` |
| `no` e `nr` indistinti | risolto su piano e materiali (R4) |
| Nessuna tracciabilità | URL, citazione letterale, `query_log`, `data_accesso`, `confidenza`, `coinvolgimento_evidenza_forza` |
| **pre/post calcolato sull'anno** | **risolto in v1.4 con `piano_data_approvazione`**: era il difetto più costoso, mandava tutti i piani 2025 in indeterminato |
| Soglia dei materiali incoerente | discriminante riscritto in v1.4; esclusi landing page, allertamento, materiali generici di altre istituzioni |
| Soglia di `piano_presente` indefinita | fissata in v1.8 sull'attestazione dell'atto con numero e data |
| Enumerazioni senza valore per il caso vuoto | risolte (v1.1, v1.3, v1.5, v1.7, v1.8) |
| Portali regionali sopravvalutati | tabella verificata: **un solo repository pubblico reale** (FVG) |
| `site:` inaffidabile | protocollo riscritto sulla ricerca interna dei siti |
| Guscio SPA → falsi `nr` | regola diagnostica in tre passi; ricetta MyPortal collaudata |
| Osservatorio di settore che ricicla testi | avvertenza v1.5: datare, confrontare col primario, controllare i tempi verbali |
| Agenti che perdono il lavoro | persistenza incrementale, timeout, HEAD, due tentativi |

### 2.2 Risolti solo in parte

- **`2025_indeterminato`**: resta 1 caso (Catania, tre date ufficiali concorrenti). Si chiude leggendo il frontespizio, cioè in Fase 2 o allo Stadio 3.
- **Celle vuote piemontesi del registro DPC**: otto capoluoghi, Torino compreso. Documentato come lacuna sistematica, ma va dichiarato nei limiti: per il Piemonte non abbiamo la fonte di confronto nazionale.
- **Confine Fase 1 / Fase 2**: tenuto, ma a un costo. Non aprendo i piani non possiamo vedere i contenuti inclusivi, e in diversi casi (Messina ha una sezione «Emergenza e disabilità», Ascoli ha allegati sulla formazione inclusiva) **il dato più rilevante è dentro il documento**. È una scelta corretta per non confondere processo e contenuto, ma significa che la Fase 1 sottostima sistematicamente l'attenzione alla disabilità *nei testi*.

### 2.3 Non ancora affrontati

| | Stato |
|---|---|
| **Cohen's κ** | campione dei 22 comuni estratto con seme fisso, **doppia codifica non eseguita**. Senza di essa il paper non ha misura di affidabilità |
| **Stadio 4, download dei piani** | `scripts/scarica.py` scritto e provato a vuoto, **mai eseguito**: `piani/` e `materiali/` sono vuote |
| **R7, archiviazione locale** | *era* una discrepanza fra codebook e codice: la regola c'era, nessuno script la eseguiva. Implementata oggi (`scripts/snapshot.py`) ed eseguita sui 34 comuni |
| **OCR** | nessuno script lo fa, e serve: delibera di Trieste in scansione, atti prefettizi non estraibili, opuscolo di Perugia scansionato, Manuale di Fermo in immagine su 46 pagine |
| **Tasso di recupero dell'osservatorio** | previsto dal §7.3 come indicatore, non ancora calcolato |
| **Controllo incrociato col KML toscano** | previsto, non ancora usato |
| **Lettura sistematica delle delibere** | **la lacuna più importante**, v. §1.3 |

### 2.4 Un limite di disegno da dichiarare, non un difetto da correggere

Tre variabili introdotte per i requisiti delle Indicazioni 2025 sono **quasi costanti su `nr`**: `coordinamento_locale` (33 su 34), `censimento_persone` (30 su 34), e in parte `impegno_inclusivo` (30 su 34).

Non è un dato sui comuni: è un dato **sullo strumento**. Una struttura di coordinamento interna o una banca dati non lasciano quasi mai traccia pubblica, quindi la ricognizione desk non può vederle. Va scritto nei limiti: *la Fase 1 misura ciò che è pubblicamente visibile, e i requisiti organizzativi delle Indicazioni operative sono in larga parte invisibili dall'esterno*. Per misurarli servono l'accesso civico o un questionario ai comuni.

---

## Sintesi in tre righe

Il dato robusto, oggi, è **l'assenza di materiali accessibili**: verificata direttamente aprendo i documenti, costante su tutti i comuni codificati. Il dato fragile è **lo zero sul coinvolgimento**: vero al 100% dei casi osservati, ma documentato solo nel 28%. La priorità del prossimo passo non è aggiungere comuni: è **leggere le delibere** dei comuni che abbiamo già.
