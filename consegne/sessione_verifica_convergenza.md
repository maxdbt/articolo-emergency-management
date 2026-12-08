# Verifica di convergenza, e i sistemi di allertamento (parametro nuovo)

**Stato al 07/12/2026** (aggiornato: su richiesta dell’utente ho riscritto la riga 2 del piano di lavoro). Il 07/12 il protocollo dei materiali passa alla v0.3.5 sui sistemi di allertamento. Nessun dato raccolto e stato modificato. Nessun dato, nessun file generato e nessuna
consegna di altri è stata modificata. Serve a rispondere a una domanda precisa dell'utente: la
sessione che aveva codificato i materiali nel clone (`Articolo-analisi`, ramo
`analisi-metodologia`) si era fermata il 24/11 con la v0.3.4 **decisa e non applicata**; ora le
analisi sono chiuse. Che cosa coincide, che cosa diverge, che cosa è rimasto fuori.

## Che cosa ho verificato, e come

| verifica | esito |
|---|---|
| i commit del clone sono in `master` | ✅ `d365cd3` (ultimo del clone) è antenato di `master`; fusione `8b8aaf1` del 01/12 |
| il clone ha lavoro non committato | ✅ no: `git status` pulito |
| le 9 decisioni v0.3.4-1…9 sono applicate | ✅ 109 JSON in `pilota/materiali_v034/`, `revisione_di: v0.3.3` |
| le correzioni puntuali chieste il 24/11 | ✅ tutte: Taranto non ha più `ente: Comune di Sondrio`; Roma ha i sottotitoli rivisti; Rieti ha West Nile; Pesaro ha la brochure «persone scomparse» sotto soglia; Verona ha le ordinanze; Perugia ha `disabilita_nominata: si` sull'allegato del Piano calore; `prelievi_revisione` rimosso da Savona, Siena, Siracusa, Sondrio, Taranto |
| lo schema v0.3.4 (`dichiarato` sui `fmt_*`, nuovo `fmt_audiodescrizione`) | ✅ presente e usato nei risultati (colonna «visto o dichiarato») |
| i file generati si riproducono | ✅ `fase2_risultati_v07.py`, `pilota_risultati_v034.py`, `tabella_comuni.py`: nessun diff |
| il cancello di coerenza | ✅ `coerenza.py`: 0 errori, 6 avvisi su 109 |

## Che cosa coincide

- **Le regole sono quelle lasciate dal clone.** Brief v0.3.4 più i chiarimenti v0.3.4.2 del 26/11,
  registrati in `pilota/REGISTRO_brief.md`. Nessuna regola è stata cambiata dopo la fusione senza
  registro.
- **Gli esiti della revisione reggono.** Dalla v0.3.3 alla v0.3.4 cambiano 5 esiti nei JSON
  (Agrigento E3→E1, Andria E2→E1, Benevento E2→E1, Frosinone E2→E1, Vibo Valentia E4→E1); altri 3
  cambiano per le verifiche a vista dell'utente applicate in memoria dallo script (Campobasso E4→E3,
  Novara E4→E1, Pavia E4→E1). Totale dichiarato dal file generato: 8.
- **Il principio che le verifiche umane non toccano i JSON dei revisori** è stato mantenuto:
  `pilota/verifiche_umane_v034.json` + `pilota_risultati_v034.py`.
- **R11 è rispettata** nei due filoni chiusi dopo: i 6 piani non valutabili della Fase 2 (Bolzano,
  Caltanissetta, Chieti, Lecco, Perugia, Potenza) restano fuori dalle medie, non diventano zeri.

## Che cosa diverge

- **I numeri dei materiali sono quelli della v0.3.4, non quelli con cui il clone si era fermato.**
  Non è un disallineamento: è la terza passata che il piano di lavoro prevedeva. Cifre attuali:
  105 E1, 2 E2 (Isernia, Treviso), 1 E3 (Campobasso), 1 E4 (Potenza); 102 comuni con materiali
  propri sopra soglia; 810 artefatti.
- **Due estensioni decise dopo la fusione**, che il clone non conosceva, e che allargano la lettura
  dei materiali senza cambiare il protocollo: la distinzione **propri / altri enti** e la
  segnalazione di **«Io non rischio»** (39 comuni; 8 adattamenti locali). Stanno in
  `tabella_comuni.py`, con due aggiunte verificate a mano (Arezzo, Bari) nel dizionario
  `INR_AGGIUNTI`.
- **La tabella per comune mostra lo stato ATTUALE del piano**, non quello della Fase 1: 9 comuni
  marcati †. Il clone aveva in testa solo la fotografia di ottobre.
- **La doppia codifica cieca dei materiali non esiste**: tagliata dall'utente il 27/11. L'affidabilità
  del paper poggia sulla sola Fase 2 (0,731, Wilson 0,615-0,823). Era il passo 5 del piano del clone.

## Che cosa del lavoro del clone non è entrato nel risultato

Niente è andato perduto; questi quattro pezzi sono stati **deliberatamente lasciati fuori**, e
vanno dichiarati nei limiti del paper.

1. **Doppia codifica cieca sui materiali** (A3): tagliata il 27/11. Si dichiara il codificatore
   singolo, con le tre passate di revisione e le verifiche a vista.
2. **La lista «Da vedere a mano»: 539 voci in 109 comuni**, di cui solo una manciata verificata
   (`verifiche_umane_v034.json`). È il passo A4, assegnato all'utente. In particolare la
   **conferenza di Potenza** non è stata vista: Potenza resta E4, cioè non verificabile, e non
   entra nei conteggi dei materiali.
3. **Il controllo di validità convergente Fase 1 ↔ `pilota/`** (passo C3, e §6 della proposta di
   convergenza del clone): mai fatto. I campi `materiali_*` della Fase 1 non sono stati riallineati
   per decisione dell'utente del 26/11 e servono solo da controllo — ma allora quel controllo non è
   stato svolto.
4. **I campi `tipo_*` della Fase 2**: codificati e non analizzati (decisione del 27/11). Nei limiti:
   non diciamo quali tipi di disabilità i piani considerano.

## Due cose da guardare, prima che finiscano nel paper

Segnalate e **non corrette nei dati**: la prima l’utente ha chiesto di riscriverla, e l’ho fatto
nel solo `PIANO_DI_LAVORO.md` (prosa, non un file generato); la seconda ha chiesto di marcare il
file come storico, e l’ho fatto. **Entrambe chiuse il 05/12. Nessun dato e nessun file generato
è stato toccato.**

1. **`consegne/PIANO_DI_LAVORO.md`, riga del parametro 2 (accessibilità del piano)** dice:
   «rimisurato il 03/12 sul corpus attuale: 94 comuni con testo leggibile, 25 con tutti i file
   taggati, 26 con almeno un file scansione o corrotto». Ricalcolando da `fase2/accessibilita.csv`
   (98 comuni con file, 97 con file PDF) non trovo né 94 né 25 con nessuna delle due definizioni:

   | misura | su tutti i file (98 comuni) | solo PDF, `parziale` conta (97 comuni) |
   |---|---|---|
   | almeno un file leggibile | 97 | 97 |
   | tutti i file leggibili | 72 | **76** |
   | almeno un file non leggibile | **26** | **21** |
   | tutti i file taggati | 24 | **23** |
   | nessun file taggato | 43 | **43** |

   **Risolto il 05/12 su richiesta dell’utente:** la riga 2 del piano di lavoro ora riporta 97 / 76 /
   21 / 23 / 43 con la definizione dichiarata, indica `fase2/accessibilita.csv` come fonte e porta
   una nota che spiega la correzione. Non è stato toccato nessun dato.

   La colonna di destra è la definizione usata da `tabella_comuni.py`, ed è quella che la sintesi
   esecutiva riporta (76 / 23 / 43 / 21): la sintesi è coerente con i dati. La riga del piano di
   lavoro mescola definizioni e due cifre su tre non si riproducono. Va riscritta o cancellata,
   perché è l'unico posto dove quelle cifre compaiono.

2. **`fase2/RISULTATI_accessibilita.md` è del 19/10** e porta ancora in testa «tutte le cifre che
   seguono valgono su 72 comuni, non su 109, e sono da rifare dopo il riscarico». Il riscarico è
   stato fatto, il file no. Il `PIANO_DI_LAVORO.md` però indica questo file come fonte del
   parametro 2. Chi scrive il paper rischia di citare le cifre vecchie, che il file stesso dichiara
   non citabili. Serve una decisione dell'utente: rigenerarlo, o marcarlo come storico come si è
   fatto con `SINTESI_esecutiva.md` e `RUNBOOK.md`. Intanto il piano di lavoro non lo indica più
   come fonte della riga 2.

   **Risolto il 05/12 su richiesta dell’utente:** il file porta ora in testa un riquadro
   **STORICO** che dice di non citarne nessuna cifra, spiega perché (72 comuni su 109, prima del
   riscarico dello Stadio 4) e rimanda alle fonti attuali, parametro per parametro:
   `fase2/accessibilita.csv` per l’accessibilità tecnica, `fase2/RISULTATI_fase2_v07.md` per i tipi
   e i formati prescritti, `SINTESI_esecutiva_completa.md` per il quadro d’insieme. Il testo sotto
   non è stato toccato: resta come diario metodologico, perché è lì che sono nate la regola del
   denominatore massimo 91 e le voci 11-12 e 16-23 di `log/difetti_strumenti.md`.
   Nessun altro file lo indicava come fonte (verificato con una ricerca sul repository).

Minore: in cartella c'è `SINTESI_esecutiva_completa - Copia.docx`, non versionato. Sembra una copia
dell'utente; non l'ho toccata.

## I sistemi di allertamento: un parametro raccolto e mai analizzato (07/12)

L'utente ha notato che dal quadro d'insieme mancano i servizi di allerta. Ha ragione, e non per una
dimenticanza della codifica: il **codebook §2.5 esclude per regola i sistemi di allertamento dai
«materiali»** e li manda nel campo `sistemi_allerta`, dove sono stati raccolti per tutti i 109 comuni.
Poi nessuno script li ha aggregati: in `pilota/RISULTATI_materiali_v034.md` comparivano in **una sola
riga di controllo**. E' la stessa categoria dei campi `tipo_*`: dato buono, analisi mancante.

**Fatto il 07/12:** `scripts/pilota_allerta.py` genera `pilota/RISULTATI_allerta.md` — perimetro con
R11, canali per comune, aggregati con il denominatore accanto, l'elenco dei casi di accessibilita'
dichiarata con l'evidenza alla lettera, e i limiti dello strumento.

### Le cifre (fonte unica: il file generato)

- **218 sistemi in 91 comuni**; 203 in uscita (`ente_cittadino`), 15 bidirezionali.
- Per comune, su 109: **77 hanno almeno un canale testuale** (sms, email, Telegram, app, web), 5 hanno
  **solo voce o sirena** (Ancona, Bergamo, Bolzano, Pordenone, Trento), 8 hanno un sistema in uscita con
  i canali non registrati, 1 ha solo canali in entrata (Treviso), 12 sono uno **zero documentato**,
  6 sono **n.r.** per un limite nostro (Asti, Belluno, Novara, Pavia, Potenza, Rovigo).
- **14 casi di accessibilita' dichiarata in 13 comuni**, elencati e **non contati**.

### Decisioni dell'utente del 07/12: chiuse, e applicate nella v0.3.5

Il protocollo dei materiali passa alla **v0.3.5**, con le righe v0.3.5-1...6 in
`pilota/REGISTRO_brief.md`. **Nessuna ricodifica dei JSON:** le decisioni stanno in
`pilota/allerta_titolarita.json`, rivedibile riga per riga, e lo script le applica in memoria come
per le verifiche umane dei materiali.

| regola | che cosa ha deciso l'utente |
|---|---|
| v0.3.5-1 | i canali vanno nel report, classificati per cio' che chiedono a chi riceve: **un sms lo legge una persona sorda e una persona cieca con uno screen reader** |
| v0.3.5-2 | un servizio vale **se nessuna fonte ne dichiara la chiusura**; i soli-Covid si classificano a parte per il controllo a vista |
| v0.3.5-3 | il **non digitale** conta se e' dedicato all'emergenza: Roma (postazione LIS nei grandi eventi) esce dai canali e resta in elenco |
| v0.3.5-4 | **`canale_di` e `contenuto_di` sono distinti**: il bollettino altrui ripubblicato dal comune e' canale del comune e conta; il rinvio a un portale altrui, IT-alert compreso, no — ma si censisce e si annota |
| v0.3.5-5 | denominatore **109 con gli n.r. a parte** (scelta di Claude su delega: «fai tu») |
| v0.3.5-6 | `canali` vuoto di un sistema **del comune** vale `web`; sui sistemi altrui non si inferisce |
| v0.3.5-7 | lo **scopo** ha quattro valori chiusi: allerta alla popolazione, richiesta di soccorso, assistenza e interpretariato, informazione di servizio |
| v0.3.5-8 | dove l'evidenza non dice a che cosa serva il sistema, lo scopo vale `non determinabile`: non si assegna «allerta» per difetto (R11) |
| v0.3.5-9 | lo scopo si codifica su **tutti** i 218 sistemi, non sui soli 14 casi |
| v0.3.5-10 | uno scopo `non determinabile` si **verifica alla fonte**; dove `robots.txt` ci esclude per nome, si chiede la verifica umana |

**Verifica dell'attualita':** controllati tutti i 218 sistemi, **nessuna fonte dichiara chiuso un
servizio**. L'unica occorrenza di «cessato» e' «CESSATO ALLARME» nel piano di Ancona, cioe' il
segnale di fine emergenza: falso positivo.

### Le cifre dopo la v0.3.5 (fonte unica: il file generato)

- **150 dei 203 sistemi in uscita sono canale del comune**; gli altri sono rinvii a portali di altri
  enti, censiti e non accreditati. **19 `web` inferiti.**
- Per comune, su 109: **80 hanno un canale testuale proprio**; 7 solo vocale o acustico (Bolzano,
  Oristano, Pesaro, Pordenone, Reggio di Calabria, Trento, Verona); 3 solo rinvii ad altri enti
  (Avellino, Terni, Verbania); 1 solo canali in entrata (Treviso); 12 zero documentato; **6 n.r.**
- **14 casi di accessibilita' dichiarata in 13 comuni**, con scopo, `canale_di` e le marche.
- **Lo scopo dei 218 sistemi (v0.3.5-9 e v0.3.5-10, §6 del file generato):** 184 avvisano la
  popolazione, 12 servono a chiedere soccorso, 13 comunicano misure sulla qualita' dell'aria, 2
  sono assistenza e interpretariato, 7 `non determinabile` in attesa del controllo a mano. **L'accessibilita' dichiarata sta in 4 dei 178 e in 8
  dei 12**: e' arrivata al centralino della Polizia Locale, non al sistema di allerta.

### Che cosa resta aperto su questo parametro

1. **Il controllo a vista dell'utente sui 3 servizi solo-Covid** (Livorno, Palermo, Vercelli): il
   verdetto va registrato come per le verifiche umane dei materiali.
2. **I 7 `non determinabile` che restano aspettano il controllo a mano dell'utente**, elenco in
   `pilota/VERIFICA_scopo_restanti.md`. L'08/12 l'utente ha rifiutato le due strade che gli avevo
   proposto — il valore piu' probabile, oppure «non lo sappiamo» — con l'argomento giusto:
   «entrambe le scelte sono sbagliate perche' portano a dare un dato inesatto. Vanno verificate»
   (regola v0.3.5-10). Dei 17 iniziali **10 sono risolti** andando a guardare la fonte: 7 canali
   Telegram dall'anteprima pubblica (Cagliari, Carbonia e Ferrara portano allerte; Brescia,
   Frosinone, Mantova e Vicenza no), la guida del fornitore per Benevento, la pagina comunale per
   Bergamo, l'archivio delle notifiche push per Enna. I 7 restanti — 5 canali WhatsApp piu' le
   pagine di Alessandria e Cremona — sono **vietati a noi** per esclusione nominale di
   `ClaudeBot`: li puo' guardare solo una persona. Le cifre: **184** allerte alla popolazione
   (erano 178) e **13** informazioni di servizio (erano 9).
3. **Lo schema di `sistemi_allerta` resta povero:** `canale_di`, `contenuto_di`, la data e «e'
   ancora attivo» vivono fuori dai JSON. Portarli nello schema, con il validatore aggiornato, e' il
   passo successivo.

### Storico delle decisioni del 05-07/12 su questo parametro

- **07/12: i canali sono importanti e vanno nel report.** Non si riducono a un dettaglio tecnico: un
  canale testuale e' leggibile da una persona sorda **e** da una persona cieca con un lettore di
  schermo. La classificazione testuale / vocale / acustico nasce da qui.
- **I criteri li decide l'utente**, e non sono ancora decisi. Lo script quindi **non** applica:
  1. nessun **criterio di attualita'** (ci sono servizi Covid e attestazioni del solo fornitore,
     circa 2020, con l'attualita' non accertata);
  2. nessuna **esclusione del non digitale** (la postazione LIS di Roma, 2016, eventi singoli);
  3. non porta a `web` i 27 sistemi con `canali` vuoto (proposta v0.3.4.1, mai decisa).
  Quando saranno fissati, sono **cambi di regola** del protocollo dei materiali: versione alzata e
  riga nel registro, come vuole la quinta regola. Solo allora §4 potra' diventare un conteggio.

### Difetti trovati per strada, segnalati e non corretti

1. **`sistemi_allerta` non ha nessun campo per la data, per «e' ancora attivo» o per il Covid.** Gli
   artefatti hanno `emergenza_sanitaria` (da cui le colonne «senza Covid»); i sistemi no. L'epoca vive
   solo come prosa in `evidenza`: nessuno script la puo' aggregare. E' la ragione per cui i casi sono
   un elenco.
2. **`scripts/pilota_valida_v034.py` non controlla i valori di `canali`** (controlla i nomi dei campi e
   l'enumerazione di `direzione`). Passano senza difetto due valori fuori enumerazione, che la v0.3.4
   voleva vietare: `postazione con interprete LIS` (Roma) e `whatsapp` (Rimini).
3. **Un'etichetta di canale e' un artefatto dell'enumerazione:** il servizio Covid di Livorno e'
   registrato `sms` perche' «videochiamata» non era previsto. Lo annota il codificatore stesso.
4. **`attenzione_sensoriale` misura cio' che il comune DICHIARA**, non l'usabilita' di fatto. Un `no`
   non vuol dire «servizio inaccessibile». Sui 218 sistemi: 11 `si`, 84 `no`, 123 `non_accertato`.

5. ~~**`materiali/` non e' l'archivio delle prove dei materiali, e nessun indice dice che cosa
   contenga.**~~ **SBAGLIATO. Corretto l'08/12.** Lo avevo scritto il 07/12 misurando `materiali/`
   con il metro sbagliato, e la conclusione — «se un URL muore, la nostra prova e' la citazione nel
   JSON» — era falsa. I fatti:
   - **`materiali/` e' l'archivio della FASE 1**, non della domanda 3: lo riempie lo script dello
     Stadio 4, che legge `raccolta/*.json` (`piano_file_elenco`, `materiali_elenco`), e gli
     artefatti del pilota non sono mai stati nel suo input. Le **175 voci** di `materiali_elenco`
     stanno in 56 comuni, e sotto `materiali/` ci sono **56 cartelle e 231 file**: e' completo per
     cio' che gli compete.
   - **La domanda 3 ha il suo registro di acquisizione, ed e' versionato:**
     `pilota/archivio/<Comune>/_index.csv`, **12.604 righe di prelievo in tutti i 109 comuni**, con
     URL, URL finale, esito, byte e sha256, e con i `robots_blocco` messi a verbale — esattamente
     la stessa logica di `snapshot/_stato.csv`. La prova di che cosa e' stato acquisito e quando
     **c'e'**.
   - Dei 1093 artefatti: **627 hanno una copia locale con hash** nell'indice, 427 non sono mai
     stati prelevati, 39 risultano bloccati o falliti (11 `robots_blocco`, 11
     `robots_non_verificabile`, 5 HTTP 404, 4 HTTP 403, 2 troppo grandi, 1 URLError).
   - **I 10 comuni post-decreto che l'utente non trovava** in `materiali/` non hanno nessuna voce
     in `materiali_elenco` di Fase 1: la cartella manca perche' non c'era niente da scaricare, non
     perche' un prelievo sia stato saltato. L'eccezione e' **Cagliari**, che ha 1 voce e nessuna
     cartella. Che la Fase 1 dicesse «nessun materiale» dove il pilota v0.3.4 ha poi trovato
     artefatti (Frosinone 3, Vicenza 16, Foggia 10) **non e' un difetto di acquisizione**: e' la
     divergenza fra i due strumenti, cioe' il passo C3 di validita' convergente, ancora in pausa.
   - **Anche i materiali di Fase 1 hanno il loro indice versionato**, e l'avevo negato:
     `piani/_manifest.csv` ha **162 righe con `genere = materiale`** in 56 comuni, con file, URL,
     byte e sha256. Le 175 voci meno le 162 acquisite sono i percorsi che `robots.txt` vieta.
   - **I 3 comuni con voci di Fase 1 e nessuna cartella sono spiegati, non dimenticati:**
     Alessandria ha 29 righe nel suo indice e sono **29 `robots_blocco`** (l'intero sito e'
     escluso, regola `/`); Macerata ne ha 40 su 45; l'unica voce di Cagliari e' un **video
     YouTube**, che il protocollo non scarica. Nessuno dei tre e' un prelievo salto.
   - Resta da guardare, ed e' piccolo: **3 cartelle senza voci** in `materiali_elenco` (Caserta,
     Novara, Pavia).
   - **Che cosa mi ha fatto sbagliare:** ho contato le cartelle di `materiali/` contro gli
     artefatti del pilota senza prima leggere che cosa lo script dello Stadio 4 prende in input, e
     senza cercare se il pilota avesse un registro proprio. Lo aveva.

6. **Quattro `url` di artefatto non sono URL** (trovati l'08/12 preparando l'acquisizione): il
   campo contiene due indirizzi uniti da « ; » (Ancona: una `pagina_web` e due `opuscolo`) oppure
   un indirizzo seguito da prosa fra parentesi (Bergamo: la pagina delle notizie piu' il titolo
   della notizia). Nessuno script li puo' prelevare, e `pilota_valida_v034.py` non li segnala,
   perche' non controlla la forma degli URL. Segnalati e non corretti: toccare i JSON dei
   codificatori e' una ri-codifica, e la decide l'utente.

### Il reperto, in una frase

Un solo capoluogo su 109 — **Livorno**, con *Informa Livorno* — dichiara un canale di allertamento **in
uscita** accessibile alle persone sorde (fax o SMS al posto della chiamata). Gli altri casi sono canali
**in entrata**, per chiedere soccorso alla Polizia Locale, con solidita' e attualita' molto disuguali.
Il canale testuale c'e' di fatto in 77 comuni: quello che manca non e' il canale, e' la progettazione e
la dichiarazione. Per le persone cieche non c'e' nulla di dedicato, e nei materiali braille e audio
sono a zero in tutti i 109.

## Dove riprendere

Lo stato di partenza per la scrittura resta `SINTESI_esecutiva_completa.md` (sezione D di
`PIANO_DI_LAVORO.md`). Da questa verifica non emerge nessun motivo per rifare un'analisi.
