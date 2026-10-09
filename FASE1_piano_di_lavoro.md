# Fase 1 — Censimento dei piani di emergenza dei comuni capoluogo
## Verifica della struttura dell'indagine e piano operativo

Documento di lavoro — 7 ottobre 2026
A supporto di *Report_inclusione_disabilita_emergency_management.docx* (Livelli 1 e 2)

---

## Parte A — Verifica della struttura dell'indagine

### A.1 Il quadro normativo di riferimento è solido, ma la sua data è un problema di disegno

Le **Indicazioni operative del Capo Dipartimento per la pianificazione degli interventi di protezione civile a favore di persone con specifiche necessità** sono del **10 marzo 2025** (G.U. n. 68 del 22 marzo 2025). Fissano quattro obiettivi — accessibilità delle informazioni, applicabilità delle misure, sistemazione alloggiativa adeguata, continuità terapeutica — e requisiti operativi su: coordinamento locale istituito dal Sindaco con terzo settore e associazioni di rappresentanza; reti di prossimità; dati aggregati in pianificazione e personali in emergenza; censimento delle risorse accessibili; **comunicazione con sottotitoli, LIS, CAA ed *easy to read***; formazione ed esercitazioni con partecipazione delle persone con disabilità; scheda SVEI; evacuazioni preventive.

**Implicazione metodologica (importante).** La quasi totalità dei piani comunali oggi online è **anteriore a marzo 2025**. Misurare la conformità a un atto successivo produrrebbe una fotografia banale ("quasi tutti non conformi") e metodologicamente criticabile in sede di revisione.

Si propone di riformulare la domanda di ricerca in termini difendibili:

> Qual era il livello di inclusività dei piani di emergenza dei comuni capoluogo italiani **alla vigilia** delle Indicazioni operative 2025, e quale quota di comuni ha già recepito — in tutto o in parte — i requisiti di partecipazione e comunicazione accessibile che l'atto ha poi reso espliciti?

Operativamente: **l'anno del piano diventa una variabile chiave** (pre/post 22 marzo 2025), non un semplice campo descrittivo. Il disegno diventa una *baseline measurement* con valore longitudinale: ripetibile tra 2–3 anni per misurare l'effetto dell'atto. È anche un argomento forte da spendere in introduzione.

### A.2 L'universo di analisi va definito con precisione

"Comuni capoluogo di provincia" non è un insieme univoco:
- gli ambiti provinciali (province + città metropolitane + enti equiparati) sono **107**;
- i **comuni** capoluogo sono **109**. Il dato è verificato sull'elenco ufficiale ISTAT (flag *Comune capoluogo di provincia/città metropolitana/libero consorzio*): **l'unico ambito con capoluoghi multipli è Barletta-Andria-Trani**, con tre (Andria, Barletta, Trani). La cifra di 112 che circola in fonti secondarie **non è confermata**. Per gli altri casi dubbi ISTAT indica un solo capoluogo: Forlì-Cesena → Forlì; Pesaro e Urbino → Pesaro; Massa-Carrara → Massa; Sud Sardegna → Carbonia; Verbano-Cusio-Ossola → Verbania; Monza e della Brianza → Monza.

**Decisione presa.** Universo = **109 comuni capoluogo**, dall'elenco ufficiale ISTAT, inclusi i tre di Barletta-Andria-Trani. La provincia resta una variabile, così l'analisi può essere condotta sia per comune (109) sia per ambito provinciale (107).

**Stato: completato.** Il frame è in `frame.csv` — 109 righe, 20 regioni, **17.507.731 abitanti** complessivi, circa il 30% della popolazione italiana: cifra da riportare nel paper come misura della copertura. Distribuzione per classe demografica: 11 comuni oltre 250.000 abitanti, 32 tra 100.000 e 250.000, 41 tra 50.000 e 100.000, 25 sotto i 50.000.

### A.3 Le variabili binarie richieste sono troppo grossolane: proposta di codebook esteso

Tre criticità nel set di colonne proposto:

1. **"No" ambiguo.** In una ricognizione desk, *assenza di prova* non è *prova di assenza*. Un piano può esistere ma non essere pubblicato; una consultazione può esserci stata senza comunicato stampa. Serve un terzo valore.
2. **Binario troppo povero per la Fase 2.** "Coinvolgimento disabili sì/no" collassa realtà molto diverse (una citazione in delibera vs. un tavolo permanente con le associazioni). Serve una scala ordinale.
3. **Nessuna tracciabilità.** Senza data di accesso, URL di provenienza dell'informazione e livello di confidenza, i risultati non sono replicabili né verificabili dai revisori — e i siti comunali cambiano continuamente.

**Codebook proposto per la Fase 1** (le colonne richieste sono tutte presenti, in grassetto; le altre sono aggiunte):

| # | Campo | Tipo | Note |
|---|---|---|---|
| 1 | `id_comune` | ISTAT 6 cifre | chiave di join con i dati demografici |
| 2 | **`comune`** | testo | denominazione ISTAT ufficiale |
| 3 | `provincia` / `sigla` | testo | |
| 4 | **`regione`** | testo | |
| 5 | **`abitanti`** | intero | |
| 6 | **`abitanti_data_rif`** | data | es. 01/01/2026, fonte unica per tutti |
| 7 | `classe_demografica` | ordinale | <50k / 50–100k / 100–250k / >250k — variabile esplicativa |
| 8 | `citta_metropolitana` | sì/no | variabile esplicativa |
| 9 | `rischio_prevalente` | opz. | possibile moderatore (sismico, idraulico, vulcanico) |
| 10 | **`piano_presente`** | sì / no / non reperibile online | il terzo valore è essenziale |
| 11 | **`piano_anno`** | anno | |
| 12 | `piano_anno_fonte` | enum | delibera / frontespizio / metadati file / data pubblicazione pagina |
| 13 | `piano_pre_post_2025` | derivata | rispetto al 22/03/2025 |
| 14 | **`piano_url`** | URL | pagina di atterraggio |
| 15 | `piano_n_file` | intero | |
| 16 | `piano_formato` | enum | PDF testo / PDF scansione / HTML / misto — **predice l'accessibilità, dato prezioso per la Fase 2** |
| 17 | **`coinvolgimento_disabili`** | ordinale 0–3 | v. scala sotto |
| 18 | `coinvolgimento_evidenza` | testo | citazione letterale che giustifica il codice |
| 19 | `coinvolgimento_url` | URL | news, delibera, verbale |
| 20 | **`materiali_comunicativi`** | sì / no / non reperibile | opuscoli, brochure, video, infografiche rivolti alla popolazione |
| 21 | `materiali_tipo` | multi-scelta | opuscolo / video / infografica / pagina web / app / LIS / CAA / easy-to-read / altra lingua |
| 22 | **`materiali_url`** | URL | |
| 23 | `coordinamento_locale` | sì/no/nr | struttura ex Indicazioni 2025 istituita dal Sindaco |
| 24 | `censimento_persone` | sì/no/nr | banca dati o auto-mappatura volontaria (es. "Io mi abilito", Alessandria) |
| 25 | `file_scaricati` | lista | nomi file nella cartella `piani/` |
| 26 | `confidenza` | alta/media/bassa | |
| 27 | `data_accesso` | data | |
| 28 | `archivio_url` | URL | snapshot Wayback Machine |
| 29 | `note` | testo libero | |
| 30 | `coder` | id agente/persona | per il calcolo dell'affidabilità |

**Scala del coinvolgimento (campo 17)** — ordinale, codificabile da fonti *esterne* al piano:
- **0** — nessuna evidenza pubblica di coinvolgimento
- **1** — menzione generica (es. "sentite le associazioni") senza soggetti né atti identificabili
- **2** — coinvolgimento documentato: associazioni/enti nominati, tavolo, consultazione pubblica, incontro con verbale
- **3** — coinvolgimento strutturato e continuativo: co-progettazione, partecipazione a esercitazioni, organismo permanente

**Confine Fase 1 / Fase 2 (da tenere rigido).** La Fase 1 codifica **solo ciò che è visibile dall'esterno del documento**: sito, news, delibere, pagine di protezione civile. L'analisi del *contenuto* dei PDF (misure specifiche, strumenti di comunicazione, accessibilità dei file) è Fase 2. Mescolare i due livelli nella stessa passata è la causa più comune di incoerenze di codifica. Il campo 16 (formato) è l'unica eccezione, perché è un metadato tecnico rilevabile in automatico.

### A.4 Affidabilità della codifica

Per un paper peer-reviewed serve una misura di affidabilità:
- **doppia codifica indipendente** su un campione casuale del **20%** (≈22 comuni) da parte di due agenti distinti, senza visibilità reciproca;
- calcolo di **Cohen's κ** (o Krippendorff's α per le variabili ordinali); soglia accettabile κ ≥ 0,70;
- **riconciliazione arbitrata** dei disaccordi (terzo codificatore o revisione umana) e aggiornamento del codebook;
- registro delle regole di decisione emerse durante la riconciliazione, da allegare al paper come materiale supplementare.

### A.5 Volume di download: serve una politica esplicita

Il caso Roma è istruttivo e **non è un'eccezione fortunata, è un problema di scala**: la scheda del Piano 2024 contiene 8 fascicoli (~60 MB), i relativi allegati, un opuscolo, una brochure in inglese e **un numero molto elevato di cartografie e piani speditivi** (la pagina supera i 100.000 caratteri di solo elenco). Scaricare tutto per 109 comuni può significare decine di GB — su una cartella **Google Drive sincronizzata**, con conseguenze su banda e quota.

Politica proposta:
- **Scaricare sempre**: relazione/i generale/i, fascicoli tematici di rischio, allegati testuali, materiali divulgativi (opuscoli, brochure, locandine), delibera di approvazione se disponibile.
- **Non scaricare, ma censire in un indice CSV** (nome + URL + dimensione): tavole cartografiche, shapefile, ortofoto, piani speditivi per singolo corso d'acqua. Servono raramente all'analisi testuale e pesano il 90% del volume.
- **Tetto per comune**: 300 MB; oltre, si registra il superamento e si decide caso per caso.
- Scaricare in una **cartella di staging locale** (fuori da Google Drive) e spostare nella cartella di lavoro solo dopo la validazione, per non sincronizzare scarti e file corrotti.

### A.6 Convenzione di denominazione dei file

Regola proposta, estensione di quella richiesta:

```
piani/<Comune>/<Comune>_<anno>[_<NN>]_<Argomento>.pdf
```

- `<Comune>`: denominazione ISTAT, spazi → `-`, accenti e apostrofi translitterati (`Forlì` → `Forli`, `L'Aquila` → `L-Aquila`, `Reggio nell'Emilia` → `Reggio-nell-Emilia`)
- `<anno>`: anno di aggiornamento del piano (4 cifre); se ignoto → `s.d.`
- `<NN>`: numero d'ordine del fascicolo a due cifre, **solo** se il piano è multi-fascicolo, per preservare la sequenza originale
- `<Argomento>`: titolo del fascicolo in CamelCase, max 40 caratteri
- materiali comunicativi in `materiali/<Comune>/` con lo stesso schema e argomento `Opuscolo`, `Brochure`, `Video`, ecc.

Esempi:
```
piani/Roma/Roma_2024_01_InformazioneGenerale.pdf
piani/Roma/Roma_2024_07_RischioSismico.pdf
materiali/Roma/Roma_2024_Opuscolo.pdf
piani/Firenze/Firenze_2022_PianoProtezioneCivile.pdf
```

Un file `piani/_manifest.csv` associa ogni file locale al suo URL di origine, alla data di download, alla dimensione e all'hash SHA-256 (verifica di integrità e deduplicazione).

### A.7 Aspetti etici e di liceità

Non emergono criticità sostanziali — si tratta di documenti pubblici di amministrazioni pubbliche — ma per completezza metodologica:
- rispetto di `robots.txt` e **rate limiting** (max ~1 richiesta/secondo per dominio), con *user-agent* identificabile che dichiari la finalità di ricerca;
- i piani sono tipicamente soggetti a riuso ex d.lgs. 36/2006; si cita sempre la fonte e non si ridistribuiscono i PDF, solo i riferimenti;
- **nessun dato personale**: se un piano contenesse elenchi nominativi di persone con disabilità (evenienza non remota e di per sé un *finding* rilevante), il file **non va conservato**: si annota l'occorrenza nel campo note e si segnala la criticità nel paper in forma aggregata e non identificativa.

---

## Parte B — Architettura multi-agente

### B.1 Principio di fondo

L'errore tipico in questo genere di raccolte è affidare agli agenti compiti deterministici. La regola seguita qui è:

> **Gli agenti fanno ricerca e giudizio; gli script fanno download, normalizzazione e assemblaggio.**

Gli agenti **non** scrivono mai sul file finale: ogni agente scrive **un solo file JSON per comune** in una cartella di raccolta. Un passo deterministico valida gli schemi e costruisce la tabella. Questo elimina conflitti di scrittura, rende ogni comune ri-eseguibile singolarmente e dà un audit trail completo.

### B.2 Pipeline a cinque stadi

```
STADIO 0 — FRAME (deterministico, nessun agente)
  Elenco ISTAT capoluoghi + popolazione + regione  ->  frame.csv  (109 righe)  [FATTO]

STADIO 1 — PILOTA (1 agente + revisione umana)
  10 comuni stratificati -> calibrazione codebook, stima tempi/costi

STADIO 2 — RICOGNIZIONE (N agenti paralleli, il cuore del lavoro)
  Agente Scout, 1 istanza per lotto di 4-6 comuni
  -> raccolta/<id_comune>.json

STADIO 3 — VERIFICA (agenti paralleli, su sottoinsieme)
  Agente Verificatore: tutti i casi "no"/"non reperibile"/confidenza bassa
  + doppia codifica cieca sul 20% del campione
  -> verifica/<id_comune>.json

STADIO 4 — ACQUISIZIONE (script Python, nessun agente)
  Download, rinomina, manifest, hash, rilevazione PDF testo vs scansione

STADIO 5 — CONSOLIDAMENTO (script + 1 agente di QA)
  Merge, calcolo kappa, controlli di coerenza -> censimento_fase1.xlsx/.csv
```

### B.3 Specifica degli agenti

**Agente `scout` — ricognizione per comune**

*Compito:* per ciascun comune del lotto, eseguire una sequenza di ricerca fissa e restituire il JSON del codebook.

*Protocollo di ricerca obbligatorio* (da eseguire in ordine, fermandosi quando l'esito è conclusivo):
1. `site:comune<X>.it piano protezione civile` e `site:comune<X>.it piano emergenza`
2. sezione *Amministrazione trasparente* → Pianificazione / Atti generali; Albo pretorio per la delibera di approvazione
3. sito o pagina dedicata della protezione civile comunale (spesso su dominio o sottodominio distinto)
4. repository regionale dei piani comunali (Lombardia, Marche, Toscana, Emilia-Romagna, Piemonte e altre ne hanno uno) — **scorciatoia ad alta resa, da provare presto**
5. news/comunicati: `<comune> piano protezione civile disabilità`, `<comune> protezione civile associazioni disabili`, `<comune> piano emergenza persone con disabilità`, `<comune> delibera piano protezione civile <anno>`
6. materiali divulgativi: `<comune> opuscolo protezione civile cittadini`, `<comune> cosa fare in caso di emergenza`

*Vincoli:* non apre i PDF del piano (è Fase 2); non inferisce; se non trova, codifica `non reperibile` e **elenca nel campo note le query effettuate**; cita sempre l'URL a supporto di ogni codice ≠ 0.

*Output:* un JSON validato contro lo schema; rifiuto se il JSON non valida.

**Agente `verificatore` — secondo passaggio**

Riceve il JSON dello scout **senza i suoi codici** (per la doppia codifica cieca) oppure **con** i codici (per la verifica mirata dei "non reperibile"). Usa percorsi alternativi: cache dei motori, Wayback Machine, contatti pubblicati, siti di associazioni locali, stampa locale. È l'agente che recupera i casi difficili ed è ragionevole dargli un modello più capace.

**Agente `qa` — controllo finale**

Legge la tabella consolidata e segnala: incoerenze interne (es. `piano_presente=no` ma `piano_url` valorizzato), anni fuori range, URL duplicati tra comuni diversi, outlier (capoluoghi grandi senza piano — plausibili ma da ricontrollare), campi evidenza vuoti a fronte di codici > 0.

### B.4 Modelli consigliati

| Stadio | Agente | Modello | Motivazione |
|---|---|---|---|
| 0 | — | script Python | deterministico |
| 1 | pilota | **Opus 5** (`claude-opus-5`) | il pilota definisce le regole di codifica: serve il modello migliore, usato su 10 casi soltanto |
| 2 | scout ×20 | **Sonnet 5.5** (`claude-sonnet-5-5`) | è il collo di bottiglia per volume: 109 comuni × molte chiamate web. Ottimo rapporto qualità/costo su tool-use ripetitivo e output strutturato |
| 3 | verificatore | **Opus 5** | casi ambigui, ricerca creativa di fonti alternative, arbitrato: qui la capacità di ragionamento paga |
| 3b | doppia codifica | **Sonnet 5.5** | deve essere *indipendente*, non necessariamente più forte; usare lo stesso modello dello scout rende il κ interpretabile come affidabilità della procedura |
| 4 | — | script Python | download, hash, rinomina |
| 5 | qa | **Opus 5** | poche chiamate, giudizio su tutto il dataset |
| **Fase 2** | analisi documentale | **Opus 5** | lettura critica di PDF lunghi, valutazione dell'accessibilità, interpretazione normativa |

**Parallelismo.** Lotti da 4–6 comuni per agente, 4–6 agenti contemporanei. Lotti più grandi degradano la qualità sugli ultimi comuni del lotto; lotti da 1 moltiplicano l'overhead di contesto.

**Nota sul costo.** La voce dominante è lo Stadio 2. Lo Stadio 1 (pilota) serve proprio a misurare il costo e il tempo medio per comune prima di impegnarsi sul resto: se il pilota mostra numeri fuori budget, si riduce l'ampiezza del protocollo di ricerca (es. si elimina il passo 6) prima di scalare, non dopo.

### B.5 Struttura delle cartelle

```
Articolo Emergency Management/
├─ FASE1_piano_di_lavoro.md          (questo documento)
├─ codebook.md                        (regole di codifica, versionato)
├─ frame.csv                          (universo: comuni, regione, abitanti)
├─ raccolta/        <id>.json         (output grezzo scout)
├─ verifica/        <id>.json         (output verificatore + doppia codifica)
├─ censimento_fase1.csv / .xlsx       (tabella finale)
├─ affidabilita.md                    (kappa, disaccordi, riconciliazioni)
├─ piani/           <Comune>/...      (PDF scaricati + _manifest.csv)
├─ materiali/       <Comune>/...      (materiali comunicativi)
├─ scripts/                           (frame, download, merge, qa)
└─ log/                               (query eseguite, errori, URL falliti)
```

### B.5-bis Robustezza degli agenti — lezione appresa sul campo

Due agenti dello Stadio 2 (Veneto e Campania, 10 comuni) sono andati **in stallo per assenza di progresso** e hanno perso **l'intero lavoro**: zero file su disco. La causa prossima è una richiesta di rete appesa senza timeout; la causa vera è un difetto del mio disegno dei prompt.

**Il difetto.** Avevo chiesto agli agenti di produrre «un file JSON per comune», senza specificare *quando* scriverlo. Gli agenti hanno ragionevolmente accumulato i risultati e scritto alla fine. Un singolo blocco di rete dopo quattro comuni su cinque ha quindi azzerato tutto, invece di costare un comune.

**Le quattro regole aggiunte a ogni prompt da qui in avanti:**

1. **Persistenza incrementale.** Il JSON di un comune si scrive **appena quel comune è finito**, prima di iniziare il successivo. È la regola che converte un fallimento catastrofico in un fallimento parziale.
2. **Timeout espliciti.** Ogni richiesta con `--max-time 45` e `--connect-timeout 15`. Senza timeout, un server lento non rallenta l'agente: lo uccide.
3. **Verifica senza scaricare.** Per accertare esistenza e dimensione di un documento si usa `HEAD` o `-r 0-0`, mai il download completo. I piani pesano decine di MB e le cartografie molto di più.
4. **Due tentativi e avanti.** Se una fonte non risponde, si annota l'ostacolo in `ostacoli_tecnici` e si procede. L'insistenza su una fonte morta è il modo più comune di esaurire il tempo disponibile.

**E una regola di dimensionamento:** i lotti con carico tecnico alto vanno **spezzati**. Il Veneto è stato diviso in 3 + 2 comuni proprio perché la ricetta MyPortal richiede molte chiamate per comune. Il costo di un agente in più è trascurabile rispetto al costo di un lotto perso.

**Generalizzazione per il paper**, nella parte metodologica sull'uso di agenti: in una raccolta dati distribuita su agenti, *la granularità della persistenza deve coincidere con la granularità dell'unità di analisi*. Qui l'unità è il comune, quindi si scrive per comune. È un principio trasferibile a qualunque censimento condotto con questa architettura, e non è ovvio a priori: lo si impara perdendo dieci comuni.

### B.6 Rischi e mitigazioni

| Rischio | Mitigazione |
|---|---|
| Siti comunali instabili o offline | snapshot Wayback Machine per ogni URL citato (campo 28) |
| Allucinazione di URL o anni | ogni codice ≠ 0 richiede URL + citazione letterale; lo script di QA verifica gli HTTP 200 |
| Deriva di codifica tra lotti successivi | codebook congelato dopo il pilota; versionato; modifiche solo con ri-codifica dei lotti precedenti |
| Piani disponibili solo su richiesta / accesso civico | codificare `non reperibile` ed evidenziarlo come *finding*: la non pubblicazione è di per sé un deficit di accessibilità |
| Volume di download | politica §A.5 + tetto per comune |
| Piani "nascosti" in portali regionali | passo 4 del protocollo + mappa preliminare dei repository regionali |

---

## Parte C — Cronoprogramma

| | Attività | Output |
|---|---|---|
| **1** | Decisioni di Parte D; costruzione `frame.csv`; mappa dei repository regionali | frame.csv, codebook v0.1 |
| **2** | Pilota su 10 comuni stratificati | codebook v1.0 congelato, stima costi |
| **3** | Stadio 2 su tutti i capoluoghi, a lotti | raccolta/*.json |
| **4** | Stadio 3: verifica + doppia codifica 20% | verifica/*.json, affidabilita.md |
| **5** | Stadio 4: download e manifest | piani/, materiali/ |
| **6** | Stadio 5: consolidamento, QA, statistiche descrittive | censimento_fase1.xlsx |
| **7** | Passaggio alla Fase 2 | griglia di analisi documentale |

Campione stratificato per il pilota, proposta: Roma, Milano (grandi) · Bologna, Perugia, Pescara, Catanzaro (medi) · Sondrio, Isernia, Oristano, Belluno (piccoli).

---

## Parte D — Decisioni assunte (7 ottobre 2026)

| | Decisione | Scelta |
|---|---|---|
| 1 | Universo | **109 comuni capoluogo** da elenco ISTAT, inclusi i tre di Barletta-Andria-Trani |
| 2 | Fonte demografica | **ISTAT POSAS al 1° gennaio 2025**, allineata all'anno delle Indicazioni operative; data di riferimento registrata in colonna |
| 3 | Ampiezza del download | **Solo documenti testuali**; cartografie e shapefile censiti in indice CSV ma non scaricati; tetto 300 MB/comune |
| 4 | Profondità del coinvolgimento | **Scala ordinale 0-3**, binarizzabile a posteriori in sì/no |
| 5 | Affidabilità | **Doppia codifica cieca sul 20%** (22 comuni) con calcolo di Cohen's κ |

### Stato di avanzamento

- [x] **Stadio 0 — frame**: `frame.csv`, 109 comuni
- [x] Codebook v0.1
- [x] **Stadio 1 — pilota su 10 comuni** (3 agenti Opus 5 in parallelo): Roma, Milano, Bologna · Perugia, Pescara, Catanzaro · Sondrio, Isernia, Oristano, Belluno. QA: 0 errori.
- [x] **Codebook v1.0 congelato** — 19 proposte adottate, 5 accorpate, 3 respinte (§8 del codebook)
- [x] Toolchain Stadi 3-5: `scripts/consolida.py`, `scripts/scarica.py`, `scripts/affidabilita.py`
- [x] Campione per la doppia codifica estratto con seme fisso: `log/campione_doppia_codifica.txt`
- [ ] **Integrazione v1.0 dei 10 comuni del pilota** (10 campi nuovi da compilare) — prossimo passo
- [ ] Stadio 2 — ricognizione sui restanti 99
- [ ] Stadio 3 — verifica e doppia codifica
- [ ] Stadio 4 — acquisizione
- [ ] Stadio 5 — consolidamento

### Esiti del pilota (10 comuni)

| Variabile | Esito |
|---|---|
| `piano_presente` | **10/10 sì**, ma con tre modalità di reperimento diverse |
| `coinvolgimento_disabili` | **0 in 10 casi su 10**, nessun caso dubbio |
| `coordinamento_locale` | `nr` in 10/10 (mai `no`: nessuna fonte attesta l'assenza) |
| `censimento_persone` | 1 sì (Bologna), 9 `nr` |
| `materiali_comunicativi` | 7 sì, 3 `nr` — **ma con la soglia v1.0 il conteggio scende** |
| Materiali accessibili (LIS, CAA, easy-to-read, braille, sottotitoli) | **0 su 10** |

**Costo misurato:** ~16-18 chiamate web e ~16-25 minuti per comune. Il caso costoso non è il comune ricco di materiale, ma quello dove non si trova nulla e il protocollo va eseguito fino in fondo per giustificare un `nr`.
**Proiezione sui 99 restanti:** ~1.700 chiamate web, 30-40 ore di lavoro agente, ~20 agenti Sonnet 5.5 a lotti di 4-6 comuni.

### Correzioni al piano emerse dal pilota

1. **I portali regionali non sono una scorciatoia.** La v0.1 li indicava come "ad alta resa, da provare presto": resa **zero** su otto regioni verificate. *PPC online* della Lombardia è un sistema di redazione riservato agli uffici tecnici; l'Emilia-Romagna pubblica solo piani regionali e provinciali. Sostituiti dalla tabella al §7 del codebook. Unica eccezione confermata: le **Marche**, che hanno un repository reale e per di più un allegato di linee guida sulle persone con disabilità.
2. **L'operatore `site:` di WebSearch non è affidabile.** Riscontrato in modo indipendente da due agenti su tre. Il passo 1 del protocollo è stato sostituito dalla ricerca interna del sito comunale (`?s=`), che è lo strumento a resa più alta, e dalla Wayback CDX API.
3. **Wayback Machine non è utilizzabile in scrittura** (429 sull'API di disponibilità, timeout su `/save/`): verificato direttamente. R7 riscritta su archiviazione locale dell'HTML.
4. **`curl` batte WebFetch** come metodo primario: WebFetch è andato in timeout a 300 s dove `curl` ha risolto in 2 secondi.

### Fonti dei dati del frame

- Elenco comuni e flag capoluogo: ISTAT, *Elenco dei comuni italiani* (codici delle unità amministrative territoriali), scaricato il 7 ottobre 2026
- Popolazione: ISTAT, *Popolazione residente per età, sesso e stato civile al 1° gennaio 2025* (POSAS), file comunale
