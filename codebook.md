# Codebook — Fase 1
### Censimento dell'inclusività dei piani di emergenza dei comuni capoluogo

**Versione 1.28 — CONGELATA** · 31 ottobre 2026
Universo: 109 comuni capoluogo (`frame.csv`)
Riferimento normativo: *Indicazioni operative del Capo Dipartimento della Protezione Civile per la pianificazione degli interventi di protezione civile a favore di persone con specifiche necessità*, 10 marzo 2025, G.U. n. 68 del 22 marzo 2025

> **Stato.** Questa versione recepisce il pilota su 10 comuni (Roma, Milano, Bologna, Perugia, Pescara, Catanzaro, Sondrio, Isernia, Oristano, Belluno). Da qui in avanti ogni modifica impone la ri-codifica dei comuni già fatti: il registro delle modifiche al §8 è il verbale da allegare al paper.

---

## 1. Regole generali di codifica

**R1 — Il criterio è la domanda, non il documento** *(riformulata in v1.9)*. La Fase 1 risponde a una sola domanda: **chi ha partecipato alla redazione del piano**. Cerca quindi il **processo** dovunque sia documentato — delibera di approvazione e verbale di seduta, determina di affidamento, atti di indirizzo, comunicati, e anche il **capitolo metodologico o introduttivo del piano**, dove spesso si dichiara con chi è stato redatto. Non valuta il **contenuto** del piano (misure, procedure, sezioni dedicate, accessibilità del documento), che è Fase 2.

La formulazione precedente — «non si apre il piano» — vietava il documento invece della domanda, e scartava prove di processo solo perché si trovavano nel posto sbagliato: Ascoli ha un «Allegato 7 — Piano di formazione per la gestione inclusiva», Messina una sezione 15 «Emergenza e disabilità», e in entrambi i casi la traccia dell'istruttoria poteva stare lì.

**In pratica:** si legge l'indice del piano e, se esiste, la sezione su premesse, metodologia o soggetti coinvolti. **Non** si leggono i capitoli di rischio né le sezioni sulla disabilità per ricavarne contenuti: se nel farlo si incontra materiale di contenuto, si annota in `note` come lead per la Fase 2 e **non si codifica**.

**R1-bis — I materiali comunicativi si aprono sempre.** La Fase 1 si basa su ciò che è visibile *senza leggere il piano*: pagine web, news, delibere, albo pretorio, amministrazione trasparente, portali regionali, stampa locale, siti di associazioni. **Non si apre il PDF del piano** per cercarvi contenuti sulla disabilità: è Fase 2.
*Eccezioni esplicite:* (a) pagine indice e schede che elencano i fascicoli, per contare i file e leggerne i titoli; (b) richieste HTTP di sola verifica di esistenza e dimensione (HEAD, o GET con `-r 0-0`); (c) **i materiali comunicativi possono e devono essere aperti**, perché non sono il piano ed è l'unico modo per valorizzare `lis`, `caa`, `easy_to_read`, `braille`, `sottotitoli` — che altrimenti resterebbero sistematicamente vuoti, azzerando l'indicatore centrale della ricerca.

**R2 — Mai inferire.** Non si deduce la presenza di un piano dall'esistenza di un gruppo comunale di protezione civile, né il coinvolgimento delle associazioni dalla presenza di una consulta sulla disabilità. Vedi la lista nera al §4.

**R3 — Ogni codice diverso da zero richiede una prova.** URL della fonte più **citazione letterale** (max 300 caratteri). Un codice senza prova è respinto dal QA.

**R4 — `no` e `nr` non sono sinonimi.** `no` solo se una fonte attesta l'assenza (una delibera che dà mandato di redigere il piano, un atto che lo dichiara in corso). In ogni altro caso di mancato reperimento: `nr`. `nr` misura un deficit di **trasparenza**, `no` un deficit di **pianificazione**.

**R5 — Tracciare le query.** Se l'esito è `nr`, `query_log` e `note` devono dimostrare la diligenza della ricerca.

**R6 — Un solo piano per comune, con tre precisazioni** *(riscritta dopo il pilota)*:
- (a) Se esistono più **versioni** dello stesso piano, si codifica la più recente pubblicamente disponibile.
- (b) Se il comune pubblica un piano generale e **piani stralcio o integrativi** più recenti, `piano_anno` è l'anno del **piano generale**; l'anno dello stralcio più recente va in `piano_anno_ultimo_stralcio`. *Motivo:* applicare la regola (a) a Bologna avrebbe dato 2025 → `post`, classificandola come allineata alle Indicazioni operative, quando il suo piano generale è del 2016. `piano_pre_post_2025` si calcola **sempre** sul piano generale.
- (c) Se il piano è articolato in **fascicoli complementari di età diversa** (non alternativi), `piano_anno` è l'anno del fascicolo più recente e `piano_anno_min` quello del più vecchio. La forbice è un dato di interesse: Oristano va da 2011 a 2015, cioè non è mai stato aggiornato in blocco.

**R6-quater — Un aggiornamento di Giunta del solo modello di intervento non sposta `piano_anno`** *(v1.18)*. Un atto di Giunta che riorganizza il **modello di intervento** o le funzioni del COC è un adeguamento organizzativo, non una nuova approvazione del piano: `piano_anno` resta quello dell'ultima approvazione **consiliare** del piano e l'anno dell'atto di Giunta va in `piano_anno_ultimo_stralcio`. *Caso d'origine:* **Sassari**, piano generale D.C.C. 5 del 03/03/2020 e aggiornamento del modello di intervento con delibera di Giunta del 06/07/2026. ⚠️ **La posta in gioco è alta:** leggendo R6(a) o R6(c) quel comune diventerebbe 2026, cioè **`post`**, e sarebbe un falso positivo sulla variabile indipendente centrale. È la stessa logica di R6-bis — l'organo competente ad approvare il piano è il Consiglio — e della regola v1.6 sull'organo deliberante.

**Il Commissario straordinario con poteri di Consiglio vale come organo consiliare** *(v1.18)*. Un comune in gestione commissariale approva con deliberazione del Commissario; ai fini di R6-bis e della regola v1.6 quell'atto **è** l'approvazione consiliare. *Caso d'origine:* **Nuoro**, deliberazione del Commissario straordinario con poteri di Consiglio n. 50 del 26/11/2024.

**R6-bis — Adottato non è approvato, e conta il piano in vigore** *(v1.8)*. Un piano **adottato** dalla Giunta e non ancora approvato dal Consiglio **non sostituisce** il piano in vigore: `piano_anno` resta quello del piano vigente e l'adozione si annota. *Caso d'origine:* Caserta, dove la Giunta «approva» un nuovo piano il 06/06/2024 ma una deliberazione del 2025 parla ancora di «nelle more dell'approvazione di un nuovo Piano» — prova che l'atto del 2024 non ha concluso l'iter. Codificato 2015. **Attenzione:** questa regola può spostare un comune da `post` a `pre` sulla variabile indipendente centrale, quindi va applicata con la citazione a supporto.

**R6-ter — Discordanza fra fonti istituzionali di pari rango** *(v1.8)*. Quando un elenco regionale e un atto comunale danno estremi diversi, **prevale la fonte comunale**, che è l'amministrazione titolare dell'atto; la discordanza si annota. *Casi d'origine:* Napoli (elenco regionale «566, 12/07/2012, CC» contro pagina comunale «Giunta n. 566 del 13/07/2012») e Caserta (elenco «115, 01/01/2015» contro scheda comunale «n. 113, 29/12/2015»). **Nota sugli elenchi regionali:** le date tipo `01/01/<anno>` sono **segnaposto**, non date reali — a Caserta lo stesso valore ricorre per molti comuni. Non vanno mai usate per `piano_data_approvazione`.

**Il segnaposto vale zero anche quando è il comune stesso a pubblicarlo** *(estensione v1.17)*. Non riguarda solo gli elenchi regionali: una pagina comunale può dichiarare l'atto con i campi **mai compilati**. *Caso d'origine:* **Taranto**, la cui pagina istituzionale scrive «piano vigente approvato con **DCC n. __ del __/05/2023**» e, poche righe sopra, cita un atto diverso e completo del 2020. Regola: un segnaposto **non** vale come attestazione degli estremi e non completa la via dell'attestazione del §2.2; quando la stessa fonte cita due atti, vale **l'ultimo con numero e data pieni**, e la contraddizione si annota con `piano_anno_incerto = si`.

**Boilerplate di fornitore** *(v1.17)*. Le piattaforme commerciali di pianificazione generano piani con capitoli **identici** fra comuni diversi — il capitolo «Pianificazione partecipata» è lo stesso nei piani di Bari e Foggia, entrambi su TEGIS. È l'equivalente, sul lato fornitore, del testo da template regionale: è **prescrittivo** e per R12 vale `nessuna`, non `piano_capitolo_redazione`. Il lessico è quello giusto e proprio per questo inganna. Indizio operativo: se lo stesso paragrafo compare in due comuni della stessa piattaforma, è boilerplate.

**R7 — Archiviazione locale, non Wayback** *(riscritta: la versione 0.1 non era eseguibile)*. L'API di disponibilità di `web.archive.org` risponde 429 e l'endpoint `/save/` va in timeout: **verificato direttamente, non è una limitazione dei singoli agenti**. Lo snapshot non è più richiesto all'agente. Lo script dello Stadio 4 salva una **copia locale dell'HTML** di ogni pagina citata in `snapshot/<id_comune>/`, con data e hash SHA-256. Come prova di citazione per un paper funziona allo stesso modo ed è interamente sotto il nostro controllo. La **Wayback CDX API** resta invece utilissima *in lettura* ed è promossa a strumento standard del protocollo (§5).

**R8 — Data di accesso obbligatoria** su ogni record.

**R9 — Conservatività.** Nel dubbio tra due codici si assegna **il più basso** e si annota il dubbio. In un'indagine che misura un deficit, un falso positivo è più dannoso di un falso negativo.

**R10 — Precedenza dell'evidenza citabile sul rango della fonte** *(nuova)*. Nella gerarchia di `piano_anno_fonte`, "disponibile" significa *citabile con citazione letterale verificata*. Una fonte di rango superiore individuata ma **non estraibile** (PDF con flussi compressi, scansione) non promuove il rango: si annota in `note` e si segnala per OCR allo Stadio 3. *Caso d'origine:* a Pescara la delibera era citata in un PDF della Prefettura non estraibile.

**R12 — Una fonte solida ma muta sul processo non documenta il processo** *(v1.12)*. È la regola più richiesta dalla doppia codifica: **quattro codificatori su cinque l'hanno segnalata in modo indipendente**, su quattro comuni diversi, e la stessa situazione è stata codificata in tre modi.

`coinvolgimento_evidenza_forza` misura (dalla v1.10) la solidità della fonte **che documenta chi ha partecipato alla redazione**. Una fonte può essere del rango più alto e non dire nulla su quel punto:

- a **Venezia** sono stati letti il verbale di seduta *e* la trascrizione integrale, 207 pagine, e non contengono una riga sull'istruttoria;
- a **Perugia** il capitolo di redazione del piano **tace** su chi lo ha scritto;
- ad **Ancona** il capitolo sulla partecipazione è testo normativo di indirizzo copiato dalla D.G.R., che prescrive come si *dovrebbe* fare senza dire che cosa si è fatto.

**Decisione.** Vale la gerarchia del §2.3 **solo per ciò che la fonte afferma**. Se la fonte è stata letta e **non dichiara soggetti**, `coinvolgimento_evidenza_forza = nessuna`, e lo zero è **osservato**, non documentato. Il valore `atto` richiede che l'atto **elenchi** i soggetti dell'istruttoria; `piano_capitolo_redazione` richiede un capitolo **constatativo** («il piano è stato redatto da…»), non un capitolo metodologico o prescrittivo.

**Precisazione v1.13 — l'iter istituzionale non è l'istruttoria.** La regola v1.9 dice che quando l'atto è letto e `soggetti_consultati` è compilato senza associazioni di rappresentanza lo zero è *documentato* (`atto`). Ma un atto può elencare **solo il proprio passaggio istituzionale** — «proposta della Giunta, parere della Commissione consiliare» — e questo non dice nulla su chi ha contribuito a **redigere** il piano: è l'amministrazione che verbalizza la propria procedura.

Discriminante: `coinvolgimento_evidenza_forza = atto` richiede che l'atto nomini **chi ha contribuito alla redazione** — professionisti incaricati, uffici estensori, enti, volontariato, associazioni, cittadini consultati. Se nomina **soltanto** gli organi che hanno deliberato e i loro pareri, l'atto è **muto sul processo** e vale `nessuna`.

*Casi d'origine:* **Livorno**, dove l'istruttoria elenca l'ATI affidataria, un gruppo di lavoro interno, Regione e Provincia, il volontariato, i gestori dei servizi essenziali, il Collegio dei Periti, i dipendenti e i cittadini → `atto`, zero **documentato**. **Savona**, dove la delibera registra solo la proposta di Giunta e il parere della Terza Commissione → `nessuna`, zero **osservato**.

**Il discriminante operativo: organo o ufficio** *(v1.23, dalla rilettura dei 42 record)*. Applicando la precisazione a tutti i 42 record con `forza = atto` la stessa ambiguità è ricomparsa quattro volte (Trieste, Palermo, Napoli, Pistoia): l'atto nomina **una struttura amministrativa come proponente** e nessun soggetto esterno. È «l'iter istituzionale» o è «chi ha redatto»?

Decisione: **conta la natura del soggetto nominato, non il verbo**.

- nomina **soltanto organi deliberanti** — Giunta, Consiglio, commissioni consiliari — e i **pareri di rito** (regolarità tecnica e contabile, conformità del Segretario) → `nessuna`. Sono l'amministrazione che verbalizza la propria procedura, e di chi abbia scritto il piano non dicono niente;
- nomina una **struttura amministrativa** (Settore, Servizio, Dipartimento, U.O.A., Ufficio di protezione civile) come proponente, estensore o istruttore, oppure **qualunque soggetto esterno** → `atto`. Nominare l'ufficio risponde alla domanda della ricerca: la redazione è stata interna a quella struttura, e nessun soggetto esterno vi ha preso parte.

*Perché non è una concessione:* il valore `atto` non significa «processo inclusivo», significa «l'assenza è constatabile». Un atto che dice «proposta del Dipartimento Protezione Civile» e non nomina nessun altro **documenta** che il piano è stato scritto dentro l'amministrazione. ⚠️ **Correzione v1.25 — l'esempio di Trieste era una citazione troncata, e il troncamento ne rovesciava il senso.** Fino alla v1.24 questo paragrafo portava Trieste come «il caso più forte del dataset», scrivendo che la sua delibera «dichiara che il piano *pur non rientrando tra le fattispecie sottoposte a consultazione obbligatoria di cui all'art. 24 punto 9) del Regolamento*» e concludendo che «l'amministrazione afferma che la consultazione non era dovuta, **e non l'ha fatta**».

La frase dell'atto **non finisce lì**. Letta per intero — OCR del 19/10/2026 e riscontro visivo su pag. 4 dell'atto — dice:

> «dato atto che il presente atto, unitamente all'aggiornamento del "Piano comunale di emergenza di Protezione Civile", pur non rientrando tra le fattispecie sottoposte a consultazione obbligatoria di cui all'art. 24 punto 9) del Regolamento per il funzionamento delle Circoscrizioni di Decentramento, **è stato preventivamente trasmesso ai Consigli Circoscrizionali** al fine di dare contezza dei contenuti del documento succitato e la massima pubblicità dello stesso **stante l'importanza della tematica trattata**»

L'amministrazione non dichiara di non aver consultato: dichiara che non era obbligata **e di aver trasmesso lo stesso**, motivandolo con l'importanza del tema. La conclusione «e non l'ha fatta» era nostra, non dell'atto.

**Che cosa cambia e che cosa no.** La codifica di Trieste **non cambia**: i Consigli Circoscrizionali sono organi del decentramento comunale, non soggetti esterni né associazioni di rappresentanza, quindi `coinvolgimento_disabili` resta 0 e `coinvolgimento_evidenza_forza` resta `atto` per la struttura proponente. Cambia l'**esempio**: Trieste non è più il caso dell'assenza dichiarata, ed è anzi un comune che una forma di passaggio partecipativo l'ha fatta, pur fuori obbligo. Il caso da citare per «l'assenza constatabile» è un atto che nomina solo la struttura proponente e nessun altro — **Livorno** e **Savona** al §1 restano gli esempi puliti del discriminante.

⚠️ **E la lezione di metodo, che vale oltre questo caso:** una citazione troncata a metà frase può dire l'opposto della fonte, e questa l'avevamo troncata **esattamente dove il senso si rovescia**. Le citazioni degli atti vanno chiuse su una frase intera o segnalate come parziali. Verbale in `log/arbitraggio.md`.

⚠️ **`delibera_stato` descrive l'atto da cui vengono i soggetti, non necessariamente l'atto di approvazione** *(v1.23)*. Ambiguità rivelata da **Caltanissetta**: il testo delle delibere di adozione e approvazione (G.C. 53 del 18/05/2022, C.C. 63 del 18/10/2022) non è stato recuperato, ma **un altro atto** pubblicato all'albo è stato letto per intero ed è quello che documenta il processo. Poiché la v1.13(c) ammette espressamente un atto diverso da quello di approvazione, `delibera_stato = letta` è corretto: il campo dice che **l'istruttoria da cui è tratto `soggetti_consultati` è stata letta**. Lo stato dell'atto di approvazione in quanto tale vive in `piano_anno_fonte` e in `note`. Senza questa precisazione lo stesso record sarebbe codificabile in due modi opposti.

✅ **Verifica chiusa il 13/10/2026** *(v1.23)*. I 42 record con `coinvolgimento_evidenza_forza = atto` — di cui **40 sono zeri**, ed è su quei 40 che si misura la quota di assenza *documentata* (erano 24 quando la regola è nata, sui 34 comuni allora codificati) — sono stati riletti **uno per uno a mano**, come la regola imponeva: lo screening automatico non è affidabile, perché distinguere «Servizio Protezione Civile della Regione» (esterno) da «Servizio Protezione Civile del Comune» (interno) richiede di leggere la stringa, non di cercare parole chiave. **Esito: 42 su 42 confermati, nessuna ri-codifica.** La quota di zeri documentati non si abbassa. Verbale e reperti in `log/arbitraggio.md`; il discriminante che la rilettura ha reso necessario è qui sotto.

**Perché è la regola più importante di questa versione.** La quota di «zeri documentati da un atto» è la cifra principale dei risultati. Senza R12 quella quota include casi in cui l'atto è stato letto e non dice nulla, cioè misura *la nostra diligenza nel procurarci documenti* invece della *documentabilità dell'assenza*. `delibera_stato = letta` resta un dato sulla trasparenza e va valorizzato comunque: dice che l'atto era accessibile, non che fosse informativo.

**R11 — Un ostacolo dei nostri strumenti non è un ostacolo del comune** *(v1.11)*. `ostacoli_tecnici` misura ciò che impedisce **al cittadino** di raggiungere i documenti del comune: è per questo che il §2.7 lo dichiara variabile sostanziale e non campo di servizio. Non vi si registra ciò che impedisce **a noi** di lavorare.

La distinzione cade su tre classi di eventi che nel corso della rilevazione si sono presentate tutte:

- **ostacolo del comune** → si registra: il portale risponde 503, il certificato TLS è scaduto, il sito è in migrazione, `robots.txt` esclude il percorso, il WAF rifiuta la richiesta, il contenuto esiste solo dietro un guscio SPA. Sono fatti sulla pubblicazione, e un cittadino li incontrerebbe;
- **ostacolo di un nostro strumento** → **non** si registra in `ostacoli_tecnici`, si annota in `note`: il 429 dell'API di `web.archive.org` (R7 accerta che non è una limitazione dei singoli agenti), un timeout di `WebFetch` dove `curl` risolve, l'indisponibilità dell'OCR nell'ambiente di esecuzione, un limite di quota di un motore di ricerca;
- **ostacolo dell'ambiente di esecuzione** → **non** si registra, e **sospende la codifica** invece di produrre `nr`. Se non possiamo raggiungere il sito, non sappiamo nulla della sua reperibilità.

*Casi d'origine:* Catanzaro, dove `wayback_429` era stato messo fra gli ostacoli del comune; e la sessione del 10/10/2026, in cui la policy di rete dell'ambiente negava tutto l'egress — verbale in `log/blocco_rete_sessione_cloud.md`.

**Perché è una regola e non una pulizia.** Per R4 `nr` attribuisce al comune un **deficit di trasparenza**. Un `nr` prodotto da un ostacolo nostro attribuisce al comune un difetto che è nostro, e lo fa sulla variabile che la ricerca misura. È lo stesso errore, con il segno invertito, che il §3 corregge distinguendo l'assenza *documentata* da quella *osservata*: là non si conclude dal silenzio, qui non si conclude dalla propria cecità.

**Corollario operativo.** L'enum del §2.7 è chiuso: un valore che non vi compare non si inventa. I valori fuori enum non si tabulano e sfuggivano al QA, perché `consolida.py` non valida i campi multi-valore; il controllo è ora in `scripts/coerenza.py`, da eseguire su `raccolta/` prima di ogni commit di dati.

**R13 — La continuità si cerca nella partecipazione, non nell'organismo** *(v1.22)*. Il codice 3 elenca fra i suoi criteri l'«organismo permanente». Non basta che un organismo permanente esista nel comune e abbia collaborato una volta: deve essere permanente **nella pianificazione**. Regola, casi e test operativo al §3.

---

## 2. Dizionario dei campi

### 2.1 Identificazione (precompilata da `frame.csv`, non modificabile dagli agenti)

`id_comune` · `comune` · `slug` · `sigla` · `provincia` · `regione` · `ripartizione` · `citta_metropolitana` · `abitanti` · `abitanti_data_rif` (2025-01-01) · `classe_demografica` (`<50k` / `50-100k` / `100-250k` / `>250k`)

Variabili di contesto a livello regionale, precompilate (§7):
`portale_regionale_piani` (`si` / `no` / `riservato_enti`) · `linee_guida_regionali` (estremi) · `linee_guida_regionali_disabilita` (`si` / `no`)

### 2.2 Piano di emergenza

| Campo | Valori | Regola |
|---|---|---|
| `piano_presente` | `si` / `no` / `nr` | `si` se è raggiungibile online almeno un documento che costituisce il piano comunale. Una pagina che descrive il piano **senza renderlo scaricabile** → `si` con `piano_n_file = 0` (caso Pescara, Milano parziale, Bologna piano generale). Un documento reperibile **solo** su Wayback e con nessun URL vivo → `nr`, perché il cittadino non può raggiungerlo — **salvo** che una pagina istituzionale viva ne attesti l'esistenza con gli estremi dell'atto: in quel caso vale la regola precedente (`si` con `piano_n_file = 0`) e `piano_reperimento = attestato_non_pubblicato`. *(v1.5, armonizzazione.)* Caso d'origine: Agrigento, la cui pagina viva dichiara «Piano di Protezione Civile Anno 2022 approvato con Delibera di Giunta n. 256 del 07/12/2022» mentre tutti i documenti rispondono 404. È la stessa situazione epistemica di Pescara, Milano e del piano generale di Bologna, e va codificata allo stesso modo: **il piano esiste, non è pubblicato**. Distinguerla da `nr` è essenziale, perché separa il deficit di *trasparenza* da quello di *pianificazione*, che è il cuore di R4.

⚠️ **`piano_n_file = 0` non significa «zero file pubblicati»: distinguere la constatazione dalla mancata verifica** *(v1.21)*. Lo zero in `piano_n_file` stava coprendo **due cose opposte**: «abbiamo guardato e non c'è nulla di scaricabile» (constatazione sul comune) e «non abbiamo potuto guardare» (limite di accesso). È lo stesso difetto che la v1.0 aveva corretto su `cartografie_stato`, dove lo `0` confondeva «non esistono» con «esistono ma non pubblicate», e la soluzione è la stessa: **non un numero magico, un valore di stato**.

Nuovo `piano_reperimento = non_verificato`, da usare quando la soglia di `piano_presente` è raggiunta **per via di attestazione** ma la reperibilità dei documenti **non si è potuta accertare** per un ostacolo di accesso. Obbligatori con esso: `ostacoli_tecnici` che nomini il meccanismo, `confidenza = bassa`, e `note` che dichiari che lo zero è **non verificato**.

*Casi d'origine:* **L'Aquila**, SPA Angular la cui API risponde 403 senza il token incorporato nel bundle — che non si usa — con la D.G.C. 583/2021 attestata dalla pagina comunale; e **Potenza**, il cui sito risponde 403 Radware a tutto, `robots.txt` compreso, con la D.G.C. 5/2010 attestata dal comune. In entrambi `attestato_non_pubblicato` sarebbe stato **falso** — afferma una mancata pubblicazione che non abbiamo constatato — e `pagina_viva` altrettanto, perché nessuna pagina con documenti è stata raggiunta. È R11 applicato a un campo in cui non era ancora stato applicato: non si attribuisce al comune un deficit che è della nostra visibilità.

⚠️ **La soglia «numero e data» vale solo per la via dell'attestazione, non quando il documento è raggiungibile** *(precisazione v1.14)*. `piano_presente = si` si raggiunge per **due vie indipendenti**:

1. **via documento** — è raggiungibile online almeno un documento che costituisce il piano. Qui **gli estremi dell'atto non servono**: il piano è lì, e il cittadino lo può leggere;
2. **via attestazione** — nessun documento è raggiungibile, ma una fonte istituzionale attesta l'atto **con numero e data**. Qui gli estremi sono il requisito, e in loro assenza l'esito è `nr`.

*Casi d'origine, che sembravano un'incoerenza e non lo sono:* **Bergamo** ha un documento del piano online e nessun numero d'atto → `si` per la via 1; **Cremona** non ha documenti raggiungibili e il resoconto consiliare attesta organo e data ma **non il numero** → `nr`, perché la via 2 non si completa. Un codificatore ha letto la soglia come se valesse sempre e ha segnalato la discordanza: è la lettura sbagliata, e questa precisazione esiste per impedirla.

**Che cosa conta come attestazione** *(soglia definita in v1.8, perché da essa dipende la tenuta di `piano_presente` su tutti i 109)*. Vale l'attestazione **dell'atto specifico, con numero e data**, da parte di una fonte istituzionale: una pagina comunale, un elenco regionale, una scheda di amministrazione trasparente. **Non vale** la semplice presenza in un registro aggregato senza estremi dell'atto — in particolare **la colonna «Pianificazione di emergenza» del registro DPC non basta**: è una rilevazione statistica del 2022, priva di specificità documentale, e se bastasse renderebbe `piano_presente = si` per 96 comuni su 109 per definizione, svuotando la variabile.

⚠️ **Milano non appartiene a questa famiglia, e l'elenco di esempi qui sopra va letto con la soglia, non contro di essa** *(correzione v1.12, dall'arbitraggio della doppia codifica)*. L'armonizzazione v1.5 elencava «Pescara, Milano e il piano generale di Bologna» come la stessa situazione epistemica di Agrigento, e una normalizzazione del 12/10 aveva portato Milano a `si` + `attestato_non_pubblicato` su quella base. **Era sbagliata, e il secondo codificatore cieco l'ha intercettata.** A Milano non esiste l'atto: la pagina comunale «non nomina atti né anni», l'unica attestazione forte è l'agenzia in-house AMAT che dichiara il Comune «impegnato nell'aggiornamento del proprio Piano» con «anno inizio 2024 (in corso)», e la ricerca su 16.897 atti di Giunta e Consiglio non ha trovato alcuna approvazione. **Un aggiornamento in corso non è un piano approvato**, e senza numero e data la soglia non è raggiunta: Milano è `piano_presente = nr` con `piano_reperimento = nessuno` — e `nr`, non `no`, perché il registro DPC 2022 la dà come dotata di piano e nessuna fonte attesta l'assenza (R4).

**Principio generale che ne segue:** la soglia del §2.2 è **posteriore e più specifica** degli esempi della v1.5, ed è stata introdotta proprio per impedire che `piano_presente = si` fosse vero per definizione. Dove un esempio illustrativo e la soglia divergono, **prevale la soglia**. Gli altri tre casi della famiglia — Agrigento, Salerno, Pescara — hanno tutti numero e data dell'atto attestati da una fonte istituzionale.

*Caso d'origine della soglia:* Salerno. L'elenco regionale campano riporta `26 29/05/2017 CC` e, nelle colonne su pubblicazione e link, un trattino dove i comuni vicini hanno «SI» e l'URL: **è la Regione stessa ad attestare l'atto e a registrare la mancata pubblicazione**. Il piano esiste, nessun documento è raggiungibile, il portale comunale ha la sezione del piano commentata nell'HTML. `si` con `piano_n_file = 0` e `attestato_non_pubblicato`. *(v1.1)* Questa regola **non si applica al portale temporaneamente indisponibile**: se gli URL rispondevano in un passato recente e l'indisponibilità è un guasto o una manutenzione, si codifica normalmente, si valorizza `ostacoli_tecnici` e si rimanda allo Stadio 3 per la riconferma. Caso d'origine: il portale di Roma, 503 su tutto il dominio sia il 07 sia l'08/10/2026, i cui allegati rispondevano a maggio 2026. |
| `piano_reperimento` | `pagina_viva` / `pagina_viva_link_rotti` / `dominio_esterno_non_collegato` / `documenti_vivi_pagina_morta` / `documenti_vivi_pagina_non_reperita` / `attestato_non_pubblicato` / `solo_archivio` / `portale_regionale` / **`non_verificato`** *(v1.21)* / `nessuno` — *(v1.8)* `dominio_esterno_non_collegato` quando il piano è pubblicato su un dominio proprio **non raggiungibile dal sito istituzionale**: dal punto di vista del cittadino che parte dal sito del comune il piano non esiste. Caso d'origine: Avellino, il cui piano 2024 sta su un dominio dedicato e il sito istituzionale espone solo quelli del 2007 e del 2013 | **Campo nuovo e sostanziale.** Metà del lotto C (Isernia, Oristano) ha i PDF online con nessuna pagina che li linki: raggiungibili solo conoscendo l'URL. È un secondo livello di deficit di trasparenza, distinto da `nr`, e va misurato. |
| `piano_tipo_documento` | `piano_completo` / `piano_speditivo` / `estratto_sintesi` / `piano_stralcio_per_rischio` / `settoriale_multiplo` / `non_determinabile` | Un piano speditivo vale `piano_presente = si` ma **forza `confidenza` a non superare `media`**. `non_determinabile` è obbligatorio quando il piano non è pubblicato e il tipo si potrebbe solo desumere dalla descrizione (casi Milano e Pescara): non si attribuisce `piano_completo` sulla fiducia. |
| `piano_anno` | AAAA / `s.d.` | v. R6 e il campo seguente |
| `piano_anno_fonte` | `delibera` > `titolo_piano` > `titolo_file` > `dichiarazione_in_pagina` > `data_pubblicazione_pagina` > `non_determinabile` | **Gerarchia riscritta.** `frontespizio` e `metadati_pdf` sono stati **rimossi**: richiedono di aprire il PDF e R1 lo vieta, quindi in v0.1 il rango 2 della gerarchia semplicemente non esisteva. Sono riservati alla Fase 2, che ricodificherà il campo. `non_determinabile` è obbligatorio quando `piano_anno = s.d.` |
| `piano_anno_incerto` | `si` / `no` | **Vincolo critico.** `data_pubblicazione_pagina` **non è mai sufficiente da sola** a valorizzare `piano_anno` se produrrebbe `post` o `2025_indeterminato`: in quel caso si usa `s.d.`, si pone `piano_anno_incerto = si` e si rimanda allo Stadio 3. *Motivo:* a Isernia gli allegati sono datati 04/04/2025 sulla piattaforma ma il contenuto usa il censimento **2001**. Poiché `piano_pre_post_2025` è la variabile indipendente centrale del paper, un falso positivo qui è l'errore più costoso dell'intera indagine.<br><br>**Estensione v1.12 — il vincolo non dipende solo dal pre/post.** La formulazione precedente vietava `data_pubblicazione_pagina` **solo** quando avrebbe prodotto `post` o `2025_indeterminato`, e questa asimmetria ha fatto divergere due codificatori su Perugia: il primo ha valorizzato 2024 (permesso alla lettera, perché 2024 è `pre`), il secondo ha applicato R9 ed è andato a `s.d.`. Nel merito aveva ragione il secondo: il 2024 era la data di aggiornamento della pagina e di caricamento del PDF, mentre il contenuto del piano usa i residenti al **31/12/2014**. Il vincolo si estende quindi al caso generale: **`data_pubblicazione_pagina` non valorizza `piano_anno` ogni volta che esista evidenza positiva che il contenuto sia più vecchio della pagina** — anno di censimento, dati di riferimento, normativa citata. In quel caso `s.d.` con `piano_anno_incerto = si`. Fuori da entrambe le clausole la fonte resta ammessa, perché `s.d.` distrugge informazione senza ridurre il costo dell'errore. |
| `piano_data_approvazione` | AAAA-MM-GG | **campo nuovo e decisivo (v1.4).** Data esatta della delibera, quando nota. Va compilato ogni volta che `piano_anno_fonte = delibera`.<br><br>**Quale organo, quando sono due** *(regola v1.6)*. Un piano passa spesso prima in Giunta e poi in Consiglio. Vale **la data dell'atto che il comune stesso cita come approvazione**, e in presenza di entrambi **il Consiglio comunale**, coerentemente con l'obbligo di approvazione consiliare. *Caso d'origine:* Venezia, proposta approvata dalla Giunta il 06/11/2025 e delibera di Consiglio del 26/03/2026 — e **tutte le fonti di stampa e di settore si fermano alla fase di Giunta**. Chi si fermasse lì codificherebbe 2025 (`2025_indeterminato`) invece di `post`: la trappola cade esattamente sulla variabile indipendente centrale, quindi la data va sempre cercata sull'atto finale.<br><br>**Che cosa significa `piano_anno_fonte = delibera`** *(precisazione v1.6)*: che **numero e data dell'atto sono attestati da una fonte istituzionale**, non necessariamente che si sia letto il testo della delibera. Il comune che cita i propri estremi è sufficiente. Il campo derivato `piano_pre_post_2025` si calcola **sulla data** quando questa è nota, e solo in sua assenza sull'anno.<br><br>**Perché serve la data e non l'anno.** Le Indicazioni operative sono del 10/03/2025, pubblicate in G.U. il 22/03/2025. Calcolare la variabile sull'anno manda in `2025_indeterminato` tutti i piani del 2025, **cancellando la distinzione proprio nell'anno in cui è più informativa**. Caso d'origine: Ascoli Piceno approva il 18/02/2025 (**prima** del decreto) e Ancona il 10/07/2025 (**dopo**), e con la regola per anno risultavano identiche; con la data esatta diventano `pre` e `post`. Essendo questa la variabile indipendente centrale del paper, era il difetto più costoso del codebook. |
| `piano_anno_ultimo_stralcio` | AAAA | v. R6(b) |
| `piano_anno_min` | AAAA | v. R6(c) |
| `piano_url` | URL | Pagina di atterraggio. Se la pagina è morta e i documenti vivi: snapshot Wayback della pagina indice, URL diretti in `piano_file_elenco`, e `piano_reperimento = documenti_vivi_pagina_morta`. |
| `piano_n_file` | intero | **Numero di file scaricabili distinti** (PDF/HTML testuali), non le articolazioni logiche. Roma ha 8 fascicoli ma 10 PDF. Un PDF unico che contiene tre volumi conta **1** (Perugia). *(v1.7)* **Si escludono dal conteggio, annotandoli:** la delibera di approvazione del piano e gli altri atti amministrativi allegati; i piani di altra natura allegati per comodità (piano di rischio aeroportuale, PEE Seveso, piani provinciali). `piano_n_file` conta il **corpus documentale del piano**, non il contenuto della cartella. *(v1.5)* **I dataset tecnici pubblicati in blocco si contano a parte**, non in `piano_n_file`: Messina espone 2.357 file di cui 2.176 sono schede dei nodi critici, e conteggiarli renderebbe la variabile incomparabile fra comuni. Si registra il conteggio del corpus documentale del piano e si annota a parte la consistenza del dataset. |
| `piano_n_fascicoli` | intero | articolazione logica dichiarata |
| `piano_cartografie` | intero | conteggio **effettivo dei link**; una cifra dichiarata diversa va in `note` (Roma dichiara 289, ne linka 288) |
| `cartografie_stato` | `nessuna` / `pubblicate` / `citate_non_pubblicate` / `interattive` / `misto` / `non_censibili` / **`esistenti_non_isolabili`** *(v1.12)* | `0` da solo era ambiguo: a Sondrio significa «esistono ma non sono pubblicate» (il comunicato stampa 40/2022 le dichiara), a Belluno «ce ne sono 19 pubblicate». Nessun numero magico tipo `-1`. `misto` per il caso doppio: Bologna ha 8 tavole pubblicate negli stralci **e** 6 tavole 1:20.000 del piano generale citate e non pubblicate. Si codifica il corpus effettivamente inventariato e si annota l'altro. |
| `piano_formato` | `pdf_testo` / `pdf_scansione` / `html` / `misto` | **compilato dallo script dello Stadio 4**, non dall'agente |
| `piano_file_elenco` | lista | `{titolo, url, tipo}` con `tipo` ∈ `testuale` / `cartografia` / **`incerto`**. La disambiguazione degli incerti spetta allo script dello Stadio 4, che apre comunque i file per rilevarne il formato: più onesto che forzare l'agente a indovinare da titolo e peso. |

**Il piano intercomunale approvato dal Consiglio del comune VALE come piano comunale** *(v1.16)*. Molti comuni aderiscono a un piano redatto in forma associata — un'unione di comuni, un ambito territoriale — e lo approvano con delibera del **proprio** Consiglio. In quel caso è il piano di quel comune a tutti gli effetti: l'ente titolare dell'atto è il comune, e il cittadino di quel comune vi trova il proprio territorio. *Caso d'origine:* **Ferrara**, Piano Intercomunale Terre Estensi (Ferrara, Voghiera, Masi Torello), approvato dal Consiglio comunale di Ferrara. Si annota la natura associata e l'elenco dei comuni aderenti, che è un dato di interesse: la pianificazione associata è una politica di scala e va distinta dallo sforzo del singolo comune, come già si fa per i materiali da template sovracomunale (§2.5).

**Non valgono come piano comunale** (esclusione esplicita): i Piani di Emergenza Esterna (PEE) ex Seveso, prodotti da gestore o Prefettura; i piani **provinciali o d'ambito** approvati da un **altro ente** e non dal comune; le schede di informazione sui rischi di incidente rilevante. Vanno annotati, non conteggiati. *Rischio concreto:* cercando "piano emergenza <comune>" i PEE della Prefettura escono in cima ai risultati.

### 2.3 Coinvolgimento dei rappresentanti delle persone con disabilità

| Campo | Valori |
|---|---|
| `coinvolgimento_disabili` | `0` / `1` / `2` / `3` — scala al §3 |
| `coinvolgimento_evidenza` | citazione letterale, max 300 caratteri |
| `coinvolgimento_url` | URL |
| `coinvolgimento_fonte_tipo` | `delibera` / `news_comunale` / `verbale` / `stampa` / `sito_associazione` / `altro` / **`nessuna`** *(v1.12, obbligatorio quando il codice è 0 e non esiste una fonte)* |
| `delibera_url` | *(v1.9)* URL della delibera di approvazione o del verbale di seduta |
| `delibera_stato` | *(v1.9, esteso in v1.10)* `letta` / `reperita_non_estraibile` / `bloccata_da_waf` / **`bloccata_da_robots`** *(v1.13)* / **`attestata_non_raggiungibile`** *(v1.16)* / `non_reperibile` / `non_cercata` — `letta` significa che il testo dell'istruttoria è stato effettivamente estratto e valutato. *(v1.10)* `reperita_non_estraibile` vale ora **solo per i documenti illeggibili anche con OCR**: poiché l'OCR di sistema è disponibile (§5), una scansione non è più un ostacolo. `bloccata_da_waf` per l'atto che esiste e sarebbe leggibile ma il cui server rifiuta la richiesta: **non si aggira il blocco**, si registra. Caso d'origine: Caserta, dove il portale di trasparenza risponde 403 anche a uno user-agent di browser |
| `soggetti_consultati` | *(v1.9)* elenco **letterale** dei soggetti che l'atto dichiara coinvolti nell'istruttoria, quali che siano: uffici, professionisti incaricati, enti, volontariato, associazioni. È il campo che rende lo zero documentabile — **un elenco che non contiene associazioni di rappresentanza è la prova dell'assenza**, non la sua mancanza |
| `coinvolgimento_evidenza_forza` | *(v1.4, ridefinito in v1.10)* **Misura quanto è solida la fonte che documenta il PROCESSO**, cioè chi ha partecipato alla redazione — non la fonte del codice assegnato, che sta in `coinvolgimento_fonte_tipo`. Scala decrescente: **`atto`** (delibera o verbale letti) · **`piano_capitolo_redazione`** *(nuovo in v1.10)* (frontespizio, premessa o capitolo metodologico del piano approvato: è un documento ufficiale, ma dichiara chi ha *scritto*, non chi è stato *sentito*) · **`comunicato_comunale`** · **`stampa`** · **`nessuna`**.<br><br>**Perché la distinzione conta.** Il campo era usato per due cose insieme, e tre agenti hanno dovuto scegliere a loro discrezione: la stessa fonte è finita come `atto` per Benevento e Messina, `comunicato_comunale` per Treviso, `stampa` per Ancona. Poiché la quota di «zeri documentati da un atto» è la cifra principale dei risultati, l'incoerenza la falsava. Caso inverso: ad Ascoli Piceno la delibera **è** stata letta e la sua istruttoria trascritta, quindi il processo è documentato da un `atto`, anche se il codice 1 poggia su un comunicato — i due fatti vanno in campi diversi. |
| `coinvolgimento_soggetti` | organizzazioni citate (FISH, FAND, UICI, ENS, Anffas, consulta comunale disabilità…) |

### 2.4 Impegno formale alla pianificazione inclusiva *(sezione nuova)*

| Campo | Valori | Regola |
|---|---|---|
| `impegno_inclusivo` | `si` / `no` / `nr` | Esistenza di un impegno **formale, datato e documentato** a rendere inclusiva la pianificazione di protezione civile |
| `impegno_tipo` | `atto_indirizzo` / `progetto_finanziato` / `convenzione` / `nessuno` | *(v1.1)* |
| `impegno_evidenza` / `impegno_url` / `impegno_atto` | testo / URL / estremi | |

**Ampliamento della v1.1 — e perché vale una deroga al congelamento.** La v1.0 definiva l'impegno come un **atto di indirizzo**, cioè di fatto un atto consiliare. Questa definizione scartava il reperto più forte dell'intero pilota: il Comune di **Pescara è capofila del progetto europeo RESCUE NET** (Erasmus+ KA210-ADU, avvio 12/11/2025), «nato per rendere i sistemi di protezione civile più inclusivi, accessibili e resilienti, soprattutto per le persone con disabilità sensoriali», con l'obiettivo dichiarato di «creare protocolli operativi inclusivi» e di formare 100 volontari «sull'uso di linguaggi accessibili, tra cui la Lingua dei Segni Internazionale». È un impegno formale, datato, finanziato e verificabile, più sostanziale di molte delibere — e la v1.0 lo buttava via perché non era una delibera.

`impegno_inclusivo = si` vale quindi anche per un **progetto finanziato** o una **convenzione** il cui oggetto dichiarato sia rendere inclusiva la pianificazione o l'informazione di protezione civile, purché vi sia un atto o un documento ufficiale datato e un ruolo formale del comune. Restano esclusi gli affidamenti di servizi a persone con disabilità non riferiti alla protezione civile (v. lista nera del §4).

L'attesa della v1.0 — «molti comuni avranno l'impegno senza avere il coinvolgimento» — **non è confermata dal pilota**: con la definizione v1.0 l'esito era 1 su 10. La distanza tra intenzione dichiarata e processo partecipativo misura 1 contro 0, non "molti" contro 0. L'ampliamento della v1.1 serve proprio a verificare se quella distanza esista davvero o se sia un artefatto della definizione.

**Perché un campo separato.** Il Consiglio comunale di Bologna ha deliberato nel DUP 2023-25 l'obiettivo di integrare nel piano «specifiche disposizioni per le azioni e gli interventi di protezione civile da mettere in atto per persone con disabilità di diversa natura», ribadito da un ordine del giorno del 2025. È un impegno deliberato, datato e citabile — ma riguarda il **contenuto** del piano, non il **processo** di redazione: nessun soggetto coinvolto, quindi la scala del §3 impone 0. Senza questo campo il dato più rilevante su Bologna finirebbe solo in `note` e non entrerebbe in nessuna tabella. La scala del coinvolgimento resta una misura di **processo**; questa è una misura di **intenzione dichiarata**. Attesa: molti comuni avranno l'impegno senza avere il coinvolgimento, e la distanza tra i due è un risultato in sé.

### 2.5 Materiali comunicativi rivolti alla popolazione

| Campo | Valori |
|---|---|
| `materiali_comunicativi` | `si` / `no` / `nr` |
| `materiali_livello` | `opuscolo_dedicato` / `pagina_web_divulgativa` / `modulistica_autoprotezione` / `pieghevole_template_sovracomunale` / `nessuno` |
| `materiali_tipo` | multi-valore con `\|`: `nessuno` / `opuscolo` / `brochure` / `infografica` / `video` / `pagina_web` / `app_informativa` / `lis` / `sottotitoli` / `caa` / `easy_to_read` / `braille` / `lingua_straniera` / `altro` |
| `materiali_url` / `materiali_n` / `materiali_elenco` | URL multipli con `\|` / intero / lista |
| `materiali_ambito` | `piano_generale` / `per_evento` / `per_rischio` / `non_applicabile` | `non_applicabile` quando non esistono materiali: senza questo valore si è costretti a scrivere `piano_generale` di servizio, che inquina la distribuzione |

**Mappatura deterministica livello → soglia** *(v1.12, dall'arbitraggio della doppia codifica)*. `materiali_comunicativi` era la **variabile meno affidabile della doppia codifica**: concordanza 0,750 e tutti i coefficienti intorno a 0,63, sotto la soglia di 0,70, e **tutti e tre i disaccordi** cadevano qui. La causa non era la soglia in sé ma il fatto che il rapporto fra `materiali_livello` e `materiali_comunicativi` non era mai stato scritto, pur essendo implicito negli esempi. Ora è esplicito e verificabile:

| `materiali_livello` | `materiali_comunicativi` |
|---|---|
| `opuscolo_dedicato` | **`si`** |
| `pieghevole_template_sovracomunale` | `no`, e **`si`** solo se il comune lo pubblica e lo promuove come proprio da una propria pagina (caso Gorizia, regola v1.3) |
| `pagina_web_divulgativa` | **`no`** |
| `modulistica_autoprotezione` | **`no`** |
| `nessuno` | **`nr`** |

**Invariante, controllato da `scripts/coerenza.py`:** `materiali_livello = nessuno` **se e solo se** `materiali_comunicativi = nr`. Un livello valorizzato significa che un prodotto comunale è stato trovato, e un prodotto trovato che non supera la soglia vale `no`, non `nr`.

Unica eccezione ammessa: `no` con `opuscolo_dedicato` per i **materiali orfani** (regola v1.7, caso Vicenza), dove il prodotto esiste ma per il cittadino non è raggiungibile.

**Il tutorial su come usare un servizio di emergenza è un materiale** *(regola v1.28)*. Un
video o una guida che spiega al cittadino **come iscriversi o come usare** un servizio di
protezione civile — l'allerta via SMS, un'app di allertamento, un canale di avviso — è un
prodotto comunicativo progettato per la cittadinanza e distinto dal piano: supera la soglia e
vale `si`.

*Caso d'origine:* **Cagliari**, video tutorial in LIS con sottotitoli su come iscriversi al
servizio di allerta via SMS del Comune, nel canale LIS comunale. ⚠️ **È l'unico video di quel
canale che riguardi l'emergenza**: il canale è comunicazione istituzionale in LIS su temi
generali, quindi si conta **un** materiale e non il canale.

⚠️ **Perché il caso non era coperto, e perché la regola non è ovvia.** Il §2.5 esclude dalla
soglia ciò che non dice nulla di quel territorio e ciò che è adempimento formale interno al
piano. Un tutorial non è nessuna delle due cose, ma non è nemmeno «informazione sui rischi»: è
**istruzione all'uso di uno strumento**. Senza questa riga un codificatore poteva leggerlo come
assistenza tecnica e lasciarlo fuori — ed è esattamente ciò che la rilevazione aveva fatto su
Cagliari, registrata `nr` su tutto.

**E un reperto che la regola rende dicibile:** un comune può non avere alcun opuscolo sui rischi
e avere il canale di allerta spiegato in LIS. Sono due strati comunicativi diversi, e il secondo
è quello che decide se una persona sorda riceva l'allerta.

*Casi d'origine.* **Venezia** era `si` con `pagina_web_divulgativa`, l'unica combinazione di quel tipo su 34 comuni, mentre tutti gli altri dodici `si` hanno `opuscolo_dedicato`: ri-codificata `no`. **Padova** era `nr` con un livello valorizzato: ri-codificata `no`.

**Il materiale generico di un'altra istituzione non è un prodotto del comune, quindi non vale nemmeno `no`** *(v1.12)*. La regola v1.5 esclude dalla soglia i materiali generici prodotti da altre istituzioni e solo ospitati dal comune; la v1.7 distingue `no` («prodotto trovato, sotto soglia») da `nr` («nulla trovato»). Le due regole non erano state collegate, e **due secondi codificatori su due hanno sbagliato lo stesso passaggio**, codificando `no` dove il solo artefatto trovato era di un'altra istituzione: a **Pesaro** una brochure dell'Ufficio del Commissario per le persone scomparse, a **Salerno** le norme comportamentali della Giunta regionale della Campania.

**Decisione:** un materiale generico di un'altra istituzione non misura alcuno sforzo comunicativo del comune, quindi **non è un prodotto comunale sotto soglia**: è assenza di prodotto. Si codifica `nr` con `materiali_livello = nessuno`, e l'artefatto si annota. Il criterio è quello che il §2.5 già enuncia — *se l'artefatto dice qualcosa di quel territorio o è materiale generale* — ed è lo stesso che distingue i pieghevoli FVG generati per quel comune (che contano) dal Vademecum DPC (che non conta). Allo stesso modo **la pagina di atterraggio del piano non è un prodotto** e non vale `no`: se non c'è altro, `nr` (caso d'origine Bologna, già in questa sezione).

**La soglia — la modifica più importante della v1.0.** `materiali_comunicativi = si` **solo** per prodotti progettati per la cittadinanza e **distinti** dal piano e dalla sua scheda.

Sono **esclusi**, e vanno annotati in `note`:
- **la pagina di atterraggio del piano e la sua descrizione in amministrazione trasparente, anche se lunga e divulgativa.** *Motivo:* se la scheda del piano valesse come materiale comunicativo, ogni comune con un piano pubblicato otterrebbe `si` e l'indicatore collasserebbe, distruggendo esattamente il divario che la ricerca vuole misurare. Caso d'origine: la pagina del piano stralcio idraulico di Bologna, genuinamente divulgativa, codificata `nr`;
- le sintesi testuali di registro tecnico-amministrativo sul sito istituzionale (caso Pescara);
- **i sistemi e le app di allertamento** (iscrizione, notifiche, SMS, sirene, Alert System, bollettini): non sono contenuti divulgativi derivati dal piano. `app_informativa` è riservato ad app con contenuto informativo-educativo. Milano offre ai cittadini **soltanto** il sistema di allerta, e questo la porta a `nr`;
- i materiali rivolti ai soccorritori e non alla popolazione;
- i materiali di *Io Non Rischio* non prodotti dal comune, e **più in generale i materiali generici prodotti da un'altra istituzione** (Dipartimento della Protezione Civile, ministeri, regione) che il comune si limita a ospitare o linkare: il Vademecum DPC, gli opuscoli ministeriali sul caldo, i pieghevoli nazionali sul maremoto *(regola esplicitata in v1.5; i casi d'origine sono Catania, Siracusa e Messina)*.
  **Distinzione da non confondere con la regola sui template sovracomunali:** un materiale **generico** di un'altra istituzione è escluso sempre; un materiale **generato per quel comune specifico** da un template sovracomunale (i pieghevoli per area di attesa del FVG, che contengono la mappa dell'area di quel comune) rientra nella regola v1.3 e conta se il comune lo pubblica come proprio prodotto. Il criterio è se l'artefatto dice qualcosa *di quel territorio* o è materiale generale;
- i PEE Seveso e le schede del gestore;
- **un "Allegato — Informazione alla popolazione" interno al piano**, quando è una scheda tecnica del piano e non un prodotto pubblicato a sé. *Motivo:* molti piani redatti su linee guida regionali hanno questo allegato come adempimento formale standard; contarlo farebbe esplodere `materiali_comunicativi = si` per via di un adempimento e il campo smetterebbe di misurare lo strato comunicativo mancante.

**Caso inverso, da contare:** un allegato del piano la cui **funzione dichiarata** è informare la popolazione e che ha una **propria pagina di pubblicazione** si conteggia in `materiali_*` ed è **escluso** da `piano_n_file`, per non duplicare. Annotare la scelta.

**Discriminante definitivo** *(riscritto in v1.4; la formulazione v1.1 basata sulla «pagina propria» si è rivelata inapplicabile ai casi intermedi)*. Il criterio è **editoriale, non documentale**: non conta come l'artefatto sia intitolato né se sia formalmente un elaborato del piano, ma se il comune lo abbia **confezionato e messo a disposizione come prodotto informativo per i cittadini**. Si conta quando valgono entrambe:

1. la **funzione dichiarata** è informare la popolazione (norme comportamentali, consigli di autoprotezione, schede «cosa fare se»), e
2. è **raggiungibile da un contesto rivolto ai cittadini** — una pagina propria, oppure una pagina tematica o di rischio che lo propone al pubblico.

**Non** si conta la mera comparsa nell'elenco allegati della scheda tecnica del piano, senza alcuna messa a disposizione editoriale.

Casi risolti da questa formulazione: Belluno «Norme comportamentali», con pagina propria → **sì**; Ancona, 2 flyer per cittadini e scuole allegati alla scheda ma confezionati come prodotti divulgativi → **sì**; Fermo, Manuale «Norme comportamentali» linkato dalle pagine di rischio → **sì** (la v1.1 lo escludeva solo perché priva di pagina propria: incoerente con Belluno, che è lo stesso artefatto); un «Allegato — Informazione alla popolazione» presente solo nella lista allegati → **no**.

Dichiararlo nel paper: è una scelta di codifica contestabile, e la formulazione precedente produceva esiti diversi per artefatti identici.

**Materiali generati da un template sovracomunale** *(regola v1.3)*. Alcune regioni producono materiali divulgativi per conto dei comuni: il portale del Friuli-Venezia Giulia genera decine di **pieghevoli per area di attesa** da template regionale (74 per Trieste, 54 per Pordenone, 52 per Udine, 43 per Gorizia), pubblicati come allegati alle sezioni del piano.

Sono prodotti rivolti ai cittadini, ma **non misurano uno sforzo comunicativo del comune**: misurano una politica regionale. Poiché l'indicatore deve misurare l'azione comunale, si applica il discriminante editoriale già fissato sopra:
- `materiali_comunicativi = no` con `materiali_livello = pieghevole_template_sovracomunale` quando il materiale esiste solo sul portale sovracomunale;
- `materiali_comunicativi = si` **solo se il comune lo pubblica e lo promuove come proprio prodotto ai cittadini** da una propria pagina. Caso d'origine: Gorizia li linka dalla pagina comunale del piano, Udine e Pordenone no.

Il valore di `materiali_livello` conserva comunque il fenomeno, che è interessante in sé: **la comunicazione accessibile, dove esiste, è più spesso un prodotto regionale che comunale.** Da tabulare.

**`no` e `nr` nei materiali** *(regola v1.7)*. La distinzione segue la stessa logica di R4: **`no`** quando un prodotto è stato trovato ma **non supera la soglia** (e `materiali_livello` ne registra il tipo); **`nr`** quando **non si è trovato nulla**. Senza questa distinzione si confonde «il comune produce materiali inadeguati» con «il comune non produce materiali», che sono due deficit diversi.

**Materiali orfani** *(regola v1.7)*. Un PDF divulgativo ancora raggiungibile per URL diretto, ma **non più linkato da nessuna pagina**, non supera la seconda condizione del discriminante: si codifica `no` con il `materiali_livello` appropriato, perché dal punto di vista del cittadino non esiste. Si annota. *Caso d'origine:* il vademecum 2018 di Vicenza, vivo in rete ma orfano dopo un rifacimento del sito. È il corrispettivo, sul lato materiali, di `piano_reperimento = documenti_vivi_pagina_morta`.

`materiali_livello` serve a non perdere i casi intermedi che la soglia esclude: Perugia e Pescara risultano `materiali_comunicativi = no` ma `materiali_livello = modulistica_autoprotezione` e `pagina_web_divulgativa`. Così la soglia resta severa e il gradiente resta misurabile.

**La registrazione di un evento non è un prodotto editoriale** *(v1.23)*. Un video che documenta un convegno non è un materiale comunicativo: manca la condizione editoriale già fissata sopra — un prodotto *confezionato per i cittadini*. Il discriminante è il **destinatario**, non il formato né l'accessibilità.

⚠️ *Caso d'origine, e va riportato nel paper perché tocca la cifra più delicata della ricerca:* ad **Ascoli Piceno** la registrazione del convegno del 04/12/2024 ha **interpretariato LIS** (interpreti nominati) e sottotitoli, e la D.C.C. 18/2025 la presenta come adempimento dell'obbligo di informazione alla popolazione — «la cui registrazione […] è fornita di traduzione nel Linguaggio Italiano dei Segni». Non è contata, perché il convegno era rivolto a **professionisti con crediti formativi** (CFP ingegneri e architetti), non alla cittadinanza.

**Conseguenza sulla formulazione del risultato.** La frase «un solo materiale in LIS su 109 comuni» va detta con il suo perimetro: *fra i materiali comunicativi inventariati* ce n'è uno (Trento). Esiste un **secondo artefatto in LIS** nell'universo — questa registrazione — che la soglia esclude, e che il comune stesso presenta come informazione alla popolazione. Tacerlo renderebbe il dato più forte di quanto sia; dichiararlo lo rende verificabile. I casi sono due su 109, non uno, e il confine fra loro è questa regola.

#### ⚠️ v1.26 — la variabile ha fallito due volte, e la v1.12 aveva corretto lo strato sbagliato

*Arbitraggio del 20/10/2026, dalla doppia codifica cieca sui comuni non nominati.*

`materiali_comunicativi` era **la variabile meno affidabile** della tornata interim —
concordanza 0,750, coefficienti intorno a 0,63 — e la v1.12 rispose scrivendo la mappatura
deterministica `materiali_livello → materiali_comunicativi`. **Nella tornata cieca è andata
peggio: concordanza 0,667, AC1 0,533, Brennan-Prediger 0,500, e quattro disaccordi su
cinque cadono di nuovo qui.**

⚠️ **E i quattro disaccordi vanno in tutte e quattro le direzioni** — `nr`/`si`, `si`/`no`,
`no`/`si`, `nr`/`no`. Non c'è un codificatore più severo dell'altro: **è la regola che non
decide**. La mappatura della v1.12 funziona — nessun disaccordo cade sul passaggio
livello → soglia — ma agiva un gradino sopra il punto in cui i codificatori si dividono:
non *quale soglia applicare a un prodotto*, ma **che cosa sia un prodotto del comune**.

Le tre decisioni che seguono stanno tutte su quel gradino.

##### (a) Ospitare o riconfezionare: decide il colophon, non l'originalità del testo

Un secondo codificatore ha incontrato **i due lati dello stesso caso nello stesso lotto**:
un comune che pubblica il vademecum nazionale del Dipartimento della Protezione Civile — con
il colophon di quello — e un altro che ne ha preso **gli stessi testi** per farne una
brochure propria, con copertina, prefazioni del Sindaco e dell'Assessore e distribuzione
locale. Stesso contenuto, codici opposti, ed entrambe le letture difendibili con il testo
della v1.25.

⚠️ **Correzione del 23/10/2026, da dichiarare.** Nella prima stesura di questa regola i due
lati erano attribuiti per nome a due comuni, prendendoli dal referto del codificatore
**senza verificarli sui file che abbiamo in casa**. Verificati: i materiali del primo comune
in `materiali/` portano la dicitura «Pubblicazione realizzata da [Servizio comunale] del
Comune di …», cioè sono **prodotti comunali con colophon esplicito**, non il vademecum
nazionale — il codificatore cieco aveva evidentemente trovato un artefatto diverso, su una
pagina che la prima codifica non aveva usato. **La regola resta valida e l'esempio no**, e
l'errore è lo stesso della v1.25 su Trieste: *una citazione presa da un resoconto invece che
dalla fonte*. I nomi restano in `log/arbitraggio.md`, dove si può verificare chi ha visto
che cosa.

**Decisione: conta la responsabilità editoriale assunta, non l'originalità del testo.** La
ricerca misura lo *sforzo comunicativo del comune*, e stampare e distribuire alla propria
popolazione un prodotto che porta la propria identità **è** uno sforzo comunicativo, anche
quando i testi vengono da altri. Ospitare il PDF di un'altra istituzione non lo è.

**Test operativo — il colophon.** Si guarda chi l'artefatto dichiara come editore:
- porta l'identità del comune (copertina, logo, prefazione di un organo comunale, nota di
  stampa) → **è un prodotto comunale**, e vale la mappatura del livello;
- porta il colophon di un'altra istituzione ed è solo scaricabile da una pagina comunale →
  **ospitato**, `nr` con `materiali_livello = nessuno`.

È lo stesso criterio che già distingue i pieghevoli regionali generati per quel comune (che
contano) dal vademecum nazionale (che non conta), reso verificabile su un attributo che si
legge invece che su un giudizio di originalità.

##### (b) Un prodotto esiste ma non è messo a disposizione: è `no`, non si scarta

Due casi dello stesso tipo: il quaderno didattico di **Brescia**, con esercizi e contenuti sul
proprio territorio, dichiarato *componente del piano* e presente solo nell'elenco allegati; e
le «Norme comportamentali» di **Rimini**, anch'esse solo nell'elenco allegati della scheda del
piano. Il §2.5 escludeva l'elenco allegati del piano, e il risultato era che un prodotto
divulgativo vero spariva del tutto.

**Decisione: è esattamente il caso che l'eccezione dei materiali orfani (v1.7) era nata per
coprire, e l'eccezione si estende.** Un prodotto divulgativo rintracciabile **solo**
nell'elenco allegati di un documento tecnico vale **`no` con il livello valorizzato**: il
prodotto esiste — e questo è un dato sul comune — ma **non è offerto alla popolazione**, e
questo è il dato che la soglia misura. Non vale `nr`, perché `nr` significa «nulla trovato»,
ed è falso; non vale `si`, perché nessun cittadino lo incontra.

⚠️ **La conseguenza sul comune del caso (b) va decisa sui file, non sul referto**, dopo la
correzione qui sopra: la regola dice che il prodotto esiste e non è offerto, ma quale dei due
artefatti il comune renda disponibile va verificato sull'artefatto. Verbale in
`log/arbitraggio.md`.

##### (c) Quando l'autore non è accertabile, non si afferma un prodotto comunale

A **Chieti** un vademecum era offerto dalla pagina comunale di protezione civile accanto a
prodotti sicuramente comunali, ma **il PDF non è apribile** — il `robots.txt` del comune
esclude `Disallow: /*.pdf` — quindi il colophon non si legge e il test (a) non si esercita.

**Decisione: `nr`, per R9.** Fra `no` («prodotto comunale trovato, sotto soglia») e `nr`
(«nessun prodotto comunale accertato») il codice più basso è `nr`, e la regola conservativa
impone il più basso quando il dubbio non è risolvibile. L'artefatto si annota, e
`ostacoli_tecnici` registra perché non è stato possibile accertarlo.
⚠️ **Da non confondere con (b):** là il prodotto è accertato e non è offerto; qui non è
accertato che sia un prodotto. Sono due assenze diverse e vanno codificate diversamente.

##### (d) `materiali_n` quando il prodotto è un insieme di pagine

Si contano **gli artefatti che il comune presenta come prodotti distinti**, non i contenitori.
Una pagina-indice che raccoglie schede e non ha contenuto proprio **non si conta**: a Rimini
le schede «Cosa fare in caso di…» sono 13, non 14.

##### ⚠️ v1.27 — il colophon scende a criterio dirimente, il territorio sale a test primario

*Correzione della v1.26 dopo averla provata sul corpus, 23/10/2026. La regola (a) chiedeva
una prova che i documenti quasi mai contengono.*

**Il colophon esiste su 6 file su 142.** Un test primario che decide il 4% dei casi non è un
test primario: applicato come la v1.26 lo scriveva, lascerebbe indecisi i nove decimi del
corpus. Il criterio che decide davvero il §2.5 **ce l'aveva già** — *«se l'artefatto dice
qualcosa di quel territorio o è materiale generale»* — e decide 37 record su 57.

**L'ordine corretto è questo:**

1. **Test primario — specificità territoriale.** L'artefatto dice qualcosa di *quel*
   territorio — nomina il comune, le sue aree, i suoi rischi caratteristici — oppure è
   materiale valido ovunque. ⚠️ **Il nome del comune va cercato nelle varianti con cui il
   comune nomina se stesso**: i documenti dicono «Reggio Emilia» dove l'anagrafe dice
   «Reggio nell'Emilia», e «Comune dell'Aquila» dove dice «L'Aquila».
2. **Criterio dirimente — il colophon**, dove c'è: una dichiarazione di edizione
   («Pubblicazione realizzata da…», «a cura di…», «©») prevale, in entrambe le direzioni.
   ⚠️ Vale come dichiarazione del comune anche la formula senza nome proprio — «realizzata
   dall'**Amministrazione Comunale**» — quando l'artefatto è pubblicato dal comune stesso.

⚠️ **E il colophon non è dirimente quando contraddice il contenuto.** I pieghevoli delle aree
di attesa di quattro capoluoghi del Friuli portano «Copyright 2017 - Regione Autonoma Friuli
Venezia Giulia» **e nominano il proprio comune in tutti i file**: sono template regionali
compilati con i dati di quel comune, cioè esattamente ciò che la **v1.3** riconosce come
prodotto che conta. Il valore da usare è `pieghevole_template_sovracomunale`, che esiste
proprio per questo. **Un copyright sovracomunale su un contenuto comunale non declassa il
prodotto**: declassarlo sarebbe stato contraddire una regola di questo stesso codebook.

##### L'eccezione «`no` con `opuscolo_dedicato`» si estende al materiale generico

Il §2.5 già ammette `no` con `opuscolo_dedicato` per i **materiali orfani** — il prodotto
esiste ma il cittadino non lo raggiunge. La stessa forma copre ora un secondo caso:

> **Un opuscolo prodotto o pubblicato dal comune il cui contenuto è generico e non riferito a
> quel territorio vale `no`, con il livello valorizzato.**

Non vale `si`, perché non misura uno sforzo comunicativo *su quel territorio*; non vale `nr`,
perché un prodotto c'è e la sua pubblicazione è un fatto. *Caso d'origine:* un capoluogo con
sei schede «Norme di comportamento in caso di…» che parlano al lettore di «**il tuo Comune**»
e lo rimandano a «consultare il Piano di Protezione Civile Comunale» — cioè sono scritte per
un lettore qualunque, in un comune qualunque. ⚠️ La selezione dei rischi è però aderente al
territorio (valanghe, frane, incendio boschivo in un capoluogo alpino): è un indizio di cura
locale, e per questo il codice è `no` e non `nr`.

##### Quando l'artefatto non è il materiale ma il suo resoconto

Se l'unica evidenza è un **articolo di stampa** che descrive una campagna comunale, il
prodotto esiste e la fonte lo attesta, ma **noi non abbiamo l'artefatto**: il codice può
restare, e i campi di accessibilità del materiale — `lis`, `caa`, `easy_to_read`, `braille`,
`sottotitoli` — restano **non accertati**, mai valorizzati a zero. Un campo vuoto perché non
abbiamo guardato non è un campo che dice «assente», ed è R11 applicato ai materiali.

##### Che cosa resta non valutabile, e si dichiara

Per i comuni i cui materiali **non sono su disco** — pagine HTML non archiviate, host che ci
escludono — il test non è esercitabile affatto. Si lascia il codice come è, si annota, e **si
dichiara nei risultati**: sono i casi in cui la nostra misura sui materiali non ha un
fondamento documentale, ed è un limite del censimento, non un dato sul comune.

##### ⚠️ Questa è una RI-CODIFICA, non un chiarimento

Le decisioni (a), (b) e (c) cambiano l'esito su artefatti che in 109 comuni sono stati
valutati con una regola che non li discriminava. **`materiali_comunicativi`,
`materiali_livello`, `materiali_tipo` e `materiali_n` vanno rivisti su tutti e 109**, e la
revisione si fa in gran parte sull'evidenza già nei record — `materiali_elenco` conserva
titoli e URL — senza tornare sul web se non dove il colophon non è stato registrato.

⚠️ **E una cosa va detta sul nostro processo, non solo sulla regola.** Questa variabile ha
fallito la verifica **due volte di seguito**. La prima risposta è stata una mappatura
deterministica che ha eliminato i disaccordi su *un* passaggio e lasciato intatti quelli sul
passaggio precedente, e nessuno se n'è accorto perché la mappatura **sembrava** la correzione
giusta: era verificabile, era esplicita, chiudeva i tre disaccordi osservati. Solo una seconda
misura, su un campione diverso e davvero cieco, ha mostrato che il problema stava altrove.
**Una correzione che chiude i disaccordi osservati non è per ciò stesso la correzione del
difetto che li ha prodotti.**

### 2.6 Altri requisiti delle Indicazioni operative 2025

| Campo | Valori | Regola |
|---|---|---|
| `coordinamento_locale` | `si` / `parziale` / `no` / `nr` | `si` solo se la struttura istituita dal Sindaco comprende **tutte** le componenti previste: servizi sanitari e sociali, terzo settore, associazioni di rappresentanza. `parziale` con obbligo di specificare quali. *Attesa:* `parziale` è il caso modale e il `si` puro quasi inesistente. Bologna ha una convenzione bilaterale con l'Azienda USL — sanitario sì, terzo settore e associazioni no → `parziale`. |
| `coordinamento_componenti` | multi-valore | `sanitario_sociale` / `terzo_settore` / `associazioni_rappresentanza` / `non_applicabile` (quando `coordinamento_locale` è `no` o `nr`) |
| `censimento_persone` | `si` / `no` / `nr` | banca dati o auto-mappatura volontaria delle persone con specifiche necessità |
| `censimento_tipo` | `banca_dati` / `auto_mappatura` / `misto` / `segnalazione_mono_rischio` / `acquisto_deliberato` / **`nessuno`** *(v1.12)* | **`nessuno` è obbligatorio quando non si è trovato nulla.** Mancava il valore per il caso vuoto, come per i cinque enum sanati dalla v1.1: tre codificatori su cinque l'hanno segnalato, e a Catanzaro la mancanza ha spinto a riempire il campo sulla sola base del titolo di una pagina, senza aprirla |

**Una struttura mono-rischio o stagionale non è la struttura di coordinamento delle Indicazioni** *(v1.12)*. `coordinamento_locale` misura la struttura multi-attore che il Sindaco istituisce **per la pianificazione** a favore delle persone con specifiche necessità. Un dispositivo attivato per **un solo rischio** e per una **stagione** non lo è, anche quando la sua composizione somigli a quella richiesta.

*Caso d'origine:* Palermo, dove il secondo codificatore ha assegnato `parziale` sulla base del piano ondate di calore (D.S. 44 del 31/05/2025, con ASP, Area Politiche Socio Sanitarie e Terzo Settore, senza associazioni di rappresentanza) — segnalando però il dubbio. **Decisione: `nr`**, con l'occorrenza annotata. È la stessa logica che il §2.6 applica già al censimento mono-rischio, e resta `nr` e non `no` perché l'esistenza di un dispositivo stagionale non attesta l'assenza della struttura (R4).

**Distinzione da Bologna, che resta `parziale`:** la convenzione con l'Azienda USL non è legata a un singolo rischio né a una stagione, ed è un assetto stabile sulla gestione dei dati in emergenza. Il discriminante è **mono-rischio e stagionale**, non la completezza delle componenti, che è ciò che separa `si` da `parziale`. Senza questa regola il `parziale` diventerebbe il valore modale per via dei piani caldo, che quasi ogni comune ha, e la variabile smetterebbe di misurare la pianificazione inclusiva.

**`censimento_persone` non si valorizza da una previsione interna al piano** *(v1.12)*. Due secondi codificatori hanno affrontato lo stesso caso e deciso in modo opposto, ed è l'incoerenza più istruttiva della doppia codifica:

- a **Venezia** il codificatore ha assegnato `si` + `banca_dati` sulla previsione del piano per cui «il Direttore dell'Area Coesione Sociale […] tiene aggiornati […] gli elenchi delle persone vulnerabili», al presente indicativo;
- a **Palermo** il codificatore si è **rifiutato** di codificare la dichiarazione del piano 2016 secondo cui «il Settore Attività Sociali fornirà semestralmente copia della banca dati sui portatori di handicap di cui dispone», citando R1 e annotandola come lead per la Fase 2.

**Ha ragione il secondo.** Una previsione contenuta in un capitolo di procedure del piano è **contenuto del piano**, che R1 assegna alla Fase 2, e non attesta che il sistema sia **operativo**, che è ciò che il §2.6 richiede dalla v1.4. Il precedente Treviso non si applica: là il Sindaco **dichiarava realizzata** una piattaforma e il suo uso per il piano, cioè una fonte esterna al piano su un fatto compiuto.

**Decisione:** `censimento_persone = si` richiede una fonte che attesti il sistema **in funzione** — atto, dichiarazione dell'amministrazione, piattaforma raggiungibile. Una previsione del piano si annota come lead di Fase 2 e lascia `nr`. Su Venezia prevale quindi la prima codifica, che era già `nr`: nessuna ri-codifica.

**`censimento_persone = si` richiede che il sistema sia operativo** *(v1.4)*. Una delibera che **approva l'acquisto** di una piattaforma di censimento è un impegno, non un censimento: si codifica `censimento_persone = nr`, `censimento_tipo = acquisto_deliberato` e `impegno_inclusivo = si` con `impegno_tipo = atto_indirizzo`. *Caso d'origine:* Macerata, delibera di Giunta del 2026 per l'acquisto di una piattaforma di censimento dei fragili, con piano del 2021.

**Incluso** *(v1.7)*: una **mappatura a livello di nucleo familiare** che registri fra i propri attributi la presenza di persone con disabilità, quando il comune la dichiara **realizzata e utilizzata per il piano**, vale `censimento_persone = si` con `censimento_tipo = banca_dati`, anche se non è un elenco nominativo di persone. Il requisito del §2.6 è che il sistema sia operativo, non che sia anagrafico. *Caso d'origine:* Treviso, «piattaforma informatica di mappatura dei nuclei familiari (numero di componenti, presenza di persone con disabilità, tipologia di edifici)», costruita su archivi comunali esistenti e dichiarata dal Sindaco come parte dell'aggiornamento del piano.

**Escluso:** un campo «difficoltà motoria / visiva / uditiva grave» dentro il **modulo di iscrizione a un servizio di allertamento** non è un censimento né un'auto-mappatura: i sistemi di allertamento sono fuori dal perimetro (§2.5) e la raccolta è incidentale. *Caso d'origine:* Fermo. Si annota.

**Esclusioni per `censimento_persone`:** i meccanismi legati a un **singolo rischio** (piani caldo/freddo, telefonia sociale estiva) e i servizi sociali ordinari non valgono `si`. Si annotano con `censimento_tipo = segnalazione_mono_rischio`, categoria **non valorizzante**. *Caso d'origine:* il Piano ondate di calore di Perugia manda volontari al domicilio di chi segnala disagi — presa in carico reale, ma mono-rischio e su auto-segnalazione reattiva, non una banca dati né un'auto-mappatura. *(v1.3)* In questi casi `censimento_persone` è **`nr`, non `no`**: l'esistenza di un meccanismo mono-rischio non è una fonte che attesti l'assenza di un censimento vero, e R4 resta valida. Altro caso: il Piano di Emergenza Caldo di Pordenone, gestito dalle Politiche sociali con l'azienda sanitaria, la Croce Rossa e associazioni di volontariato.

### 2.7 Metadati di qualità

| Campo | Valori |
|---|---|
| `confidenza` | `alta` / `media` / `bassa` — `bassa` comporta **invio automatico allo Stadio 3** |
| `ostacoli_tecnici` | multi-valore: `nessuno` / `http_5xx` / `tls_invalido` / `sito_in_migrazione` / `robots_blocco` / `pdf_non_estraibile` / `spa_javascript` / `spa_javascript_risolto` / `waf_403` / `captcha` / **`origine_non_risponde`** / **`contenuto_rimosso`** / **`busta_firma_digitale`** *(v1.12)* / **`richiede_autenticazione`** *(v1.19)* — `nessuno` è obbligatorio quando non ci sono ostacoli e **non** attiva il ritentativo. *(v1.7)* `spa_javascript_risolto` registra l'ostacolo **superato** con successo tramite la ricetta di piattaforma: resta un dato sulla reperibilità per il cittadino, ma non attiva il ritentativo, perché i dati sono completi |
| `data_accesso` · `note` · `coder` · `query_log` | |

**`richiede_autenticazione` è un ostacolo del comune, e dei più gravi** *(v1.19)*. Un documento del piano **pubblicato ma dietro login** non è raggiungibile dal cittadino, pur risultando «online» a chi guarda l'elenco degli allegati. *Caso d'origine:* **Vibo Valentia**, la cui Relazione generale reindirizza al login e la cui API risponde 401, mentre le 39 tavole sono scaricabili. Non si tenta l'autenticazione — non si aggirano controlli di accesso (§6) — e **non** si usa `contenuto_rimosso`, che significa un'altra cosa: il contenuto c'è, è l'accesso a essere riservato.

**`ostacoli_tecnici` è una variabile sostanziale, non un campo di servizio.** `nr` accomuna "il comune non pubblica" e "il comune pubblica ma il server è giù oggi", che per la tesi del paper sono cose diverse. La sua presenza **forza il passaggio allo Stadio 3 con ritentativo a distanza di giorni**. Casi del pilota: portale di Roma in manutenzione (503 su tutto il dominio, ancora il 08/10); Catanzaro con TLS rotto sul dominio legacy, un 522 persistente sul sito tematico e pagine che dichiarano «questo è un sito demo»; Milano che risponde 403 agli automatismi ma si apre nel browser.

---

## 3. Scala del coinvolgimento

| Codice | Etichetta | Criterio |
|---|---|---|
| **0** | Nessuna evidenza | nessuna fonte pubblica documenta un coinvolgimento |
| **1** | Menzione generica | si afferma un coinvolgimento **riferibile alla disabilità, alla fragilità o alle associazioni di rappresentanza**, senza identificare soggetti, atti o momenti |
| **2** | Coinvolgimento documentato | almeno uno tra: organizzazione nominata, tavolo o consulta convocata sul piano, consultazione pubblica, incontro con verbale o data |
| **3** | Coinvolgimento strutturato | partecipazione continuativa o co-progettuale: organismo permanente, co-redazione di sezioni, partecipazione di persone con disabilità a esercitazioni, piani individuali co-progettati |

⚠️ **«Documentato» vuol dire due cose diverse, e vanno tenute separate** *(v1.24)*. Il nostro stesso vocabolario usa la parola su **due assi indipendenti**, e la confusione è emersa leggendo i risultati, non codificando:

| | che cosa misura | dove vive |
|---|---|---|
| **«coinvolgimento documentato»** = il **codice 2** | *che cosa è successo*: c'è un appiglio verificabile — un'organizzazione nominata, una data, un atto. Si contrappone al codice 1, che è un'affermazione generica non verificabile | `coinvolgimento_disabili` |
| **«zero documentato»** | *quanto è solida la misura quando il risultato è zero*: l'atto è stato letto, **elenca** i soggetti, e le associazioni non ci sono. Si contrappone allo zero *osservato*, dove nessuna fonte sul processo è stata letta | `coinvolgimento_evidenza_forza` |

I due assi sono **ortogonali**: un comune può avere uno «zero documentato» — anzi sono i casi migliori del dataset, gli unici in cui l'assenza è un fatto accertato sul comune e non un buco nei nostri dati. Nel paper le due espressioni non vanno mai usate nella stessa frase senza qualificarle: la prima risponde a *che cosa ha fatto il comune*, la seconda a *quanto possiamo fidarci di uno zero*.

**Il codice 1 richiede un riferimento alla disabilità** *(precisazione nuova e necessaria)*. Una formula generica su «stakeholder», «portatori di interesse», «realtà associative del territorio» o «cittadinanza» vale **0**. *Motivo:* per Milano l'agenzia in-house dichiara «coinvolgimento degli stakeholder e messa a sistema dei saperi e degli strumenti già attivi», che letteralmente soddisfaceva il criterio del codice 1 pur non nominando disabilità, fragilità né associazioni. Quella formula è boilerplate diffusissimo: senza questa precisazione i codificatori diventerebbero incoerenti su decine di comuni.

**Il convegno: relatore o pubblico** *(v1.13)*. Un evento pubblico sul piano può essere due cose opposte, e la scala le distingue:

- l'associazione è **pubblico** di un incontro in cui il piano, già fatto, viene illustrato → **0**. È la riga del §4 «il piano verrà illustrato alla popolazione in alcuni incontri»: informazione a valle, non partecipazione a monte;
- l'associazione ha un **ruolo di parola** — relazione, sessione dedicata, contributo verbalizzato — in un evento che il comune organizza **dentro il processo di pianificazione** e **prima** dell'approvazione → **2**. Il coinvolgimento è documentato: soggetti nominati, data, oggetto il piano;
- l'associazione siede in un **organismo permanente** o **co-redige** → **3**.

*Caso d'origine:* **Genova**, convegno del 28/03/2026 promosso dalla Direzione Protezione Civile del Comune, con una sessione sul punto di vista del Terzo Settore e relazioni di **ENS, UICI, AISM e ANGSA**, dichiarato dal comune «nell'ambito di un più ampio progetto di adeguamento della pianificazione di Protezione Civile comunale»; il piano è approvato sei mesi dopo, il 29/09/2026.

⚠️ **Obbligo di registrare il divario.** Quando il coinvolgimento poggia su un evento, va annotato **se le associazioni fossero anche nel tavolo tecnico** che ha redatto le procedure. A Genova non c'erano: il tavolo interistituzionale di agosto 2026 comprende Comune, Vigili del fuoco, ASL e 118, e la delibera di approvazione **non nomina alcuna associazione**. Lo scarto fra *sentite in convegno* e *assenti dal tavolo che scrive* è esattamente l'oggetto della ricerca, e un codice 2 che lo nascondesse sarebbe inutile.

**Il momento conta, e l'iniziativa va registrata** *(v1.13)*. Due precisazioni che la raccolta ha reso necessarie, e che riguardano *quando* e *su richiesta di chi* avviene il coinvolgimento.

**(a) Il coinvolgimento deve precedere la versione del piano codificata in `piano_anno`.** La Fase 1 misura chi ha partecipato alla **redazione** (R1), quindi un incontro successivo al piano vigente non vale, mentre un incontro anteriore alla revisione codificata vale. *Casi d'origine:* a **Trieste** un incontro con le circoscrizioni oltre un anno **dopo** l'approvazione → `nessuna`; a **Grosseto** l'incontro della consulta è del 23/12/2019, un mese dopo il piano del 2019 ma **prima** della revisione del 2021 che è il `piano_anno` codificato → vale.

**(b) Chi ha preso l'iniziativa non cambia il codice, ma si annota sempre.** La scala misura se il coinvolgimento c'è stato, non chi l'ha chiesto. Ma la differenza fra una consulta **convocata dal comune** e una consulta che **ha chiesto e ottenuto** di essere sentita separa un processo inclusivo da una rivendicazione andata a buon fine, ed è una distinzione sostanziale per il paper: va in `note` e, quando la fonte lo consente, in `coinvolgimento_evidenza`. *Caso d'origine:* a Grosseto la stampa riporta che la consulta «ha incontrato, **come richiesto**, l'assessore […] e altri funzionari».

**(c) L'istruttoria dell'atto non è l'unica prova ammessa, ed è un'altra variabile.** Un coinvolgimento documentato da una fonte esterna vale anche se l'atto di approvazione **non lo registra**: pretendere il contrario farebbe dipendere la misura dalle pratiche di documentazione del comune, che sono una cosa diversa e sono già misurate da `coinvolgimento_evidenza_forza`. Caso d'origine: Grosseto, dove la D.C.C. 98/2021 è stata letta, elenca i soggetti dell'istruttoria **senza** associazioni di rappresentanza, e tuttavia la stampa documenta l'incontro della consulta. Le due cose convivono: `coinvolgimento_fonte_tipo = stampa` (fonte del codice) e `coinvolgimento_evidenza_forza = atto` (solidità della fonte sul processo), esattamente la separazione introdotta dalla v1.10.

**Le esercitazioni: partecipare o esserne oggetto** *(regola v1.2)*. Il codice 3 elenca la «partecipazione delle persone con disabilità a esercitazioni». Va distinto il caso in cui le persone con disabilità **partecipano alla progettazione o alla conduzione** dell'esercitazione (codice **3**) da quello in cui sono **oggetto di un'evacuazione simulata** — una scuola, un centro diurno, un servizio socioeducativo vengono evacuati e le persone figurano come assistite (codice **2** al massimo, e solo se il coinvolgimento dell'ente o dell'associazione è documentato). È la stessa distinzione fra modello assistenziale e modello partecipativo che attraversa tutta la ricerca, e applicarla alle esercitazioni è coerente con R9.
*Caso d'origine:* l'esercitazione nazionale di Cernobbio (CO) del 7 ottobre 2025, «Verso una pianificazione di protezione civile inclusiva», con evacuazione simulata di una scuola e di un servizio socioeducativo. **Codificata 2 in attesa di evidenza** sul ruolo delle persone con disabilità nella progettazione; sale a 3 se tale evidenza emerge. È un comune non capoluogo, quindi caso di contrasto fuori campione.

**L'organismo permanente: permanente dove?** *(regola v1.22, R13)*. Il criterio del codice 3 dice «organismo permanente». Letto alla lettera, basterebbe che un comune abbia una consulta sulla disabilità — e molti ce l'hanno, è un istituto ordinario dei regolamenti comunali — e che quella consulta abbia collaborato **una volta** a qualcosa che riguarda il piano, per portare il comune al massimo della scala. Così la distinzione fra 2 e 3 si dissolve: il 3 misurerebbe l'**esistenza di un organismo**, cioè un fatto sull'organizzazione dei servizi sociali, e non la **continuità della partecipazione**, che è l'oggetto della ricerca.

**Decisione.** La permanenza richiesta dal codice 3 è permanenza **nella pianificazione**, non nell'organigramma comunale. Un organismo stabile che esiste per altri fini e collabora a **un'attività** del piano vale **2**: la continuità è dell'organismo, non della partecipazione. Il 3 richiede che la partecipazione continuativa riguardi il piano — l'organismo fa parte della struttura che lo redige, o co-redige una sezione, o è interlocutore stabile della pianificazione di protezione civile.

**Test operativo**, nell'ordine: (a) l'organismo è nominato nel **resoconto che il piano fa della propria redazione** (prefazione, capitolo metodologico, elenco dei redattori)? (b) compare in `coordinamento_locale`, cioè nella struttura che il Sindaco istituisce per la pianificazione? (c) l'atto di approvazione lo elenca fra i soggetti dell'istruttoria? Nessuna delle tre → **2**, e il divario si registra come impone l'obbligo qui sopra.

*Caso d'origine:* **Trento**, codice 2 confermato in arbitrato, ed è il caso più favorevole al 3 di tutti i 109. Il **Tavolo Città di Trento «Graziella Anesi» per l'inclusione delle persone con disabilità** è un organismo permanente in senso pieno — protocollo approvato con G.C. 13 del 22/01/2024, una quindicina di cooperative e associazioni aderenti — e la Scheda ORG 9 del piano (p. 48) lo nomina fra i realizzatori di un'attività del piano: «La mappatura viene realizzata grazie alla collaborazione del Servizio Welfare e coesione sociale, del tavolo Graziella Anesi e delle associazioni e cooperative sociali aderenti». Tutte e tre le verifiche del test danno però esito negativo: la **Prefazione al Piano**, che è il resoconto che il piano fa di chi lo ha scritto, elenca uffici comunali, PAT, APSS, gestori e volontariato di protezione civile e **non nomina il Tavolo**; `coordinamento_locale = nr`, e nelle funzioni di supporto non siedono associazioni di rappresentanza; l'atto di approvazione della revisione 2025 non è reperibile. Il contributo documentato del Tavolo è di **aver veicolato un modulo online** compilato volontariamente dalle persone che rappresenta — essere la fonte di un dato che l'amministrazione ha progettato, che per R9 sta più vicino all'essere oggetto del censimento che al co-progettare una sezione.

⚠️ **Il doppio conteggio dei materiali.** A Trento la prova di co-progettazione più forte del dataset riguarda i **materiali**: la Scheda INFO 1 dichiara «progettazione e realizzazione con ENS di brevi filmati sul piano» e gli 8 video in LIS del 19/11/2025 sono fatti «in collaborazione con l'Ente nazionale sordi e il Tavolo Graziella Anesi». Non alza il codice, e per una ragione di disegno: quei video sono già misurati — e sono l'**unico** `lis` dei 109 — da `materiali_tipo` e `materiali_livello`. Farli pesare anche sulla scala del coinvolgimento conterebbe due volte lo stesso fatto e renderebbe Trento incomparabile con gli altri 108, dove i materiali non hanno mai mosso il codice. La Fase 1 misura la partecipazione alla **redazione** (R1); la co-progettazione dei prodotti informativi è un reperto per la Fase 2, e là va ripreso.

**Lo zero documentato dalla delibera** *(regola v1.9, la più importante per la tenuta del dato)*. Il codice 0 confondeva due cose molto diverse: **l'assenza osservata** («non abbiamo trovato prove») e **l'assenza documentata** («la fonte elenca i soggetti coinvolti e le associazioni non ci sono»). Solo la seconda regge a una revisione.

Quando `delibera_stato = letta` e `soggetti_consultati` è compilato **senza** associazioni di rappresentanza né persone con disabilità, lo zero è **documentato**: `coinvolgimento_evidenza_forza = atto`, e `coinvolgimento_evidenza` riporta la citazione dell'istruttoria. È questo che trasforma la misura da «non osservato» a «constatato».

Quando la delibera non è reperibile o non è estraibile, lo zero resta **osservato** e va dichiarato come tale: è un limite della rilevazione, non un fatto sul comune.

**Lo zero documentato (altre fonti).** Quando una fonte attesta **positivamente** che la redazione è stata un processo interno all'amministrazione, il codice resta 0 ma `coinvolgimento_evidenza` va compilato. Non è più "non abbiamo trovato prove": è "il coinvolgimento non c'è stato, e la fonte lo dice". In una ricerca che misura un deficit la differenza è sostanziale. *Caso:* il piano di Roma è «frutto di un processo continuo di condivisione tra il Dipartimento Protezione Civile e le altre strutture dell'Amministrazione Capitolina», con gli Enti del Terzo Settore presenti solo come soggetti operativi in emergenza.

---

## 4. Lista nera dei falsi positivi

Tutti incontrati nel pilota. **Nessuno di questi vale come coinvolgimento o come coordinamento.**

| Trappola | Perché non vale |
|---|---|
| «Consulta comunale delle associazioni di volontariato di protezione civile» | è il volontariato di protezione civile, non la rappresentanza della disabilità |
| Funzione di supporto «Assistenza alla popolazione» del COC | è una funzione operativa interna |
| «Direzione e coordinamento operativo delle risorse comunali» dell'ufficio PC | non è la struttura multi-attore delle Indicazioni 2025 |
| Protocollo d'intesa con un singolo organismo di soccorso (es. CISOM) | non è la struttura di coordinamento |
| Consulta comunale per la disabilità **esistente** | serve evidenza che si sia occupata **del piano di emergenza** |
| Enti del Terzo Settore come soggetti **operativi in emergenza** (catering, senza dimora) | non sono partecipanti alla stesura |
| Avviso di co-progettazione per servizi a persone con disabilità **non legato al piano** | è affidamento di servizi. *Caso:* l'avviso di Roma riguardava l'accoglienza di pellegrini con disabilità per il Giubileo 2025 |
| «Il piano verrà illustrato alla popolazione in alcuni incontri» | è informazione a valle, non partecipazione a monte; non vale nemmeno 1 |
| «Gruppo di lavoro inclusivo» composto da **professionisti incaricati** | *(v1.2)* non è rappresentanza: sono tecnici affidatari. **Caso d'origine: Ascoli Piceno**, che a una lettura rapida sembra un caso positivo ed è invece codice 0. Falso positivo particolarmente insidioso, perché il lessico è quello giusto |
| Dichiarazione di intenti al **futuro** ripresa da una fonte secondaria senza riscontro primario | *(v1.5)* «si costituirà un gruppo di lavoro», «si affiancherà alla Funzione F9»: è un'intenzione, non un processo. Vale al più `impegno_inclusivo`. **Caso d'origine: Messina**, la cui evidenza apparente risaliva al 2018 e al futuro |
| **Consultazione pubblica generica** sul piano (incontri aperti, osservazioni via PEC) senza riferimento alla disabilità | *(v1.6)* è partecipazione civica indifferenziata, non coinvolgimento della rappresentanza. Caso d'origine: Venezia, due incontri pubblici nel novembre 2025 con raccolta di osservazioni |
| Consulta comunale per la disabilità **istituita ma non insediata** | *(v1.5)* caso d'origine: Siracusa, consulta istituita il 28/10/2025 e non ancora insediata a maggio 2026 |
| Persone con disabilità **evacuate come soggetti** di un'esercitazione simulata | *(v1.2)* essere oggetto di una simulazione non è partecipare: v. la regola sulle esercitazioni al §3 |
| **Organizzazioni di volontariato di protezione civile** come co-redattrici del piano | *(v1.23)* sono componenti del sistema di protezione civile, non rappresentanza delle persone con disabilità: il loro coinvolgimento, anche forte, non muove la scala. **Caso d'origine: Caltanissetta**, dove tre ODV figurano come «**co-redattori**» della Parte D del piano (procedure operative del volontariato) — ed è il coinvolgimento associativo più profondo di tutti i 109, codice **0**. Il reperto non va perduto, perché dimostra che il sistema sa co-redigere con le associazioni quando le considera competenti |
| **Disability Manager** o referente interno sulla disabilità nominato nell'istruttoria | *(v1.22)* è l'amministrazione che parla a sé stessa: il codice 1 richiede un'affermazione di coinvolgimento di soggetti **esterni**. Non vale nemmeno 1. **Il caso è ricorrente e la regola era implicita:** compare in quattro comuni — **Torino** (l'unico atto del dataset che nomina la disabilità nell'istruttoria, «strategie per la disabilità sviluppate in accordo con il Disability Manager»), **Alessandria**, **Treviso** (Disability Manager e tavolo comunale per la disabilità, nessuna evidenza che si siano occupati del piano) e **Cosenza** (atto di indirizzo su «energy manager e disability manager», estraneo al piano) — e **tutti e quattro i codificatori, indipendentemente e senza che la regola fosse scritta, hanno assegnato 0**. È il motivo per cui la regola viene scritta ora: non per decidere un caso, ma per fissare una convergenza già avvenuta |

---

#### v1.26 — le altre decisioni dell'arbitraggio del 20/10/2026

*Dalla doppia codifica cieca. I tre secondi codificatori hanno segnalato 27 punti in cui il
codebook non decide: sei riguardavano i materiali e sono al §2.5, le restanti sono qui. Dove
non è detto altro, sono **chiarimenti additivi** e non impongono ri-codifica.*

##### Coinvolgimento

**Il codice 1 non si appoggia a un capitolo prescrittivo del piano.** Un piano può affermare
al presente indicativo che il Comune «collabora attivamente con … le associazioni di
rappresentanza delle persone disabili»: alla lettera è la definizione del codice 1. **Non
vale.** Un capitolo programmatico dichiara una *prassi*, non un *fatto*: dice che cosa il
comune fa di regola, non chi è stato coinvolto per questo piano. È la stessa decisione che
R12 prende per `coinvolgimento_evidenza_forza` sul capitolo di indirizzo copiato dalla
D.G.R., estesa alla scala del §3.
*Test:* il codice 1 richiede un'affermazione su un coinvolgimento **avvenuto**, al passato o
con un riferimento temporale; una dichiarazione di prassi al presente vale **0**.
✅ *Riscontro:* nel caso d'origine il piano dichiara la collaborazione al par. 0.2.4.11, e il
capitolo «Il gruppo di lavoro» dello stesso piano elenca **solo uffici comunali**. Prima e
seconda codifica hanno scelto **0** in modo indipendente, con argomenti compatibili: la regola
mancava ma il giudizio ha tenuto.

**Una formula generica non nomina una struttura.** Il discriminante organo/ufficio della
v1.23 richiede che l'atto **nomini** una struttura amministrativa. «Gli uffici competenti
hanno provveduto alla redazione», senza indicare quale, **non la nomina**: è una formula di
rito e vale `nessuna`, come i pareri di regolarità. Se la struttura è identificabile solo
dall'intestazione dell'atto, si annota e non si promuove il rango.
*(Verificato sui dati: nessun record attuale poggia su una formula di questo tipo.)*

⚠️ **`coinvolgimento_fonte_tipo` quando il codice è 0 ma lo zero è *documentato*.** La v1.12
impone `nessuna` «quando il codice è 0 e non esiste una fonte», e due codificatori l'hanno
letta in modo opposto. **Decisione: il campo descrive la fonte del CODICE, e uno zero
documentato una fonte ce l'ha.** Vale quindi l'invariante, d'ora in poi controllato da
`scripts/coerenza.py`:

> `coinvolgimento_evidenza_forza = nessuna` **se e solo se** `coinvolgimento_fonte_tipo = nessuna`.

Un atto letto che elenca i soggetti senza associazioni è la **prova dell'assenza** e si
registra come `delibera`; `nessuna` resta per lo zero *osservato*, dove nessuna fonte sul
processo è stata letta. Allinea nove record, senza cambiare alcun codice.

##### §2.6 — coordinamento e censimento

**Conta il "per che cosa", non il "chi".** Una struttura multi-attore con componente
sanitaria e sociale non vale `coordinamento_locale` solo perché ne ha le componenti: il §2.6
misura la struttura che l'amministrazione istituisce **per la pianificazione a favore delle
persone con specifiche necessità**. Un tavolo tecnico di redazione del piano con ASL e 118,
un comitato di protezione civile composto di soli dirigenti comunali (anche includendo il
Welfare), un servizio sanitario territoriale nato da una convenzione fra aziende sanitarie e
terzo settore — per quanto operativo e per quanto rilevante — **non sono quella struttura**.
Si codifica `nr` e si annota: sono reperti che il codice 0 non contiene, e vanno nei
risultati come tali.
⚠️ *Il caso più forte incontrato nella tornata* è un servizio di soccorso «su misura» nato
dalla collaborazione fra due aziende sanitarie, il 118, il comune, un centro servizi per il
volontariato e **ventitré associazioni e cooperative che si occupano di disabilità**, con
auto-mappatura volontaria operativa. Ha tutte e tre le componenti del §2.6, è reale e
funziona — e non è istituito per la pianificazione di protezione civile. Codificarlo
`parziale` gonfierebbe l'indicatore con una cosa che la norma non chiede; non riportarlo
nasconderebbe il risultato più interessante di quel comune. Va in `note` e nei risultati.

**Un consigliere che verbalizza un'assenza non è «una fonte che attesta l'assenza» ai sensi di
R4.** Chi constata in un dibattito consiliare è un singolo eletto, non l'amministrazione
titolare dell'atto: l'esito negativo resta `nr`. La dichiarazione si annota ed è un reperto
forte — un'assenza messa a verbale in Consiglio — ma non promuove il codice a `no`.

##### §2.2 — anno, fonte, conteggi

**`piano_anno_fonte = delibera` richiede numero *e* data.** Quando una fonte istituzionale
attesta la data della seduta di approvazione ma non il numero dell'atto, la fonte non è la
delibera: si valorizza `piano_data_approvazione` e `piano_anno_fonte` scende al rango
successivo disponibile. ⚠️ Il controllo di `coerenza.py` che lega `fonte = delibera` alla
presenza di `piano_data_approvazione` resta, ma **non basta**: la data senza numero non
promuove il rango.

**Un aggiornamento approvato dal Consiglio è una nuova approvazione (R6-a), non uno stralcio
(R6-b), salvo che l'atto stesso lo qualifichi come integrazione parziale.** Il discriminante è
l'oggetto dell'atto: «approvazione del nuovo piano» → R6-a; «integrazione del piano vigente
su un rischio o una materia» → R6-b, e l'anno va in `piano_anno_ultimo_stralcio`.

**Un aggiornamento visibile ma non attestato non sposta nulla.** Se un allegato risulta
ricaricato — percorso con anno e mese recenti, pagina aggiornata — ma nessun atto è
reperibile, `piano_anno` e `piano_anno_ultimo_stralcio` **non si toccano**: scriverci un anno
non attestato sarebbe un'inferenza vietata da R2. Si annota e si segnala allo Stadio 4.

**`piano_n_file` conta i documenti del piano, non gli atti né le tavole impacchettate.** Tre
casi, una regola: gli **atti amministrativi e i modelli-tipo allegati** restano fuori (v1.7) —
in un comune della tornata la differenza è 27 contro 8; un **archivio compresso** si conta
come **un** elemento e il suo contenuto si registra in `note`, perché contare le tavole che
contiene renderebbe la variabile incomparabile fra un comune che pubblica 288 link e uno che
ne pubblica 8; e quando **l'atto e la pagina dichiarano elenchi diversi** — succede spesso —
si codifica sul **corpus inventariato** e lo scarto si annota, perché `piano_n_file` misura
che cosa è pubblicato, non che cosa è stato deliberato.

##### §5 — `robots.txt`, reperimento, R11

⚠️ **Un `robots.txt` può escludere per TIPO di file, e il §5 ragionava solo per host.** Una
regola come `Disallow: /*.pdf` lascia aperto il sito e chiude **esattamente il corpus**: si
leggono le pagine, non si tocca un documento, nemmeno in `HEAD`. **Decisione:** è
un'esclusione a tutti gli effetti e si registra `robots_blocco`, ma si dichiara che colpisce
i **documenti** e non il sito — è il caso in cui il recupero manuale rende di più, perché
una persona verifica in trenta secondi ciò che a noi è vietato.

⚠️ **L'host dell'indice e l'host dei file possono avere permessi diversi, e il reperimento si
codifica sull'indice.** Quando la pagina indice è viva ed enumera i documenti, ma i file
stanno su un host che ci esclude, vale `piano_reperimento = pagina_viva`: si contano i file
**dall'indice**, come R1-bis(a) autorizza, e l'ostacolo si registra in `ostacoli_tecnici`.
`non_verificato` resta per il caso in cui **non si è raggiunta nemmeno la pagina indice**: la
v1.21 lo legava alla sola via dell'attestazione, e questa estensione lo chiarisce.
*Motivo:* `non_verificato` impone `piano_n_file = 0`, e azzerare un'enumerazione lecita
distruggerebbe un dato che abbiamo.

**Serve distinguere «il documento è esistito, l'indice è morto, la vitalità non è
verificabile».** `documenti_vivi_pagina_morta` afferma che i file sono vivi,
`solo_archivio` che non lo sono: quando non si può accertare, si usa `solo_archivio` con
`ostacoli_tecnici` che dice perché, e si dichiara in `note` che la non-vitalità **non è
verificata**. Il valore nuovo non si introduce finché un secondo caso non lo richiede.

**R11 contro `spa_javascript` e `pdf_non_estraibile`: il confine è l'esperienza del
cittadino.** Un portale la cui ricerca interna funziona solo in JavaScript è un ostacolo
**del comune** (`spa_javascript`), perché un cittadino con uno screen reader incontra lo
stesso muro; l'assenza di un rasterizzatore o di OCR nel nostro ambiente è un ostacolo
**nostro** e va solo in `note`. Allo stesso modo un opuscolo pubblicato come immagine è
`pdf_non_estraibile` — un fatto sulla pubblicazione — mentre la nostra incapacità di leggerlo
non lo è. ⚠️ Quando l'`nr` poggia su un ostacolo di questo tipo, va dichiarato **su che cosa
poggia davvero**: nella tornata un codificatore ha registrato `spa_javascript` precisando che
l'`nr` si fondava sulla convergenza di sitemap, Wayback CDX e tre ricerche, non sul guscio. È
il modo corretto di applicare R11.

##### §2.4 — `impegno_inclusivo`

⚠️ **Il testo della norma ricopiato in un atto comunale non è un impegno del comune.** Un
regolamento che trascrive l'art. 12 c. 2 lett. a) del d.lgs. 1/2018 — «con particolare
riguardo alle persone in condizioni di fragilità sociale e con disabilità» — **recepisce un
obbligo, non ne assume uno**. Vale `nr`. È il candidato più insidioso a un falso positivo su
questa variabile, perché il lessico è esattamente quello giusto, ed è la stessa logica del
boilerplate di fornitore e del testo da template regionale.

**E `impegno_inclusivo` ha ora una soglia di evidenza,** che prima non aveva mentre
`piano_presente` e il coinvolgimento ce l'hanno: **atto identificabile con numero o data, e
fonte istituzionale leggibile**. Una delibera o mozione di cui si conoscano gli estremi da una
fonte istituzionale **non apribile**, con l'approvazione riferita solo dalla stampa, non
basta: per analogia con R10 una fonte non estraibile non promuove il rango. Si annota e si
segnala allo Stadio 3.

---

## 5. Protocollo di ricerca *(riscritto: la versione 0.1 era in parte inefficace)*

> **Correzione di fondo.** L'operatore `site:` di WebSearch **non viene applicato in modo affidabile**: restituisce risultati di altri comuni, o zero per il dominio richiesto. Lo hanno riscontrato in modo indipendente due agenti su tre. Il passo 1 della v0.1 era quindi inefficace e va sostituito.

**Blocco A — esistenza e reperimento del piano**
1. **Ricerca interna del sito comunale** — `https://<dominio>/?s=piano+comunale+di+emergenza` (siti WordPress/AgID) oppure `https://<dominio>/ricerca?q=...`. **È lo strumento a resa più alta.** Ha trovato Sondrio in una chiamata e ha fatto emergere la pagina del piano di Perugia, l'opuscolo di Catanzaro e — per Bologna — il piano, i due stralci, la convenzione con l'Azienda USL e il vademecum, tutte cose che nessun motore esterno aveva trovato. Se `?s=` dà 404, provare `/ricerca?q=` e in fallback `/sitemap/`.
2. **Wayback CDX API** — `http://web.archive.org/cdx/search/cdx?url=<dominio>&matchType=domain&fl=original&collapse=urlkey&limit=60000`, poi filtrare **in locale** per `protezione|emergenz` (il filtro server-side è inaffidabile: regex case-sensitive e talvolta output vuoto). Ha risolto Isernia, Oristano e Belluno.
3. **Una query `WebSearch` in modalità `extended`** per comune. Su Catanzaro è stata l'unica chiamata a far emergere insieme il PDF del piano, il sito tematico della PC e l'articolo del DPC.
4. **Sito o dominio tematico della protezione civile comunale**, inclusi i **domini esterni** non collegati al sito istituzionale: pattern `protezionecivile<comune>.it`, `pc<comune>.it`. Caso: `protezionecivilecatanzaro.it`.
5. **Sottodomini di download e sportello** — `download.<dominio>`, `sportello.<dominio>`: sopravvivono spesso al rifacimento del sito principale (Oristano, Sondrio).
6. **Pagina dell'unità organizzativa** — `/amministrazione/unita-organizzativa/...`: elenca le competenze e cita le delibere. Resa migliore dell'amministrazione trasparente, che nel pilota non ha prodotto nulla in 3 casi su 3 in cui è stata tentata.
7. **Ordinanze di apertura del COC su `prefettura.interno.gov.it`** — citano in premessa il piano comunale con numero e data della delibera. Pattern: `/sites/default/files/<id>/<anno-mese>/ord_*-comune-<nome>-apertura-coc.pdf`. Spesso non estraibili: serve OCR (v. R10).
8. **Ordini del giorno e delibere del Consiglio comunale** — `<comune> ordine del giorno consiglio comunale piano protezione civile`. Sottovalutati e molto densi: un solo OdG di Bologna ha dato anno del piano, delibera DUP sull'inclusione, cabina di regia e stato dell'aggiornamento.
9. **Agenzie e società in-house del comune** — per Milano l'unica attestazione solida sullo stato del piano viene da AMAT, non dal Comune.
10. **Portale regionale** — **solo** dove la tabella del §7 lo indica come esistente. Declassato dal rango 4 della v0.1: nel pilota ha avuto resa **zero** su sette regioni verificate.

**Blocco B — coinvolgimento e impegno**
11. `<comune> piano protezione civile disabilità` · `<comune> protezione civile associazioni disabili` · `<comune> piano emergenza persone con disabilità` · `<comune> piano protezione civile consulta disabilità`
12. `<comune> delibera approvazione piano protezione civile <anno>` — la delibera elenca spesso i soggetti consultati
13. `<comune> DUP integrazione piano protezione civile disabilità` — per `impegno_inclusivo`
14. Siti di associazioni locali e stampa locale

**Blocco C — materiali comunicativi**
15. `<comune> opuscolo protezione civile cittadini` · `<comune> cosa fare in caso di emergenza` · `<comune> brochure piano emergenza` · `<comune> norme comportamentali protezione civile`
16. `<comune> protezione civile LIS` · `<comune> emergenza lingua dei segni` · `<comune> emergenza easy to read` · `<comune> protezione civile CAA`

**Blocco D — requisiti 2025**
17. `<comune> coordinamento persone con specifiche necessità` · `<comune> censimento persone fragili emergenza` · `<comune> registro persone fragili protezione civile` · `<comune> convenzione ASL protezione civile persone fragili`

### OCR — disponibile senza installazioni *(v1.10, correzione)*

Molte delibere comunali sono **scansioni** e `pdftotext` ne restituisce zero caratteri. Era stato riferito che l'OCR non fosse disponibile perché `tesseract` non è installato: **è il controllo sbagliato**. Windows espone i componenti necessari, già presenti e con riconoscimento italiano:

- `Windows.Data.Pdf.PdfDocument` rasterizza le pagine del PDF;
- `Windows.Media.Ocr.OcrEngine` le riconosce.

Entrambi si usano da PowerShell senza installare nulla (in PowerShell 5.1 serve `Add-Type -AssemblyName System.Runtime.WindowsRuntime`, altrimenti l'interoperabilità WinRT non esiste). Gli script sono `scripts/ocr.ps1` e `scripts/ocr_delibere.py`, che misura l'estraibilità di ogni delibera e passa all'OCR quelle sotto soglia.

**Limite da dichiarare nel paper:** l'OCR sbaglia su nomi propri, cifre e parti manoscritte — e nelle delibere numero e data di protocollo sono spesso manoscritti. Il testo OCR serve a **leggere** l'istruttoria; una citazione letterale destinata alla pubblicazione richiede un riscontro visivo.

### Note tecniche obbligatorie

- **Usare `curl` da shell come metodo primario, WebFetch come fallback.** WebFetch è andato in timeout a 300 s su `comune.sondrio.it` (due pagine su due), dove `curl` con user-agent di browser ha risolto in meno di 2 secondi. Per le verifiche di esistenza e dimensione usare HEAD o `-r 0-0`: è veloce, non consuma contesto e **non apre il contenuto del piano**, quindi è compatibile con R1.
- **Quando WebFetch restituisce il testo di una licenza Creative Commons, la pagina non è vuota:** rende in JavaScript. Rileggerla col browser con qualche secondo di attesa.
- **403 agli automatismi non significa assenza:** `comune.milano.it` ha un WAF ma si apre nel browser.
- **CAPTCHA: non si risolvono.** Se un motore alternativo inizia a servirli, fermarsi, annotare `ostacoli_tecnici = captcha` e cambiare strada.
- **Rate limiting:** ~1 richiesta/secondo per dominio; rispetto di `robots.txt`.
- **`robots.txt` si verifica PRIMA della prima richiesta a OGNI host, nessuna eccezione — e l'host degli atti è spesso un host diverso.** *Caso d'origine:* a Firenze gli atti stanno su `accessoconcertificato.comune.fi.it`, che ha `Disallow: /` per tutti mentre il sito principale è aperto; a Macerata gli atti e le cartografie stanno su due host con `Disallow: /`. Controllare solo il dominio principale non basta.
- **Quel che conta è se il percorso è escluso PER NOI, non se siamo nominati** *(precisazione v1.15)*. Un `robots.txt` con `User-agent: *` e `Disallow: /`, che ammette per eccezione soltanto i motori commerciali (`Googlebot`, `bingbot`), **esclude anche noi** e vale esattamente come un'esclusione nominale: non si procede su quell'host, si codifica `robots_blocco`, e il comune va in **revisione umana**. *Caso d'origine:* **Varese**, su `www.comune.varese.it` e `varese.halleyegov.it`. La differenza fra generico e nominale non sta nell'effetto — in entrambi i casi ci si ferma — ma nel fatto che il nominale documenta una **scelta esplicita** del comune verso gli agenti di IA, ed è un dato da raccontare a parte. Casi finora: **Prato** e **Cremona** nominali, **Pavia** nominale, **Varese** generico.
  Un `Crawl-delay` dichiarato, invece, **si rispetta** e non è un'esclusione: a Varese l'host degli atti lo fissa a 10 secondi e la rilevazione è proseguita lì.
- **Esclusione nominale degli agenti Claude: si ferma tutto su quell'host** *(regola v1.13)*. Alcuni comuni escludono per nome i nostri user-agent. **Basta che sia nominato un qualunque agente Claude**, in qualunque combinazione: Cremona elenca `ClaudeBot`, `Claude-SearchBot` e `anthropic-ai` e **non** `Claude-Code`, e vale esattamente come Prato che ne elenca cinque. Vale anche l'esclusione generica `anthropic-ai`. ⚠️ **E non si usa un alias dell'host per aggirarla:** il sito di Cremona risponde anche su `prd-www-comune-cremona.portali.csi.it`, che non va interrogato. *Caso d'origine:* **Prato**, il cui `robots.txt` elenca `Claude-Code`, `Claude-User`, `ClaudeBot`, `Claude-Web` e `Claude-SearchBot` con `Disallow: /`, sia su `www.comune.prato.it` sia su `protezionecivile.comune.prato.it`.
  Procedura: **non si procede su quell'host**, nemmeno per le pagine istituzionali e nemmeno con uno user-agent diverso — cambiare user-agent per aggirare un'esclusione nominale è esattamente l'aggiramento che il §6 vieta. Si codifica `nr` con `ostacoli_tecnici = robots_blocco`, si cerca **solo** su host privi di esclusione, e il comune si segnala per **revisione umana**: una persona che consulta un sito pubblico col proprio browser non è un crawler e non è vincolata da `robots.txt`.
  ⚠️ **E questo `nr` non ricade in R11:** non è un ostacolo dei nostri strumenti, è una scelta del comune, quindi è un dato sulla sua reperibilità e va registrato come tale. Dichiararlo nel paper: è esso stesso un risultato sulla trasparenza, e riguarda l'accessibilità del documento pubblico a strumenti automatici di ricerca.
- **User-agent** *(riscritta in v1.1)*. La v1.0 prescriveva un user-agent identificabile che dichiarasse la finalità di ricerca. Si è scoperto che **alcuni WAF lo bloccano**: l'API MyPortal di Belluno risponde con una pagina «Web Page Blocked!» servita con codice **HTTP 500** allo user-agent di ricerca, e 200 a uno user-agent di browser. Procedura adottata: (1) si **verifica `robots.txt`**; se il percorso è escluso, non si procede e si codifica `nr` con `ostacoli_tecnici = robots_blocco`, che è a sua volta un dato; (2) se `robots.txt` lo consente, si usa uno user-agent convenzionale **mantenendo un header `From` con l'indirizzo di contatto** e il rate limiting, così la richiesta resta attribuibile; (3) la procedura va **dichiarata nella nota metodologica del paper**. Non si aggirano CAPTCHA, autenticazioni o controlli di accesso: qui si tratta solo di documenti pubblici serviti a qualunque browser.

### Ricette per piattaforma

**Siti AgID / Designers Italia (WordPress; i più diffusi dopo il PNRR)**
Pagine: `/la-citta/piano-comunale-di-emergenza/`, `/argomento/protezione-civile/`, `/novita/<slug>/`. Allegati in `/wp-content/uploads/sites/<N>/<AAAA>/<MM>/` — il percorso contiene anno e mese di caricamento, proxy **debole** per la data (v. `piano_anno_incerto`). Struttura costante: Descrizione → Allegati → Collegamenti (qui il link alla delibera) → Ultimo aggiornamento.

**Municipium (molto diffuso tra i comuni piccoli)**
Allegati su `https://<slug>-api.municipiumapp.it/s3/<id-ente>/allegati/...` o `https://cloud.municipiumapp.it/s3/<id>/allegati/...`. **I file sopravvivono alla dismissione del sito:** se il comune ha migrato, i PDF ci sono ancora (caso Isernia). Cercare `<comune> municipiumapp allegati protezione-civile`.

**MyPortal 3 (Regione Veneto) — ricetta collaudata su Treviso, IPA `C_L407`**

*(Perfezionata in v1.7 dopo l'uso reale. Le tre varianti qui sotto sono più efficaci della formulazione precedente e vanno preferite.)*

1. **Identificazione.** `GET /build.js` → 200 significa MyPortal (il bundle di Treviso pesa 19 MB e contiene l'IPA); 404 o 410 significa un'altra piattaforma. `GET /myportal/<IPA>/api/portal/info` conferma. L'IPA si trova nel bundle con il pattern `C_[A-Z][0-9]{3}`; possono comparire varianti suffissate (`C_L407_ZTL`), che non sono quella giusta.
2. **Trovare i contenuti — usare la ricerca interna, non la Wayback CDX.** Sulla CDX il limite si esaurisce senza produrre nulla di utile. Funziona invece:
   `POST /myportal/<IPA>/api/search-advanced?page=1&pageSize=50`
   con body `{"preconditions":{},"attributes":{"sys_title":{"type":"TEXT","value":"<termine>"}}}`.
   Restituisce slug, tipo e id di tutti i contenuti che corrispondono al titolo. **È molto più efficace della CDX** e va provata per prima. La struttura del body si ricava da `build.js`.
3. **Risolvere gli allegati — attenzione al segmento `/api/`.** Gli allegati della scheda del piano sono id di contenuti di tipo `rve_allegato`. Si risolvono con
   `POST /myportal/<IPA>/content/contents?resolveAttachments=true`, body `{"ids":[...]}` — **senza** `/api/`. Con `/api/` si ottiene il guscio HTML e sembra un errore dell'API.
   Poi `GET /myportal/<IPA>/api/content/download?id=<id>` scarica (verificare con HEAD: a Treviso un allegato arriva a 336 MB).
4. **WAF.** Su Treviso **non** si è presentato: `/api/portal/info` risponde 200 anche a uno user-agent di ricerca. Il blocco riscontrato su Belluno è quindi specifico di quell'installazione, non della piattaforma. Mantenere comunque lo user-agent convenzionale con header `From`.
5. `/robots.txt` restituisce il guscio SPA, quindi nessuna esclusione dichiarata.

**Vecchia formulazione, da usare solo in fallback**
⚠️ Ogni URL restituisce lo stesso guscio SPA di ~13 KB: **invisibile a WebFetch, a curl, ai motori e alla Wayback Machine**. Senza questa ricetta ogni comune veneto su MyPortal verrebbe codificato `nr` **per errore**. `https://<dominio>/build.js` espone l'API; poi `GET /myportal/<IPA>/api/content/slug/<slug>?resolveAttachments=true` restituisce il JSON completo con testi e allegati, e `GET /myportal/<IPA>/api/content/download?id=<id_CONTENUTO>` scarica l'allegato — **usare il campo `id` del contenuto, non `file.id`, che dà HTTP 500**. IPA è il codice ente (Belluno: `C_A757`); gli slug si recuperano dalla Wayback CDX API, che indicizza gli URL pur non catturandone i contenuti. Altri endpoint: `/api/search-advanced` (POST), `/api/notice-board`, `/api/portal/info`.
**⚠️ Correzione v1.6 — l'estensione del problema era sovrastimata.** Avevo scritto che la ricetta riguardava tutti i capoluoghi veneti. **Verificato: è falso.** Verona è su Opencontent/eZ Publish (`/build.js` → 410), Padova su SPA Angular con backend Drupal JSON:API (`/build.js` → 404), Venezia su Drupal 7 server-side (`/myportal/*` → 404). Fra i capoluoghi veneti finora esaminati **solo Belluno è su MyPortal 3**. Restano da verificare Vicenza, Treviso e Rovigo.

**Il rischio sottostante resta reale, ma è più generale di MyPortal:** un **guscio SPA identico per ogni URL** è un pattern diffuso su piattaforme diverse. Padova ne è il falso amico perfetto — restituisce lo stesso guscio di 2.895 byte a qualunque percorso, esattamente come MyPortal, ma non è MyPortal e richiede un'API del tutto diversa.

**Regola diagnostica, da applicare a qualunque sito che restituisca un guscio costante** *(v1.6, **passo 1 corretto in v1.12**)*:
1. `GET /build.js` → vale come indizio di MyPortal **solo se il corpo è JavaScript**. **Il codice di stato non discrimina**: un sito con catch-all risponde 200 a *qualunque* percorso, `/build.js` compreso, restituendo il guscio HTML. Verificare quindi il `Content-Type`, oppure che il corpo non inizi con `<!doctype` o `<html`, oppure che differisca dal corpo servito su un percorso inesistente. **404 o 410** significa un'altra piattaforma;
2. `GET /myportal/<IPA>/api/portal/info`;
3. `grep` dell'IPA nel bundle JS principale, pattern `C_[A-Z][0-9]{3}`.

⚠️ **Perché il passo 1 è stato corretto** *(v1.12)*. La formulazione v1.6 — «200 significa MyPortal» — **produce un falso positivo**, accertato dalla doppia codifica su **Trieste**: guscio Angular costante di 21.541 byte su qualunque percorso, e `/build.js` risponde 200 perché il catch-all restituisce il guscio stesso, non perché sia MyPortal. Un codificatore che applicasse la regola alla lettera proverebbe la ricetta MyPortal, che non si applica. È lo **stesso errore già corretto una volta in v1.6** dopo il falso amico Padova, a un livello più profondo: non basta sapere che esistono altre piattaforme col guscio costante, bisogna che il test sappia distinguerle.

**Ricetta per il CMS di Trieste** *(v1.12, ricavata dalla doppia codifica; stessa patologia del guscio costante, piattaforma diversa da MyPortal)*:
- `GET /core/entity/it/` → configurazione d'ente, da cui il `code` (per Trieste `032006`, che coincide con l'ISTAT);
- `GET /core/page/<code>/<id>/it/` → JSON completo della pagina, con `<id>` ricavato dall'ultimo segmento dello slug;
- `/sitemap.xml` è servito e dà il pattern degli URL.

**Un guscio SPA non autorizza mai a codificare `nr`:** è il segnale che serve scavare, non la conclusione. Per Padova la via è `GET /api/entity?path=<alias>`, che restituisce JSON:API con `field_documenti[].furl` e i link ai PDF sotto `/sites/default/files/attachment/`; gli alias si recuperano dalla Wayback CDX.

**Template regionale sardo / Comunweb**
Allegati in `/.galleries/doc-<sezione>/<file>.pdf`; frequente un sottodominio di download separato.

**Pattern a URL opachi**
Sui CMS AgID gli allegati stanno talvolta su `/myportal/<codice>/api/content/download?id=<id>`, **senza nome file**: lo script di download deve leggere l'header `Content-Disposition`.

---

## 6. Vincoli etici e trattamento dati

- Documenti pubblici di amministrazioni pubbliche, riuso ex d.lgs. 36/2006. Si cita sempre la fonte; non si ridistribuiscono i PDF, solo i riferimenti.
- **Elenchi nominativi di persone con disabilità: non conservare il documento.** Annotare l'occorrenza e segnalarla, trattandola nel paper in forma aggregata e non identificativa. Nel pilota non ne sono stati incontrati.
- **Dati a grana fine su popolazioni a rischio** *(precisazione nuova)*. Il divieto resta circoscritto ai dati nominativi: le informazioni di evacuazione sono legittimamente pubbliche. Ma dove un comune pubblica vie e numeri civici di un'area di evacuazione (Bologna, area Garisenda, circa 500 residenti), **questi indirizzi non vanno riportati nei nostri output né aggregati**: si cita la fonte e si descrive il caso in forma generale.

---

## 7. Fonti sovracomunali e portali regionali

*Sezione rifatta in v1.2 dopo la ricognizione strategica. Tutte le voci sono verificate; data di accesso 8 ottobre 2026.*

### 7.1 Fonte di validazione nazionale — da usare per tutti i 109

**DPC, «Piani di protezione civile comunali: dati di dettaglio»**, su `servizio-nazionale.protezionecivile.gov.it` (il vecchio URL su `protezionecivile.gov.it` dà 404). Il file `pianicomunali-21072022-pubblicazione-su-sito-dpc.xlsx` ha un foglio per regione con colonne Provincia / Comune / Pianificazione di emergenza.

**È già precompilato nel frame** nelle colonne `dpc_piano_2022` e `dpc_stato_testuale` (v. `scripts/dpc_frame.py`): l'agente non deve cercarlo. Esito sui 109 capoluoghi, verificato con join indipendente:
- **96** con piano dichiarato;
- **5 con assenza attestata** — Como, Pavia, Agrigento, Enna, Prato. Sono **gli unici capoluoghi per cui esiste una fonte ufficiale che attesta l'assenza**, e quindi gli unici candidati legittimi a `piano_presente = no` ai sensi di R4. Su tutti gli altri l'esito negativo è `nr`;
- **8 celle vuote, tutte piemontesi** (Torino, Alessandria, Asti, Biella, Cuneo, Novara, Verbania, Vercelli). **Non equivalgono ad assenza**: sono una lacuna di rilevazione regionale e vanno trattate come dato mancante. Essendo sistematiche per regione, vanno dichiarate nel paper.

⚠️ **Due date, due fonti.** Il dettaglio per comune è al **21/07/2022** (la data è nel nome del file); la tabella aggregata in pagina dichiara **settembre 2024** e i totali divergono (Sicilia 190 vs 250, Campania 486 vs 530). Citarle come fonti distinte, mai come una sola.

**Uso corretto del dato.** Non sostituisce la rilevazione e non vale come `piano_presente`. Serve a due cose: dare all'agente un'attesa a priori, così un `nr` su un comune che il DPC dava come dotato di piano è un segnale forte di deficit di trasparenza e non un probabile errore di ricerca; e misurare **l'accordo fra il registro 2022 e la nostra rilevazione 2026**, che è esso stesso un risultato — un piano che esisteva e oggi non è reperibile online misura il decadimento della pubblicazione.

### 7.2 Scorciatoie regionali verificate — 19 capoluoghi

| Fonte | Capoluoghi | Resa |
|---|---|---|
| **Friuli-Venezia Giulia** — `pianiemergenza.protezionecivile.fvg.it/municipalities/<codice ISTAT>/sections.pdf` scarica il piano **senza autenticazione**; `/sections/attachments` dà gli estremi della delibera | Trieste, Udine, Gorizia, Pordenone | **l'unico vero repository pubblico d'Italia.** Verificato: Trieste restituisce un PDF di 4,5 MB con HTTP 200. Porta `piano_anno_fonte` al rango `delibera` |
| **Campania** — elenco regionale `20260608elencoPiani.pdf`, con numero e data della delibera più il link per ogni comune | Napoli, Salerno, Avellino, Benevento, Caserta | rango `delibera` |
| **Toscana** — Google My Map estraibile in KML, 273 comuni con anno, stato istruttorio e URL | tutti e 10 i capoluoghi toscani | **solo come controllo incrociato**, v. §7.4 |

### 7.3 Osservatorio di settore

**`abiliaproteggere.net`** non è un sito di settore ma un osservatorio nazionale: sitemap WordPress completa (1.599 post recuperabili in 2 chiamate), copertura settimanale dal 2014, 158 slug riferiti a singoli comuni, **oltre 25 dei 109 capoluoghi**. FISH, FAND, UICI, ENS e Anffas non offrono nulla di comparabile.

⚠️ **Avvertenza critica sull'uso della fonte** *(v1.5)*. **L'osservatorio ripubblica testi di anni precedenti senza segnalarlo.** Caso accertato: un post datato 2024 sull'aggiornamento del piano di Messina riproduce **testualmente** un articolo del 24/04/2018, comprese le frasi su «diversi incontri con le categorie rappresentative delle diverse disabilità» e sul gruppo che «si affiancherà» alla Funzione F9 — al **futuro**, perché nel 2018 il piano era «in fase di approvazione». Preso per buono, avrebbe prodotto un codice 2 o 3 su un'intenzione vecchia di sei anni e mai verificata.

**Regola operativa:** ogni evidenza tratta dall'osservatorio va (a) **datata rispetto all'atto** a cui si riferisce, (b) **confrontata con la fonte primaria** (delibera, verbale, comunicato del comune), (c) **controllata nei tempi verbali** — un futuro o un condizionale segnalano un'intenzione, non un fatto, e non valgono più di `impegno_inclusivo` — e (d) **verificata nel frontespizio, per accertare di quale comune parli** *(aggiunta v1.12)*. Un'evidenza che esiste solo sull'osservatorio e non trova riscontro primario non supera il codice 1.

⚠️ **Secondo tipo di errore della fonte: l'attribuzione territoriale** *(v1.12)*. L'avvertenza del 2025 riguardava il **riciclo temporale**. La doppia codifica ne ha trovato uno di natura diversa e altrettanto insidioso: il file `abiliaproteggere.net/wp-content/uploads/2026/02/CONSULTA-LA-RELAZIONE-GENERALE-DEL-PIANO.pdf`, che un motore di ricerca attribuiva alla revisione del piano di **Venezia**, è in realtà la relazione tecnica del piano del **Comune di Belluno** (novembre 2025, 187 pagine). Scaricato, verificato sul frontespizio e scartato. Un titolo di file generico più l'attribuzione di un motore non identificano il comune: **lo identifica il frontespizio del documento**.

**Corollario, applicabile a qualunque fonte** *(v1.12)*: un errore introdotto da un **nostro strumento** non è una discordanza fra fonti istituzionali e non attiva R6-ter. Caso d'origine: un motore attribuiva alla D.C. 41 di Trieste l'intestazione «Seduta dd. 18 novembre 2024», mentre l'estrazione diretta del PDF mostra «Seduta dd. 16 settembre 2024». Per R11 non si registra come dato sul comune: si corregge e si va avanti.

**Il tetto del codice 1 è RAGGIUNGIBILE, a quattro condizioni** *(v1.20)*. La clausola «un'evidenza che esiste solo sull'osservatorio e non trova riscontro primario non supera il codice 1» è stata esercitata per la prima volta su **Ragusa**, dove l'osservatorio (13/02/2023) afferma che il censimento dei bisogni è stato fatto «con il supporto delle associazioni delle persone con disabilità e dei medici di famiglia» e nessun comunicato comunale originale è stato reperito.

Un codificatore ha proposto di abbassare questi casi a **0**, ammettendo l'1 solo se la frase è attribuita al comune con le sue parole. **Respinta:** se si pretendesse l'attribuzione al comune l'evidenza non sarebbe più *solo* dell'osservatorio, sarebbe primaria, e la clausola del §7.3 diventerebbe lettera morta. Il tetto di 1 esiste proprio per questi casi.

Le condizioni sono invece le **quattro verifiche** del §7.3, tutte obbligatorie e da documentare in `note`: (a) l'evidenza è **datata rispetto all'atto**; (b) è stata **cercata la fonte primaria** e non trovata; (c) i **tempi verbali** non sono futuri o condizionali — un'intenzione vale al più `impegno_inclusivo`; (d) il **frontespizio o il contenuto** confermano che si parla di *quel* comune. In più: `coinvolgimento_fonte_tipo = altro` e `confidenza` **non oltre `media`**. Su Ragusa tutte e quattro sono soddisfatte — il codificatore ha verificato i post del 2013, 2014, 2018 e 2023 contro i frontespizi escludendo il riciclo — quindi **il codice 1 regge**.

**Dato per il tasso di recupero.** È anche la prima misura del tasso che il paragrafo seguente prevede: su 109 comuni l'osservatorio ha prodotto **un** codice che il protocollo istituzionale non aveva trovato. Un tasso di recupero così basso è esso stesso un risultato: le iniziative inclusive, quando esistono, non sono invisibili ai canali istituzionali — semplicemente non esistono.

**Statuto metodologico, da dichiarare nel paper.** Si esegue il **protocollo pieno su tutti i 109** comuni e l'osservatorio si usa **solo come rete di sicurezza a valle**, misurando il **tasso di recupero**: quante volte l'osservatorio trova qualcosa che il protocollo istituzionale non aveva trovato. Così il rischio di bias di selezione si trasforma in un indicatore — la visibilità pubblica di un'iniziativa fuori dai canali istituzionali del comune.

### 7.4 Regioni senza repository pubblico

**Nessun repository pubblico dei piani comunali:** Lombardia (*PPC online* è un sistema di redazione riservato agli uffici tecnici), Emilia-Romagna, Veneto, Piemonte, Liguria, Lazio, Umbria, Abruzzo, **Marche**, Molise, Basilicata, Calabria, Sicilia, Sardegna, Valle d'Aosta, P.A. Bolzano. P.A. Trento da riverificare.

⚠️ **Correzione di un'ipotesi sbagliata della v1.0 e v1.1.** Avevo indicato le Marche come l'unica regione con repository reale. **È errato.** La cartella `regione.marche.it/portals/0/Protezione_Civile/Piani-Comunali/` contiene gli **indirizzi per redigere** i piani, non i piani: nessun piano comunale, nessun indice, nessuno dei 5 capoluoghi marchigiani. `portale_regionale_piani` per le Marche = **no**. Nota tecnica: `www.regione.marche.it` serve un CAPTCHA Radware — usare `static.regione.marche.it`.

⚠️ **L'elenco regionale pugliese è incompleto** (mancano 4 capoluoghi su 8 benché il DPC dia la Puglia al 100%): **mai usarlo come prova di assenza**.

**Da non usare:** gli elenchi regionali sul sito DPC (`protezionecivile.gov.it/it/approfondimento/<regione>/`): il file lombardo è del **marzo 2013**.

**Statuto del KML toscano.** Non rientra nella gerarchia di `piano_anno_fonte` e **non vi viene aggiunto**, per non imporre una ri-codifica. Si usa come **controllo incrociato**: se concorda con la fonte trovata dall'agente, aumenta `confidenza`; se discorda, il caso va allo Stadio 3. La discordanza va registrata in `note`.

### 7.5 Le linee guida marchigiane sulla disabilità — variabile di contesto

Esistono e sono di prim'ordine: **D.G.R. 942 del 17/06/2024**, oggi **D.G.R. 44 del 26/01/2026** (L.R. 7/2025). Chiedono ai comuni di rinominare la funzione di supporto del COC in «assistenza socio-sanitaria e disabilità», di censire con la classificazione **ICF**, di dotarsi di piattaforme di auto-mappatura, di istituire tavoli di lavoro **a cui devono partecipare le persone con disabilità**, di comunicare in **LIS, braille ed easy-to-read** e di produrre **il piano stesso in versioni accessibili**.

Precedono di nove mesi le Indicazioni operative nazionali del marzo 2025. Le Marche diventano quindi un **quasi-esperimento naturale**: `linee_guida_regionali_disabilita = si` solo per le Marche, da usare come variabile di contesto regionale.

⚠️ **Ma l'ipotesi va formulata con prudenza.** Il caso di **Osimo (AN)** — piano del 23/12/2024 che recepisce esplicitamente la D.G.R. marchigiana — risulta `coinvolgimento_disabili = 0` con `impegno_inclusivo` positivo. Suggerisce che l'indirizzo regionale sposti i **contenuti** del piano, non il **processo** partecipativo. È un'ipotesi da testare sui 5 capoluoghi marchigiani, non un risultato.

### 7.6 Lo strumento di valutazione del DPC è cieco all'inclusività

Il portale `governancerischio.protezionecivile.gov.it` **è spento**: risponde 200 su qualunque percorso servendo la stessa pagina d'errore. Non è una fonte di validazione (dati aggregati per contesto territoriale, al massimo 2 capoluoghi su 109). Ma recuperandolo dall'archivio emerge il reperto più importante della ricognizione, **verificato direttamente** scaricando ed estraendo il documento:

**`CAL_F3.1 — Analisi e valutazione dei piani comunali`**, versione 1.1 del 13/12/2021, PON Governance e Capacità Istituzionale 2014-2020, DPC con affidamento al CNR-IGAG: lo strumento ufficiale italiano più sofisticato di valutazione della qualità dei piani comunali — **395 campi, 98 indicatori, circa 90 piani su 10 contesti territoriali in 5 regioni**.

Ricerca sistematica sulle 45 pagine (80.690 caratteri estratti):

| Termine | Occorrenze |
|---|---|
| `disabil*` · `fragil*` · `inclusiv*` · «specifiche necessità» · `non autosufficien*` · `anzian*` · «persone con» · «lingua dei segni» · «easy to read» · «barriere architettoniche» | **0** |
| `vulnerabil*` | 7, **tutte** nella triade ingegneristica «pericolosità, esposizione e vulnerabilità» per il rischio sismico e idrogeologico |
| `accessibil*` | 3, **tutte** riferite alla connettività viaria di edifici strategici e aree di emergenza («infrastrutture di connessione e accessibilità») |

Le due sole parole che sembrano pertinenti significano altro: `vulnerabilità` è una proprietà strutturale degli edifici, `accessibilità` è la raggiungibilità stradale.

**Perché conta.** È l'argomento più forte per l'introduzione del paper: lo strumento con cui lo Stato italiano valuta la qualità dei piani comunali non contiene una sola parola sulla disabilità. La nostra misura non duplica nulla di esistente — colma un vuoto documentabile.

## 8. Registro delle modifiche

| Versione | Data | Modifica |
|---|---|---|
| **1.27** | **2026-10-23** | **Correzione della v1.26 dopo averla provata sul corpus.** Il test del colophon, che la v1.26 aveva fatto primario, **esiste su 6 file su 142**: scende a criterio dirimente dove c'e, e il test primario diventa la specificita territoriale, che il §2.5 enunciava gia e che decide 37 record su 57. ⚠️ **E il colophon non e dirimente quando contraddice il contenuto**: i pieghevoli di quattro capoluoghi FVG portano il copyright della Regione e nominano il proprio comune in tutti i file — sono template compilati con i dati di quel comune, che la v1.3 riconosce come prodotti validi, e il valore giusto e `pieghevole_template_sovracomunale`. Estesa l'eccezione «`no` con `opuscolo_dedicato`» al materiale **generico** prodotto dal comune; aggiunta la regola per quando l'evidenza e un resoconto di stampa invece dell'artefatto; dichiarato non valutabile il caso in cui i materiali non siano acquisiti. **Ri-codifica: 1 comune cambia codice, 4 cambiano livello.** Triage e prove in `scripts/materiali_triage.py`, verbale alla voce 35. |
| **1.28** | **2026-10-31** | **CAMBIO DI REGOLA.** Il §4: **il tutorial su come usare un servizio di emergenza è un materiale** — un video o una guida che spiega come iscriversi o come usare l'allerta SMS, un'app di allertamento o un canale di avviso supera la soglia e vale `si`. *Caso d'origine:* **Cagliari**, tutorial in LIS con sottotitoli sull'iscrizione al servizio di allerta via SMS, unico video sull'emergenza in un canale LIS comunale di comunicazione generale: si conta un materiale, non il canale. ⚠️ Il caso non era coperto perché un tutorial non è «informazione sui rischi» ma **istruzione all'uso di uno strumento**, e la rilevazione lo aveva lasciato fuori (Cagliari era `nr` su tutto). **Il reperto che la regola rende dicibile:** un comune può non avere alcun opuscolo sui rischi e avere il canale di allerta spiegato in LIS, e il secondo è lo strato che decide se una persona sorda riceva l'allerta. Decisione dell'utente, 31/10/2026. | **1 ri-codifica: Cagliari.** ⚠️ Verifica aperta: nessun altro comune risulta avere un tutorial escluso per questa ragione, ma la rilevazione non lo cercava — va ripassata nella nuova raccolta dei materiali |
| **1.26** | **2026-10-20** | **Dopo la doppia codifica cieca: `materiali_comunicativi` ha fallito la verifica per la seconda volta** (concordanza 0,667, AC1 0,533), con i quattro disaccordi in tutte e quattro le direzioni. La mappatura deterministica della v1.12 funzionava ma agiva un gradino sopra il punto di disaccordo: non *quale soglia applicare a un prodotto*, ma **che cosa sia un prodotto del comune**. Tre decisioni nuove al §2.5 — il colophon come test di responsabilita editoriale, l'estensione dell'eccezione dei materiali orfani al prodotto presente solo nell'elenco allegati, e `nr` quando l'autore non e accertabile — piu la regola di conteggio di `materiali_n`. ⚠️ **Impone la RI-CODIFICA di `materiali_comunicativi`, `materiali_livello`, `materiali_tipo` e `materiali_n` su tutti e 109 i comuni.** Arbitrate nella stessa sessione anche le **altre 21 ambiguita** segnalate dai tre codificatori: il codice 1 non si appoggia a un capitolo prescrittivo del piano; una formula generica non nomina una struttura; l invariante fra `coinvolgimento_evidenza_forza` e `coinvolgimento_fonte_tipo`, ora controllato; il discriminante del §2.6 — conta il *per che cosa*, non il *chi*; un consigliere che verbalizza un assenza non attesta ai sensi di R4; `fonte = delibera` richiede numero *e* data; un aggiornamento visibile ma non attestato non sposta `piano_anno`; le tre regole di conteggio di `piano_n_file`; il `robots.txt` che esclude per **tipo di file**; il reperimento si codifica sull **indice** quando l host dei file ci esclude; il confine fra R11 e gli ostacoli del comune; e per il §2.4 il testo della norma ricopiato vale `nr`, piu una soglia di evidenza che prima mancava. Verbale e disaccordi in `log/arbitraggio.md`, coefficienti in `affidabilita_cieca.md`. |
| **1.25** | **2026-10-19** | **Correzione di una citazione troncata nel §1.** La lettura integrale della delibera di Trieste (OCR + riscontro visivo) ha mostrato che l'esempio portato come «il caso più forte del dataset» citava mezza frase: l'atto dice che la consultazione non era obbligatoria **e che il piano è stato trasmesso lo stesso ai Consigli Circoscrizionali**. ⚠️ **Nessuna regola cambia e nessuna ri-codifica è imposta** — Trieste resta `coinvolgimento_disabili = 0`, `forza = atto` — ma cambia l'esempio che illustra il discriminante, e con esso ciò che il paper potrà affermare su quel comune. Aggiornati anche i record di **Napoli** e **Palermo** letti per intero: nessuna ri-codifica, due uffici e un funzionario in più fra i soggetti. Caso d'origine e verbale in `log/arbitraggio.md`. |
| 0.1 | 2026-10-07 | prima stesura, pre-pilota |
| **1.0** | **2026-10-08** | **Congelata dopo il pilota su 10 comuni.** 19 proposte adottate, 5 accorpate, 3 respinte. |
| **1.1** | **2026-10-08** | Correzioni di schema dopo l'integrazione v1.0 dei 10 comuni del pilota. **Nessuna regola di codifica esistente è stata modificata**, tranne l'ampliamento del §2.4, che ha richiesto la ri-codifica di 1 comune (Pescara). |
| **1.2** | **2026-10-08** | Recepita la ricognizione strategica: §7 rifatto, 2 falsi positivi, regola sulle esercitazioni, attesa sulla dipendente rivista. **Nessuna ri-codifica necessaria.** |
| **1.3** | **2026-10-08** | Dopo il lotto FVG: 3 valori di enum, regola sui materiali da template sovracomunale, chiarimento su censimento mono-rischio. **Nessuna ri-codifica necessaria.** |
| **1.4** | **2026-10-08** | Dopo il lotto Marche: `piano_data_approvazione` (correzione di un difetto di disegno sulla variabile indipendente centrale), `coinvolgimento_evidenza_forza`, discriminante dei materiali riscritto, censimento operativo vs deliberato. **3 ri-codifiche: Ascoli Piceno, Fermo, Macerata.** |
| **1.5** | **2026-10-09** | Dopo il lotto Sicilia: avvertenza sul riciclo dei testi dell'osservatorio di settore, 2 valori di `piano_reperimento`, armonizzazione del «piano attestato ma non pubblicato», esclusione dei materiali generici di altre istituzioni, 2 falsi positivi. **2 ri-codifiche: Agrigento, Palermo.** |
| **1.6** | **2026-10-09** | Dopo il lotto Veneto A: regola sull'organo deliberante (Giunta vs Consiglio), precisazione su `piano_anno_fonte = delibera`, **correzione dell'avvertenza MyPortal che era sovrastimata** e regola diagnostica sul guscio SPA, 1 falso positivo. **Nessuna ri-codifica.** |
| **1.7** | **2026-10-09** | Dopo il lotto Veneto B: ricetta MyPortal riscritta e collaudata, distinzione `no`/`nr` nei materiali, materiali orfani, `piano_n_file` depurato da atti e piani estranei, mappatura per nucleo familiare, `spa_javascript_risolto`. **Nessuna ri-codifica.** |
| **1.8** | **2026-10-09** | Dopo il lotto Campania: definita la soglia di attestazione di `piano_presente`, `dominio_esterno_non_collegato`, R6-bis (adottato ≠ approvato), R6-ter (prevale la fonte comunale; date segnaposto negli elenchi regionali). **1 ri-codifica: Salerno.** |
| **1.9** | **2026-10-09** | **R1 riformulata sulla domanda invece che sul documento.** Tre campi nuovi sulle delibere e la distinzione fra assenza documentata e assenza osservata. Apre il passaggio di consolidamento sui 34 comuni gia' codificati. |
| **1.10** | **2026-10-10** | `coinvolgimento_evidenza_forza` ridefinito e `piano_capitolo_redazione`; `bloccata_da_waf`; corretta l'affermazione sull'OCR, che è disponibile. **7 normalizzazioni.** |
| **1.11** | **2026-10-12** | **R11: un ostacolo dei nostri strumenti non è un ostacolo del comune.** Nata dall'audit di coerenza interna (`scripts/coerenza.py`, nuovo), che ha trovato 2 valori fuori enum e 2 sotto-applicazioni di regole esistenti su 34 comuni. **4 normalizzazioni: Milano, Pescara, Catanzaro, Macerata.** Nessuna regola di codifica preesistente modificata. |
| **1.12** | **2026-10-12** | **Dopo la doppia codifica cieca sui 12 comuni del campione interim.** R12 (una fonte muta sul processo non documenta il processo); mappatura deterministica livello→soglia dei materiali con invariante eseguibile; materiale generico di altra istituzione non vale `no`; correzione della soglia di `piano_presente` sul caso Milano; estensione del vincolo su `data_pubblicazione_pagina`; struttura mono-rischio non vale `coordinamento_locale`; `censimento_persone` non si valorizza da previsioni del piano; **corretto il falso positivo del passo 1 della regola diagnostica del §5**; attribuzione territoriale nel §7.3; 6 valori di enum mancanti. **4 ri-codifiche: Milano, Venezia, Perugia, Padova** — una delle quali ribalta una normalizzazione della v1.11. |
| **1.13** | **2026-10-12** | Dopo il primo lotto toscano. §3: il coinvolgimento deve precedere la versione del piano codificata, l'iniziativa si annota, e l'istruttoria dell'atto non è l'unica prova ammessa — regole nate dal **primo codice 2 del dataset** (Grosseto). §5: `robots.txt` si verifica su ogni host, e l'**esclusione nominale degli agenti Claude** ferma la rilevazione su quell'host (caso Prato). `delibera_stato = bloccata_da_robots`. **Nessuna ri-codifica.** |
| **1.14** | **2026-10-12** | Dopo i lotti lombardo e toscano. §2.2: la soglia «numero e data» vale **solo per la via dell'attestazione**, non quando il documento è raggiungibile — precisazione nata da una discordanza apparente fra Bergamo (`si`) e Cremona (`nr`). §5: l'esclusione nominale scatta per **qualunque** agente Claude nominato, `anthropic-ai` compreso, e **non si aggira con un alias dell'host** (caso Cremona). **Nessuna ri-codifica.** |
| **1.15** | **2026-10-12** | Dopo il lotto Lombardia B. §5: un `robots.txt` generico che esclude tutti tranne i motori commerciali **vale come l'esclusione nominale** — conta se il percorso è escluso per noi, non se siamo nominati (caso Varese); un `Crawl-delay` invece si rispetta e non è un'esclusione. **Nessuna ri-codifica.** |
| **1.16** | **2026-10-12** | Dopo il lotto Emilia-Romagna A. §2.2: il **piano intercomunale approvato dal Consiglio del comune vale come piano comunale** (caso Ferrara, Terre Estensi), mentre restano esclusi i piani provinciali o d'ambito approvati da un altro ente. Nuovo `delibera_stato = attestata_non_raggiungibile` per l'atto di cui si conoscono gli estremi ma che non si è potuto recuperare, con il meccanismo in `ostacoli_tecnici`. **Nessuna ri-codifica.** |
| **1.17** | **2026-10-12** | Dopo il lotto Puglia A. §2.2: il **segnaposto non vale come attestazione** nemmeno quando è il comune a pubblicarlo (caso Taranto, «DCC n. __ del __/05/2023»), e fra due atti citati dalla stessa fonte vale l'ultimo con numero e data pieni. Nuova voce sul **boilerplate di fornitore**: i capitoli identici generati dalle piattaforme commerciali (TEGIS) sono prescrittivi e valgono `nessuna` per R12. **Nessuna ri-codifica.** |
| **1.18** | **2026-10-13** | Dopo il lotto Sardegna. **R6-quater:** un aggiornamento di Giunta del solo modello di intervento non sposta `piano_anno` (caso Sassari, dove la lettura alternativa avrebbe prodotto un falso `post`). Il **Commissario straordinario con poteri di Consiglio** vale come organo consiliare (caso Nuoro). **Nessuna ri-codifica.** |
| **1.19** | **2026-10-13** | Dopo il lotto Calabria. Nuovo `ostacoli_tecnici = richiede_autenticazione` per il documento del piano pubblicato ma **dietro login**, che per il cittadino non è raggiungibile pur risultando online (caso Vibo Valentia). **1 normalizzazione: Vibo Valentia**, dove l'agente aveva forzato `contenuto_rimosso` in mancanza del valore giusto. |
| **1.20** | **2026-10-13** | Dopo il lotto Sicilia B. §7.3: il **tetto del codice 1 per l'evidenza solo da osservatorio è raggiungibile**, alle quattro verifiche obbligatorie (datazione, ricerca della fonte primaria, tempi verbali, frontespizio) più `fonte_tipo = altro` e `confidenza` non oltre `media`. Respinta la proposta di abbassarli a 0, che renderebbe la clausola lettera morta. Primo dato sul **tasso di recupero** dell'osservatorio: 1 codice su 109 comuni. **Nessuna ri-codifica.** |
| **1.21** | **2026-10-13** | Dopo il lotto Abruzzo-Molise-Basilicata. Nuovo `piano_reperimento = non_verificato`: `piano_n_file = 0` copriva **due cose opposte**, la constatazione che non c'è nulla di scaricabile e la mancata verifica per ostacolo di accesso. Stesso difetto e stessa soluzione della v1.0 su `cartografie_stato` — un valore di stato, non un numero magico. È R11 applicato a un campo che non lo recepiva. **2 normalizzazioni: L'Aquila, Potenza.** |
| **1.22** | **2026-10-13** | **Dopo la chiusura dell'universo (109/109) e l'arbitrato di Trento.** **R13:** la permanenza richiesta dal codice 3 è permanenza *nella pianificazione*, non nell'organigramma comunale; un organismo stabile che collabora a un'attività del piano vale 2, con un test operativo in tre passi (resoconto di redazione del piano, `coordinamento_locale`, istruttoria dell'atto). Registrato il divieto di **doppio conteggio dei materiali** sulla scala del coinvolgimento. Aggiornata a 42 record (40 dei quali zeri) la verifica aperta della v1.13 sul `forza = atto`. §4: chiusa la domanda lasciata aperta dal lotto Piemonte A — il **Disability Manager** o referente interno non vale nemmeno 1, e la regola si scrive perché il caso ricorre in 4 comuni dove 4 codificatori hanno già convergito su 0 senza che fosse scritta. **Nessuna ri-codifica: Trento resta 2.** Il dataset chiude quindi **senza alcun codice 3**, ed è un risultato, non una lacuna. |
| **1.23** | **2026-10-13** | **Dopo la rilettura a mano dei 42 record con `forza = atto`**, la verifica aperta dalla v1.13. **42 su 42 confermati, nessuna ri-codifica e nessuna normalizzazione**, ma tre punti si sono rivelati ambigui proprio nell'applicarli. §3: il discriminante **organo o ufficio** — nominare una struttura amministrativa come proponente o estensore vale `atto`, nominare soltanto organi deliberanti e pareri di rito vale `nessuna` (l'ambiguità è ricomparsa su Trieste, Palermo, Napoli, Pistoia). §3: `delibera_stato` descrive **l'atto da cui vengono i soggetti**, non necessariamente quello di approvazione (caso Caltanissetta). §2.5: la **registrazione di un evento non è un prodotto editoriale**, e il confine va dichiarato nel paper perché esiste un secondo artefatto in LIS (Ascoli Piceno) che la soglia esclude. §4: le **ODV di protezione civile co-redattrici** non muovono la scala (Caltanissetta, il coinvolgimento associativo più profondo dei 109, codice 0). |
| **1.24** | **2026-10-18** | **Chiarimento terminologico, nessuna regola di codifica toccata e nessuna ri-codifica.** §3: «documentato» viene usato su **due assi indipendenti** — il *codice 2* (che cosa è successo) e lo *zero documentato* (quanto è solida la misura di uno zero) — e sono ortogonali: un comune può avere uno zero documentato, e sono i casi migliori del dataset. L'ambiguità è emersa **leggendo i risultati, non codificando**, ed è il tipo di difetto che non produce dati sbagliati ma frasi sbagliate nel paper. |

> **Nota sulla stabilità delle regole.** Dalla v1.0 a oggi le *regole di codifica* sono cambiate **tre volte** (la R11 della v1.11 è additiva: vincola un enum e il perimetro di `ostacoli_tecnici`, e non sposta nessun codice assegnato correttamente in precedenza): l'ampliamento del §2.4 sull'impegno (v1.1, 1 ri-codifica), il discriminante dei materiali e la soglia del censimento (v1.4, 2 ri-codifiche), più una ri-codifica per errore di applicazione (Ascoli). In più la v1.4 corregge un **difetto di disegno** sulla variabile indipendente centrale, che non impone ri-codifiche ma andava corretto prima di scalare. Tutto il resto sono valori di enum mancanti e precisazioni emerse dal contatto con i casi reali: additivi, senza effetto sui dati già raccolti. È questa la distinzione che rende il congelamento un argomento metodologico e non una formalità.

### v1.1 — correzioni di schema (additive, nessuna ri-codifica)

L'integrazione ha mostrato che **cinque enumerazioni non avevano un valore per il caso vuoto**, costringendo il codificatore a inserire valori di servizio falsi che avrebbero inquinato le distribuzioni su tutti i 109 comuni. Aggiunti: `ostacoli_tecnici = nessuno` (escluso dal trigger di ritentativo), `materiali_ambito = non_applicabile`, `coordinamento_componenti = non_applicabile`, `piano_tipo_documento = non_determinabile`, `cartografie_stato = misto`, `piano_reperimento = documenti_vivi_pagina_non_reperita`. Chiarito il caso del portale temporaneamente indisponibile (§2.2) e il discriminante editoriale dell'allegato divulgativo (§2.5). Riscritta la nota sullo user-agent (§5) dopo il riscontro del WAF su MyPortal.

**Correzione di un errore di fatto:** la v1.0 illustrava `cartografie_stato` dicendo che «a Belluno» lo zero significa «non esistono». Era sbagliato: Belluno ha 19 cartografie pubblicate. Esempio corretto.

### v1.12 — dopo la doppia codifica cieca: il primo controllo esterno sul codebook

Prima versione che non nasce da un lotto di raccolta ma da **due codifiche indipendenti degli stessi comuni**, con il secondo codificatore sempre di modello diverso dal primo. È il primo momento in cui il codebook è stato applicato da qualcuno che non lo aveva scritto, e il rendimento è stato alto: **26 ambiguità segnalate**, un difetto accertato, un errore di fatto, 7 disaccordi e 4 ri-codifiche.

**I numeri dell'affidabilità sono in `affidabilita.md`**, e si leggono solo con le due avvertenze che quel file dichiara in testa: il **paradosso di Cohen** su tre variabili su quattro (marginale della prima codifica costante, κ che collassa a 0 con il 92% di accordo: si riportano AC1 di Gwet e Brennan-Prediger, entrambi ≈ 0,9) e la **cecità parziale** per cui il codebook nomina 11 dei 12 comuni del campione.

#### Le quattro ri-codifiche

| Comune | Da → a | Chi aveva ragione |
|---|---|---|
| **Milano** | `piano_presente` `si` → **`nr`** | **il secondo codificatore.** Ribalta una normalizzazione della v1.11: avevo applicato l'illustrazione v1.5 invece della soglia v1.8. Senza un atto con numero e data la soglia non è raggiunta, e un «aggiornamento in corso» dichiarato dall'agenzia in-house non è un piano approvato |
| **Venezia** | `materiali_comunicativi` `si` → **`no`** | **il secondo codificatore.** `si` + `pagina_web_divulgativa` era l'unica combinazione di quel tipo su 34, e il §2.5 dichiara quel livello sotto soglia |
| **Perugia** | `piano_anno` `2024` → **`s.d.`** | **il secondo codificatore nel merito.** Il 2024 era la data di caricamento del PDF; il contenuto usa i residenti al 31/12/2014. La regola lo permetteva alla lettera, e per questo i due hanno divergito |
| **Padova** | `materiali_comunicativi` `nr` → **`no`** | **nessuno dei due:** emersa applicando a tutti i 34 l'invariante livello↔soglia introdotto qui |

#### I tre disaccordi in cui ha avuto ragione la prima codifica

- **Pesaro** e **Salerno**, `materiali_comunicativi`: entrambi i secondi codificatori hanno messo `no` dove il solo artefatto era di un'altra istituzione (brochure del Commissario per le persone scomparse; norme comportamentali della Regione Campania). Un materiale generico di altri non è un prodotto comunale sotto soglia: è assenza di prodotto, quindi `nr`.
- **Catanzaro**, `piano_anno`: il 2014 poggia su una dichiarazione in pagina **più** la copertina del PDF **più** uno snapshot indipendente. Il secondo codificatore è arrivato a `s.d.` perché **non aveva Wayback né l'archivio locale dei piani**. ⚠️ **Questo disaccordo non misura l'ambiguità del codebook: misura il nostro accesso**, e va escluso dall'interpretazione del κ.
- **Palermo**, `coordinamento_locale`: `parziale` poggiava su un dispositivo mono-rischio e stagionale.

#### Il difetto accertato

La regola diagnostica del §5 diceva «`GET /build.js` → 200 significa MyPortal». **Su Trieste è falso**: il catch-all restituisce il guscio HTML a qualunque percorso, `/build.js` compreso. È lo stesso errore già corretto in v1.6 dopo il falso amico Padova, a un livello più profondo — il test sul codice di stato non discrimina. Corretto sul contenuto, e aggiunta la ricetta del CMS di Trieste.

#### L'errore di fatto NON corretto

Un codificatore riferisce che la lettura della tabella campana su cui il §2.2 fonda la soglia non regge: il «SI» starebbe nella colonna «Inter Comunale» e la colonna Link è vuota per 425 comuni su 551, quindi il trattino non attesterebbe alcuna mancata pubblicazione. **Non corretto**, perché non è stato possibile riscontrare la tabella in modo indipendente: è la regola del §7.3 applicata a noi stessi. Resta la verifica a più alto valore dell'arbitraggio. Dettaglio in `log/arbitraggio.md`.

#### Il reperto metodologico, che va nel paper

Il codebook **nomina 33 dei 34 comuni già codificati**, spesso col codice assegnato, perché documenta i propri casi d'origine — ed è questo che lo rende difendibile. Ne segue che **la doppia codifica cieca sui comuni che hanno generato il codebook è strutturalmente impossibile**: i due requisiti di qualità sono in tensione. Rimedio adottato: lo studio di affidabilità si sposta sui **75 comuni ancora da codificare**, di cui **58 (77%) non sono mai nominati**, con doppia codifica indipendente dall'inizio. È anche la prassi corretta in sé — l'affidabilità si misura durante la codifica, non si retrofitta a dataset chiuso.

### v1.11 — l'audit di coerenza interna, e R11

Non nasce da un lotto ma da un **controllo sistematico sui 34 comuni già codificati**, scritto perché `consolida.py` validava gli enum a valore singolo e non i tre **multi-valore** (`ostacoli_tecnici`, `coordinamento_componenti`, `materiali_tipo`), che non figuravano nel suo dizionario, né le regole **fra campi** — che sono la maggior parte delle regole del codebook. Il nuovo `scripts/coerenza.py` copre quel buco: R3, R4, R5, R8, la soglia del §2.2, le esclusioni del §2.5 e del §2.6, lo zero documentato del §3. Va eseguito prima di ogni commit di dati.

Esito sui 34: **2 errori e 2 avvisi**, tutti e quattro reali.

| | |
|---|---|
| **R11, nuova** | `ostacoli_tecnici` misura ciò che impedisce **al cittadino** di raggiungere i documenti, non ciò che impedisce **a noi** di lavorare. *Caso d'origine:* Catanzaro aveva `wayback_429` fra gli ostacoli del comune, cioè il rate limit di `web.archive.org` — che R7 accerta essere nostro e non del comune. Regola additiva: non modifica nessun codice assegnato correttamente in precedenza |
| **Milano e Pescara, `attestato_non_pubblicato`** | **sotto-applicazione di una regola esistente, ed è il reperto più importante dell'audit.** Il §2.2 nomina esplicitamente Pescara e Milano come «la stessa situazione epistemica di Agrigento» e prescrive che «va codificata allo stesso modo»; ma l'armonizzazione della v1.5 ha ricodificato **solo Agrigento**, e la v1.8 solo Salerno, senza tornare sui due casi a cui li aveva allineati. Restavano `pagina_viva` con `piano_n_file = 0`: una pagina che non rende scaricabile nulla, codificata come se il piano fosse reperibile. Ora tutti e quattro i casi della famiglia «il piano esiste, non è pubblicato» hanno lo stesso valore |
| **Macerata** | `robots_blocco_host_atti`, valore inventato dall'agente e fuori enum, normalizzato in `robots_blocco`. La distinzione che esprimeva — l'esclusione riguardava l'host che serve gli **atti**, non il sito principale — è sostanziale e resta in `note`, ma un valore fuori enum non si tabula |

**Lezione metodologica, da dichiarare.** Due dei quattro reperti sono **ri-codifiche mancate**: la regola era giusta e scritta, ma non è stata applicata retroattivamente ai casi che l'avevano generata. È il rischio specifico di un codebook che evolve per versioni successive su un dataset che cresce, e il §8 da solo non lo intercetta — registra che una regola è cambiata, non verifica che sia stata applicata. Serviva un controllo eseguibile, e da qui in avanti c'è.

### v1.10 — separazione di due significati, e l'OCR

| | |
|---|---|
| **`coinvolgimento_evidenza_forza` ridefinito** | misura la solidità della fonte che documenta il **processo**, non quella del codice assegnato (che sta in `coinvolgimento_fonte_tipo`). Nuovo valore **`piano_capitolo_redazione`** per frontespizio, premessa e capitolo metodologico del piano approvato: documento ufficiale, ma dichiara chi ha *scritto*, non chi è stato *sentito*. **7 normalizzazioni**, perché la stessa fonte era codificata in quattro modi diversi e la cifra principale dei risultati ne risultava falsata |
| `delibera_stato` | `reperita_non_estraibile` vale ora solo per ciò che è illeggibile **anche con OCR**; nuovo `bloccata_da_waf` per l'atto che esiste ma il cui server rifiuta la richiesta — **il blocco non si aggira, si registra** (caso Caserta) |
| **§5, OCR** | corretta un'affermazione errata: l'OCR **è** disponibile senza installazioni, tramite `Windows.Data.Pdf` e `Windows.Media.Ocr`. Avevo verificato l'assenza di `tesseract`, che è il controllo sbagliato. Ha permesso di leggere tre delibere in scansione (Trieste, Napoli, Palermo), una delle quali ha prodotto il reperto più forte del progetto |

### v1.9 — il passaggio sulle delibere

Nasce dalla valutazione critica condotta su 34 comuni: **solo il 28% degli zeri era documentato**, il 72% poggiava sull'assenza di tracce, e 19 zeri su 32 erano stati rilevati su siti con ostacoli tecnici. Uno zero così non regge a una revisione.

| | |
|---|---|
| **R1 riformulata** | il criterio è **la domanda, non il documento**. La Fase 1 cerca il processo dovunque sia documentato, **compreso il capitolo metodologico del piano**; non valuta il contenuto. La formulazione precedente vietava il piano in blocco e scartava prove di processo perché erano nel posto sbagliato |
| `delibera_url`, `delibera_stato`, `soggetti_consultati` | tre campi nuovi. `soggetti_consultati` è il perno dell'operazione |
| **§3, zero documentato dalla delibera** | distingue l'assenza **documentata** da quella **osservata**: solo la lettura dell'atto produce la prima |

### v1.8 — dopo il lotto Campania: la soglia di `piano_presente`

| | |
|---|---|
| **§2.2, soglia dell'attestazione** | definita la soglia da cui dipende la tenuta della variabile su tutti i 109: vale l'attestazione **dell'atto specifico con numero e data** da fonte istituzionale, **non** la presenza in un registro aggregato. In particolare la colonna del registro DPC **non basta**: se bastasse, `piano_presente = si` diventerebbe vero per 96 comuni su 109 per definizione. **Ri-codificata Salerno**, dove l'elenco regionale attesta la delibera e registra al tempo stesso la mancata pubblicazione |
| `piano_reperimento` | nuovo valore `dominio_esterno_non_collegato` (Avellino: piano 2024 su dominio dedicato, sito istituzionale fermo al 2013) |
| **R6-bis** | **adottato non è approvato**: un piano adottato dalla Giunta e non approvato dal Consiglio non sostituisce quello in vigore. Caso Caserta, dove una deliberazione del 2025 parla ancora di «nelle more dell'approvazione». Può spostare un comune da `post` a `pre`, quindi richiede citazione |
| **R6-ter** | in caso di estremi discordanti fra elenco regionale e atto comunale **prevale la fonte comunale**. E le date tipo `01/01/<anno>` negli elenchi regionali sono **segnaposto**: mai usarle per `piano_data_approvazione` |

### v1.7 — dopo il lotto Veneto B

| | |
|---|---|
| **§5, ricetta MyPortal riscritta** | collaudata su Treviso (IPA `C_L407`). Tre varianti che la rendono utilizzabile: **la ricerca interna `POST /api/search-advanced` sostituisce la Wayback CDX** per trovare gli slug (sulla CDX il limite si esaurisce senza risultati utili); gli allegati si risolvono con `POST /myportal/<IPA>/content/contents` **senza** il segmento `/api/`, che altrimenti restituisce il guscio e sembra un errore; il WAF non si è presentato, quindi il blocco di Belluno è specifico di quell'installazione e non della piattaforma |
| §2.5 | `no` significa «prodotto trovato ma sotto soglia», `nr` «nulla trovato», con la stessa logica di R4. Regola sui **materiali orfani**: un PDF vivo ma non più linkato da alcuna pagina si codifica `no`, perché per il cittadino non esiste (caso Vicenza) |
| §2.2, `piano_n_file` | si escludono la delibera di approvazione, gli atti amministrativi e i piani di altra natura allegati per comodità: si conta il corpus documentale del piano, non il contenuto della cartella |
| §2.6 | una **mappatura per nucleo familiare** che registri la presenza di persone con disabilità vale `banca_dati` se il comune la dichiara realizzata e usata per il piano: il requisito è che il sistema sia operativo, non anagrafico (caso Treviso) |
| §2.7 | `spa_javascript_risolto` per l'ostacolo superato con successo: resta un dato sulla reperibilità ma non attiva il ritentativo |

### v1.6 — dopo il lotto Veneto A

| | |
|---|---|
| **§2.2, regola sull'organo deliberante** | quando il piano passa in Giunta e poi in Consiglio vale la data dell'atto che il comune cita come approvazione, e in presenza di entrambi **il Consiglio**. Caso d'origine: Venezia, Giunta 06/11/2025 e Consiglio 26/03/2026, con **tutte le fonti secondarie ferme alla Giunta**. La trappola cade sulla variabile indipendente centrale: `2025_indeterminato` invece di `post` |
| §2.2, precisazione | `piano_anno_fonte = delibera` significa che numero e data sono **attestati da una fonte istituzionale**, non che si sia letto il testo dell'atto |
| **§5, correzione di un'affermazione errata** | avevo scritto che la ricetta MyPortal riguardava tutti i capoluoghi veneti: **falso**. Verona, Padova e Venezia sono su tre piattaforme diverse e nessuna è MyPortal; fra i veneti finora esaminati solo Belluno lo è. Il rischio sottostante — il guscio SPA costante che produce falsi `nr` — resta reale ma è più generale, e Padova ne è il falso amico. Aggiunta una **regola diagnostica in tre passi** e il principio che un guscio SPA non autorizza mai a codificare `nr` |
| §4 | nuovo falso positivo: la consultazione pubblica generica senza riferimento alla disabilità (Venezia) |

### v1.5 — dopo il lotto Sicilia

| | |
|---|---|
| **§7.3, avvertenza critica** | **l'osservatorio `abiliaproteggere.net` ripubblica testi di anni precedenti senza segnalarlo.** Verificato: il testo su Messina attribuito al 2024 è quello del 24/04/2018, al futuro. Nuova regola in tre punti: datare rispetto all'atto, confrontare con la fonte primaria, controllare i tempi verbali. Riguarda una fonte che il §7.3 prevede di usare come rete di sicurezza su tutti i 109 comuni, quindi è l'avvertenza più importante di questa versione |
| `piano_reperimento` | due valori nuovi: `pagina_viva_link_rotti` (Palermo: pagina viva, link 404, documenti vivi su un altro host) e `attestato_non_pubblicato` (Agrigento) |
| **§2.2, armonizzazione** | una pagina viva che attesta il piano con gli estremi dell'atto dà `si` con `piano_n_file = 0`, anche se i documenti non sono raggiungibili. Agrigento era `nr` ed è la stessa situazione epistemica di Pescara, Milano e del piano generale di Bologna. **Ri-codificata Agrigento** |
| §2.2, `piano_n_file` | i dataset tecnici pubblicati in blocco si contano a parte: Messina espone 2.357 file di cui 2.176 schede di nodi critici |
| §2.5 | esclusi i **materiali generici di altre istituzioni** solo ospitati dal comune (Vademecum DPC, opuscoli ministeriali), con la distinzione dai materiali generati per quel comune da un template sovracomunale, che restano inclusi |
| §4 | due falsi positivi nuovi: la dichiarazione di intenti al futuro senza riscontro primario (Messina) e la consulta istituita ma non insediata (Siracusa) |

### v1.4 — dopo il lotto Marche: la correzione più importante dal congelamento

| | |
|---|---|
| **`piano_data_approvazione`** | **correzione di un difetto di disegno.** `piano_pre_post_2025` si calcolava sull'anno, quindi tutti i piani del 2025 finivano in `2025_indeterminato`, cancellando la distinzione nell'anno in cui è più informativa. Ascoli (18/02/2025, pre) e Ancona (10/07/2025, post) risultavano identiche. Ora si calcola sulla data quando è nota. **Non richiede ri-codifica** — il campo derivato è ricalcolato dallo script — ma richiede di *aggiungere* la data dove la delibera è già stata identificata |
| `delibera_url` | *(v1.9)* URL della delibera di approvazione o del verbale di seduta |
| `delibera_stato` | *(v1.9, esteso in v1.10)* `letta` / `reperita_non_estraibile` / `bloccata_da_waf` / **`bloccata_da_robots`** *(v1.13)* / **`attestata_non_raggiungibile`** *(v1.16)* / `non_reperibile` / `non_cercata` — `letta` significa che il testo dell'istruttoria è stato effettivamente estratto e valutato. *(v1.10)* `reperita_non_estraibile` vale ora **solo per i documenti illeggibili anche con OCR**: poiché l'OCR di sistema è disponibile (§5), una scansione non è più un ostacolo. `bloccata_da_waf` per l'atto che esiste e sarebbe leggibile ma il cui server rifiuta la richiesta: **non si aggira il blocco**, si registra. Caso d'origine: Caserta, dove il portale di trasparenza risponde 403 anche a uno user-agent di browser |
| `soggetti_consultati` | *(v1.9)* elenco **letterale** dei soggetti che l'atto dichiara coinvolti nell'istruttoria, quali che siano: uffici, professionisti incaricati, enti, volontariato, associazioni. È il campo che rende lo zero documentabile — **un elenco che non contiene associazioni di rappresentanza è la prova dell'assenza**, non la sua mancanza |
| `coinvolgimento_evidenza_forza` | lo zero documentato da verbale di Consiglio non può valere come quello desunto da una frase sulla stampa |
| **§2.5, discriminante riscritto** | la formulazione v1.1 («pagina di pubblicazione propria») dava esiti **diversi per artefatti identici**: il Manuale di Fermo escluso e le Norme comportamentali di Belluno incluse, pur essendo lo stesso tipo di documento. Nuovo criterio a due condizioni: funzione dichiarata di informare la popolazione **e** raggiungibilità da un contesto rivolto ai cittadini. Ri-codificato Fermo |
| §2.6 | `censimento_persone = si` solo se il sistema è **operativo**; l'acquisto deliberato è impegno, non censimento. Ri-codificata Macerata. Escluso il campo sulla disabilità dentro i moduli di allertamento |
| **Ri-codifica di Ascoli Piceno: 0 → 1** | il comunicato del Comune afferma che il piano è «caso di best practice in cui sono stati coinvolti esperti, tecnici, soccorritori **e persone con disabilità**» (presentazione alla sessione ONU di Ginevra sull'art. 29 della Convenzione, aprile 2025). È un'affermazione di coinvolgimento riferita alla disabilità **senza soggetti, atti o momenti identificati**: è la definizione letterale del codice 1, che esiste per questo caso. L'agente aveva applicato R9 scendendo a 0, ma R9 disambigua fra due codici quando l'evidenza è incerta, non declassa un'evidenza chiara di tipo generico. **Primo valore non nullo del dataset** |

### v1.3 — dopo il lotto FVG

Tre valori di enum e una precisazione. **Nessuna regola sostanziale modificata, nessuna ri-codifica.**

| | |
|---|---|
| `materiali_livello` | nuovo valore `pieghevole_template_sovracomunale` e regola al §2.5 sui materiali generati da un template regionale. Decisione: contano come materiale comunale **solo se il comune li pubblica come propri** da una propria pagina. Riguarda potenzialmente tutti i comuni del FVG e va dichiarata, perché sposta l'indicatore centrale |
| `materiali_tipo` | aggiunto `nessuno`: mancava un valore per il caso senza materiali |
| `cartografie_stato` | aggiunto `interattive`: il portale FVG genera mappe navigabili con stampa A1 su richiesta, non file scaricabili |
| §2.6 | chiarito che il censimento mono-rischio dà `nr` e non `no`, perché non è una fonte che attesti l'assenza (R4) |

### v1.2 — recepimento della ricognizione strategica

| | |
|---|---|
| **§7 rifatto** | fonte di validazione nazionale DPC (precompilata nel frame), 3 scorciatoie regionali verificate per 19 capoluoghi, statuto dell'osservatorio di settore, elenco delle regioni senza repository |
| **Correzione di un'ipotesi errata** | le Marche **non** hanno un repository dei piani comunali: la cartella regionale contiene gli indirizzi per redigerli. L'avevo dato per acquisito in v1.0 e v1.1. Nessuna ri-codifica necessaria: il campo è di contesto regionale e non era stato valorizzato in nessun JSON (verificato) |
| **§4** | due falsi positivi nuovi: il «gruppo di lavoro inclusivo» di professionisti incaricati (caso Ascoli Piceno) e le persone con disabilità evacuate come soggetti di una simulazione |
| **§3** | regola nuova sulle esercitazioni: partecipare alla progettazione o alla conduzione vale 3, essere oggetto di un'evacuazione simulata vale 2 al massimo |
| **§7.4** | il KML toscano resta un controllo incrociato e **non** entra nella gerarchia di `piano_anno_fonte`, per non imporre ri-codifiche |
| **§7.6** | documentata la cecità all'inclusività dello strumento di valutazione DPC/CNR-IGAG, verificata direttamente |
| **Attesa rivista** | il `coinvolgimento_disabili = 0` su 10/10 del pilota **non si proietta sui 109**. Messina ha costituito un gruppo di lavoro con rappresentanti delle diverse disabilità da affiancare alla funzione F9 (delibera di Consiglio del 3/4/2024, codice atteso 2-3) e Genova ha svolto un corso LIS di 20 ore con ENS. Attesa: **5-15 capoluoghi con codice ≥ 1 e 3-5 con ≥ 2**. Con varianza nella variabile dipendente, classe demografica, città metropolitana e contesto regionale diventano predittori testabili |

### v1.1 — ampliamento sostanziale del §2.4

Unica modifica che tocca una regola di codifica, e quindi l'unica che impone una ri-codifica (1 comune su 10). Motivazione completa nel §2.4. In breve: definire l'impegno come atto di indirizzo consiliare scartava il reperto più forte del pilota — Pescara capofila di un progetto Erasmus+ sulla protezione civile inclusiva per persone con disabilità sensoriali, con formazione in Lingua dei Segni Internazionale. Un impegno finanziato e datato è almeno quanto una delibera.

### Proposte adottate
Gerarchia di `piano_anno_fonte` riscritta con rimozione di `frontespizio` e `metadati_pdf` · `non_determinabile` · `piano_anno_incerto` con il vincolo su `data_pubblicazione_pagina` · `piano_reperimento` · `piano_tipo_documento` · `piano_anno_ultimo_stralcio` e `piano_anno_min` (R6 b-c) · `piano_n_fascicoli` · `cartografie_stato` · `tipo: incerto` · `impegno_inclusivo` · precisazione del codice 1 · zero documentato · soglia dei materiali con esclusione della pagina di atterraggio · esclusione dei sistemi di allertamento · `materiali_livello` · `coordinamento_locale = parziale` con componenti · esclusione del censimento mono-rischio · `ostacoli_tecnici` · lista nera dei falsi positivi · R7 riscritta su archiviazione locale · R10 · protocollo riscritto · tabella dei portali regionali.

### Proposte accorpate
`piano_landing_page_esiste` → assorbito da `piano_reperimento`. `piano_n_volumi_dichiarati` → assorbito da `piano_n_fascicoli` più `note`. `cartografie = -1 / nd` → sostituito da `cartografie_stato`, per non usare numeri magici in un campo intero. `coordinamento` in tre campi separati → un solo campo con `parziale` più `coordinamento_componenti`. `dichiarazione_in_pagina_istituzionale` e `titolo_piano` → due ranghi distinti nella stessa gerarchia.

### Proposte respinte
- **`materiali_tipo = non_ispezionato`.** Respinta a favore dell'eccezione R1(c): i materiali comunicativi **si aprono**. È l'unico modo per valorizzare `lis`, `caa`, `easy_to_read`, `braille` e `sottotitoli`, che sono il cuore della ricerca; un valore "non ispezionato" li avrebbe lasciati vuoti per sempre.
- **Documento reperibile solo su Wayback codificato `si`.** Respinta: resta `nr` con `piano_reperimento = solo_archivio`. Se il cittadino non può raggiungerlo, il piano non è pubblicato.
- **Estensione del divieto del §6 agli indirizzi delle aree di evacuazione.** Respinta: sono informazioni legittimamente pubbliche e necessarie. Introdotto invece il vincolo di non riportarle né aggregarle nei nostri output.
