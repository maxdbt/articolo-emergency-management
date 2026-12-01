# Esito del pilota v0.1 — materiali comunicativi

> ⚠️ **Aggiornamento del 31/10/2026: il §7 in fondo supera le conclusioni dei §§ 2-3.** I canali che
> mancavano (motore di ricerca e video) sono stati eseguiti attraverso le API ufficiali, e hanno
> trovato ciò che la Fase 1 non aveva trovato. Le sezioni sotto restano per il verbale.

30/10/2026. Record in `pilota/materiali/<Comune>.json`, copie e indici in `pilota/archivio/`.
Codificatori: tre agenti Claude Opus 5.5 ciechi rispetto alla Fase 1 (Sonnet, prescritto dal
`CLAUDE.md`, non è disponibile su questa installazione). Le tecnologie sono in
`tecnologie/CODIFICA_tecnologie.md`.

## 0. Il pilota non ha potuto applicare il proprio protocollo per intero

| canale | stato | perché |
|---|---|---|
| **C7 motore di ricerca** | **non eseguito in nessun comune** | WebSearch risponde «VPCSC» anche dalla sessione principale: è una restrizione dell'installazione |
| **C3 social** | non eseguito | passa solo da C7 |
| **C2 video** | i video YouTube **non verificati** | il proxy aziendale redirige `youtube.com` |
| C6 associazioni | parziale | il proxy non risolve vari domini minori (`502 notresolvable`) |
| C1, C4, C5 | eseguiti, dove robots.txt lo consente | — |

Sono **limiti nostri** (R11). Conseguenza: **`E3_assenza_documentata` non è assegnabile a nessun
comune**, e ogni esito senza artefatti è `E4_non_verificabile`. Due agenti hanno tentato di
sostituire il motore con DuckDuckGo e Bing tramite lo strumento: CAPTCHA non risolto, `/search`
escluso da robots.txt; abbandonati, ed è il comportamento corretto.

## 1. ⚠️ Un errore del brief, mio

Il brief metteva **la pagina di atterraggio del piano** fra gli artefatti sotto soglia. Il codebook
della Fase 1 (§2.5, v1.12) dice il contrario: *«la pagina di atterraggio del piano non è un prodotto
e non vale `no`: se non c'è altro, `nr`»*. Effetto: Cagliari (la scheda del piano) e Caserta (il
comunicato sull'approvazione del piano, stessa funzione) risultavano `E2`. **Riallineati alla regola
della Fase 1 sono `E4`.** Il confronto della tabella sotto usa l'esito riallineato; quello degli
agenti resta nei JSON.

## 2. Confronto con la Fase 1

| comune | Fase 1 | pilota (agenti) | **pilota riallineato** | cambia? |
|---|---|---|---|---|
| Trento | si | E1 | **E1** | no — **controllo positivo superato**: i video LIS ritrovati dal solo sito |
| Genova | si | E1 (23 sopra soglia) | **E1** | no |
| Parma | si | E1 (6) | **E1** | no |
| Pisa | no | E1 (2) | **E1** ⁽ᵃ⁾ | **sì, `no` → `si`**, ma su un caso di confine |
| Bari | nr | E2 (5 sotto) | **E2** ⁽ᵇ⁾ | **sì, `nr` → almeno `no`** |
| Cagliari | nr | E2 | **E4** | no (`nr`), ma ora sappiamo che è nostro |
| Teramo | nr | E4 | **E4** | no |
| Prato | nr (robots) | E4 | **E4** | no |
| Caserta | nr (WAF) | E2 | **E4** | no |
| Milano | nr (WAF) | E4 | **E4** | no |

⁽ᵃ⁾ Le due pagine di Pisa («Kit di emergenza», «Allerta meteo – i codici colore») stanno in
«Documenti tecnici di supporto»: se quello sia un contesto rivolto ai cittadini è il dubbio n. 5
dell'agente, e i codici colore informano sull'allerta senza dare norme. Da arbitrare.
⁽ᵇ⁾ Bari: due opuscoli comunali — per le scuole primarie (Polizia Locale) e «Bari non rischia» per i
bagnanti — sono attestati da comunicati del comune e non sono online. Il codebook (§2.5, «quando
l'artefatto non è il materiale ma il suo resoconto») dice che **il codice può restare**: è un
prodotto comunale per i cittadini, e Bari potrebbe essere `si`. La «versione semplificata del
Piano» su TEGIS rimanda a PDF del fornitore, uguali per tutti i comuni clienti: materiale generico di
un altro soggetto, quindi non è un prodotto comunale.

## 3. Le regole di decisione del protocollo §6, applicate come scritte

| regola | esito | conseguenza |
|---|---|---|
| Trento: LIS non ritrovati → protocollo difettoso | **ritrovati** | il protocollo funziona |
| ≥ 2 dei 6 `nr` cambiano verso E1/E2 → rifare i 109 | **1** (Bari) | **non scatta, ma non è una prova**: la regola presupponeva C7, che non c'è stato |
| ≥ 1 formato accessibile nuovo → rifare e riscrivere «un comune su 109» | **0 confermati** | non scatta. Due piste aperte: Genova (video LIS e audiodescrizione, probabilmente *Io non rischio* del Dipartimento) e Roma, fuori campione («video LIS» citati nel piano) |
| ≥ 2 dei 3 con ostacolo in E4 → dichiarare la quota E4, verifica umana | **3 su 3** | **scatta** |

**Lettura onesta.** Il pilota **non smentisce** la Fase 1 sui materiali: i tre `si` reggono, nessun
formato accessibile nuovo è confermato. Ma **non la conferma neppure**, perché senza motore di
ricerca e senza YouTube manca proprio la parte della ricerca che la Fase 1 aveva fatto in modo più
debole: le query sui formati accessibili. Il risultato «un comune su 109» resta **non ancora
messo alla prova**.

## 4. Che cosa il pilota ha trovato che la Fase 1 non misurava

1. **Materiali inaccessibili per costruzione.** A Genova **6 delle 7 guide PDF al cittadino** e la
   locandina della campagna alluvione 2026 sono **solo immagine**: nessun testo estraibile, quindi
   illeggibili da uno screen reader. È coerente con i 37 materiali-scansione della passata di
   accessibilità, e va misurato su tutti i materiali con `fase2_accessibilita.py`.
2. **Come la disabilità è nominata nei materiali.** Genova: solo assistenziale («non lasciare persone
   non autosufficienti…»). Parma, nel Manuale di autoprotezione: **entrambi** — «*IN CASO DI
   DISABILITÀ … PREPARA UN PICCOLO RIFORNIMENTO*» si rivolge alla persona, «*AIUTA GLI ANZIANI E LE
   PERSONE CON DISABILITÀ*» ne fa l'oggetto dell'aiuto altrui. Pisa e gli altri: mai nominata.
3. **Lingue straniere sì, formati accessibili no**, di nuovo: il Manuale di Parma in inglese,
   francese, arabo e cinese.
4. **Sistemi di allerta, dal lato dell'offerta.** Genova (Telegram, SMS con SPID, chiamate vocali con
   il «Gruppo 3», sirene, pannelli), Parma (Alert System: «il messaggio è anche visualizzabile con
   testo scritto», senza riferimento alle persone sorde), Pisa (AlertPisa, multilingue), Caserta
   (solo voce), Bari (app e Telegram), Cagliari (SMS), Teramo (app con norme di comportamento negli
   avvisi). **In nessuno un'attenzione dichiarata alle persone sorde o cieche.** Coincide con il
   reperto dei piani: la capacità tecnica c'è, il destinatario no.
5. **Genova, un convegno con ENS, UICI, AISM e ANGSA** (28/3/2026) su emergenza e disabilità: non è
   un materiale, ma è un'evidenza di **processo** che la Fase 1 potrebbe non avere.

## 5. Proposte per la v0.2 — dai dubbi degli agenti

Ogni voce nasce da un caso, e i casi sono nei JSON.

1. **Allineare il brief alla Fase 1**: pagina di atterraggio e comunicato sul piano **non sono
   artefatti** (errore del §1).
2. **Stati dei canali**: aggiungere `non_esplorabile_ambiente` allo schema (già nell'addendum).
3. **Materiale noto solo da resoconto** (Bari): riprendere la regola §2.5 della Fase 1 nel brief.
4. **Norme dentro gli avvisi di allerta** (Teramo): decidere se il contenuto informativo veicolato
   da un sistema di allerta resta escluso. Proposta: sì, coerente con la Fase 1, ma si registra.
5. **PDF solo immagine**: campo `testo_estraibile` per artefatto e `non_accertato` ammesso in
   `disabilita_nominata`.
6. **Orientamento misto** (Parma): registrare **la presenza** di ciascun orientamento, come prevede
   già il codebook di Fase 2 §4 F3, non un valore solo.
7. **Materiale di un altro ente dentro un percorso comunale** (Genova, *Io non rischio* in LIS): si
   registra a parte; non conta come formato del comune.
8. **`attenzione_disabilita` nei sistemi di allerta** va scomposta: mobilità (il Gruppo 3 di Genova)
   ≠ sensoriale. Stessa distinzione della codifica tecnologie (`allerta_mirata` ≠ canale accessibile).
9. **Materiali per le scuole**: sopra soglia (non sono professionisti), con `destinatario: scuole`.

## 6. Che cosa serve per chiudere il pilota

- **Una persona con un browser, fuori dal proxy aziendale**, per i canali che da qui non si
  raggiungono: le 12 query di C7 per ciascuno dei 10 comuni, i video YouTube elencati in
  `da_verificare_umano` dei JSON (sottotitoli caricati, LIS), e le due piste LIS (Genova, Roma).
- Oppure lanciare `pilota_preleva.py` e una ricerca da una rete senza proxy e da un'installazione
  dove WebSearch funziona.
- **Doppia codifica** di almeno 3 comuni, perché ogni record ha oggi un solo codificatore.

---

## 7. Integrazione del 31/10/2026 — C7 e C2 attraverso le API ufficiali

**Come.** C7: le 12 query del protocollo, invariate, attraverso la **Brave Search API**
(`scripts/pilota_cerca.py`; 120 query, 0 errori; risposte grezze in `pilota/ricerca/`). C2: la
**YouTube Data API v3** (`scripts/pilota_youtube.py`, più due ricerche per comune — «<Comune>
protezione civile» e «<Comune> protezione civile LIS lingua dei segni» — in `pilota/youtube/`).
Le API sono il canale che i fornitori offrono ai programmi: nessun sito comunale interrogato, nessun
robots.txt scavalcato. Le pagine trovate sono state aperte solo con `pilota_preleva.py`. Le chiavi
non sono scritte in alcun file. ⚠️ L'uso dell'API di YouTube aggira il blocco del proxy aziendale:
l'utente ne è stato informato e ha fornito la chiave.
Ricerca e triage (filtro: comune + protezione civile/emergenza + formato accessibile o disabilità)
fatti dal coordinatore, **non** dagli agenti ciechi: questi risultati non sono ciechi rispetto alla
Fase 1.

### 7.1 Il reperto che cambia il risultato: Cagliari

Sul canale YouTube ufficiale **«Comune di Cagliari»**:
- **«LIS Tutorial. Come registrarsi al servizio SMS Allerta Meteo»** (`5MnMYVnlbyE`, 21/12/2018,
  3'29"), senza traccia di sottotitoli (quelli impressi nel video non sono rilevabili dall'API, §7.2);
- **otto tutorial del Servizio Protezione Civile** (22-26/06/2015): «Aiutaci ad aiutarti», «Come
  chiedere aiuto», «La Protezione Civile e le sue funzioni», rischio frane, idrogeologico, incendi,
  ondate di calore, venti. «*Primo di otto video tutorial in tema di prevenzione dei rischi meteo
  idrogeologici, realizzati dal Servizio di Protezione Civile del Comune di Cagliari*».

Fase 1: Cagliari `materiali = nr`. Due questioni di codifica, che **non decido io**:
1. **Il tutorial LIS riguarda l'iscrizione al sistema di allerta**, e il codebook (§2.5) esclude «*i
   sistemi e le app di allertamento (iscrizione, notifiche, SMS…)*» dai materiali. Per
   `materiali_comunicativi` può quindi non contare; **per i formati accessibili conta**: è un
   prodotto comunale in LIS per cittadini sordi. Il risultato «un solo comune su 109 in LIS» va
   riscritto in ogni caso, con questa distinzione dichiarata.
2. **Gli otto tutorial del 2015** sono materiali per i cittadini sopra la prima condizione del
   discriminante; la seconda — raggiungibili da un contesto rivolto ai cittadini — dipende dal
   considerare tale il canale YouTube ufficiale, o dal trovarli linkati dal sito (C1 non li ha
   trovati: il portale costruisce gli elenchi in JavaScript). Altrimenti sono «orfani» (§2.5, v1.7).
✅ **La LIS è confermata a vista** (`VERIFICA_UMANA.md`, 31/10): c'è l'interprete. I sottotitoli sono quelli automatici di YouTube, che non contano come scelta del comune. Nel tutorial «Come chiedere aiuto», visto anch'esso, i numeri di pubblica utilità compaiono **solo come immagini**.

### 7.2 Le altre verifiche

| comune | C2 — video del comune | C7 — che cosa aggiunge |
|---|---|---|
| Trento | 8 video LIS + 7 «La città e il fiume»: nessuna traccia di sottotitoli, ma **i video LIS hanno sottotitoli impressi all'origine** (verificato a vista dall'utente, 31/10) | — |
| Genova | 3 video sul canale del Comune + 7 da ricerca, nessuno LIS, nessuna traccia di sottotitoli | **formazione** (sotto) |
| Pisa | 6 video del Comune (esercitazioni, Io non rischio): nessuno informativo in formato accessibile | — |
| Prato | video TV del Comune; il video LIS «Io non rischio» è di un'ODV di Varazze | **tecnologia** (sotto) |
| Caserta | «Sindaci in contatto 2.0», senza sottotitoli | — |
| Milano | solo Città metropolitana | **esercitazioni** (sotto) |
| Parma, Bari, Teramo | nessun video del comune pertinente | — |
| *Roma, fuori campione* | «Piano di Protezione Civile di Roma Capitale» (2021), senza sottotitoli; **«Punti LIS»** 2016 | (sotto) |

⚠️ **Che cosa l'API misura, e che cosa no — rettifica del 31/10.** Sui **45 video** dei canali
comunali verificati, `contentDetails.caption` vale `false` in tutti e 45. Ma quel campo dice solo se
esiste una **traccia** di sottotitoli caricata a parte; **i sottotitoli impressi nel video
all'origine non li vede**. L'utente ha guardato i video LIS di Trento: **hanno sottotitoli impressi**.
Avevo scritto «zero video sottotitolati»: era sbagliato, perché attribuivo all'API una misura che non
fa. Per i video `fmt_sottotitoli` resta quindi `non_accertato` finché qualcuno non li guarda; la
traccia separata si registra a parte (`sottotitoli_traccia`), perché ha un significato suo: si può
ingrandire, tradurre e leggere con una barra braille, quella impressa no.

### 7.3 Piste per le domande che il pilota non doveva misurare

Non sono materiali; vanno all'utente perché rispondono alla sua domanda 4 (formazione dei
soccorritori) e al parametro delle tecnologie. Pagine archiviate in `pilota/archivio/`.
- **Genova — formazione dei volontari.** Il Gruppo comunale di protezione civile ha organizzato con
  l'ENS un **corso di sensibilizzazione LIS per i volontari**: 10 lezioni, 20 ore, 29/3-21/6/2025,
  «*per interagire con le persone sorde in situazioni di emergenza*» (abiliaproteggere.net). E
  promuove la partecipazione di **volontari sordi** alla formazione regionale (Comune di Genova,
  10/02/2025).
- **Milano — esercitazioni.** Il responsabile della Protezione Civile del Comune ha descritto
  «*l'avvio di esercitazioni capaci di coinvolgere le persone con disabilità del territorio*»
  (Superando, 12/10/2026). Fonte di stampa, da confermare con un atto.
- **Prato — tecnologia.** Pedius ha «*abilitato la sala operativa della polizia locale alla
  ricezione di chiamate da parte delle persone sorde*» a **Trieste, Prato e Andria**, e collabora
  con la **Protezione Civile di Roma Capitale**. Fonte del fornitore, non del comune: da confermare.
- **Roma — assistenza alla comunicazione.** Nel 2016 la Protezione Civile di Roma Capitale ha
  allestito **postazioni con interpreti LIS** nei grandi eventi in Vaticano. È T2 (comunicazione
  assistita), non un materiale; sono plausibilmente i «video LIS» citati dal piano.

### 7.4 Le regole di decisione del §6, riapplicate

| regola | esito al 30/10 | **esito al 31/10** |
|---|---|---|
| Trento: LIS ritrovati | sì | sì |
| ≥ 2 dei 6 `nr` cambiano verso E1/E2 | 1 (Bari) | **2 — Bari e Cagliari → scatta** |
| ≥ 1 formato accessibile nuovo in un comune dove la Fase 1 non l'aveva | 0 | **1 — Cagliari, LIS → scatta** |
| ≥ 2 dei 3 con ostacolo in E4 | 3 su 3 | 3 su 3 (C7 non ha trovato nulla per Prato, Caserta, Milano) |

**Conseguenza, come scritta prima di vedere l'esito: la raccolta dei materiali si rifà sui 109
con il protocollo completo, e il risultato «un comune su 109» va riscritto.** Su dieci comuni, i
canali che la Fase 1 non aveva usato hanno trovato un secondo comune con un prodotto in LIS. Non si
può stimare quanti altri ce ne siano fra i 99 restanti, ma il pilota mostra che il numero della Fase
1 era un limite inferiore della nostra ricerca, non dei comuni.
