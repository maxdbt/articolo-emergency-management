# Registro dell'arbitraggio della doppia codifica

Raccoglie le **ambiguità del codebook** segnalate dai secondi codificatori, man mano che
i lotti chiudono, e l'esito dell'arbitraggio. Serve a due cose: decidere i disaccordi, e
alimentare la revisione del codebook con la riga nel registro §8.

> **Statuto.** Le ambiguità qui elencate sono **dati**, non errori degli agenti: il κ
> serve esattamente a scoprire dove le regole non sono univoche. Un dubbio segnalato da un
> codificatore su un caso concreto vale più di una regola scritta a tavolino.

L'arbitraggio si fa **dopo** aver raccolto tutti e 12 i comuni e calcolato il κ, non caso
per caso: una regola decisa su un comune singolo rischia di non reggere sugli altri.

---

## Ambiguità segnalate

### Da `doppia-sonnet55-A` (Milano, Perugia) — 12/10/2026

| # | Campo | Caso | Nota dell'orchestratore |
|---|---|---|---|
| A1 | `piano_presente` | **Milano.** Pagina viva che descrive il piano e un'agenzia in-house (AMAT) che attesta l'aggiornamento in corso, ma **nessuna fonte dà numero e data dell'atto**. Applicata la soglia §2.2 alla lettera → `nr`. Un codificatore che accettasse «l'agenzia attesta l'aggiornamento» arriverebbe a `si` + `attestato_non_pubblicato` | **Disaccordo con la prima codifica, ed è il più importante dei 12.** Da arbitrare col κ: v. §Disaccordi |
| A2 | `piano_tipo_documento` | **Perugia.** Presentazione di 17 pagine in stile slide, articolata in 4 volumi più allegati. Scelto `estratto_sintesi`; un altro codificatore potrebbe scegliere `piano_completo` | Il §2.2 non dà un criterio per distinguere un piano *presentato in forma sintetica* da un *estratto*. Serve una soglia |
| A3 | `coinvolgimento_evidenza_forza` | **Perugia.** Zero osservato, nessuna delibera reperita, e **il capitolo di redazione tace** su chi ha scritto il piano. Usato `piano_capitolo_redazione`, ma il capitolo non dichiara nulla | **Gap reale e con effetto sulla cifra principale dei risultati.** Se il capitolo non dichiara i soggetti, non documenta il processo: il valore corretto sembra `nessuna`. Da fissare, perché la quota di zeri documentati è il risultato di punta |
| A4 | `ostacoli_tecnici` | **Perugia.** WAF F5 che risponde 503 a circa metà delle richieste, anche su `robots.txt`. Non distinguibile un blocco sul nostro IP da uno che colpirebbe anche il cittadino | Tocca R11: la regola distingue ostacoli del comune e ostacoli nostri, ma non dice dove cade un blocco **intermittente e non attribuibile**. Serve un criterio operativo |
| A5 | `cartografie_stato` | `non_censibili` è stato usato per due situazioni opposte: **Perugia** (figure incorporate in un PDF unico, nessuna tavola separata) e **Milano** (nessun documento esistente) | È lo **stesso difetto** che la v1.0 aveva corretto sostituendo lo `0` ambiguo con `cartografie_stato`: il valore riaccorpa «esistono ma non isolabili» e «non esiste niente». Serve un valore nuovo |
| A6 | R1 | **Perugia.** Aperto il PDF per cercare il capitolo di redazione (consentito da R1 dopo la v1.9) e nello sfogliarlo viste le slide dei capitoli di rischio | **Non è un gap:** R1 lo prevede già — «se nel farlo si incontra materiale di contenuto, si annota in `note` come lead per la Fase 2 e non si codifica». L'agente ha fatto la cosa giusta. Al più va reso più visibile |

### Da `doppia-opus-A` (Venezia, Trieste, Pesaro) — 12/10/2026

| # | Campo | Caso | Nota dell'orchestratore |
|---|---|---|---|
| B1 | `coinvolgimento_evidenza_forza` | **Venezia.** Verbale di seduta e **trascrizione integrale (207 pagine) letti**, quindi formalmente `atto`, ma il documento **non dice nulla su chi ha partecipato alla redazione**. Usato `comunicato_comunale` | **È la stessa lacuna di A3, da lato opposto, e insieme fanno una regola sola.** A3: il capitolo di redazione tace. B1: l'atto è stato letto e tace. In entrambi i casi la fonte è solida ma **muta sul processo**, e il campo per la v1.10 misura la solidità della fonte *che documenta il processo*. Da fissare con priorità: è la cifra di punta dei risultati |
| B2 | §3 | **Momento della consultazione.** Usato `comunicato_comunale` a Venezia (consultazione a monte, nov. 2025) e `nessuna` a Trieste (incontro con le circoscrizioni oltre un anno **dopo** l'approvazione) | La distinzione è corretta e il §4 la implica («è informazione a valle, non partecipazione a monte»), ma l'agente ha dovuto dedurla. Da rendere esplicita |
| B3 | `materiali_livello` | **È a valore singolo e deve registrare due cose.** A Trieste convivono pieghevoli da template regionale e una pagina divulgativa comunale; a Pesaro tre materiali di altre istituzioni e le pagine redazionali che li presentano | Difetto di schema: l'enum costringe a scegliere e perde l'altro dato. Candidato a diventare multi-valore |
| B4 | `materiali_livello` | **Manca un livello per «materiale di un'altra istituzione ospitato dal comune».** La regola v1.7 chiede `no` + livello che registri il tipo, ma nessun valore esprime questo tipo | Usato `pagina_web_divulgativa`, che descrive il prodotto comunale e non l'artefatto trovato. Serve un valore nuovo: la regola v1.5 esclude questi materiali, quindi devono essere registrabili |
| B5 | `censimento_tipo` | **Non ha un valore per il caso vuoto.** Con `censimento_persone = nr` e nulla trovato è stato scritto `""` | È lo stesso buco che la v1.1 ha sanato per cinque altri enum, rimasto aperto su questo |
| B6 | `ostacoli_tecnici` | **Nessun valore per il documento in busta di firma digitale.** A Pesaro 6 allegati su 18, **compresa la Relazione Generale**, sono `.p7m`; gli altri 10 sono `.zip` da 40-50 MB | **Ostacolo del comune a tutti gli effetti**: un cittadino senza software di verifica della firma non apre quei file. L'agente ha rispettato il corollario di R11 (enum chiuso, non si inventano valori) e l'ha messo in `note`. Serve il valore |
| B7 | `piano_n_file` | **Quando il WAF impedisce di contare.** A Venezia scritto 1 dichiarandolo limite inferiore; `0` avrebbe significato `attestato_non_pubblicato`, che è falso | Serve una convenzione per il conteggio parziale |
| B8 | `cartografie_stato` | **Tavole dentro archivi.** A Pesaro le tavole sono pubblicate ma dentro `.zip` per rischio: contarle richiederebbe 400 MB e l'apertura del contenuto del piano, che R1 non consente. Usato `non_censibili` | **Terza occorrenza dello stesso difetto (v. A5).** `non_censibili` ormai accorpa: figure dentro un PDF unico, tavole dentro archivi, e nessun documento esistente. Tre situazioni diverse |
| B9 | `robots_blocco` | **Quando l'esclusione non tocca ciò che serve.** Il `robots.txt` di Trieste esclude `/media/`, dove il CMS serve i file di contenuto; nessun percorso `/media/` è stato richiesto, quindi **non** codificato | Scelta corretta e conservativa. Ma la clausola rende non indicizzabili gli allegati del CMS, ed è un dato di reperibilità che andrebbe registrato da qualche parte |

---

## 🔴 Il reperto principale: **il codebook contiene le risposte**

**È un difetto del disegno, non degli agenti, e cambia come il κ va calcolato e riportato.**

Segnalato da `doppia-opus-B`, che lo ha dichiarato spontaneamente come «violazione
sostanziale della cecità, non procedurale». Ha ragione.

Il protocollo impone al secondo codificatore di leggere **integralmente** `codebook.md`.
Ma il codebook è un documento didattico, cresciuto documentando **caso d'origine per caso
d'origine** ogni regola che le undici revisioni hanno aggiunto. Quei casi d'origine sono i
comuni già codificati, e il codebook ne riporta spesso **il codice assegnato**:

- §2.5: «**Ancona**, 2 flyer per cittadini e scuole allegati alla scheda ma confezionati
  come prodotti divulgativi → **sì**»;
- §2.2: «*Caso d'origine della soglia:* **Salerno** […] `si` con `piano_n_file = 0` e
  `attestato_non_pubblicato`»;
- §2.2 e §8: «`dominio_esterno_non_collegato` […] Caso d'origine: **Avellino**, il cui
  piano 2024 sta su un dominio dedicato»;
- §2.2: «**Ancona** il 10/07/2025 (**dopo**)» — cioè la variabile indipendente centrale.

### Quanto è estesa: verificato meccanicamente

| | |
|---|---|
| comuni del campione interim nominati nel codebook | **11 su 12** (solo **Pesaro** no) |
| menzioni per i più citati | Milano 12, Venezia 8, Catanzaro 7, Isernia 5, Perugia 5, Salerno 5 |
| **comuni già codificati mai nominati nel codebook** | **1 su 34** |

Non è un problema del campione estratto: è strutturale. **Qualunque** campione tirato sui
34 comuni già codificati è contaminato, perché il codebook li nomina quasi tutti. Il
campione interim non ha scelto male — non esisteva una scelta migliore.

### Conseguenza sul κ

Il κ calcolato su questi 12 comuni **non misura quello che dichiara di misurare.** Doveva
misurare quanto il codebook è non ambiguo quando lo applicano modelli diversi; dove il
codebook enuncia il codice del comune, misura invece la capacità del secondo codificatore
di leggere e applicare un'istruzione. È una concordanza **gonfiata verso l'alto**, e in
modo disomogeneo fra variabili e comuni.

**Da non fare:** riportare il κ come se fosse pulito. **Da non fare nemmeno:** buttarlo —
resta informativo sui campi che il codebook non nomina per quel comune, e i disaccordi che
emergono *malgrado* la contaminazione sono tanto più significativi.

### Il rimedio, ed è praticabile

La contaminazione nasce dal fatto che il codebook nomina i comuni **già incontrati**. I 75
ancora da codificare sono quindi in larga parte puliti — verificato:

| | |
|---|---|
| **comuni da codificare mai nominati nel codebook** | **58 su 75 (77%)** |
| nominati | 17, tutti con **una sola** menzione, e sempre in contesti di *elenco* (le 5 assenze attestate dal registro DPC, le 8 celle vuote piemontesi, le note di piattaforma) — mai con un codice assegnato |

**Proposta:** condurre lo studio di affidabilità **sui 75**, con doppia codifica
indipendente dall'inizio su un campione estratto dai 58 puliti. È anche la prassi corretta
in sé: l'affidabilità si misura **durante** la codifica, non la si retrofitta a dataset
chiuso. Il κ sui 12 resta come misura di concordanza *in presenza di contaminazione*, da
riportare con la sua etichetta.

**Da dichiarare nel paper.** Il meccanismo è interessante e va raccontato, non nascosto: un
codebook che documenta i propri casi d'origine — che è ciò che lo rende difendibile in
revisione — **rende per costruzione impossibile la doppia codifica cieca sui comuni che lo
hanno generato**. I due requisiti di qualità sono in tensione, e la tensione va risolta
separando il campione di affidabilità dal campione che ha costruito lo strumento.

---

## ⚠️ Errore di fatto da verificare prima di correggere il §2.2 — la tabella campana

`doppia-opus-B` riferisce di aver scaricato l'elenco regionale campano e di aver trovato
che **la lettura su cui il §2.2 fonda la soglia non regge**:

- il §2.2 dice che per Salerno l'elenco ha «nelle colonne su pubblicazione e link, un
  trattino dove i comuni vicini hanno «SI» e l'URL», e conclude che «è la Regione stessa ad
  attestare l'atto e a registrare la mancata pubblicazione»;
- secondo l'agente le colonne reali sono *istat / Comune / prov / Delibera / Data / Tipo /
  **Inter Comunale** / Capofila / Provvedimento di Aggiornamento / **Link***, il «SI» sta
  nella colonna **«Inter Comunale»** (piano intercomunale) e **non** in una colonna sulla
  pubblicazione, e la colonna Link è vuota per **425 comuni su 551**, cioè nella
  maggioranza dei casi.

Se confermato, il trattino **non è** un'attestazione regionale di mancata pubblicazione, e
la motivazione scritta nel §2.2 è sbagliata — pur restando corretta la codifica di Salerno,
la cui mancata pubblicazione l'agente dice di aver **constatato direttamente** sul sito
comunale. L'agente segnala anche che applicare la regola alla lettera avrebbe prodotto un
falso `piano_n_file = 0` su **Avellino**, dove la cella Link è vuota ma il piano **è**
pubblicato su dominio esterno.

**Stato: NON corretto nel codebook.** Ho tentato di riscontrare la tabella in modo
indipendente e non l'ho reperita con una ricerca; il `robots.txt` dell'host regionale
(Drupal standard) non esclude i percorsi dei documenti, quindi la verifica è lecita e va
solo ripetuta con l'URL esatto. **Non correggo una regola del codebook su un report non
riscontrato:** è esattamente la regola che il §7.3 impone a noi — confrontare con la fonte
primaria prima di prendere per buono un resoconto. È la verifica a più alto valore
dell'arbitraggio, perché riguarda la soglia da cui dipende `piano_presente` su tutti i 109.

---

## ⚠️ Difetto del codebook accertato — la regola diagnostica del §5 dà un falso positivo

**Non è un'ambiguità, è una regola sbagliata, e va corretta prima di scalare ai 75.**

Il §5 fissa una regola diagnostica in tre passi per i siti che restituiscono un guscio SPA
costante, e il primo passo dice: *«`GET /build.js` → **200** significa MyPortal»*.

**Su Trieste è falso.** Il sito è un guscio Angular costante di 21.541 byte su qualunque
percorso, e `/build.js` risponde **200 perché il catch-all restituisce il guscio stesso**,
non perché sia MyPortal. Un codificatore che applicasse la regola alla lettera
concluderebbe «è MyPortal» e proverebbe la ricetta MyPortal, che non si applica.

La regola era già stata corretta una volta, in v1.6, dopo aver scoperto che l'avvertenza
MyPortal era sovrastimata e che Padova è «il falso amico perfetto». Questo è lo **stesso
errore a un livello più profondo**: il test `/build.js` non discrimina, perché un catch-all
risponde 200 a *qualunque* percorso, `/build.js` compreso.

**Correzione da adottare:** il passo 1 non può essere il codice di stato, deve essere il
**contenuto**. `/build.js` vale come indizio di MyPortal solo se restituisce
**JavaScript** — e non l'HTML del guscio. Verifica da aggiungere: `Content-Type`, oppure
che il corpo non inizi con `<!doctype` o `<html`, oppure che differisca dal corpo servito
su un percorso inesistente.

**Ricetta nuova, ricavata da Trieste e da aggiungere al §5** (piattaforma diversa da
MyPortal, con la stessa patologia del guscio costante):

- `GET /core/entity/it/` → configurazione d'ente, da cui il `code` (per Trieste `032006`,
  che è l'ISTAT);
- `GET /core/page/<code>/<id>/it/` → JSON completo della pagina, con `<id>` ricavato
  dall'ultimo segmento dello slug;
- `/sitemap.xml` è servito e dà il pattern degli URL.

---

## Avvertenza nuova sul §7.3 — attribuzione territoriale sbagliata

L'avvertenza del §7.3 riguarda il **riciclo temporale** dei testi dell'osservatorio di
settore. Caso nuovo, di natura diversa: il file
`abiliaproteggere.net/wp-content/uploads/2026/02/CONSULTA-LA-RELAZIONE-GENERALE-DEL-PIANO.pdf`,
che un motore attribuiva alla revisione del piano di **Venezia**, è in realtà la relazione
tecnica del piano del **Comune di Belluno** (novembre 2025, 187 pagine). Scaricato,
verificato sul frontespizio e scartato.

**Regola da aggiungere:** di ogni documento tratto da una fonte aggregante si verifica il
**frontespizio**, non solo la data. Il §7.3 chiede già di datare rispetto all'atto e di
controllare i tempi verbali; va aggiunto **di quale comune parla**.

Separatamente, un motore ha attribuito alla D.C. 41 di Trieste l'intestazione «Seduta dd.
18 novembre 2024», mentre l'estrazione diretta del PDF mostra «Seduta dd. 16 settembre
2024». **Non** è una discordanza fra fonti istituzionali ex R6-ter: è un errore del nostro
strumento, e per R11 non si registra come dato sul comune.

---

## Esposizione accidentale dichiarata — valutazione

`doppia-opus-A` ha dichiarato che, **dopo aver scritto e chiuso tutti e tre i suoi JSON**,
uno script di validazione con glob su `verifica/*.json` ha stampato una riga di sintesi per
quattro comuni non suoi (`015146`, `042002`, `054039`, `064008`), e che un `ls` iniziale
della radice gli ha mostrato i **nomi** dei file vietati.

**Valutazione: la cecità rispetto alla prima codifica è intatta, e il κ non è
compromesso.** I file visti sono **seconde** codifiche, non la prima; riguardano comuni
fuori dal suo incarico; i suoi tre codici erano già scritti e chiusi. Vedere i nomi dei
file in un `ls` non è leggerne il contenuto.

Provvedimento adottato: ai due agenti dell'ondata 2 è stato prescritto di **non fare glob
su `verifica/*.json`** e di toccare solo i propri file. Da recepire nel §1 del prompt.

La dichiarazione spontanea è il comportamento corretto e va detto nel paper: il protocollo
chiedeva di dichiarare le esposizioni, e l'agente lo ha fatto su un caso che nessuno
avrebbe scoperto.

### Da `doppia-opus-B` (Ancona, Avellino, Salerno) — 12/10/2026

Oltre ai due reperti maggiori già trattati sopra (contaminazione del codebook, tabella campana):

| # | Campo | Caso | Nota dell'orchestratore |
|---|---|---|---|
| C1 | R6-bis | **«Adottato» da chi?** Ancona: «*adottato* con Delibera **C.C.** n. 71». R6-bis distingue la Giunta che adotta dal Consiglio che approva, ma qui ad adottare è **il Consiglio**, cioè l'organo finale | **Gap reale, e cade sulla variabile `pre`/`post`.** R6-bis è nata su Caserta (Giunta che «approva» senza concludere l'iter) e non prevede il verbo «adotta» usato dall'organo giusto. Da fissare |
| C2 | `impegno_inclusivo` | **Il piano incorpora le linee guida regionali.** L'Allegato 2 del piano di Ancona è il file regionale sull'inclusione delle persone con disabilità. Il §7.5 dà `impegno_inclusivo` positivo a Osimo che «recepisce esplicitamente la D.G.R.»; ma il §2.5 esclude in modo speculare i materiali «prodotti da un'altra istituzione che il comune si limita a ospitare» | **Due regole tirano in direzioni opposte sullo stesso artefatto.** Se vale la lettura restrittiva, Ancona va a `nr` **e con lei probabilmente tutti i marchigiani** — cioè si svuota il quasi-esperimento del §7.5. Da decidere con la massima cura |
| C3 | `coinvolgimento_evidenza_forza` | **Stampa e capitolo del piano coesistono**, ma il capitolo è prescrittivo e copiato dalla D.G.R. Applicato R9 e scelto `stampa` | **Quarta occorrenza del gruppo A3/B1.** La scala non dice se `piano_capitolo_redazione` richieda un capitolo *constatativo* o basti un capitolo metodologico qualunque. Converge nella stessa regola da scrivere |
| C4 | `piano_n_file` | **Piano generale più stralci per rischio.** Ad Ancona l'hub dichiara 5 articolazioni di età diversa: contando tutto **70** file, contando il solo piano generale **1**. Scelto l'inclusivo, con il valore alternativo annotato | **Forbice 1:70 su una variabile quantitativa.** Il §2.2 dice «il corpus documentale del piano» e R6(b) tratta gli stralci come famiglia, ma nessuna regola dice se entrino nel conteggio. Disaccordo quasi certo col primo codificatore |
| C5 | `censimento_tipo`, `coinvolgimento_fonte_tipo` | **Nessun valore per il caso vuoto**, usato `""` | Conferma B5 ed estende: sono **due** gli enum rimasti senza valore vuoto, lo stesso buco che la v1.1 ha sanato per cinque altri |
| C6 | `ostacoli_tecnici` | **Un 403 applicativo non è un WAF.** Due pagine di Salerno rispondono «Non sei autorizzato ad accedere a questa pagina»: è un 403 di Drupal su contenuti spubblicati, servito a chiunque, browser compreso. Usato `waf_403` con la distinzione in `note` | Ostacolo del comune (R11) e va registrato, ma `waf_403` ne travisa la natura: manca un valore per «contenuto rimosso o non autorizzato» |
| C7 | R11 vs robots.txt | **Un `robots.txt` che esclude l'API di una SPA.** Avellino è un Angular kPortal il cui unico contenuto passa da `/kapi`, che il suo `robots.txt` **esclude**. Il §5 dice che un guscio SPA «non autorizza mai a codificare `nr`» e impone di scavare; il protocollo dice che se il percorso è escluso «non si procede» | **Contraddizione reale fra due regole**, quando l'unico modo di scavare è il percorso escluso. L'agente ha rispettato `robots.txt` — scelta corretta — e dichiarato il limite. La precedenza di `robots.txt` va scritta esplicitamente |

**Un reperto sostanziale da questo lotto:** **Avellino** è ora uno zero **documentato
dall'atto** nel senso pieno. L'agente ha scaricato e letto integralmente la D.C.C. n. 2/2024
del 07/02/2024 (35 pagine, verbale di seduta compreso), che ricostruisce tutta l'istruttoria
— affidamento al geologo incaricato, finanziamento regionale POC, trasmissione elaborati,
determina, pareri dei dirigenti — e in 35 pagine `disabil*`, `fragil*`, `anzian*` e
«specifiche necessità» **non compaiono mai**; «associazioni» compare una sola volta, nel
deliberato, per «portare a conoscenza» il piano, cioè informazione a valle esclusa dal §4.

### Da `doppia-sonnet55-B` (Catanzaro, Isernia) — 12/10/2026

Entrambi con `confidenza = bassa`, quindi entrambi allo Stadio 3.

| # | Campo | Caso | Nota dell'orchestratore |
|---|---|---|---|
| D1 | `piano_tipo_documento` | **Isernia.** Nessun criterio per decidere fra `piano_completo` e `non_determinabile` quando le cartografie non si possono aprire. Scelto `piano_completo` con cautela | Interagisce con la regola del §2.2 che impone `non_determinabile` quando il piano non è pubblicato: qui il piano **è** raggiungibile ma non ispezionabile per intero. Caso intermedio non coperto |
| D2 | `cartografie_stato` | **Nessuna regola per il PDF non sfogliabile senza violare R1.** Usato `non_censibili` | **Quarta occorrenza** del difetto (v. A5, B8). `non_censibili` accorpa ormai: figure in un PDF unico, tavole in archivi, PDF non ispezionabile per R1, e nessun documento esistente |
| D3 | `piano_reperimento` | **Catanzaro.** La vecchia sezione `/files/` è viva ma il nuovo sito WordPress non la linka. Codificato `documenti_vivi_pagina_non_reperita` e non `documenti_vivi_pagina_morta`; «la distinzione non è netta» | I due valori sono stati introdotti in momenti diversi (v1.0 e v1.1) e il confine non è mai stato scritto. Da definire: *pagina morta* = esisteva e non risponde; *pagina non reperita* = non se ne trova nessuna |
| D4 | `censimento_tipo` | **Conferma B5/C5**, terza segnalazione indipendente. A Catanzaro messo `segnalazione_mono_rischio` per una pagina «SOS Caldo» **basandosi solo sul titolo**, senza aprirla | La mancanza del valore vuoto spinge a riempire il campo su base debole. Da sanare |

**Nota sul vincolo d'ambiente, che qui ha morso davvero.** L'agente segnala che su
**Catanzaro** il piano resta `s.d.` *anche* perché Wayback non era raggiungibile: il
`Last-Modified` del PDF (26/03/2025) è solo la data del ricaricamento e avrebbe prodotto un
falso `post` sulla variabile indipendente centrale. Ha applicato il vincolo del §2.2 e
lasciato `s.d.` con `piano_anno_incerto = si`. **È l'applicazione corretta**, ed è anche la
dimostrazione che R11 e il vincolo del §2.2 funzionano: senza di essi quel comune sarebbe
finito fra i post-decreto per un artefatto di caricamento.

Su **Isernia** la stessa trappola, già descritta nel §2.2 come caso d'origine: file datati
04/04/2025 sulla piattaforma, testo che usa il censimento **2001** e metadato PDF che
indica il 2005. Lasciato `s.d.`, con indizio forte per `pre`.

---

## §6 — elenchi nominativi: prima occorrenza accertata nel progetto

Il §6 del codebook dice: «**Elenchi nominativi di persone con disabilità: non conservare il
documento.** Annotare l'occorrenza e segnalarla» e chiudeva con «Nel pilota non ne sono
stati incontrati». **Ora ne sono stati incontrati**, e la frase va aggiornata.

| Comune | Occorrenza | Trattamento |
|---|---|---|
| **Isernia** | nelle parti A e C del piano, riferimenti a persone con disabilità fra cui **un elenco nominativo da aggiornare** | L'agente non l'ha codificato né copiato, e l'ha segnalato come traccia per la Fase 2. Condotta corretta |
| **Ancona** | «Allegato 2 (elenco persone con disabilità o specifiche necessità)» | Già rilevato dalla prima codifica: «non aperto, dati personali: non conservato» |

**Verifica di conformità eseguita dall'orchestratore (12/10/2026).** Controllato che nulla
contenente dati personali sia rimasto: nel repository non c'è alcun PDF, archivio o testo
estratto dai piani; gli unici file di lavoro degli agenti stanno in `/tmp`, fuori dal
repository e fuori da git, e **nessuno riguarda Isernia**. L'unico estratto di piano
presente (Catanzaro) è stato controllato per pattern di dati personali: i due riscontri
sono **slug di URL** di servizi di stato civile («attribuzione cognome»), non dati di
persone. `/tmp` non è stato ripulito perché un agente è ancora in esecuzione; va svuotato
alla chiusura.

**Implicazione per la Fase 2, da mettere nel suo codebook.** La bozza della Fase 2 lo
prevedeva già al §3 e ora ha una conferma empirica: la Fase 2 legge i piani per intero e
**incontrerà sistematicamente** questi allegati. La regola del §8.4 della bozza — lo script
non estrae il testo di quelle sezioni e l'agente non le riceve — non è una cautela teorica.

---

## ESITO DELL'ARBITRAGGIO — 12 ottobre 2026, codebook v1.12

Arbitrati tutti e 7 i disaccordi. **4 ri-codifiche**, di cui una ribalta una mia
normalizzazione della v1.11.

| Comune | Variabile | 1ª | 2ª | **Esito** | Chi aveva ragione |
|---|---|---|---|---|---|
| **Milano** | `piano_presente` | `si` | `nr` | **`nr`** | 2ª — la soglia §2.2 richiede l'atto **con numero e data**, e non esiste: 16.897 atti cercati, nessuna approvazione; AMAT attesta un aggiornamento *in corso*. **Ribalta la normalizzazione v1.11**, che aveva seguito l'illustrazione v1.5 invece della soglia v1.8 |
| **Venezia** | `materiali_comunicativi` | `si` | `no` | **`no`** | 2ª — `si` + `pagina_web_divulgativa` era l'unica combinazione di quel tipo su 34, e il §2.5 dichiara quel livello sotto soglia |
| **Venezia** | `censimento_persone` | `nr` | `si` | **`nr`** | 1ª — la 2ª ha codificato da una **previsione interna al piano**, che R1 assegna alla Fase 2 e che non attesta un sistema operativo. Il codificatore di Palermo, sullo stesso tipo di evidenza, si è correttamente rifiutato: la v1.12 scioglie l'incoerenza |
| **Pesaro** | `materiali_comunicativi` | `nr` | `no` | **`nr`** | 1ª — l'unico artefatto era di un'altra istituzione (Commissario per le persone scomparse): non è un prodotto comunale sotto soglia, è assenza di prodotto |
| **Salerno** | `materiali_comunicativi` | `nr` | `no` | **`nr`** | 1ª — idem, norme comportamentali della Giunta regionale della Campania |
| **Perugia** | `piano_anno` | `2024` | `s.d.` | **`s.d.`** | 2ª nel merito — il 2024 era la data di caricamento del PDF, il contenuto usa i residenti al 31/12/2014. La regola lo permetteva alla lettera: da qui l'estensione del vincolo |
| **Catanzaro** | `piano_anno` | `2014` | `s.d.` | **`2014`** | 1ª — il 2014 poggia su dichiarazione in pagina **+** copertina del PDF **+** snapshot indipendente. ⚠️ La 2ª è arrivata a `s.d.` perché **priva di Wayback e dell'archivio locale**: questo disaccordo misura il nostro accesso, non il codebook, e va escluso dall'interpretazione del κ |
| **Palermo** | `coordinamento_locale` | `nr` | `parziale` | **`nr`** | 1ª — `parziale` poggiava su un dispositivo **mono-rischio e stagionale** (piano ondate di calore), che non è la struttura delle Indicazioni |

**Più una ri-codifica non nata da un disaccordo:** **Padova**, `materiali_comunicativi` da
`nr` a `no`, per l'invariante livello↔soglia introdotto in v1.12 e applicato a tutti i 34.
Era l'unico record con un livello valorizzato e `nr`.

**Bilancio per codificatore:** la seconda codifica ha avuto ragione **3 volte su 7**, la
prima **4 volte su 7**. Nessuno dei due domina, che è il segno che i disaccordi nascevano
da regole incomplete e non da negligenza.

### Regole scritte nel codebook (v1.12)

R12 (fonte muta sul processo) · mappatura deterministica livello→soglia dei materiali con
invariante eseguibile · materiale generico di altra istituzione ≠ prodotto sotto soglia ·
correzione della soglia di `piano_presente` sul caso Milano, con il principio che fra
esempio illustrativo e soglia **prevale la soglia** · estensione del vincolo su
`data_pubblicazione_pagina` · struttura mono-rischio ≠ `coordinamento_locale` ·
`censimento_persone` non si valorizza da previsioni del piano · correzione del passo 1
della regola diagnostica del §5 e ricetta del CMS di Trieste · attribuzione territoriale
nel §7.3 · 6 valori di enum mancanti.

---

## 🔴 Bug trovato arbitrando: il censimento era un ibrido di due codificatori

**Scoperto per caso**, controllando perché le cifre non quadravano dopo le ri-codifiche, e
sarebbe rimasto invisibile: `censimento_fase1.csv` è generato, nessuno lo legge a mano, e
i valori sbagliati erano plausibili.

`consolida.py` faceva **prevalere `verifica/` su `raccolta/`**, campo per campo. È la
semantica giusta per lo Stadio 3, dove `verifica/` **corregge** la prima codifica — ma
`verifica/` ospita ora anche la **doppia codifica cieca**, che è una misura *indipendente*
e non una correzione. Risultato: i valori del secondo codificatore sovrascrivevano in
silenzio quelli arbitrati, su tutti e 12 i comuni del campione.

Effetti accertati prima del filtro: il CSV dava **Catania** come `attestato_non_pubblicato`,
**Catanzaro** come `documenti_vivi_pagina_non_reperita` e **Avellino** come
`dominio_esterno_non_collegato` — tutti valori che **nessun JSON di `raccolta/`
conteneva**. Catanzaro risultava inoltre `s.d.` e quindi fuori dal conteggio `pre`/`post`,
cioè **la variabile indipendente centrale era alterata**.

**Correzione:** `consolida.py` esclude i record il cui `coder` inizia per `doppia`,
stampa quali ha escluso, e conserva la precedenza dello Stadio 3 per i record di verifica
veri. Verificato a valle: il CSV ora coincide con i JSON su tutte le variabili chiave,
divergenze **zero**.

**Lezione, da mettere in metodologia:** `verifica/` è stata riusata per due scopi
incompatibili — correggere e misurare — e la pipeline non distingueva. Il kappa non ne è
stato intaccato, perché `affidabilita.py` legge le due cartelle separatamente e filtra
per `coder`; ne è stato intaccato il **censimento**. Da qui in avanti il filtro è nel
codice.

---

## Disaccordi con la prima codifica

Da compilare con l'output di `scripts/affidabilita.py` dopo i 12 comuni. Annotazione
provvisoria sui casi già visibili:

**Milano `piano_presente`: prima codifica `si` (`attestato_non_pubblicato`), doppia `nr`.**

Il secondo codificatore potrebbe avere ragione, e questo riaprirebbe una normalizzazione
fatta il 12/10. La soglia del §2.2 richiede «l'attestazione **dell'atto specifico, con
numero e data**, da parte di una fonte istituzionale». Su Milano:

- la prima codifica riporta di aver cercato **16.897 atti** di Giunta e Consiglio
  nell'archivio ufficiale senza trovare «nessun atto di approvazione, adozione, indirizzo
  o incarico sul piano»;
- se l'atto non esiste — o non è attestato con numero e data — **la soglia non è
  raggiunta**, e `attestato_non_pubblicato` non si applica;
- Agrigento, Salerno e Pescara, gli altri tre della famiglia, hanno tutti **gli estremi
  dell'atto** attestati da una fonte istituzionale. Milano no.

Se l'arbitraggio conferma, Milano esce dalla famiglia «il piano esiste, non è pubblicato»
e diventa un caso diverso e più grave: **non risulta che il piano esista**. Il §2.2
andrebbe precisato sul punto, perché la v1.5 citava Milano fra i casi d'origine della
regola, e questo è ciò che ha portato alla normalizzazione del 12/10.

⚠️ Resta un'alternativa da verificare prima di decidere: `delibere.comune.milano.it` ha
resettato la connessione, quindi l'archivio delle deliberazioni **non è stato interrogato
in questa sessione**. Se l'atto è lì, il caso torna `si`. Va ritentato prima
dell'arbitraggio: è una verifica a valore alto, perché decide la classificazione del
comune più grande del campione.

---

## Limiti di ambiente di questa sessione, da dichiarare

- **`web.archive.org` fuori dall'allowlist:** il passo 2 del protocollo §5 (Wayback CDX)
  non è stato eseguibile. Gli agenti hanno applicato R11 — nessun `nr` attribuito per
  questo motivo — e hanno abbassato la `confidenza`. Incide soprattutto sull'anno del
  piano di Perugia e sullo stato del piano di Milano.
- **`*.fvg.it` fuori dall'allowlist:** riguarda **Trieste**, il cui piano è pubblicato sul
  repository regionale friulano, l'unica fonte che porterebbe `piano_anno_fonte` al rango
  `delibera`. Il secondo codificatore ha quindi avuto **meno fonti del primo**: un
  eventuale disaccordo su Trieste misura il nostro accesso, non l'ambiguità del codebook,
  e va escluso dal κ o ricodificato.

---

## Verifiche aperte dalla raccolta sui 75

### ⚠️ Rilettura dei 24 `coinvolgimento_evidenza_forza = atto` (aperta)

La precisazione v1.13 a R12 — **l'iter istituzionale non è l'istruttoria** — impone di
rileggere i record che hanno `atto`. Un atto che elenca solo «proposta della Giunta, parere
della Commissione consiliare» verbalizza la propria procedura e **non** dice chi ha
contribuito a redigere il piano: vale `nessuna`, non `atto`.

Casi d'origine del discriminante: **Livorno** (ATI affidataria, gruppo di lavoro interno,
Regione, Provincia, volontariato, gestori dei servizi, Collegio dei Periti, dipendenti,
cittadini → `atto`) contro **Savona** (solo proposta di Giunta e parere di Commissione →
`nessuna`).

**Perché va fatta a mano.** Ho tentato uno screening automatico e **non è affidabile**:
distinguere «Servizio Protezione Civile della *Regione*» (soggetto esterno) da «Servizio
Protezione Civile del *Comune*» (ufficio interno) richiede di leggere la stringa, non di
cercare parole chiave. Lo screening dava 14 record su 24 come candidati, quasi tutti falsi
positivi.

**Impatto potenziale:** la quota di «zeri documentati da un atto» è la cifra principale dei
risultati, e questa precisazione può abbassarla. Da chiudere prima di pubblicare, non prima
di finire la raccolta.

### Ambiguità segnalate dai lotti, non ancora decise

| Lotto | Caso | Stato |
|---|---|---|
| Liguria | **Edizione comunale di testo altrui.** La brochure «Protezione Civile in famiglia» di La Spezia è edita dal Comune con prefazioni di Sindaco e assessore, ma i testi sono dichiarati di DPC e Regione Valle d'Aosta e non dicono nulla del territorio spezzino. Codificata `nr` applicando la regola v1.12 sul materiale generico di altri | **Da decidere:** conta la veste editoriale del comune o il test «dice qualcosa di quel territorio»? La v1.12 ha scelto il secondo, e la codifica è coerente; ma il caso è più forte degli altri, perché il comune ci mette la firma politica |
| Liguria | **Frase prescrittiva da modello che contraddice il frontespizio.** Il piano di La Spezia dice che durante la stesura il Comune collabora con terzo settore e associazioni di rappresentanza, in un paragrafo da template, mentre il frontespizio elenca un gruppo di lavoro tutto interno. Non codificata (R1/R9) | **Da aggiungere al §4** come falso positivo: è il gemello del capitolo prescrittivo di Ancona |
| Toscana | **`piano_anno_ultimo_stralcio` oltre la soglia del decreto.** Grosseto ha piano generale 2021 (`pre`) e un'integrazione del 30/01/2026 che riguarda **proprio** le persone fragili. R6(b) calcola il pre/post sul generale, quindi il comune risulta `pre` | **Da dichiarare nel paper.** La regola è giusta — il piano generale è quello in vigore — ma il caso mostra che la variabile dipendente può muoversi *dopo* la soglia senza che la dipendente lo registri. Candidato a un indicatore secondario |
| Liguria, Toscana | **Confine fra «stralcio» e «fascicolo aggiornato»** (R6b vs R6c). Genova e Savona applicano R6(c) con `piano_anno_min`, Imperia R6(b) con l'ultimo stralcio, e l'aggiornamento n. 4 di Imperia riguarda un solo scenario di rischio | **Da precisare:** il discriminante proposto è se il documento aggiornato **sostituisce** un fascicolo esistente (R6c) o **aggiunge** una trattazione per un rischio specifico (R6b) |

### Ricette di piattaforma nuove, da portare nel §5

- **Plone/Volto** (La Spezia): `/++api++/` davanti al percorso restituisce il JSON,
  `/@@download/file` scarica gli allegati. Senza, i link `.pdf` restituiscono il guscio SPA.
- **Municipium** (Savona, Imperia, Ancona): allegati su
  `municipium-images-production.s3-eu-west-1.amazonaws.com/s3/<id>/allegati/...`
- **Catena TLS incompleta** (Savona, `documentale.comune.savona.it`): il server non serve
  l'intermedio Let's Encrypt. L'agente ha scaricato l'intermedio dalla fonte ufficiale e
  verificato la catena fino alla radice **senza mai disabilitare la verifica**, che è la
  condotta corretta. Non registrato in `ostacoli_tecnici` perché i browser completano la
  catena da soli — da riverificare.

### Verifiche sulla variabile centrale aperte dal lotto Piemonte A

| Comune | Caso | Perché va verificato |
|---|---|---|
| **Novara** | `post` con `piano_data_approvazione = 2025-07-24` ricavata dalla **convocazione** del Consiglio (punto 4: «Approvazione dell'aggiornamento del Piano… anno 2025», non ricorrente nelle altre 21 convocazioni 2025) più la risposta all'interrogazione 18/2026 che conferma «aggiornato nel 2025». Il testo della delibera non è stato letto | La data **non viene dall'atto** ma dalla sessione in cui era all'ordine del giorno: l'approvazione in quella data è **inferita** dalla non ricorrenza. Il `piano_anno_incerto = si` e la `confidenza = bassa` lo instradano già allo Stadio 3, ed è giusto così, ma è un `post` sulla variabile indipendente centrale che poggia su un'inferenza. Da chiudere leggendo la delibera |
| **Novara** | PDF del piano servito con lunghezza dichiarata ma **privo di trailer/xref** e con font illeggibili: `pdftotext` e `pypdf` falliscono | Può essere un **difetto del file pubblicato dal comune**, cioè un dato di reperibilità, oppure un problema di trasferimento. Registrato `pdf_non_estraibile`. Da riaprire in browser e con OCR in locale, dove si decidono anche `piano_tipo_documento` e la data |
| **Alessandria** | Titolo del link «Piano comunale 2022» contro frontespizio «Luglio 2021». Codificato 2022 da `titolo_file` con `incerto = si` | Il vincolo v1.12 copre `data_pubblicazione_pagina`, non il conflitto fra titolo e frontespizio. Irrilevante per `pre`/`post` (entrambi `pre`), ma il criterio va scritto |
| **Asti** | `piano_presente = nr` con `contenuto_rimosso`: la stampa del 2020-2021 riferisce piano e sintesi online, approvati in Consiglio, ma le URL sono 404 e la scheda comunale cita solo la D.G.C. 159/2024 che **affida** l'aggiornamento | Caso nuovo: un piano **documentato solo dalla stampa** e oggi non più pubblicato. Non è `no` (nessuna fonte attesta l'assenza) e non raggiunge la soglia di `piano_presente` (nessun atto con numero e data). Da decidere se `contenuto_rimosso` richieda una prova **istituzionale** della pubblicazione passata |

**Reperto da seguire — Alessandria, «Io mi abilito» (2019):** auto-mappatura delle persone
con disabilità e anziani presentata dal sindaco «in occasione dell'aggiornamento del
Piano», con rete prevista con Disability Manager, ASL, medici di base e associazioni, ma
**al futuro** e solo da stampa. Non vale oltre `impegno_inclusivo` per R2 e §4. Se un atto
o comunicato datato ne attestasse il funzionamento, sposterebbe `censimento_persone`.

**Reperto — Torino:** è l'unico atto del dataset che nomina esplicitamente la disabilità
nell'istruttoria («strategie per la disabilità sviluppate in accordo con il **Disability
Manager**»). Resta codice 0 perché il Disability Manager è un dirigente comunale e non
rappresentanza (§4, R9), ma l'agente segnala che un secondo codificatore potrebbe dare 1.
**Da arbitrare se ricorre:** un referente interno sulla disabilità conta per il codice 1?
La mia posizione provvisoria è **no** — il codice 1 richiede un riferimento alla
disabilità *in un'affermazione di coinvolgimento di soggetti esterni*, e un dirigente
interno è l'amministrazione che parla a sé stessa — ma va scritta solo se il caso si
ripresenta, per non legiferare su un comune solo.

---

## Arbitrato di Trento (13/10/2026) — l'unico candidato al codice 3 dei 109

**Esito: codice 2 confermato. Il dataset chiude senza alcun codice 3.** Regola nata
dall'arbitrato: **R13**, codebook v1.22, con il testo completo al §3.

### La domanda

Il criterio del codice 3 elenca fra le sue forme l'«organismo permanente». Trento ne ha
uno in senso pieno — il **Tavolo Città di Trento «Graziella Anesi» per l'inclusione delle
persone con disabilità**, protocollo approvato con G.C. 13 del 22/01/2024, una quindicina
di cooperative e associazioni aderenti — e il piano lo nomina: Scheda ORG 9, p. 48, «La
mappatura viene realizzata grazie alla collaborazione del Servizio Welfare e coesione
sociale, del tavolo Graziella Anesi e delle associazioni e cooperative sociali aderenti».
La domanda è se quella collaborazione riguardi la **redazione** del piano (R1) o
un'**attività** che il piano descrive.

### La decisione e il perché

Letto alla lettera, «organismo permanente» porterebbe al massimo della scala qualunque
comune che abbia una consulta sulla disabilità — istituto ordinario dei regolamenti
comunali — e l'abbia coinvolta una volta. Il 3 misurerebbe allora l'**esistenza di un
organismo**, un fatto sull'organizzazione dei servizi sociali, invece della **continuità
della partecipazione**, che è l'oggetto della ricerca. Da qui R13: la permanenza richiesta
è permanenza **nella pianificazione**.

Il test in tre passi dà esito negativo su tutti e tre:

| Verifica | Trento |
|---|---|
| L'organismo è nel resoconto che il piano fa della propria redazione? | **No.** La Prefazione al Piano elenca uffici comunali, PAT, APSS, gestori dei servizi e volontariato di protezione civile, e **non nomina il Tavolo** |
| Compare in `coordinamento_locale`? | **No.** `nr`; nelle funzioni di supporto (FUSU) non siedono associazioni di rappresentanza |
| L'atto di approvazione lo elenca fra i soggetti dell'istruttoria? | **Non verificabile:** l'atto di approvazione della revisione 2025 non è reperibile |

Il contributo documentato del Tavolo è di **aver veicolato un modulo online** compilato
volontariamente dalle persone che rappresenta. Per R9 questo sta più vicino all'essere
**fonte di un dato che l'amministrazione ha progettato** — cioè oggetto del censimento —
che al co-progettare una sezione del piano.

### Il divario da registrare, che è il reperto

Lo scarto è interno al piano stesso: la **Prefazione**, che è il luogo in cui il piano
dichiara chi lo ha scritto, non nomina il Tavolo; la collaborazione compare **solo** nelle
schede della mappatura. Il comune più inclusivo dei 109 sui prodotti informativi tiene la
rappresentanza fuori dal resoconto della redazione. È la stessa figura del caso Genova
(sentite in convegno, assenti dal tavolo che scrive), qui per di più entro un unico
documento.

### Perché i video LIS non alzano il codice

La prova di co-progettazione più forte di tutto il dataset riguarda i **materiali**:
Scheda INFO 1, «progettazione e realizzazione con ENS di brevi filmati sul piano», e gli
8 video in Lingua dei segni del 19/11/2025 fatti «in collaborazione con l'Ente nazionale
sordi e il Tavolo Graziella Anesi». Non entra nella scala del coinvolgimento per una
ragione di disegno, non di merito: quei video sono **già misurati** da `materiali_tipo` e
`materiali_livello`, e sono l'**unico `lis` dei 109**. Farli pesare anche sulla dipendente
conterebbe due volte lo stesso fatto e renderebbe Trento incomparabile con gli altri 108,
dove i materiali non hanno mai mosso il codice. La Fase 1 misura la partecipazione alla
**redazione**; la co-progettazione dei prodotti informativi è un reperto per la Fase 2.

### Decisioni collaterali confermate

- **`censimento_persone = si`** (l'agente la segnalava come discutibile sotto R12). Non è
  il solo piano a parlare: la Scheda ORG 8 cita un protocollo Comune-APSS con numero e
  data (prot. 149307 del 26/05/2022) e un parere privacy (prot. 165050 del 10/06/2022) su
  elenchi trasmessi bimestralmente **dal 2015**, e la pagina comunale «Protezione civile»
  espone indipendentemente la mappa «Ppcc 04 Luoghi e persone». Fatto compiuto, due fonti,
  una esterna al piano. La cautela della nota 17/p. 34 («il lavoro è in corso di
  esecuzione») riguarda la mappatura 2025, non gli elenchi APSS.
- **`piano_pre_post_2025 = 2025_indeterminato`** resta. È l'unico valore indeterminato dei
  109 sulla variabile indipendente centrale, e resta tale perché l'atto di approvazione
  non è reperibile e R6-bis impone di escludere che la revisione sia solo *adottata*. Va
  però registrato che il testo pubblicato cita fatti posteriori al 22/03/2025 (Sindaco
  proclamato il 06/05/2025, Giunta costituita il 12/05/2025 con decreto sindacale 37/2025,
  schede «primavera 2025»): la **versione pubblicata è certamente posteriore alle
  Indicazioni operative**, ed è un indizio forte di `post` che solo l'atto può chiudere.
  Da riprendere allo Stadio 3.
- **`coinvolgimento_evidenza_forza = piano_capitolo_redazione`** confermato: la G.C.
  13/2024 è stata letta, ma è l'atto che **istituisce il Tavolo**, non un atto
  sull'istruttoria del piano.

### Condotta da registrare

L'agente dichiara un proprio errore: ha scaricato **una** pagina di `ildolomiti.it`
**prima** di leggerne il `robots.txt`, che nomina `anthropic-ai`. Il contenuto **non è
usato come fonte** — tutte le informazioni sono confermate dal comunicato del Comune — e
nessun'altra richiesta è stata fatta su quell'host. Registrato qui perché un protocollo
che vale solo quando non viene violato non è un protocollo.

---

## Domanda chiusa: il Disability Manager (lotto Piemonte A → v1.22)

Il lotto Piemonte A lasciava aperto se un **referente interno sulla disabilità** nominato
nell'istruttoria valga il codice 1, con la mia posizione provvisoria («no») da scrivere
*solo se il caso si ripresenta*. Sull'universo chiuso il caso ricorre in **quattro**
comuni — Torino, Alessandria, Treviso, Cosenza — e **tutti e quattro i codificatori hanno
assegnato 0 indipendentemente, senza che la regola fosse scritta**. La regola entra nella
lista nera del §4 (v1.22) per fissare una convergenza già avvenuta, non per decidere un
caso.

---

## Verifica chiusa: rilettura a mano dei 42 record con `forza = atto` (13/10/2026)

La v1.13 aveva aperto questa verifica e imposto che fosse **manuale**: distinguere
«Servizio Protezione Civile della Regione» (esterno) da «Servizio Protezione Civile del
Comune» (interno) richiede di leggere la stringa, non di cercare parole chiave. Riletti
tutti e 42 in sei gruppi, confrontando `soggetti_consultati` e `coinvolgimento_evidenza`
con il discriminante.

**Esito: 42 su 42 confermati. Nessuna ri-codifica, nessuna normalizzazione. La quota di
zeri documentati non si abbassa.**

### Le tre ambiguità emerse, e come sono state chiuse (v1.23)

| Ambiguità | Comuni che l'hanno rivelata | Decisione |
|---|---|---|
| L'atto nomina una **struttura amministrativa come proponente** e nessun soggetto esterno: iter istituzionale o chi ha redatto? | Trieste, Palermo, Napoli, Pistoia | Conta la **natura del soggetto, non il verbo**. Solo organi deliberanti e pareri di rito → `nessuna`; una struttura amministrativa (Settore, Servizio, Dipartimento, Ufficio) o qualunque soggetto esterno → `atto`. Nominare l'ufficio risponde alla domanda: la redazione è stata interna a quella struttura |
| `delibera_stato` descrive l'atto di **approvazione** o quello da cui vengono i **soggetti**? | Caltanissetta | Quello da cui vengono i soggetti: la v1.13(c) ammette già un atto diverso da quello di approvazione. Senza la precisazione lo stesso record era codificabile in due modi opposti |
| La **registrazione di un convegno** con interpretariato LIS è un materiale comunicativo? | Ascoli Piceno | No: il discriminante è il **destinatario** (professionisti con crediti formativi), non il formato. Ma il confine va dichiarato nel paper, perché nell'universo gli artefatti in LIS sono **due**, non uno |

### I sei reperti della rilettura

**1. Il reperto centrale: sei piani post-decreto con lo zero documentato.** Approvati *dopo*
le Indicazioni operative, con l'atto letto che elenca chi ha contribuito alla redazione, e
nessuna associazione di rappresentanza fra loro:

| Comune | Approvazione | Chi l'atto nomina |
|---|---|---|
| **Forlì** | 30/07/2025 | Comitati Territoriali di Quartiere (4 incontri), Associazioni di Volontariato di PC, dirigenti del COC, **Ordini delle Professioni tecniche**, NIER Ingegneria, cartografo GIS |
| **Cagliari** | 15/04/2026 | ART s.r.l. affidataria, Ufficio PC, **due tavoli tecnici** (servizi interni 15/05/2025, enti esterni 15/07/2025), Municipalità di Pirri |
| **Lucca** | 19/05/2026 | Regione e Provincia (pareri preventivi), partner tecnici CiVa (ISIG, QueSiTe), Settore proponente |
| **Udine** | 25/05/2026 | l'Amministrazione come revisore, uffici e COC, PC regionale; coinvolgimento degli «stakeholders» rinviato a **dopo** l'approvazione |
| **Vicenza** | 02/07/2026 | Settore PC del Comune e Studio ADGEO (redazione), Commissione Tecnica Provinciale, Regione |
| **Pescara** | 01/09/2026 | DI.VAL. srl affidataria, Agenzia Regionale di PC (che **condiziona** l'approvazione al recepimento delle osservazioni), Commissione «Politiche Sociali e della Salute» |

Non è «non abbiamo trovato prove»: è l'elenco dei soggetti, dopo il decreto, in cui le
persone con disabilità non ci sono. **Forlì è l'esemplare**: quattro incontri con i
comitati di quartiere, il volontariato, gli ordini professionali — il comune sapeva
consultare, ha consultato cinque categorie, e le Indicazioni erano già in vigore.
Da notare l'ironia documentale di **Pescara**: il parere viene dalla Commissione consiliare
«Politiche Sociali e della Salute», e non ne risulta alcuna osservazione sul tema.

**2. Trieste, lo zero più forte del dataset.** La delibera non tace sulla consultazione: la
**esclude espressamente** — il piano «pur non rientrando tra le fattispecie sottoposte a
consultazione obbligatoria di cui all'art. 24 punto 9) del Regolamento». L'amministrazione
afferma che la consultazione non era dovuta. *(Avvertenza: il PDF è una scansione, letta per
rendering visivo; l'elenco completo dei soggetti richiederebbe OCR in locale.)*

**3. Caltanissetta, il coinvolgimento associativo più profondo dei 109 — ed è uno zero.**
Tre ODV di protezione civile figurano come «**co-redattori**» della Parte D del piano
(procedure operative del volontariato). Codice 0, perché sono componenti del sistema di
protezione civile e non rappresentanza delle persone con disabilità (§4, v1.23). Il reperto
conta: **il sistema sa co-redigere con le associazioni quando le considera competenti.**

**4. Fermo, la conferenza di servizi decisoria.** Il piano è stato trasmesso ex artt. 14 e
14-bis L. 241/1990 a **diciotto** enti, autorità e soggetti privati nominati uno per uno —
Prefettura, Regione, Provincia, Demanio, Questura, Carabinieri, VVF, Guardia di Finanza,
Guardia Costiera, ARPAM, ASUR, gestori Seveso. Nessuna associazione di rappresentanza.
Quando l'amministrazione vuole consultare in modo formale e tracciato, sa farlo.

**5. Verona e Roma: l'assenza messa a verbale.** Entrambe le istruttorie sono ricostruite
integralmente (Verona: tecnico incaricato, Commissione Provinciale, 8 Circoscrizioni con
osservazioni accolte; Roma: Dipartimento redattore, Municipi con quattro verbali nominati),
ed entrambe elencano i destinatari del piano **a valle** — fra cui le organizzazioni di
volontariato — distinguendoli dai soggetti consultati a monte. È la distinzione che la
ricerca misura, scritta dalle amministrazioni stesse.

**6. Il «no» che nessuno dichiara.** In 42 atti letti, **nessuno** attesta di avere
*deliberatamente escluso* la rappresentanza, e nessuno spiega perché non l'abbia coinvolta.
L'assenza è constatabile ma non è mai motivata: non è una scelta documentata, è un'assenza
di domanda. Per il paper è il punto da non lasciare implicito.

### Che cosa la rilettura NON ha potuto chiudere

- **Pistoia** e **Palermo** restano i due casi più tenui: l'atto nomina l'ufficio proponente
  e poco altro. Tengono per il discriminante organo/ufficio, ma se un revisore adottasse la
  lettura restrittiva scenderebbero a `nessuna`, portando gli zeri documentati da 40 a 38.
  Va dichiarato come sensibilità, non nascosto.
- **Lucca**: l'«Allegato A» elenca amministrazione, COC, volontari, scuole, cittadini e una
  «Consulta della resilienza Locale». Può essere un elenco **prescrittivo** del progetto
  CiVa invece dell'elenco di chi è stato consultato: in quel caso il `forza = atto` di Lucca
  poggerebbe solo sui partner tecnici e sui pareri di Regione e Provincia. Da riaprire in
  Fase 2 leggendo l'allegato.
- **Siracusa**: `soggetti_consultati` mescola l'istruttoria dell'atto e il capitolo 1
  «Redazione del piano» della Relazione Generale. Il codice non cambia, ma la provenienza
  dei soggetti va separata se il campo verrà usato come variabile.

---

## 19 ottobre 2026 — i tre atti letti per intero dopo l'OCR

*Napoli, Trieste e Palermo avevano `delibera_stato = letta` sulla base di una lettura
parziale. L'OCR del 19/10 ha reso disponibile il testo integrale, e il riscontro visivo
sulle pagine rese in PNG ha permesso di citare alla lettera — l'OCR sbaglia su nomi e
cifre e **non è una fonte citabile**: serve a trovare il passaggio, non a riempire le
virgolette.*

**Esito complessivo: nessuna ri-codifica.** Tutti e tre restano
`coinvolgimento_disabili = 0` e `coinvolgimento_evidenza_forza = atto`. In nessuno dei tre
atti compare un soggetto esterno all'amministrazione, un'associazione di rappresentanza o
una consulta. Gli zeri reggono ora sulla **lettura integrale** e non più su una parziale:
è un rafforzamento della cifra principale dei risultati, non un cambiamento.

### Trieste — la citazione era troncata dove il senso si rovescia

**Il problema.** Il record e il **codebook §1** citavano: «pur non rientrando tra le
fattispecie sottoposte a consultazione obbligatoria di cui all'art. 24 punto 9) del
Regolamento», glossando che «l'amministrazione afferma che la consultazione non era dovuta,
**e non l'ha fatta**». Trieste era portato come «il caso più forte del dataset».

**Che cosa dice la fonte.** Verificato a vista su pag. 4 dell'atto (p. 9 del PDF):

> «dato atto che il presente atto, unitamente all'aggiornamento del "Piano comunale di
> emergenza di Protezione Civile", pur non rientrando tra le fattispecie sottoposte a
> consultazione obbligatoria di cui all'art. 24 punto 9) del Regolamento per il
> funzionamento delle Circoscrizioni di Decentramento, **è stato preventivamente trasmesso
> ai Consigli Circoscrizionali** al fine di dare contezza dei contenuti del documento
> succitato e la massima pubblicità dello stesso **stante l'importanza della tematica
> trattata**»

La frase proseguiva, e il seguito dice l'opposto della glossa: l'amministrazione non
dichiara di non aver consultato, dichiara di **non esservi stata obbligata e di aver
trasmesso lo stesso**, motivandolo con l'importanza del tema.

**Decisione.** Codifica invariata: i **Consigli Circoscrizionali sono organi del
decentramento comunale**, non soggetti esterni né associazioni di rappresentanza. Per il
discriminante v1.23 la trasmissione a un organo interno non è coinvolgimento, e
`coinvolgimento_disabili` resta 0. `coinvolgimento_evidenza_forza` resta `atto` per la
struttura proponente (Dipartimento Polizia Locale, Sicurezza e Protezione Civile).
`soggetti_consultati` guadagna i Consigli Circoscrizionali.

⚠️ **Che cosa cambia davvero: che cosa il paper può dire di Trieste.** Non è più il comune
che dichiara di non aver consultato. È un comune che un passaggio partecipativo lo ha fatto,
pur fuori obbligo, verso i propri organi di decentramento. Usarlo come esempio dell'assenza
dichiarata sarebbe stato un errore di fatto in un punto che il codebook additava come il più
solido. Codebook portato a **v1.25**, esempio corretto, registro §8 aggiornato.

**Regola che ne esce** *(metodo, non codifica)*: una citazione di un atto si chiude **su una
frase intera**, o si dichiara parziale. Questa era troncata esattamente al punto in cui il
senso si inverte, e la troncatura non era visibile da dentro: la glossa sembrava coerente
con il frammento.

### Napoli — tre uffici interni in più, zero confermato

Lettura integrale (41.650 caratteri) con riscontro visivo su pag. 6:

> «che i sopra elencati documenti sono stati sottoposti alla preventiva valutazione
> rispettivamente del Segretario Generale, per gli aspetti relativi al Regolamento, del
> Servizo Sicurezza Geologica e Sottosuolo e del Servizio PRM Fognature ed Impianti idrici
> per gli aspetti relativi al rischio idrogeologico ed idraulico»

(«Servizo» è un refuso dell'originale, verificato a vista, non un errore dell'OCR.)

Tutti e tre sono **uffici interni**: per il discriminante v1.23 l'atto nomina strutture
amministrative e nessun soggetto esterno, quindi `atto` e zero **documentato**. Aggiunti a
`soggetti_consultati`. ⚠️ Nell'atto compare anche «individuare le forme di partecipazione ed
informazione della cittadinanza (Titolo VI)» del Regolamento: è **contenuto prescrittivo**,
non istruttoria, e per R12 non documenta il processo — ma è un **lead di Fase 2**.
Confidenza alzata da `media` ad `alta`: l'atto è ora letto per intero.

### Palermo — il volontariato è contenuto del piano, non istruttoria

Lettura integrale (17.449 caratteri) con riscontro visivo su pag. 5. Le «Organizzazioni di
Volontariato» compaiono nell'elenco di ciò che il piano **prescrive** — l'Ufficio di PC
svolge le attività «avvalendosi [...] delle Strutture Operative Comunali e di quelle di
Supporto, nonché delle Organizzazioni di Volontariato e di imprese pubbliche e private» —
cioè come struttura operativa **in emergenza**, non come soggetto consultato nella
redazione. ⚠️ È esattamente il falso positivo che R2 e la lista nera del §4 vietano, e il
lessico è quello giusto: per questo inganna.

Decisione: nessun cambiamento. Aggiunto il funzionario estensore (ing. Antonino Moscato)
accanto al dirigente proponente. Confidenza lasciata a `media`: resta aperta la **ratifica
del Consiglio**, che questo atto non tocca.

## 19 ottobre 2026 — seconda tornata di doppia codifica, interrotta a 9/12

Campione cieco di 12 comuni estratto dal bacino dei 38 non nominati dal codebook
(seme 20261019, `log/campione_doppia_codifica.txt`), affidato a tre codificatori **Opus**
— i primi codificatori dei 38 erano tutti Sonnet.

**Interrotta dal limite di sessione del modello**, non da un problema di metodo. Sono stati
scritti **9 record su 12**; mancano **Terni, Cagliari, Carbonia**. ⚠️ **Il κ non è stato
calcolato e non va calcolato su 9**: un campione troncato dove si è fermato il fornitore non
è un campione, e il coefficiente che ne uscirebbe non sarebbe interpretabile. I tre agenti
possono riprendere da dove erano.

**Dichiarazione di cecità.** Il codificatore del lotto C ha segnalato spontaneamente che un
elenco della cartella di lavoro condivisa gli aveva mostrato nomi di file della sessione
principale, precisando che **nessuno dei suoi quattro comuni vi compariva**, e ha spostato il
proprio lavoro in una sottocartella isolata. La segnalazione è il comportamento che il prompt
chiede («un disaccordo perso è meno grave di un accordo gonfiato di nascosto») e va messa a
verbale: la cecità sui suoi comuni regge, ma il fatto che la cartella condivisa sia visibile
agli agenti è un difetto dell'ambiente da correggere prima della prossima tornata.

### Le ambiguità segnalate dal lotto C (Lodi, Rimini, Monza, Carbonia)

*Il secondo codificatore del lotto C ha chiuso i suoi quattro comuni e ha segnalato otto
punti in cui il codebook non decide. Sono il prodotto più utile di una doppia codifica —
storicamente più del coefficiente — e vanno arbitrati prima della prossima versione.*

**1. `robots_blocco` sull'host dei documenti contro `piano_reperimento` — il più serio.**
A **Rimini** tutti i 19 documenti del Piano 2025 stanno su `comuneriminiit-my.sharepoint.com`,
che ha `Disallow: /`. La pagina indice è viva ed enumera i file; R1-bis(a) autorizza
espressamente a contarli da lì. Ma tre valori si contendono il campo e il codebook non li
ordina: `pagina_viva`, `non_verificato` (che però **impone** `piano_n_file = 0`, cancellando
un'enumerazione lecita) e `attestato_non_pubblicato` (falso). ⚠️ **Regola proposta dal
codificatore, da adottare:** `non_verificato` vale quando non si è raggiunta **nemmeno la
pagina indice**; quando l'indice è vivo si conta da lì e si registra l'ostacolo sull'host dei
file. *Questo caso conferma dal basso ciò che il RUNBOOK §2 ha scoperto dall'alto: Rimini è
da revisione umana, e per una ragione che non avevamo — non «mancano gli URL dei file», ma
«gli URL ci sono e stanno su un host che ci esclude».*

**2. Pagina divulgativa del comune con testi di terzi** (Rimini, 13 schede «Cosa fare in caso
di…» che ricalcano in parte la guida nazionale DPC). Si incrociano la mappatura deterministica
`pagina_web_divulgativa → no` e la regola v1.12 «materiale generico di altra istituzione non
vale nemmeno `no` → `nr`». Il confine non è scritto e separa `no` da `nr`.

**3. Allegato «Norme comportamentali» interno al piano** (Rimini): stesso artefatto del caso
Belluno, che conta come `opuscolo_dedicato → si`, ma qui compare solo nell'elenco allegati
della scheda del piano, che il §2.5 esclude. Applicato R9 e non conteggiato. ⚠️ **Con la
lettura opposta Rimini passerebbe da `no` a `si` sull'indicatore centrale dei materiali:**
è una regola di confine che ribalta una variabile.

**4. Testo normativo nazionale ricopiato in un atto comunale, e `impegno_inclusivo`**
(Monza). L'art. 7 del Regolamento D.C.C. 31/2024 impone che il piano garantisca le funzioni
«con particolare riguardo alle persone in condizioni di fragilità sociale e con disabilità»:
è la trascrizione letterale dell'art. 12 c. 2 lett. a) del d.lgs. 1/2018. Il §1 tratta il
testo di indirizzo ricopiato come **prescrittivo** ai fini di R12 (caso Ancona), ma **nulla
dice sul §2.4**. Un comune che ricopia la legge assume un «impegno formale, datato e
documentato»? Codificato `nr`. ⚠️ È il candidato più insidioso a un falso positivo su
`impegno_inclusivo`, e la regola va scritta.

**5. Allegato ricaricato senza atto, e R6-quater** (Carbonia): l'Allegato 2 sta in
`/uploads/2025/02/` e la pagina è aggiornata al 04/02/2025, ma nessun atto di Giunta è
reperibile. R6-quater dice **dove** va l'anno dell'atto di Giunta, non **che fare** quando
l'aggiornamento è visibile ma non attestato. Lasciato `piano_anno = 2020` e
`piano_anno_ultimo_stralcio` vuoto, invece di scriverci un 2025 non attestato: è la lettura
conservativa di R9 ed è quella giusta.

**6. `ostacoli_tecnici` per una ricerca interna che rende solo in JS** (Monza):
`spa_javascript` (ostacolo del comune) o R11 (ostacolo nostro, solo in `note`)? Registrato
`spa_javascript`, dichiarando che l'`nr` **non** poggia sul guscio ma sulla convergenza di
sitemap (3.711 URL), Wayback CDX, pagina PC, pagina UO, host di trasparenza e tre ricerche.
È la distinzione giusta ed è esattamente ciò che R11 chiede di fare.

**7. `materiali_n` quando il prodotto è un insieme di pagine** (Rimini: hub + 13 schede): si
conta l'artefatto o le sue schede? Messo 14. Il codebook non lo dice.

**8. Lo stesso scarto motivato da due regole diverse** (Lodi): la *Sintesi divulgativa* del
DPC è esclusa da `piano_n_file` dalla v1.7 **e** dai materiali dalla v1.12. Applicate
entrambe bene, ma vale la segnalazione che `piano_n_file` dipende da una decisione
editoriale e non documentale.

#### Cecità — le due dichiarazioni del lotto C

Entrambe **spontanee**, ed entrambe tengono:

1. un `ls` della cartella di scratch condivisa gli ha mostrato nomi di file della sessione
   principale. Nessuno aperto, **nessuno riguardante i suoi quattro comuni**; ha spostato il
   lavoro in una sottocartella propria;
2. a fine lavoro, validando i propri JSON, ha elencato `verifica_cieca/` e stampato i campi
   di sintesi di tutti i file, vedendo i record di altri due secondi codificatori. ⚠️ Sono
   **seconde** codifiche, non la prima: il coefficiente si calcola fra prima e seconda
   codifica, quindi la misura non ne è toccata, e i suoi quattro erano già chiusi.

⚠️ **Resta un difetto del nostro impianto, non suo:** la cartella di lavoro condivisa e
`verifica_cieca/` sono visibili ai secondi codificatori. Oggi non ha fatto danno; in una
tornata in cui due secondi codificatori codificassero **lo stesso** comune lo farebbe. Il
prompt va esteso prima della prossima tornata.

### Le ambiguità segnalate dal lotto B (Latina, Chieti, Reggio di Calabria, Cagliari)

**⚠️ Il disaccordo che conta: Reggio di Calabria, 0 contro 2.** Il secondo codificatore
assegna **2** sulla base di un incontro del 27/03/2019 a Palazzo San Giorgio, convocato
dall'Amministrazione per la «mappa sinottica delle persone con disabilità da integrare nel
piano comunale», con Sindaco, Consigliere delegato alla PC, Don Orione, **AGEDI** e **FAND**:
soggetti nominati, data certa, oggetto il piano, riscontro sul sito dell'associazione e su
stampa locale. La prima codifica ha **0** con `forza = atto`, perché l'istruttoria della
D.C.C. 84/2023 nomina solo l'Arch. Vazzana e gli uffici.

⚠️ **Non è detto che uno dei due abbia torto: potrebbero avere ragione entrambi su cose
diverse.** Il secondo codificatore lo dice meglio di come lo direbbe un arbitro —
*«associazioni sentite nel 2019, assenti dal tavolo che ha scritto il piano, strumento ancora
mancante quattro anni dopo»* — e registra che nel verbale un consigliere chiede «venga
valutata **l'assenza** di questi due elementi». È il caso che mette alla prova la logica
Grosseto (un coinvolgimento anteriore alla versione codificata) contro R12 (la fonte che
documenta il processo tace). **Da arbitrare per primo: tocca la variabile dipendente.**

**Nove ambiguità, di cui quattro nuove e sostanziali:**

1. **`robots.txt` parziale per tipo di file.** Chieti vieta `Disallow: /*.pdf` lasciando
   aperto l'HTML. Il §5 ragiona per host — si procede o non si procede — ma qui l'esclusione
   colpisce **esattamente il corpus** e non il sito: si leggono le pagine e non si tocca un
   solo documento, nemmeno in HEAD. Il codebook non prevede il caso.
2. **Manca un valore per «documento esistito, pagina indice morta, vitalità non
   verificabile»**: `documenti_vivi_pagina_morta` afferma che sono vivi, `solo_archivio` che
   non lo sono, `non_verificato` è legato alla sola via dell'attestazione.
3. **`coinvolgimento_fonte_tipo` quando il codice è 0 ma lo zero è *documentato*.** La v1.12
   impone `nessuna` «quando il codice è 0 e non esiste una fonte»; a Latina e Cagliari il
   codice è 0 **e la fonte c'è** — l'atto che elenca i soggetti senza associazioni. Usato
   `delibera`. ⚠️ Due codificatori possono leggerlo in modo opposto, e **la variabile è
   adiacente alla cifra principale dei risultati**.
4. **`coordinamento_locale` e il tavolo tecnico di redazione** (Cagliari, 15/07/2025, con ASL
   e 118 presenti). Letto restrittivamente → `nr`, perché non è la struttura che il Sindaco
   istituisce *per la pianificazione a favore delle persone con specifiche necessità*; chi
   guardasse le componenti invece della finalità scriverebbe `parziale`. ⚠️ Discriminante
   proposto, da adottare: **conta il "per che cosa", non il "chi"**.
5. **Un consigliere che verbalizza un'assenza è «una fonte che attesta l'assenza» ai fini di
   R4?** A Reggio il verbale registra che la mappa sinottica manca: in senso letterale
   aprirebbe a `censimento_persone = no`. Codificato `nr`, perché chi constata è un singolo
   consigliere in dibattito politico e non l'amministrazione titolare dell'atto. Da decidere.
6. **`impegno_inclusivo` non ha una soglia di evidenza**, mentre `piano_presente` ha «numero
   e data» e il coinvolgimento ha il tetto del §7.3.
7. **`piano_n_file` quando le cartografie stanno in archivi ZIP** (Reggio 2, Cagliari 8 da
   58-98 MB): contati i link e non le tavole. ⚠️ La variabile diventa incomparabile fra un
   comune che pubblica 288 link e uno che ne pubblica 8.
8. **`piano_n_fascicoli` quando atto e pagina dichiarano elenchi diversi** — succede in tre
   comuni su quattro.
9. Materiale orfano di cui non si può accertare l'autore (Chieti), aggravato dal fatto che il
   PDF non è apribile per robots, quindi `lis`/`caa`/`easy_to_read` restano non valutati.

**Due ricette da promuovere al §5**, ricavate sul campo: l'API **Entando/Angular** di Cagliari
(`/portale/api/plugins/advcontentsearch/contents.json`), e la nota che a Reggio la ricerca
interna gira in **POST** su `/Home/Ricerca`, quindi non ricade nell'esclusione `/*?Search=`.

#### Cecità — la stessa dichiarazione del lotto C, e la responsabilità è nostra

Anche il lotto B ha elencato `verifica_cieca/` nella validazione finale, vedendo 7 record di
altri comuni scritti dagli altri due secondi codificatori. Come per il lotto C: **non è la
prima codifica**, nessuno dei suoi comuni compariva con un altro `coder`, e **tutti e quattro
i suoi JSON erano già chiusi**. La misura non ne è toccata.

⚠️ **Ma due codificatori indipendenti hanno fatto la stessa cosa, e questo non è una
coincidenza: è un difetto del nostro incarico.** Il prompt dice di scrivere in una cartella
condivisa e di validare il proprio lavoro, e non dice di non elencarla. La responsabilità è
di chi ha scritto l'incarico, non di chi lo ha eseguito — ed è il motivo per cui entrambi
l'hanno dichiarato invece di tacerlo. Il lotto B aggiunge l'osservazione più acuta: avendo
visto sette record con i marginali schiacciati su `coinvolgimento = 0`, `coordinamento = nr`
e `censimento = nr`, **la sua percezione della distribuzione può essere stata ancorata**, e
su un dataset dove il paradosso di Cohen è già un problema quello è un elemento da pesare.
Non tocca i suoi valori, già scritti; va dichiarato nel referto.

### Le ambiguità segnalate dal lotto A (La Spezia, Brescia, Parma, Terni)

**⚠️ La richiesta di arbitraggio principale: un impegno al coinvolgimento dichiarato dentro
un capitolo prescrittivo del piano.** A **La Spezia** il par. 0.2.4.11 afferma al presente
indicativo: «Durante la stesura e l'aggiornamento del Piano, il Comune collabora attivamente
con i servizi socio-sanitari locali, gli enti del Terzo Settore e **le associazioni di
rappresentanza delle persone disabili**». ⚠️ **Alla lettera è la definizione del codice 1.**

Il secondo codificatore ha scelto **0**, con tre argomenti: il capitolo è programmatico
(prosegue «Di seguito è delineato uno schema procedurale…», «Viene istituito un
coordinamento…»), è l'analogo di Ancona sotto R12, e il cap. 0.2.1 «Il gruppo di lavoro»
dello stesso piano elenca **solo uffici comunali**.

✅ **La prima codifica aveva scelto 0 anch'essa, in modo indipendente.** Su uno dei confini
più difficili del codebook, due codificatori ciechi di modelli diversi hanno deciso allo
stesso modo e con argomenti compatibili: è un riscontro di chiarezza dello strumento, non un
disaccordo. Ma **la regola non è scritta**, e il codebook deve dire espressamente se il
codice 1 possa poggiare su un capitolo prescrittivo del piano. Finché non lo dice, quel caso
è deciso dal giudizio e non dalla regola.

**Il reperto di Parma, secondo punto da arbitrare.** Il servizio «118: il soccorso è su
misura» (05/04/2024) nasce da AUSL, AOU, 118 Emilia Ovest, Comune, CSV Emilia, Consorzio di
Solidarietà Sociale e **23 associazioni e cooperative che si occupano di disabilità**, con
auto-mappatura volontaria operativa. Ha tutte e tre le componenti del §2.6 ed è **operativo**,
ma non è istituito dal Sindaco per la pianificazione di protezione civile: codificato
`nr`/`nr`. Con l'analogia Bologna (convenzione bilaterale AUSL = `parziale`) diventerebbe
`parziale`/`si`.

**Le altre otto, in breve:** il confine fra *ospitare* e *riconfezionare* materiale di
un'altra istituzione — e il lotto contiene i due lati dello stesso caso, Brescia che pubblica
il vademecum nazionale (`nr`) e La Spezia che ne ha riconfezionato **gli stessi testi** in
una brochure propria con prefazioni del Sindaco (`si`); l'allegato divulgativo senza pagina
propria (Brescia), dove la mappatura v1.12 non ha un livello per «prodotto trovato ma senza
messa a disposizione editoriale»; il comitato tutto interno istituito dal Sindaco che include
il Settore Welfare (Parma); R6(a) contro R6(b) per un «aggiornamento» approvato dal Consiglio;
`piano_anno_fonte` quando si ha la **data istituzionale ma non il numero** dell'atto (Terni);
il discriminante organo/ufficio quando l'atto dice «gli uffici competenti» senza nominarli
(La Spezia); il confine degli «atti amministrativi allegati» in `piano_n_file`, che a Parma
vale 27 contro 8; e R11 contro `pdf_non_estraibile` per un opuscolo in sola immagine.

⚠️ **E un riscontro sul protocollo, da segnalare in positivo:** il lotto A ha verificato
`robots.txt` prima di ogni host, ha rilevato che a Terni la ricerca interna è esclusa e **non
l'ha usata**, e ha applicato R11 due volte senza produrre `nr` — un reset di connessione e il
guscio Plone sulle HEAD, entrambi annotati in `note` e non in `ostacoli_tecnici`. È
esattamente il comportamento che la regola prescrive.

**Terni resta da riprendere in locale con l'OCR:** opuscolo e fascicolo aree di attesa sono
scansioni, quindi `lis`, `caa`, `easy_to_read`, `braille` e `sottotitoli` restano non
accertati su quel comune.

## 23 ottobre 2026 — i dieci record che l'invariante ha scoperto

*L'invariante `coinvolgimento_evidenza_forza = nessuna` ⟺ `coinvolgimento_fonte_tipo =
nessuna`, introdotto dalla v1.26 perché due codificatori ciechi lo avevano letto in modo
opposto, ha segnalato dieci record. Nessuno era un errore di codice; otto erano campi
disallineati, e **due erano qualcosa di peggio**.*

**Le otto correzioni di allineamento.** Sondrio (l'atto è letto e nomina il professionista →
`delibera`); Bolzano e Rovigo (il frontespizio del piano nomina l'estensore → la fonte è il
piano, `altro`); Foggia e Bari (il capitolo sulla pianificazione partecipata è **boilerplate
di fornitore**, v1.17 — lo stesso paragrafo nei piani di due comuni sulla stessa piattaforma
— quindi non è una fonte); Brindisi (un avviso di partecipazione annuncia che si *potrà*
partecipare: prescrittivo, non constatativo); Enna (la delibera è letta e non dichiara
soggetti: per R12 la forza è `nessuna`, e allora non c'è fonte del codice).

⚠️ **I due reperti: Catanzaro e Oristano dichiaravano `forza = piano_capitolo_redazione` con
il campo `coinvolgimento_evidenza` VUOTO.** Una fonte affermata e non esibita. Per R3 un
codice senza prova non regge, e la forza scende a `nessuna`: lo zero di quei due comuni è
**osservato**, non documentato. Non erano fra i 40 zeri documentati da atto, quindi la cifra
principale non ne è toccata — ma la quota di zeri *senza alcuna fonte*, che è il limite più
serio dichiarato nei risultati, era **sottostimata di due**.

⚠️ **E una promozione sbagliata, fermata dal cancello.** Avevo portato **Cremona** a
`forza = atto`, perché un resoconto consiliare cita l'affidamento del servizio di ingegneria,
cioè un soggetto esterno. `coerenza.py` ha risposto che `forza = atto` richiede
`delibera_stato = letta`, e lì vale `bloccata_da_robots`: **l'atto non è stato letto**.
Riportata a `nessuna`. Promuoverla avrebbe anche cancellato dai dati il blocco robots, che
per Cremona **è un risultato** — è uno dei comuni che escludono nominalmente gli agenti
Claude. Il controllo ha fatto esattamente il suo mestiere su chi l'aveva scritto.

**Effetto complessivo sui risultati:** gli zeri documentati da atto restano **39** su 102
(38%), quelli senza alcuna fonte salgono da 33 a **35** (34%). `RISULTATI_fase1.md` è
allineato, e il paragrafo ora dichiara che le cifre si ricavano da `censimento_fase1.csv`,
che è generato: se divergeranno, sarà il testo a essere vecchio.

## 23 ottobre 2026 — il test del colophon non si automatizza come l'avevo scritto

*Provando ad applicare la regola (a) della v1.26 ai 57 record con un artefatto, due cose
sono andate storte, e una è mia.*

**1. Il rilevatore cercava menzioni, non colophon.** Avevo scritto uno strumento che cerca
nei primi 2.500 caratteri del documento i nomi di altre istituzioni — DPC, Regione,
Prefettura, Presidenza del Consiglio — e classifica come «ospitato» ciò che li contiene.
Classificava `terzi` tre comuni. **Verificati uno per uno sul testo: sbagliati tutti e tre.**
Uno è un opuscolo che rimanda espressamente al *proprio* piano comunale; uno è il piano di
allontanamento **di quel comune** per il rischio vulcanico, che cita lo stato di emergenza
nazionale perché è il presupposto giuridico dell'allontanamento; il terzo è un leaflet
comunale su un rischio industriale che cita la normativa di settore.

⚠️ **Un testo che nomina la Presidenza del Consiglio non è per ciò stesso pubblicato dalla
Presidenza del Consiglio.** Il test del colophon richiede la **dichiarazione di edizione** —
«Pubblicazione realizzata da…», «a cura di…», «©», «edito da» — e il contenuto che segue,
non la presenza di un nome istituzionale da qualche parte nel testo. Lo strumento va
riscritto su quella forma; il classificatore attuale è stato **scartato senza applicarlo**.

**2. E l'esempio che avevo messo nel codebook era preso da un referto, non dalla fonte.**
La v1.26 illustrava la regola con due comuni nominati, uno dei quali «pubblica il vademecum
nazionale con il colophon del DPC». ⚠️ **I file di quel comune che abbiamo in
`materiali/` dicono il contrario**: «Pubblicazione realizzata da [Servizio comunale] del
Comune di …». Sono prodotti comunali con colophon esplicito. Il codificatore cieco aveva
trovato un artefatto diverso, su una pagina che la prima codifica non aveva usato — cosa
legittima e anzi interessante — ma **io ho scritto nel codebook il suo resoconto invece di
aprire i nostri file**.

⚠️ **È esattamente l'errore della v1.25 su Trieste, ripetuto da me tre giorni dopo averlo
messo a verbale**, e vale la pena dirlo senza attenuarlo: la lezione «non citare un
resoconto al posto della fonte» era stata scritta, archiviata, e non ha impedito la
ripetizione. L'esempio è corretto nel codebook, i nomi restano qui dove si possono
verificare, e **la regola non cambia**: cambia solo il caso che la illustra.

**Dove resta il lavoro.** La ri-codifica dei materiali sui 109 **non è stata fatta** ed è
corretto che non lo sia: applicare un classificatore sbagliato a 57 record avrebbe prodotto
una variabile peggiore di quella che vogliamo riparare. Serve prima il test sulla
dichiarazione di edizione, e per i 7 comuni i cui materiali non sono su disco — pagine HTML,
host che ci escludono — il test **non è esercitabile affatto** e va dichiarato come limite.

## 23 ottobre 2026 — chiusa la ri-codifica dei materiali

*Nove casi letti uno per uno, dopo che il triage li aveva isolati. La ri-codifica che la
v1.26 imponeva su 109 comuni si chiude con **un cambio di codice e quattro di livello**.*

| comune | esito | perché |
|---|---|---|
| **Lecco** | `si` → **`no`** | sei schede che non nominano mai il comune e parlano a «il tuo Comune»: materiale **generico**. Non `nr`, perché il prodotto c'è e la selezione dei rischi — valanghe, frane, incendio boschivo — è aderente a un capoluogo alpino |
| **Gorizia, Pordenone, Trieste, Udine** | livello → `pieghevole_template_sovracomunale` | copyright della Regione FVG su contenuto comunale: il valore esisteva e mancava |
| **Ferrara, Firenze** | confermati | hanno materiali territoriali; le schede generiche accanto non concorrono |
| **Matera, Palermo, Parma, Reggio nell'Emilia** | confermati | la maggioranza dei file nomina il comune; a Matera una brochure dichiara «realizzata dall'**Amministrazione Comunale**» |
| **L'Aquila** | confermato, con limite | l'unico artefatto è un **articolo di stampa** sulla campagna, non la campagna: `lis`, `caa`, `easy_to_read`, `braille`, `sottotitoli` restano **non accertati** |
| **Ragusa** | confermato, con reperto | il dominio che ospitava il materiale è **in vendita**: l'artefatto non esiste più |

**E sette comuni non valutabili, dichiarati come tali** — Alessandria, Forlì, Macerata,
Padova, Roma, Torino, Vicenza: i loro materiali non sono stati acquisiti, quindi il test
della v1.27 non è esercitabile e il codice **non poggia su un esame dell'artefatto**. Va nei
risultati come limite del censimento, non come dato sui comuni.

⚠️ **La distribuzione si è mossa pochissimo** — da 32/25/52 a 31/26/52 fra `si`, `no` e `nr`
— e vale la pena dirlo, perché la v1.26 era stata scritta temendo il contrario. **Il corpus
non conferma il timore** che aveva generato la regola: nessun comune risultava accreditato
per materiale di altri, e l'unico artefatto genuinamente di terzi che il colophon ha trovato
— i pieghevoli FVG — è un caso che il codebook già sapeva riconoscere.

**Il valore della tornata non è nel numero che cambia, è in ciò che ora è verificabile.**
Prima, `materiali_comunicativi` poggiava su un giudizio non riproducibile — ed è per questo
che due codificatori ciechi non concordavano. Ora ogni record ha, accanto al codice, la prova
che lo regge: quanti file nominano il comune su quanti leggibili, quale colophon, e quali
comuni non si possono valutare affatto.

---

# Il pilota della Fase 2 — 24 ottobre 2026

**Dieci piani, scelti per massima varianza e non a sorte**, come il §9.3 della bozza
prescrive. La scelta e il suo motivo, perché il campione del pilota non è un campione e va
dichiarato come tale:

| comune | perché è nel pilota |
|---|---|
| **Ancona**, **Ascoli Piceno** | i due marchigiani del 2025, **dopo** le linee guida regionali sulla disabilità del giugno 2024 |
| **Pesaro** (2023), **Fermo** (2022) | gli altri due marchigiani, che quelle linee guida **precedono**: è l'esperimento naturale dentro la regione |
| **Genova** | `coinvolgimento_disabili = 2`, il più alto, e piano post-decreto: serviva a vedere la cella «processo presente» |
| **La Spezia** | il piano più grande del corpus, 1894 pagine: prova di carico |
| **Napoli** | il più vecchio (2012), controllo pre-decreto |
| **Avellino** | dominato dall'OCR: due terzi del testo viene dalle scansioni |
| **Trieste** | copertura della sonda più bassa: il caso «zero pagine pertinenti» |
| **Lecco** | il piano con meno testo, 11 pagine: caso degenere |

*Rimini era stato scelto come caso degenere e sostituito da Lecco: i suoi «PDF» hanno zero
caratteri, erano gusci con estensione `.pdf` già spostati in `_superati/`, e non è
codificabile.*

## Che cosa il pilota ha cambiato nello strumento

**Quattro difetti, due dei quali spingevano i codici verso l'alto.** Nessuno era visibile nei
numeri aggregati; tutti sono emersi leggendo i passi per codificare.

1. **Difetto 37** — il dossier leggeva la cache a vista e includeva i file **superati**. Su
   Fermo tre copie dello stesso documento da 164 pagine: ogni passo compariva quattro volte,
   e un passo ripetuto quattro volte in un dossier si legge come quattro prove indipendenti.
2. **Difetto 38** — la sonda apriva solo il confine sinistro: `\bapp` prendeva
   «**app**rovvigionamento», `social` prendeva «assistenti **social**i», `garante` prendeva
   «**garante**ndolo». Su Ascoli Piceno `req_informazione_sul_piano` passava da 15 riscontri
   veri a 42. ⚠️ **Lo strumento stava per spingere verso l'alto tutti i requisiti di tutti i
   76 comuni, cioè nella direzione che fa comodo alla tesi.**
3. Nel correggerlo: **`invalid*` intercettava «patologie con effetti invalidanti»**, che è la
   formula **neutra del decreto**. Un comune che cita l'atto alla lettera risultava con
   lessico datato.
4. **`fase2_eleggibilita.py`**, scritto dopo Lecco, ha avuto a sua volta un difetto:
   dichiarava `nessun_testo` su cinque comuni con centinaia di pagine, perché il manifest
   nomina le cartelle «Ascoli-Piceno» e `accessibilita.csv` «Ascoli Piceno». Una bandiera
   falsa su un diagnostico di eleggibilità è peggio di nessun diagnostico, perché inviterebbe
   a mettere `nr` dove il testo c'è.

**E il §7 è passato da sette voci previste a una trentina trovate**, ognuna con il caso
d'origine. La classe più insidiosa è quella dei **nomi propri negli allegati censuari**, che
colpisce in proporzione alla mole del censimento e quindi penalizza l'interpretazione proprio
dei piani più documentati.

## I tre reperti che il pilota consegna all'analisi

### 1. Ancona e Ascoli Piceno: lo stesso template, due esiti opposti

I due condividono **il medesimo testo operativo marchigiano** — la parte dei modelli di
intervento è identica, SVEI compresa — e la differenza è tutta in ciò che ciascuno vi ha
aggiunto. **Ascoli** tre allegati che attuano: un piano di formazione in moduli per tipo di
disabilità, una safety card personale, schede sull'accessibilità delle aree di emergenza, più
la profilazione volontaria dei cittadini. **Ancona** un capitolo dottrinale di sette pagine al
futuro deontico, che elenca fra le criticità proprio le cose che mancano.

**La prova non è un giudizio, è un rapporto:** la p. 243 di Ancona prescrive di mappare le aree
di emergenza con i requisiti di accessibilità e i servizi igienici accessibili, e **0 delle 58
schede d'area ne ha uno.** La distinzione fra prescrivere e pianificare, che il §6 colloca fra
il codice 1 e il 2, qui è misurata su un denominatore invece di essere asserita.

⚠️ **E il template sposta i codici.** La SVEI sta nel testo regionale, identica nei due comuni:
`req_valutazione_necessita = 3` in entrambi è corretto — la misura c'è — ma **non è un atto
autonomo del comune**, e nell'analisi va trattato come effetto del template (F2), non come
variazione fra comuni. Lo stesso vale per i marchigiani che restano da codificare.

### 2. L'inclusività non è un asse unico: ce ne sono almeno due

| comune | recepimento organizzativo | accessibilità comunicativa |
|---|---|---|
| **Genova** 2026 | alto: coordinamento locale, SVEI, governo del dato con CAD e AgID | **zero**: nessuno degli otto formati |
| **Ascoli Piceno** 2025 | medio | alta su formazione, **ma LIS, sottotitoli e braille a zero** |
| **La Spezia** 2026 | medio | **alta e per canale**: audio, alta leggibilità, sottotitoli, lingua dei segni |
| **Avellino** 2024 | medio | zero |

Genova è un piano del 2026 che cita il decreto, ne traduce il §2.1.2 in un compito numerato e
raccoglie le schede SVEI, e **non prevede un solo formato accessibile**, benché il §2.2 del
decreto nomini espressamente LIS, CAA ed easy to read. Ascoli Piceno ha un modulo formativo
intero sulle persone sorde **e non prevede la LIS**.

> **Se il profilo regge sui 76, la Fase 2 non misura una «inclusività» e non va sommata in un
> indice unico.** Misura almeno due dimensioni indipendenti, e la decisione va presa **prima**
> dell'analisi, non dopo aver visto quale indice dà il risultato migliore. È il punto 9.2 della
> bozza, che il pilota rende urgente.

### 3. Il caso modale, e la cella centrale del disegno

**Avellino** è il profilo che probabilmente domina i 76: un piano grande, recente,
tecnicamente competente, **operativo su tutto ciò che non riguarda le persone con specifiche
necessità** e a zero su tutto ciò che le riguarda. Non è scritto male: è scritto per una
popolazione indifferenziata.

**La Spezia** è l'esemplare della cella che l'ipotesi sostantiva vuole testare: piano del 2026,
contenuto il più ricco del corpus, e `coinvolgimento_disabili = 0` in Fase 1 — **nessuna
associazione di rappresentanza ha partecipato**. È il «recepimento tecnocratico» nella sua
forma più pura. ⚠️ E il coinvolgimento della Fase 1 **non predice** il contenuto: Genova ha
coinvolgimento 2 e somma 17, La Spezia ha 0 e somma 17.

## Due campi da sistemare prima dei 76

- **`ob_applicabilita_misure` vale 2 in nove casi su nove.** Costante, quindi senza
  informazione: ogni piano di protezione civile ha misure di tutela con soggetto e procedura, e
  nessuno le gradua fino a tempi e indicatori. O si riscrive il criterio del 3 in modo
  raggiungibile, o si dichiara requisito di soglia e si tiene fuori dalla somma.
- **`req_coordinamento` vale 2 in sette casi su nove**, perché il COC con la funzione «sanità e
  assistenza sociale» esiste in ogni piano italiano dal Metodo Augustus. La variabile
  informativa non è il codice ma **`componenti_decreto_nominate`**, che va da 0 (Trieste,
  Napoli) a 5 (Ancona, ma nel capitolo di indirizzo): va promosso a variabile propria.

## Che cosa resta aperto, dichiarato

1. **Il punteggio aggregato** (§9.2), ora con un argomento in più: vedi reperto 2.
2. **`nr` non è zero.** Il quadro esclude i `nr` dalla somma e dichiara il denominatore, perché
   sommarli come zero attribuirebbe al comune un deficit nostro (R11). Due somme con `su`
   diverso **non sono confrontabili**, e l'analisi deve dirlo.
3. **Doppia codifica cieca** sul pilota, con un modello diverso, come il §8.5 prescrive: la
   scala 0-3 è più interpretativa di quelle della Fase 1, e il confine 1/2 — che è il
   discriminante del paper — non è ancora stato messo alla prova da un secondo codificatore.
   **Da fare prima dei 76, non dopo.**
4. **Pesaro**: `req_censimento_risorse` a confidenza bassa per i 26 `.p7m` e gli archivi non
   interamente in cache. Va riaperto.
5. **I quattro comuni FVG**: denominatore delle pagine da dimezzare, e sonda da riaprire sul
   lessico inglese prima di codificare uno zero.
6. **Lecco**: `piano_n_file = 6` in Fase 1 conta sei volantini di norme di comportamento come
   file di piano. Il campo misura ciò che abbiamo acquisito e non mente, ma per la Fase 2 è
   fuorviante. Una correzione in Fase 1 richiede il suo verbale e non è stata fatta qui.

---

# La riapertura degli undici codici dichiarati aperti — 26 ottobre 2026

*Undici codici erano stati segnati «DA RIAPRIRE» al momento della codifica, perché poggiavano
su conteggi di cui avevo letto una frazione dei passi. Riaperti tutti.*

## Lo strumento che mancava

Su un piano di 1.415 pagine `accessibilita` compare 137 volte. Leggerne tre e decidere è un
campionamento non dichiarato; leggerle tutte a mano non è praticabile.
`scripts/fase2_classifica.py` classifica **ogni** occorrenza per senso, in base alle parole del
contesto, e restituisce una distribuzione invece di un aneddoto. Non decide il codice: dice su
quale frazione del conteggio poggerebbe, e stampa per esteso le occorrenze delle categorie che
contano e quelle che non ha saputo classificare.

## Esito: due codici scendono, uno sale, otto confermati

| comune | codice | prima | dopo | perché |
|---|---|---|---|---|
| **Lecce** | `req_dati` | 2 | **3** | trovata la procedura che mancava |
| **Lecce** | `fmt_pittogrammi` | prescritto | **assente** | sono i pittogrammi ADR |
| **Taranto** | `req_dati` | 2 | **1** | la privacy non riguarda le persone |
| **Taranto** | `fmt_pittogrammi` | prescritto | **assente** | ADR anche qui |
| **Pescara** | `req_reti_supporto` | 3 | **2** | arbitraggio: misura programmata, non operante |
| Lecce | `ob_accessibilita_informazioni` | 1 | 1 | **2 occorrenze su 137** riguardano persone |
| Lecce | `req_valutazione_necessita` | 2 | 2 | i 64 «presidio sanitario» sono voci di schede |
| Lecce | `req_formazione_esercitazioni` | 2 | 2 | nessun legame con la disabilità |
| Taranto | `ob_accessibilita_informazioni` | 1 | 1 | **2 su 63** |
| Roma | `req_dati` | 1 | 1 | **0 su 41** «banca dati» riguardano persone |
| Roma | `req_formazione_esercitazioni` | 2 | 2 | **1 su 127**, ed è un falso positivo |
| Roma | `ob_accessibilita_informazioni` | 2 | 2 | poggia sul passo dei video LIS, non sul conteggio |

## I falsi positivi che la riapertura ha accertato

- ⚠️ **`accessibilita` è il nome di una funzione di supporto.** Lecce ha nel COC una
  **«funzione Accessibilità e mobilità»**: ecco perché il termine compare 137 volte. È una
  classe nuova — la parola come *denominazione di una funzione* — e si aggiunge ai toponimi del
  §7.3.
- ⚠️ **I «pittogrammi» dei piani grandi sono quelli dell'ADR**, il trasporto di merci
  pericolose. Su Lecce 6 su 6, su Taranto 4 su 7 più la codifica internazionale delle sostanze.
  Due comuni su due: è una regola, non un caso.
- Su Roma, l'unica delle 127 occorrenze di `formazione` in contesto di disabilità è «*la
  formazione e l'addestramento del personale*» di uno stabilimento ai sensi dell'art. 20 Seveso.

## Due reperti nuovi

**Lecce** — le schede tecniche dell'Allegato A hanno, per ogni struttura, il campo
**`n.disabili`** accanto a `n.persone età>70 anni`, `n.persone età<10 anni`, `Piani
interrati/seminterrati` e `Via di accesso`. ⚠️ **Nessun altro comune del corpus ha un campo che
conti le persone con disabilità presenti in una struttura.** Se sia compilato non è
determinabile: le schede sono tabelle dense e l'estrazione perde la struttura delle celle. Ho
tentato la misura, ha dato «581 campi valorizzati su 121 pagine», e **l'ho scartata**: in quelle
tabelle le cifre sono coordinate e numeri di telefono. È la terza volta in tre giorni che un
conteggio plausibile si rivela privo di significato, e la sola difesa è stata chiedersi che cosa
contassero quelle cifre.

**Taranto** — un **allarme a doppio canale** sui sottopassi: pannelli a messaggio variabile con
«SOTTOPASSO ALLAGATO» e un pittogramma rosso, **più una sirena**. Raggiunge di fatto sia chi non
sente sia chi non vede, ed è l'unico dispositivo del corpus che lo fa. ⚠️ Ma il piano non lo
presenta come accessibilità e non nomina nessun gruppo: è sicurezza viaria. Non alza i codici —
*il codice misura ciò che il piano prevede PER le persone con specifiche necessità, non ciò che
per caso funziona anche per loro* — e la distinzione va dichiarata, perché un lettore potrebbe
legittimamente contarlo.

## L'arbitraggio di Pescara, e una regola nuova

Pescara dispone la costituzione della rete di supporto «**nell'arco di un anno dall'approvazione
del presente PPC in CC**», con la composizione (comprese le associazioni di rappresentanza) e il
regolamento di funzionamento. Soggetto, procedura e **tempi**: per la lettera del §6 è il codice
3. Ma la rete non esiste ancora, e il §7.1 mette i rinvii fra i falsi positivi.

**Deciso: codice 2.** Il codice 3 del §6 è «come 2, più…», e il codice 2 chiede una misura che
dica *chi fa che cosa*: una misura la cui esecuzione è interamente futura dice *chi dovrà fare
che cosa*.

⚠️ **E la ragione che pesa più della lettera del §6:** su questo corpus la quasi totalità dei
piani promette. Se la scala assegnasse il massimo a una promessa con una scadenza, premierebbe
la qualità della **redazione** invece di quella della **pianificazione**, e la variabile
dipendente finirebbe per misurare quanto bene un comune scrive i propri impegni.

> **Regola nuova, da portare nel codebook.** `misura_programmata`: una misura con soggetto
> responsabile, procedura **e** termine, la cui esecuzione è futura, vale **2** — mai 3, perché
> non è operante; mai 1, perché il rinvio è delimitato e il contenuto non è lasciato da definire.
> Il discriminante con F1 è se sia rinviato il **contenuto** (F1, codice 1) o soltanto
> l'**esecuzione** (misura programmata, codice 2). *Caso d'origine:* la rete di supporto di
> Pescara.

## Che cosa cambia nel quadro

Pescara scende da 16 a 15, Taranto da 14 a 13, e Lecce SALE da 14 a 15, perche' `req_dati`
passa da 2 a 3 e nessun altro requisito scende. ⚠️ *Nella prima stesura di questo verbale avevo
scritto «Lecce resta 14» nella stessa frase in cui dicevo che un codice sale: una contraddizione
interna, corretta il 26/10 subito dopo aver letto il quadro rigenerato.* Le confidenze salgono: Lecce da bassa a media, Taranto da media a media-alta,
perché i codici che poggiavano su conteggi non letti ora poggiano su letture.

---

# Gli undici atti recuperati a mano — 27 ottobre 2026

*Il piano di lavoro diceva: «gli 11 atti già recuperati a mano sono in `atti/` e letti da
`scripts/leggi_atti.py`: nessuno ha ancora mosso un codice. Vanno arbitrati uno per uno, a
partire da Torino». Due terzi di quella frase erano sbagliati.*

## ⚠️ Nove degli undici erano già stati letti

Gli undici file riguardano sette comuni, e per **cinque** di questi
`delibera_stato` era già `letta`: l'atto era stato letto via URL in Fase 1, e il suo contenuto
è già nel record.

| comune | file | stato prima | che cosa aggiunge |
|---|---|---|---|
| Torino | 2 | `letta` | ⚠️ **niente**: il primo è l'atto già letto, il secondo è una **D.G.R. della Regione Piemonte**, non un atto del comune |
| Cosenza | 1 | `letta` | niente |
| Enna | 1 | `letta` | niente: è la G.M. 43/2025 già letta |
| Prato | 2 | `letta` | niente |
| Vibo Valentia | 2 | `letta` | niente |
| **Firenze** | **2** | `bloccata_da_waf` | **l'atto, per la prima volta** |
| **Barletta** | **1** | `attestata_non_raggiungibile` | **l'atto, per la prima volta** |

## ⚠️ E la decisione su Torino era già stata presa, il 13 ottobre

Avevo annunciato come arbitrato aperto il passo della DEL 102/2021 sul **Disability Manager**
della Città. Quel passo è in `coinvolgimento_evidenza` di Torino **da prima**, e la regola che
lo governa è nel §4 del codebook **dalla v1.22**:

> «**Disability Manager** o referente interno sulla disabilità nominato nell'istruttoria —
> è l'amministrazione che parla a sé stessa: il codice 1 richiede un'affermazione di
> coinvolgimento di soggetti **esterni**. Non vale nemmeno 1.»

E la voce del registro dice anche perché fu scritta: il caso ricorre in **quattro** comuni —
Torino, Alessandria, Treviso, Cosenza — e tutti e quattro i codificatori avevano già
convergito su 0 senza che la regola esistesse. *Lezione:* avevo letto il referto degli atti e
non il codebook. Un piano di lavoro che riapre una decisione chiusa costa quanto uno che ne
chiude una aperta troppo presto.

## I due esiti, e sono opposti con la stessa regola

### Firenze — lo zero passa da osservato a documentato

La D.C. 31/2024 (14 pp.) **descrive l'istruttoria e ne nomina i soggetti**: la procedura
regionale toscana — «*istruttoria, entro 60 gg dalla ricezione, del settore protezione civile
della regione in raccordo con l'ufficio di protezione civile della provincia/città
metropolitana*» — e il piano è approvato «*successivamente al recepimento delle osservazioni di
Regione Toscana e Città Metropolitana*». Nessuna associazione di rappresentanza.

Le associazioni compaiono una volta sola, nel dispositivo di trasmissione **dopo**
l'approvazione, e sono «*associazioni di volontariato e soccorso presenti sul territorio
comunale*»: informazione a valle e volontariato di protezione civile, due cose che il §3 e il §4
tengono fuori dalla scala.

**`coinvolgimento_evidenza_forza` da `comunicato_comunale` a `atto`. Il codice resta 0.**

⚠️ `delibera_stato` passa da `bloccata_da_waf` a `letta`, e il valore di partenza era già
dichiarato come inesatto nel record: il meccanismo reale era il `robots.txt` di
`accessoconcertificato.comune.fi.it`, «*User-agent: \* Disallow: /*». **L'ostacolo era nostro per
protocollo, non del comune** (R11), e una persona con un browser lo ha rimosso in un minuto.

### Barletta — lo zero passa da osservato a documentato, dopo una mia correzione

La G.C. 4 del 19/01/2024 (6 pp.) approva la revisione della sezione sul rischio idraulico
finanziata dal POR Puglia. Nomina il «*ufficio proponente (servizio protezione civile)*» come
proponente della revisione, il parere tecnico favorevole del responsabile, e ricostruisce l'iter
del finanziamento regionale (avviso D.D. 276 e 306/2020, graduatoria D.D. 124 e 423/2021).
Nessuna associazione di rappresentanza, nessun riferimento alla disabilità.

**`coinvolgimento_evidenza_forza` da `nessuna` a `atto`. Il codice resta 0.**

⚠️ **Avevo deciso `nessuna`, invocando R12, e ho dovuto correggermi.** Il ragionamento era: l'atto
riguarda il finanziamento e tace sulla *redazione*, quindi è una fonte solida ma muta sul
processo. Ma il §3 ha già il discriminante, scritto alla **v1.23** dopo la rilettura dei 42
record con `forza = atto`:

> «il discriminante **organo o ufficio** — nominare una struttura amministrativa come proponente
> o estensore vale `atto`, nominare soltanto organi deliberanti e pareri di rito vale `nessuna`»

Un «ufficio proponente» nominato è precisamente il primo caso. R12 riguarda l'atto **muto**, e
questo non lo è.

La prova che la regola scritta funziona meglio del mio ragionamento è **Savona**, dove porta
all'esito opposto e corretto: lì l'atto nomina la *Giunta comunale* come proponente della
proposta deliberativa e la *Terza Commissione consiliare* per il parere — organi deliberanti e
pareri di rito — e la forza resta `nessuna`.

⚠️ Il file del **piano** di Barletta recuperato a mano è invece di **0 byte**: il piano resta non
acquisito.

## L'inferenza che i due casi suggerivano, e che è falsa

Avevo scritto, quando credevo che Barletta restasse `nessuna`, che i due casi suggerivano un
rendimento scarso dal leggere le 46 delibere mancanti. ⚠️ **Era falso due volte.** Barletta
documenta, e comunque dei **51** atti letti **43** danno `forza = atto`, cioè l'**84%**. Le
delibere non reperite restano il margine di miglioramento più grande della Fase 1.

## Un'invariante nuova, che non ha trovato niente

`scripts/coerenza.py` ora esercita `controlla_atto_muto()`: un atto `letta` con
`forza = nessuna` **deve** citare R12 nelle note o nell'evidenza. Sono quattro casi — Savona,
Enna, Lecco, Barletta — e **tutti e quattro la citavano già**.

Il controllo nasce comunque, e da un mio errore di lettura: su Savona il campo
`soggetti_consultati` ha tre voci, l'ultima delle quali dice alla lettera che l'atto «*non
elenca altri soggetti né consultazioni esterne: solo l'iter istituzionale interno*». Letto così,
sembrava la condizione della v1.9 per uno zero documentato, e per qualche minuto l'ho trattato
come un errore da correggere **verso `atto`**. Era invece R12 applicato bene: l'atto nomina
l'iter di approvazione, non la redazione.

⚠️ **La correzione che stavo per fare andava nella direzione che fa comodo alla tesi** — più
zeri documentati significa un'assenza più solidamente accertata — e la sola difesa è stata
chiedersi *che cosa* l'atto elencasse. Il controllo esiste perché quella difesa non deve
dipendere da chi codifica.

## ⚠️ E la «regola nuova» che volevo scrivere era già scritta

Dai tre casi avevo ricavato un discriminante — *l'atto documenta solo se descrive la redazione o
l'istruttoria e ne enumera i soggetti; l'iter di approvazione non è la redazione* — e stavo per
portarlo nel codebook come chiarimento additivo con un alzamento di versione.

**È la v1.23, scritta il 13 ottobre**, in forma più precisa della mia: il discriminante non è
*redazione contro approvazione* ma *ufficio contro organo*, e la differenza non è sottile —
è esattamente ciò su cui avevo sbagliato Barletta. **Nessun alzamento di versione: il codebook
non va toccato.**

*Lezione, e si ripete tre volte in un pomeriggio.* Su Torino avevo riaperto una decisione chiusa
alla v1.22; su Barletta avevo ragionato contro una regola della v1.23; e qui stavo per scriverne
una terza che esisteva già. In tutti e tre i casi avevo letto il referto degli strumenti e non il
codebook. ⚠️ **Un codebook di mille righe con un registro di ventisette versioni non si ricorda:
si consulta**, e il momento per consultarlo è *prima* di chiamare qualcosa una decisione aperta.

---

# Fase A — la verifica cieca con lo strumento v0.3: il cancello non tiene

*27-28 ottobre 2026. Dodici comuni, tre codificatori Sonnet indipendenti, strumento redatto da
`scripts/fase2_redigi_strumento.py`. Campione stratificato per somma dei requisiti, seme
dichiarato 20261027, in `fase2/verifica_cieca_v03/_campione.json`.*

## L'esito, in una riga

**L'accordo esatto sul confine 1/2 è 0,306.** La soglia dichiarata nel piano di lavoro era 0,60.
Il pilota del 24 ottobre dava 0,438 — ma quel numero era stato misurato con uno strumento
mutilato (difetto 44), quindi il confronto utile non è *0,438 → 0,306*: è che **con lo strumento
integro il gradino non si riproduce.**

## Non è la contaminazione dei corpora

Due comuni del campione hanno un corpus difettoso per ragioni accertate lo stesso giorno: su
**Caserta** il difetto 45 teneva 210 pagine su 343 fuori dal dossier — e il codificatore cieco le
ha lette, io no, quindi su quel comune i due hanno letto documenti diversi; su **Venezia** il
piano principale di 94 pagine è mojibake nella cache con `quota_illeggibile = 0.0`, e il
codificatore cieco lo ha letto rifacendo l'OCR.

Togliendo entrambi, l'accordo esatto sul confine 1/2 scende a **0,282**.

⚠️ **I corpora difettosi non spiegano il disaccordo: togliendoli peggiora.** La causa è la scala.

## Il reperto che vale più del numero

| Variabile | n | accordo pesato | **accordo esatto** | Gwet AC1 | lettura dell'AC1 |
|---|---|---|---|---|---|
| ⚠️ `req_formazione_esercitazioni` | 12 | 0,750 | **0,000** | 0,679 | «discreto» |
| ⚠️ `req_coordinamento` | 12 | 0,880 | **0,167** | 0,845 | «molto buono» |
| `req_valutazione_necessita` | 12 | 0,889 | 0,250 | 0,857 | «molto buono» |
| `req_dati` | 12 | 0,898 | 0,333 | 0,868 | «molto buono» |
| `req_piano_comunicazione` | 12 | 0,926 | 0,333 | 0,910 | «molto buono» |
| `req_censimento_risorse` | 12 | 0,907 | 0,417 | 0,886 | «molto buono» |
| `req_informazione_sul_piano` | 12 | 0,935 | 0,417 | 0,921 | «molto buono» |
| `req_reti_supporto` | 11 | 0,980 | 0,818 | 0,975 | «molto buono» |
| **tutti i requisiti** | **95** | **0,895** | **0,337** | **0,863** | **«molto buono»** |

⚠️⚠️ **Su `req_formazione_esercitazioni` due codificatori competenti, con lo stesso strumento e
lo stesso dossier, non hanno concordato NEMMENO UNA VOLTA su dodici comuni — e il coefficiente
pesato lo chiama «discreto».** Il complesso dei requisiti ha un AC1 di 0,863, «molto buono», con
un accordo esatto di 0,337.

Questa è la dimostrazione, su dati, dell'avvertenza che `scripts/fase2_affidabilita.py` porta
scritta da due giorni: con quattro categorie il peso di un disaccordo di un passo è 0,889, e il
passo di un solo gradino è **proprio quello che il §6 dichiara il discriminante del paper**. I
pesi quadratici attenuano l'unico errore che qui conta. **Nel paper il numero di testa deve
essere l'accordo esatto**, e il coefficiente pesato va riportato accanto, non al posto suo.

## La direzione del disaccordo, che è sistematica

| io ↓ / cieco → | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| **0** | — | 8 | 2 | 0 |
| **1** | 29 | 30 | 7 | 0 |
| **2** | 11 | **38** | 18 | 0 |
| **3** | 0 | 3 | **11** | 0 |

Dico 2 dove il cieco dice 1 in **38** casi, e il contrario in 7. Dico 1 dove dice 0 in 29 casi,
e il contrario in 8. Delle quattordici volte in cui ho assegnato 3, il cieco non ha mai
assegnato 3: **la colonna del 3 è vuota.** Tre codificatori su tre non hanno usato il codice 3
nemmeno una volta (uno lo ha usato una sola volta, su `req_dati` di un comune).

⚠️ **Non è rumore: è una soglia diversa, applicata in modo coerente.** Io leggo come «misura con
soggetto e procedura» ciò che loro leggono come «requisito nominato». E la mia lettura è quella
di chi ha scritto il codebook: è il modo in cui un autore legge il proprio strumento, non il modo
in cui lo strumento funziona in mano a chi lo applica. **Il secondo è quello che conta**, perché
è ciò che farebbe un revisore.

## Che cosa i tre codificatori hanno chiesto, indipendentemente

Il brief imponeva a ciascuno di elencare i punti dello strumento che non lo avevano deciso,
citando la frase esatta. ⚠️ **Hanno prodotto 34 segnalazioni, e convergono su nove domande.**
Tre lettori indipendenti che si fermano negli stessi punti non sono tre lettori distratti.

| # | la domanda a cui il §6 non risponde | la frase che non decide | chi |
|---|---|---|---|
| 1 | **Quanto deve essere specifica la «procedura»?** E vale 2 un soggetto senza procedura, o una procedura senza soggetto? | §6: «misura con **soggetto responsabile** e **procedura**: chi fa che cosa» | A, B, C |
| 2 | **Come si traducono in 0-3 le cinque componenti del coordinamento?** E la funzione sanitaria del COC, da sola, vale 0, 1 o 2? | §5.3: «Il requisito si gradua su quante delle cinque il piano nomina» | A, B, C |
| 3 | **`ob_accessibilita_informazioni`: se una delle due metà ha contenuto e l'altra no, è 0 o 1?** Il «minore dei due» dà 0; il §6 dice che 0 vuol dire che il piano non contiene nulla. **Le due regole si contraddicono.** | §5.2 «si codifica l'obiettivo sul minore dei due» contro §6 «0 = il piano è stato letto e non contiene nulla» | A, B, C |
| 4 | **I `tipo_*` misurano il nominare il gruppo o la misura attaccata al gruppo?** Il §5.4-bis chiede *due* codifiche e c'è *un* campo per tipo | §5.4-bis: «con i valori del §6» + «Nominare il gruppo e dargli il canale sono due domande distinte» | A, B, C |
| 5 | **Il reperto sui dati nominativi abbassa il codice?** | §5.3: «Un piano che tratta dati nominativi in pianificazione non è conforme: è un reperto, e si annota» | B, C |
| 6 | **§6.1: una periodicità è un «termine»? E «in corso» senza data?** | §6.1: «contenuto, soggetto e **termine** sono scritti» | A, B, C |
| 7 | **`fmt_*`: prescrivere un *riguardo* («tenendo conto dell'eventuale presenza di persone di lingua straniera») vale `prescritto`?** | §5.4, nessuna frase lo decide | A, C |
| 8 | **Un modulo che esiste e non è compilato pesa 0 o 1?** | §7.3-bis: «Il campo che esiste non è il dato che c'è» | A |
| 9 | **Che cos'è un «allegato attuativo» del codice 3?** Una scheda operativa allegata lo è? | §6, criterio del 3 | A |

Due osservazioni aggiuntive degli stessi rapporti:

- ⚠️ **Il §6 e il §7.5 si contraddicono sul corpus parziale.** Il §6 dice «se la lettura è
  parziale si usa `nr`, non 0»; il §7.5 dice che su un corpus parziale «ogni zero è un minimo
  dichiarato», cioè ammette lo 0. *(A, ambiguità 2.)*
- **Il mio brief ha ristretto per errore l'enum dei formati** a `assente` / `prescritto` /
  `prescritto_attuato`, mentre il §5.4 ammette anche `previsto_futuro` e `nr`. Un codificatore ha
  usato `previsto_futuro` dichiarandolo, un altro ha messo `assente` dove avrebbe usato
  `previsto_futuro`. **È un difetto del brief, non dello strumento**, e sei dei disaccordi su
  `fmt_lingua_straniera` possono dipenderne.

## La decisione

**La Fase B non parte.** Non si codificano 65 comuni con una scala il cui gradino centrale non si
riproduce: si produrrebbero 65 record che misurano chi li ha codificati.

Il §6 va riscritto con **regole di decisione esplicite** — una lista di condizioni verificabili
al posto di «soggetto e procedura» — e le nove domande qui sopra sono l'ordine del giorno. È un
**cambio di regola**, quindi impone la ricodifica dei 29 record esistenti, e la Fase A va
rifatta sullo strumento nuovo.

⚠️ **E va detto che questo è il risultato migliore che la giornata poteva dare.** La verifica è
servita a esattamente ciò per cui era stata messa prima della Fase B: ha fermato 65 codifiche
inaffidabili al costo di 12, e ha consegnato la lista dei punti da riscrivere, scritta da chi ha
provato ad applicarli. Un accordo di 0,306 trovato dopo i 94 comuni sarebbe stato un paper da
rifare.

## I tre codificatori hanno anche trovato tre difetti degli strumenti

Nessuno dei tre era visibile dai numeri: li ha trovati chi leggeva i piani.

- **810 pagine invisibili** al dossier (difetto 45): su un comune il piano vero, 211 pagine in
  quattro volumi, era in una sottocartella della cache che il glob non apriva.
- **Il mojibake di Venezia** passa con `quota_illeggibile = 0.0`: il controllo del difetto 41 ha
  un falso negativo, e il piano principale non è mai stato visto da nessuno strumento.
- ⚠️ **Una credenziale PEC in chiaro**, ricopiata dal dossier in un file versionato (difetti 46
  e 47).

E `fase2_eleggibilita.py` non ha segnalato né Caserta né Venezia né Ascoli Piceno, che sono i
tre casi in cui il corpus non era quello che il dossier faceva credere.

---

# I tre anni aperti, chiusi leggendo i documenti — 31 ottobre 2026

*Tre comuni entrati con il recupero manuale avevano un anno di piano che il record affermava e
il documento non confermava. Chiusi tutti e tre, e due esiti su tre non erano quelli attesi.*

## Il principio: l'anno non si legge dal nome del file né dall'URL

Su Imperia l'avevo imparato a mie spese il 30 ottobre — il record diceva 2018 e i file si
chiamano `PARTE I_2026-signed` — e la lezione vale al rovescio: **anche il nome del file può
mentire**, perché `integra_manuale.py` lo costruisce dal record. L'unica fonte è il documento.

## Viterbo: il 2020 dell'URL è escluso dal documento

Cercate le formule di approvazione in tutte le **181 pagine**: il piano non contiene una data
di approvazione né un riferimento a una delibera propria. Ma il dato interno più recente è
«*aggiornamenti risalenti al 01/01/2022*» sulla popolazione residente, e nessun anno successivo
al 2022 è citato.

⚠️ Un piano del 2020 non può contenere dati al 1 gennaio 2022: lo slug
`aggiornamento-piano-emergenza-anno-2020` è il nome vecchio di una pagina riusata. Il **2023**
resta, con `piano_anno_incerto = si` perché il documento non lo dice. In ogni caso Viterbo è
**pre-decreto**, quindi la variabile indipendente non è in discussione.

## Novara: il file recuperato è la delibera, e lo zero diventa documentato

`dlc_00043_24-07-2025.pdf` non è un allegato: è «**Deliberazione N° 43 del 24/07/2025 —
APPROVAZIONE DELL'AGGIORNAMENTO DEL PIANO COMUNALE DI PROTEZIONE CIVILE E DEL REGOLAMENTO —
ANNO 2025**», 12 pagine, e cita il D.Lgs 1/2018.

- L'anno **2025** e la data **24/07/2025** sono confermati dal documento: `piano_anno_incerto`
  passa da `si` a `no`. Il 24 luglio è **posteriore al 10 marzo 2025**, quindi Novara resta fra
  i piani post-decreto.
- L'atto ricostruisce l'**intera istruttoria**: la proposta del Settore Lavori Pubblici,
  l'incarico professionale esterno per il Piano, il **Comitato comunale di Protezione civile**
  che «*ha preso atto dell'aggiornamento […] come da verbale del 5 dicembre 2024*», i pareri
  preventivi chiesti a Prefettura e Provincia che «*non hanno inviato pareri*», e l'esame in
  Commissione Consiliare del 18/07/2025.
- **Nessuna associazione di rappresentanza, nessuna persona con disabilità.** Per il
  discriminante organo-o-ufficio del §3 (v1.23) — una struttura amministrativa nominata come
  redattrice vale `atto` — **lo zero di Novara è documentato**.

Gli zeri documentati da un atto passano da 41 a **42 su 102**; le delibere lette da 52 a **53**.

⚠️ **E un reperto per la Fase 2.** Fra gli elaborati approvati compare «**3.A_Piano di
Comunicazione**» come documento allegato a sé. I codificatori ciechi hanno scritto, su comune
dopo comune, che `req_piano_comunicazione` non arriva a 2 perché «*non esiste il documento
specifico*»: qui esiste, ed è il primo del corpus. Va cercato.

## ⚠️ Campobasso: il documento non è il piano, ed è di vent'anni prima

Il record attesta un piano approvato il **26/01/2026** da dichiarazione in pagina. Il documento
recuperato è di **210 pagine** e porta 2006 nel testo. Il discriminante non è una data sul
frontespizio, ma **la norma citata**:

| spia | riscontri |
|---|---|
| D.Lgs 1/2018, «Codice della protezione civile» | **0** |
| L. 225/1992 | 13 |
| art. 108 D.Lgs 112/1998 | 4 |
| metodo Augustus | 6 |
| qualunque anno dal 2018 in poi, 2026 compreso | **0** |

**Ogni piano scritto dopo il 2018 cita il Codice**, che ha sostituito quell'impianto. Questo non
lo nomina mai e si fonda sulla legge abrogata: è un piano dell'era 225/1992, coerente con il
2006.

**Decisione.** `piano_anno` resta **2026**, perché la pagina comunale attesta quel piano come
vigente e R6 dice che vale il vigente. Ma il documento che abbiamo è un piano **superato**, e
per R6(a) non è quello da codificare: spostato in `piani/_superati/`, `piano_n_file` torna a 0 e
`piano_reperimento` diventa `attestato_non_pubblicato` — che è ciò che Campobasso è davvero.
**Non va codificato in Fase 2**: i suoi zeri starebbero su un documento di vent'anni prima del
decreto che la ricerca misura.

⚠️ **È lo stesso errore di Chieti con un'altra faccia**: là il documento era di un altro **ente**,
qui di un'altra **epoca**. E in entrambi i casi era entrato nel corpus senza che nessuno
strumento se ne accorgesse, perché `fase2_eleggibilita.py` sa contare pagine e caratteri e non
sa leggere quale legge il piano citi.

## Che cosa resta aperto

Il piano vigente di Campobasso, approvato il 26/01/2026, **non lo abbiamo**: la pagina lo
attesta e non lo pubblica. Si aggiunge ai comuni `attestato_non_pubblicato`, per cui l'accesso
civico resta l'unica via (§9.4).

---

# Fase A sulla v0.7 — il cancello tiene, 10 novembre 2026

*Sei comuni, un codificatore cieco, strumento redatto dalla v0.7. Sottocampione annidato dei 12,
scelto per **densità di casi al confine** e non per volume: criterio e ragione in
`fase2/verifica_cieca_v04/_sottocampione_v07.json`. Rapporto generato in
`log/fase2_affidabilita_v07.md`.*

## L'esito

| | v0.3 | **v0.7** |
|---|---|---|
| accordo esatto sul **confine 1/2** | 0,306 | ⚠️ **0,731** |
| intervallo di Wilson 95% | — | **[0,615 – 0,823]** |
| accordo esatto su **tutti i requisiti** | 0,337 | **0,741** |
| accordo esatto sugli **obiettivi** | — | **0,833** |
| ⚠️ `req_formazione_esercitazioni`, accordo esatto | **0,000** | **0,833** |
| asimmetria sul confine 1/2 (io più alto / cieco più alto) | 38 / 7 | **4 / 2** |

**Il cancello era ≥ 0,60 sull'accordo esatto del confine 1/2, dichiarato prima della misura.
Passa.**

⚠️ **E va riportato con l'intervallo, non da solo.** Con 67 casi al confine il limite inferiore
di Wilson è **0,615**: clear la soglia, ma di poco. Chi legge il paper deve vedere l'intervallo,
perché 0,731 su sei comuni non è 0,731 su sessanta.

⚠️ **Due ragioni per cui questa è una stima conservativa**, e vanno dette entrambe perché tirano
nella stessa direzione: il sottocampione **concentra** i casi difficili (67 casi al confine su
108 confronti, contro il 58% della tornata precedente), e i 13 campi codificati sono i soli
ordinali, cioè quelli su cui il disaccordo vive — formati e `tipi_*`, che concordano facilmente,
non entrano a diluire.

## Il reperto che vale più del numero di testa

`req_formazione_esercitazioni` passa da **0,000 a 0,833**. Nella tornata v0.3 due codificatori
con lo stesso strumento e lo stesso dossier **non avevano concordato nemmeno una volta su dodici
comuni**, e l'AC1 pesato chiamava quel disastro «discreto». ⚠️ **Quella variabile non era
difficile: era mal definita**, e la differenza fra le due cose non si vede da un coefficiente —
si vede riscrivendo la regola e rimisurando.

## L'asimmetria sistematica è scomparsa, e se n'è formata una più piccola altrove

Sul confine 1/2 l'autore era più alto del cieco in **38 casi contro 7**; ora è **4 contro 2**,
cioè rumore. Ma sul complesso dei confronti resta **13 contro 5** nella stessa direzione, e si è
spostata:

> ⚠️ **Il nuovo fronte è il confine 0/1:** dico 1 dove il cieco dice 0 in **9 casi**, e il
> contrario in 3. È il §6.1-bis — *quali espressioni contano come «nominare il gruppo»* — e il
> codificatore l'ha nominato al punto 3 della propria lista: «persone fragili», «soggetti con
> fragilità», «categorie vulnerabili della popolazione» sono varianti che la lista chiusa non
> contempla.

**Non è un cancello mancato** — il cancello era sul gradino 1/2 — **ma è il prossimo numero da
sorvegliare**, e va dichiarato nel paper accanto a quello che passa. Lo 0/1 separa «il piano non
ha pensato a questa popolazione» da «la nomina e non provvede»: è il confine su cui poggia la
risposta alla prima domanda di ricerca.

## La variabile più debole, e dove sta il suo problema

`req_reti_supporto`: accordo esatto **0,333**, e **4 dei 18 disaccordi**. Il codificatore ha
indicato la causa al punto 11: a Pescara la **rete di supporto** ha composizione e termine di un
anno mentre il **coordinamento del §2.1.2** non è costituito, e il §6 non dice se la rete possa
valere come coordinamento. Due campi che si contendono lo stesso passo del piano.

## Che cosa questo chiude, e che cosa no

**Chiude** la questione aperta il 27 ottobre: la scala del §6, nella forma v0.7, si riproduce sul
gradino che il paper usa. I numeri di Fase 2 sono utilizzabili, **con l'intervallo dichiarato**.

**Non chiude**, e nessuno lo scambi per chiuso:

1. la misura è su **sei comuni su 32 codificati**, e su **32 su 100** comuni con un piano;
2. il **confine 0/1** ha un'asimmetria di 9 contro 3;
3. il **codice 3 è vuoto** su tutte le celle, Viterbo compreso — il §6.4 lo dichiara in anticipo
   come reperto («*i piani prescrivono e non si danno i mezzi di verificare di aver
   prescritto*»), e la Fase 1 ha chiuso allo stesso modo sulla propria scala;
4. i **quattordici punti** che il codificatore ha elencato restano aperti, e i tre che toccano più
   celle sono: le varianti di «fragilità» (§6.1-bis), la funzione **senza alcun responsabile
   nominato** — che cade fra la riga che passa e la riga che non passa del Test B — e il
   **testo da modello** condiviso fra comuni, che la scala non distingue dal testo proprio perché
   F2 sta nel §4 e non nel §6.

---

# 01/12/2026 — Sottotitoli di Trento e Cagliari, e la fusione dei materiali

**Decisione dell'utente** (26-27/11): per la domanda 3 valgono i risultati del ramo
`analisi-metodologia`, fuso oggi in `master` (`pilota/RISULTATI_materiali_v034.md`). I campi
`materiali_*` della Fase 1 non si riallineano a quella codifica: restano come controllo
indipendente. Si correggono solo i due record che contraddicono una **verifica a vista
dell'utente** già registrata (`pilota/VERIFICA_UMANA.md`, 31/10/2026), come proponevano la
consegna di integrazione (§4) e quella del clone (§4.1).

| comune | prima | dopo | perché |
|---|---|---|---|
| Trento | `opuscolo\|video\|lis\|lingua_straniera` | + `sottotitoli` | gli 8 video LIS del piano hanno i sottotitoli **impressi** all'origine, prodotti con il video |
| Cagliari | `video\|lis\|sottotitoli` | − `sottotitoli` | l'interprete LIS c'è, ma i sottotitoli sono quelli **automatici** di YouTube: l'API non registra nessuna traccia caricata, quindi non sono un formato prodotto dal comune |

Non è un cambio di regola, quindi la versione del codebook resta la stessa: si applica a due record
la regola esistente, sulla base di ciò che l'utente ha visto. `coerenza.py` dà 0 errori;
`censimento_fase1.csv` è rigenerato.
