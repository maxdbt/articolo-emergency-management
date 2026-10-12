# Risultati della Fase 1 — rapporto intermedio

**34 comuni capoluogo su 109** · 10 ottobre 2026

Le cifre di questo rapporto sono generate da `scripts/statistiche.py` e si trovano per esteso in `log/statistiche.md`. I dati grezzi sono in `raccolta/` (un JSON per comune, con citazioni e log delle ricerche); la tabella in `censimento_fase1.csv`; i documenti in `piani/` e `materiali/`.

---

## In breve

I 34 comuni codificati coprono **9.111.636 abitanti**, il 52% della popolazione dei capoluoghi. **Tutti e 34 hanno un piano**, ma solo 25 hanno una pagina viva che lo renda raggiungibile. Il **coinvolgimento delle persone con disabilità o delle loro organizzazioni nella redazione del piano è assente in 32 casi su 34**, e nei due restanti si riduce a un'affermazione generica non confermata dagli atti. **Nessun comune**, su 34, ha un materiale informativo in LIS, CAA, easy-to-read, braille o con sottotitoli.

Il dato va letto con una distinzione che è il cuore metodologico di questo lavoro: **un'assenza documentata non è un'assenza osservata**. Dopo la lettura di 20 delibere di approvazione, **19 zeri su 32 (59%) sono documentati da un atto** che elenca i soggetti dell'istruttoria senza associazioni di rappresentanza; 10 (31%) poggiano sul capitolo di redazione del piano, che dichiara chi lo ha scritto e non chi è stato sentito; **3 (9%) restano senza alcuna evidenza**: Milano, Macerata e Isernia.

---

## 1. I piani esistono, la loro reperibilità no

`piano_presente = si` per **33 su 34**. L'unica eccezione è **Milano**, e vale la pena dirlo subito: non è un comune senza piano, è un comune di cui **non si riesce ad accertare che un piano sia stato approvato**. La soglia adottata è l'attestazione dell'atto *con numero e data* da parte di una fonte istituzionale, non la disponibilità del documento — e le due cose divergono:

| Reperibilità | n |
|---|---|
| pagina viva | 23 |
| portale regionale (solo Friuli-Venezia Giulia) | 4 |
| **attestato ma non pubblicato** | **3** |
| documenti vivi, pagina morta | 2 |
| pagina viva con link rotti | 1 |
| nessuna (atto non accertato) | 1 |

**Quattro comuni hanno un piano che il cittadino non può scaricare.** Ad **Agrigento** la pagina istituzionale dichiara «Piano di Protezione Civile Anno 2022 approvato con Delibera di Giunta n. 256 del 07/12/2022» e ogni documento risponde 404. A **Salerno** è l'elenco regionale campano ad attestare la delibera mentre il portale comunale ha la sezione del piano **commentata nell'HTML**. A **Pescara** la pagina istituzionale lo descrive in una sintesi di registro tecnico-amministrativo senza renderlo scaricabile — ed è il caso in cui la divergenza morde più forte, perché la delibera di approvazione è stata letta integralmente mentre il piano che approva non è consultabile. A **Palermo** la pagina è viva e i suoi link danno 404, mentre gli stessi file rispondono su un altro host: è il solo dei quattro in cui il documento resta raggiungibile, a condizione di conoscerne l'URL.

**Milano è un caso a sé, e il più grave.** La pagina comunale non nomina atti né anni; l'unica attestazione forte è l'agenzia in-house AMAT, che dichiara il Comune «impegnato nell'aggiornamento del proprio Piano» con «anno inizio 2024 (in corso)»; e una ricerca su **16.897 atti** di Giunta e Consiglio non ha trovato alcuna approvazione, adozione, indirizzo o incarico. Un aggiornamento in corso non è un piano approvato: il comune più grande del campione è `nr`, cioè il piano potrebbe esistere ma nessuna fonte pubblica lo attesta. Resta `nr` e non `no` perché il registro DPC 2022 lo dà come dotato di piano (R4).

> *Ri-codifiche su questa tabella, in due passaggi.* La **v1.11** ha portato Milano e Pescara da `pagina_viva` con zero file ad `attestato_non_pubblicato`, perché il §2.2 le nominava fra i casi di quella famiglia: la tabella passò da «pagina viva 25 / attestato 2» a «23 / 4» e il conteggio nel testo da quattro a cinque. La **v1.12**, dopo la doppia codifica cieca, ha corretto Milano una seconda volta: il secondo codificatore ha applicato la soglia del §2.2 alla lettera ed è arrivato a `nr`, e **aveva ragione** — la normalizzazione precedente aveva seguito un esempio illustrativo invece della soglia, che è posteriore e più specifica. Dettaglio nel §8 del codebook e in `log/arbitraggio.md`.

Questa è la differenza fra un deficit di **pianificazione** e un deficit di **trasparenza**, e il censimento la misura separatamente.

### Il caso Milano

La ricerca su Milano è stata esaustiva: 16.897 atti di Giunta e Consiglio nell'archivio ufficiale, 22 risultati per «protezione civile» letti uno per uno, filtri per direzione competente, ricerche web estese. **Nessun atto di approvazione, adozione, indirizzo o incarico sul piano.**

Esistono però tre programmi annuali dell'agenzia in-house AMAT, approvati in Giunta, che tracciano un investimento continuo: GC 109/2024 («supporto all'avvio del procedimento, alla redazione del Piano»), GC 113/2025 («revisione e aggiornamento della parte generale del PPC approvato», 347.642 €), GC 27/2026 («completamento degli scenari… ma non conclusi nel 2025», «approvazione della prima versione del Piano», 150.000 € annui).

Mezzo milione di euro di supporto tecnico programmato, e un piano che nel 2026 è ancora alla «prima versione». Resta un lead aperto: gli atti del 2025 e 2026 parlano di un «PPC approvato» che le ricerche non trovano.

---

## 2. Il coinvolgimento: 32 zeri su 34

| Codice | n |
|---|---|
| 0 — nessuna evidenza di coinvolgimento | **32** |
| 1 — affermazione generica | 2 |
| 2 — coinvolgimento documentato | 0 |
| 3 — coinvolgimento strutturato | 0 |

I due codici 1 sono **Ascoli Piceno** e **Messina**, e in entrambi i casi l'affermazione **non è confermata dall'atto**.

Ad Ascoli un comunicato del Comune presenta il piano alla sessione ONU di Ginevra sull'art. 29 della Convenzione come «caso di best practice in cui sono stati coinvolti esperti, tecnici, soccorritori e persone con disabilità». La delibera, letta per intero, elenca incontri con la struttura comunale, il volontariato di protezione civile, il servizio regionale e i professionisti incaricati; la consultazione pubblica è un avviso all'albo per 30 giorni con «non sono pervenute osservazioni». Nessuna associazione.

A Messina la premessa della sezione 15 del piano afferma, al passato, «si sono tenuti diversi incontri con le categorie rappresentative delle diverse disabilità» — ma **quel testo è ereditato dal piano del 2018**, dove gli stessi passaggi erano al futuro, e nessuna organizzazione, data o verbale è mai indicato. Il codice 1 regge sul documento approvato; non sale a 2 perché manca qualunque soggetto identificabile.

### Su che cosa poggiano i 32 zeri

| Natura dello zero | n | % |
|---|---|---|
| **documentato da un atto** (istruttoria letta, nessuna associazione) | **19** | **59%** |
| documentato dal capitolo di redazione del piano | 10 | 31% |
| **senza evidenza** (assenza osservata, non constatata) | **3** | **9%** |

Delle 34 delibere cercate: **20 lette**, 13 non reperibili, 1 bloccata da un WAF.

I tre comuni che restano senza evidenza sono **Milano, Macerata e Isernia**, e in due casi su tre la ragione è documentata e non è un limite della ricerca: a Macerata gli atti sono su host che escludono ogni crawler, a Milano il piano non è pubblicato e nessun atto di approvazione esiste negli archivi. Resta **Isernia**, dove la migrazione del sito ha reso irreperibile sia l'atto sia l'anno.

La distinzione fra le due forme di documentazione va tenuta nel paper: `atto` significa che l'istruttoria è stata letta e vi si vede chi è stato sentito; `capitolo di redazione` significa che il piano dichiara chi lo ha **scritto**, il che è una prova più debole perché il silenzio sulle consultazioni non equivale alla loro assenza.

### Che cosa dicono le istruttorie lette

Le diciannove delibere lette convergono su un profilo ricorrente: **un professionista esterno redige, gli uffici istruiscono, il Consiglio approva.** Ricorrono un geologo o un ingegnere incaricato (Sondrio, Pesaro, Pordenone, Padova, Verona, Avellino, Vicenza, Messina), gli uffici comunali, il parere di regolarità tecnica ex art. 49 TUEL, talvolta il parere regionale, e la commissione consiliare. Il volontariato di protezione civile compare spesso; le associazioni di rappresentanza delle persone con disabilità **mai**.

Due istruttorie si distinguono per ampiezza, e proprio per questo sono istruttive. A **Verona** il piano «è stato inviato preventivamente a tutte le 8 Circoscrizioni e alla Provincia», con pareri favorevoli di tutte e otto e osservazioni accolte: è la consultazione più estesa del campione, e non include alcuna organizzazione della disabilità. A **Padova** l'aggiornamento «è stato redatto in collaborazione con i Volontari del Gruppo Comunale di Protezione Civile che hanno formulato alcune osservazioni»: la collaborazione esiste, ed è con il volontariato di protezione civile.

### Trieste: l'assenza come qualificazione giuridica

La delibera di Trieste non tace sulla consultazione. **La esclude:**

> dato atto che il presente atto, unitamente all'aggiornamento del «Piano comunale di emergenza di Protezione Civile», pur non rientrando tra le fattispecie sottoposte a **consultazione obbligatoria** di cui all'art. 24 punto 9) del Regolamento

È il reperto più forte del censimento. Altrove l'assenza di partecipazione si inferisce da un elenco; qui l'amministrazione la constata come **classificazione dell'atto**. Per la tesi che il deficit non è normativo ma progettuale, questo è il punto d'appoggio.

### Gorizia: il lessico del trasporto

Il verbale di seduta di Gorizia è il documento più citabile del censimento perché mostra la questione discussa in aula e risolta in una direzione precisa. L'assessore:

> è un atto tecnico al 99% e politico per il restante 1% […] il Piano non prevede nulla di specifico per i disabili, ma la loro situazione è a conoscenza degli Enti preposti (il C.O.C. […] viene allestito presso la scuola di via del Carso **e gestisce anche i disabili**)

Due consiglieri chiedono di più, e le loro proposte restano nello stesso registro: «una specifica squadra per il **prelevamento** dei disabili» e le corriere dell'azienda di trasporti. La domanda politica esiste; l'oggetto del discorso è il trasporto di soggetti passivi. In tutto il verbale nessun intervento menziona associazioni, consulte o enti di rappresentanza.

---

## 3. La comunicazione alla popolazione

| Materiali comunicativi | n |
|---|---|
| sì (prodotto editoriale per i cittadini) | 13 |
| no (trovato, sotto soglia) | 7 |
| non reperibile | 14 |

| Formato accessibile | comuni |
|---|---|
| LIS · CAA · easy-to-read · braille · sottotitoli | **0 ciascuno** |

**Zero su 34, su ogni formato.** È il dato più solido del rapporto, perché non è inferito: i materiali sono stati **aperti e ispezionati** uno per uno.

### L'inaccessibilità è anche tecnica

Il rilevamento del formato sui 199 documenti scaricati dà 158 PDF con testo estraibile e 16 scansioni. Ma fra le sedici scansioni ci sono proprio i materiali divulgativi: **l'opuscolo e la brochure del Piano di Roma, le Norme comportamentali di Belluno, l'opuscolo illustrato sul rischio idraulico di Palermo**. I documenti pensati per informare i cittadini sono immagini senza testo, quindi **inaccessibili a uno screen reader**. Il piano di Venezia ha i glifi privi di mappa Unicode, stampato con uno strumento gratuito: illeggibile da qualunque macchina.

Un comune che pubblica un opuscolo scansionato ha fatto lo sforzo editoriale e lo ha annullato in tipografia.

### Il destinatario presupposto

Dove i materiali nominano le persone con disabilità, le nominano come **oggetto dell'aiuto altrui**: «aiuta i disabili e gli anziani del tuo edificio a mettersi al sicuro» nei pieghevoli del template regionale friulano, e formule analoghe a Bologna, Catanzaro, Belluno. Il pieghevole di Sondrio non contiene **nessuna** occorrenza di «disabilità», «fragile» o «anziano».

L'accessibilità non manca soltanto nel formato: manca nel destinatario che il testo presuppone. La persona con disabilità non è concepita come lettrice del messaggio.

---

## 4. I piani approvati dopo il decreto

Sei piani del campione sono successivi alla pubblicazione in G.U. delle Indicazioni operative (22 marzo 2025):

| Comune | Approvazione | Scarto | Coinvolgimento | Natura dello zero |
|---|---|---|---|---|
| Ancona | DCC 71 del 10/07/2025 | 4 mesi | **0** | capitolo di redazione |
| Belluno | 28/11/2025 | 8 mesi | **0** | capitolo di redazione |
| Venezia | DCC 36 del 26/03/2026 | 12 mesi | **0** | capitolo di redazione |
| Udine | DCC 39 del 25/05/2026 | 14 mesi | **0** | **atto** |
| Vicenza | OdG 63 del 02/07/2026 | 16 mesi | **0** | **atto** |
| Pescara | **DCC 103 del 01/09/2026** | **17 mesi** | **0** | **atto** |

**Tutti e sei a zero**, e tre con l'istruttoria letta.

A **Udine** l'istruttoria elenca uffici, C.O.C., servizio regionale e commissione consiliare, e la delibera rinvia la «campagna di comunicazione e coinvolgimento degli stakeholders» a **dopo** l'approvazione. A **Vicenza**, a sedici mesi dal decreto, la delibera **non cita le Indicazioni operative** e le uniche occorrenze della parola «associazioni» nell'intero atto stanno nella clausola di riservatezza dei dati. A **Venezia** la delibera è stata votata all'unanimità come «Allegato A» **senza alcun dibattito**: la trascrizione della seduta, 207 pagine, è stata verificata.

**Pescara è il caso più istruttivo**, e per una ragione che non riguarda l'assenza ma la composizione. Il piano ha ottenuto il parere della **Commissione consiliare «Politiche Sociali e della Salute»** il 25 agosto 2026 — è passato cioè dall'organo competente per il sociale — e l'istruttoria registra un professionista incaricato, il Servizio di Protezione Civile, l'Agenzia Regionale e i pareri dei dirigenti. **Nessuna associazione di rappresentanza.** Il dispositivo, al punto 8, incarica l'Ufficio di Protezione Civile e il Settore Politiche Sociali, di concerto con ASL e INPS, di costituire la banca dati georeferenziata delle «persone con specifiche necessità (disabilità motorie, sensoriali, psichiche e soggetti non autosufficienti)» e di istituire i gruppi di lavoro di comparto e di sezione: **nei gruppi non è prevista alcuna associazione di rappresentanza**. Il piano prescrive gruppi di lavoro sulla disabilità composti senza i rappresentanti delle persone con disabilità.

Questo sottoinsieme pesa più degli altri: **lo zero sui piani pre-decreto misura un'assenza storica, lo zero sui piani post-decreto misura una mancata attuazione.** Con n = 6 è un'indicazione, non un risultato, e va rivalutato a censimento completo.

---

## 5. Tre forme di disaccoppiamento

Il censimento fa emergere un meccanismo ricorrente: ciò che dovrebbe produrre inclusività esiste, ed è **scollegato dallo strumento di piano**.

**Pescara** è capofila del progetto Erasmus+ RESCUE NET, «nato per rendere i sistemi di protezione civile più inclusivi, accessibili e resilienti, soprattutto per le persone con disabilità sensoriali», con formazione di 100 volontari sulla Lingua dei Segni Internazionale. Il piano approvato nel settembre 2026 **prescrive gruppi di lavoro sulla disabilità in cui nessuna associazione di rappresentanza è prevista**, e la sua istruttoria, passata anche dalla Commissione Politiche Sociali, non registra alcuna associazione.

*Nota sulle fonti.* Il verbale della seduta conferma numeri e voti degli emendamenti — approvati il 7, l'8 e il 10, respinti dall'1 al 6 e il 9 — ma **non** trascrive gli interventi e **non** conferma né il testo degli emendamenti respinti né la rimozione del vincolo dei sessanta giorni dall'emendamento sulla banca dati. Quei dettagli restano di fonte giornalistica, e nel paper vanno attribuiti come tali: la trascrizione integrale è «depositata agli atti» e non pubblicata.

**Bologna** ha un impegno consiliare esplicito (O.d.G. 244/2025 del 30/06/2025) a «integrare nel Piano di Protezione Civile Comunale specifiche disposizioni […] per persone con disabilità». Il piano stralcio approvato il 2 dicembre 2025, cinque mesi dopo, **non lo richiama**, e la radice `disabil*` non compare nel suo allegato tecnico. La ragione sta nelle date: l'incarico di aggiornamento è del 15 gennaio 2025, **cinque mesi prima** dell'ordine del giorno. L'impegno non poteva influenzare un lavoro già avviato.

**Le Marche** hanno linee guida regionali sulla disabilità nella pianificazione comunale (D.G.R. 942/2024, oggi D.G.R. 44/2026) che precedono di nove mesi le Indicazioni nazionali e chiedono tavoli «a cui devono partecipare le persone con disabilità». Sui cinque capoluoghi marchigiani il coinvolgimento resta 0 o 1. Dove l'indirizzo regionale lascia traccia, come ad Ascoli, muove il **contenuto** del piano — allegati sulla formazione inclusiva, Safety Card, accessibilità delle aree — non il **processo**.

---

## 6. Due reperti di governance

Non erano l'oggetto della ricerca e sono emersi leggendo gli atti.

**Palermo.** Il Segretario Generale segnala per iscritto (mail del 28/11/2016) «la competenza del Consiglio Comunale ad approvare il Piano in argomento»; il dirigente controdeduce; la Giunta approva «quale atto di indirizzo» e demanda agli uffici di proporre l'approvazione al Consiglio. **Di quell'approvazione consiliare non risulta traccia.** Da verificare, ma se confermato il piano della quinta città italiana non è mai stato ratificato dall'organo che la stessa amministrazione riconosce competente.

**Napoli.** Il piano generale è del 2012, approvato dalla **Giunta**, e si dichiara «redatto nelle forme e nei modi **speditivi e d'urgenza**». Gli stralci successivi — Vesuvio e Campi Flegrei 2017, sismico 2019, neve 2023, allontanamento 2024 — danno l'aspetto di un comune aggiornato, mentre l'impianto generale, dove stanno le misure di sistema per le persone con specifiche necessità, ha quattordici anni e nasce come piano speditivo.

---

## 7. Che cosa questo rapporto non può dire

**Il campione non è rappresentativo.** I 34 comuni non sono stati estratti casualmente: dieci sono il pilota stratificato, ventiquattro sono stati scelti per collaudare scorciatoie e piattaforme a rischio. Sono sovrarappresentate le grandi città (52% della popolazione dei capoluoghi) e alcune regioni; Toscana, Piemonte e Liguria sono interamente assenti. **Nessuna percentuale di questo rapporto va letta come stima nazionale.**

**Il 9% degli zeri non è documentato**, ed è il residuo di un lavoro di chiusura: Milano, Macerata, Isernia. Un ulteriore 31% poggia sul capitolo di redazione del piano, che è una prova più debole dell'istruttoria di un atto.

**Due comuni non sono raggiungibili da un crawler conforme, e questo è un risultato.** Il `robots.txt` di **Macerata** esclude i PDF — che sono il formato in cui gli atti sono pubblicati — e vieta espressamente i crawler di IA; gli atti e le cartografie stanno su due host che hanno `Disallow: /` per tutti. A **Benevento** albo e amministrazione trasparente hanno `Disallow: /` per tutti. A **Caserta** il portale di trasparenza e l'albo pretorio, su domini distinti, rispondono entrambi 403 ai client automatici, e la delibera del 2015 risulta pubblicata il 31 maggio 2017, quasi due anni dopo l'atto.

**Una violazione sanata, da dichiarare in metodologia.** Lo script di acquisizione non controllava `robots.txt` e ha scaricato 12 documenti da Macerata in violazione delle sue regole. I file sono stati rimossi, le righe eliminate dal manifest, e il controllo è ora nel codice con la regola che in dubbio non si scarica. I documenti non sono stati aperti né usati per la codifica. Un audit su tutti i 199 file e 30 host ha trovato quel solo caso di non conformità, più **71 file su host il cui `robots.txt` non è leggibile**, per i quali la conformità non viene affermata.

**Tre variabili sono cieche.** `coordinamento_locale`, `censimento_persone` e in parte `impegno_inclusivo` sono quasi costanti su «non reperibile». Non è un dato sui comuni: una struttura di coordinamento interna o una banca dati non lasciano traccia pubblica, quindi una ricognizione desk non può vederle. Per misurarle servono l'accesso civico o un questionario.

**La variabile dipendente ha varianza quasi nulla.** Con 32 zeri e 2 uno, nessun modello è possibile: classe demografica, città metropolitana e contesto regionale non sono testabili come predittori. L'analisi resta descrittiva, e la varianza utilizzabile sta altrove — reperibilità del piano, livello dei materiali, timing pre/post decreto.

**L'affidabilità non è ancora misurata.** Il campione **interim** per la doppia codifica (**12 comuni**, seme fisso 20261010, `log/campione_interim.md`) è estratto ma la seconda codifica non è stata eseguita: Cohen's κ non è disponibile. Il campione di 22 comuni estratto in precedenza con seme 20261007 era tirato sull'intero frame dei 109: poiché il κ si calcola sulle **coppie** di codifiche, e i comuni codificati sono 34, il campione è stato riestratto su quelli, stratificato per lotto di provenienza. Il tentativo di eseguirla si è fermato sul blocco di rete della sessione del 10/10 (`log/blocco_rete_sessione_cloud.md`).

**Un limite tecnico.** L'OCR di sistema sbaglia su nomi propri, cifre e parti manoscritte, che nelle delibere sono spesso numero e data di protocollo. Le citazioni destinate alla pubblicazione richiedono un riscontro visivo.

---

## 8. Il passo successivo

La chiusura degli zeri senza evidenza, che era il passo più urgente, **è stata fatta**: il passaggio sulle delibere li ha portati da nove a **tre** — Milano, Macerata e Isernia — e in due casi su tre la ragione è documentata e non è un limite della ricerca (§7). Restava la preoccupazione che a 109 comuni la stessa quota diventasse una trentina di casi indifendibili: con il 9% attuale non è più il rischio principale.

Resta **Isernia**, dove la migrazione del sito ha reso irreperibile sia l'atto sia l'anno, e per i casi irriducibili la strada è una richiesta di **accesso civico** su un campione stratificato, che converte l'inferenza in una risposta istituzionale — o in un silenzio che ha un termine di legge ed è a sua volta un dato.

In parallelo: la **doppia codifica** sui 12 comuni del campione interim, per avere il κ; e la conferma dell'atto di **Pescara**, che è la verifica a più alto valore del censimento, perché sposterebbe un comune nel gruppo post-decreto e chiuderebbe il caso di disaccoppiamento più netto che abbiamo.
