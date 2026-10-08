# Ricognizione strategica pre-Stadio 2

**Data di esecuzione:** 8 ottobre 2026 · **Agente:** ricognizione strategica (Opus 5)
**Scopo:** verificare, *prima* della ricognizione sui 99 comuni restanti, (1) due possibili fonti di validazione di massa e la tabella dei portali regionali, (2) i casi italiani di contrasto fuori campione.
**Vincolo rispettato:** nessun altro file del progetto è stato modificato. Il codebook v1.0 e i JSON in `raccolta/` non sono stati toccati. Le correzioni che questo documento propone al §7 del codebook sono **segnalate, non applicate**.

> **Metodo.** `curl` da shell come strumento primario, Wayback CDX API per la ricostruzione dei domini dismessi, `WebSearch` in modalità `extended` per l'individuazione dei portali, `WebFetch` solo come fallback su un dominio protetto da CAPTCHA. Nessun CAPTCHA è stato risolto.

---

## Sintesi in tre righe

1. **Esiste una fonte di validazione di massa nazionale** — l'XLSX allegato alla pagina DPC "Piani di protezione civile comunali: dati di dettaglio" — che copre **109 capoluoghi su 109**.
2. **Tre regioni offrono scorciatoie forti** (FVG, Toscana, Campania: 19 capoluoghi) che portano fino al rango `delibera` di `piano_anno_fonte`. **Le Marche no: l'ipotesi del §7 era sbagliata.**
3. **La variabile dipendente non sarà costante.** Messina (capoluogo) documenta un coinvolgimento di livello 2–3. Il pilota 0/10 è un artefatto del protocollo, non un dato di realtà.

---

# COMPITO 1 — Fonti di validazione di massa

## 1a. Portale dei piani comunali delle Marche — **ipotesi smentita**

### Esito: il portale esiste, ma **non è un repository dei piani comunali**

| Verifica | Esito |
|---|---|
| `regione.marche.it/portals/0/Protezione_Civile/Piani-Comunali/2026/` | **404** sull'host `www`. Il percorso corretto è sull'host **`static.regione.marche.it`**, dove la cartella `2026/` esiste e i file rispondono 200 (il listing di directory dà 403: nessun indice navigabile) |
| La cartella contiene i piani dei comuni marchigiani? | **No.** Contiene esclusivamente la DGR regionale, il documento di indirizzi e i suoi 8 allegati |
| Esiste un indice dei comuni dotati di piano? | **No.** La pagina istituzionale di atterraggio (`/Regione-Utile/Protezione-Civile/Prevenzione/Pianificazione`) pubblica: piano regionale, 5 piani provinciali, 6 piani di emergenza dighe, indirizzi per i piani comunali. **Nessun piano comunale, nessun elenco** |
| Copre i piani di Ancona, Ascoli Piceno, Fermo, Macerata, Pesaro (e Urbino)? | **No, nessuno** |

**Correzione da portare al §7 del codebook:** la riga «Marche — **sì**, repository reale» è **errata**. Il valore corretto di `portale_regionale_piani` per le Marche è **`no`**. L'errore nasce dall'avere interpretato la cartella `Piani-Comunali/` come contenitore dei piani: contiene gli *indirizzi per* i piani.

**Ostacolo tecnico rilevato:** `www.regione.marche.it` serve una **Radware CAPTCHA page** agli automatismi (`ostacoli_tecnici = captcha`). L'host `static.regione.marche.it` risponde invece normalmente ai `GET` su file diretti. Per il lotto Marche dello Stadio 2: **usare `static.` per i file, non tentare il CAPTCHA**.

### Il file di linee guida sulla disabilità esiste ed è un reperto di prim'ordine

**Esiste.** Due versioni, sostanzialmente identiche:

- `https://static.regione.marche.it/portals/0/Protezione_Civile/Piani-Comunali/2026/Allegato_2_linee_guida_persone%20con%20disabilit%C3%A0.pdf` — **vivo, HTTP 200**, 260.222 byte, 8 pagine
- la versione 2024 allo stesso nome senza `2026/` — **404 dal vivo**, recuperata da Wayback (snapshot `20260113191227`), 260.240 byte

Il `diff` fra le due versioni testuali restituisce **due sole differenze**: «Direzione» → «Dipartimento» Protezione Civile e l'aggiornamento toponomastico «Colbordolo» → «Vallefoglia (Colbordolo)». **Il contenuto prescrittivo è invariato dal giugno 2024.**

#### Forza giuridica e cronologia

| | |
|---|---|
| **Titolo** | *Allegato 2 — Linee guida per l'inclusione delle persone con disabilità nella pianificazione. Indirizzi regionali per una efficace inclusione delle persone con disabilità nelle attività di pianificazione dell'emergenza a livello comunale* |
| **Autore** | Regione Marche, Dipartimento Protezione Civile e Sicurezza del Territorio |
| **Natura** | Allegato 2 **di 8** all'*ALLEGATO A — Indirizzi per la predisposizione dei piani comunali di protezione civile* |
| **Primo atto** | **D.G.R. n. 942 del 17 giugno 2024** (D.Lgs. 1/2018 art. 11 c. 1 lett. b) — edizione 2024 degli Indirizzi |
| **Atto vigente** | **D.G.R. n. 44 del 26 gennaio 2026**, che approva i nuovi *Indirizzi regionali per la predisposizione dei Piani Comunali di Protezione Civile* in attuazione dell'art. 11 c. 1 lett. b) del D.Lgs. 1/2018 **e dell'art. 15 della L.R. 29 maggio 2025, n. 7 «Sistema Marche di protezione civile»**, sostituendo la DGR 942/2024 |
| **Forza** | **Atto di indirizzo regionale vincolante nel senso dell'art. 11 del Codice**: la Regione formula gli indirizzi, il Comune vi si conforma nel redigere il piano. Non è una sanzione, ma è il parametro di conformità del piano comunale |
| **Da quando** | **17 giugno 2024** — cioè **nove mesi prima** delle Indicazioni operative nazionali del 10 marzo 2025 |

> **Il dato cronologico è il più importante per il paper.** Le Marche impongono ai propri comuni l'inclusione delle persone con disabilità nella pianificazione **da prima** dell'atto nazionale. Questo trasforma la regione da semplice covariata a **quasi-esperimento naturale**: un gruppo di 5 capoluoghi esposti al trattamento in anticipo, confrontabili con i restanti 104.

#### Cosa chiede ai Comuni — sintesi analitica

Il documento è un vademecum per i Sindaci, esplicitamente fondato sul **modello sociale della disabilità dell'OMS** integrato dal modello basato sui diritti umani, e sulla constatazione che «la maggior parte delle persone con disabilità non partecipa, o comunque non partecipa costantemente, alle attività di pianificazione e gestione dell'emergenza». Richiede:

1. **Ridenominazione della funzione di supporto del COC.** «Si suggerisce di utilizzare una differente definizione per tale funzione, modificandola in funzione di supporto "Sanità – veterinaria – assistenza sociale – **disabilità**" o "assistenza socio-sanitaria e disabilità"», con personale formato nella gestione delle persone con disabilità.
2. **Censimento territoriale e mappatura** delle persone con disabilità, con uso dell'**ICF** (OMS), alimentato da uffici comunali, strutture sanitarie di Area Vasta, MMG/PLS, associazioni di categoria, volontariato; incluse le persone dipendenti da apparecchiature elettromedicali a domicilio. Tratta estesamente la base giuridica privacy (parere del Garante 2006, D.Lgs. 101/2018 artt. 2-sexies, 75, 82) e indica che il Comune deve adeguare il proprio **regolamento consiliare** con la scheda-tipo approvata dal Garante.
3. **Piattaforme di auto-mappatura volontaria**: «piattaforme informatiche inserite nel sito web di ogni Comune, dove le persone con disabilità (o tramite loro parenti/assistenti) abbiano la possibilità di registrarsi volontariamente».
4. **Rete di supporto territoriale** con istituzioni, ASUR, MMG/PLS, associazioni di categoria e volontariato, rafforzata da accordi formali e — passaggio decisivo — «deve essere coinvolta per l'elaborazione e la realizzazione dei piani di emergenza, **tramite l'istituzione di tavoli di lavoro, seminari tematici a cui dovranno partecipare le persone con disabilità**».
5. **Allertamento e comunicazione accessibili**: «i Comuni prevedano nel piano di emergenza procedure specifiche per allertare, informare e comunicare con le persone con disabilità»; nei luoghi dedicati «risultano utili i **segnali Braille** e la creazione di documenti in formati facilmente leggibili e comprensibili, il supporto da parte di persone addestrate e i servizi di mediazione, specialmente guide, lettori e **interpreti professionisti esperti nel linguaggio dei segni**».
6. **Il piano stesso in versioni accessibili**: «per quanto attiene alle persone con disabilità deve esistere in versioni accessibili, quali **lingua dei segni, in braille o in formato di file sonoro**».
7. **Accessibilità e mappatura delle aree di emergenza** (D.M. 236/1989), con requisiti dettagliati da riportare nel piano, mezzi di trasporto adeguati e ausili.
8. **Esercitazioni e formazione** con partecipazione delle persone con disabilità, e «promuovere il dialogo tra i responsabili della pianificazione e i rappresentanti delle associazioni per persone con disabilità e **il coinvolgimento di questi ultimi nei processi decisionali** legati alla pianificazione dell'emergenza».

Cita inoltre la **Consulta regionale per la Disabilità** (L.R. 18/1996, art. 6) e ne elenca nominativamente le associazioni aderenti — ANFFAS, ENS, UIC, UILDM, ANMIC, ANMIL, Lega del Filo d'Oro, APM e altre: **un elenco pronto di soggetti attesi** nei campi `coinvolgimento_soggetti` per i capoluoghi marchigiani.

Il documento-madre (*Indirizzi*, ed. 2024, 121 pagine) a sua volta dedica il §4.2.G a «Il servizio sanitario e l'assistenza alle persone in condizioni di fragilità sociale, **con disabilità** e la tutela dei minori», rinvia esplicitamente all'Allegato 2, e contiene un capitolo autonomo **«La partecipazione dei cittadini all'attività di pianificazione di protezione civile»** (art. 18 c. 2 del Codice) che prescrive l'individuazione degli stakeholder, un cronoprogramma della partecipazione e una **relazione conclusiva** del percorso partecipativo. Quella relazione, se pubblicata, è la prova citabile ideale per la scala del §3.

#### Valutazione dell'ipotesi «le Marche scorano più alto»

**Evidenza raccolta, conclusione sospesa come richiesto.** Elementi a favore:

- Obbligo regionale esplicito, datato giugno 2024, confermato e rinnovato nel gennaio 2026.
- **Caso di attuazione documentato fuori campione**: il **Comune di Osimo (AN)**, piano approvato il **23/12/2024**, recepisce espressamente «la Delibera di Giunta della Regione Marche riguardante i nuovi Indirizzi per la predisposizione dei piani comunali di protezione civile del 2024» e include misure a tutela delle persone vulnerabili e le Linee guida per l'inclusione (fonte: `abiliaproteggere.net`, 28/04/2025).
- Densità anomala di comuni marchigiani nell'osservatorio di settore: Osimo, Grottammare, Porto Recanati, Monte Urano, Comunanza, Fossombrone, Montecassiano, Filottrano, Jesi, Monte Roberto, Numana, Sant'Ippolito, Fano, Falconara Marittima — più i capoluoghi Ascoli Piceno, Pesaro, Macerata.

Elementi di cautela:

- Tutti i casi noti riguardano **contenuti del piano** (misure, elenchi), non il **processo** di redazione. La scala del §3 misura il processo. L'obbligo regionale potrebbe quindi alzare `impegno_inclusivo`, `censimento_persone` e i campi di Fase 2 **senza** alzare `coinvolgimento_disabili`.
- I piani dei 5 capoluoghi marchigiani non sono stati aperti (R1). La verifica è di Stadio 2.

**Raccomandazione:** trattare `linee_guida_regionali_disabilita = si` per le Marche come **variabile di contesto regionale pre-registrata**, e prevedere nel disegno un confronto Marche (5) vs resto (104). Se emergesse un effetto, è un risultato pubblicabile; se non emergesse, è un risultato ancora più interessante (l'indirizzo regionale non si traduce in processo partecipativo).

---

## 1b. Portale governance del rischio del DPC — **portale dismesso, documenti recuperati**

### Il portale non è più navigabile

`governancerischio.protezionecivile.gov.it` risponde **HTTP 200 su qualunque percorso**, ma serve sempre la **stessa pagina di errore di 24.548 byte** («Si è verificato un errore… la pagina che state cercando non è al momento disponibile»). Verificato su 7 percorsi distinti, inclusa la radice. **Il dominio è di fatto dismesso.** I 404 dei motori di ricerca non erano un errore di indicizzazione: il portale è spento.

### La struttura reale, ricostruita via Wayback CDX

La CDX API su `matchType=domain` ha restituito **1.993 URL distinti**. Il portale era un **Liferay**; i documenti stavano in cartelle numerate sotto `/documents/20182/<folderId>/`:

| folderId | Contenuto |
|---|---|
| `229883` | **Attività trasversali A** (metodologia nazionale) — include `A3.2 Scheda analisi Piano protezione civile` e `A4.3 Valutazione Piano protezione civile` |
| `229901` | Linee guida e deliverable A (`A32_LG1`, `A43_LG1`, `A43_LG1_Allegato1`, …) |
| `229886` / `229889` / `229892` / `229895` / `229898` | Deliverable regionali **BAS / CAL / CAM / PUG / SIC** |
| `229904`–`229916` | Deliverable B per regione (`B22<REG>_LG1_25032021` + 4 allegati ciascuno) |

Il documento `CAL_F3.1 Analisi e valutazione Piani comunali` esiste ed è stato **scaricato dall'archivio** (snapshot `20240610110629`, 3,67 MB, 44 pagine, PDF testuale).

### Cosa contiene — e cosa **non** contiene

**Identificazione.** *Attività CAL_F3.1: Predisposizione delle Linee Guida per l'aggiornamento dei piani di emergenza e delle procedure operative — «Procedure di analisi e valutazione dei piani comunali per determinarne priorità di aggiornamento a scala comunale e di CT», Versione 1.1, pubblicato il 13/12/2021.* Programma **PON Governance e Capacità Istituzionale 2014-2020**, DPC con affidamento di servizi al **CNR-IGAG**.

**Contesti territoriali coperti.** 10 CT su 5 regioni, **circa 90 piani comunali**:

| Regione | CT 1 | CT 2 |
|---|---|---|
| Basilicata | Lauria (13 comuni) | Rionero in Vulture (9) |
| Calabria | Cariati (8) | **Catanzaro (9)** |
| Campania | Pozzuoli (5) | Giugliano in Campania (7) |
| Puglia | Castellaneta (6) | Lucera (17) |
| Sicilia | Catania (8) | Castelvetrano (9) |

**Il CT Catanzaro include effettivamente il capoluogo** (Catanzaro, indicato come *Comune di Riferimento*, 90.612 ab.) insieme ad Amato, Marcellinara, Miglierina, San Pietro Apostolo, Settingiano, Simeri Crichi, Soveria Simeri, Tiriolo. Fra i 109 capoluoghi dell'universo i CT ne toccano **al massimo due**: Catanzaro, e potenzialmente Catania (il CT Catania va verificato su `SIC_F3.1`, anch'esso archiviato e scaricabile).

**La metodologia.** *Content analysis* sul piano come unità di analisi. Una **Scheda di Analisi in 7 sezioni** (1 Riferimenti generali · 2 Approvazione e aggiornamento · 3 Inquadramento del territorio · 4 Individuazione dei rischi e scenari · 5 Modello di intervento · 6 Formazione ed informazione · 7 Schede tecniche e allegati) con **395 campi**, da cui si derivano **98 elementi di valutazione** punteggiati 0/1/2, aggregati in «caratteristiche di qualità» secondo un adattamento di Berke & Godshalk, *Searching for the Good Plan*.

### ⚠️ Il reperto decisivo: lo strumento ufficiale è **cieco all'inclusività**

Ricerca sistematica sul testo integrale dei termini `disabil*`, `fragil*`, `inclusiv*`, `specifiche necessità`, `non autosufficien*`, `lingua dei segni`, `persone con`: **zero occorrenze pertinenti.** Le uniche occorrenze di «vulnerabilità» sono nel senso **fisico-sismico** («presenza di analisi di pericolosità, esposizione e vulnerabilità»), cioè la vulnerabilità degli edifici.

**Nessuna delle 7 sezioni, nessuno dei 395 campi, nessuno dei 98 elementi di valutazione misura l'inclusività o la disabilità.** La sezione 6 «Formazione ed informazione» misura se il piano prevede informazione alla popolazione *in ordinario* e *in emergenza* — un binario sì/no sull'esistenza, senza alcun criterio di accessibilità.

> Questo **non** è un esito negativo per il paper: è un risultato in sé. Il DPC, insieme al CNR-IGAG, ha costruito e applicato lo strumento nazionale più sofisticato di valutazione della qualità dei piani comunali — 395 campi, 98 indicatori, ~90 piani — **e vi ha omesso del tutto la dimensione dell'inclusione**. È l'argomento più forte disponibile per la sezione «gap nella letteratura e negli strumenti» dell'introduzione: la nostra non è una misura ridondante rispetto a una valutazione ufficiale già esistente, perché quella valutazione **non misura questo**.

### Non è utilizzabile come validazione di `piano_presente` / `piano_anno`

Tre ragioni, ciascuna sufficiente:

1. **Dati aggregati, non per comune.** Gli anni dei piani compaiono solo come percentuali di CT e come mappe tematiche (immagini raster non estraibili). Esempio, CT Catanzaro: «% di Piani con anno > 2016: 33%; % di Piani con anno > 2011: 66%». Il nome di Catanzaro non è mai associato a un anno nel testo.
2. **Copertura irrilevante.** Al massimo 2 capoluoghi su 109.
3. **Fonte non raggiungibile dal vivo.** Solo archivio: incompatibile con la logica del codebook, che per `piano_reperimento` tratta il solo-archivio come deficit.

### La pagina nazionale DPC — **questa sì, è la fonte di validazione di massa**

**URL vivo:** `https://servizio-nazionale.protezionecivile.gov.it/it/approfondimento/piani-di-protezione-civile-comunali-dati-di-dettaglio/`
(il vecchio `www.protezionecivile.gov.it/it/approfondimento/...` dà 404: il contenuto è migrato sul sottodominio `servizio-nazionale`.)

**Il dato.** «In totale, dunque, dei **7.898** Comuni delle Regioni […], il **96,04%** — pari a **7.585** Comuni — dispone di un piano di protezione civile.»

**Date — attenzione, sono due e divergono:**

| Elemento | Data |
|---|---|
| Data di pubblicazione della pagina | **21 luglio 2022** |
| «Ultimo aggiornamento» dichiarato per la tabella regionale | **settembre 2024** |
| Nome dell'allegato per comune | `pianicomunali-21072022-pubblicazione-su-sito-dpc.xlsx` → **21 luglio 2022** |

**Incoerenza interna da registrare nel paper:** i totali interni al foglio XLSX **non coincidono** con quelli della tabella in pagina. Esempi: Sicilia 190 (XLSX) vs 250 (pagina); Calabria 392 vs 403; Campania 486 vs 530; Basilicata 123 vs 109 (qui il foglio è *più alto* della pagina). **La tabella aggregata è di settembre 2024, il dettaglio per comune è di luglio 2022.** Vanno citati come due fonti distinte.

**Disaggregazione.** Entrambe. La pagina dà la tabella per Regione/P.A. (21 righe + totale). L'allegato XLSX dà **l'elenco nominativo per comune**, in 21 fogli regionali, con colonne `Provincia | Comune | Pianificazione di emergenza` (valori `si`/`no`). **Solo il foglio Calabria** aggiunge le colonne `Anno`, `Interfaccia` e `Note`.

#### Copertura sui 109 capoluoghi — verificata

Join effettuato fra `frame.csv` (109 righe) e i 21 fogli dell'XLSX, con normalizzazione dei nomi:

- **108/109 trovati per corrispondenza diretta.** L'unico mancato è **Bolzano**, presente nel foglio *P.A. Bolzano* come **«Bolzano/Bozen» → `si`** (nome bilingue). **Copertura effettiva: 109/109.**
- **`si` esplicito: 95 capoluoghi.**
- **`no` esplicito: 5** — **Agrigento, Como, Enna, Pavia, Prato**.
- **Cella vuota: 9, tutti del foglio Piemonte** — Alessandria, Asti, Biella, Cuneo, Novara, Torino, Verbania, Vercelli (+ Alessandria). **Non è un dato mancante:** il foglio Piemonte reca in testa la nota «*È riportato soltanto l'elenco dei comuni con piano, è in fase di redazione l'elenco completo*». La presenza in elenco **equivale a `si`**; l'assenza non significa nulla.
- Per la **Calabria** si ottiene anche l'anno: Catanzaro **2009**, Reggio di Calabria **2008**; Cosenza, Crotone e Vibo Valentia hanno la colonna anno vuota.

**Conseguenza.** `piano_presente` ha una fonte di raffronto esterna, istituzionale e citabile per **tutti e 109** i capoluoghi. I 5 `no` (Agrigento, Como, Enna, Pavia, Prato) sono i soli casi in cui una fonte attesta positivamente l'assenza al 2022 — rilevante per la regola **R4**, che riserva il codice `no` proprio a questo.

**Cautele obbligatorie.**
- Il dato è **del 2022** e autodichiarato dalle Regioni: `si` nel 2022 non prova la reperibilità online nel 2026, e `no` nel 2022 non la esclude oggi. **Non sostituisce la ricerca**: è un controllo incrociato e un innesco per lo Stadio 3.
- Nota metodologica utile per l'introduzione: la pagina DPC dichiara che, dopo la ricognizione sul *numero*, «*saranno raccolte le informazioni sugli anni di elaborazione e aggiornamento dei piani, sugli scenari di rischio […] e sulle modalità di informazione ai cittadini*». **Quella seconda fase non risulta mai pubblicata.** È un'altra conferma che il censimento che stiamo facendo non esiste già.

**File scaricati e disponibili per lo script dello Stadio 4:**
`pianicomunali-21072022-pubblicazione-su-sito-dpc.xlsx` (263 KB) · `piani-comunali-archivio_1.zip` (versione archivio) — entrambi linkati dalla pagina sopra.

---

## 1c. Tabella dei portali regionali — **completa, 20 regioni + 2 Province autonome**

Pronta da incollare in sostituzione del §7. Le righe in corsivo nella colonna *Verificato* erano già presenti nella v1.0 e non sono state ri-verificate; tutte le altre sono state verificate l'8 ottobre 2026.

| Regione / P.A. | `portale_regionale_piani` | Verificato | `linee_guida_regionali` | `linee_guida_regionali_disabilita` | Note operative |
|---|---|---|---|---|---|
| Abruzzo | `no` | *sì (v1.0)* | D.G.R. 521 del 23/07/2018 | n.v. | |
| Basilicata | `no` | sì | *Linee guida per la pianificazione comunale di protezione civile* + *Manuale operativo* (PDF su `protezionecivile.regione.basilicata.it/protcivbas/`) | no | Pagina «Piani di Protezione Civile Comunale»: solo estratto del piano regionale e documenti di indirizzo. Nessun elenco né documento comunale |
| Calabria | `no` | *sì (v1.0)* | D.G.R. 160 del 22/04/2025 | n.v. | Il foglio Calabria dell'XLSX DPC è l'unico con la colonna `Anno` |
| Campania | `no` **ma indice pubblico ad alta resa** | sì | **D.G.R. n. 738 del 07/12/2023** (BURC n. 89 del 18/12/2023) | no | ⭐ `regione.campania.it/aree-tematiche/protezione-civile/piani-comunali-protezione-civile` pubblica **`20260608elencoPiani.pdf`** (21 pagine): per ogni comune ISTAT, **numero e data della delibera di approvazione**, tipo (CC/GC/CS), provvedimenti di aggiornamento e **link al piano**. Dichiara 537/550 comuni (97,64%) |
| Emilia-Romagna | `no` | *sì (v1.0)* | indirizzi DGR 1439/2018 | n.v. | Resta valido il pattern `terredargine.it` (§7 v1.0) |
| **Friuli-Venezia Giulia** | **`si` — unico repository pubblico pieno d'Italia** | sì | L.R. 64/1986 e **D.G.R. 99/2008** (piano comunale standard predisposto dalla Regione per ogni comune) | no | ⭐⭐ v. scheda dedicata sotto |
| Lazio | `no` | sì | D.G.R. 363/2014 e **D.G.R. 415/2015** (aggiornamento linee guida piani emergenza comunali) | no — **ma** D.G.R. **795 dell'11/12/2018** su *indicazioni operative per la protezione dei minori nella pianificazione di emergenza comunale* | Nessun elenco regionale dei comuni con piano. Precedente dei minori interessante: dimostra che il Lazio sa emanare indirizzi su gruppi vulnerabili specifici, e non l'ha fatto per la disabilità |
| Liguria | `no` | sì | **D.G.R. n. 832 del 04/08/2023** (recepimento Direttiva PCM 30/04/2021) + «Libro Blu» ed. 2020 | no | Nessun elenco pubblico |
| Lombardia | `no` — *PPC online* è sistema di **redazione** riservato | *sì (v1.0)* | — | n.v. | |
| **Marche** | **`no`** ⚠️ **correzione: la v1.0 diceva `si`** | sì | **D.G.R. 44 del 26/01/2026** (sostituisce D.G.R. 942 del 17/06/2024), *Indirizzi regionali per la predisposizione dei Piani Comunali di Protezione Civile*, in attuazione D.Lgs. 1/2018 art. 11 c. 1 lett. b) e **L.R. 29/05/2025 n. 7** | **`si`** — **Allegato 2**, v. §1a | Cartella `Piani-Comunali/` = **solo indirizzi regionali**, nessun piano comunale, nessun indice. `www.` protetto da CAPTCHA Radware; usare **`static.regione.marche.it`** |
| Molise | `no` | *sì (v1.0)* | — | n.v. | |
| Piemonte | `no` | sì | *Linee Guida per la redazione dei Piani Comunali di Protezione Civile*, Settore Protezione Civile, **2004** (parte I e II + allegati) | no | Il **Geoportale Piemonte** espone un dataset dei comuni dotati di piano (metadato `r_piemon:17155aed-…`): elenco, **non** documenti. Nell'XLSX DPC il foglio Piemonte elenca **solo** i comuni *con* piano |
| **Puglia** | `no` | sì | **D.G.R. n. 1414 del 30/07/2019**, *Linee Guida per la Redazione dei Piani di Protezione Civile Comunali* (prodotte nell'ambito del PON Governance 2014-2020) | no | `protezionecivile.regione.puglia.it/elenco-comuni-piani-emergenza-comunale` pubblica l'elenco per provincia, **ma è incompleto**: fra gli 8 capoluoghi pugliesi compaiono solo **Bari, Foggia, Andria, Trani**; mancano Brindisi, Lecce, Taranto, Barletta benché il DPC dia la Puglia al 100%. **Usabile solo come prova positiva, mai come prova di assenza.** La redazione passa dalla piattaforma **SINAPSI**, riservata e con SPID |
| Sardegna | `no` | *sì (v1.0)* | censimento tabellare 2014 (All. 8, Delib. Com. Ist. n. 1 del 18/12/2014) | n.v. | |
| Sicilia | `no` | sì | — (nessuna linea guida regionale reperita) | no | `regione.sicilia.it/.../dipartimento-protezione-civile` pubblica decreti, ordinanze e avvisi sismici. Nessuna sezione pianificazione comunale. **Regione con la copertura più bassa d'Italia: 63,94%** secondo il DPC |
| **Toscana** | `no` per i documenti, **`si` di fatto per l'indice** | sì | **D.G.R. 911 del 01/08/2022** (adozione Direttiva PCM 30/04/2021 per redazione, valutazione, approvazione e aggiornamento dei piani comunali) + **Decreto Dirigenziale n. 19247 del 29/09/2022** (procedure tecniche di valutazione); **D.D. n. 1796 del 30/07/2025** per il *Catalogo digitale piani* | no — ma esiste una *scheda di autovalutazione* del piano comunale in Word/ODF | ⭐⭐ v. scheda dedicata sotto |
| P.A. **Trento** | `parziale` — da riverificare | parzialmente | *Esempio di testo base del piano comunale di protezione civile* (`protezionecivile.tn.it`) | no | Il portale `territorio.provincia.tn.it` espone una sezione **«Consultazione piani di protezione civile»** con una versione **pubblica** (download del piano comunale) e una riservata. L'URL reperito è su un dominio legacy e non si è potuto confermare l'app viva: **da riverificare all'avvio del lotto Trentino** (1 solo capoluogo). Il Comune di Trento pubblica comunque il proprio piano in PDF |
| P.A. **Bolzano** | `no` | sì | — | no | `data.civis.bz.it/dataset/piani-di-protezione-civile-comunali-ppcc`: dataset **geografico** «Copertura Piani di protezione civile comunali con stato d'elaborazione» (INSPIRE, CC0), dichiarato **provvisorio** e ad aggiornamento irregolare. È uno *stato*, non un repository |
| Umbria | `no` | *sì (v1.0)* | linee guida regionali disponibili | n.v. | |
| **Valle d'Aosta** | `no` | sì | *Linee guida per la pianificazione comunale*, **1ª edizione 2006**; piano prototipo fornito ai comuni | no | `regione.vda.it/protezione_civile/.../pianipc/` elenca **solo piani regionali e di comprensorio** (viabilità, dighe, impianti a fune, black-out, pandemico, trafori). Cartografie di rischio su **Geoprociv**, riservato con password ai comuni |
| Veneto | `no` | *sì (v1.0)* | DGR 1480/2025, L.R. 13/2022 art. 14 c. 8, DGR 659/2025 | n.v. | Resta cruciale la ricetta **MyPortal 3** del §5 |

`n.v.` = non verificato in questa ricognizione (riga ereditata dalla v1.0).

### ⭐⭐ Friuli-Venezia Giulia — l'unico repository pubblico vero

**`https://pianiemergenza.protezionecivile.fvg.it/`** — «Per ogni Comune della regione FVG la Direzione regionale della Protezione Civile ha predisposto il **Piano Comunale di Emergenza Standard**».

**Struttura dell'API, ricavata da `/packs/js/home-*.js`:** il `<select id="select_pe">` della home contiene i **codici ISTAT regionali** di tutti i comuni e reindirizza a **`/municipalities/<codice>`**. Da lì:

| Percorso | Contenuto |
|---|---|
| `/municipalities/<cod>` | Scheda del comune, stato del piano, fase operativa |
| `/municipalities/<cod>/sections` | Articolazione A–C del piano |
| **`/municipalities/<cod>/sections.pdf`** | **Il piano completo in PDF, scaricabile senza autenticazione** |
| **`/municipalities/<cod>/sections/attachments`** | **Indice degli allegati, che si apre con gli estremi della delibera di approvazione**, e include i **«Pieghevoli aree di attesa»** (materiali per la popolazione) |

**I 4 capoluoghi FVG risolti in una chiamata ciascuno** (verifiche `HEAD`/`-r 0-0`, nessun piano aperto — compatibile con R1):

| Comune | Codice | `sections.pdf` | **Delibera di approvazione** | `piano_anno` atteso |
|---|---|---|---|---|
| **Trieste** | 32006 | 200, 4.526.732 byte | **Delibera CC n. 41/2024 del 16/09/2024** — «Aggiornamento "Piano comunale di emergenza di Protezione Civile" del Comune di Trieste» | 2024 |
| **Udine** | 30129 | 200, 3.203.978 byte | **Delibera CC n. 39/2026 del 25/05/2026** — «Aggiornamento del Piano di Protezione Civile Comunale» | 2026 |
| **Gorizia** | 31007 | 200, 5.343.897 byte | **Delibera CC n. 33/17 del 18/12/2017** — «L.R. 64/1986 e DGR 99/2008. Approvazione del Piano comunale delle emergenze di protezione civile del Comune di Gorizia» | 2017 |
| **Pordenone** | 93033 | 200, 3.947.493 byte | **Delibera GC n. 3/18 del 11/01/2018** (aggiornamento) e **Delibera CC n. 31/14 del 07/07/2014** (approvazione originaria) | 2018, con `piano_anno_min`/generale 2014 — v. **R6(a)-(b)** |

Ogni scheda allegati elenca 60–75 voci, comprese decine di **pieghevoli delle aree di attesa**: candidati diretti per `materiali_comunicativi` (da valutare contro la soglia del §2.5 — sono prodotti per la cittadinanza e distinti dalla scheda del piano, ma pubblicati sul portale regionale, non comunale: **caso da arbitrare esplicitamente**).

> **`piano_anno_fonte = delibera`** — rango più alto della gerarchia — per 4 capoluoghi, senza aprire un solo piano.

### ⭐⭐ Toscana — mappa regionale con anno, stato e link, per tutti i comuni

La pagina **`regione.toscana.it/catalogo-digitale-piani`** ospita la **«Mappa regionale di consultazione dei piani comunali di protezione civile»**: «La mappa sottostante raccoglie i collegamenti ai piani di protezione civile di quei Comuni che ci risulta che li abbiano ad accesso pubblico».

È una Google My Map, **`mid=1L3KfijYhiiuqfPSy_jqGjcR-X-YKOq4`**, estraibile integralmente in una chiamata:

```
https://www.google.com/maps/d/kml?mid=1L3KfijYhiiuqfPSy_jqGjcR-X-YKOq4&forcekml=1
```

**273 placemark**, uno per comune toscano, ciascuno con: codice ISTAT comunale e provinciale, ASL, tipo di gestione associata, **Stato Pianificazione**, **Anno di AGGIORNAMENTO**, trasmissione al Catalogo Digitale Piani, telefono di emergenza e **link al piano**.

**Tutti e 10 i capoluoghi toscani sono presenti:**

| Comune | ISTAT | Stato Pianificazione | Anno | URL del piano |
|---|---|---|---|---|
| Arezzo | 051002 | FASE DI PREDISPOSIZIONE | 2017 | `comune.arezzo.it/area-tematica/protezione-civile` |
| **Firenze** | 048017 | ISTRUITO OK | 2024 | `protezionecivile.comune.fi.it/pagina/piano-comunale-di-protezione-civile` |
| Grosseto | 053011 | ISTRUITO OK | 2024 | `new.comune.grosseto.it/web/uffici/protezione-civile/` |
| Livorno | 049009 | FASE DI PREDISPOSIZIONE | 2024 | `comune.livorno.it/protezione-civile/piano-comunale-protezione-civile` |
| Lucca | 046017 | ISTRUITO OK | 2016 | `comune.lucca.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/298` |
| Massa | 045010 | ISTRUITO OK | 2025 | `comune.massa.ms.it/pagina/piano-comunale-di-protezione-civile` |
| Pisa | 050026 | APPROVATO | 2024 | `comune.pisa.it/Amministrazione/Documenti-e-dati/Documenti-tecnici-di-supporto/Piano-di-Protezione-Civile` |
| Pistoia | 047014 | ISTRUITO DA INTEGRARE | 2020 | `comune.pistoia.it/aree-tematiche/protezione-civile/piano-di-protezione-civile` |
| **Prato** | 100005 | APPROVATO | 2023 | `protezionecivile.comune.prato.it/it/pianificazione-2024/pagina4228.html` |
| Siena | 052032 | FASE DI PREDISPOSIZIONE | 2018 | `comune.siena.it/node/1728` |

Distribuzione dello stato sui 273 comuni toscani: `FASE DI PREDISPOSIZIONE` 84 · `ISTRUITO DA INTEGRARE` 63 · `APPROVATO` 48 · `ISTRUITO OK` 29 · `DA AVVIARE AGGIORNAMENTO` 22 · `INVIATO A RT ISTRUTTORIA IN CORSO` 14 · `NESSUNA INFO` 10 · `ADOTTATO` 3.

**Tre avvertenze importanti.**
1. **Prato è nell'XLSX DPC 2022 come `no`, qui è `APPROVATO` con anno 2023.** Nessuna contraddizione: il piano è successivo. È la dimostrazione migliore del perché il dato DPC 2022 non può essere usato da solo.
2. `Stato` e `Anno` vanno letti insieme: `FASE DI PREDISPOSIZIONE` + 2017 (Arezzo) significa *piano vigente del 2017, aggiornamento in corso*, non *piano assente*.
3. **Questa fonte non rientra nella gerarchia di `piano_anno_fonte` del §2.2** (che prevede `delibera > titolo_piano > titolo_file > dichiarazione_in_pagina > data_pubblicazione_pagina > non_determinabile`). Una dichiarazione dell'ente regionale vigilante non è nessuna di queste. **Va usata come controllo incrociato e come innesco, non come fonte primaria del campo**, per non violare un codebook congelato. Se il team volesse valorizzarla, serve una modifica del codebook e la ri-codifica del pilota (Oristano, Belluno, …), che R-§8 impone.

---

# COMPITO 2 — Casi di contrasto fuori campione

> **Tutti i casi di questa sezione sono comuni NON capoluogo e vanno tenuti in un dataset separato.** Non entrano nei 109 e non concorrono ad alcuna statistica dell'universo. La loro funzione è dimostrare che il fenomeno misurato *può* assumere valori diversi da 0, cioè che la variabile dipendente non è costante per costruzione.

## 2.1 Cernobbio (CO) — **la grafia è corretta, ma la qualifica di «comune pilota» non è confermata**

**Grafia.** `Cernobbio`, provincia di **Como**, Lombardia. Confermata da due testate locali indipendenti e dai comunicati istituzionali. **Non è un capoluogo**, quindi fuori campione.

**Correzione al briefing.** Nessuna fonte qualifica Cernobbio come *comune pilota dell'attuazione delle Indicazioni operative 2025*. Quello che è documentato è diverso e va descritto con precisione: Cernobbio ha **ospitato un'esercitazione nazionale organizzata dal Dipartimento** nell'ambito della **VII Settimana nazionale della Protezione Civile**. Chiamarlo «comune pilota» nel paper sarebbe un'affermazione non sostenuta.

**Cosa è stato fatto.** Il **7 ottobre 2025**, iniziativa intitolata **«Verso una pianificazione di protezione civile inclusiva»**, articolata in due parti:
- una **tavola rotonda** presso la scuola secondaria di primo grado «Don Marmori»;
- due **scenari operativi sul campo**: simulazione di **evacuazione dell'Istituto scolastico di Campo Solare** con studenti, docenti e personale, «con particolare attenzione agli alunni con disabilità o fragilità», e un **allontanamento assistito presso un Centro Diurno** (il Servizio socioeducativo «Il Sorriso»).

**Soggetti coinvolti.** Dipartimento della Protezione Civile (organizzatore) con il Capo Dipartimento **Fabio Ciciliano**; **Ministro per le disabilità Alessandra Locatelli**; assessore regionale lombardo alla Protezione civile **Romano La Russa**; sindaco di Cernobbio **Matteo Monti**; Prefetto di Como **Corrado Conforto Galli**; Presidente della Provincia di Como **Fiorenzo Bongiasca**; Comando provinciale Vigili del fuoco di Como; **Cooperativa Il Sorriso di Cernobbio**; **Istituto Comprensivo di Cernobbio**.

**Esiti dichiarati.** Citazione letterale del Ministro Locatelli: «Un'iniziativa preziosa che ha visto una grande sinergia tra istituzioni, forze dell'ordine, protezione civile territoriale e nazionale, amministrazioni locali e associazioni […] Grazie alla **Cooperativa Il Sorriso** di Cernobbio e all'**Istituto Comprensivo** di Cernobbio per essersi messi in gioco per l'addestramento di insegnanti e bambini.»

**Documentazione pubblica.**
- `https://www.espansionetv.it/2025/10/07/protezione-civile-a-tutela-delle-persone-con-disabilita-esercitazione-a-cernobbio/`
- `https://www.ciaocomo.it/2025/10/07/a-cernobbio-la-protezione-civile-si-esercita-per-essere-sempre-piu-inclusiva-anche-nelle-grandi-emergenze/314441/`

**Codice §3 che assegnerei: 3 (coinvolgimento strutturato).** Il criterio «partecipazione di persone con disabilità a esercitazioni» è soddisfatto letteralmente ed è **l'unico esempio pienamente documentato trovato in questa ricognizione**.
*Citazione a supporto (≤300 car.):* «è stata simulata l'evacuazione d'emergenza dell'Istituto scolastico di Campo Solare e del Servizio socioeducativo il Sorriso, con particolare attenzione per le persone con disabilità e le loro esigenze».
**Riserva da annotare:** il coinvolgimento è su un'**esercitazione** promossa dal Dipartimento, non sulla **redazione del piano comunale**. Per R9 (conservatività) e per la natura di misura di processo della scala, un codificatore rigoroso potrebbe assegnare 2. **Da arbitrare dal team; io propongo 3 con riserva esplicita in `note`.**

## 2.2 Milazzo (ME) — **verificato**

**Comune di Milazzo**, provincia di Messina, Sicilia. Non capoluogo. ~30.000 abitanti.

**Verifica tecnica.** L'URL noto `www.comune.milazzo.me.it/argomenti-2/piano-di-emergenza-comunale-p-e-c-aggiornamento-2024/` restituisce oggi **404** («No umbraco document matches the URL»): il sito è migrato a Umbraco. **La pagina è viva sul sottodominio legacy `ex.comune.milazzo.me.it`**, raggiunto tramite la **ricerca interna del sito** (`/?s=piano+di+emergenza+comunale`, passo 1 del protocollo §5 — che si conferma lo strumento a resa più alta).

**Confermato.** La pagina *Piano di Emergenza Comunale (P.E.C.) — Aggiornamento 2024* elenca 13 relazioni, fra cui:

> **«11 PIANO DI EMERGENZA – EMERGENZA E DISABILITÀ»**

con link diretto a `https://ex.comune.milazzo.me.it/wp-content/uploads/2024/09/11.-EMERGENZA-E-DISABILITA.pdf` (percorso di caricamento **settembre 2024**, coerente con «Aggiornamento 2024»).

Il piano consta di **39 elaborati** (38 in un unico zip + 1 PDF) e di allegati fra cui «Allegato 8 – Elenco Associazioni di volontariato» e «Allegati 20-21-22-23 – Norme comportamentali rischi». La relazione 13 risulta modificata come da **Delibera di G.M. n. 105 del 19/05/2025**.

**Precedente rilevante.** `abiliaproteggere.net`, 14/11/2022: «Comune di Milazzo: avviato il censimento delle persone con fragilità per l'aggiornamento del Piano di Protezione Civile» — il censimento precede di due anni l'elaborato.

**Codice §3 che assegnerei: 0, con `impegno_inclusivo` e `censimento_persone` valorizzati.**
**Motivazione, importante per la coerenza del codebook:** l'esistenza di una sezione del piano dedicata alla disabilità è una proprietà del **contenuto** del documento, non del **processo** di redazione. Nessuna fonte esterna al piano documenta il coinvolgimento di soggetti. Per la scala del §3 vale **0**. *(Non ho aperto il PDF: R1 lo vieta e questo caso non è un materiale comunicativo.)* È il gemello perfetto del caso Bologna che ha motivato il campo `impegno_inclusivo` nel §2.4, e ne conferma la necessità.

## 2.3 Altri casi fuori campione trovati

La ricerca attiva ha prodotto un risultato che eccede la richiesta e che merita una segnalazione autonoma al §3.1 qui sotto. Di seguito i casi singoli meglio documentati.

### Fiesole (FI) — ~14.000 ab. — **il caso di contrasto più forte dopo Cernobbio**

**Progetto «Tutti insieme abilmente»** del Servizio di Protezione Civile comunale, **selezionato fra i 42 progetti nazionali individuati come buone pratiche dall'Osservatorio sulle buone pratiche di protezione civile del Dipartimento**, presentato nelle giornate del **30 giugno e 7 luglio 2025** presso la sede operativa del DPC.

**Soggetti:** associazioni di volontariato del territorio (**Fratellanza Popolare Valle del Mugnone**), **centro di socializzazione pomeridiano «Una Casa a Caldine»**, Comando Vigili del Fuoco di Firenze; sindaco Cristina Scaletti, assessore alla Protezione Civile Andrea Cammelli.

**Contenuto:** «finalizzato a incrementare, **nelle persone con disabilità**, la consapevolezza dell'importanza dell'[autoprotezione] in ambito di Protezione Civile, **attraverso percorsi formativi e attività pratiche**».

**URL:** `https://www.abiliaproteggere.net/2025/07/13/osservatorio-buone-pratiche-di-protezione-civile-riconoscimento-per-il-progetto-tutti-insieme-abilmente-del-comune-di-fiesole/`
Precedente dello stesso comune: convegno sulla gestione della disabilità in caso di terremoto, 07/05/2024 (`/2024/05/07/comune-di-fiesole-convegno-gestione-disabilita-terremoto/`).

**Codice §3: 3.** Partecipazione continuativa e co-progettuale di persone con disabilità, con riconoscimento istituzionale nazionale.
*Citazione:* «Il progetto, realizzato in collaborazione con le associazioni di volontariato del territorio […] coinvolge il centro di socializzazione pomeridiano "Una Casa a Caldine", ed è finalizzato a incrementare, nelle persone con disabilità, la consapevolezza dell'importanza dell'[autoprotezione] in ambito di Protezione Civile, attraverso percorsi formativi e attività pratiche.»

### Osimo (AN) — ~35.000 ab. — **il test dell'ipotesi marchigiana**

Piano di protezione civile **approvato il 23/12/2024**, redatto in recepimento della **D.G.R. Marche 942/2024** e dei suoi Indirizzi. Prevede misure a tutela delle persone vulnerabili, la funzione «Sanità, assistenza sociale e veterinaria» con impiego di medici ASL nel COC e **scheda SVEI**, e «la predisposizione e l'aggiornamento degli elenchi della popolazione con particolari problematiche ed esigenze».

**URL:** `https://www.abiliaproteggere.net/2025/04/28/comune-di-osimo-attenzione-alle-persone-con-disabilita-e-inclusione-nella-pianificazione/`

**Codice §3: 0**, con `impegno_inclusivo = si` e `censimento_persone = si`.
*Citazione:* «Il Piano del Comune di Osimo ha previsto misure a tutela delle persone vulnerabili e con disabilità. […] È prevista, inoltre, la predisposizione e l'aggiornamento degli elenchi della popolazione con particolari problematiche ed esigenze […] sia per quanto concerne l'inclusione nelle attività di pianificazione.»

**Perché è il caso-chiave per l'ipotesi marchigiana:** mostra che l'indirizzo regionale si traduce in **contenuti del piano**, non (o non ancora) in **processo partecipativo**. Se il pattern si ripete sui 5 capoluoghi marchigiani, la conclusione del paper sarà che l'obbligo regionale sposta `impegno_inclusivo` e `censimento_persone` **senza** spostare `coinvolgimento_disabili`: un risultato netto e difendibile.

### Cinisello Balsamo (MI) — ~75.000 ab. — **caso negativo istruttivo, da non contare**

Accordo con l'**Associazione Sordi** cittadina, rinnovato per il terzo anno consecutivo (gennaio 2024), per il supporto ai cittadini sordi che si rivolgono agli sportelli e ai servizi comunali, con «realizzazione di un percorso di aggiornamento e formazione per le associazioni del territorio che hanno necessità di entrare in contatto con persone sorde, come ad esempio la [Protezione Civile]».

**URL:** `https://www.abiliaproteggere.net/2024/01/10/associazione-sordi-accordo-comune-cinisello-balsamo/`

**Codice §3: 0.** Pur essendoci un'associazione di rappresentanza nominata e un atto formale, l'accordo riguarda i **servizi comunali in generale**, non il piano di emergenza. Ricade nella logica della **lista nera del §4** («serve evidenza che si sia occupata del piano di emergenza»). **Lo riporto proprio perché serve come esempio-limite per la formazione dei codificatori dello Stadio 2:** è il tipo di caso su cui la codifica diverge e il κ si abbassa.

### Altri comuni non capoluogo con evidenza, da istruire nello Stadio 3

Tutti da `abiliaproteggere.net`, con URL ricostruibile dallo slug. Non li ho aperti uno per uno; li elenco come **inventario operativo verificato nell'esistenza**, non come casi codificati.

| Comune | Prov. | Anno | Oggetto | Campo atteso |
|---|---|---|---|---|
| Piano di Sorrento | NA | 2024 | esercitazione 6-7 dicembre **con evacuazione di persone non autosufficienti** | `coinvolgimento` 2–3 |
| Castellanza | VA | 2024 | simulazione incidente ferroviario in galleria, **fra gli scenari la presenza di persone con disabilità** | `coinvolgimento` 2 |
| Grottammare | AP | 2023 | **bozza del piano di protezione civile inclusivo** pubblicata online | `impegno_inclusivo` |
| Santeramo in Colle | BA | 2021 | la disabilità nel piano di protezione civile | `impegno_inclusivo` |
| Rende | CS | 2019 / 2025 | collaborazione con **ANGLAT**; piano aggiornato 2025 | `coinvolgimento` 2 |
| Monte di Procida | NA | 2024 | **mappa interattiva delle persone fragili** | `censimento_persone` |
| Baronissi | SA | 2026 | **registro delle persone con specifiche necessità** | `censimento_persone` |
| Genzano | RM | 2026 | **kit calamità per persone adulte con disabilità** | `materiali_comunicativi` |
| Cervia | RA | 2026 | attuazione delle **Indicazioni operative persone con specifiche necessità** | `impegno_inclusivo` |
| Viterbo | VT | 2021 / 2025 | interpretariato **LIS**; «SOS Polizia Locale» per cittadini sordi | `materiali_tipo = lis` |
| Alcamo | TP | 2023 | **SOS Sordi** attivato dalla Polizia Locale | `materiali_tipo = lis` |
| Jesi · Filottrano · Monte Roberto · Numana · Fano · Falconara M. · Sant'Ippolito · Monte Urano · Porto Recanati · Comunanza · Fossombrone · Montecassiano | AN/AP/PU/MC | 2023-2026 | piani inclusivi, censimenti fragili, misure persone vulnerabili | **blocco marchigiano: materiale per il test dell'ipotesi §1a** |
| Brancaleone · Spezzano della Sila · Longobucco · Mendicino · San Pietro in Guarano · Palmi · Rosarno | CS/RC | 2019-2026 | censimenti disabilità, «soccorso senza barriere» | `censimento_persone` |

## 2.4 ⭐ Segnalazione autonoma: `abiliaproteggere.net` è un osservatorio nazionale, non un sito di settore

Questa è la scoperta con il maggiore impatto sul costo dello Stadio 2, e va oltre quanto chiesto.

Il sito espone una **sitemap WordPress completa e conforme** (`wp-sitemap.xml` → `post-sitemap.xml` + `post-sitemap2.xml`) da cui si estraggono in **due chiamate** **1.599 URL di post**, con `robots.txt` permissivo (`Disallow: /wp-admin/` soltanto). **158 slug contengono `comune`/`città di`.** La copertura è continuativa **dal 2014 al 7 ottobre 2026**, con cadenza quasi settimanale, e ogni articolo è monografico su un singolo comune e sul singolo adempimento.

Le altre fonti di settore indicate nel briefing (FISH, FAND, UICI, ENS, Anffas) non hanno prodotto nulla di comparabile: sono organizzazioni di advocacy, non censitori. **`abiliaproteggere.net` è, de facto, l'unico censimento italiano esistente di questo esatto fenomeno.**

**Implicazione metodologica a doppio taglio, da gestire esplicitamente nel paper.**
- *Opportunità:* permette di pre-individuare i comuni con segnale **prima** di eseguire il protocollo, riducendo drasticamente il costo dei blocchi B, C e D del §5.
- *Rischio:* se lo Stadio 2 usasse questa fonte come scorciatoia **al posto** del protocollo, la misura smetterebbe di essere una ricognizione indipendente e diventerebbe una ricodifica di un osservatorio altrui, con tutti i suoi bias di selezione (copre ciò che gli viene segnalato). **Va usato come innesco e come rete di sicurezza, mai come fonte unica**, e la cosa va dichiarata in metodologia.
- *Opportunità ulteriore:* la discrepanza fra ciò che l'osservatorio registra e ciò che il protocollo trova autonomamente **è essa stessa un risultato** sulla visibilità pubblica di questi adempimenti.

---

## 2.5 ⚠️ Evidenza **dentro** i 109 — da annotare, non da codificare qui

Come richiesto per Alessandria e Ascoli Piceno, annoto a parte l'evidenza emersa su comuni **capoluogo**. **Nessuno di questi record è stato codificato**: saranno codificati nello Stadio 2 secondo il protocollo pieno. Qui sono *leads*.

### Messina — il caso che smonta l'attesa di una variabile dipendente costante

**Il Consiglio comunale di Messina ha approvato il 3 aprile 2024 l'aggiornamento del Piano di Protezione Civile** (revisione datata settembre 2023), che contiene l'elaborato **«Emergenza e Disabilità»** (sezione 15), già presente nel piano del 2018.

Ma il dato rilevante **non è il contenuto, è il processo**, e due passaggi lo attestano:

> «L'amministrazione comunale ha **organizzato diversi incontri con rappresentanti delle varie tipologie di disabilità**, al fine di comprendere le loro specifiche esigenze e **costituire un gruppo di lavoro dedicato** a gestire organicamente le necessità dei cittadini. All'interno del Centro Operativo Comunale (COC), alla Funzione F9 "Assistenza alla Popolazione", **verrà affiancato un gruppo di persone che rappresenterà le persone con disabilità** e le relative esigenze in situazioni di emergenza su larga scala.»

e, nella Fase 1 del percorso descritto dall'elaborato:

> «incontri con i rappresentanti delle associazioni di volontariato di protezione civile e sociale e **delle associazioni delle persone con disabilità presenti sul territorio**; censimento delle persone non autosufficienti per creare una mappa dettagliata della loro dislocazione sul territorio; il coinvolgimento di personale specializzato sulle disabilità».

**Codice §3 atteso: 2, con seria candidatura al 3** (organismo permanente affiancato alla F9 del COC). **Previsione di impatto: la variabile dipendente non sarà costante.** Il risultato 0/10 del pilota era un artefatto dei comuni estratti e del protocollo, non una proprietà dell'universo.
**URL:** `https://www.abiliaproteggere.net/2024/04/05/emergenza-e-disabilita-comune-di-messina-protezione-civile/`

### Ascoli Piceno — conferma e precisazione

Determina di aggiornamento del piano comunale (approvato nel **maggio 2015**), con costituzione di un **gruppo di lavoro** che include **due esperti esterni**: un ingegnere per l'adeguamento normativo e **un architetto che «si occuperà in via principale dell'aggiornamento del piano riguardo a previsioni, procedure e strumenti atti a formulare risposte congruenti con le specifiche necessità dei cittadini più vulnerabili [nella] prevenzione, pianificazione e gestione dell'emergenza»**. Fonte datata **21/11/2019**.

**Attenzione alla codifica:** sono **professionisti incaricati**, non **rappresentanti delle persone con disabilità**. Per il §3 e per la lista nera del §4 questo **non è coinvolgimento**: è affidamento di competenze tecniche. **Codice atteso: 0, con `impegno_inclusivo = si`.** È un falso positivo molto insidioso e meriterebbe una riga nella lista nera del §4 alla prossima revisione del codebook.
**URL:** `https://www.abiliaproteggere.net/2019/11/21/comune-di-ascoli-piceno-piano-pc-inclusivo/`

### Altri capoluoghi con evidenza già individuata

| Capoluogo | Anno | Oggetto | Campo atteso | URL (slug su `abiliaproteggere.net`) |
|---|---|---|---|---|
| **Genova** | 2025 | **corso di sensibilizzazione LIS** di 20 ore per i volontari del Gruppo Protezione Civile comunale, **in collaborazione con ENS Genova**, 10 lezioni dal 29/03 al 21/06, con «interazioni situazionali […] orientate alle situazioni di emergenza ambientale e climatica in città» | `coinvolgimento` **2** (ENS nominato, atto datato) | `/2025/04/01/protezione-civile-comune-di-genova-corso-sensibilizzazione-lis-per-i-volontari/` |
| **Pesaro** | 2025 | **Protocollo d'intesa inter-istituzionale** siglato il **14/10/2025** in Prefettura, che formalizza il **Nu.V.E.** (Nucleo di Valutazione integrato attivo dal 2022, coinvolge Terzo settore e forze dell'ordine) per la tutela delle persone in condizioni di fragilità e marginalità | `coordinamento_locale` **parziale/si** | `/2025/10/23/comune-di-pesaro-diventa-un-protocollo-dintesa-inter-istituzionale/` |
| **Cosenza** | 2025 | convenzione con l'**ODV «I Falchi»** (selezionata con avviso pubblico) per supporto alla popolazione vulnerabile | `coinvolgimento` **0** — è un organismo di soccorso, v. §4 lista nera | `/2025/07/21/comune-di-cosenza-convenzione-con-lassociazione-falchi/` |
| **Bari** | 2025 | **database delle persone vulnerabili** nel piano di protezione civile | `censimento_persone` | `/2025/04/08/comune-di-bari-database-delle-persone-vulnerabili-nel-piano-di-protezione-civile/` |
| **Bologna** | 2025 | accordo con l'AUSL per localizzare le persone fragili durante le emergenze | conferma il pilota | `/2025/07/07/comune-di-bologna-accordo-con-lausl-...` |
| **Belluno** | 2026 | piano aggiornato, **elenco persone non autosufficienti** | **ri-verificare il pilota** | `/2026/02/17/comune-di-belluno-aggiornato-il-piano-di-protezione-civile-lelenco-persone-non-autosufficienti/` |
| **Firenze** | 2024 / 2026 | nuovo piano; app **«Segnala»** per comunicare con le persone sorde | `materiali_tipo = lis` | `/2024/04/22/...` · `/2026/05/25/segnla-lapp-comune-di-firenze-comunicare-persone-sorde/` |
| **Prato** | 2016 | **Pedius** per i cittadini sordi | `materiali_tipo` | `/2016/07/25/comune-di-prato-e-pedius-insieme-per-i-cittadini-sordi/` |
| **Macerata** | 2026 | censimento digitale dei cittadini fragili | `censimento_persone` | `/2026/03/16/...` |
| **Torino** · **Lecce** · **Taranto** · **Varese** · **Lucca** · **Pisa** · **Pistoia** · **Livorno** · **Padova** · **Vicenza** · **Verona** · **Terni** · **Grosseto** · **La Spezia** · **Forlì** · **Imperia** · **Ragusa** · **Savona** · **Bergamo** · **Trani** | 2016-2026 | piani, censimenti fragili, alert system, misure per persone vulnerabili | vari | v. inventario `post-sitemap` |

**Conteggio:** l'osservatorio ha almeno un articolo su **oltre 25 dei 109 capoluoghi**. Per questi comuni lo Stadio 2 parte con un lead già in mano.

---

# Conseguenze operative per lo Stadio 2

## Scorciatoie da usare, e per quali regioni

| # | Scorciatoia | Regioni / comuni | Risparmio | Rango utilizzabile |
|---|---|---|---|---|
| **1** | **XLSX DPC** `pianicomunali-21072022-…xlsx` — scaricare **una volta**, fare il join su `frame.csv` con normalizzazione dei nomi, allegarlo come colonna di controllo `dpc_2022_piano` | **tutti i 109** | elimina il «costo del nulla»: lo scout sa in partenza se un piano è atteso. Riduce i falsi `nr` | controllo incrociato, **non** fonte di `piano_anno_fonte` |
| **2** | **Portale FVG** `pianiemergenza.protezionecivile.fvg.it/municipalities/<ISTAT>/sections/attachments` | **Trieste, Udine, Gorizia, Pordenone** (4) | ~2 chiamate/comune invece di 16-18 | **`delibera`** — rango massimo. Già raccolti in questo documento |
| **3** | **Elenco Campania** `20260608elencoPiani.pdf` | **Napoli, Salerno, Avellino, Benevento, Caserta** (5) | numero e data della delibera + link, in una chiamata per tutti e cinque | **`delibera`** |
| **4** | **KML Toscana** `maps/d/kml?mid=1L3KfijYhiiuqfPSy_jqGjcR-X-YKOq4&forcekml=1` | **Firenze, Prato, Pistoia, Lucca, Massa, Pisa, Livorno, Arezzo, Siena, Grosseto** (10) | anno, stato, URL per tutti e dieci in una chiamata. Già estratti sopra | controllo incrociato e innesco; il campo va poi ancorato a una fonte della gerarchia §2.2 |
| **5** | **Sitemap `abiliaproteggere.net`** — due chiamate, 1.599 URL, filtro locale sul nome del comune | **tutti i 109**, con resa su ≥25 | sostituisce gran parte dei blocchi **B**, **C** e **D** del §5 nella fase di *individuazione*; il protocollo resta per la *verifica* | innesco — poi si risale alla fonte primaria (delibera, news comunale) |
| **6** | **Ricerca interna del sito comunale** (`/?s=…`) | tutti | confermata ancora una volta: ha risolto Milazzo dove il motore dava 404 | — |

**Riduzione di costo stimata.** 19 capoluoghi (FVG 4 + Campania 5 + Toscana 10) passano da ~16-18 chiamate a ~3-5. Per gli altri 90, lo screening preventivo su XLSX DPC + sitemap abiliaproteggere elimina almeno 3-4 chiamate a vuoto ciascuno. **Proiezione rivista: da ~1.700 a circa 1.100-1.200 chiamate web**, cioè **un risparmio dell'ordine del 30%**, con **qualità superiore**, non inferiore: tre fonti istituzionali portano `piano_anno_fonte` al rango `delibera`, che il protocollo ordinario raggiunge raramente.

## Strade chiuse — non riprovarle

1. **`governancerischio.protezionecivile.gov.it` è spento.** Risponde 200 su tutto servendo la stessa pagina d'errore di 24.548 byte. Accessibile **solo** da Wayback. Non è una fonte di validazione: dati aggregati per contesto territoriale, al massimo 2 capoluoghi su 109.
2. **Il repository regionale delle Marche non esiste.** La riga del §7 va corretta da `si` a `no`. La cartella contiene gli indirizzi *per* i piani, non i piani.
3. **`www.regione.marche.it` serve un CAPTCHA Radware.** Non risolverlo (§5). Usare `static.regione.marche.it` per i file diretti.
4. **L'elenco pugliese dei comuni con piano è incompleto** (mancano 4 capoluoghi su 8 benché il DPC dia la regione al 100%). **Mai usarlo come prova di assenza.**
5. **I portali di Lombardia, Emilia-Romagna, Veneto, Sardegna, Molise, Umbria, Abruzzo, Calabria, Liguria, Lazio, Basilicata, Sicilia, Piemonte, Valle d'Aosta, P.A. Bolzano non pubblicano piani comunali.** La correzione n. 1 del piano di lavoro («i portali regionali non sono una scorciatoia») **resta valida per 15 realtà su 22**. Le eccezioni sono tre, non una, e **non** includono le Marche.
6. **Piattaforme riservate, da non tentare:** *PPC online* (Lombardia), **SINAPSI** (Puglia, SPID + accreditamento), **Geoprociv** (Valle d'Aosta, password ai comuni), area riservata di `pianiemergenza.protezionecivile.fvg.it` (CAS) — quest'ultima però **non serve**, perché il PDF del piano è pubblico.
7. **P.A. Trento: da riverificare**, non da dare per chiusa. La sezione «Consultazione piani di protezione civile» con download pubblico esiste ma è stata reperita su un dominio legacy. Un solo capoluogo in gioco.

## È stata trovata una fonte di validazione di massa utilizzabile?

**Sì, e sono quattro, di tre tipi diversi.**

| Fonte | Cosa valida | Copertura | Giudizio |
|---|---|---|---|
| **XLSX DPC 2022** | `piano_presente` | **109/109** | ✅ **La validazione di massa nazionale cercata.** Da allegare come colonna di controllo e citare nel paper, con l'avvertenza della doppia data (dettaglio 2022 / aggregato settembre 2024) e dell'incoerenza fra i totali del foglio e quelli della pagina |
| **Portale FVG** | `piano_presente`, `piano_anno`, `piano_url`, **delibera**, allegati, materiali | 4/109 | ✅ Qualità massima |
| **Elenco Campania** | `piano_presente`, `piano_anno`, **delibera**, `piano_url` | 5/109 | ✅ Qualità massima |
| **KML Toscana** | `piano_presente`, anno, stato istruttorio, `piano_url` | 10/109 | ✅ con la riserva sulla gerarchia §2.2 |

**Totale: 109 comuni con un controllo esterno su `piano_presente`; 19 con `piano_anno` di rango `delibera` o equivalente.**

## Quattro decisioni che il team deve prendere prima di lanciare lo Stadio 2

1. **Correggere il §7 sulle Marche** (`si` → `no`) e aggiungere le 12 righe nuove. È una correzione di una **variabile di contesto precompilata**, non di una regola di codifica: per il §8 **non impone la ri-codifica del pilota**, perché nessuno dei 10 comuni del pilota è marchigiano. Verificare comunque che `portale_regionale_piani` non sia già stato scritto nei JSON di `raccolta/` con valore errato.
2. **Decidere lo statuto del KML toscano e dell'elenco campano rispetto a `piano_anno_fonte`.** L'elenco campano dà la **delibera**, quindi rientra senza problemi nel rango 1. Il KML toscano no: è una dichiarazione dell'ente vigilante, categoria assente dalla gerarchia. **Opzioni:** (a) usarlo solo come controllo incrociato — *raccomandata, non tocca il codebook*; (b) aggiungere un rango `dichiarazione_ente_regionale` fra `delibera` e `titolo_piano` — richiede codebook v1.1 e ri-codifica del pilota.
3. **Arbitrare il caso Cernobbio: 2 o 3?** Il coinvolgimento riguarda un'esercitazione nazionale ospitata, non la redazione del piano. Serve una regola scritta, perché se ne presenteranno altri (Piano di Sorrento, Castellanza).
4. **Dichiarare in metodologia l'uso di `abiliaproteggere.net`.** La soluzione difendibile: eseguire comunque il protocollo §5 su tutti i 109, usare l'osservatorio **come rete di sicurezza a valle** e **misurare il tasso di recupero** (quanti casi il protocollo ha mancato e l'osservatorio ha trovato). Quel tasso è un indicatore di visibilità pubblica, cioè esattamente ciò che il paper vuole misurare — e trasforma un rischio di bias in un risultato.

## E un'attesa da rivedere

Il piano di lavoro proietta `coinvolgimento_disabili = 0` su quasi tutti i 109. **Questa ricognizione suggerisce il contrario.** Messina documenta incontri con le associazioni della disabilità, un gruppo di lavoro dedicato e un organismo affiancato alla F9 del COC; Genova un corso LIS di 20 ore con ENS; Pesaro un protocollo interistituzionale in Prefettura. **Prevedo fra 5 e 15 capoluoghi con codice ≥ 1, e almeno 3-5 con codice ≥ 2.** È una notizia metodologicamente ottima: con una dipendente costante non si sarebbe potuto stimare nulla, e il paper sarebbe stato puramente descrittivo. Con questa varianza, le classi demografiche, la città metropolitana e il contesto regionale diventano predittori testabili.

---

### Appendice — file raccolti e disponibili

Scaricati nella sandbox della sessione, non copiati nella cartella di progetto. Elencati perché lo script dello Stadio 4 li riproduca:

| File | Origine | Dimensione |
|---|---|---|
| `pianicomunali-21072022-pubblicazione-su-sito-dpc.xlsx` | `servizio-nazionale.protezionecivile.gov.it/static/5fc1eb8ec6950246c3860e63e2ba9cee/` | 263 KB |
| `Allegato_2_linee_guida_persone con disabilità.pdf` (ed. 2026) | `static.regione.marche.it/portals/0/Protezione_Civile/Piani-Comunali/2026/` | 260 KB, 8 pp. |
| `_DGR_indirizzi_piani_comunali_protezione civile.docx.pdf` (D.G.R. 44/2026) | idem | 277 KB |
| `INDIRIZZI_Piani_Comunali_2024.pdf` (ALLEGATO A, ed. 2024) | Wayback `20241121072702` | 2,5 MB, 121 pp. |
| `CAL_F3.1 Analisi e valutazione Piani comunali.pdf` | Wayback `20240610110629` | 3,7 MB, 44 pp. |
| `20260608elencoPiani.pdf` (Campania) | `regione.campania.it/sites/default/files/2026-06/` | 407 KB, 21 pp. |
| `toscana.kml` (273 comuni) | `google.com/maps/d/kml?mid=1L3KfijYhiiuqfPSy_jqGjcR-X-YKOq4&forcekml=1` | 4,2 MB |
| `abiliaproteggere_urls.txt` | `post-sitemap.xml` + `post-sitemap2.xml` | 1.599 URL |

**Data di accesso di tutte le fonti citate: 8 ottobre 2026.**
