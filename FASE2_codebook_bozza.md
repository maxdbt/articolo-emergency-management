# Codebook della Fase 2 — BOZZA
### Valutazione del contenuto dei piani rispetto alle Indicazioni operative 2025

**Versione 0.7 — BOZZA, non congelata** · 12 ottobre 2026; decreto verificato il 23 ottobre; pilota su 10 piani il 24 ottobre, 29 comuni codificati e riapertura degli undici codici aperti il 26 ottobre; §6 riscritto a condizioni verificabili il 30 ottobre, dopo che la doppia codifica cieca sullo strumento v0.3 non ha superato il proprio cancello; **v0.5 lo stesso giorno, perché la v0.4 applicata ai 29 comuni ha fatto collassare la scala a una costante**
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

### 5.3-ter ⚠️ `req_caregiver`: chi assiste la persona — **requisito nuovo, 31 ottobre 2026**

*Aggiunto perché la quarta domanda della ricerca — «**i caregiver sono formati o attrezzati per
soccorrere persone con disabilità?**» — oggi **non è misurata da nulla**. La parola «caregiver»
compare **zero volte** in entrambi i codebook.*

`req_formazione_esercitazioni` non la copre: misura la formazione **del sistema di protezione
civile** prescritta dai §2.5.1-2.5.2, cioè di operatori e volontari. La formazione di un
familiare o di un assistente personale è un'altra cosa, e nessun campo la vedeva.

| Campo | Che cosa misura |
|---|---|
| `req_caregiver` | se il piano preveda qualcosa **per chi assiste** la persona con specifiche necessità: formazione, dotazione, istruzioni operative, inserimento nelle procedure di evacuazione, canale di contatto dedicato |

Si gradua con i quattro test del §6.3 come ogni altro requisito. Il «gruppo» del Test A, qui,
sono **le persone che assistono**: il requisito è soddisfatto quando il piano le nomina come
destinatarie di qualcosa, non quando nomina la persona assistita.

#### ⚠️ Chi conta come caregiver, e chi è invece una risorsa già misurata

| | |
|---|---|
| **Contano** | i **caregiver familiari** e gli **assistenti personali**: chi assiste in forza di un legame o di un rapporto privato |
| **Non contano** | gli **operatori socioassistenziali professionali**, che il §2.3 del decreto nomina fra le *risorse da censire* e che `req_censimento_risorse` già misura. Contarli qui conterebbe due volte lo stesso fatto |

#### ⚠️⚠️ L'onere rovesciato vale 0, non 1 — ed è il punto che rende il campo utilizzabile

Il §7.4 registra la classe: i piani che scrivono «*se sei una persona con disabilità, **crea una
rete di supporto** che possa aiutarti in caso di emergenza*», «*chiedi al Comune o a
un'associazione locale*».

> **Un testo che rovescia l'onere sulla persona assistita, o su chi la assiste, NON prevede nulla
> per chi assiste: vale 0** su questo requisito, e si registra `orientamento_misure =
> autoprotettivo`.

*Perché è decisivo.* Il §2.1.3 del decreto mette lo sviluppo delle **reti di supporto in capo al
Comune**. Quei piani lo mettono in capo alla persona. Un campo sui caregiver che contasse «crea
una rete di supporto» come una previsione **misurerebbe come adempimento il suo esatto
contrario**, e sarebbe il falso positivo più grave che questo strumento potrebbe avere, perché
premierebbe i piani che si sono spogliati del compito.

⚠️⚠️ **CORREZIONE DEL 10/11/2026: il requisito È nel decreto, e la v0.6 diceva il contrario.**
La v0.6 lo dichiarava «variabile extra-decreto» e lo teneva **fuori dalla somma**. È falso, e
l'errore sottostimava ogni comune. La sessione di integrazione l'ha segnalato e l'ho **verificato
sul PDF** in `bibliografia/fonti/`: «caregiver» compare **sei volte**, in quattro disposizioni, e
una di esse è una **definizione nel glossario**.

| dove | che cosa dice |
|---|---|
| **glossario** | «*Ai sensi dell'articolo 1, comma 255 della Legge 27 dicembre 2017, n. 205, si definisce **caregiver familiare** la persona che assiste e si prende cura del coniuge, dell'altra parte…*» |
| **tassonomia dei bisogni** | fra le necessità da rilevare: «*necessità di persona di supporto (c.d. "caregiver")*» |
| **§2.5, formazione** | «*includendo direttamente le persone con specifiche necessità **e le loro famiglie o caregiver***» |
| **§4** | «*I medici curanti […], i "caregivers", le famiglie e gli stessi soggetti con specifiche necessità **devono prendere parte**…*» |
| **§2.1.2 / §2.1.3** | la vulnerabilità è definita come minore «*probabilità di autonomia (diretta o tramite **caregiver** o supporto familiare)*» |

> **`req_caregiver` entra nella somma dei requisiti**, come ogni altro, e **non** si dichiara
> extra-decreto. La somma passa da otto a **nove** requisiti.

⚠️ **E una sovrapposizione da dichiarare, che nasce dal §2.5.** La formazione prescritta dal
decreto comprende **sia** il sistema di protezione civile **sia** le famiglie e i caregiver:
`req_formazione_esercitazioni` e `req_caregiver` misurano quindi due metà della stessa
disposizione, non due disposizioni diverse. Non si fondono — la domanda di ricerca le tiene
distinte, e `req_formazione_esercitazioni` è la variabile peggio misurata che abbiamo — ma nel
paper va detto che **una previsione di formazione rivolta alle famiglie alza entrambi i campi**,
e che la somma la conta due volte.

⚠️ **La correzione non impone ricodifica.** Non cambia nessun codice: cambia che cosa si somma, e
le somme si ricalcolano dai record. È il tipo di errore peggiore da trovare tardi e il più facile
da correggere.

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

## 6. Scala dei requisiti — **riscritta a condizioni verificabili, 30 ottobre 2026**

Unica scala 0-3 per tutti i requisiti e gli obiettivi, per rendere i punteggi sommabili e confrontabili.

> ⚠️ **Perché questa sezione è stata riscritta, e su quale lettura.** La v0.3 definiva il codice 2
> come «misura con **soggetto responsabile** e **procedura**: chi fa che cosa». Messa alla prova
> — dodici comuni, tre codificatori indipendenti e ciechi — **quella frase non si è riprodotta**:
> accordo esatto sul confine 1/2 **0,306** contro una soglia dichiarata di 0,60, e su
> `req_formazione_esercitazioni` accordo esatto **0,000** su dodici comuni. Il disaccordo non era
> casuale: l'autore del codebook codificava 2 dove i tre codificatori codificavano 1 in **38 casi
> contro 7**, e dove l'autore ha assegnato 3 quattordici volte **nessuno dei tre ha mai
> assegnato 3**.
>
> La scala è stata riscritta **ancorandola alla loro lettura, non a quella dell'autore**, e la
> ragione è metodologica e non diplomatica: tre applicazioni indipendenti dello stesso testo
> sono la prova di come quel testo funziona, mentre la lettura di chi l'ha scritto è il modo in
> cui *intendeva* che funzionasse. In una misura che deve resistere a un revisore conta la prima.
> Le condizioni che seguono sono ricavate dai campi `motivo` di quei dodici record: non sono una
> nuova teoria della scala, sono la trascrizione in regole di ciò che tre lettori hanno fatto.
>
> *Verbale in `log/arbitraggio.md`, sezione «Fase A»; rapporto in `log/fase2_affidabilita_v03.md`.*

### 6.1 ⚠️ La domanda che precede la scala: pertinenza

**Prima di graduare, si verifica che ci sia qualcosa da graduare.** È il cambiamento che pesa
più di tutti gli altri insieme, e spiega da solo la direzione del disaccordo.

> **Un requisito si misura sulla dimensione delle *specifiche necessità*, non sulla capacità
> generica del comune.** Una misura ben costruita, con ufficio nominato, fasi e canali, che non
> nomina mai le persone con specifiche necessità né alcuno dei gruppi del §5.4-bis **come
> destinatarie di quella misura**, **non concorre al codice: vale 0.**

⚠️ **E «vale 0» è una correzione alla v0.4, che diceva «al massimo 1» e ha fatto collassare la
scala.** La v0.4 è stata applicata ai 29 comuni e il risultato è stato che **137 codici su 168
sono finiti a 1, l'82%**: due codificatori indipendenti hanno segnalato, come primo punto delle
rispettive liste, che questa frase contraddiceva il §6.2 e che un capitolo generico di
esercitazioni o di diffusione «gonfia tutte le somme di circa 3-4 punti rispetto a una lettura
che desse 0». Una variabile che prende un solo valore su quattro casi su cinque non porta
informazione: la v0.4 ha sostituito un problema al confine 1/2 con una costante, che è peggio.

> **La scala è monotona nel *recepimento*, non nella qualità della pianificazione:**
> **0** = il piano non fa nulla per questa popolazione su questo requisito — anche se fa
> benissimo la cosa generica; **1** = la nomina e non provvede; **2** = provvede; **3** =
> provvede e si dà il modo di verificarlo.

*Perché 0 e non 1.* La domanda della ricerca è *quanti piani includono misure per le persone con
specifiche necessità*. Un capitolo di esercitazioni che non le menziona **non include una misura
per loro**, e contarlo come 1 mette nella stessa casella due piani che si comportano in modo
opposto — quello che le nomina senza provvedere e quello che non le ha pensate — svuotando il
codice 1 di significato. Il codice 1 deve restare l'adempimento formale: il piano che le nomina.

⚠️ **E la capacità generica non si perde, si dichiara a parte.** Che un comune abbia un piano di
comunicazione eccellente e non vi nomini mai questa popolazione **è un reperto forte**, e merita
un campo proprio invece di contaminare la variabile dipendente: `misure_generiche_su_requisiti`,
un intero da 0 a 8, conta su quanti requisiti il piano ha una misura dello stesso tipo, ben
costruita e generica. Permette di dire nel paper *«in N comuni la capacità c'è e la popolazione
non è nominata»*, che è un'affermazione diversa e più interessante di un punteggio medio più
alto.

*Perché.* Il decreto del 10 marzo 2025 è un atto su quella popolazione. Un piano di comunicazione
esemplare che non la nomina non recepisce il decreto: ha una buona comunicazione. Graduarlo a 2
misurerebbe la qualità generale della pianificazione comunale — che è una cosa reale e
interessante, e **non è la variabile di questa ricerca**.

*Come si applica.* La citazione che giustifica un codice ≥ 2 deve contenere, **nello stesso passo
o nella stessa tabella di funzione**, sia la misura sia il riferimento alle persone con specifiche
necessità. Un riferimento che sta in un capitolo diverso non salda la misura al gruppo: in quel
caso il piano nomina il gruppo *e* ha la misura, e sono due fatti separati — codice 1, e lo scarto
si annota, perché è un reperto.

⚠️ **E il verso opposto, da non dimenticare:** nominare il gruppo senza misura è **1**, non 0. Il
codice 0 è riservato al piano che non contiene nulla, né gruppo né misura (§6.2).

### 6.1-bis Quali espressioni contano come «il gruppo»

*Deciso il 31 ottobre 2026. **È la decisione più pesante del §6:** da quando una misura
generica vale 0 (§6.1), è questa lista che determina se un passo entri o no nella misura. Il
motivo e il caso d'origine sono nel registro del §10.*

Un'espressione conta come **nominare il gruppo** quando denota una **condizione della persona
che genera una necessità specifica**:

- le formule del decreto: «persone con specifiche necessità», «esigenze specifiche»;
- la disabilità, in qualunque forma, compreso il lessico datato del §5.6 — che vale come
  menzione e si annota come lessico;
- **«non autosufficienti», «non deambulanti», «allettati», «persone con ridotta autonomia»**;
- le condizioni sensoriali, intellettive e sanitarie, nominate o descritte;
- ⚠️ **«fragilità sociale» riferita alle persone** *(aggiunto il 10/11/2026, verificato sul PDF
  del decreto).* La locuzione è nel decreto, **una volta**, e sta nella clausola di apertura che
  il decreto riprende dall'art. 12 del Codice di protezione civile: «*garantendo l'effettività
  delle funzioni da svolgere con particolare riguardo alle persone in condizioni di fragilità
  sociale e con disabilità*». Conta **la locuzione intera**, non la radice `fragil*` da sola, che
  il §7.2 registra fra i falsi positivi.
  ⚠️ **Ma è anche la formula che i comuni ricopiano dalle premesse di legge**, e il §7.1 resta in
  vigore: la citazione non squalifica e **non basta**. Un piano che la riporta nelle premesse ha
  nominato il gruppo — codice **1** — e non ha una misura. Sono i due casi, accertati in Fase 1,
  di atti che citano l'art. 12 e non consultano nessuno.
- ⚠️ **«minori» e «anziani».** Il §5.3-bis stabilisce che la tassonomia del decreto è **aperta**
  e che il decreto lo dichiara: sono popolazioni con necessità specifiche nel senso dell'atto. *Il
  caso che ha reso necessaria questa riga è nel registro del §10.*

**Non contano:**

| espressione | perché |
|---|---|
| «vulnerabilità», «elementi vulnerabili» | in questi documenti è quasi sempre una proprietà **strutturale degli edifici** (§7.2, e il §7.6 del codebook di Fase 1). Conta solo quando il contesto riguarda inequivocabilmente le persone |
| «popolazione», «cittadini», «utenza», «soggetti interessati» | sono tutti, quindi non sono nessuno |
| «fragilità» riferita al **territorio** o alla **rete** | è geologia o infrastruttura |

⚠️ **E la condizione che fa il lavoro vero resta quella del §6.1:** l'etichetta deve designare
**il destinatario di quella misura**, non comparire in un elenco di categorie di rischio in un
capitolo diverso. Un piano che elenca «anziani, minori, disabili» fra le categorie e poi non li
nomina più in nessuna procedura ha nominato il gruppo — codice **1** — e non ha una misura.

#### Che cosa NON popola i campi `tipo_*`

⚠️ **Un'etichetta larga non si distribuisce fra i tipi.** «Disabili», «fragili», «non
autosufficienti» non dicono *quale* tipo, e assegnarli a `tipo_motoria` e `tipo_sanitaria` «per
prudenza» **inventa un dato**: si
affermerebbe che il piano ha pensato alle persone sorde quando ha scritto «i disabili». I `tipo_*`
si valorizzano **solo** quando il tipo è identificabile dal testo.

Il segnale «il piano nomina il gruppo» non va perduto: lo porta il codice **1** dei requisiti.

### 6.2 Il codice 0, e quando invece vale `nr`

Il codice **0** dice che il piano **è stato letto** e non contiene nulla sul requisito **per
questa popolazione**: né una misura rivolta a loro, né il gruppo nominato in relazione a quel
requisito.

⚠️ **Una misura generica dello stesso tipo non toglie lo 0** (§6.1): un capitolo di esercitazioni
che non nomina la disabilità lascia `req_formazione_esercitazioni` a **0**, e l'esistenza del
capitolo si registra in `misure_generiche_su_requisiti` e in `note`. È la correzione che la v0.5
porta, e il §6.6f è allineato: il piano di comunicazione generico vale **0**, non 1.

**Lo 0 richiede che la sonda sia esaustiva sul termine, non che il dossier copra tutte le
pagine.** La sonda cerca ogni termine su ogni pagina: una copertura del dossier al 40% significa
che il 60% delle pagine non contiene *nessuno* dei termini, non che non sia stato cercato.

⚠️ **La contraddizione fra questa sezione e il §7.5, risolta.** Il §6 diceva «se la lettura è
parziale si usa `nr`, non 0»; il §7.5 dice che su un corpus parziale «ogni zero è un minimo
dichiarato», e ammette dunque lo 0. Le due frasi riguardano cose diverse, e il discriminante è
**verificabile**:

| situazione | codice |
|---|---|
| L'indice del piano, o un altro suo documento, **nomina** un documento che non abbiamo e il cui titolo copre quel requisito | **`nr`** |
| Il corpus è incompleto, ma nessun documento mancante è nominato come portatore di quel requisito | **0**, con `confidenza = bassa` e il minimo dichiarato in `note` |
| Il documento che c'è non è leggibile — assente, mojibake, scansione senza OCR | **`nr`** |
| ⚠️ Un **allegato non apribile** — `.p7m`, archivio non estratto — il cui **titolo copre quel requisito** | **`nr`**, con il campo in `da_riaprire` |

⚠️ **La contraddizione con il §7.5 sui `.p7m`, risolta** *(v0.5)*. Il §7.5 dice che per i file
non apribili «il codice resta a confidenza bassa e **va riaperto**, non chiuso»; il §6.2 dice
`nr` per il documento illeggibile. Le due regole parlano di cose diverse e ora si combinano: il
**codice** è `nr` quando il titolo dell'allegato copre il requisito, e la **confidenza** è bassa
con il campo in `da_riaprire`. Dare 0 a un requisito la cui prova sta in un allegato firmato che
non sappiamo aprire sarebbe un nostro limite travestito da dato sul comune (R11).

*Caso d'origine del primo caso:* un comune il cui Allegato 0 rinvia alla Relazione Generale
«per la descrizione delle disabilità», e la Relazione Generale non è fra i file acquisiti. Lì lo 0
sarebbe un nostro limite travestito da dato sul comune (R11).

### 6.3 ⚠️ Il gradino 1/2: quattro condizioni, tutte necessarie

**È il discriminante del paper**, e la v0.3 lo affidava a cinque parole. Qui è una congiunzione di
quattro test, ognuno con i propri squalificanti espliciti. **Il codice 2 richiede che passino
tutti e quattro.** Se almeno uno non passa, il codice è **1** (o 0, per il §6.2).

#### Test A — pertinenza

Passa se la misura nomina le persone con specifiche necessità, o un gruppo del §5.4-bis, **come
destinatarie di quella misura**, nello stesso passo. Vedi §6.1.

#### Test B — soggetto

Passa se è nominato **un ufficio, una funzione di supporto con il suo responsabile, o un ruolo
individuato**.

> **Non sono soggetti** — e questa lista è chiusa e letterale — i nomi collettivi: «il Comune»,
> «l'Amministrazione», «le Autorità di protezione civile», «la struttura comunale di protezione
> civile», «gli uffici competenti», «il Servizio di protezione civile» quando il piano non ne
> individua il responsabile, **«il COC»** — che è l'organo, non chi vi opera — e **il nome di una
> piattaforma o di un applicativo**, che è uno strumento. Sono il soggetto implicito di qualunque
> frase di un piano comunale, e ammetterli rende il test sempre superato.

⚠️ **Tre casi che la v0.4 non decideva**, segnalati da due codificatori su due *(v0.5)*:

| caso | passa il Test B? |
|---|---|
| «**Responsabile della Funzione 2**», senza nome di persona | **sì**: è un ruolo individuato, e il nome della persona è un dato che cambia a ogni mandato |
| una funzione il cui referente è **in bianco**, o «**preferibilmente**» di un certo servizio, o «**può essere individuato in** un funzionario comunale» | **no**: il piano dichiara di non averlo individuato |
| un **ente esterno nominato** — ASL, 118, un'azienda sanitaria, una cooperativa | **sì**: è un'entità identificata, e il requisito non chiede che il soggetto sia comunale |

#### Test C — procedura

Passa se il piano dice **come**, e non solo *che*. Serve almeno uno fra:

- **due passi collegati** — chi attiva chi, con quale atto, in quale fase;
- **un passo più il mezzo** — un soggetto che fa una cosa **e** lo strumento, il canale o il
  modulo con cui la fa.

⚠️ **La contraddizione che due codificatori indipendenti hanno nominato, risolta** *(10/11/2026).*
«Un passo più il mezzo» sembrava ammettere ciò che la riga sotto esclude, «un elenco di canali
senza chi li attiva e quando». Non si contraddicono, e il discriminante è questo:

> **Il mezzo non sostituisce mai il soggetto e l'azione: li aggiunge.** «Un passo» è un soggetto
> che fa qualcosa. Un elenco di canali — «*portale, Facebook, opuscoli, scuole*» — è **il mezzo
> senza il passo**, e non passa il Test C per quanto lungo sia l'elenco. Una riga come
> «*avvisa telefonicamente le famiglie delle persone non autosufficienti, mettendo a
> disposizione i volontari*» è un passo **con** il mezzo, e passa.

> **Non sono procedure:** un compito enunciato in una riga dentro una tabella di funzione; un
> elenco di canali senza chi li attiva e quando; un rinvio a un documento che non è nel piano.

⚠️ **La catena di righe sì, e il caso è ricorrente** *(v0.5, segnalato da due codificatori su
due).* L'esclusione qui sopra riguarda **una riga sola**. Quando una tabella di procedura per fase
o per scenario concatena passi — «*indicata dall'ASL* → *la Funzione 2 individua le abitazioni* →
*attiva i volontari per il trasporto* → *verifica la disponibilità delle strutture*» — quelli
**sono** i «due passi collegati» che il test chiede, anche se le righe appartengono a funzioni
diverse. È la forma in cui un piano di protezione civile scrive una procedura, e non ammetterla
significherebbe chiedere ai piani di scrivere in prosa.
>
> ⚠️ **E per gli organismi, la procedura è la composizione.** Un coordinamento, una rete, un
> tavolo di cui il piano non dica **chi lo compone, chi lo convoca e in quale fase** non ha
> procedura, per quanto bene sia nominato. *Caso d'origine:* un piano che «*assicura la
> costituzione di un coordinamento locale per l'assistenza alla popolazione con specifiche
> necessità*» con un soggetto chiaro e nessuna delle cinque componenti del §2.1.2 nominata come
> membro — codice 1.

#### Test D — registro verbale

Passa se il testo è all'**indicativo presente** e descrive ciò che si fa.

> **Non passano** il deontico e il futuro senza termine datato: «deve organizzare», «dovranno
> essere», «provvederà», «sarà necessario», «consentirà», «è opportuno», «si consiglia», «si
> ritiene doveroso», «è di importanza fondamentale». È il registro del capitolo di indirizzo del
> §7.1, e un piano che lo usa sta dichiarando un impegno, non descrivendo una misura.
>
> **Eccezione, e una sola:** la `misura_programmata` del §6.5, che è futura **con un termine
> datato**.

⚠️ **L'infinito delle liste di compiti passa** *(v0.5, segnalato da due codificatori su due).*
«*Aggiornare le liste*», «*Comunicare al servizio 118*», «*Avvisare i responsabili*»: è il
registro con cui il metodo Augustus scrive le mansioni di una funzione di supporto, e descrive
ciò che quella funzione fa. Non ammetterlo escluderebbe dal codice 2 **la forma standard dei
piani italiani**, cioè misurerebbe lo stile di redazione invece della pianificazione — l'errore
che il §6.5 dichiara di volere evitare.

**Quando un passo mescola i registri** — «*è necessario garantire […]. Per questa modalità
vengono utilizzate le schede SVEI*» — si giudica **la proposizione che porta la misura**, non
quella che la introduce: qui l'indicativo «vengono utilizzate», quindi passa.

#### Due squalificanti che valgono da soli

Indipendentemente dai quattro test, il codice resta **1**:

- ⚠️ **l'inventario che non è la ricognizione prescritta.** Un elenco di strutture esistenti non
  è un censimento della capacità di accoglienza per persone a elevata intensità di sostegno; una
  colonna «accessibilità» che vale *aperto/chiuso* non è accessibilità; un elenco di alberghi
  convenzionati non è un censimento di alloggi privi di barriere. Il requisito del §2.3 chiede
  **quelle tre categorie**, non risorse in generale;
- ⚠️ **il modulo che esiste e non è compilato.** Una scheda, un campo o un allegato predisposto e
  in bianco vale come *nominato*: il §7.3-bis dice che «il campo che esiste non è il dato che
  c'è», e il codice si assegna sul dato.

#### E il testo del decreto ricopiato

La citazione del decreto **non squalifica** (§7.1), ma non basta: il testo del §2.1.2 numerato
dentro una tabella di funzione è *nominato*, non *operativo*, se non porta con sé una procedura
propria del comune.

### 6.4 Il codice 3, e perché nessuno lo ha usato

**Codice 3 = codice 2 + almeno uno** degli elementi qui sotto, **nella forma specifica indicata**.
La v0.3 li elencava per nome e non li definiva, e il risultato è che l'autore li ha riconosciuti
quattordici volte e tre codificatori mai.

| elemento | che cosa conta | che cosa non conta |
|---|---|---|
| **termine** | una data o una scadenza **riferita a quella misura**: «entro il 31/12», «entro un anno dall'approvazione» | «a breve termine», «periodicamente», il futuro senza data |
| **periodicità** | una cadenza **della misura**, quando la misura è in essere: «ogni anno a ottobre dal 2018», «aggiornamento bimestrale» | la cadenza di revisione **del piano**, che riguarda il piano e non la misura |
| **risorsa dedicata** | una quantità attribuita a quella misura: ore, moduli, posti, importo, personale individuato | «il volontariato», «le risorse comunali», una dotazione generica dell'ente |
| **indicatore** | una grandezza misurabile con cui **il piano dice di verificarsi** | un conteggio che sta in una tabella e che nessuno dichiara di usare |
| **procedura di aggiornamento** | chi aggiorna, con quale cadenza, su quale fonte | «il piano è aggiornato periodicamente» |
| **allegato attuativo** | un allegato del piano che contiene la misura in forma eseguibile **e compilato** | un modulo in bianco, una scheda-tipo, un fac-simile |

⚠️ **Che la colonna del 3 sia quasi vuota è un risultato, non una lacuna dello strumento.** La
Fase 1 è chiusa **senza alcun codice 3** sulla propria scala, e lo dichiara come reperto. Se anche
la Fase 2 chiudesse con pochissimi 3, la lettura è la stessa: i piani prescrivono e non si danno
i mezzi di verificare di aver prescritto.

### 6.5 `misura_programmata`: soggetto, procedura e termine, con esecuzione futura

*Regola introdotta il 26 ottobre 2026 come §6.1; qui rinumerata e precisata sui due casi che i
codificatori ciechi hanno segnalato come indecisi. Caso d'origine nel registro del §10.*

Un piano può disporre una misura che **non esiste ancora** e darsi i mezzi per farla: nominare il
soggetto responsabile, descrivere la procedura, fissare un **termine**.

> **Vale 2.** Mai 3, perché il codice 3 è «come 2, più…» e il codice 2 chiede una misura che dica
> *chi fa che cosa*: una misura la cui esecuzione è interamente futura dice *chi dovrà fare che
> cosa*. Mai 1, perché il rinvio è delimitato e il contenuto non è lasciato da definire.

**Il discriminante con F1 è che cosa viene rinviato:**

| | rinviato | codice |
|---|---|---|
| **F1, rinvio** | il **contenuto** — «le misure saranno definite in coordinamento con le associazioni» | **1** |
| **misura programmata** | soltanto l'**esecuzione** — contenuto, soggetto e termine sono scritti | **2** |

⚠️ **I due casi che la v0.3 non decideva**, segnalati da tutti e tre i codificatori:

- **una periodicità non è un termine, per questa regola.** «Corsi di aggiornamento annuali» non
  dice *quando comincia*: è un impegno ricorrente, e senza una prima scadenza la misura non ha un
  momento in cui si possa constatare che non è stata eseguita. Vale **1**. (La periodicità vale
  invece per il codice 3, quando la misura è **in essere**: §6.4.)
- **«in corso» senza data vale 1.** «La mappatura è in corso di aggiornamento», «i video sono in
  corso di realizzazione»: manca il termine, e l'esecuzione futura senza termine è un rinvio.

⚠️ **E un terzo caso, che non è una misura programmata ma le somiglia** *(v0.5, segnalato da due
codificatori su due).* La **dichiarazione che qualcosa esiste già**, senza che ne esista prova nel
corpus: «*il Comune è in possesso dei dati sulla popolazione vulnerabile*», «*predispone uno
sportello accessibile tramite il sito*», «*è stato predisposto un piano di comunicazione*».

> **Vale 1**, e la discrepanza si dichiara. È la stessa regola che il §7.7 impone ai formati:
> `prescritto_attuato` solo se l'artefatto è riscontrato **fuori** dal piano, perché
> l'autodichiarazione del piano non basta. Un piano che afferma di avere ciò che non mostra è un
> reperto **sulla trasparenza**, e trattarlo come una misura operante misurerebbe la sicurezza
> con cui un comune scrive di sé.

⚠️ **E la ragione che pesa più della lettera del §6.** Su questo corpus la quasi totalità dei
piani promette. Se la scala assegnasse il massimo a una promessa con una scadenza, premierebbe la
qualità della **redazione** invece di quella della **pianificazione**, e la variabile dipendente
finirebbe per misurare quanto bene un comune scrive i propri impegni. R9 esiste per questo.

### 6.6 Le altre domande che i codificatori hanno posto, decise

Tutte e nove le domande del verbale di Fase A trovano risposta nei §6.1-6.5 o qui. Dove la
decisione **rovescia** ciò che la maggioranza dei codificatori aveva fatto, è detto.

**(a) L'obiettivo con due oggetti, e la contraddizione del «minore dei due».** Il §5.2 dice di
codificare `ob_accessibilita_informazioni` «sul minore dei due» oggetti — contenuti del piano e
informazioni alla popolazione. Il §6.2 dice che 0 vuol dire *nulla sul requisito*. Se una metà ha
contenuto e l'altra no, le due regole si contraddicono.

> **Decisione.** Si codificano i due oggetti separatamente, poi: il codice dell'obiettivo è il
> **minore dei due**, **tranne che lo 0 è riservato al caso in cui entrambi siano 0**. Se un
> oggetto è 0 e l'altro è ≥ 1, l'obiettivo vale **1**. Quale metà manchi va in `note`.
>
> *Motivo:* lo 0 di questa scala è un'affermazione forte — il piano non contiene nulla — e non
> si deve poter raggiungere per via aritmetica su un piano che contiene qualcosa.

**(b) I campi `tipo_*`: il gruppo o la misura?** Il §5.4-bis li definisce «con i valori del §6» e
altrove dice che «nominare il gruppo e dargli il canale sono due cose diverse», chiedendo due
codifiche dove esiste un campo solo.

> **Decisione, ed è quella che due codificatori su tre avevano già applicato:** il campo misura la
> **misura attaccata al gruppo**, con **1 = gruppo nominato senza misura**. Il nominare il gruppo
> non va perduto, perché l'1 lo registra, e l'incrocio fra «quanti nominano» e «quanti danno il
> canale» si ricostruisce dalla distribuzione: i comuni a 1 sono quelli che nominano e non
> provvedono. Nessun campo nuovo.

**(c) Il reperto sui dati nominativi abbassa `req_dati`?** Il §5.3 dice che un piano che tratta
dati nominativi in pianificazione «non è conforme: è un reperto, e si annota», e non dice se
questo tocchi il codice.

> **Decisione.** Il codice si assegna **sulla sola parte conforme**. Il trattamento non conforme
> non abbassa il codice per sé, ma non concorre a soddisfarlo: un piano il cui unico meccanismo di
> individuazione sia un elenco nominativo in fase di pianificazione non ha il meccanismo che il
> §2.2 prescrive, quindi vale **1**, mentre un piano che ha conteggi aggregati o auto segnalazione
> **e** un elenco nominativo vale sulla prima parte, con il reperto in `note`.
>
> *Motivo:* è la lettura che i codificatori hanno applicato nei due casi in cui la questione è
> sorta, e con esiti opposti **coerenti** — uno sceso a 1 perché non c'era altro, uno rimasto a 2
> perché c'era la parte conforme.

**(d) Le cinque componenti del coordinamento in 0-3.** Il §5.3 dice che `req_coordinamento` «si
gradua su quante delle cinque il piano nomina», e non dice come.

> **Decisione.** Il conteggio **non determina il codice**: va in `componenti_decreto_nominate`, da
> 0 a 5, che è la variabile informativa su questo requisito. Il codice si gradua con i quattro
> test del §6.3 come ogni altro requisito — e, per il Test C, **un coordinamento di cui non sia
> nominata nemmeno una delle cinque componenti come membro non ha composizione, quindi non ha
> procedura: massimo 1.**
>
> La funzione «Sanità, assistenza sociale e veterinaria» del COC, da sola, **non è** il
> coordinamento locale del §2.1.2: è la funzione ordinaria del metodo Augustus, nel cui ambito il
> decreto chiede che il coordinamento sia costituito. Vale 1 se ha un compito pertinente, 0 se non
> ne ha.
>
> ⚠️ **Ma se quella funzione ha una composizione dichiarata e una procedura propria, passa il
> Test C e può arrivare a 2** *(v0.5, segnalato da due codificatori su due).* Il decreto chiede il
> coordinamento **nell'ambito** di quella funzione: una funzione in cui il piano dichiara chi
> siede — «*ASL 118, continuità assistenziale e servizi infermieristici domiciliari […] siedono
> all'interno della funzione 2 del COC*» — e come opera **è** la cosa che il §2.1.2 descrive, e
> pretendere l'etichetta «coordinamento locale» misurerebbe il lessico del piano.
>
> **E `componenti_decreto_nominate` si conta lì:** quante delle cinque il piano nomina come parte
> di quella funzione o del coordinamento, indifferentemente. Metterlo a 0 perché manca
> l'etichetta perde il dato — un piano che nomina quattro delle cinque ha fatto quattro quinti di
> ciò che il decreto chiede sulla composizione, e va registrato.

**(e) `fmt_*`: prescrivere un «riguardo» vale `prescritto`?** Un piano che scrive «tenendo in
considerazione l'eventuale presenza di persone di lingua straniera» nomina un'attenzione, non un
formato.

> **Decisione, e rovescia la maggioranza della tornata cieca** (due codificatori su tre avevano
> messo `prescritto`): vale **`assente`**, e il passo si annota. `prescritto` richiede che il
> piano nomini **il formato o il canale** come qualcosa da produrre o da usare — una traduzione,
> un video in LIS, un testo in easy-to-read.
>
> *Motivo:* la variabile misura i formati accessibili, e un riguardo non è un formato. Ammetterlo
> renderebbe `fmt_lingua_straniera` il più diffuso dei formati accessibili del corpus per via di
> una formula di cortesia, e la cifra che ne risulterebbe non significherebbe nulla. La decisione
> è presa contro la maggioranza dei codificatori perché su questo punto **non avevano
> convergenza** — due contro uno — e la questione non è il gradino 1/2 ma la definizione della
> variabile.

**(f) Il «documento specifico» di `req_piano_comunicazione`.** Il §5.3 dice che il requisito «è
soddisfatto in pieno solo da un documento dedicato, non da un paragrafo che ne dichiara
l'intenzione», e non dice che codice valga un paragrafo operativo.

> **Decisione.** «In pieno» è il codice 3, e richiede il documento dedicato **nel corpus**: un
> piano che dichiara di averlo predisposto senza che sia fra i documenti acquisiti vale al massimo
> 2, con il divario in `note`. Un paragrafo che passa i quattro test del §6.3 vale **2**. Un
> paragrafo che descrive la comunicazione generica senza nulla per le persone con specifiche
> necessità vale **0** per il Test A, come ogni altro requisito (§6.1) — *la v0.4 diceva 1, e la
> ragione della correzione è nel registro del §10.*

---

## 7. Lista nera dei falsi positivi — **29 comuni codificati, 26 ottobre 2026**

*Nessuna voce è una previsione: ognuna è stata trovata leggendo i piani, e porta il caso che
l'ha prodotta. Sono raggruppate per **meccanismo**, perché è il meccanismo che si ripresenterà
sui 65 comuni restanti.*

### 7.1 Il testo c'è, ma è di indirizzo e non di piano

| Trappola | Perché non vale | Caso d'origine |
|---|---|---|
| Capitolo che descrive che cosa un piano **dovrebbe** contenere | Il tempo verbale lo dichiara: «si dovranno utilizzare», «è fortemente consigliato», «devono essere promosse iniziative». Nessun soggetto, nessuna procedura: **codice 1** | sette pagine che citano perfino un autore |
| Il capitolo di indirizzo elenca fra le **criticità** proprio ciò che manca | «la mancanza di un censimento territoriale», «l'assenza di una rete di supporto»: è una dichiarazione di assenza, e vale come reperto | lo stesso comune |
| **Rinomina** della funzione di supporto suggerita e non fatta | «si suggerisce di utilizzare una differente definizione per tale funzione» | lo stesso comune |
| Composizione di un organismo **regionale** letta come composizione del coordinamento comunale | un elenco di quindici associazioni era la Consulta regionale per la Disabilità istituita da una legge regionale del 1996 | lo stesso comune |
| Il decreto **citato** fra le fonti o riassunto in una scheda | Citare l'atto non è recepirlo. ⚠️ Attenzione al rovescio: un comune cita il decreto **e** ne traduce il §2.1.2 in un compito numerato. La citazione non squalifica, semplicemente non basta | due comuni |
| ⚠️ **La SVEI nell'elenco delle norme di riferimento** | Su due piani grandi l'unico riscontro di `svei` è dentro la bibliografia normativa, fra le direttive richiamate. È la forma più insidiosa della trappola precedente, perché il termine è specialistico e sembra una prova | due comuni, stessa pagina di elenco |
| Tassonomia dei tipi di disabilità **ripresa alla lettera** dal decreto | va distinta dalle misure che il comune costruisce da sé | un comune riproduce l'elenco in cinque voci della premessa |
| ⚠️ **Il piano riproduce la premessa del decreto sulla non esaustività** | «il lavoro non esaurisce la complessità legata alla vulnerabilità in emergenza» è quasi alla lettera la premessa dell'atto: è recepimento testuale e, su un piano del 2025, un indizio di data | un comune |

### 7.2 La parola c'è, ma significa un'altra cosa

⚠️ **È la classe più numerosa, e la più facile da non vedere.** Su 29 comuni ha prodotto falsi
positivi in quasi tutti i campi. Dove il conteggio è alto, la via è
`scripts/fase2_classifica.py`, che classifica **ogni** occorrenza per senso invece di
campionarne tre.

| Termine | Che cosa intercetta davvero | Misurato |
|---|---|---|
| `accessibilità` | **raggiungibilità viaria o informatica**: aree «accessibili anche con grandi veicoli», dati «accessible online», «maggiore accessibilità viabilistica» | su un piano **84 occorrenze su 137 (61%)** sono viarie e **2 (1,5%)** riguardano persone; su un altro **2 su 63** |
| `prossimità` | **geografia e geologia**: eventi sismici «in prossimità del territorio», la piezometrica della falda, navi nucleari in prossimità del porto | su un comune **25 su 25**, su un altro **37 su 37** |
| `presidio` | **presidio territoriale di monitoraggio** o **presidio ospedaliero**, non il presidio sociosanitario del §4 | 85 su 111, 63 su 82, 150 su 187 |
| ⚠️ `presidio sanitario` | **una tipologia di struttura censita** nelle schede tecniche, con indirizzo, telefono e referente: «Presidio sanitario - Ambulatorio» | 64 occorrenze su un comune, tutte voci di scheda |
| `banca dati` | **il database GIS del piano**, in CSV e shapefile | **28 su 41 (68%)**, e **zero** riferite a persone |
| `formazione` | la **formazione di ghiaccio**, la **formazione delle squadre** di volontari, le **formazioni geologiche**, e la **formazione del personale di stabilimento** ai sensi dell'art. 20 Seveso | su un piano **1 occorrenza su 127** era in contesto di disabilità, ed era quella Seveso |
| ⚠️ `pittogrammi` | i **pittogrammi di pericolo ADR** del trasporto di merci pericolose | **6 su 6** su un comune, **4 su 7** su un altro: due su due, è una regola |
| `ossigeno` | **chimica della combustione** negli incendi boschivi e **inventari Seveso** | 5 su 5 su un comune |
| `forma aggregata` | le **funzioni del CCS attivate in forma aggregata**, oppure i **comuni in forma associata** collegata al fondo regionale | quattro comuni |
| `AgID` | **governo del dato**: CAD, principio once-only, interoperabilità, cloud qualificato. **Non** l'accessibilità della pubblicazione | un comune, 3 su 3 |
| ⚠️ `CAA` | **Centri di Coordinamento d'Ambito**, che sostituiranno i COM. L'acronimo è identico a Comunicazione Aumentativa Alternativa | un piano provinciale |
| ⚠️ `reti di prossimità` | la **riforma dell'assistenza sanitaria territoriale**: ospedali e case della comunità, telemedicina, PNRR | un comune |
| ⚠️ `reti di supporto` | le **reti dei servizi essenziali** — acqua, luce, gas — censite tramite le aziende erogatrici | un comune, 3 su 3, passo ripetuto in tre volumi |
| ⚠️ `automezzi attrezzati` | mezzi con **altoparlanti** che diffondono un messaggio preregistrato, non trasporto accessibile | un comune |
| ⚠️ `specifiche necessità` | «le specifiche necessità **della popolazione**» di una circoscrizione, «specifiche necessità **tecnico-operative**». ⚠️ **Anche la formula chiave del decreto può essere un falso positivo** | un comune, 2 su 2 |
| `privacy`, `dati personali` | una **dichiarazione generale** sul trattamento dei dati inseriti nel piano (RGPD), i dati dei **dispersi** nelle ricerche, la **schedatura dei beni culturali** | un comune, 4 su 4 |
| `visiva` | **identità visiva** della segnaletica | un comune |
| `deambulazione` | la difficoltà di deambulazione delle **autovetture** nell'acqua di ruscellamento | un comune |
| `garante` | il verbo **garantire**: «garantendolo alle fasce più deboli» | un comune |
| `campeggi`, `barriere architettoniche` | **consigli di comportamento al cittadino**: «in campeggio, durante il temporale», «informati sulla dislocazione delle barriere nella tua zona» | su un comune 13 su 16 |
| `registro`, `censimento della popolazione` | il registro dei **volontari** o dei **mezzi**, e il censimento della popolazione **evacuata** | ricorrente su tutto il corpus |
| `sirena` | un **toponimo**, oppure l'allarme generico non mirato | vedi §7.3 |

### 7.3 ⚠️ I nomi propri, e gli elenchi che li contengono

**È il meccanismo che colpisce in proporzione alla mole dell'allegato censuario**, e penalizza
quindi l'interpretazione proprio dei piani più documentati.

| Occorrenza | Che cos'è |
|---|---|
| `sirena` × 6 | **Corso Sirena**, un toponimo in un elenco di parrocchie |
| `sms` | **S.M.S. = Scuola Media Statale** negli elenchi di edifici scolastici |
| `soccorso` | **Parrocchia Santa Maria del Soccorso** |
| `scuole` | **Via delle Scuole Pie** |
| `formazione` | **Facoltà di Scienze della Formazione**, **Centro di Formazione Professionale** |
| ⚠️ `braille` | **LUNGADIGE BRAILLE**, una strada, nell'elenco dei cancelli viari. *Sarebbe stato il secondo formato accessibile del comune più accessibile del corpus* |
| `invalidi` | **ANMIC**, **ANICI**, **ANMIL**, **ANMIG**: le denominazioni delle associazioni |
| `subnormali` | **«Gruppo Italiano Famiglie Fanciulli Subnormali»** in un elenco di case di cura |

> **La regola.** Un termine dentro la **denominazione di un ente, di una via o di una
> struttura** non è lessico del piano, e non vale né come misura né come lessico datato.

### 7.3-bis ⚠️ La parola come nome di una funzione o di un campo

*Classe nuova, trovata il 26/10 nella riapertura.* Non è un nome proprio e non è un senso
diverso: è il termine usato come **etichetta di una struttura organizzativa o di un campo di un
modulo**.

- **`accessibilità` come nome di una funzione di supporto.** Un comune ha nel COC una
  **«funzione Accessibilità e mobilità»**: il termine compare 137 volte perché è il nome di chi
  lo esercita, e ogni procedura di fase lo ripete. Il conteggio misura l'organigramma, non la
  misura.
- **`Accessibilità port. Invalidi` e `n.disabili` come campi di una scheda.** Due comuni hanno
  nelle schede delle strutture un campo che riguarda le persone con disabilità. ⚠️ **Il campo
  che esiste non è il dato che c'è**: su uno dei due il campo è presente in 9 schede su 24 e non
  risulta compilato in nessuna. Il codice si assegna sul dato, non sul modulo.

### 7.4 ⚠️ L'onere rovesciato sulla persona con disabilità

La prima versione aveva già «*Aiuta i disabili e gli anziani del tuo edificio*» come misura
rivolta a terzi. Il rovescio merita una voce propria:

> Un manuale di norme comportamentali, ripreso dalla campagna nazionale «Io non rischio»:
> «*Se sei una persona con disabilità: **Crea una rete di supporto** che possa aiutarti in caso
> di emergenza*», e poi «*Organizza un kit*», «*Chiedi al Comune o a un'associazione locale*».

Il §2.1.3 del decreto mette lo sviluppo delle reti di supporto in capo al **Comune**. Qui il
compito è trasferito alla persona che la rete dovrebbe proteggere. **Non è una misura del
comune**, è orientamento `autoprotettivo`, e vale **codice 1**, mai 2.

### 7.5 Dove la sonda non arriva, e come si dichiara

| Situazione | Che cosa si fa | Misurato |
|---|---|---|
| Il documento è **bilingue** | Quattro piani di un portale regionale hanno circa metà pagine per lingua. ⚠️ **Il denominatore va dimezzato** e la sonda va riaperta sul lessico dell'altra lingua prima di codificare uno 0 | 4 comuni |
| ⚠️ Il documento è il piano **PROVINCIALE** | Non è il piano comunale: `fase2_eleggibile = no_parziale`, requisiti `nr`, e si valorizza `copertura_sovracomunale = si`. La sussidiarietà è una variabile dichiarata, non una fusione | **2 comuni su 94 hanno solo il provinciale; 8 hanno entrambi i livelli**, e per quelli ogni citazione va presa dal file comunale |
| `piani/` **non contiene il piano** | I file di `piani/` hanno gli stessi URL di `materiali/`: sono volantini. Si codifica **`nr` su tutto**, non zero. `scripts/fase2_eleggibilita.py` batte questa condizione su tutto il corpus | 1 comune |
| Il corpus è **parziale** | Un comune enumera 59 file di piano e ne abbiamo dieci: ogni zero è un **minimo dichiarato**, e il comune non entra in nessun conteggio di assenza | 1 comune, `confidenza = bassa` |
| Allegati **non apribili** | `.p7m` e archivi non estratti: il codice resta a confidenza bassa e **va riaperto**, non chiuso | 1 comune |
| ⚠️ Il testo è **mojibake** | Font privi di mappa `ToUnicode`: il documento estrae caratteri e non è leggibile. Vale `nr`, mai 0, e la colonna `quota_illeggibile` lo rende verificabile | 1 file su 698 |
| ⚠️ Una **tabella densa** | Nelle schede tecniche l'estrazione perde la struttura delle celle: un conteggio automatico dei campi valorizzati confonde il dato con coordinate e numeri di telefono. **Non si misura**, si dichiara | 1 comune |

### 7.6 ⚠️ Due campi quasi senza varianza, ora misurati su 25 comuni

| Variabile | Distribuzione | Modale |
|---|---|---|
| `ob_applicabilita_misure` | 1:1 · **2:23** · 3:1 | **2 nel 92% dei casi** |
| `req_piano_comunicazione` | 1:1 · **2:21** · 3:3 | 2 nell'84% |
| `ob_sistemazione_alloggiativa` | 1:3 · **2:21** · 3:1 | 2 nell'84% |
| `req_coordinamento` | 1:4 · **2:19** · 3:2 | 2 nel 76% |
| `ob_accessibilita_informazioni` | 0:2 · **1:19** · 2:1 · 3:3 | 1 nel 76% |

**La diagnosi del pilota è confermata e precisata.** `ob_applicabilita_misure` è praticamente
costante: ogni piano di protezione civile ha misure di tutela con un soggetto e una procedura, e
quasi nessuno le gradua fino a tempi e indicatori. *Decisione da prendere prima dell'analisi:*
o si riscrive il criterio del 3 in modo raggiungibile, o si dichiara **requisito di soglia** e
si tiene fuori dalla somma.

Su `req_coordinamento` la variabile informativa non è il codice ma **`componenti_decreto_nominate`**,
che va da 0 a 4 e distingue il COC generico dal coordinamento del §2.1.2.

**I campi che discriminano bene**, e su cui la somma dovrebbe poggiare:
`req_valutazione_necessita` (0:1 · 1:11 · 2:9 · 3:4), `req_dati` (0:2 · 1:15 · 2:3 · 3:5),
`req_censimento_risorse` (0:2 · 1:12 · 2:11), `ob_continuita_terapeutica` (0:6 · 1:10 · 2:9).

### 7.7 ⚠️ Il controllo che attraversa le due fasi

*Aggiunto il 26/10 dopo un errore.* Il piano che **prescrive** un formato accessibile non è il
comune che lo **produce**: i due dati stanno in fasi diverse, ed è giusto che ci stiano. Ma
un'affermazione del tipo «*questo comune è l'unico che ha la LIS*» attraversa le due fasi, e
dentro una fase sola non si può fare.

`scripts/fase2_incrocio_materiali.py` incrocia i formati del §5.4 con `materiali_tipo` della
Fase 1 e stampa le discrepanze. Esito su 29 comuni codificati e 109 rilevati:

| | |
|---|---|
| comuni su 109 che hanno **prodotto** un formato accessibile | **7** |
| di questi, con la **LIS** | **1**, con otto video realizzati con l'ENS |
| gli altri sei | soltanto `lingua_straniera` |
| **catene piene** — il piano lo dichiara attuato **e** i materiali lo confermano | **1**, e riguarda la LIS |
| catene chiuse sulla lingua straniera | 3 |
| celle formato-comune sui 25 codificati | **172 `assente`, 27 `prescritto`, 1 `prescritto_attuato`** |

⚠️ **Quell'ultima riga è il risultato della Fase 2 in una riga.** Su duecento celle, una sola
registra un formato accessibile che esista.

⚠️ **E la regola che ne segue:** `prescritto_attuato` si assegna solo se l'artefatto è
riscontrato **fuori dal piano**. L'autodichiarazione del piano — «fra i canali attivati» — non
basta: su un comune il piano elencava i video LIS fra i canali attivi e la rilevazione dei
materiali non ne trovava nessuno. Vale `prescritto`, e la discrepanza si dichiara: è un reperto
sulla trasparenza, non sull'accessibilità.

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

---

## 10. Registro delle versioni

*Il §6.1 della v0.3 rinviava a «il registro del §10» e il §10 non esisteva: il codebook di Fase 2
non ne ha mai avuto uno, mentre quello di Fase 1 lo tiene al §8 e lo dichiara materiale
supplementare del paper. Creato il 30 ottobre 2026, con le versioni precedenti ricostruite dai
commit e dai verbali.*

⚠️ **È questo registro, non la tabella finale, che rende la misura contestabile da un revisore.**
Ogni riga dice **perché** la regola è cambiata e **su quale caso**, e distingue un **cambio di
regola** — che impone la ricodifica — da un **chiarimento additivo**, che non la impone.

| Versione | Data | Modifica | Ricodifica |
|---|---|---|---|
| **0.1** | 2026-10-12 | Prima stesura, in una sessione **senza accesso di rete**: nessun piano aperto, il testo del decreto non riletto. L'impalcatura dei requisiti è ricavata dal §A.1 di `FASE1_piano_di_lavoro.md` e dalle D.G.R. regionali documentate nel §7.5 del codebook di Fase 1, con otto marcature `[DA VERIFICARE SUL DECRETO]`. | — |
| **0.2** | 2026-10-23 | **Decreto verificato sulla fonte** (PDF ufficiale da `protezionecivile.gov.it`, archiviato in `bibliografia/fonti/`). Le marcature sono sciolte e i §5.2, §5.3 e §5.3-bis rinumerati sull'articolato reale: i quattro obiettivi confermati alla lettera; dei requisiti, **sei rinominati o precisati**, **uno sdoppiato** (§2.4 diffusione del piano ≠ §3 piano di comunicazione), **uno eliminato perché non esiste nel decreto** (`req_evacuazioni_preventive`: la radice «evacuaz» compare una volta sola, e non come requisito). Corretta la qualifica «chiusa» della tassonomia dei tipi di disabilità: il decreto la dichiara non esaustiva (§5.3-bis). | — |
| **0.3** | 2026-10-26 | **Dopo il pilota su 10 piani e la riapertura degli undici codici dichiarati aperti.** §6.1 nuovo: `misura_programmata` — soggetto, procedura e termine con esecuzione futura vale **2**, mai 3 perché non è operante, mai 1 perché il rinvio è delimitato; il discriminante con F1 è se sia rinviato il **contenuto** o soltanto l'**esecuzione**. *Caso d'origine:* la rete di supporto di Pescara, scesa da 3 a 2 in arbitrato. §7 riscritto su 29 comuni con i conteggi misurati invece che asseriti; §7.3-bis nuovo (**la parola come nome di una funzione o di un campo**: «accessibilità» come denominazione di una funzione del COC, 137 occorrenze); §7.7 nuovo (**il controllo che attraversa le due fasi**, dopo l'errore di aver confrontato la Fase 2 con se stessa). | 3 codici (Lecce, Taranto, Pescara) |
| ⚠️ **0.4** | **2026-10-30** | **CAMBIO DI REGOLA. Il §6 è riscritto a condizioni verificabili, ancorandolo alla lettura dei codificatori ciechi e non a quella dell'autore.** *Caso d'origine:* la doppia codifica cieca sullo strumento v0.3 — 12 comuni, 3 codificatori indipendenti — **non ha superato il proprio cancello**: accordo esatto sul confine 1/2 **0,306** contro una soglia dichiarata di 0,60, **0,282** escludendo i due comuni con corpus difettoso, e su `req_formazione_esercitazioni` accordo esatto **0,000** su 12 comuni mentre l'AC1 pesato diceva 0,679 «discreto». Il disaccordo era **sistematico**: l'autore 2 dove i ciechi 1 in **38 casi contro 7**, e dei 14 codici 3 dell'autore **nessuno dei tre ne ha mai assegnato uno**. Le condizioni nuove sono trascritte dai loro campi `motivo`. In sintesi: **§6.1 pertinenza** — un requisito si misura sulla dimensione delle specifiche necessità, non sulla capacità generica, e una misura generica ben costruita vale al massimo 1; **§6.2** risolve la contraddizione §6-contro-§7.5 su `nr` e lo zero su corpus parziale con un discriminante verificabile (un documento mancante *nominato* come portatore del requisito → `nr`); **§6.3** sostituisce «soggetto e procedura» con **quattro test congiunti** — pertinenza, soggetto (con lista chiusa dei nomi collettivi che non valgono), procedura (per gli organismi la procedura è la composizione), registro verbale (deontico e futuro senza termine non passano) — più due squalificanti autonomi, l'inventario che non è la ricognizione prescritta e il modulo vuoto; **§6.4** definisce i sei elementi del codice 3 che la v0.3 elencava per nome senza definirli; **§6.5** decide i due casi indecisi della `misura_programmata` (una periodicità non è un termine; «in corso» senza data vale 1); **§6.6** decide le altre sei domande, fra cui i `tipo_*` che misurano la misura attaccata al gruppo con 1 = nominato senza misura, e `fmt_*` dove prescrivere un «riguardo» vale `assente` — **e quest'ultima rovescia la maggioranza della tornata cieca**, perché su quel punto non c'era convergenza e la questione è la definizione della variabile, non il gradino. Creato questo §10. | ⚠️ **tutti i 29 record** |
| ⚠️ **0.5** | **2026-10-30** | **CAMBIO DI REGOLA, lo stesso giorno della v0.4 e per un difetto della v0.4.** *Caso d'origine:* la v0.4 è stata applicata ai 29 comuni e **137 codici requisito su 168 sono finiti a 1, l'82%**. Due codificatori indipendenti hanno nominato la causa come **primo punto** delle rispettive liste: il §6.1 diceva che una misura generica che non nomina il gruppo vale «al massimo 1», il §6.2 diceva che 0 è «nulla sul requisito», e le due frasi si contraddicono; letta come «1», la regola «gonfia tutte le somme di circa 3-4 punti». ⚠️ **Una variabile che prende un solo valore su quattro casi su cinque non porta informazione: la v0.4 ha sostituito un problema al confine 1/2 con una costante, che è peggio.** Le correzioni: **§6.1** — una misura generica **non concorre al codice e vale 0**, perché il codice 1 deve restare l'adempimento formale (il piano che nomina il gruppo) e non può contenere anche il piano che non lo ha pensato; la capacità generica non si perde ma si dichiara nel campo nuovo **`misure_generiche_su_requisiti`** (0-8), che rende dicibile il reperto «*in N comuni la capacità c'è e la popolazione non è nominata*»; **§6.2** allineato, e risolta la contraddizione con il §7.5 sugli allegati `.p7m` (titolo che copre il requisito → `nr` e `da_riaprire`, non 0); **§6.3 Test B** — tre casi decisi: «Responsabile della Funzione X» senza nome passa, un referente in bianco o «preferibilmente» no, un ente esterno nominato sì; aggiunti «il COC» e il nome di una piattaforma fra i non-soggetti; **§6.3 Test C** — **una catena di passi fra righe di una tabella per fase è una procedura**, perché è la forma in cui un piano scrive una procedura; **§6.3 Test D** — **l'infinito delle liste di compiti passa**, altrimenti il test escluderebbe la forma standard dei piani italiani e misurerebbe lo stile di redazione; **§6.5** — la dichiarazione che qualcosa esiste già, senza prova nel corpus, vale **1**; **§6.6d** — una funzione del COC con composizione dichiarata e procedura propria può arrivare a 2, e `componenti_decreto_nominate` si conta lì e non solo su un coordinamento formalmente etichettato; **§6.6f** allineato al nuovo 0. **E il 31/10, prima che un solo record fosse codificato con questa versione, il §6.1-bis nuovo:** quali espressioni contano come «nominare il gruppo» — da quando una misura generica vale 0 è questa lista che determina se un passo entri nella misura, quindi è la decisione più pesante del §6. Vi rientrano «minori» e «anziani», perché il §5.3-bis dichiara aperta la tassonomia del decreto e perché senza quella riga la PARTE V di **Viterbo**, interamente dedicata alla «*Protezione dei Minori nella pianificazione di emergenza Comunale*» con «*Censimento e mappatura dei servizi dedicati all'infanzia e all'adolescenza*» — il caso più ricco del corpus su un gruppo specifico, e per questo il più esposto al gradino 2/3 — varrebbe 0 su tutto; ne restano fuori «vulnerabilità» (proprietà strutturale, §7.2) e «popolazione» e simili. E ⚠️ **un'etichetta larga non popola i `tipo_*`**: distribuirla «per prudenza» fra motoria e sanitaria inventa un dato, cioè afferma che il piano ha pensato alle persone sorde quando ha scritto «i disabili». | ⚠️ **di nuovo tutti i 29, più i comuni nuovi** |
| **0.6** | **2026-10-31** | **Requisito nuovo, `req_caregiver` (§5.3-ter), su richiesta dell'utente.** *Caso d'origine:* la quarta domanda della ricerca — «i caregiver sono formati o attrezzati per soccorrere persone con disabilità?» — **non era misurata da nulla**, e «caregiver» compariva **zero volte in entrambi i codebook**. `req_formazione_esercitazioni` non la copre, perché misura la formazione *del sistema di protezione civile* prescritta dai §2.5.1-2.5.2. Il campo distingue i **caregiver familiari e gli assistenti personali** dagli **operatori socioassistenziali professionali**, che il §2.3 nomina fra le risorse da censire e che `req_censimento_risorse` già misura. ⚠️ **E il testo che rovescia l'onere sulla persona — «se sei una persona con disabilità, crea una rete di supporto che possa aiutarti» — vale 0, non 1:** il §2.1.3 mette le reti di supporto in capo al Comune, quei piani le mettono in capo alla persona, e un campo che le contasse come previsione misurerebbe come adempimento il suo contrario, premiando i piani che si sono spogliati del compito. Il requisito **non è un articolo del decreto**: va dichiarato nel paper come variabile extra-decreto e **tenuto fuori dalla somma degli otto**, con la stessa disciplina applicata a `req_evacuazioni_preventive` nella v0.2. | nessuna in più: entra nella passata v0.5 già dovuta |
| ⚠️ **0.7** | **2026-11-10** | **Tre correzioni, e la prima rimedia a un errore mio della v0.6.** (a) ⚠️ **`req_caregiver` È nel decreto**, e la v0.6 lo dichiarava extra-decreto tenendolo **fuori dalla somma**: l'errore **sottostimava ogni comune**. Segnalato dalla sessione di integrazione e **verificato sul PDF**: «caregiver» compare **sei volte in quattro disposizioni**, e una è la **definizione di «caregiver familiare» nel glossario** ex art. 1 c. 255 L. 205/2017; il §4 scrive che i caregiver «*devono prendere parte*» e il §2.5 include nella formazione «*le loro famiglie o caregiver*». La somma passa da **otto a nove requisiti**. Dichiarata anche la **sovrapposizione** fra `req_caregiver` e `req_formazione_esercitazioni`, che per il §2.5 misurano due metà della stessa disposizione: una previsione rivolta alle famiglie alza entrambi e la somma la conta due volte. (b) **«fragilità sociale» riferita alle persone entra nel §6.1-bis**: è nel decreto, una volta, nella clausola di apertura ripresa dall'art. 12 del Codice — conta la locuzione intera e non la radice `fragil*`, e resta in vigore il §7.1, perché è anche la formula che i comuni ricopiano dalle premesse di legge (codice 1, non 2). (c) **Risolta la contraddizione del Test C** che due codificatori indipendenti avevano nominato: «un passo più il mezzo» contro «un elenco di canali senza chi li attiva». **Il mezzo non sostituisce il soggetto e l'azione: li aggiunge** — un elenco di canali è il mezzo senza il passo e non passa. | ⚠️ **nessuna: non cambia alcun codice.** Cambia che cosa si somma, e le somme si ricalcolano dai 32 record |
