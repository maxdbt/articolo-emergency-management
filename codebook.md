# Codebook — Fase 1
### Censimento dell'inclusività dei piani di emergenza dei comuni capoluogo

**Versione 1.11 — CONGELATA** · 12 ottobre 2026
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

**R6-bis — Adottato non è approvato, e conta il piano in vigore** *(v1.8)*. Un piano **adottato** dalla Giunta e non ancora approvato dal Consiglio **non sostituisce** il piano in vigore: `piano_anno` resta quello del piano vigente e l'adozione si annota. *Caso d'origine:* Caserta, dove la Giunta «approva» un nuovo piano il 06/06/2024 ma una deliberazione del 2025 parla ancora di «nelle more dell'approvazione di un nuovo Piano» — prova che l'atto del 2024 non ha concluso l'iter. Codificato 2015. **Attenzione:** questa regola può spostare un comune da `post` a `pre` sulla variabile indipendente centrale, quindi va applicata con la citazione a supporto.

**R6-ter — Discordanza fra fonti istituzionali di pari rango** *(v1.8)*. Quando un elenco regionale e un atto comunale danno estremi diversi, **prevale la fonte comunale**, che è l'amministrazione titolare dell'atto; la discordanza si annota. *Casi d'origine:* Napoli (elenco regionale «566, 12/07/2012, CC» contro pagina comunale «Giunta n. 566 del 13/07/2012») e Caserta (elenco «115, 01/01/2015» contro scheda comunale «n. 113, 29/12/2015»). **Nota sugli elenchi regionali:** le date tipo `01/01/<anno>` sono **segnaposto**, non date reali — a Caserta lo stesso valore ricorre per molti comuni. Non vanno mai usate per `piano_data_approvazione`.

**R7 — Archiviazione locale, non Wayback** *(riscritta: la versione 0.1 non era eseguibile)*. L'API di disponibilità di `web.archive.org` risponde 429 e l'endpoint `/save/` va in timeout: **verificato direttamente, non è una limitazione dei singoli agenti**. Lo snapshot non è più richiesto all'agente. Lo script dello Stadio 4 salva una **copia locale dell'HTML** di ogni pagina citata in `snapshot/<id_comune>/`, con data e hash SHA-256. Come prova di citazione per un paper funziona allo stesso modo ed è interamente sotto il nostro controllo. La **Wayback CDX API** resta invece utilissima *in lettura* ed è promossa a strumento standard del protocollo (§5).

**R8 — Data di accesso obbligatoria** su ogni record.

**R9 — Conservatività.** Nel dubbio tra due codici si assegna **il più basso** e si annota il dubbio. In un'indagine che misura un deficit, un falso positivo è più dannoso di un falso negativo.

**R10 — Precedenza dell'evidenza citabile sul rango della fonte** *(nuova)*. Nella gerarchia di `piano_anno_fonte`, "disponibile" significa *citabile con citazione letterale verificata*. Una fonte di rango superiore individuata ma **non estraibile** (PDF con flussi compressi, scansione) non promuove il rango: si annota in `note` e si segnala per OCR allo Stadio 3. *Caso d'origine:* a Pescara la delibera era citata in un PDF della Prefettura non estraibile.

**R11 — Un ostacolo dei nostri strumenti non è un ostacolo del comune** *(v1.11)*. `ostacoli_tecnici` misura ciò che impedisce **al cittadino** di raggiungere i documenti del comune: è per questo che il §2.7 lo dichiara variabile sostanziale e non campo di servizio. Non vi si registra ciò che impedisce **a noi** di lavorare.

La distinzione cade su tre classi di eventi che nel corso della rilevazione si sono presentate tutte:

- **ostacolo del comune** → si registra: il portale risponde 503, il certificato TLS è scaduto, il sito è in migrazione, `robots.txt` esclude il percorso, il WAF rifiuta la richiesta, il contenuto esiste solo dietro un guscio SPA. Sono fatti sulla pubblicazione, e un cittadino li incontrerebbe;
- **ostacolo di un nostro strumento** → **non** si registra in `ostacoli_tecnici`, si annota in `note`: il 429 dell'API di `web.archive.org` (R7 accerta che non è una limitazione dei singoli agenti), un timeout di `WebFetch` dove `curl` risolve, l'indisponibilità dell'OCR nell'ambiente di esecuzione, un limite di quota di un motore di ricerca;
- **ostacolo dell'ambiente di esecuzione** → **non** si registra, e **sospende la codifica** invece di produrre `nr`. Se non possiamo raggiungere il sito, non sappiamo nulla della sua reperibilità.

*Casi d'origine:* Catanzaro, dove `wayback_429` era stato messo fra gli ostacoli del comune; e la sessione del 10/10/2026, in cui la policy di rete dell'ambiente negava tutto l'egress — verbale in `log/blocco_rete_sessione_cloud.md`.

**Perché è una regola e non una pulizia.** Per R4 `nr` attribuisce al comune un **deficit di trasparenza**. Un `nr` prodotto da un ostacolo nostro attribuisce al comune un difetto che è nostro, e lo fa sulla variabile che la ricerca misura. È lo stesso errore, con il segno invertito, che il §3 corregge distinguendo l'assenza *documentata* da quella *osservata*: là non si conclude dal silenzio, qui non si conclude dalla propria cecità.

**Corollario operativo.** L'enum del §2.7 è chiuso: un valore che non vi compare non si inventa. I valori fuori enum non si tabulano e sfuggivano al QA, perché `consolida.py` non valida i campi multi-valore; il controllo è ora in `scripts/coerenza.py`, da eseguire su `raccolta/` prima di ogni commit di dati.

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

**Che cosa conta come attestazione** *(soglia definita in v1.8, perché da essa dipende la tenuta di `piano_presente` su tutti i 109)*. Vale l'attestazione **dell'atto specifico, con numero e data**, da parte di una fonte istituzionale: una pagina comunale, un elenco regionale, una scheda di amministrazione trasparente. **Non vale** la semplice presenza in un registro aggregato senza estremi dell'atto — in particolare **la colonna «Pianificazione di emergenza» del registro DPC non basta**: è una rilevazione statistica del 2022, priva di specificità documentale, e se bastasse renderebbe `piano_presente = si` per 96 comuni su 109 per definizione, svuotando la variabile.

*Caso d'origine della soglia:* Salerno. L'elenco regionale campano riporta `26 29/05/2017 CC` e, nelle colonne su pubblicazione e link, un trattino dove i comuni vicini hanno «SI» e l'URL: **è la Regione stessa ad attestare l'atto e a registrare la mancata pubblicazione**. Il piano esiste, nessun documento è raggiungibile, il portale comunale ha la sezione del piano commentata nell'HTML. `si` con `piano_n_file = 0` e `attestato_non_pubblicato`. *(v1.1)* Questa regola **non si applica al portale temporaneamente indisponibile**: se gli URL rispondevano in un passato recente e l'indisponibilità è un guasto o una manutenzione, si codifica normalmente, si valorizza `ostacoli_tecnici` e si rimanda allo Stadio 3 per la riconferma. Caso d'origine: il portale di Roma, 503 su tutto il dominio sia il 07 sia l'08/10/2026, i cui allegati rispondevano a maggio 2026. |
| `piano_reperimento` | `pagina_viva` / `pagina_viva_link_rotti` / `dominio_esterno_non_collegato` / `documenti_vivi_pagina_morta` / `documenti_vivi_pagina_non_reperita` / `attestato_non_pubblicato` / `solo_archivio` / `portale_regionale` / `nessuno` — *(v1.8)* `dominio_esterno_non_collegato` quando il piano è pubblicato su un dominio proprio **non raggiungibile dal sito istituzionale**: dal punto di vista del cittadino che parte dal sito del comune il piano non esiste. Caso d'origine: Avellino, il cui piano 2024 sta su un dominio dedicato e il sito istituzionale espone solo quelli del 2007 e del 2013 | **Campo nuovo e sostanziale.** Metà del lotto C (Isernia, Oristano) ha i PDF online con nessuna pagina che li linki: raggiungibili solo conoscendo l'URL. È un secondo livello di deficit di trasparenza, distinto da `nr`, e va misurato. |
| `piano_tipo_documento` | `piano_completo` / `piano_speditivo` / `estratto_sintesi` / `piano_stralcio_per_rischio` / `settoriale_multiplo` / `non_determinabile` | Un piano speditivo vale `piano_presente = si` ma **forza `confidenza` a non superare `media`**. `non_determinabile` è obbligatorio quando il piano non è pubblicato e il tipo si potrebbe solo desumere dalla descrizione (casi Milano e Pescara): non si attribuisce `piano_completo` sulla fiducia. |
| `piano_anno` | AAAA / `s.d.` | v. R6 e il campo seguente |
| `piano_anno_fonte` | `delibera` > `titolo_piano` > `titolo_file` > `dichiarazione_in_pagina` > `data_pubblicazione_pagina` > `non_determinabile` | **Gerarchia riscritta.** `frontespizio` e `metadati_pdf` sono stati **rimossi**: richiedono di aprire il PDF e R1 lo vieta, quindi in v0.1 il rango 2 della gerarchia semplicemente non esisteva. Sono riservati alla Fase 2, che ricodificherà il campo. `non_determinabile` è obbligatorio quando `piano_anno = s.d.` |
| `piano_anno_incerto` | `si` / `no` | **Vincolo critico.** `data_pubblicazione_pagina` **non è mai sufficiente da sola** a valorizzare `piano_anno` se produrrebbe `post` o `2025_indeterminato`: in quel caso si usa `s.d.`, si pone `piano_anno_incerto = si` e si rimanda allo Stadio 3. *Motivo:* a Isernia gli allegati sono datati 04/04/2025 sulla piattaforma ma il contenuto usa il censimento **2001**. Poiché `piano_pre_post_2025` è la variabile indipendente centrale del paper, un falso positivo qui è l'errore più costoso dell'intera indagine. |
| `piano_data_approvazione` | AAAA-MM-GG | **campo nuovo e decisivo (v1.4).** Data esatta della delibera, quando nota. Va compilato ogni volta che `piano_anno_fonte = delibera`.<br><br>**Quale organo, quando sono due** *(regola v1.6)*. Un piano passa spesso prima in Giunta e poi in Consiglio. Vale **la data dell'atto che il comune stesso cita come approvazione**, e in presenza di entrambi **il Consiglio comunale**, coerentemente con l'obbligo di approvazione consiliare. *Caso d'origine:* Venezia, proposta approvata dalla Giunta il 06/11/2025 e delibera di Consiglio del 26/03/2026 — e **tutte le fonti di stampa e di settore si fermano alla fase di Giunta**. Chi si fermasse lì codificherebbe 2025 (`2025_indeterminato`) invece di `post`: la trappola cade esattamente sulla variabile indipendente centrale, quindi la data va sempre cercata sull'atto finale.<br><br>**Che cosa significa `piano_anno_fonte = delibera`** *(precisazione v1.6)*: che **numero e data dell'atto sono attestati da una fonte istituzionale**, non necessariamente che si sia letto il testo della delibera. Il comune che cita i propri estremi è sufficiente. Il campo derivato `piano_pre_post_2025` si calcola **sulla data** quando questa è nota, e solo in sua assenza sull'anno.<br><br>**Perché serve la data e non l'anno.** Le Indicazioni operative sono del 10/03/2025, pubblicate in G.U. il 22/03/2025. Calcolare la variabile sull'anno manda in `2025_indeterminato` tutti i piani del 2025, **cancellando la distinzione proprio nell'anno in cui è più informativa**. Caso d'origine: Ascoli Piceno approva il 18/02/2025 (**prima** del decreto) e Ancona il 10/07/2025 (**dopo**), e con la regola per anno risultavano identiche; con la data esatta diventano `pre` e `post`. Essendo questa la variabile indipendente centrale del paper, era il difetto più costoso del codebook. |
| `piano_anno_ultimo_stralcio` | AAAA | v. R6(b) |
| `piano_anno_min` | AAAA | v. R6(c) |
| `piano_url` | URL | Pagina di atterraggio. Se la pagina è morta e i documenti vivi: snapshot Wayback della pagina indice, URL diretti in `piano_file_elenco`, e `piano_reperimento = documenti_vivi_pagina_morta`. |
| `piano_n_file` | intero | **Numero di file scaricabili distinti** (PDF/HTML testuali), non le articolazioni logiche. Roma ha 8 fascicoli ma 10 PDF. Un PDF unico che contiene tre volumi conta **1** (Perugia). *(v1.7)* **Si escludono dal conteggio, annotandoli:** la delibera di approvazione del piano e gli altri atti amministrativi allegati; i piani di altra natura allegati per comodità (piano di rischio aeroportuale, PEE Seveso, piani provinciali). `piano_n_file` conta il **corpus documentale del piano**, non il contenuto della cartella. *(v1.5)* **I dataset tecnici pubblicati in blocco si contano a parte**, non in `piano_n_file`: Messina espone 2.357 file di cui 2.176 sono schede dei nodi critici, e conteggiarli renderebbe la variabile incomparabile fra comuni. Si registra il conteggio del corpus documentale del piano e si annota a parte la consistenza del dataset. |
| `piano_n_fascicoli` | intero | articolazione logica dichiarata |
| `piano_cartografie` | intero | conteggio **effettivo dei link**; una cifra dichiarata diversa va in `note` (Roma dichiara 289, ne linka 288) |
| `cartografie_stato` | `nessuna` / `pubblicate` / `citate_non_pubblicate` / `interattive` / `misto` / `non_censibili` | `0` da solo era ambiguo: a Sondrio significa «esistono ma non sono pubblicate» (il comunicato stampa 40/2022 le dichiara), a Belluno «ce ne sono 19 pubblicate». Nessun numero magico tipo `-1`. `misto` per il caso doppio: Bologna ha 8 tavole pubblicate negli stralci **e** 6 tavole 1:20.000 del piano generale citate e non pubblicate. Si codifica il corpus effettivamente inventariato e si annota l'altro. |
| `piano_formato` | `pdf_testo` / `pdf_scansione` / `html` / `misto` | **compilato dallo script dello Stadio 4**, non dall'agente |
| `piano_file_elenco` | lista | `{titolo, url, tipo}` con `tipo` ∈ `testuale` / `cartografia` / **`incerto`**. La disambiguazione degli incerti spetta allo script dello Stadio 4, che apre comunque i file per rilevarne il formato: più onesto che forzare l'agente a indovinare da titolo e peso. |

**Non valgono come piano comunale** (esclusione esplicita): i Piani di Emergenza Esterna (PEE) ex Seveso, prodotti da gestore o Prefettura; i piani provinciali o d'ambito; le schede di informazione sui rischi di incidente rilevante. Vanno annotati, non conteggiati. *Rischio concreto:* cercando "piano emergenza <comune>" i PEE della Prefettura escono in cima ai risultati.

### 2.3 Coinvolgimento dei rappresentanti delle persone con disabilità

| Campo | Valori |
|---|---|
| `coinvolgimento_disabili` | `0` / `1` / `2` / `3` — scala al §3 |
| `coinvolgimento_evidenza` | citazione letterale, max 300 caratteri |
| `coinvolgimento_url` | URL |
| `coinvolgimento_fonte_tipo` | `delibera` / `news_comunale` / `verbale` / `stampa` / `sito_associazione` / `altro` |
| `delibera_url` | *(v1.9)* URL della delibera di approvazione o del verbale di seduta |
| `delibera_stato` | *(v1.9, esteso in v1.10)* `letta` / `reperita_non_estraibile` / `bloccata_da_waf` / `non_reperibile` / `non_cercata` — `letta` significa che il testo dell'istruttoria è stato effettivamente estratto e valutato. *(v1.10)* `reperita_non_estraibile` vale ora **solo per i documenti illeggibili anche con OCR**: poiché l'OCR di sistema è disponibile (§5), una scansione non è più un ostacolo. `bloccata_da_waf` per l'atto che esiste e sarebbe leggibile ma il cui server rifiuta la richiesta: **non si aggira il blocco**, si registra. Caso d'origine: Caserta, dove il portale di trasparenza risponde 403 anche a uno user-agent di browser |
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

**La soglia — la modifica più importante di questa versione.** `materiali_comunicativi = si` **solo** per prodotti progettati per la cittadinanza e **distinti** dal piano e dalla sua scheda.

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

### 2.6 Altri requisiti delle Indicazioni operative 2025

| Campo | Valori | Regola |
|---|---|---|
| `coordinamento_locale` | `si` / `parziale` / `no` / `nr` | `si` solo se la struttura istituita dal Sindaco comprende **tutte** le componenti previste: servizi sanitari e sociali, terzo settore, associazioni di rappresentanza. `parziale` con obbligo di specificare quali. *Attesa:* `parziale` è il caso modale e il `si` puro quasi inesistente. Bologna ha una convenzione bilaterale con l'Azienda USL — sanitario sì, terzo settore e associazioni no → `parziale`. |
| `coordinamento_componenti` | multi-valore | `sanitario_sociale` / `terzo_settore` / `associazioni_rappresentanza` / `non_applicabile` (quando `coordinamento_locale` è `no` o `nr`) |
| `censimento_persone` | `si` / `no` / `nr` | banca dati o auto-mappatura volontaria delle persone con specifiche necessità |
| `censimento_tipo` | `banca_dati` / `auto_mappatura` / `misto` / `segnalazione_mono_rischio` / `acquisto_deliberato` | |

**`censimento_persone = si` richiede che il sistema sia operativo** *(v1.4)*. Una delibera che **approva l'acquisto** di una piattaforma di censimento è un impegno, non un censimento: si codifica `censimento_persone = nr`, `censimento_tipo = acquisto_deliberato` e `impegno_inclusivo = si` con `impegno_tipo = atto_indirizzo`. *Caso d'origine:* Macerata, delibera di Giunta del 2026 per l'acquisto di una piattaforma di censimento dei fragili, con piano del 2021.

**Incluso** *(v1.7)*: una **mappatura a livello di nucleo familiare** che registri fra i propri attributi la presenza di persone con disabilità, quando il comune la dichiara **realizzata e utilizzata per il piano**, vale `censimento_persone = si` con `censimento_tipo = banca_dati`, anche se non è un elenco nominativo di persone. Il requisito del §2.6 è che il sistema sia operativo, non che sia anagrafico. *Caso d'origine:* Treviso, «piattaforma informatica di mappatura dei nuclei familiari (numero di componenti, presenza di persone con disabilità, tipologia di edifici)», costruita su archivi comunali esistenti e dichiarata dal Sindaco come parte dell'aggiornamento del piano.

**Escluso:** un campo «difficoltà motoria / visiva / uditiva grave» dentro il **modulo di iscrizione a un servizio di allertamento** non è un censimento né un'auto-mappatura: i sistemi di allertamento sono fuori dal perimetro (§2.5) e la raccolta è incidentale. *Caso d'origine:* Fermo. Si annota.

**Esclusioni per `censimento_persone`:** i meccanismi legati a un **singolo rischio** (piani caldo/freddo, telefonia sociale estiva) e i servizi sociali ordinari non valgono `si`. Si annotano con `censimento_tipo = segnalazione_mono_rischio`, categoria **non valorizzante**. *Caso d'origine:* il Piano ondate di calore di Perugia manda volontari al domicilio di chi segnala disagi — presa in carico reale, ma mono-rischio e su auto-segnalazione reattiva, non una banca dati né un'auto-mappatura. *(v1.3)* In questi casi `censimento_persone` è **`nr`, non `no`**: l'esistenza di un meccanismo mono-rischio non è una fonte che attesti l'assenza di un censimento vero, e R4 resta valida. Altro caso: il Piano di Emergenza Caldo di Pordenone, gestito dalle Politiche sociali con l'azienda sanitaria, la Croce Rossa e associazioni di volontariato.

### 2.7 Metadati di qualità

| Campo | Valori |
|---|---|
| `confidenza` | `alta` / `media` / `bassa` — `bassa` comporta **invio automatico allo Stadio 3** |
| `ostacoli_tecnici` | multi-valore: `nessuno` / `http_5xx` / `tls_invalido` / `sito_in_migrazione` / `robots_blocco` / `pdf_non_estraibile` / `spa_javascript` / `spa_javascript_risolto` / `waf_403` / `captcha` — `nessuno` è obbligatorio quando non ci sono ostacoli e **non** attiva il ritentativo. *(v1.7)* `spa_javascript_risolto` registra l'ostacolo **superato** con successo tramite la ricetta di piattaforma: resta un dato sulla reperibilità per il cittadino, ma non attiva il ritentativo, perché i dati sono completi |
| `data_accesso` · `note` · `coder` · `query_log` | |

**`ostacoli_tecnici` è una variabile sostanziale, non un campo di servizio.** `nr` accomuna "il comune non pubblica" e "il comune pubblica ma il server è giù oggi", che per la tesi del paper sono cose diverse. La sua presenza **forza il passaggio allo Stadio 3 con ritentativo a distanza di giorni**. Casi del pilota: portale di Roma in manutenzione (503 su tutto il dominio, ancora il 08/10); Catanzaro con TLS rotto sul dominio legacy, un 522 persistente sul sito tematico e pagine che dichiarano «questo è un sito demo»; Milano che risponde 403 agli automatismi ma si apre nel browser.

---

## 3. Scala del coinvolgimento

| Codice | Etichetta | Criterio |
|---|---|---|
| **0** | Nessuna evidenza | nessuna fonte pubblica documenta un coinvolgimento |
| **1** | Menzione generica | si afferma un coinvolgimento **riferibile alla disabilità, alla fragilità o alle associazioni di rappresentanza**, senza identificare soggetti, atti o momenti |
| **2** | Coinvolgimento documentato | almeno uno tra: organizzazione nominata, tavolo o consulta convocata sul piano, consultazione pubblica, incontro con verbale o data |
| **3** | Coinvolgimento strutturato | partecipazione continuativa o co-progettuale: organismo permanente, co-redazione di sezioni, partecipazione di persone con disabilità a esercitazioni, piani individuali co-progettati |

**Il codice 1 richiede un riferimento alla disabilità** *(precisazione nuova e necessaria)*. Una formula generica su «stakeholder», «portatori di interesse», «realtà associative del territorio» o «cittadinanza» vale **0**. *Motivo:* per Milano l'agenzia in-house dichiara «coinvolgimento degli stakeholder e messa a sistema dei saperi e degli strumenti già attivi», che letteralmente soddisfaceva il criterio del codice 1 pur non nominando disabilità, fragilità né associazioni. Quella formula è boilerplate diffusissimo: senza questa precisazione i codificatori diventerebbero incoerenti su decine di comuni.

**Le esercitazioni: partecipare o esserne oggetto** *(regola v1.2)*. Il codice 3 elenca la «partecipazione delle persone con disabilità a esercitazioni». Va distinto il caso in cui le persone con disabilità **partecipano alla progettazione o alla conduzione** dell'esercitazione (codice **3**) da quello in cui sono **oggetto di un'evacuazione simulata** — una scuola, un centro diurno, un servizio socioeducativo vengono evacuati e le persone figurano come assistite (codice **2** al massimo, e solo se il coinvolgimento dell'ente o dell'associazione è documentato). È la stessa distinzione fra modello assistenziale e modello partecipativo che attraversa tutta la ricerca, e applicarla alle esercitazioni è coerente con R9.
*Caso d'origine:* l'esercitazione nazionale di Cernobbio (CO) del 7 ottobre 2025, «Verso una pianificazione di protezione civile inclusiva», con evacuazione simulata di una scuola e di un servizio socioeducativo. **Codificata 2 in attesa di evidenza** sul ruolo delle persone con disabilità nella progettazione; sale a 3 se tale evidenza emerge. È un comune non capoluogo, quindi caso di contrasto fuori campione.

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

**Regola diagnostica, da applicare a qualunque sito che restituisca un guscio costante** *(v1.6)*:
1. `GET /build.js` → **200** significa MyPortal; **404 o 410** significa un'altra piattaforma, e la ricetta MyPortal non si applica;
2. `GET /myportal/<IPA>/api/portal/info`;
3. `grep` dell'IPA nel bundle JS principale, pattern `C_[A-Z][0-9]{3}`.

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

**Regola operativa:** ogni evidenza tratta dall'osservatorio va (a) **datata rispetto all'atto** a cui si riferisce, (b) **confrontata con la fonte primaria** (delibera, verbale, comunicato del comune), e (c) **controllata nei tempi verbali** — un futuro o un condizionale segnalano un'intenzione, non un fatto, e non valgono più di `impegno_inclusivo`. Un'evidenza che esiste solo sull'osservatorio e non trova riscontro primario non supera il codice 1.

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

> **Nota sulla stabilità delle regole.** Dalla v1.0 a oggi le *regole di codifica* sono cambiate **tre volte** (la R11 della v1.11 è additiva: vincola un enum e il perimetro di `ostacoli_tecnici`, e non sposta nessun codice assegnato correttamente in precedenza): l'ampliamento del §2.4 sull'impegno (v1.1, 1 ri-codifica), il discriminante dei materiali e la soglia del censimento (v1.4, 2 ri-codifiche), più una ri-codifica per errore di applicazione (Ascoli). In più la v1.4 corregge un **difetto di disegno** sulla variabile indipendente centrale, che non impone ri-codifiche ma andava corretto prima di scalare. Tutto il resto sono valori di enum mancanti e precisazioni emerse dal contatto con i casi reali: additivi, senza effetto sui dati già raccolti. È questa la distinzione che rende il congelamento un argomento metodologico e non una formalità.

### v1.1 — correzioni di schema (additive, nessuna ri-codifica)

L'integrazione ha mostrato che **cinque enumerazioni non avevano un valore per il caso vuoto**, costringendo il codificatore a inserire valori di servizio falsi che avrebbero inquinato le distribuzioni su tutti i 109 comuni. Aggiunti: `ostacoli_tecnici = nessuno` (escluso dal trigger di ritentativo), `materiali_ambito = non_applicabile`, `coordinamento_componenti = non_applicabile`, `piano_tipo_documento = non_determinabile`, `cartografie_stato = misto`, `piano_reperimento = documenti_vivi_pagina_non_reperita`. Chiarito il caso del portale temporaneamente indisponibile (§2.2) e il discriminante editoriale dell'allegato divulgativo (§2.5). Riscritta la nota sullo user-agent (§5) dopo il riscontro del WAF su MyPortal.

**Correzione di un errore di fatto:** la v1.0 illustrava `cartografie_stato` dicendo che «a Belluno» lo zero significa «non esistono». Era sbagliato: Belluno ha 19 cartografie pubblicate. Esempio corretto.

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
| `delibera_stato` | *(v1.9, esteso in v1.10)* `letta` / `reperita_non_estraibile` / `bloccata_da_waf` / `non_reperibile` / `non_cercata` — `letta` significa che il testo dell'istruttoria è stato effettivamente estratto e valutato. *(v1.10)* `reperita_non_estraibile` vale ora **solo per i documenti illeggibili anche con OCR**: poiché l'OCR di sistema è disponibile (§5), una scansione non è più un ostacolo. `bloccata_da_waf` per l'atto che esiste e sarebbe leggibile ma il cui server rifiuta la richiesta: **non si aggira il blocco**, si registra. Caso d'origine: Caserta, dove il portale di trasparenza risponde 403 anche a uno user-agent di browser |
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
