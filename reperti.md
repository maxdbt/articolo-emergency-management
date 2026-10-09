# Reperti notevoli — banca delle citazioni

Registro delle evidenze testuali più forti emerse dal censimento, con fonte e data di accesso, pronte per essere citate nel paper. Si aggiorna a ogni lotto.

**Non è un documento di metodo** (quello è `FASE1_piano_di_lavoro.md`) **né di codifica** (quello è `codebook.md`): è la selezione di ciò che vale la pena citare per esteso. I dati completi restano in `raccolta/*.json` e `censimento_fase1.csv`.

---

## 1. Lo strumento di valutazione dello Stato è cieco all'inclusività

**La citazione più forte per l'introduzione, ed è un'assenza.**

`CAL_F3.1 — Analisi e valutazione dei piani comunali`, versione 1.1 del 13/12/2021. PON Governance e Capacità Istituzionale 2014-2020, Dipartimento della Protezione Civile con affidamento al CNR-IGAG. **395 campi, 98 indicatori, circa 90 piani comunali valutati su 10 contesti territoriali in 5 regioni.**

Ricerca sistematica sulle 45 pagine (80.690 caratteri estratti, verifica diretta):

| Termine | Occorrenze |
|---|---|
`disabil*`, `fragil*`, `inclusiv*`, «specifiche necessità», `non autosufficien*`, `anzian*`, «persone con», «lingua dei segni», «easy to read», «barriere architettoniche» | **0** |
`vulnerabil*` | 7, tutte nella triade ingegneristica «pericolosità, esposizione e vulnerabilità» (rischio sismico e idrogeologico) |
`accessibil*` | 3, tutte riferite alla raggiungibilità viaria: «infrastrutture di connessione e accessibilità», «profili di funzionalità fisiche (resistenza al sisma) e relazionali (connettività e accessibilità)» |

Lo strumento con cui lo Stato italiano valuta la qualità dei piani comunali non contiene una sola parola sulla disabilità, e le due parole che sembrano pertinenti significano altro. **La misura costruita in questa ricerca non duplica nulla di esistente.**

Fonte: portale `governancerischio.protezionecivile.gov.it`, oggi spento, documento recuperato dall'Internet Archive (snapshot 10/06/2024). Accesso 8 ottobre 2026.

---

## 2. Gorizia — la logica assistenziale messa agli atti

**La citazione più forte sul piano del contenuto.** Verbale della seduta di Consiglio comunale che approva il piano (deliberazione CC 33/17 del 18/12/2017):

> L'Assessore Del Sordi illustra la proposta, evidenziando come sia **un atto tecnico al 99%** e politico per il restante 1% […] **il Piano non prevede nulla di specifico per i disabili, ma la loro situazione è a conoscenza degli Enti preposti.**

Un amministratore dichiara a verbale che il piano non contiene nulla per le persone con disabilità, e ne giustifica l'assenza con la delega implicita ad altri enti. È la logica assistenziale e delegante enunciata in forma esplicita.

**Nella stessa seduta, la domanda politica esiste già:** un consigliere chiede che gli aggiornamenti futuri considerino le persone con disabilità e le fasce vulnerabili; un altro propone «una specifica squadra per il prelevamento dei disabili» — proposta che resta, a sua volta, dentro il registro del trasporto di oggetti passivi.

Valore per il paper: documenta che il deficit non è per disattenzione né per assenza di domanda, ma per una concezione del piano come documento tecnico in cui la questione non ha luogo.

Codifica: `coinvolgimento_disabili = 0` **documentato**; `impegno_inclusivo = nr` (le richieste consiliari non sono un atto di indirizzo).

---

## 3. Udine — il primo piano post-decreto, con partecipazione rinviata

Piano approvato con deliberazione di Consiglio comunale **39/2026 del 25 maggio 2026**: **primo piano del dataset successivo alle Indicazioni operative** del 10 marzo 2025, approvato quattordici mesi dopo.

> Il Piano sarà oggetto di apposita campagna di comunicazione e coinvolgimento degli stakeholders — *delibera CC 39/2026, con esplicito riferimento alla fase successiva all'approvazione*

> frutto di un intenso lavoro da parte degli uffici comunali in collaborazione con tutti i corpi che intervengono in caso d'emergenza — *comunicato del Comune*

`coinvolgimento_disabili = 0`. La partecipazione è concepita come **informazione a valle** dell'approvazione, non come processo a monte della redazione; i soggetti della collaborazione sono gli uffici e i corpi di intervento. La formula «coinvolgimento degli stakeholders», senza riferimento a disabilità o associazioni, è la stessa riscontrata a Milano ed è il motivo per cui il codice 1 richiede un riferimento esplicito (codebook §3).

Valore per il paper: **il caso che mostra come il decreto del 2025 non abbia, da solo, modificato la pratica.** Da riconsiderare quando si conoscerà la numerosità dei piani post-decreto.

---

## 4. Pescara — impegno europeo e piano assente

Il Comune è **capofila del progetto RESCUE NET**, Erasmus+ KA210-ADU, codice `2025-1-IT02-KA210-ADU-000357907`, avvio 12/11/2025 (verifica diretta della pagina istituzionale).

> RESCUE NET è un progetto europeo finanziato dal Programma Erasmus+ – Educazione degli Adulti (KA210), **nato per rendere i sistemi di protezione civile più inclusivi, accessibili e resilienti, soprattutto per le persone con disabilità sensoriali**

Obiettivi dichiarati: «creare protocolli operativi inclusivi, testati tramite esercitazioni pratiche»; «formare 100 volontari e operatori di protezione civile sull'uso di linguaggi accessibili, tra cui la **Lingua dei Segni Internazionale**»; campagna di sensibilizzazione verso almeno 2.000 cittadini.

**Nello stesso comune, il piano di protezione civile non è scaricabile:** la pagina istituzionale lo descrive e rinvia «al documento integrale» con un link che non esiste.

Valore per il paper: **il caso di disaccoppiamento più netto.** L'impegno, il finanziamento europeo e la formazione in lingua dei segni viaggiano separati dallo strumento di pianificazione, che non è nemmeno pubblicato.

---

## 5. Bologna — la banca dati senza le persone

Convenzione Comune–Azienda USL del **04/07/2025**: piattaforma che incrocia i dati dell'Azienda sanitaria con la mappatura dei rischi per **localizzare in tempo reale le persone fragili**, destinata «esclusivamente all'attuazione delle misure del piano comunale di protezione civile» (disabilità motoria, sensoriale, intellettiva, psichica, patologie invalidanti).

Nello stesso comune, `coinvolgimento_disabili = 0`: **nessuna associazione di rappresentanza compare in alcuna fonte pubblica** relativa al piano.

C'è però un impegno deliberato — O.d.G. n. 244/2025, P.G. 453842/2025, seduta del Consiglio comunale del 30/06/2025, che riprende un obiettivo del DUP 2023-25:

> IMPEGNA IL SINDACO E LA GIUNTA A: […] Integrare nel Piano di Protezione Civile Comunale specifiche disposizioni per le azioni e gli interventi di protezione civile da mettere in atto per **persone con disabilità**, accompagnate da apposite ed idonee strategie di informazione

E il piano generale è **del 2016**.

Valore per il paper: **il modello assistenziale-sorvegliante nella sua forma più compiuta.** Si costruisce una tecnologia sofisticata *sulle* persone con disabilità senza coinvolgere *le* persone con disabilità, mentre l'impegno formale a includerle resta inattuato e il piano generale ha dieci anni. Combinazione tabulabile: `censimento = si` **e** `coinvolgimento = 0`.

---

## 6. Roma — lo zero documentato

Piano approvato con **Deliberazione della Giunta Capitolina n. 30 del 15 febbraio 2024**.

> frutto di un processo continuo di condivisione tra il Dipartimento Protezione Civile e le altre strutture dell'Amministrazione Capitolina

Gli Enti del Terzo Settore compaiono solo come soggetti **operativi in emergenza** (servizi per persone senza dimora, catering), non come partecipanti alla stesura. Nessun materiale in LIS, CAA, easy-to-read o sottotitolato; le azioni di comunicazione verso la cittadinanza annunciate «nei prossimi mesi» senza specificarne il formato.

Valore per il paper: non è «non abbiamo trovato prove di coinvolgimento», è **una fonte che descrive positivamente un processo interno all'amministrazione**. Nella capitale, e nel piano più articolato d'Italia (8 fascicoli, 10 PDF, 288 cartografie).

---

## 7. Il registro dello Stato non sa dove sono i piani del Piemonte

Nel file ufficiale del DPC sui piani comunali (dettaglio al 21/07/2022), **tutti e otto i capoluoghi piemontesi hanno la cella vuota**: Torino, Alessandria, Asti, Biella, Cuneo, Novara, Verbania, Vercelli. Non è mancanza casuale ma una lacuna di rilevazione sistematica per regione, e va dichiarata come tale: non equivale ad assenza di piano.

Nello stesso file, **cinque capoluoghi con assenza di piano attestata**: Como, Pavia, Agrigento, Enna, Prato. Sono gli unici casi, su 109, in cui una fonte ufficiale afferma che il piano non c'è.

⚠️ Il dettaglio per comune è al 21/07/2022 mentre la tabella aggregata in pagina dichiara settembre 2024, e i totali divergono (Sicilia 190 contro 250, Campania 486 contro 530): **due fonti, da citare separatamente.**

---

## 8. Il lessico assistenziale nei materiali per i cittadini

Dove i materiali divulgativi esistono e nominano le persone con disabilità, le nominano come **oggetto dell'aiuto altrui**, mai come destinatarie dirette dell'informazione.

> Aiuta i disabili e gli anziani del tuo edificio a mettersi al sicuro — *pieghevoli per area di attesa, template regionale FVG*

Lo stesso schema a Bologna, Catanzaro e Belluno: «aiuta gli anziani e le persone con disabilità…». Il pieghevole di Sondrio non contiene **nessuna** occorrenza di «disabilità», «fragile» o «anziano».

Su tutti i comuni finora codificati: **zero materiali in LIS, CAA, easy-to-read, braille o con sottotitoli.** L'unica eccezione è una brochure in inglese di Roma, che è accessibilità linguistica e non per disabilità.

Valore per il paper: il materiale accessibile non manca soltanto nel formato, **manca nel destinatario presupposto.** La persona con disabilità non è concepita come lettrice del messaggio.

---

## 9. Messina — un'intenzione del 2018 riciclata come notizia nel 2024

**Il caso di critica delle fonti più istruttivo del progetto, e un avvertimento su una fonte che intendevamo usare su tutti i 109 comuni.**

Una ricognizione preliminare segnalava Messina come il candidato più forte al codice più alto dell'indagine: il Comune avrebbe organizzato «diversi incontri con rappresentanti delle varie tipologie di disabilità» e costituito un gruppo di lavoro da affiancare alla Funzione F9 del COC, con approvazione del Consiglio comunale del 3 aprile 2024.

**La verifica alla fonte primaria smonta la cronologia.** Il testo proviene da un articolo dell'osservatorio di settore `abiliaproteggere.net` del **24 aprile 2018**, ripubblicato sei anni dopo senza segnalarlo:

> […] si sono tenuti diversi incontri con le categorie rappresentative delle diverse disabilità al fine di stabilire le specifiche esigenze e **costituire** un gruppo di lavoro […] Nell'ambito del COC, alla Funzione F9 «Assistenza alla Popolazione» **si affiancherà** un gruppo di persone che rappresenteranno le categorie di persone disabili

I verbi sono al **futuro**. Nel 2018 il piano era «in fase di approvazione» e quello descritto era un proposito. Il comunicato autentico del Comune del 4 aprile 2024, che conferma l'approvazione all'unanimità con trenta voti favorevoli, **non cita disabilità, incontri né gruppi di lavoro**.

L'unica prova primaria, e debole, è il programma dell'esercitazione «Messina Risk SIS.MA. 2025» dell'8 ottobre 2025, che menziona l'«attivazione del gruppo di supporto dei referenti per le varie disabilità» senza dire chi lo componga né quando sia nato.

**Esito:** codice **1**, non 2 né 3. E se allo Stadio 3 risultasse che i «referenti» sono dipendenti comunali anziché rappresentanti, scenderebbe a 0.

**Doppio valore per il paper.**
1. *Sostanziale:* un proposito di coinvolgimento formulato nel 2018 risulta, otto anni dopo, ancora non documentato come realizzato. È la distanza fra intenzione e attuazione, misurata su un caso singolo.
2. *Metodologico:* è la prova che l'osservatorio di settore — la fonte più ricca disponibile sul tema, con oltre 25 dei 109 capoluoghi coperti — **ripubblica testi d'archivio senza datarli**. Preso per buono avrebbe prodotto il valore più alto del dataset su un'intenzione mai verificata. Da qui la regola del codebook §7.3: datare rispetto all'atto, confrontare con la fonte primaria, **controllare i tempi verbali**.

---

## 10. Agrigento — il registro dello Stato aveva ragione, ed è già obsoleto

Il registro DPC al 21/07/2022 elenca Agrigento fra i cinque soli capoluoghi con assenza di piano attestata. La pagina istituzionale viva oggi dichiara:

> Piano di Protezione Civile Anno 2022 approvato con **Delibera di Giunta n. 256 del 07/12/2022**

Il piano è arrivato **quattro mesi e mezzo dopo** la fotografia del registro. Il registro aveva ragione allora e non ce l'ha più oggi — ed è l'unica fonte nazionale disponibile sulla dotazione dei piani comunali.

**Ma nessun documento è raggiungibile:** i dieci URL e il PDF rispondono 404, e l'archivio conserva solo una legenda e nove mappe. Il piano **esiste e non è pubblicato**: codificato `si` con zero file e `piano_reperimento = attestato_non_pubblicato`.

Valore per il paper: il caso che separa con chiarezza le due cose che la ricerca deve tenere distinte — **il deficit di pianificazione e il deficit di trasparenza**. Ad Agrigento il piano c'è, l'atto è citabile, e il cittadino non può leggerlo.

---

## 11. I piani post-decreto hanno tutti coinvolgimento zero

**Il risultato più forte emerso finora, e riguarda i comuni che non hanno la scusa della cronologia.**

Quattro piani del campione sono stati approvati **dopo** la pubblicazione in G.U. delle Indicazioni operative (22 marzo 2025):

| Comune | Atto di approvazione | `coinvolgimento_disabili` |
|---|---|---|
| Ancona | DCC 71 del 10/07/2025 | **0** |
| Venezia | DCC 36 del 26/03/2026 | **0** |
| Udine | DCC 39 del 25/05/2026 | **0** |
| Vicenza | OdG 63 del 02/07/2026 | **0** |

Nessuno dei quattro documenta un coinvolgimento delle associazioni di rappresentanza o delle persone con disabilità nella redazione. Il caso di Udine è il più esplicito: la delibera rinvia la «campagna di comunicazione e coinvolgimento degli stakeholders» a **dopo** l'approvazione.

Perché conta più dello zero generalizzato: questi quattro comuni avevano le Indicazioni operative a disposizione — da quattro mesi a sedici — e un obbligo esplicito di istituire un coordinamento con le associazioni di rappresentanza. **Lo zero sui piani pre-decreto misura un'assenza storica; lo zero sui piani post-decreto misura una mancata attuazione.** Da aggiornare man mano che il campione cresce: è la tabella da mettere nei risultati.

---

## 12. Napoli — una città metropolitana con un piano del 2012

Il piano generale di Napoli, **909.013 abitanti**, risale alla delibera di Giunta n. 566 del 13 luglio 2012. Il Servizio comunale dichiara di «elaborare la Revisione 1», non pubblicata.

Esistono stralci successivi e più recenti — aree di attesa per Vesuvio e Campi Flegrei (DCC 132/2017), rischio sismico (DCC 46/2019), neve e gelate (DCC 23/2023), allontanamento Campi Flegrei (DCC 56/2024) — ma nessuno sostituisce il piano generale, e per R6(b) l'anno resta **2012**.

Materiali: esiste un opuscolo sui Campi Flegrei, in italiano e inglese, legato a un singolo stralcio. **Nessun materiale divulgativo per il piano generale.**

Alla delibera consiliare 56/2024 un consigliere ha chiesto approfondimenti sulle persone con disabilità e l'assessore ha risposto che l'evacuazione «sarà corretta anche per loro». Dichiarazione politica in sede di approvazione, non coinvolgimento: `coinvolgimento_disabili = 0`.

Valore per il paper: il caso che mostra come la **stratificazione per stralci** possa mascherare l'età del piano di base. Un comune che aggiorna per rischi ha l'aspetto di un comune aggiornato, mentre l'impianto generale — dove stanno le misure di sistema per le persone con specifiche necessità — ha quattordici anni. È un argomento a favore della regola R6(b) e un avvertimento su come leggere le statistiche nazionali di copertura.
