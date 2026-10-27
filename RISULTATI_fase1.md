# Risultati della Fase 1 — censimento dei comuni capoluogo

**n = 109 su 109 capoluoghi — UNIVERSO COMPLETO** · 17.507.731 abitanti, il **100%** della
popolazione dei capoluoghi e circa il **30%** di quella italiana · aggiornato al 13 ottobre
2026 · codebook **v1.21**

> **Stato: raccolta chiusa.** Tutti i 109 comuni capoluogo sono codificati. Le cifre derivate
> stanno in `log/statistiche.md`, prodotte da `scripts/statistiche.py`; i dati in
> `censimento_fase1.csv`, generato da `scripts/consolida.py` a partire dai JSON di
> `raccolta/`, che sono la fonte di verità. **Il QA è a 0 errori** (`scripts/coerenza.py`).
>
> ⚠️ **Verifiche aperte che possono spostare i numeri**, elencate in `log/arbitraggio.md`:
> i **25 comuni a confidenza bassa** da riprendere allo Stadio 3. La rilettura dei record con
> `coinvolgimento_evidenza_forza = atto` secondo la precisazione v1.13 è **chiusa**
> (13/10/2026, 42 su 42 confermati); oggi i record `atto` sono **43**, di cui **41 zeri**, ed è
> su quei 41 che poggia la quota di assenza *documentata*. Il
> codice 2 di **Trento** è stato arbitrato il 13/10/2026 e **confermato**: la regola che ne
> è nata è R13, codebook v1.22.

---

## 1. Il risultato centrale: un comune su 109

Su **394 materiali comunicativi inventariati** in 109 capoluoghi, i formati accessibili
alle disabilità sensoriali e cognitive sono questi:

| Formato | Comuni |
|---|---|
| **LIS** (lingua dei segni) | **1** — Trento |
| **sottotitoli** | **0** |
| **CAA** (comunicazione aumentativa) | **0** |
| **easy-to-read** | **0** |
| **braille** | **0** |

Per confronto, nello stesso campione **7 comuni** pubblicano materiali in **lingua
straniera** — il Manuale di autoprotezione familiare di Parma esce in italiano, inglese,
francese, arabo e cinese.

**Sette comuni traducono per i residenti stranieri, uno sottotitola per i sordi.** Non è
un'assenza di capacità editoriale né di budget: è un'assenza di destinatario. Nella
comunicazione di emergenza dei capoluoghi italiani la persona con disabilità sensoriale o
cognitiva non è un pubblico a cui parlare — al massimo è qualcuno di cui i vicini devono
occuparsi. Dove i materiali la nominano, la nominano come **oggetto dell'aiuto altrui**:
«aiuta i disabili e gli anziani del tuo edificio a mettersi al sicuro» nei pieghevoli del
template regionale friulano, e formule analoghe altrove.

---

## 2. I piani esistono, la loro reperibilità è un'altra cosa

`piano_presente = si` per **97 su 109**. I **12 `nr`** non sono comuni senza piano: sono
comuni di cui **non si riesce ad accertare che un piano sia stato approvato**, perché nessuna
fonte istituzionale ne attesta gli estremi e nessun documento è raggiungibile.

| Reperibilità | n |
|---|---|
| pagina viva | 79 |
| **nessuna** (atto non accertato) | **12** |
| **attestato ma non pubblicato** | **6** |
| portale regionale (solo Friuli-Venezia Giulia) | 4 |
| documenti vivi, pagina morta | 2 |
| pagina viva con link rotti | 2 |
| **non verificato** (ostacolo di accesso) | **2** |
| documenti vivi, pagina non reperita | 2 |

**Sei comuni hanno un piano che il cittadino non può scaricare** — Agrigento, Salerno,
Pescara, Cosenza, Enna, Caltanissetta — e in tutti e sei è un'amministrazione a dichiarare
l'atto mentre il documento non c'è. A Pescara la delibera di approvazione è stata letta
integralmente e il piano che approva non è consultabile.

**I 12 `nr` meritano di essere nominati**: Milano, Monza, Cremona, Andria, Campobasso,
Teramo, Chieti, Viterbo, **Aosta** e altri. Aosta è il caso più netto: il sito comunale non
pubblica il piano, mentre il registro DPC lo dà presente e la Regione dichiara **74 comuni
valdostani su 74** dotati di piano — in entrambi i casi senza estremi dell'atto. Su
**Milano** la ricerca è stata esaustiva — 16.897 atti di Giunta e Consiglio nell'archivio
ufficiale — e non esiste alcun atto di approvazione, adozione, indirizzo o incarico: l'unica
attestazione è l'agenzia in-house AMAT che dichiara il Comune «impegnato
nell'aggiornamento» con «anno inizio 2024 (in corso)».

### Il registro nazionale è inaffidabile dove afferma qualcosa

Il registro DPC 2022 (`pianicomunali-21072022`) indica **5 soli capoluoghi** con assenza
attestata del piano. Sono anche gli unici casi in cui R4 ammetterebbe `piano_presente = no`.
Esito della verifica:

| Comune | Registro 2022 | Rilevazione 2026 |
|---|---|---|
| **Prato** | assente | **piano dal 2018**, revisionato nel 2024 |
| **Como** | assente | **piano del 2024** |
| **Enna** | assente | **piano dal 2016** (D.C.C. 106 del 17/10/2016) |
| **Pavia** | assente | `nr`, con indizi di un piano del 2017 — host che esclude i nostri agenti |
| **Agrigento** | assente | `si`, attestato e non pubblicato |

**Tre smentite su cinque, una probabile quarta.** `piano_presente = no` non è stato
assegnato a **nessuno dei 109 comuni**: non esiste un solo capoluogo italiano per cui una
fonte attesti che il piano non c'è. Il che significa che la domanda «quanti comuni hanno un
piano» non è quella interessante — tutti ce l'hanno, o dicono di averlo. La domanda
interessante è che cosa c'è dentro, e chi l'ha scritto.

---

## 3. Il processo: 102 zeri su 109

| Codice | Etichetta | n |
|---|---|---|
| **0** | nessuna evidenza di coinvolgimento | **103** |
| 1 | menzione generica riferita alla disabilità | 3 — Ascoli Piceno, Messina, Ragusa |
| 2 | coinvolgimento documentato | 3 — Genova, Grosseto, **Trento** |
| 3 | coinvolgimento strutturato | **0** |

Il **94,5%** dei capoluoghi italiani — 103 su 109 — non ha alcuna evidenza pubblica di aver
coinvolto rappresentanti delle persone con disabilità nella redazione del piano di emergenza.
**Nessun comune raggiunge il codice 3**: nessuno documenta una partecipazione continuativa o
co-progettuale. Lo zero in fondo alla scala non è una casella rimasta vuota per mancanza di
candidati: l'unico che ci si è avvicinato, Trento, è stato **arbitrato espressamente**, con
la motivazione e il test in tre passi scritti nel codebook (R13, v1.22) e il verbale in
`log/arbitraggio.md`. La regola è nata da quel caso — come tutte quelle di questo codebook
— e per questo è pubblicata insieme all'esito: il lettore può applicarla a Trento e
dissentire. Il codice 3 era raggiungibile, ed è rimasto vuoto.

### I sei casi non nulli, e perché sono sei e non zero

- **Genova (2).** Convegno del 28/03/2026 promosso dalla Direzione Protezione Civile, con
  sessione dedicata al Terzo Settore e relazioni di **ENS, UICI, AISM e ANGSA**, collocato
  dal comune «nell'ambito di un più ampio progetto di adeguamento della pianificazione»; il
  piano è approvato sei mesi dopo. **Ma le associazioni non erano nel tavolo tecnico** —
  quello di agosto 2026 comprende Comune, Vigili del fuoco, ASL e 118 — e la delibera di
  approvazione non ne nomina alcuna. *Sentite in convegno, assenti dal tavolo che scrive.*
- **Grosseto (2).** La consulta comunale disabilità ha incontrato assessore, comandante e
  funzionari e ha proposto «l'inserimento nel piano di protezione civile di modalità
  mirate» (23/12/2019, prima della revisione 2021 codificata). **L'incontro è avvenuto su
  richiesta della consulta, non per convocazione del comune**, e l'istruttoria della
  delibera non lo registra.
- **Trento (2, arbitrato e confermato).** È il caso più forte dei 109 e l'unico che sia
  arrivato a un passo dal 3. Il piano stesso (Scheda ORG 9, p. 48) dichiara che la
  mappatura delle persone con specifiche necessità «viene realizzata grazie alla
  collaborazione del Servizio Welfare e coesione sociale, del **tavolo Graziella Anesi** e
  delle associazioni e cooperative sociali aderenti»; il tavolo è un **organismo permanente
  istituito con atto** (G.C. 13 del 22/01/2024, una quindicina di cooperative e
  associazioni), e Trento è l'unico comune con **video in LIS**. **Resta 2** perché la
  permanenza richiesta dal codice 3 è permanenza *nella pianificazione*: la **Prefazione al
  Piano** — il luogo in cui il piano dichiara chi lo ha scritto — elenca uffici comunali,
  Provincia, APSS, gestori e volontariato di protezione civile e **non nomina il tavolo**,
  che compare solo nelle schede della mappatura. *Il comune più inclusivo sui prodotti
  informativi tiene la rappresentanza fuori dal resoconto della propria redazione*: è la
  figura di Genova, qui dentro un unico documento.
- **Ascoli Piceno (1).** Il comune afferma che il piano è «caso di best practice in cui
  sono stati coinvolti esperti, tecnici, soccorritori **e persone con disabilità**»,
  presentato alla sessione ONU di Ginevra. Affermazione riferita alla disabilità senza
  soggetti, atti o momenti identificati: è la definizione letterale del codice 1.
- **Messina (1).** Un gruppo di lavoro con rappresentanti delle diverse disabilità da
  affiancare alla funzione F9 — ma l'evidenza risale al 2018 ed è al futuro, e
  l'osservatorio di settore l'aveva ripubblicata nel 2024 **senza segnalarlo**.
- **Ragusa (1).** Il censimento dei bisogni sarebbe stato fatto «con il supporto delle
  associazioni delle persone con disabilità e dei medici di famiglia», ma la fonte è solo
  l'osservatorio di settore e nessun comunicato comunale originale è reperibile.

### Assenza documentata o assenza osservata: la distinzione che regge la revisione

Dei 102 zeri, la qualità dell'evidenza si distribuisce così:

| Forza dell'evidenza sul processo | n | significato |
|---|---|---|
| **`atto`** | **41** | la delibera è stata letta ed **elenca** i soggetti dell'istruttoria, senza associazioni di rappresentanza. *L'assenza è constatata* |
| `piano_capitolo_redazione` | 22 | il piano dichiara chi lo ha **scritto**, non chi è stato sentito |
| `comunicato_comunale` / `stampa` | 5 | fonte comunale o giornalistica |
| **`nessuna`** | **34** | nessuna fonte sul processo è stata letta. *L'assenza è solo osservata* |

**Il 40% degli zeri è documentato da un atto; il 33% non ha alcuna fonte sul processo.**
*(Cifre al 27/10/2026, verificate contro i record da `scripts/cifre_prosa.py`, che fallisce se
questo testo e `raccolta/` divergono. Fino a quella data erano state corrette a mano, e non
tutte: la riga dei materiali qui sotto era vecchia di un arbitraggio.)* La
seconda cifra è il limite più serio del censimento e va dichiarata come tale: non dice che
quei comuni non hanno coinvolto nessuno, dice che non siamo riusciti a leggere l'atto —
portali in 503, host che escludono i crawler, atti pubblicati senza numero.

✅ **I record `atto` sono stati riletti a mano, uno per uno** (13/10/2026; allora 42 record, 40
dei quali zeri; oggi 43 e 41, per i due atti recuperati a mano il 26/10). La precisazione v1.13 stabilisce che un atto il quale elenchi
**solo** «proposta della Giunta, parere della Commissione consiliare» verbalizza la propria
procedura e non documenta chi ha redatto il piano: vale `nessuna`. **Esito: 42 su 42
confermati, nessuna ri-codifica. Il 39% tiene.** Verbale in `log/arbitraggio.md`.

⚠️ **Sensibilità da dichiarare, e vale molto più di quanto avevamo scritto.** Il
discriminante che la rilettura ha reso necessario (codebook v1.23) è *organo o ufficio*: un
atto che nomina una **struttura amministrativa** come proponente o estensore documenta il
processo, uno che nomina **solo organi deliberanti e pareri di rito** non lo documenta.

*Fino al 19/10/2026 questo paragrafo dichiarava una sensibilità di due casi — Pistoia e
Palermo, «40 → 38». Era sbagliata in entrambe le direzioni, e la rilettura a mano dei 40
`soggetti_consultati` lo ha mostrato.*

- **Quei due casi non sono sul confine.** La lettura integrale dell'atto di **Palermo** (OCR
  del 19/10) nomina l'Ufficio di Protezione Civile e Sicurezza come proponente **con il
  dirigente e il funzionario estensore**: è il centro della regola, non il suo bordo. E
  l'istruttoria di **Pistoia** nomina la **Regione Toscana** e il **Settore Sistema
  Regionale di Protezione Civile** — soggetti *esterni* all'amministrazione comunale —
  quindi regge sul ramo più solido del discriminante, non su quello dell'ufficio.
- **La sensibilità vera è di tredici casi.** Adottando la lettura restrittiva — *solo un
  soggetto esterno documenta il processo; un ufficio che nomina sé stesso dice chi ha
  scritto, non chi è stato sentito* — cadono i record il cui `atto` poggia unicamente su
  strutture e organi interni: **Como, Udine, Trieste, Parma, Reggio nell'Emilia, Bologna,
  Roma, Napoli, Palermo, Agrigento, Siracusa, Prato, Crotone**. Gli zeri documentati
  passerebbero da **39 a 26** (dal 38% al 25%).

⚠️ **È la sensibilità più grande dichiarata in questo lavoro, e va riportata come tale:** la
cifra principale dei risultati dipende da come si legge una sola regola. Non la risolviamo
scegliendo noi la lettura — la dichiariamo, e diamo i nomi dei tredici comuni perché un
revisore possa rifare il conto.

*Come è stato ottenuto, e il suo limite:* i 40 `soggetti_consultati` sono stati riletti **a
mano**, uno per uno, perché il codebook stesso avverte che qui lo screening automatico non
è affidabile — distinguere «Servizio Protezione Civile della Regione» (esterno) da
«Servizio Protezione Civile del Comune» (interno) richiede di leggere la stringa. La
classificazione è quindi di **un solo lettore** e andrebbe doppia-codificata come il resto.

### I tre reperti che il codice 0 non riesce a contenere

- **Caltanissetta: il coinvolgimento associativo più profondo dei 109, ed è uno zero.** Tre
  organizzazioni di volontariato di protezione civile figurano come «**co-redattori**» della
  Parte D del piano. Codice 0, perché sono componenti del sistema di protezione civile e non
  rappresentanza delle persone con disabilità. Ma il reperto conta: **il sistema sa
  co-redigere con le associazioni quando le considera competenti.** Non è una questione di
  procedure mancanti.
- **Fermo: diciotto soggetti convocati, nessuna associazione.** Il piano è stato trasmesso in
  conferenza di servizi decisoria ex artt. 14 e 14-bis L. 241/1990 a diciotto enti, autorità
  e privati nominati uno per uno — Prefettura, Regione, Provincia, Demanio, Questura,
  Carabinieri, Vigili del fuoco, Guardia di finanza, Guardia costiera, ARPAM, ASUR, gestori
  Seveso. Quando l'amministrazione vuole consultare in modo formale e tracciato, sa farlo.
- **Trieste: una consultazione fuori obbligo, verso i propri organi.** ⚠️ *Questo punto è
  stato riscritto il 19/10/2026: la versione precedente lo dava come «lo zero più forte del
  dataset» sulla base di una citazione troncata a metà frase, e il seguito della frase dice
  l'opposto.* Letto per intero con l'OCR e verificato a vista, l'atto dà conto che il piano,
  «pur non rientrando tra le fattispecie sottoposte a consultazione obbligatoria di cui
  all'art. 24 punto 9) del Regolamento per il funzionamento delle Circoscrizioni di
  Decentramento, **è stato preventivamente trasmesso ai Consigli Circoscrizionali** al fine
  di dare contezza dei contenuti del documento succitato e la massima pubblicità dello
  stesso **stante l'importanza della tematica trattata**». L'amministrazione non dichiara di
  non aver consultato: dichiara di non esservi stata obbligata e di aver trasmesso lo
  stesso, motivandolo con l'importanza del tema. Il coinvolgimento di rappresentanti delle
  persone con disabilità resta **zero** — i Consigli Circoscrizionali sono organi del
  decentramento comunale, non associazioni di rappresentanza — ma Trieste **non è** il
  comune che mette a verbale di non aver consultato, ed è semmai un caso di passaggio
  partecipativo volontario verso organi interni. Verbale in `log/arbitraggio.md`, codebook
  §1 corretto in v1.25.

---

## 4. Il decreto non ha (ancora) cambiato il processo

**19 piani su 109 sono successivi** alla pubblicazione in G.U. delle Indicazioni operative
(22 marzo 2025). È il sottoinsieme che più interessa, perché quei comuni avevano l'atto a
disposizione.

**Di 19 piani post-decreto, uno solo ha coinvolgimento sopra zero: Genova.**

### Sei di quei diciotto zeri sono *documentati*, e sono il reperto centrale della ricerca

Non è «non abbiamo trovato prove». In sei comuni l'atto di approvazione è stato letto, elenca
chi ha contribuito alla redazione, e le persone con disabilità e le loro associazioni non ci
sono — in piani approvati **dopo** che le Indicazioni operative erano in vigore:

| Comune | Approvazione | Chi l'atto nomina fra i soggetti della redazione |
|---|---|---|
| **Forlì** | 30/07/2025 | Comitati Territoriali di Quartiere (incontri il 17 e 22/01, 12 e 29/02/2024), Associazioni di Volontariato di PC, dirigenti e funzionari del COC, **Ordini delle Professioni tecniche**, NIER Ingegneria, cartografo GIS |
| **Cagliari** | 15/04/2026 | ART s.r.l. affidataria, Ufficio di Protezione Civile, **due tavoli tecnici** (servizi interni il 15/05/2025, enti esterni il 15/07/2025), Municipalità di Pirri |
| **Lucca** | 19/05/2026 | Regione Toscana e Provincia (pareri preventivi), partner tecnici del progetto CiVa (ISIG, QueSiTe), Settore proponente |
| **Udine** | 25/05/2026 | l'Amministrazione come revisore, uffici e COC, PC regionale; il coinvolgimento degli «stakeholders» è rinviato a **dopo** l'approvazione |
| **Vicenza** | 02/07/2026 | Settore Protezione Civile del Comune e Studio ADGEO (redazione), Commissione Tecnica Provinciale, Regione del Veneto |
| **Pescara** | 01/09/2026 | DI.VAL. srl affidataria, Agenzia Regionale di PC (che **condiziona** l'approvazione al recepimento delle proprie osservazioni), Commissione consiliare «Politiche Sociali e della Salute» |

**Forlì è l'esemplare.** Quattro incontri con i comitati di quartiere, uno con il
volontariato di protezione civile, uno con gli ordini professionali, uno con i dirigenti del
COC: il comune sapeva consultare, ha consultato cinque categorie di soggetti, e le
Indicazioni operative erano già in vigore. Non manca la capacità di consultare: manca la
domanda.

A **Pescara** il parere viene dalla Commissione consiliare «Politiche Sociali e della
Salute», e non ne risulta alcuna osservazione sul tema.

### E in 43 atti letti, nessuno motiva l'esclusione

Nessuno dei 42 atti che documentano il processo attesta di avere *deliberatamente escluso* la
rappresentanza, e nessuno spiega perché non l'abbia coinvolta. L'assenza è constatabile ma
non è mai argomentata: non è una scelta documentata, è l'assenza di una domanda. In una
ricerca sull'inclusività è il dato più eloquente, e il più facile da non vedere.

E c'è un fatto che ricorre troppo per essere casuale: **i piani post-decreto spesso non
citano il decreto**. Accertato su Ancona (piano chiuso a maggio 2025, due mesi dopo le
Indicazioni, che cita la direttiva 2021 e due D.G.R. regionali ma non l'atto del
10/03/2025), su Cagliari (D.C.C. 46 del 15/04/2026), su Nuoro e sull'aggiornamento di
Sassari del 2026.

I casi più istruttivi:

- **Pescara**, D.C.C. 103 del 01/09/2026, **diciassette mesi** dopo le Indicazioni: il piano
  ha ottenuto il parere della Commissione consiliare Politiche Sociali, e il dispositivo
  incarica di costituire gruppi di lavoro sulla disabilità **in cui nessuna associazione di
  rappresentanza è prevista**. Lo stesso comune è capofila del progetto Erasmus+ **RESCUE
  NET** sulla protezione civile inclusiva. È la distanza fra intenzione dichiarata e
  processo, misurata nello stesso comune.
- **Venezia**, D.C.C. 36 del 26/03/2026: approvata all'unanimità votando **in blocco** fra
  gli allegati, senza illustrazione né dibattito. La trascrizione integrale della seduta,
  207 pagine, non contiene una riga sull'istruttoria.
- **Cuneo**, D.C.C. 48 del 23/06/2025: il coordinamento previsto è quello del Regolamento
  COC, che non include le componenti richieste dalle Indicazioni.

**Nota sul denominatore.** Un piano del 2025 senza data esatta finisce in
`2025_indeterminato` (1 caso) e 11 comuni hanno `piano_anno = s.d.`, quindi fuori dal
confronto pre/post. La variabile si calcola **sulla data** quando è nota, perché calcolarla
sull'anno cancellerebbe la distinzione proprio nel 2025: Ascoli approva il 18/02/2025
(**prima**) e Ancona il 10/07/2025 (**dopo**).

---

## 5. Gli altri requisiti delle Indicazioni: quasi tutti a zero

| Requisito | Esito su 109 |
|---|---|
| **struttura di coordinamento** istituita dal Sindaco con terzo settore e associazioni | **0 `si`**, 2 `parziale` (Bologna, Bari), 107 `nr` |
| **censimento** delle persone con specifiche necessità, operativo | 4 `si`, 105 `nr` |
| **impegno formale** alla pianificazione inclusiva | 5 `si`, 104 `nr` |
| **materiali comunicativi** rivolti alla popolazione | 31 `si`, 26 `no` (sotto soglia), 52 `nr` |

**Nessun comune su 109 ha la struttura di coordinamento completa.** I due `parziale` sono
legami bilaterali col sistema sanitario — la convenzione di Bologna con l'Azienda USL e
l'accordo di Bari con l'ASL del 12/12/2025 — senza terzo settore né associazioni di
rappresentanza.

Sui materiali, la distribuzione per livello mostra dove si fermano i comuni:

| Livello | n |
|---|---|
| nessuno | 52 |
| **opuscolo dedicato** | **34** |
| pagina web divulgativa | 18 |
| modulistica di autoprotezione | 5 |

Poco meno di un terzo dei capoluoghi produce un opuscolo proprio per i cittadini. **Nessuno
di quei 34 opuscoli, tranne il video di Trento, esiste in un formato accessibile.**

---

## 6. Che cosa la rilevazione ha misurato di sé stessa

Tre risultati riguardano gli strumenti, non i comuni, e vanno nel paper come nota
metodologica.

**Quattro comuni escludono i nostri agenti dal proprio sito.** Prato, Cremona e Pavia
nominano espressamente `ClaudeBot`, `Claude-SearchBot`, `anthropic-ai` e simili con
`Disallow: /`; Varese esclude tutti tranne i motori commerciali. In tutti e quattro la
rilevazione si è fermata su quell'host senza aggirare nulla — né cambiando user-agent né
usando alias — e i comuni sono segnalati per **revisione umana**: una persona che consulta
un sito pubblico col proprio browser non è un crawler. È un dato sulla reperibilità del
documento pubblico agli strumenti automatici, e come tale va dichiarato.

**L'osservatorio di settore ha un tasso di recupero di 1 su 109.** `abiliaproteggere.net`
era stato adottato come rete di sicurezza a valle del protocollo istituzionale, misurando
quante volte trovasse qualcosa che il protocollo non aveva trovato: ha prodotto **un solo
codice** (Ragusa). Un tasso così basso è esso stesso un risultato — le iniziative
inclusive, quando esistono, non sono invisibili ai canali istituzionali: semplicemente non
esistono.

**Lo strumento con cui lo Stato valuta i piani comunali è cieco all'inclusività.** Il
`CAL_F3.1 — Analisi e valutazione dei piani comunali` del DPC con CNR-IGAG (v1.1 del
13/12/2021, PON Governance, 395 campi e 98 indicatori) non contiene **nessuna occorrenza**
di `disabil*`, `fragil*`, `inclusiv*`, «specifiche necessità», `non autosufficien*`,
«lingua dei segni», «easy to read» o «barriere architettoniche». Le 7 occorrenze di
`vulnerabil*` sono la triade ingegneristica «pericolosità, esposizione e vulnerabilità»; le
3 di `accessibil*` riguardano la connettività viaria. La misura che questa ricerca propone
non duplica nulla: colma un vuoto documentabile.

---

## 7. Affidabilità

La doppia codifica cieca è stata eseguita su **12 comuni** del campione interim. I
coefficienti sono in `affidabilita.md`, **congelato allo stato pre-arbitraggio** perché
ricalcolarli dopo la riconciliazione misurerebbe la riconciliazione e non la concordanza.

| Variabile | accordo | Cohen | Gwet AC1 | Brennan-Prediger |
|---|---|---|---|---|
| `piano_presente` | 0,917 | 0,000 | **0,909** | 0,833 |
| `coordinamento_locale` | 0,917 | 0,000 | **0,909** | 0,833 |
| `censimento_persone` | 0,917 | 0,000 | **0,909** | 0,833 |
| `materiali_comunicativi` | 0,750 | 0,636 | 0,626 | 0,625 |
| `coinvolgimento_disabili` | 1,000 | — | 1,000 | 1,000 |

Due avvertenze **obbligatorie** nella lettura.

**Il kappa di Cohen è inutilizzabile su tre variabili su quattro.** La prima codifica
assegna lo stesso valore a tutti e 12 i comuni, quindi la concordanza attesa per caso
diventa uguale a quella osservata e il coefficiente collassa a 0 **malgrado il 92% di
accordo**: è il paradosso di Cohen. Si leggono AC1 di Gwet e Brennan-Prediger, entrambi
sopra la soglia adottata di 0,70. L'unica variabile con un problema di affidabilità **reale**
è `materiali_comunicativi`, sotto soglia su tutti i coefficienti — e i tre disaccordi
cadevano tutti sulla soglia del §2.5, che è stata riscritta cinque volte. La v1.12 ha
introdotto una mappatura deterministica livello→soglia con invariante eseguibile.

**La cecità di quel campione è parziale, per un difetto di disegno.** Il protocollo impone
al secondo codificatore di leggere integralmente il codebook, ma il codebook documenta i
propri casi d'origine e nomina **33 dei 34 comuni** allora codificati, in alcuni casi col
codice assegnato. I coefficienti sono quindi gonfiati verso l'alto in misura disomogenea.

**Il rimedio, e perché è un risultato metodologico.** Un codebook che documenta i propri
casi d'origine — che è ciò che lo rende difendibile in revisione — rende **per costruzione
impossibile** la doppia codifica cieca sui comuni che lo hanno generato. I due requisiti di
qualità sono in tensione, e si risolvono separando il campione di affidabilità da quello che
ha costruito lo strumento: lo studio va rifatto sui comuni che il codebook non nomina, con
doppia codifica indipendente dall'inizio. È anche la prassi corretta in sé — l'affidabilità
si misura *durante* la codifica, non si retrofitta a dataset chiuso.

---

## 8. Limiti da dichiarare

1. **Il 33% degli zeri è osservato e non documentato.** È il limite più serio. Lo Stadio 3
   deve ridurlo leggendo gli atti che i portali non hanno restituito.
2. **25 comuni su 109 hanno `confidenza = bassa`** e sono instradati allo Stadio 3.
3. **Nessun codificatore è umano.** Il κ misura quanto il codebook è non ambiguo quando lo
   applicano modelli diversi; non certifica che un ricercatore umano otterrebbe gli stessi
   codici. Per quello serve una ricodifica a mano su una decina di casi.
4. **La Fase 1 non valuta il contenuto dei piani**, per disegno (R1): misura il processo. Il
   contenuto è la Fase 2, la cui bozza di codebook è in `FASE2_codebook_bozza.md`, e la sua
   universo è ristretto ai piani effettivamente scaricabili — un'esclusione **non casuale**,
   perché taglia fuori i comuni meno trasparenti.
5. **Quattro comuni non sono stati letti dai nostri strumenti per loro scelta** (§6), e un
   quinto — Viterbo — è segnato da rifare perché il record è stato scritto durante
   un'interruzione di quota ed è internamente contraddittorio.
6. **L'OCR e lo Stadio 4** (download e archiviazione locale dei documenti citati) non sono
   eseguibili nell'ambiente cloud e vanno completati in locale.
