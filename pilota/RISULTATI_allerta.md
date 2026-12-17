# Sistemi di allertamento: canali, titolarita' e accessibilita' dichiarata

**GENERATO** da `scripts/pilota_allerta.py`: non si modifica a mano. Le decisioni dell'utente stanno in `pilota/allerta_titolarita.json`, rivedibile riga per riga; i JSON dei codificatori non sono toccati.

Protocollo materiali **v0.3.5** (decisioni del 07/12/2026, registro in `pilota/REGISTRO_brief.md`). Fonte: il campo `sistemi_allerta` dei 109 JSON in `pilota/materiali_v034/`.

**Le due informazioni che questo file tiene distinte.** `canale_di` dice **attraverso che cosa** l'allerta raggiunge il cittadino; `contenuto_di` dice **chi la scrive**. Un bollettino regionale ripubblicato su una pagina del comune e' canale del comune con contenuto di altro ente, e conta: quello che importa e' che l'allerta arrivi. Un rinvio al portale di un altro ente, IT-alert compreso, **non e' canale del comune**: si censisce e si annota, senza accreditarlo.

## 1. Il perimetro, prima di ogni cifra

| | n |
|---|---|
| Comuni capoluogo | 109 |
| Comuni con almeno un sistema registrato | **91** |
| Sistemi registrati | **218** |
| di cui in uscita (`ente_cittadino`) | 203 |
| di cui in entrata o bidirezionali | 15 |
| Sistemi in uscita che sono **canale del comune** | 149 |
| Sistemi in uscita che sono **rinvii a canali di altri enti** | 54 |
| di cui con contenuto scritto da un altro ente | 71 |

**I 18 comuni senza sistemi registrati non sono tutti uno zero** (R11): l'assenza vale come dato sul comune solo dove la ricerca del canale risulta conclusa.

- **ricerca conclusa, nessun sistema trovato — 12 comuni:** Aosta, Caserta, Catania, Chieti, Cosenza, Isernia, Latina, Perugia, Rieti, Trani, Trapani, Udine.
- **limite nostro, non un dato sul comune — 6 comuni:** Asti (bloccato), Belluno (parziale), Novara (bloccato), Pavia (bloccato), Potenza (non_accertato), Rovigo (non accertato). Valgono «non rilevabile» e non entrano negli zeri.

`web` **inferito** su 17 sistemi del comune che avevano `canali` vuoto (regola v0.3.5-1): sono avvisi pubblicati su una pagina. Sui sistemi di altri enti non si inferisce nulla.

## 2. I canali propri dell'allertamento in uscita, per comune

I canali sono l'unione dei sistemi **in uscita** che sono **canale del comune**. I rinvii ai portali di altri enti stanno nella colonna a parte, censiti e non accreditati. I canali in entrata (SOS verso la Polizia Locale) stanno in §4.

Legenda. **testuale** = sms, email, Telegram, app, web, WhatsApp: si legge, quindi lo usa una persona sorda, e lo usa una persona cieca con un lettore di schermo o la sintesi vocale del telefono. **vocale** = chiamata: lo usa chi non vede, non chi non sente. **acustico** = sirena. `(web)` = inferito. «—» su un comune senza sistemi vuol dire zero documentato, «n.r.» un limite nostro.

| comune | canali propri | testuale | vocale | acustico | rinvii ad altri enti | contenuto di altri enti |
|---|---|---|---|---|---|---|
| Agrigento | (web) | sì | — | — | — | — |
| Alessandria | app | sì | — | — | — | — |
| Ancona | sirena, voce, (web) | sì | sì | sì | — | — |
| Andria | app | sì | — | — | — | — |
| Aosta | — | — | — | — | — | — |
| Arezzo | app | sì | — | — | 2 | 1 |
| Ascoli Piceno | app, email, sms, voce | sì | sì | — | 1 | — |
| Asti | n.r. | n.r. | n.r. | n.r. | — | — |
| Avellino | rinvii ad altri enti | ? | ? | ? | 1 | — |
| Bari | app, email, sms, telegram | sì | — | — | 2 | — |
| Barletta | app, telegram | sì | — | — | — | — |
| Belluno | n.r. | n.r. | n.r. | n.r. | — | — |
| Benevento | app, email, (web) | sì | — | — | — | — |
| Bergamo | voce, (web) | sì | sì | — | — | 1 |
| Biella | (web) | sì | — | — | — | 1 |
| Bologna | sms, voce | sì | sì | — | — | — |
| Bolzano | sirena | — | — | sì | — | 1 |
| Brescia | app, sms, telegram, voce | sì | sì | — | 1 | — |
| Brindisi | app, sms | sì | — | — | — | — |
| Cagliari | sms, telegram | sì | — | — | — | — |
| Caltanissetta | app | sì | — | — | 1 | — |
| Campobasso | app | sì | — | — | — | — |
| Carbonia | telegram, (web) | sì | — | — | — | — |
| Caserta | — | — | — | — | — | — |
| Catania | — | — | — | — | — | — |
| Catanzaro | app, telegram | sì | — | — | — | — |
| Chieti | — | — | — | — | — | — |
| Como | app | sì | — | — | — | — |
| Cosenza | — | — | — | — | — | — |
| Cremona | rinvii ad altri enti | ? | ? | ? | 1 | — |
| Crotone | (web) | sì | — | — | — | — |
| Cuneo | app | sì | — | — | — | — |
| Enna | app | sì | — | — | — | — |
| Fermo | email, sms, telegram, voce | sì | sì | — | — | — |
| Ferrara | email, telegram | sì | — | — | — | 1 |
| Firenze | app, email, telegram, voce | sì | sì | — | 1 | — |
| Foggia | (web) | sì | — | — | 2 | — |
| Forlì | app, voce | sì | sì | — | 1 | — |
| Frosinone | telegram, (web) | sì | — | — | — | — |
| Genova | sms, telegram, voce | sì | sì | — | 1 | 1 |
| Gorizia | (web) | sì | — | — | — | — |
| Grosseto | app | sì | — | — | — | — |
| Imperia | email, sms, voce | sì | sì | — | 1 | — |
| Isernia | — | — | — | — | — | — |
| L'Aquila | app | sì | — | — | — | — |
| La Spezia | app, email, sms, voce | sì | sì | — | 1 | — |
| Latina | — | — | — | — | — | — |
| Lecce | app, telegram | sì | — | — | — | — |
| Lecco | app, telegram | sì | — | — | — | 1 |
| Livorno | app, sms, voce, (web) | sì | sì | — | — | — |
| Lodi | voce, (web) | sì | sì | — | 1 | 1 |
| Lucca | app, sms, telegram, voce | sì | sì | — | 2 | 1 |
| Macerata | app, sms, voce | sì | sì | — | — | — |
| Mantova | app, email, sirena, sms, telegram, voce | sì | sì | sì | 2 | — |
| Massa | app, voce | sì | sì | — | 1 | — |
| Matera | telegram | sì | — | — | 1 | — |
| Messina | app, email, sirena, sms, voce | sì | sì | sì | — | — |
| Milano | app, email, voce | sì | sì | — | — | — |
| Modena | app, email, sms, telegram, voce | sì | sì | — | — | — |
| Monza | sms, voce | sì | sì | — | 1 | — |
| Napoli | app, telegram, voce | sì | sì | — | — | — |
| Novara | n.r. | n.r. | n.r. | n.r. | — | — |
| Nuoro | app, voce, (web) | sì | sì | — | — | 1 |
| Oristano | sirena, voce | — | sì | sì | 1 | — |
| Padova | sms, telegram | sì | — | — | — | 1 |
| Palermo | app, telegram, voce | sì | sì | — | 1 | 1 |
| Parma | app, sms, voce | sì | sì | — | 2 | — |
| Pavia | n.r. | n.r. | n.r. | n.r. | — | — |
| Perugia | — | — | — | — | — | — |
| Pesaro | voce | — | sì | — | 1 | — |
| Pescara | email, sms, voce | sì | sì | — | 1 | — |
| Piacenza | app, email, sms, telegram, voce | sì | sì | — | 2 | — |
| Pisa | app, email, sms, voce | sì | sì | — | 1 | — |
| Pistoia | app, sms, voce | sì | sì | — | 1 | 1 |
| Pordenone | voce | — | sì | — | — | — |
| Potenza | n.r. | n.r. | n.r. | n.r. | — | — |
| Prato | app, voce | sì | sì | — | 1 | — |
| Ragusa | app, email, telegram | sì | — | — | 1 | — |
| Ravenna | sms, voce | sì | sì | — | 1 | — |
| Reggio di Calabria | voce | — | sì | — | 2 | — |
| Reggio nell'Emilia | telegram | sì | — | — | 2 | — |
| Rieti | — | — | — | — | — | — |
| Rimini | app, sms, telegram, voce, whatsapp | sì | sì | — | 2 | — |
| Roma | email, sms | sì | — | — | — | — |
| Rovigo | n.r. | n.r. | n.r. | n.r. | — | — |
| Salerno | app | sì | — | — | — | — |
| Sassari | (web) | sì | — | — | 1 | — |
| Savona | telegram | sì | — | — | 1 | — |
| Siena | app | sì | — | — | — | — |
| Siracusa | app | sì | — | — | 1 | — |
| Sondrio | app | sì | — | — | 1 | 1 |
| Taranto | app, email, sms, telegram, voce | sì | sì | — | 1 | — |
| Teramo | app | sì | — | — | — | — |
| Terni | rinvii ad altri enti | ? | ? | ? | 2 | — |
| Torino | (web) | sì | — | — | — | — |
| Trani | — | — | — | — | — | — |
| Trapani | — | — | — | — | — | — |
| Trento | sirena, voce | — | sì | sì | — | — |
| Treviso | solo sistemi in entrata | ? | ? | ? | — | — |
| Trieste | telegram | sì | — | — | — | — |
| Udine | — | — | — | — | — | — |
| Varese | app | sì | — | — | — | 1 |
| Venezia | app, email, sirena, sms, telegram, voce | sì | sì | sì | 1 | 2 |
| Verbania | rinvii ad altri enti | ? | ? | ? | 1 | — |
| Vercelli | telegram, voce, web | sì | sì | — | — | — |
| Verona | voce | — | sì | — | 2 | — |
| Vibo Valentia | app, telegram, web | sì | — | — | — | — |
| Vicenza | app, sirena, sms, telegram, voce | sì | sì | sì | — | — |
| Viterbo | app | sì | — | — | — | — |

**2 record sono fuori perimetro**, cioe' restano censiti con il loro reperto ma non contano fra i canali, perche' non sono sistemi di allertamento. Non e' un «no» e non e' un n.r.: e' dire che l'oggetto non e' della specie che si sta misurando. Ogni esclusione e' una decisione dell'utente, motivata in `pilota/allerta_titolarita.json`.

- **Alessandria** — Pagina 'Collegati con la protezione civile' (contenuto non visto): Decisione dell'utente del 17/12/2026, dopo la sua verifica umana dell'11/12. L'indirizzo registrato risponde 404 perche' il sito e' stato rifatto; il sito nuovo c'e' e porta il piano e delle schede informative, non un servizio di avviso. Due conseguenze: (1) il 404 e' ruggine di collegamento NOSTRA e non un'assenza del comune, quindi non produce nr (R11); (2) piano e schede sono documentazione, non un canale attraverso cui un avviso raggiunge qualcuno, e rientrano nella domanda sui materiali comunicativi, dove Alessandria e' gia' censita. Contarli come canale di allertamento equivarrebbe a dire che pubblicare il piano e' avvisare la popolazione. Esce dal conteggio dei canali, resta nell'elenco dei casi.
- **Roma** — Punti LIS della Protezione Civile nei grandi eventi: Decisione dell'utente del 07/12: un canale non digitale conta se e' dedicato all'emergenza. La postazione LIS e' della Protezione Civile 'nei grandi eventi', cioe' assistenza in manifestazione e non allertamento, e l'evidenza e' del 2016 con continuita' non accertata. Esce dal conteggio dei canali, resta nell'elenco dei casi.

## 3. Aggregati, con il denominatore accanto

Il denominatore e' **il comune su 109** (regola v0.3.5-5): e' l'unita' della ricerca, ed e' quello usato nel resto del paper. Gli n.r. sono una riga a parte e **non** sono contati come «no», altrimenti un limite nostro diventerebbe un deficit del comune (R11).

| misura | comuni | su | quali |
|---|---|---|---|
| con canale testuale proprio | **79** | 109 | — |
| solo vocale o acustico | **7** | 109 | Bolzano, Oristano, Pesaro, Pordenone, Reggio di Calabria, Trento, Verona |
| solo rinvii a canali di altri enti | **4** | 109 | Avellino, Cremona, Terni, Verbania |
| canali propri non registrati | **0** | 109 | — |
| solo canali in entrata | **1** | 109 | Treviso |
| nessun sistema: zero documentato | **12** | 109 | Aosta, Caserta, Catania, Chieti, Cosenza, Isernia, Latina, Perugia, Rieti, Trani, Trapani, Udine |
| nessun sistema: n.r. (limite nostro) | **6** | 109 | Asti, Belluno, Novara, Pavia, Potenza, Rovigo |

Occorrenze di canale sui 218 sistemi: un sistema puo' averne piu' di uno, quindi la somma (285) supera il numero dei sistemi.

| canale | sistemi |
|---|---|
| app | 75 |
| web | 61 |
| voce | 46 |
| telegram | 37 |
| sms | 34 |
| email | 21 |
| sirena | 9 |
| whatsapp  ⚠️ fuori dall'enumerazione del brief | 1 |
| postazione con interprete LIS  ⚠️ fuori dall'enumerazione del brief | 1 |

## 4. I casi di accessibilita' dichiarata: 14 sistemi in 13 comuni

**Elenco, non conteggio.** Epoca e solidita' delle fonti sono molto disuguali: alcune righe sono attestate solo dal fornitore del servizio, una e' un servizio nato nel Covid, una non e' dedicata all'emergenza. Con la regola v0.3.5-2 nessuna risulta chiusa, quindi il filtro e' il controllo a vista dell'utente.

| comune | servizio | scopo | direzione | canali | canale di | sensoriale | mobilita' | note |
|---|---|---|---|---|---|---|---|---|
| Andria | Sala operativa della Polizia Locale abilitata a ricevere chiamate di persone sor | richiesta di soccorso | bidirezionale | app | comune | si | non_accertato | attestato in epoca Covid, servizio ordinario |
| Ascoli Piceno | MAC - Municipium Alert Center (servizio Alert di Protezione Civile comunale) | allerta alla popolazione | ente_cittadino | sms, voce, app, email | comune | no | si | — |
| Fermo | Servizio di allertamento e prevenzione della Protezione Civile di Fermo (iscrizi | allerta alla popolazione | ente_cittadino | sms, email, voce | comune | non_accertato | si | — |
| Lecco | Emergenza Sordi - segnalazione di emergenze alla Polizia Locale via Telegram (se | richiesta di soccorso | bidirezionale | telegram | comune | si | non_accertato | — |
| Livorno | Informa Livorno - Sistema di allertamento telefonico | allerta alla popolazione | ente_cittadino | voce, sms | comune | si | no | — |
| Livorno | Servizio Covid di assistenza in LIS per persone sorde (SMS e videochiamata, con  | assistenza e interpretariato | bidirezionale | sms | comune | si | non_accertato | servizio Covid, da verificare a mano |
| Monza | SOS Polizia Locale su Telegram per persone sorde (protocollo con Emergenza Sordi | richiesta di soccorso | bidirezionale | telegram | comune | si | no | — |
| Pescara | Numero WhatsApp per videochiamate delle persone sorde verso il COC | richiesta di soccorso | bidirezionale | app | comune | si | no | — |
| Prato | Sala operativa della polizia locale abilitata alle chiamate di persone sorde (Pe | richiesta di soccorso | bidirezionale | app | comune | si | no | — |
| Roma | Punti LIS della Protezione Civile nei grandi eventi | assistenza e interpretariato | bidirezionale | postazione con interprete LIS | comune | si | no | fuori perimetro: non dedicata all'emergenza |
| Sassari | Sistema di comunicazione e allerta alla popolazione previsto dal piano (delib. C | allerta alla popolazione | ente_cittadino | web | comune | non_accertato | si | — |
| Treviso | SOS Telegram (Polizia locale con Emergenza Sordi APS) | richiesta di soccorso | bidirezionale | telegram | comune | si | non_accertato | — |
| Trieste | Pedius - chiamate di persone sorde alla sala operativa della Polizia Locale | richiesta di soccorso | bidirezionale | app | comune | si | no | — |
| Viterbo | SOS Polizia Locale tramite app Municipium per persone sorde e ipoacustiche | richiesta di soccorso | bidirezionale | app | comune | si | no | — |

### L'evidenza di ciascun caso, alla lettera

**Andria — Sala operativa della Polizia Locale abilitata a ricevere chiamate di persone sorde (servizio Pedius)**  
`https://www.pedius.org/it/i-servizi-di-emergenza-per-le-persone-sorde-ai-tempi-del-covid-19/`  
Fonte terza (Pedius, periodo Covid): 'partendo dai comuni di Trieste, Prato e Andria per cui ha abilitato la sala operativa della polizia locale alla ricezione di chiamate da parte delle persone sorde'. Nessuna pagina del comune vista lo promuove; attualita' del servizio non accertata.

**Ascoli Piceno — MAC - Municipium Alert Center (servizio Alert di Protezione Civile comunale)**  
`https://alert.comune.ap.it/it/page/iscrizione-servizio-alert-di-protezione-civile-comunale`  
Iscrizione con SPID in tre blocchi, il terzo e' 'La profilazione dedicata alle persone con disabilita' e particolari esigenze'; Safety Card per i bisogni logistici e sanitari. Canali: notifiche app, 'allarme vocale multilingua (Italiano - Inglese - Arabo - Cinese)', e-mail, SMS, messaggi registrati su cellulare e fisso. Nessun canale dichiarato per persone sorde o cieche: la capacita' multicanale non e' presentata come rivolta a loro.

**Fermo — Servizio di allertamento e prevenzione della Protezione Civile di Fermo (iscrizione SMS/e-mail, piattaforma Paddy)**  
`https://www.protezionecivilefermo.it/comunica/iscrizione/`  
Modulo di iscrizione, campo 'Particolari situazioni da segnalare': «Ho o convivo con persone con difficoltà motoria grave / visiva grave / uditiva grave». La pagina 'Come rimanere informati' indica sms o chiamata vocale 'in casi di necessità grave'. Non e' dichiarato un canale specifico per persone sorde o cieche.

**Lecco — Emergenza Sordi - segnalazione di emergenze alla Polizia Locale via Telegram (servizio sperimentale)**  
`https://www.youtube.com/watch?v=hOw3H5FDAVQ`  
noto dalla descrizione del VideoLIS sul canale comunale (2019): «servizio sperimentale per le persone sorde, che permette loro di segnalare direttamente alla Polizia Locale, situazioni di emergenza, tramite Telegram. È necessario prima registrarsi». Canale dichiarato per persone sorde (v0.3.2-5). Stato attuale del servizio non accertato.

**Livorno — Informa Livorno - Sistema di allertamento telefonico**  
`https://www.comune.livorno.it/it/servizi/informa-livorno`  
«Esclusivamente per i cittadini non udenti, e' possibile indicare anche il numero di fax o mobile per ricevere il messaggio di allertamento tramite fax o sms». Il sistema dirama anche fax. Nessuna individuazione di persone con disabilita' per chiamate mirate nella pagina (la campagna 2024 raccoglie situazioni di fragilita' via questionario, per il piano).

**Livorno — Servizio Covid di assistenza in LIS per persone sorde (SMS e videochiamata, con Croce Rossa Italiana)**  
`https://www.iltelegrafolivorno.it/cronaca/coronavirus-servizio-di-assistenza-in-lingua-dei-segni-per-le-persone-sorde-s738ew02`  
noto da un articolo di stampa (20/03/2020) che riprende una nota del Comune: «una serie di numeri che le persone sorde possono contattare tramite videochiamata o sms. Alle videochiamate risponderanno operatori interpreti della lingua dei segni italiana (Lis)». Servizio dichiarato per persone sorde; attivo durante l'emergenza Covid, stato attuale non accertato. Canale 'videochiamata' non previsto dall'enumerazione (vedi dubbi).

**Monza — SOS Polizia Locale su Telegram per persone sorde (protocollo con Emergenza Sordi APS, 2019)**  
`https://www.youtube.com/watch?v=zGnhEHzTeRw`  
Video del Comune «A Monza apre un canale di informazione inclusiva per i non udenti»: «I non udenti possano lanciare un SOS in caso di emergenza attraverso la piattaforma Telegram … preso in carico dalla Polizia Locale». Canale dichiarato per persone sorde; richiesta di soccorso dal cittadino all'ente: bidirezionale (v0.3.2-5).

**Pescara — Numero WhatsApp per videochiamate delle persone sorde verso il COC**  
`https://www.youtube.com/watch?v=TgZPDomCa_8`  
Noto solo dal titolo e dalla descrizione di un video (ottobre 2024, canale non identificato): «Il comune attiva un numero per videochiamate WhatsApp dedicato alle persone sorde che vogliono contattare il COC». Canale in entrata verso il COC: direzione 'bidirezionale' (v0.3.2-5), dichiarato per persone sorde.

**Prato — Sala operativa della polizia locale abilitata alle chiamate di persone sorde (Pedius)**  
`https://www.pedius.org/it/i-servizi-di-emergenza-per-le-persone-sorde-ai-tempi-del-covid-19/`  
Pedius: «partendo dai comuni di Trieste, Prato e Andria per cui ha abilitato la sala operativa della polizia locale alla ricezione di chiamate da parte delle persone sorde» (fonte del fornitore, ca. 2020; non confermata da pagina comunale)

**Roma — Punti LIS della Protezione Civile nei grandi eventi**  
`https://www.youtube.com/watch?v=LBvarYDGdZw`  
«la Protezione Civile di Roma Capitale ha inaugurato una postazione L.I.S. (Lingua dei Segni Italiana)» (2016); limitato a singoli eventi, continuità non accertata

**Sassari — Sistema di comunicazione e allerta alla popolazione previsto dal piano (delib. C.C. 56/2024)**  
`https://www.comune.sassari.it/.galleries/doc-documenti/informazione_e_comunicazione.pdf`  
«database interno che consente la geolocalizzazione dei diversi target ... compresa l'indicazione nel territorio degli utenti con disabilità»; cfr. 'Piano personalizzato di soccorso' per persone con disabilità o difficoltà motoria (SardegnaLive, 2020)

**Treviso — SOS Telegram (Polizia locale con Emergenza Sordi APS)**  
`https://myportal-cl407polizialoc.regione.veneto.it/dettaglio/news/sos-telegram`  
stampa locale (13 e 20/4/2022): «canale sulla nota App di messaggistica Telegram sarà possibile alle persone con disabilità uditiva di lanciare un 'SOS' in caso di emergenza [...] attivo 24 ore su 24 [...] Centrale Operativa della Polizia Locale»; iscrizione con modulo privacy dal sito del comune. Pagina della Polizia locale in JavaScript: vista solo la descrizione del motore di ricerca («Nasce una nuova collaborazione tra la Polizia Locale del Comune di Treviso e l'Associazione Emergenza Sordi APS»).

**Trieste — Pedius - chiamate di persone sorde alla sala operativa della Polizia Locale**  
`https://www.pedius.org/it/i-servizi-di-emergenza-per-le-persone-sorde-ai-tempi-del-covid-19/`  
Pedius (2020): «partendo dai comuni di Trieste, Prato e Andria per cui ha abilitato la sala operativa della polizia locale alla ricezione di chiamate da parte delle persone sorde». Attestato solo dal fornitore, non da una pagina del comune; attivita' attuale non verificata

**Viterbo — SOS Polizia Locale tramite app Municipium per persone sorde e ipoacustiche**  
`https://comune.viterbo.it/novita/da-oggi-10-marzo-attivo-il-servizio-a-supporto-dei-cittadini-sordi-tramite-la-app-municipium/`  
«rende accessibili le chiamate alle persone sorde e ipoacustiche»; area riservata per persone sorde, messaggio alla Polizia Locale; protocollo d'intesa con Emergenza Sordi APS

## 5. Da verificare a mano: i servizi legati al Covid

Regola v0.3.5-2: nessuna fonte dichiara chiuso alcun servizio, quindi tutti risultano in essere. Qui sono separati i servizi **nati come misura pandemica** da quelli ordinari solo **attestati** in quell'epoca. Il verdetto dell'utente andra' registrato come per le verifiche umane dei materiali.

| comune | servizio | tipo | fonte |
|---|---|---|---|
| Andria | Sala operativa della Polizia Locale abilitata a ricevere chiamate di p | attestato_in_epoca_covid | Fonte terza (Pedius, periodo Covid): 'partendo dai comuni di Trieste, Prato e Andria per cui ha abilitato la sala operat |
| Bergamo | Alert System (chiamate vocali registrate, Comunica Italia), attivato n | attestato_in_epoca_covid | La telefonata raggiunge tutti i numeri della citta' presenti sull'elenco Pagine Bianche, ma e' possibile segnalare il pr |
| Livorno | Servizio Covid di assistenza in LIS per persone sorde (SMS e videochia | solo_covid | noto da un articolo di stampa (20/03/2020) che riprende una nota del Comune: «una serie di numeri che le persone sorde p |
| Palermo | Auto della protezione civile municipale con megafono (Covid-19, 'Resta | solo_covid | Noto solo dal titolo di un articolo di stampa (C7, q3): «Non è l'arrotino, l'abbanniata della Protezione civile dallo Ze |
| Vercelli | Altoparlante della Polizia locale durante il lockdown Covid-19 | solo_covid | Video La Stampa 24/03/2020: 'una pattuglia della polizia locale di Vercelli percorre le strade con un altoparlante che d |

## 6. A che cosa serve ciascun sistema (v0.3.5-7, tutti i 218)

Lo scopo e' letto da nome ed evidenza di ogni record: la codifica sta in `pilota/allerta_scopo.json`, una riga per sistema, rivedibile. **`direzione` non basta**: dice chi parla a chi, non se il canale serva ad avvisare la popolazione o a chiedere soccorso. L'ultima colonna incrocia lo scopo con i 14 casi di accessibilita' dichiarata di §4.

| scopo | sistemi | su 218 | di cui con accessibilita' dichiarata |
|---|---|---|---|
| allerta alla popolazione | 185 | 85% | 4 |
| richiesta di soccorso | 12 | 6% | 8 |
| assistenza e interpretariato | 2 | 1% | 2 |
| informazione di servizio | 17 | 8% | 0 |
| non determinabile | 2 | 1% | 0 |

**Il reperto.** I sistemi che avvisano la popolazione sono 185, quelli con cui il cittadino chiede soccorso 12. Ma fra i primi solo 4 dichiarano un'attenzione sensoriale o motoria, fra i secondi 8. Il canale accessibile, dove c'e', e' quasi sempre quello per **chiedere aiuto**, non quello per **essere avvisati**: l'accessibilita' e' arrivata al centralino della Polizia Locale, non al sistema di allerta.

**richiesta di soccorso (12)**  
Andria — Sala operativa della Polizia Locale abilitata a ricevere…; Lecco — Emergenza Sordi - segnalazione di emergenze alla Polizia Locale…; Monza — SOS Polizia Locale su Telegram per persone sorde (protocollo…; Pescara — Numero WhatsApp per videochiamate delle persone sorde verso il…; Prato — Sala operativa della polizia locale abilitata alle chiamate di…; Prato — Numero verde per criticita ed emergenze; Roma — Chiamate di persone sorde tramite app Pedius (collaborazione…; Salerno — Richiesta assistenza per emergenze (email del Servizio…; Siracusa — Linee telefoniche e WhatsApp della Protezione Civile comunale…; Treviso — SOS Telegram (Polizia locale con Emergenza Sordi APS); Trieste — Pedius - chiamate di persone sorde alla sala operativa della…; Viterbo — SOS Polizia Locale tramite app Municipium per persone sorde e…

**assistenza e interpretariato (2)**  
Livorno — Servizio Covid di assistenza in LIS per persone sorde (SMS e…; Roma — Punti LIS della Protezione Civile nei grandi eventi

**informazione di servizio (17)**  
Biella — Riquadro 'Protocollo operativo antismog' (semaforo PM10 della…; Brescia — Canali Telegram 'bresciagram' e WhatsApp del Comune; Caltanissetta — Canale WhatsApp del Comune; Frosinone — Canali WhatsApp e Telegram del Comune (generalisti) e numero…; Livorno — Canale WhatsApp del comune; Mantova — Canali Telegram e WhatsApp del Comune; Mantova — Infoaria Regione Lombardia (stato di attivazione delle misure…; Modena — Canale Telegram @ComuneMO-allert (misure emergenziali per la…; Padova — Bot Telegram 'Allerta PM10 Veneto' (livelli di allerta per…; Parma — Canale WhatsApp della Protezione civile; Parma — Bollettino ARPAE delle misure emergenziali per la qualità…; Piacenza — Bollettino delle misure emergenziali per la qualita' dell'aria…; Pistoia — Bollettini regionali sulla qualita' dell'aria e sull'ozono…; Ragusa — Canale WhatsApp del Comune; Rimini — Bollettino delle misure emergenziali per la qualità dell'aria…; Venezia — Bot Telegram Allerta PM10 Venezia (ARPAV / Comune di Padova); Vicenza — Canale Telegram del Comune

**non determinabile (2)**  
Alessandria — Pagina 'Collegati con la protezione civile' (contenuto non…; Taranto — Canale WhatsApp del Comune

**I 2 `non determinabile` che restano sono un limite della nostra evidenza, non un'assenza di scopo del comune.** L'08/12 l'utente ha rifiutato sia il valore piu' probabile sia lo zero («entrambe le scelte portano a dare un dato inesatto, vanno verificate», regola v0.3.5-10). Dei 17 iniziali, **10 risolti l'08/12** guardando la fonte dove `robots.txt` lo permette (7 anteprime pubbliche di canali Telegram, la guida del fornitore per Benevento, la pagina comunale per Bergamo, l'archivio delle notifiche push per Enna) e **5 risolti l'11/12 dalla verifica umana** dell'utente sui canali che escludono per nome `ClaudeBot` e che quindi una persona deve guardare al nostro posto. Ogni riga risolta porta in `pilota/allerta_scopo.json` la fonte, la data e la citazione. I due che restano non si risolvono guardando, e uno dei due non e' piu' nel perimetro: il canale di **Taranto** non mostra lo storico degli aggiornamenti, e l'indirizzo registrato di **Alessandria** risponde 404 perche' il sito e' stato rifatto. La verifica umana trova il sito nuovo, con il piano e delle schede informative, e nessun servizio di avviso: il 404 e' dunque ruggine di collegamento nostra e non un'assenza del comune (R11), e cio' che la pagina porta e' documentazione, non un canale: **il 17/12 l'utente lo ha portato fuori perimetro** (§2), e il canale che perde era comunque un `web` inferito da noi, non osservato. Quindi fra i sistemi che restano nel perimetro l'unico scopo ignoto e' quello di Taranto.

## 7. Limiti dello strumento su questo campo

1. **`attenzione_sensoriale` registra cio' che il comune DICHIARA, non l'usabilita' di fatto.** Un SMS di allerta lo legge una persona sorda, e una persona cieca con un lettore di schermo, che il comune lo dica o no. Un `no` vuol dire «nessuna previsione dichiarata», non «servizio inaccessibile». Sui 218 sistemi — sensoriale: {'no': 84, 'non_accertato': 123, 'si': 11}; mobilita': {'non_accertato': 139, 'si': 3, 'no': 76}. I `non_accertato` non sono dei `no`.
2. **Nessun campo per la data o per «e' ancora attivo».** Gli artefatti hanno `emergenza_sanitaria`; i sistemi di allertamento no. L'epoca vive solo come prosa dentro `evidenza`: per questo il Covid e' stato classificato a mano (§5) e i casi di §4 sono un elenco. Aggiungere i campi allo schema e' il passo successivo.
3. **`canale_di` si decide dal dominio dell'indirizzo**, che e' un fatto; le eccezioni che il dominio non cattura sono negli `override` del file delle decisioni, con il motivo. Per quattro sistemi l'indirizzo registrato e' un articolo di stampa, cioe' la fonte dell'evidenza e non il canale (Brindisi, Livorno, Palermo, Sassari): il canale resta del comune perche' il servizio e' suo.
4. **`contenuto_di` e' una lettura del testo del record** (i nomi degli enti citati come fonte dell'allerta), non un campo raccolto: va riletto se diventa una cifra del paper.
5. **Due valori di canale fuori dall'enumerazione del brief**, e `scripts/pilota_valida_v034.py` non controlla i valori di `canali`: passano senza difetto `postazione con interprete LIS` (Roma) e `whatsapp` (Rimini).
6. **Un'etichetta di canale e' un artefatto dell'enumerazione:** il servizio Covid di Livorno e' registrato `sms` perche' «videochiamata» non era previsto, come annota il codificatore stesso.
7. **Lo scopo (§6) e' una lettura del nome e dell'evidenza di ogni record, non un campo raccolto.** Copre tutti i 218 sistemi, ma 2 restano `non determinabile` perche' la fonte non dice a che cosa servano. Nei sistemi con due funzioni e' codificata la prevalente, con il motivo nel file delle decisioni: AllertaMi di Sassari riceve gli avvisi e ha un SOS, COapp di Vicenza notifica e raccoglie segnalazioni. I sistemi della qualita' dell'aria valgono «informazione di servizio» perche' comunicano misure e restrizioni, non un rischio per l'incolumita' (regola v0.3.4-4): e' una scelta di confine, e va riletta se diventa una cifra del paper.

