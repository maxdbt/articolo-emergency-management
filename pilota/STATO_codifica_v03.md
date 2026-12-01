# Stato della codifica v0.3 — aggiornato al 01/12/2026

## PER RIPARTIRE (01/12/2026): la revisione v0.3.4 è COMPLETA, 109 su 109

- **Dati:** `pilota/materiali_v034/`, 109 JSON, schema a 0 difetti (`scripts/pilota_valida_v034.py`).
- **Risultati:** `pilota/RISULTATI_materiali_v034.md`, GENERATO da `scripts/pilota_risultati_v034.py`.
  Include le verifiche a vista dell'utente (`pilota/verifiche_umane_v034.json`), che prevalgono sulla
  codifica dei revisori senza toccarne i JSON.
- **Regole:** brief v0.3.4 più i chiarimenti v0.3.4.2 del 26/11 (formati di altri enti; ordinanze
  antincendio stagionali), registrati in `REGISTRO_brief.md`.
- **Decisioni dell'utente del 27/11:** niente doppia codifica cieca dei materiali (si dichiara il
  codificatore singolo); per il resto vedi `consegne/PIANO_DI_LAVORO.md` nella cartella condivisa.
- **Errori noti e non corretti:** a Parma e Pisa i conteggi scritti in `motivazione_esito` sono
  sbagliati di uno; i risultati contano dagli artefatti, quindi non ne risentono.
- **Prossimo passo:** la fusione nel ramo `master` (passo C del piano), poi la Fase 2 nella cartella
  condivisa.

---

## (storico) PER RIPARTIRE (sessione sospesa il 24/11/2026 sera: restano circa 5 euro di budget API)

**Dove siamo.**
- La revisione v0.3.3 è completa: 109 su 109 in `pilota/materiali_v033/`, tutto committato.
- L'utente ha deciso gli 8 dubbi: v0.3.4-1…9 in `REGISTRO_brief.md`, commit `a63b7cc`.
- La v0.3.4 **non è ancora applicata** a nessun comune.

**Prossimi passi, in ordine** (l'utente aveva chiesto conferma prima di spendere):
1. Aggiungere a `pilota/BRIEF_v0.3.md` una sezione «Modifiche v0.3.4», prima dello schema di output,
   che traduca le righe v0.3.4-1…9 del registro. Lo schema cambia così:
   - valore `dichiarato` per tutti i campi `fmt_*`;
   - nuovo campo `fmt_audiodescrizione`.
2. Scrivere `pilota/BRIEF_revisione_v034.md`, adattando `BRIEF_revisione_v033.md`:
   - input da `materiali_v033/`, output in `pilota/materiali_v034/`, con `revisione_di: v0.3.3`;
   - **riaprire** gli audiovisivi con `comunicazione_di_crisi` o `emergenza_sanitaria` true e
     tenerli solo se danno informazioni utili ad agire (-1, -2);
   - cercare nel dossier **tutti** i link del comune ad altri enti (-3) e le **ordinanze** con
     prescrizioni ai cittadini (-7);
   - Pesaro: la brochure sulle persone scomparse esce. Rieti: West Nile entra. Verona: le ordinanze
     entrano;
   - correggere gli errori segnalati: Taranto `ente: Comune di Sondrio`; Roma
     `sottotitoli_traccia: non_accertato`; Rieti `delega`; il campo `prelievi_revisione` in
     Savona, Siena, Siracusa, Sondrio e Taranto, da togliere;
   - Perugia: rileggere il piano calore per `fragilita` contro `si`;
   - vietare i campi fuori schema.
3. **Chiedere conferma all'utente**, poi lanciare i revisori Opus, 5 comuni per agente, al massimo 3
   in parallelo.
   - Costo misurato il 24/11: 120-235.000 token per lotto da 5.
   - Sui 109 servono circa 3,3 milioni di token, cioè **più di un giorno di budget** (30 euro al
     giorno, azzerato a mezzanotte, ora di Roma).
   - Verificare il JSON e fare un commit **a ogni lotto**, con il perché nel messaggio. Insieme ai
     JSON vanno committati anche i `pilota/archivio/<Comune>/_index.csv` toccati dai prelievi.
4. Ricalcolare i risultati: esiti, formati per autore, con e senza Covid, con e senza `dichiarato`.
   Aggiornare questo file **subito**: dal 21 al 24/11 non era stato aggiornato.
5. Poi:
   - verifica umana (lista «Da vedere a mano»; per prima la conferenza di Potenza: se esiste,
     Potenza passa da E4 a E1);
   - doppia codifica cieca su circa 20 comuni;
   - convergenza con le altre sessioni (`consegne/` nella cartella condivisa, §6 di
     `sessione_analisi_clone.md`).

**Prompt usato per ogni revisore il 24/11, modello opus** (sostituire il brief con quello v0.3.4 e
la cartella di uscita):
«Leggi ed esegui alla lettera `C:\Users\07500932\Articolo-analisi\pilota\BRIEF_revisione_v033.md`
(sei il revisore descritto lì). Cartella di lavoro: `C:\Users\07500932\Articolo-analisi` (NON la
cartella "Articolo Inclusive Emergency Plans", che non va toccata). I tuoi comuni, in quest'ordine:
A, B, C, D, E. […] Scrivi `pilota/materiali_v033/<Comune>.json` appena finito ciascun comune, e
verificane la validità JSON prima di passare al successivo. Non aggiungere campi che lo schema del
brief non prevede. Niente commit. Tutti gli script Python vanno eseguiti con `python -I`.»

## Revisione alla v0.3.3: COMPLETA, 109 su 109 (21-24/11)

Brief `pilota/BRIEF_revisione_v033.md`, revisori Opus da 5 comuni, uscita in
`pilota/materiali_v033/`, un commit per lotto. Commit di chiusura `0131bbd`.

- **Cronologia:**
  - 21-23/11: 67 comuni rivisti, da Agrigento a Parma;
  - 22/11: il budget si è esaurito a metà giornata (`73a5e0d`);
  - 23/11: i file da Lodi a Parma sono stati scritti ma non committati, perché la sessione si è
    interrotta; sono entrati il 24/11 (`98f36c3`);
  - 24/11: 42 comuni, da Pavia a Viterbo, in 9 lotti.
- **Questo file non era stato aggiornato dal 21/11 al 24/11:** in quei giorni il registro della
  revisione sono stati solo i messaggi di commit.
- **Errore del brief di revisione:** il brief riassumeva male la v0.3.3-1. È stato corretto e i
  sette comuni rivisti con il testo errato sono stati ricontrollati (`2c151b3`, vedi `REGISTRO_brief.md`).

### Risultati (calcolati dai JSON il 24/11)
- **Esiti:** E1 98 · E2 5 · E3 1 · E4 5 (prima: 88 / 8 / 4 / 9).
- **12 esiti cambiati**, tutti verso l'alto:
  - E4 → E1: Belluno, Chieti, Macerata;
  - E2 → E1: Bergamo, Caltanissetta, Enna, Foggia, Imperia;
  - E3 → E1: Lodi, Nuoro;
  - E3 → E2: Isernia;
  - E4 → E2: Treviso.
- **Artefatti sopra soglia: 506**, di cui:
  - del comune: 300;
  - di altri enti: 178;
  - in coproduzione con un ente: 10;
  - intercomunali: 8;
  - di associazioni: 5;
  - in coproduzione con un'associazione: 5.
- **LIS prodotta dal comune, da una coproduzione o da una delega: 13 comuni.**
  - Ancona, Bologna, L'Aquila, Latina, Oristano e Padova hanno LIS **solo in materiali Covid**.
  - Senza Covid restano 7 comuni: Ascoli Piceno, Cagliari, Genova, Lecco, Ragusa, Trento,
    Viterbo.
- **LIS solo da altri enti** proposti dal comune: Lucca, Massa, Reggio nell'Emilia, Terni.
- **CAA:** solo da altri enti, a Avellino, Piacenza, Pisa e Verona.
- **Easy-to-read:** nessun comune.
- **Braille o audio:** Genova (prodotto dal comune); Reggio nell'Emilia (audiodescrizione di un
  altro ente, valore discutibile).
- **E1 che poggiano solo su audiovisivi di crisi o Covid:** Belluno, Latina, Rovigo, Udine, Varese,
  Vercelli.
  - È qui che le decisioni sui dubbi 1-2 spostano gli esiti.

### Decisioni dell'utente del 24/11: v0.3.4

Gli 8 dubbi elencati sotto sono stati decisi dall'utente il 24/11. Le decisioni sono nel registro come v0.3.4-1 … v0.3.4-9.

- **Cambi di regola (impongono una ricodifica):**
  - comunicazione di crisi decisa per contenuto: deve dare informazioni utili ad agire (-1);
  - lo stesso criterio vale per il Covid (-2);
  - ogni link del comune a un altro ente conta (-3);
  - valore `dichiarato` e campo `fmt_audiodescrizione` (-5);
  - perimetro: dentro le ordinanze ai cittadini e le arbovirosi, fuori le persone scomparse e l'Ucraina (-7).
- **Chiarimenti additivi:** aria (-4), coproduzione per attribuzione (-6), documenti tecnici per destinatario (-8), `emergenza_sanitaria` per le sole epidemie umane (-9).
- **Da fare:**
  - aggiungere al brief una sezione v0.3.4;
  - ripassare i comuni toccati: per la -3 e la -7, ordinanze da cercare nei dossier, potenzialmente tutti i 109;
  - correggere gli errori segnalati.

### Dubbi da decidere con l'utente, in ordine di peso (DECISI il 24/11, vedi sopra)
1. **Che cosa è un videomessaggio di crisi (v0.3.3-1).** I revisori hanno deciso caso per caso
   chi parla, a chi si rivolge e in quale formato:
   - notiziari video del comune con un servizio sulla crisi: Trento e Rovigo, contati;
   - punti stampa di dirigenti: Siena, contati;
   - interviste montate dal comune: Pisa, contate; servizi di emittenti locali: Potenza, non contati;
   - dichiarazione dell'assessore sull'incendio dell'Hotel Maxim (Verona), contata, mentre i
     sopralluoghi dell'assessore all'incendio Veritas (Venezia) non lo sono;
   - un videomessaggio di soli ringraziamenti (Siena) e uno ai volontari (Rieti), contati;
   - un video ripreso durante l'evacuazione del Bomba day (Vicenza), trattato come cronaca.
2. **Video Covid che annunciano solo un servizio** (Udine, Varese, Vercelli, Taranto):
   - la regola del 21/11 li tiene sopra soglia;
   - il confine «emergenza in corso» non è definito: per Ravenna 12/6 contro 2/8.
3. **Fin dove arriva un link a una raccolta di altro ente (v0.3.3-7):**
   - la home di un portale di allerta regionale: Rimini, Savona, Piacenza;
   - un elenco di home page di una ventina di enti: Pescara;
   - una sola sezione di *Io non rischio* o tutta la campagna: Trapani, Verbania;
   - IT-alert linkato per un questionario: Terni, che così guadagna la LIS.
4. **Inquinamento dell'aria:** consigli durante gli episodi, oppure anche regole per ridurre le
   emissioni (Pordenone dentro, Pistoia e Vicenza fuori, bot PM10 di Venezia dentro).
5. **Formati dichiarati dall'autore e non visti** (Reggio nell'Emilia): manca un valore nello
   schema; l'audiodescrizione non ha un campo proprio.
6. **Coproduzione senza firma visibile:** Ravenna (punto stampa congiunto), Siracusa (piano di
   emergenza esterna), Venezia e Pordenone (opuscoli sul caldo con le ASL), Viterbo (Agraria).
7. **Perimetro:**
   - casi esclusi: West Nile (Rieti), peste suina come `emergenza_sanitaria` (Pistoia),
     emergenza Ucraina (Ravenna);
   - casi messi sopra soglia: persone scomparse con danno cognitivo (Pesaro);
   - ordinanze con prescrizioni ai cittadini, oggi trattate come atti: Ragusa, Verona.
8. **Registro tecnico contro proposta attiva:** il documento tecnico del Dipartimento sul nucleare
   proposto dal comune insieme alla sintesi (Pesaro).

### Errori della prima codifica, segnalati e non ancora corretti
- **Taranto:** due artefatti con `ente: Comune di Sondrio`, un trascinamento fra due comuni dello
  stesso lotto. Il controllo trasversale su tutti i 218 JSON non ne trova altri.
- **Valori fuori schema:**
  - Roma: `sottotitoli_traccia: non_accertato`;
  - Rieti: `delega: non_accertato` su un artefatto del comune;
  - Savona, Siena, Siracusa, Sondrio, Taranto: campo `prelievi_revisione` aggiunto dal revisore.
- **Perugia:** `fragilita` si basa sulla sola citazione della prima codifica; il PDF del piano
  calore va riletto.
- **Artefatti forse mancanti:**
  - Sassari: brochure note da resoconto;
  - Viterbo: manuale UNIVERGAS di 2 pagine;
  - Vicenza: video sulla pagina COapp.

### Da vedere a mano (aggiunte della revisione)
- Video:
  - Potenza: conferenza stampa sulla crisi idrica, nota dal titolo; se esiste, Potenza passa da
    E4 a E1;
  - Terni: video LIS su IT-alert;
  - Trento: notiziario del 1/7/2022;
  - Venezia: sopralluoghi Veritas;
  - Rovigo: «COMUNichiamo» del 31/07/2026.
- Canali YouTube di *Io non rischio* (Verbania) e del comune di Torino (dirette di crisi).

*La sezione che segue è lo stato al 21/11, prima della revisione: la si conserva come storia.*

---

**Prima passata COMPLETA: 109 su 109** in `pilota/materiali_v03/`. 72 comuni (Agrigento-Perugia
più Pesaro e Piacenza) con il brief v0.3, 37 (Pescara rifatto escluso; da Pisa a Viterbo) con la
v0.3.2. Esiti grezzi, non ancora omogenei: E1 88 · E2 8 · E3 4 · E4 9 (v0.3: 54/8/4/6; v0.3.2:
34/0/0/3). LIS sopra soglia (grezzo): Ascoli Piceno, Cagliari, Genova, Latina, Padova, Ragusa,
Trento, Viterbo. Easy-to-read: nessuno. CAA: Pisa, Verona (entrambe da materiali di altri enti).
Attenzione sensoriale dichiarata: Livorno, Monza, Pescara, Prato, Roma, Treviso, Trieste, Viterbo
(quasi tutti canali bidirezionali).

**Prossimi passi:** (1) decidere i dubbi sulla v0.3.2 elencati sotto; (2) rivedere i 72 comuni v0.3
secondo la v0.3.2; (3) verifica umana dei comuni chiusi da limiti nostri (Roma, Torino, Potenza,
Treviso, Siena, Vercelli, Vibo Valentia, Varese) e dei video LIS (Ragusa, Viterbo, Roma «Punto
LIS»); (4) doppia codifica cieca su ~20 comuni; (5) ricongiungimento con le altre sessioni.

## Dubbi aperti sulla v0.3.2 (emersi nei lotti 19-21/11)
- Covid: video che annunciano solo un servizio (Udine, Varese, Vercelli) danno E1 anche a siti
  chiusi da robots.txt. Il flag `emergenza_sanitaria` permette l'analisi con e senza Covid.
- Dirette del sindaco in emergenze non sanitarie: Ravenna sopra, Siena sotto, Pisa non registrate.
- Treviso E4 con un artefatto sotto soglia (la tabella vuole E4 solo senza artefatti).
- Link generico a una galleria di altro ente contenente LIS (Reggio nell'Emilia).
- Portali di fornitori adottati dal comune (InfoALERT365: Taranto, Lecce).
- Coproduzione con un ente (Terni, Prefettura+Comune): manca il valore nello schema.
- Perimetro: ordigni bellici (Vicenza, Viterbo), inquinamento atmosferico, animali (Siena), peste
  suina (Pistoia).
- Orientamento quando `disabilita_nominata` = `fragilita`.
- Prato: spot *Io non rischio* sul canale del comune messi sotto soglia (contro v0.3.2-1).

## Ritmo e costi
- Un lotto da 3 comuni costa 175.000-300.000 token (60-100.000 a comune), più di quanto stimato
  dalla prova v0.2.
- Il 15/11 il budget di 30 € si è esaurito dopo 19 comuni; tre lotti sono caduti con HTTP 402
  perdendo solo il comune in corso. Il 16/11: 18 comuni (12 + 6), su decisione dell'utente.
- Il 17/11: 15 comuni. Un lotto è caduto con HTTP 403 dal proxy («profilo non abilitato al
  modello»), poi rientrato: Pescara rifatto con Opus. **Tutti i 72 sono codificati da Opus**; se si
  passasse a un altro modello va dichiarato.

## Prompt per gli agenti (dal 16/11)
Brief v0.3 con chiarimenti v0.3.1, 3 comuni per agente, al massimo 20 prelievi per comune,
`--max-testo` ≤ 3000, JSON scritto appena finito ciascun comune, **niente estrazione del testo dei
PDF con pypdf o simili** (un agente l'aveva fatto il 15/11 a Ferrara/Fermo/Enna: le codifiche non
sarebbero omogenee), script temporanei solo in `pilota/_tmp_<Comune>/`.

## Disomogeneità fra codificatori, da sciogliere con una regola prima dell'analisi
1. **Video Covid con LIS dichiarata**: Latina li ha sopra soglia (E1, altrimenti E3), L'Aquila
   sotto soglia; a **Padova** sono l'unica LIS (2 video del 2020). La regola sul Covid decide se tre
   comuni hanno un formato accessibile. Stesso tipo di serie («il punto del Sindaco», 27 video con interprete).
2. **API interne dei siti** (REST, `++api++`): La Spezia l'ha interrogata via `pilota_preleva`
   e così ha trovato l'opuscolo; a Campobasso un altro agente si è astenuto. Se la si ammette,
   Campobasso (E4) va rifatto.
3. **pypdf sui PDF archiviati**: usato solo per Enna, Fermo, Ferrara.
4. **Tetto di 100 richieste del raccoglitore**: Lodi è codificato E3 benché il raccoglitore abbia
   esaurito il tetto su avvisi e notizie. Il tetto è un limite nostro (R11): E3 o E4?
   Stesso problema a **Nuoro** (E3, ma la pagina di protezione civile del vecchio portale è bloccata
   da robots.txt).
5. **Canali in entrata per persone sorde** (Telegram SOS, WhatsApp per videochiamate): a Monza
   codificati come `attenzione_sensoriale: si` del sistema di allerta, a Lecco come materiale sotto
   soglia, a Pescara solo come dubbio. Portano richieste di soccorso, non avvisi: forse serve un
   campo a parte.
6. **«Persone non autosufficienti»** come disabilità nominata: sì a Ferrara, no a Oristano.
7. **Sito del Gruppo comunale volontari**: comune a Padova, associazione a Modena.

## Dubbi ricorrenti (si aggiungono ai 5 della consegna)
- **Materiale noto da una testata**, non da un comunicato del comune (Carbonia, Cremona, Forlì,
  Gorizia): decide fra E1 ed E4 a Gorizia.
- **Opuscoli sul caldo** dei servizi sociali o ministeriali (Cremona, Enna, Forlì, Gorizia, Imperia).
- **Modello Municipium «Sei preparato?»** con testi DPC (Caltanissetta, Forlì, Imperia): trattato
  sempre come altro ente.
- **Portali di fornitori** (LibraRisk a Como, infoalert365 a Lecce) con contenuti generici.
- **Norme di comportamento dentro il piano** senza allegato distinto (Enna, Lecco).
- **Pagina dei soli colori di allerta**: E2 o E3.
- **Valori mancanti nello schema**: `n/a` per i sottotitoli dei PDF; autore intercomunale o
  coproduzione con ente; canale fax.
- **PDF che si apre ma non ha testo**: conta come «visto»? (Cosenza)
- **Notizie divulgative non legate a un evento** (Parma, Oristano, Padova): messe sopra soglia.
- **Testi DPC ripubblicati come pagine proprie** del comune (Napoli, Palermo, Pescara).
- **«Documenti e dati» del modello AGID** come Amministrazione trasparente? (Mantova, Perugia, Oristano)
- **Modello Municipium**: anche Mantova, Messina, Monza, Piacenza (spesso non personalizzato: maremoto, vulcani).

## Da vedere a mano
- Video LIS: Lucca (3 video «in LIS con sottotitoli» linkati dalle pagine di rischio, autore non accertato), Latina (27 Covid), L'Aquila (27 Covid), Lecco («VideoLIS - Emergenza Sordi»,
  servizio Telegram della Polizia Locale), oltre ad Ascoli Piceno già segnalato.
- Video LIS Covid di Padova (2 video, 2020).
- Cosenza: la «Guida Protezione Civile» senza testo, linkata anche come «Relazione».
- Perugia: il fac-simile «Piano emergenza famiglia», PDF solo immagine, unico artefatto sopra soglia.
- Milano: E1 solo su due pagine bloccate (403) contate per etichetta.
- Livorno: canale YouTube «Protezione Civile Comune di Livorno» non letto dal dossier; fax/SMS
  dichiarati «per i cittadini non udenti» (prima attenzione sensoriale dichiarata).
