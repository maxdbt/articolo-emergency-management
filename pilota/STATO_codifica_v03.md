# Stato della codifica v0.3 — aggiornato al 17/11/2026

**Codificati: 72 su 109** in `pilota/materiali_v03/`, da Agrigento a Piacenza in ordine alfabetico
dei dossier. **Prossimo: Pisa**, poi i successivi in ordine alfabetico dei dossier.

Esiti finora: E1 54 · E2 8 · E3 4 · E4 6.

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
