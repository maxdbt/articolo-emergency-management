# Stato della codifica v0.3 — aggiornato al 24/11/2026

## Revisione alla v0.3.3 (dal 21/11), in corso

Brief `pilota/BRIEF_revisione_v033.md`, revisori Opus da 5 comuni, uscita in
`pilota/materiali_v033/`, un commit per lotto.

- **21-23/11: 67 comuni rivisti**, da Agrigento a Parma in ordine alfabetico. Il 22/11 il budget
  si è esaurito a metà giornata (commit `73a5e0d`). Il 23/11 i file da Lodi a Parma sono stati scritti
  ma non committati, perché la sessione si è interrotta: sono entrati il 24/11 (`98f36c3`).
- **Il 24/11** sono partiti 3 lotti da Pavia a Rieti, 15 comuni. Restano **da Rimini a Viterbo, 27 comuni**.
- **Questo file non era stato aggiornato dal 21/11:** il registro della revisione sono stati
  solo i messaggi di commit.
- **Esiti cambiati nei primi 67**, quasi tutti verso l'alto per le regole che ammettono i
  materiali di altri enti proposti dal comune (v0.3.2-1, v0.3.3-7), il Covid e la delega:
  - E4 → E1: Belluno, Chieti, Macerata;
  - E2 → E1: Bergamo, Caltanissetta, Enna, Foggia, Imperia;
  - E3 → E1: Lodi, Nuoro;
  - E3 → E2: Isernia.
- **Errore del brief di revisione:** il brief riassumeva male la v0.3.3-1. È stato corretto e i
  sette comuni rivisti con il testo errato sono stati ricontrollati (`2c151b3`, vedi `REGISTRO_brief.md`).

### Dubbi aperti dalla revisione (lotto Ragusa-Rieti, 24/11)
- **Quando un'emergenza è «in corso».** A Ravenna il videomessaggio del 12/6/2023 è stato messo
  sopra soglia, quello del 2/8 sugli indennizzi sotto: il confine l'ha tracciato il revisore.
- **Messaggio ai volontari** più che alla popolazione: a Rieti è stato messo sopra soglia.
- **Punto stampa congiunto** con Prefetto, Dipartimento e Regione (Ravenna 2019): registrato con
  autore comune, ma potrebbe valere `coproduzione_ente`.
- **Formati dichiarati dall'autore e non visti** (Reggio nell'Emilia, collana LIS regionale):
  - lo schema non ha un valore per questo caso;
  - l'audiodescrizione è finita in `fmt_braille_audio`.
- **West Nile** come epidemia animale: Rieti, escluso. **Animali domestici:** a Ragusa
  un'ordinanza sul caldo è stata trattata come atto, non come materiale.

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
