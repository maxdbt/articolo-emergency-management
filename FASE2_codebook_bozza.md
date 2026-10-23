# Codebook della Fase 2 — BOZZA
### Valutazione del contenuto dei piani rispetto alle Indicazioni operative 2025

**Versione 0.1 — BOZZA, non congelata** · 12 ottobre 2026
Riferimento normativo: *Indicazioni operative del Capo Dipartimento della Protezione Civile per la pianificazione degli interventi di protezione civile a favore di persone con specifiche necessità*, 10 marzo 2025, G.U. n. 68 del 22 marzo 2025

> **Stato e avvertenza.** Scritta in una sessione **senza accesso di rete** (verbale in `log/blocco_rete_sessione_cloud.md`), quindi **nessun piano è stato aperto e il testo del decreto non è stato riletto**. L'impalcatura dei requisiti è ricavata dal §A.1 di `FASE1_piano_di_lavoro.md`, che li elenca, e dalle D.G.R. marchigiane documentate nel §7.5 del codebook di Fase 1. **Quel passo e’ stato fatto il 23 ottobre 2026** e le marcature **[DA VERIFICARE SUL DECRETO]** sono sciolte: il PDF ufficiale e’ stato scaricato da `protezionecivile.gov.it` e i §5.2, §5.3 e §5.3-bis sono rinumerati sull’articolato reale, con le citazioni verificate. ⚠️ **Resta vero tutto il resto dell’avvertenza: nessun piano e’ ancora stato letto**, e i §5.4-§5.7 non hanno visto un caso reale.
>
> La Fase 1 ha congelato il codebook **dopo** un pilota su 10 comuni e lo ha poi corretto 11 volte sul contatto con i casi reali. Questa bozza non ha ancora visto un solo piano: va trattata come un'ipotesi di struttura, non come uno strumento.

---

## 1. La domanda, e perché non è quella della Fase 1

La Fase 1 ha misurato il **processo**: chi ha partecipato alla redazione del piano. La risposta, sui 34 comuni finora codificati, è stata quasi uniformemente «nessuna associazione di rappresentanza».

La Fase 2 misura il **contenuto**: che cosa il piano prevede per le persone con specifiche necessità. Le due domande sono indipendenti, e la loro combinazione è il risultato più interessante del disegno:

| | contenuto povero | contenuto ricco |
|---|---|---|
| **processo assente** | il caso modale atteso | **recepimento tecnocratico**: il piano prevede misure senza aver sentito nessuno |
| **processo presente** | partecipazione senza esito | pianificazione inclusiva piena |

La casella in alto a destra è l'ipotesi sostantiva da testare: il §7.5 della Fase 1 la anticipa sul caso di **Osimo (AN)**, piano del 23/12/2024 che recepisce esplicitamente la D.G.R. marchigiana con `coinvolgimento_disabili = 0`, e suggerisce che «l'indirizzo regionale sposti i **contenuti** del piano, non il **processo** partecipativo». La Fase 2 è lo strumento per verificarlo, e i **5 capoluoghi marchigiani** — che hanno linee guida regionali sulla disabilità dal giugno 2024, nove mesi prima del decreto nazionale — sono il quasi-esperimento naturale già individuato.

**Riformulazione della domanda**, coerente con quella della Fase 1 (`FASE1_piano_di_lavoro.md` §A.1):

> Quali misure per le persone con specifiche necessità contenevano i piani dei comuni capoluogo alla vigilia delle Indicazioni operative 2025; quanto di ciò che l'atto ha reso esplicito era già presente; e il contenuto varia con il processo partecipativo, con la classe demografica o con l'indirizzo regionale?

---

## 2. Unità di analisi, universo, e un bias di selezione da dichiarare subito

**Unità di analisi:** il singolo piano comunale, nella versione che la Fase 1 ha codificato (R6 e R6-bis della Fase 1 valgono invariate: un solo piano per comune, il vigente, non l'adottato).

**Universo:** i comuni per cui la Fase 1 registra `piano_presente = si` **e** almeno un file effettivamente scaricabile.

**Il bias, che va in metodologia e non in nota.** La Fase 2 può leggere solo i piani pubblicati. Ma la Fase 1 ha misurato che **non tutti lo sono**. Esito verificato sui 34 comuni finora codificati:

| | n |
|---|---|
| **eleggibili** (`piano_presente = si` e almeno 1 file) | **30 (88%)** |
| esclusi, tutti `attestato_non_pubblicato` | 4 — Milano, Pescara, Salerno, Agrigento |

L'esclusione **non è casuale**: è esattamente la famiglia di comuni che la Fase 1 identifica come deficit di trasparenza, cioè quelli per cui la misura è peggiore. Palermo e i due casi `documenti_vivi_pagina_morta` restano eleggibili — i file si raggiungono — ma con un attrito di reperimento che va annotato.

**Scala del corpus, da tenere presente nel disegno:** i 30 comuni eleggibili espongono **2.753 file**, con mediana **11** per comune e un massimo di **2.357** (Messina, di cui 2.176 sono schede dei nodi critici che il §2.2 della Fase 1 esclude già dal conteggio del corpus documentale). La distribuzione è fortemente asimmetrica: il piano «medio» è una decina di file, ma la coda rende impossibile una lettura integrale indiscriminata. Da qui la scelta del §8.1 — lo script seleziona i passaggi, l'agente non riceve il documento intero.

Conseguenza operativa: la Fase 2 **non** produce una stima sull'universo dei 109. Produce una stima **condizionata alla pubblicazione**, e il confronto fra i due denominatori è esso stesso un risultato. Il campo `fase2_eleggibile` registra l'esito e il motivo dell'eventuale esclusione, così la perdita è quantificata e non implicita.

**Il caso Pescara va trattato a parte.** È il comune in cui la delibera di approvazione è stata letta integralmente mentre il piano che approva non è scaricabile: l'unica fonte sul contenuto è il **dispositivo dell'atto**, che al punto 8 prescrive la banca dati georeferenziata e i gruppi di lavoro. Si codifica con `fonte_contenuto = dispositivo_delibera` e `confidenza` non superiore a `media`: un dispositivo dice che cosa è stato deliberato, non che cosa il piano contiene.

---

## 3. Regole della Fase 1 che restano in vigore

Non si riscrivono, si applicano. Sono il capitale metodologico del progetto.

- **R3 — ogni codice diverso da zero richiede una prova.** In Fase 2 la prova è **citazione letterale + numero di pagina o di paragrafo** del piano, non solo l'URL del file. Senza il riferimento puntuale un revisore non può verificare nulla in un PDF di 500 pagine.
- **R4 — `no` e `nr` non sono sinonimi.** `no` quando il piano è stato letto e la misura **non c'è**; `nr` quando la sezione pertinente non è stata trovata o il documento è parziale. In Fase 2 `no` è molto più spesso legittimo che in Fase 1, perché **il documento è in mano nostra**: se il piano è completo e la misura manca, l'assenza è documentata.
- **R8 — data di accesso obbligatoria.**
- **R9 — conservatività.** Nel dubbio il codice più basso, e il dubbio si annota.
- **R11 — un ostacolo dei nostri strumenti non è un ostacolo del comune.** In Fase 2 si estende a un caso nuovo: **un PDF che non si riesce a estrarre non è un piano senza contenuto.** Si marca `ostacoli_tecnici` e si rimanda, non si codifica `no`.
- **Esclusioni di perimetro della Fase 1 §2.2:** PEE Seveso, piani provinciali o d'ambito, schede di informazione sui rischi di incidente rilevante. Non sono il piano comunale e non si valutano.
- **§6, vincoli etici.** Qui diventa concreto: **i piani contengono elenchi di persone con disabilità.** L'Allegato 2 del piano di Ancona è già stato individuato dalla Fase 1 come «elenco persone con disabilità o specifiche necessità: non aperto, dati personali: non conservato». La Fase 2 legge i piani per intero e **li incontrerà sistematicamente**. Regola: si registra che l'allegato esiste e quale categoria di dati contiene — che è un dato rilevante, perché un piano che censisce nominativamente è un piano che ha fatto il censimento — **senza aprirlo, senza copiarne il contenuto e senza conservarlo.** Vedi §8.

---

## 4. Regole nuove, specifiche della Fase 2

Le tre che seguono sono quelle su cui la Fase 2 si gioca la credibilità, e tutte e tre nascono da trappole che la Fase 1 ha già incontrato.

### F1 — Prescrizione, previsione e attuazione sono tre cose diverse

Un piano può:
- **prescrivere** una misura: «il Comune istituisce il tavolo…», all'indicativo presente, con soggetti e tempi;
- **prevedere** una misura al futuro o al condizionale: «si costituirà un gruppo di lavoro», «le misure sono da definire»;
- **riportare** una misura **già attuata**: «il tavolo, istituito con delibera n… del…, ha prodotto…».

Valgono codici diversi, e **il futuro vale quasi nulla**. È la stessa regola che la lista nera del §4 della Fase 1 applica alle dichiarazioni di intenti (casi Messina e Ascoli), portata sul contenuto del documento.

*Caso d'origine, già in archivio:* la sezione 4.2.G del piano di Ancona dichiara che le misure per le persone con disabilità sono «**da definire**, in maniera coordinata con i servizi sociali comunali, i servizi sanitari territoriali e le associazioni di categoria delle persone con disabilità». Un piano approvato che rinvia la definizione delle misure non contiene quelle misure. Codice minimo, e il rinvio si registra in un campo proprio (`misure_rinviate`), perché la **quota di piani che rinviano** è un risultato.

### F2 — Il testo da template sovracomunale non misura lo sforzo del comune

**È la regola più importante di questa fase, e la più facile da sbagliare.** Molte regioni forniscono ai comuni un template di piano. I capitoli sulla disabilità prodotti da quel template sono **identici fra decine di comuni**, e contarli come contenuto comunale significa misurare una politica regionale attribuendola a 40 amministrazioni diverse.

La Fase 1 ha già fissato il principio sul lato dei materiali (§2.5, regola v1.3, caso dei pieghevoli FVG): *un materiale generato da un template sovracomunale conta come comunale solo se il comune lo fa proprio*. Qui va portato sul testo del piano, con un vantaggio decisivo: **a differenza della Fase 1, qui è misurabile.**

Procedura: per ogni passaggio pertinente si calcola la **similarità testuale con i passaggi corrispondenti degli altri piani della stessa regione** (normalizzazione, shingling, Jaccard o cosine su n-grammi). Sopra una soglia da tarare sui dati, il passaggio è marcato `testo_da_template = si` con l'elenco dei comuni che condividono il testo.

Due conseguenze, entrambe risultati e non scarti:
1. il punteggio di contenuto si calcola **due volte**, con e senza i passaggi da template: la differenza misura quanto dell'inclusività apparente è prodotto regionale;
2. la **mappa dei template** è un reperto in sé. Se il capitolo sulla disabilità di un intero gruppo regionale è lo stesso paragrafo, allora l'inclusività di quei piani è una decisione presa in un ufficio regionale, e il dato va raccontato così.

*Precedente già accertato in Fase 1:* il capitolo sulla partecipazione del piano di Ancona è **testo normativo di indirizzo** (art. 18 c.2 D.Lgs. 1/2018, D.G.R. Marche 35/2024) che descrive come i Comuni *dovrebbero* organizzare il percorso partecipativo, senza dichiarare che sia stato svolto. Codificato 0 in Fase 1 per questo. In Fase 2 lo stesso paragrafo si ritroverà presumibilmente in tutti i capoluoghi marchigiani: è il test della regola.

### F3 — Soggetto o destinatario: la distinzione che attraversa la ricerca

Il modello **assistenziale** tratta la persona con disabilità come oggetto di soccorso; il modello **partecipativo** come soggetto di decisione e di autoprotezione. La Fase 1 ha già applicato questa distinzione alle esercitazioni (§3, regola v1.2: partecipare alla progettazione vale 3, essere evacuati come soggetti vale al massimo 2) e l'ha trovata nei materiali: «dove i materiali nominano le persone con disabilità, le nominano come **oggetto dell'aiuto altrui**» (`RISULTATI_fase1.md`).

In Fase 2 diventa una variabile a sé, `orientamento_misure`, codificata sul **lessico e sulla sintassi** delle misure:
- **assistenziale**: la persona è complemento oggetto — «aiuta i disabili e gli anziani del tuo edificio», «soccorso alle persone non autosufficienti», «trasporto degli invalidi»;
- **autoprotettivo**: la persona è soggetto e destinataria di informazione — «se usi una carrozzina, prepara…», istruzioni rivolte alla persona stessa;
- **partecipativo**: la persona concorre a decidere — piani individuali co-progettati, rappresentanza negli organismi.

Si codifica il **prevalente** e si registra la presenza di ciascuno. È la variabile che consente di dire qualcosa di non ovvio: un piano può avere molte misure e un orientamento interamente assistenziale, e questo non è un punteggio alto.

---

## 5. Dizionario dei campi

### 5.1 Eleggibilità e fonte

| Campo | Valori |
|---|---|
| `fase2_eleggibile` | `si` / `no_non_pubblicato` / `no_non_estraibile` / `no_parziale` |
| `fonte_contenuto` | `piano_completo` / `piano_parziale` / `dispositivo_delibera` / `estratto` |
| `pagine_totali` · `caratteri_estratti` | interi, dallo script |
| `sezioni_pertinenti` | lista `{titolo, pagina_inizio, pagina_fine}` |

### 5.2 I quattro obiettivi del decreto — **verificati sul §1, 23/10/2026**

Il §1 *Obiettivi della pianificazione* ne elenca **quattro, e solo quattro**. La bozza li aveva
indovinati tutti; la verifica ne corregge la denominazione del primo, che è più largo di come lo
chiamavamo. Scala 0-3 per ciascuno (§6), più evidenza e riferimento di pagina.

| Campo | Obiettivo, nei termini del decreto |
|---|---|
| `ob_accessibilita_informazioni` | «*l'accessibilità dei contenuti del piano di protezione civile **e delle informazioni alla popolazione in ordinario e in fase di emergenza**, affinché siano adottati i comportamenti corretti da parte della popolazione*» |
| `ob_applicabilita_misure` | «*l'applicabilità delle misure di tutela della popolazione previste nei piani di protezione civile alle persone con specifiche necessità*» |
| `ob_sistemazione_alloggiativa` | «*l'adeguata sistemazione alloggiativa per le persone con specifiche necessità, nel caso si renda necessario il trasferimento della popolazione di un territorio colpito da un evento calamitoso*» |
| `ob_continuita_terapeutica` | «*la continuità o il ripristino di protocolli terapeutici e/o riabilitativi*» |

⚠️ **Il primo obiettivo ha due oggetti, non uno**: i contenuti *del piano* e le informazioni *alla
popolazione*, le seconde in ordinario **e** in emergenza. Un piano accessibile che non comunica
nulla alla popolazione soddisfa metà dell'obiettivo, e la codifica deve poterlo dire: si codifica
l'obiettivo sul minore dei due — R9 della Fase 1, conservatività — annotando quale dei due manca.

### 5.3 I requisiti operativi — **rinumerati sull'articolato reale, 23/10/2026**

⚠️ **La verifica ha spostato più di quanto confermasse.** La bozza elencava otto requisiti ricavati
da un piano di lavoro e da D.G.R. regionali, senza aprire il decreto. Sull'articolato reale: sei
sono veri e vanno rinominati o precisati, uno si sdoppia, **uno non esiste**.

| Campo | § del decreto | Requisito, e che cosa lo rende graduabile |
|---|---|---|
| `req_coordinamento` | **2.1.2** | «*Il Sindaco provvede alla costituzione di un coordinamento locale*» nell'ambito della funzione di supporto sanità e assistenza sociale del COC. ⚠️ Il decreto **ne nomina la composizione, in cinque voci**: servizio sanitario territoriale; servizi sociali dei Comuni; Enti del Terzo Settore e volontariato socioassistenziale e di protezione civile; **associazioni di rappresentanza delle persone con disabilità**; medici di medicina generale e pediatri di libera scelta. Il requisito si gradua su **quante delle cinque il piano nomina**, non sulla sola esistenza del coordinamento. Si incrocia con `coordinamento_locale` della Fase 1: lì misurato come fatto pubblico, qui come previsione del piano, e **la divergenza fra i due è informativa** |
| `req_reti_supporto` | **2.1.3** | ⚠️ **Rinominato**: il decreto le chiama «*reti di supporto*», non «reti di prossimità» — la prossimità è l'*ambito* in cui si organizzano, «*quartiere, municipio, ambito*». «*La rete di supporto costituisce il punto di riferimento per la verifica delle condizioni e la valutazione delle prime necessità assistenziali in caso di evento calamitoso*» |
| `req_dati` | **2.2** | ⚠️ **La distinzione aggregato/personale è nel testo alla lettera**, e la bozza aveva ragione: «*In fase di pianificazione dell'attività, si ritiene possibile effettuare attività di trattamento del dato personale (anche particolare) in forma anonima, potendosi utilizzare dati meramente numerici e non anagrafici e formule generiche (es. soggetti non deambulanti) funzionali a tale fase, senza specificazioni in merito a patologie*», mentre «*in una eventuale fase emergenziale, potranno essere integrati con dati personali anche particolari*». Il requisito comprende l'**auto segnalazione**, che il §2.2 nomina come via di individuazione. Un piano che tratta dati nominativi in pianificazione **non è conforme**: è un reperto, e si annota |
| `req_censimento_risorse` | **2.3** | Tre categorie che il decreto dichiara necessarie — strutture sociosanitarie con «*capacità di accoglienza di persone con elevata e molto elevata intensità di sostegno*»; strutture alberghiere, campeggi e villaggi turistici «*privi di barriere architettoniche utilizzabili come alloggio provvisorio di emergenza*»; mezzi di trasporto accessibili con ente di provenienza, capacità e personale addetto — più una consigliata, le professionalità socioassistenziali reperibili sul territorio. Si gradua sulle tre necessarie. ⚠️ Da non confondere con il censimento delle **persone** (`censimento_persone`, Fase 1): sono due requisiti distinti e qui si misura il primo |
| `req_informazione_sul_piano` | **2.4** | ⚠️ **Nuovo, per sdoppiamento**: il §2.4 non è il piano di comunicazione, è la **diffusione del piano stesso**, che «*per essere noto alla popolazione interessata deve essere diffuso nelle forme più efficaci*». Il decreto elenca le forme: incontri con la popolazione, pubblicazione online, prodotti specifici per le scuole, presentazioni pubbliche, pubblicazioni dedicate, **segnaletica che indichi le aree di emergenza**. È anche **l'ancoraggio normativo del nostro §5.5**: il decreto rinvia alle *Linee guida sull'accessibilità degli strumenti informatici del 10 gennaio 2020* e alla *legge n. 4 del 9 gennaio 2004*, e prescrive che «*le immagini devono essere descritte con un'alternativa testuale, i video sottotitolati, gli allegati devono essere riportati in un formato accessibile*» e che il piano sia «*facilmente rintracciabile e identificabile, possibilmente raggiungibile dall'home page del sito web istituzionale*» |
| `req_piano_comunicazione` | **3.1-3.2** | ⚠️ **L'altra metà dello sdoppiamento**: la comunicazione in ordinario e in emergenza, che «*è opportuno […] sia pianificata nel dettaglio; quindi, descritta in un **documento specifico** che ne chiarisca fasi e azioni*». Il requisito è soddisfatto in pieno solo da un documento dedicato, non da un paragrafo che ne dichiara l'intenzione |
| `req_formazione_esercitazioni` | **2.5.1-2.5.2** | Confermato, e in due parti distinte: percorsi formativi che prevedano «*uno spazio dedicato ai temi della disabilità e dell'inclusione sociale, nonché la trattazione dei contenuti etici e giuridici*», con formatori cercati «*nell'ambito dell'associazionismo di rappresentanza delle persone con disabilità*», ed esercitazioni che considerino «*anche le tematiche del presente documento*». Si applica F3: **partecipare o esserne oggetto** |
| `req_valutazione_necessita` | **4** | ⚠️ **Riformulato, e la bozza lo aveva sbagliato.** Il §4 **non chiede che il piano contenga la scheda SVEI**: chiede che «*si devono realizzare dei presidi dei servizi sociosanitari competenti per territorio (infermieri delle Aziende Sanitarie Locali dedicati ai servizi domiciliari, assistenti sociali) **nelle aree di emergenza** per la valutazione sistematica delle priorità e delle modalità di sostegno*», e **rinvia** alla direttiva PCM 7 gennaio 2019 per la SVEI. Il nome SVEI compare tre volte in tutto il decreto: due nel titolo della direttiva 2019 citata, una nel glossario. Il requisito è il **presidio di valutazione**; la menzione della scheda è *uno* degli indicatori, non il requisito |

⚠️ **`req_evacuazioni_preventive` è stato eliminato: non è nel decreto.** La radice «evacuaz» compare
**una volta sola** in tutto il testo, al §2.4, e non come requisito di pianificazione ma come
contenuto da comunicare: «*favorendo la conoscenza dei rischi e delle risorse presenti sul
territorio, delle procedure da adottare in caso di evacuazione dalle proprie abitazioni*». Le
evacuazioni preventive sono un tema reale della pianificazione di protezione civile, ma **non di
questo atto**, e misurarle come requisito delle Indicazioni 2025 avrebbe attribuito ai comuni
l'inadempienza a una prescrizione inesistente. È l'errore che la Fase 1 chiama R2 — non si
inferisce — applicato allo strumento invece che al dato. Se il tema interessa, va misurato come
**variabile descrittiva** dichiarata extra-decreto, mai come requisito.

### 5.3-bis Correzione al §5.4-bis: la tassonomia è aperta, e il decreto lo dice

La verifica conferma **che entrambi gli elenchi dei tipi di disabilità esistono alla lettera**, ma
corregge dove stanno e, soprattutto, che cosa sono.

**Dove stanno.** Il §5.4-bis attribuisce l'elenco in cinque voci al «§2.1»: è sbagliato. Sta nella
**premessa non numerata** del documento — la sezione che ne dichiara lo scopo, prima del §1
*Obiettivi* — e non in un paragrafo sulle attività. L'elenco in quattro voci, «*tipologia di
disabilità (motoria, sensoriale - visiva, uditiva-, cognitiva, intellettiva e psichica)*», sta
correttamente al **§2.2**, fra le informazioni di base da acquisire.

⚠️ **Che cosa sono, ed è qui l'errore che conta.** Il §5.4-bis scrive: «*la tassonomia non è
nostra: le Indicazioni 2025 la danno due volte, e chiusa*». **Il decreto dice l'opposto**, e lo dice
due volte attorno all'elenco stesso:

> «*non è possibile definire in modo schematico a priori categorie di popolazione che per diverse
> ragioni sono più suscettibili alle conseguenze di un evento calamitoso*»

e, subito dopo l'elenco:

> «*La casistica riportata non intende esaurire la complessità legata alla vulnerabilità in
> emergenza, che dipende dal contesto, e che pertanto richiede l'approfondimento in loco*»

**La tassonomia è dichiaratamente aperta.** Per la codifica cambia poco — i cinque campi
`tipo_*` restano, perché sono le categorie che il decreto nomina e sulle quali attacca le misure —
ma per l'interpretazione cambia molto: **un piano che nomina categorie che il decreto non elenca
non si allontana dalla norma, la segue.** I cinque campi misurano la copertura delle categorie
nominate dall'atto, non l'esaustività del piano, e un campo aggiuntivo in forma libera
(`tipi_ulteriori`) registra le categorie che il piano aggiunge: sono un **indizio di
approfondimento in loco**, cioè esattamente ciò che la premessa chiede, e vanno lette in positivo.

*Perché l'errore era inevitabile e perché va a verbale:* il §5.4-bis è stato scritto in una
sessione senza rete, citando l'elenco da un piano di lavoro interno. L'elenco era giusto; la
qualifica «chiusa» era nostra, e il decreto la contraddice nella riga precedente. È la terza volta
in questo progetto che una citazione presa da un nostro documento invece che dalla fonte ribalta
il senso della fonte — v1.25 su Trieste, v1.27 sul colophon, e questa.

### 5.4 Comunicazione accessibile — dettaglio per formato

Un campo per formato, perché aggregarli perde l'informazione che conta: `fmt_lis` · `fmt_sottotitoli` · `fmt_caa` · `fmt_easy_to_read` · `fmt_braille` · `fmt_lingua_straniera` · `fmt_pittogrammi`.

Valori: `prescritto_attuato` / `prescritto` / `previsto_futuro` / `assente` / `nr` (applicazione di F1).

### 5.4-bis I cinque tipi di disabilità, e la misura che la norma attacca a ciascuno

*Aggiunto il 18/10/2026. Nasce da una domanda — «non sarebbe il caso di inserire tipi specifici di disabilità?» — e dalla voce 16 dei difetti.*

**La tassonomia non è nostra: le Indicazioni 2025 la danno due volte, e chiusa.** Al §2.1, fra le condizioni da considerare nella pianificazione:

> «persone con: − disabilità **motoria**; − disabilità **sensoriale** (visiva, uditiva); − disabilità **intellettiva e psichica**; − **patologie con effetti invalidanti**; − condizioni che richiedono specifico **supporto di tipo assistenziale, sanitario, tecnologico**»

e al §2.2, fra le informazioni di base da acquisire: «*tipologia di disabilità (motoria, sensoriale - visiva, uditiva-, cognitiva, intellettiva e psichica)*».

Un campo per tipo — `tipo_motoria` · `tipo_uditiva` · `tipo_visiva` · `tipo_intellettiva` · `tipo_sanitaria` — con i valori del §6. **Aggregarli perde l'informazione che conta**, per la stessa ragione del §5.4: un piano che scrive «i disabili» e chiude la questione non è distinguibile, su un campo aggregato, da uno che nomina i cinque tipi uno per uno.

**E la norma non si limita a elencare i tipi: a ciascuno attacca la misura che gli serve.** Sono due domande distinte, e vanno codificate separatamente:

| Tipo | Misura che il testo delle Indicazioni gli associa |
|---|---|
| uditiva | «*invio di sms o avvisi testuali alle persone con disabilità uditiva/sorde*»; interpreti LIS/LIS tattile; «*app dedicate che non prevedono notifiche sonore*» |
| visiva | «*attivazione di un segnale sonoro per le persone con disabilità visiva*»; «*per le persone cieche sarà importante ricevere un segnale sonoro che sia riconoscibile*»; braille |
| intellettiva e cognitiva | CAA; «*linguaggio "Easy to read"*»; «*identificazione delle figure di prossimità in grado di supportare le persone con disabilità (in particolare con disabilità intellettive)*» |
| motoria | «*conoscere la localizzazione della persona con disabilità motoria*»; «*mezzi idonei al trasporto […] privi di barriere architettoniche*»; «*servizi igienici accessibili*» |
| supporto sanitario/tecnologico | «*fornitura e/o il funzionamento di apparecchiature elettromedicali a supporto delle funzioni vitali*»; «*farmaci salvavita*»; continuità terapeutica |

⚠️ **Nominare il gruppo e dargli il canale sono due cose diverse, e l'incrocio fra le due è il risultato.** «LIS: 2 comuni» non si interpreta senza sapere quanti comuni nominano le persone sorde: se nessuno le nomina, il dato dice che il gruppo è assente dal piano; se molti le nominano e due sole prevedono la LIS, dice che il gruppo è nominato e lasciato senza canale. Sono due reperti diversi, e solo il secondo è un'inadempienza alla prescrizione.

**`lessico_datato`** (`si` / `no` + i termini trovati): «handicappati», «sordomuti», «minorati», «invalidi», «portatori di handicap», «diversamente abili». Si raccorda a `lessico_usato` del §5.6 — misura l'aggiornamento del documento, non la qualità della misura, e **non va usato per abbassare un codice della scala del §6**.

### 5.5 Accessibilità del documento stesso

**Misurabile automaticamente, e potenzialmente il risultato più efficace del paper:** quanto è accessibile il documento che pianifica l'inclusione.

| Campo | Valori | Come si rileva |
|---|---|---|
| `doc_pdf_taggato` | `si` / `no` / `nd` | struttura `/StructTreeRoot` |
| `doc_testo_estraibile` | `si` / `parziale` / `no_scansione` | rapporto caratteri/pagina |
| `doc_lingua_dichiarata` | `si` / `no` | metadato `/Lang` |
| `doc_titolo_metadato` | `si` / `no` | |
| `doc_alt_immagini` | `nessuna` / `parziale` / `completa` / `nd` | testo alternativo delle figure |
| `doc_versione_accessibile` | `si` / `no` | esiste una versione in easy-to-read, HTML o altro formato accessibile |
| `doc_peso_mb` | reale | un PDF da 50 MB (Ancona) è una barriera di fatto su connessione lenta |

### 5.6 Orientamento, template, rinvii

| Campo | Valori |
|---|---|
| `orientamento_misure` | `assistenziale` / `autoprotettivo` / `partecipativo` / `misto` / `nessuna_misura` |
| `orientamento_presenze` | multi-valore |
| `testo_da_template` | `si` / `no` / `parziale` |
| `template_comuni_condivisi` | lista di `id_comune` che condividono il testo |
| `template_similarita_max` | reale 0-1 |
| `misure_rinviate` | `si` / `no` + citazione |
| `lessico_usato` | multi-valore: `persone_con_disabilita` / `disabili` / `invalidi` / `portatori_handicap` / `fragili` / `non_autosufficienti` / `specifiche_necessita` — **il lessico datato è un indicatore in sé** |

### 5.7 Qualità

`confidenza` · `ostacoli_tecnici` · `data_accesso` · `note` · `coder` · `citazioni` (lista `{campo, pagina, testo}`)

---

## 6. Scala dei requisiti

Unica scala 0-3 per tutti i requisiti e gli obiettivi, per rendere i punteggi sommabili e confrontabili.

| Codice | Etichetta | Criterio |
|---|---|---|
| **0** | assente | il piano è stato letto e non contiene nulla sul requisito |
| **1** | enunciato | il requisito è nominato come principio o obiettivo, senza misura operativa: nessun soggetto responsabile, nessuna procedura, nessuna risorsa |
| **2** | operativo | misura con **soggetto responsabile** e **procedura**: chi fa che cosa |
| **3** | operativo e verificabile | come 2, più almeno uno fra: tempi, risorse dedicate, indicatore, procedura di aggiornamento, allegato attuativo |

**Il gradino fra 1 e 2 è il discriminante del paper**: separa l'adempimento formale dalla pianificazione. Va documentato con la citazione, e nel dubbio si applica R9 e si scende.

**Il codice 0 richiede che il piano sia stato letto per intero** sulle sezioni pertinenti. Se la lettura è parziale si usa `nr`, non 0. È la trasposizione della distinzione fra assenza documentata e assenza osservata del §3 della Fase 1.

---

## 7. Lista nera dei falsi positivi — prime voci

Da riempire col pilota. Quelle che la Fase 1 permette già di prevedere:

| Trappola | Perché non vale |
|---|---|
| Capitolo sulla partecipazione che è **testo normativo di indirizzo** | descrive come si *dovrebbe* fare, non che cosa si è fatto. Caso d'origine: Ancona |
| «Misure da definire in coordinamento con le associazioni» | rinvio, non misura: F1 |
| Funzione di supporto del COC **rinominata** senza che cambi il contenuto | la D.G.R. marchigiana chiede di rinominare la funzione in «assistenza socio-sanitaria e disabilità»: la rinomina da sola è codice 1, non 2 |
| Elenco nominativo allegato **senza** procedura d'uso, aggiornamento e protezione | il censimento esiste ma non è una misura: e va trattato secondo il §6 etico |
| «Aiuta i disabili e gli anziani del tuo edificio» | misura assistenziale rivolta a terzi: non è informazione accessibile alla persona. F3 |
| Allegato «Informazione alla popolazione» standard del template regionale | adempimento formale: F2, e corrisponde all'esclusione già fissata nel §2.5 della Fase 1 |
| Richiamo alle Indicazioni operative 2025 in bibliografia o nelle premesse | citare l'atto non è recepirlo. Serve la misura |

---

## 8. Protocollo di lettura

1. **Lo script prima dell'agente.** Estrazione del testo, indice, conteggio pagine, metadati di accessibilità (§5.5) e ricerca dei termini chiave con numero di pagina. L'agente riceve **l'indice più i passaggi pertinenti con il loro contesto**, non 500 pagine: è l'unico modo per avere citazioni con riferimento di pagina e per non sprecare contesto.
2. **Termini di ricerca:** `disabil*`, `fragil*`, `non autosufficien*`, `specifiche necessità`, `inclusiv*`, `anzian*`, `minor*`, `LIS`, `lingua dei segni`, `easy to read`, `CAA`, `braille`, `sottotitol*`, `accessibil*`, `barriere architettoniche`, `SVEI`, `continuità terapeutica`, `evacuazione preventiva`, `rete di prossimità`, `invalid*`, `portatori di handicap`.
   ⚠️ Il §7.6 della Fase 1 avverte che `vulnerabil*` e `accessibil*` in questi documenti significano quasi sempre altro — proprietà strutturale degli edifici e raggiungibilità viaria. Vanno letti nel contesto, non contati.
3. **Mappa dei template (F2) prima della codifica**, non dopo: la similarità si calcola fra i piani della stessa regione, quindi serve avere il gruppo regionale completo.
4. **Elenchi di dati personali:** quando la ricerca dei termini individua una sezione che è un elenco nominativo, lo script **non ne estrae il testo**, registra solo posizione, titolo e categorie di dati dichiarate nell'intestazione. L'agente non la riceve.
5. **Due codificatori su un campione, come in Fase 1**, con la stessa regola del modello diverso: la scala 0-3 del §6 è più interpretativa di quelle della Fase 1 e il kappa qui serve più che altrove.

---

## 9. Che cosa serve decidere prima del pilota

1. ~~**Rileggere il decreto** e numerare i requisiti sull’articolato reale.~~ **Fatto il 23/10/2026.** Esito: i quattro obiettivi del §5.2 confermati alla lettera; dei requisiti del §5.3, sei rinominati o precisati, uno sdoppiato (§2.4 diffusione del piano ≠ §3 piano di comunicazione), **uno eliminato perché non esiste nel decreto** (`req_evacuazioni_preventive`). Corretta al §5.3-bis la qualifica «chiusa» della tassonomia dei tipi di disabilità: il decreto la dichiara non esaustiva.
2. **Il punteggio aggregato**: somma semplice dei requisiti, media, o indice pesato? Un indice pesato richiede di giustificare i pesi, e la letteratura non ne offre di consolidati. *Proposta:* pubblicare la **somma non pesata** come misura principale, con i profili per requisito a fianco, e il punteggio al netto dei template (F2) come misura di robustezza.
3. **Il campione.** Leggere 100+ piani interi è un lavoro diverso dalla Fase 1. *Proposta:* pilota su 8-10 piani scelti per massima varianza — i 5 capoluoghi marchigiani (quasi-esperimento), i piani post-decreto, e 2-3 pre-decreto come controllo — poi decidere se scalare a tutti gli eleggibili o a un campione stratificato.
4. **Accesso civico**, già aperto nella Fase 1 (`valutazione_critica.md`): per i comuni `attestato_non_pubblicato` è l'unica via al contenuto, e trasformerebbe un'esclusione in un dato. Decisione da prendere con l'utente.
