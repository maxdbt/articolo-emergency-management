# Sistemi di allertamento: canali e accessibilita' dichiarata

**GENERATO** da `scripts/pilota_allerta.py`: non si modifica a mano.

Fonte: il campo `sistemi_allerta` dei 109 JSON in `pilota/materiali_v034/`. I sistemi di allertamento sono esclusi dai «materiali» per il codebook §2.5 e vivono solo in questo campo.

> ⚠️ **Nessun criterio di attualita' e' applicato, e i canali non digitali non sono esclusi:** sono decisioni dell'utente non ancora prese. Per questo i casi di accessibilita' dichiarata (§4) sono **elencati e non contati**. Vedi la testa dello script.

## 1. Il perimetro, prima di ogni cifra

| | n |
|---|---|
| Comuni capoluogo | 109 |
| Comuni con almeno un sistema registrato | **91** |
| Sistemi registrati | **218** |
| di cui in uscita (`ente_cittadino`) | 203 |
| di cui in entrata o bidirezionali | 15 |
| Comuni con almeno un sistema **in uscita** | 90 |

**I 18 comuni senza sistemi registrati non sono tutti uno zero** (R11): l'assenza vale come dato sul comune solo dove la ricerca del canale di allertamento risulta conclusa.

- **ricerca conclusa, nessun sistema trovato — 12 comuni:** Aosta, Caserta, Catania, Chieti, Cosenza, Isernia, Latina, Perugia, Rieti, Trani, Trapani, Udine.
- **limite nostro, non un dato sul comune — 6 comuni:** Asti (bloccato), Belluno (parziale), Novara (bloccato), Pavia (bloccato), Potenza (non_accertato), Rovigo (non accertato). Qui il valore e' «non rilevabile».

## 2. I canali dell'allertamento in uscita, per comune

Un comune puo' avere piu' sistemi: i canali sono l'unione dei suoi sistemi **in uscita**. I canali in entrata (SOS verso la Polizia Locale) stanno in §4, non qui.

Legenda. **testuale** = sms, email, Telegram, app, web, WhatsApp: si legge, quindi lo usa una persona sorda, e lo usa una persona cieca con un lettore di schermo o la sintesi vocale del telefono. **vocale** = chiamata: lo usa chi non vede, non chi non sente. **acustico** = sirena. «non registrato» = il sistema esiste ma `canali` e' vuoto nel dato: non vuol dire che non abbia canali.

| comune | sistemi in uscita | canali | testuale | vocale | acustico | sistemi senza canali registrati |
|---|---|---|---|---|---|---|
| Agrigento | 1 | non registrato | ? | ? | ? | 1 |
| Alessandria | 2 | app | sì | — | — | 1 |
| Ancona | 2 | sirena, voce | — | sì | sì | 1 |
| Andria | 2 | app | sì | — | — | — |
| Aosta | 0 | — | — | — | — | — |
| Arezzo | 3 | app | sì | — | — | 2 |
| Ascoli Piceno | 2 | app, email, sms, voce | sì | sì | — | 1 |
| Asti | 0 | n.r. | n.r. | n.r. | n.r. | — |
| Avellino | 1 | non registrato | ? | ? | ? | 1 |
| Bari | 4 | app, email, sms, telegram | sì | — | — | 2 |
| Barletta | 1 | app, telegram | sì | — | — | — |
| Belluno | 0 | n.r. | n.r. | n.r. | n.r. | — |
| Benevento | 3 | app, email | sì | — | — | 1 |
| Bergamo | 3 | voce | — | sì | — | 2 |
| Biella | 1 | non registrato | ? | ? | ? | 1 |
| Bologna | 1 | sms, voce | sì | sì | — | — |
| Bolzano | 1 | sirena | — | — | sì | — |
| Brescia | 3 | app, sms, telegram, voce, web | sì | sì | — | — |
| Brindisi | 2 | app, sms | sì | — | — | — |
| Cagliari | 2 | sms, telegram | sì | — | — | — |
| Caltanissetta | 3 | app, web | sì | — | — | — |
| Campobasso | 1 | app | sì | — | — | — |
| Carbonia | 2 | telegram | sì | — | — | 1 |
| Caserta | 0 | — | — | — | — | — |
| Catania | 0 | — | — | — | — | — |
| Catanzaro | 1 | app, telegram | sì | — | — | — |
| Chieti | 0 | — | — | — | — | — |
| Como | 1 | app | sì | — | — | — |
| Cosenza | 0 | — | — | — | — | — |
| Cremona | 1 | non registrato | ? | ? | ? | 1 |
| Crotone | 1 | non registrato | ? | ? | ? | 1 |
| Cuneo | 1 | app | sì | — | — | — |
| Enna | 1 | app | sì | — | — | — |
| Fermo | 2 | email, sms, telegram, voce | sì | sì | — | — |
| Ferrara | 2 | email, telegram | sì | — | — | — |
| Firenze | 3 | app, email, telegram, voce, web | sì | sì | — | — |
| Foggia | 4 | web | sì | — | — | 3 |
| Forlì | 2 | app, voce, web | sì | sì | — | — |
| Frosinone | 2 | telegram | sì | — | — | 1 |
| Genova | 4 | sms, telegram, voce, web | sì | sì | — | — |
| Gorizia | 1 | non registrato | ? | ? | ? | 1 |
| Grosseto | 2 | app | sì | — | — | — |
| Imperia | 2 | email, sms, voce, web | sì | sì | — | — |
| Isernia | 0 | — | — | — | — | — |
| L'Aquila | 1 | app | sì | — | — | — |
| La Spezia | 2 | app, email, sms, voce, web | sì | sì | — | — |
| Latina | 0 | — | — | — | — | — |
| Lecce | 1 | app, telegram | sì | — | — | — |
| Lecco | 2 | app, telegram | sì | — | — | — |
| Livorno | 4 | app, sms, voce | sì | sì | — | 1 |
| Lodi | 3 | app, voce | sì | sì | — | 1 |
| Lucca | 5 | app, sms, telegram, voce, web | sì | sì | — | — |
| Macerata | 1 | app, sms, voce | sì | sì | — | — |
| Mantova | 6 | app, email, sirena, sms, telegram, voce, web | sì | sì | sì | — |
| Massa | 2 | app, voce, web | sì | sì | — | — |
| Matera | 2 | telegram, web | sì | — | — | — |
| Messina | 3 | app, email, sirena, sms, voce | sì | sì | sì | — |
| Milano | 1 | app, email, voce | sì | sì | — | — |
| Modena | 2 | app, email, sms, telegram, voce | sì | sì | — | — |
| Monza | 3 | app, sms, voce, web | sì | sì | — | — |
| Napoli | 2 | app, telegram, voce | sì | sì | — | — |
| Novara | 0 | n.r. | n.r. | n.r. | n.r. | — |
| Nuoro | 2 | app, voce | sì | sì | — | 1 |
| Oristano | 2 | sirena, voce, web | sì | sì | sì | — |
| Padova | 2 | sms, telegram | sì | — | — | — |
| Palermo | 4 | app, telegram, voce, web | sì | sì | — | — |
| Parma | 4 | app, sms, voce, web | sì | sì | — | — |
| Pavia | 0 | n.r. | n.r. | n.r. | n.r. | — |
| Perugia | 0 | — | — | — | — | — |
| Pesaro | 2 | voce, web | sì | sì | — | — |
| Pescara | 2 | email, sms, voce, web | sì | sì | — | — |
| Piacenza | 4 | app, email, sms, telegram, voce, web | sì | sì | — | — |
| Pisa | 2 | app, email, sms, voce, web | sì | sì | — | — |
| Pistoia | 4 | app, sms, voce, web | sì | sì | — | — |
| Pordenone | 1 | voce | — | sì | — | — |
| Potenza | 0 | n.r. | n.r. | n.r. | n.r. | — |
| Prato | 3 | app, voce, web | sì | sì | — | — |
| Ragusa | 4 | app, email, telegram, web | sì | — | — | — |
| Ravenna | 3 | sms, voce, web | sì | sì | — | — |
| Reggio di Calabria | 3 | voce, web | sì | sì | — | — |
| Reggio nell'Emilia | 3 | sms, telegram, web | sì | — | — | — |
| Rieti | 0 | — | — | — | — | — |
| Rimini | 5 | app, sms, telegram, voce, web, whatsapp | sì | sì | — | — |
| Roma | 1 | email, sms | sì | — | — | — |
| Rovigo | 0 | n.r. | n.r. | n.r. | n.r. | — |
| Salerno | 1 | app | sì | — | — | — |
| Sassari | 2 | web | sì | — | — | 1 |
| Savona | 2 | telegram, web | sì | — | — | — |
| Siena | 1 | app | sì | — | — | — |
| Siracusa | 2 | app, web | sì | — | — | — |
| Sondrio | 2 | app, web | sì | — | — | — |
| Taranto | 4 | app, email, sms, telegram, voce, web | sì | sì | — | — |
| Teramo | 1 | app | sì | — | — | — |
| Terni | 2 | sms, web | sì | — | — | — |
| Torino | 1 | non registrato | ? | ? | ? | 1 |
| Trani | 0 | — | — | — | — | — |
| Trapani | 0 | — | — | — | — | — |
| Trento | 1 | sirena, voce | — | sì | sì | — |
| Treviso | 0 | solo sistemi in entrata | ? | ? | ? | — |
| Trieste | 1 | telegram | sì | — | — | — |
| Udine | 0 | — | — | — | — | — |
| Varese | 1 | app | sì | — | — | — |
| Venezia | 8 | app, email, sirena, sms, telegram, voce, web | sì | sì | sì | — |
| Verbania | 1 | non registrato | ? | ? | ? | 1 |
| Vercelli | 3 | telegram, voce, web | sì | sì | — | — |
| Verona | 3 | voce, web | sì | sì | — | — |
| Vibo Valentia | 1 | app, telegram, web | sì | — | — | — |
| Vicenza | 4 | app, sirena, sms, telegram, voce | sì | sì | sì | — |
| Viterbo | 1 | app | sì | — | — | — |

## 3. Aggregati, con il denominatore accanto

Il denominatore della ricerca e' **il comune su 109**, non il sistema.

| misura | comuni | su | quali |
|---|---|---|---|
| con canale testuale | **77** | 109 | — |
| solo vocale o acustico | **5** | 109 | Ancona, Bergamo, Bolzano, Pordenone, Trento |
| in uscita, ma canali non registrati | **8** | 109 | Agrigento, Avellino, Biella, Cremona, Crotone, Gorizia, Torino, Verbania |
| ha solo canali in entrata, nessun allertamento in uscita | **1** | 109 | Treviso |
| nessun sistema, zero documentato | **12** | 109 | Aosta, Caserta, Catania, Chieti, Cosenza, Isernia, Latina, Perugia, Rieti, Trani, Trapani, Udine |
| nessun sistema, n.r. | **6** | 109 | Asti, Belluno, Novara, Pavia, Potenza, Rovigo |

Occorrenze di canale sui 218 sistemi (un sistema puo' averne piu' di uno, quindi la somma supera il numero dei sistemi: 267 occorrenze; 27 sistemi non ne dichiarano nessuno):

| canale | sistemi |
|---|---|
| app | 75 |
| voce | 46 |
| web | 43 |
| telegram | 37 |
| sms | 34 |
| email | 21 |
| sirena | 9 |
| whatsapp  ⚠️ fuori dall'enumerazione del brief | 1 |
| postazione con interprete LIS  ⚠️ fuori dall'enumerazione del brief | 1 |

## 4. I casi di accessibilita' dichiarata: 14 sistemi in 13 comuni

**Elenco, non conteggio.** Ogni riga porta l'evidenza alla lettera e l'indirizzo, perche' epoca e solidita' della fonte sono molto disuguali e i criteri non sono ancora fissati: alcune righe sono attestate solo dal fornitore del servizio, una e' di un servizio Covid, una non e' un canale digitale. Sono i fatti, non una misura.

| comune | servizio | direzione | canali | sensoriale | mobilita' |
|---|---|---|---|---|---|
| Andria | Sala operativa della Polizia Locale abilitata a ricevere chiamate di persone sorde (serviz | bidirezionale | app | si | non_accertato |
| Ascoli Piceno | MAC - Municipium Alert Center (servizio Alert di Protezione Civile comunale) | ente_cittadino | sms, voce, app, email | no | si |
| Fermo | Servizio di allertamento e prevenzione della Protezione Civile di Fermo (iscrizione SMS/e- | ente_cittadino | sms, email, voce | non_accertato | si |
| Lecco | Emergenza Sordi - segnalazione di emergenze alla Polizia Locale via Telegram (servizio spe | bidirezionale | telegram | si | non_accertato |
| Livorno | Informa Livorno - Sistema di allertamento telefonico | ente_cittadino | voce, sms | si | no |
| Livorno | Servizio Covid di assistenza in LIS per persone sorde (SMS e videochiamata, con Croce Ross | bidirezionale | sms | si | non_accertato |
| Monza | SOS Polizia Locale su Telegram per persone sorde (protocollo con Emergenza Sordi APS, 2019 | bidirezionale | telegram | si | no |
| Pescara | Numero WhatsApp per videochiamate delle persone sorde verso il COC | bidirezionale | app | si | no |
| Prato | Sala operativa della polizia locale abilitata alle chiamate di persone sorde (Pedius) | bidirezionale | app | si | no |
| Roma | Punti LIS della Protezione Civile nei grandi eventi | bidirezionale | postazione con interprete LIS | si | no |
| Sassari | Sistema di comunicazione e allerta alla popolazione previsto dal piano (delib. C.C. 56/202 | ente_cittadino | non registrato | non_accertato | si |
| Treviso | SOS Telegram (Polizia locale con Emergenza Sordi APS) | bidirezionale | telegram | si | non_accertato |
| Trieste | Pedius - chiamate di persone sorde alla sala operativa della Polizia Locale | bidirezionale | app | si | no |
| Viterbo | SOS Polizia Locale tramite app Municipium per persone sorde e ipoacustiche | bidirezionale | app | si | no |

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

## 5. Limiti dello strumento su questo campo

1. **`attenzione_sensoriale` registra cio' che il comune DICHIARA, non l'usabilita' di fatto.** Un SMS di allerta lo legge una persona sorda, e una persona cieca con un lettore di schermo, che il comune lo dica o no. Quindi un `no` non vuol dire «servizio inaccessibile»: vuol dire «nessuna previsione dichiarata». Distribuzione sui 218 sistemi — sensoriale: {'no': 84, 'non_accertato': 123, 'si': 11}; mobilita': {'non_accertato': 139, 'si': 3, 'no': 76}. I `non_accertato` non sono dei `no`.
2. **Nessun campo per la data, per «e' ancora attivo» o per il Covid.** Gli artefatti hanno `emergenza_sanitaria` (da cui le colonne «senza Covid» dei risultati dei materiali); i sistemi di allertamento no. L'epoca del servizio vive solo come prosa dentro `evidenza`, quindi nessuno script la puo' aggregare: e' la ragione per cui §4 e' un elenco.
3. **Due valori di canale fuori dall'enumerazione del brief**, e `scripts/pilota_valida_v034.py` non controlla i valori di `canali` (controlla i nomi dei campi e l'enumerazione di `direzione`), quindi passano senza difetto: `postazione con interprete LIS` (Roma, e non e' un canale digitale) e `whatsapp` (Rimini).
4. **Un'etichetta di canale e' un artefatto dell'enumerazione:** il servizio Covid di Livorno e' registrato come `sms` perche' «videochiamata» non era previsto, come annota il codificatore stesso.
5. **I sistemi con `canali` vuoto restano vuoti.** Il controllo v0.3.4.1 proponeva di portarli a `web`: e' un cambio di regola e non e' stato deciso, quindi qui non e' applicato.

