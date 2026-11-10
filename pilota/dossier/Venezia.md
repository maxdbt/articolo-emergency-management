# Dossier — Venezia

Raccolto il 2026-11-09T16:01:24 con `pilota_raccogli.py` (protocollo v0.3). Host: `www.comune.venezia.it`. Tempo: 205 s.

## Canali

```
{
 "C1": {
  "sitemap_lette": 25,
  "url_pertinenti_da_sitemap": 19,
  "richieste": 100,
  "tetto_raggiunto": true
 },
 "C7": {
  "query": 12,
  "risultati": 216,
  "errori": [],
  "esterni_pertinenti": 36
 },
 "C2": {
  "id_da_pagine": 0,
  "video": 92,
  "errori": [],
  "canali_ufficiali": [
   {
    "rif": "id:UCHQPCBBahWU0G1SvQgjomHw",
    "origine": "sito",
    "id": "UCHQPCBBahWU0G1SvQgjomHw",
    "titolo": "Comune di Venezia",
    "video_caricati_letti": 1000,
    "errore": "",
    "fuori_tema_scartati": 949
   }
  ]
 }
}
```

## Ostacoli (6 richieste non riuscite o non fatte)

HTTP 403 × 3, robots_blocco × 2, HTTP 404 × 1

- `http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf` — HTTP 403 — link: «Manuale di gestione dei Documenti»
- `https://live.comune.venezia.it/it/taxonomy/term/categories` — HTTP 404 — link: «Categorie | Comune di Venezia - Live - Le notizie di oggi e i servizi della città»
- `https://portale.comune.venezia.it/protezionecivile` — robots_blocco (regola: /*) — link: «Città di Venezia | Comune di Venezia - Portale dei servizi | Protezione civile - Rischio I»
- `http://archive.comune.venezia.it/flex/cm/pages/ServeBLOB.php/L/IT/IDPagina/6218/UT/systemPrint` — HTTP 403 — link: «Città di Venezia - Comune - Protezione Civile -L'Instancabile Difesa - La Gestione dell'Em»
- `https://www.ansa.it/pressrelease/veneto/2023/06/07/accessibilita-dei-servizi-alle-persone-sorde-nellambito-della-sicurezza_01783630-5133-4fc3-9173-56fea256585b.html` — robots_blocco (regola: /)
- `https://www.consiglioveneto.it/web/crv/dettaglio?id=64750488&backLink=https%3A%2F%2Fwww.consiglioveneto.it%2Fcomunicati-stampa%3Fp_p_id&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&type=comunicato&pageTitle=Comunicati+stampa&title=CRV+-+Accessibilit%C3%A0+dei+servizi+alle+persone+sorde+nell%27ambito+della+sicurezza%3A+a+palazzo+Ferro+Fini+i+risultati+della+collaborazione+di+ENS+Veneto+con+Croce+Rossa+Italiana+e+Iuav&image=%2Fdocuments%2F34871%2F8bd0c29c-5e6e-79cc-398c-323ad0608217` — HTTP 403

## Canali YouTube del comune (1)

- Comune di Venezia (`UCHQPCBBahWU0G1SvQgjomHw`, da sito): 1000 video caricati letti, 949 fuori tema scartati

## Siti collegati dalle pagine pertinenti (non aperti)

- `https://plus.google.com/share?url=https%3A%2F%2Fwww.comune.venezia.it%2Fit%2Fcontent%2Fconsigli-utili` «Condividi su Facebook» — da `https://www.comune.venezia.it/it/content/consigli-utili`
- `whatsapp://send?text=Consigli+utili%20https%3A%2F%2Fwww.comune.venezia.it%2Fit%2Fcontent%2Fconsigli-utili` «Condividi su Whatsapp» — da `https://www.comune.venezia.it/it/content/consigli-utili`
- `https://wa.me/?text=Ti consiglio questa pagina: https://www.comune.venezia.it/it/content/consigli-utili` «» — da `https://www.comune.venezia.it/it/content/consigli-utili`
- `https://telegram.me/comune_di_venezia` «Telegram» — da `https://live.comune.venezia.it/it/2026/10/alluvione-strade-come-fiumi-fango-e-detriti-piazza-ferretto-la-protezione-civile-spiega`
- `https://eepurl.com/jeiZ6U` «ISCRIVITI ALLA NEWSLETTER» — da `https://live.comune.venezia.it/it/2026/10/alluvione-strade-come-fiumi-fango-e-detriti-piazza-ferretto-la-protezione-civile-spiega`
- `https://www.addtoany.com/share#url=https%3A%2F%2Flive.comune.venezia.it%2Fit%2F2026%2F10%2Falluvione-strade-come-fiumi-fango-e-detriti-piazza-ferretto-la-protezione-civile-spiega&title=La%20Protezione%20civile%20incontra%20i%20cittadini` «» — da `https://live.comune.venezia.it/it/2026/10/alluvione-strade-come-fiumi-fango-e-detriti-piazza-ferretto-la-protezione-civile-spiega`
- `https://iononrischio.protezionecivile.it/it/` «https://iononrischio.protezionecivile.it» — da `https://live.comune.venezia.it/it/2026/10/alluvione-strade-come-fiumi-fango-e-detriti-piazza-ferretto-la-protezione-civile-spiega`
- `http://www.regione.veneto.it/web/protezione-civile/centro-funzionale-decentrato` «C.F.D. - Centro Funzionale Decentrato della Regione Veneto» — da `https://www.comune.venezia.it/it/content/rischio-idraulico-servizio-allerta`
- `https://servizio-nazionale.protezionecivile.it/it/` «Protezione Civile» — da `https://www.comune.venezia.it/it/protezionecivile`
- `https://rischi.protezionecivile.it/it/meteo-idro/sei-preparato` «https://rischi.protezionecivile.it/it/meteo-idro/sei-preparato» — da `https://www.comune.venezia.it/it/protezionecivile`
- `http://www.arpa.veneto.it/servizi-ambientali/rischio-industriale/simage` «http://www.arpa.veneto.it/servizi-ambientali/rischio-industriale/simage» — da `https://www.comune.venezia.it/it/content/servizio-informativo-sul-rischio-industriale-simage`
- `http://web.telegram.org/` «vai a Telegram» — da `https://www.comune.venezia.it/it/content/servizio-telegram-i-livelli-allerta-pm10`
- `https://media.comune.padova.it/category/video/Allerta-PM10-Veneto/ff795024ba219670baa25deb78489462/57` «Visualizza il tutorial per l'utilizzo del BOT di Telegram» — da `https://www.comune.venezia.it/it/content/servizio-telegram-i-livelli-allerta-pm10`

## C1 — pagine e documenti aperti (66 con segnali o documenti, 11 senza)

### "Emergenza sordi": quando un'app ti salva la vita - Vita.it

`https://www.vita.it/storie-e-persone/emergenza-sordi-quando-unapp-ti-salva-la-vita/` · html · da: C7 esterno q9 · prof. 0 · 14410 car.
- accessibilità/disabilità: «"Emergenza sordi": quando un'app ti salva la vita - Vita.it About Accedi Abbònati / Regala Magazine Newsletter Menù About Accedi Abbònati / Regala Sezioni Non profit Mondo Eco» ‖ «I più letti Longform Infografiche Magazine Approfondimenti Podcast Newsletter Novembre 2026 Periferie, qui si fa l’Italia Abbònati / Regala Magazine Newsletter Disabilità “Emergenza sordi”: quando un’app ti salva la vita di Sara Bellingeri 20 Giugno 2022 “Emergenza sordi”: quando un’app ti salva la vita Commenta e condividi Li» ‖ «Link copiato! Restare intrappolati sotto le macerie senza la possibilità di sentire la voce dei soccorritori e rispondere loro: nelle emergenze una persona con disabilità corre un rischio maggiore. Spesso si dà per scontato che ci sia qualcuno pronto a salvarla, ma non è così. Per questo serve un cambio culturale, che passa dal» ‖ «riceverla o comprenderla. Sono tutte situazioni accadute e che possono continuare ad accadere se non viene concretizzata una vera accessibilità. Per “Emergenza Sordi” è una missione che va di pari passo con il rispetto della Convenzione ONU sui diritti delle persone con disabilità. Inclusione infatti può essere anche questi»
- allerta: «"Emergenza sordi": quando un'app ti salva la vita - Vita.it About Accedi Abbònati / Regala Magazine Newsletter Menù About Accedi Abbònati / Regala Sezi» ‖ «vembre 2026 Periferie, qui si fa l’Italia Abbònati / Regala Magazine Newsletter Disabilità “Emergenza sordi”: quando un’app ti salva la vita di Sara Bellingeri 20 Giugno 2022 “Emergenza sordi”: quando un’app ti salva la vita Commenta e condiv»

### La polizia rinnova il sistema che permette ai sordi di contattare il 113 in caso di emergenze

`https://www.veneziatoday.it/attualita/chiamate-emergenza-sordi.html` · html · da: C7 esterno q9 · prof. 0 · 4598 car.
- accessibilità/disabilità: «La polizia rinnova il sistema che permette ai sordi di contattare il 113 in caso di emergenze Ci stai leggendo con un adblocker Raccontiamo la tua città ogni giorno, con una redazione sul territorio. La pubblic» ‖ «i Aggiorna piano Accedi La redazione 05 luglio 2018 16:22 Condividi Un aiuto per i più deboli: rinnovato il sistema di emergenza 113 dedicato ai sordi - VIDEO Giovedì il questore e il presidente provinciale Ens (Ente nazionale sordi) hanno rinnovato il protocollo di intesa denominato "SOS sordi", grazie al q» ‖ «la prima volta che la questura di Venezia attiva un sistema del genere: qualcosa di simile (SMS per la vita) era già attivo dal 2009 e consentiva alle persone sorde di inviare segnalazioni di emergenza attraverso sms ad utenza dedicata. Con il protocollo in vigore ed oggi rinnovato, il sistema di comunicazione con il 113 c» ‖ «i utenti audiolesi: ladri in casa, aggressione / rissa, rapina a mano armata, soccorso pubblico, violenza su donne, suicidio, ecc. L’app consente alla persona sorda di inviare una segnalazione di emergenza e di richiedere l’intervento della polizia di Stato, generando automaticamente, previa impostazione dei dati sul propr»
- allerta: «te pubblicità e un sostegno diretto al nostro lavoro, al prezzo di un caffè al mese. Scegli l'abbonamento Leggi dall'app L'app è gratuita: segui la tua città ovunque, sempre a portata di mano. Scarica l'app Hai già un account? Accedi» ‖ «ente un'assistenza immediata grazie alla tecnologia e alla preparazione specifica del personale, e funziona tramite una app che localizza la richiesta di aiuto. Non è la prima volta che la questura di Venezia attiva un sistema del genere: qua»

### Il Soccorso alle persone disabili in caso di emergenza | Corso cod. C25

`https://www.im-servizitecnici.com/icorsi/corso-cod-c25-il-soccorso-alle-persone-disabili-in-caso-di-emergenza/` · html · da: C7 esterno q10 · prof. 0 · 15775 car.
- materiali citati: «6 info@im-servizitecnici.com Accedi / Registrati Chiamaci al 02.84.10.80.76 Richiedi Informazioni Iscriviti alla Newsletter Download Brochure Elenco Completo Corsi Calendario Corsi Scopri il Network Home Info Presentazione Il Nostro Team Network Acquisti per la Pubblica Amministra» ‖ «Pubblico e della Difesa Civile in collaborazione con le principali associazioni in tema di handicap e disabilità, ha definito sia le Linee Guida per la valutazione della sicurezza antincendio nei luoghi di lavoro con presenza di persone disabili, sia i criteri per una corretta evacuazion» ‖ «iva Calendario Corsi Preiscrizione Corsi in Aula e Videoconferenza Preiscrizione Corsi E-Learning Il Network Richiedi Informazioni Download Brochure Generale Brochure Area Formazione Listino Corsi Calendario © 2014 | Arch. Ivan Masciadri | Studio IM-SERVIZITECNICI | P.IVA 05349410968 | C»
- accessibilità/disabilità: «tato no Lezioni 0 Premessa ed Obiettivi Premessa ed Obiettivi L’Organizzazione Mondiale della Sanità (O.M.S.) ha sviluppato un sistema di classificazione della disabilità denominato in sigla ICF – International Classification of Functioning, Disability and Health (Classificazione internazionale del funzionamento, della disabili» ‖ «ndizioni fisiche (disturbo o malattia) valutano le funzioni e strutture corporee (ex menomazione), le attività personali intese come capacità e performance (ex disabilità) e la partecipazione sociale (ex handicap). La classificazione li considera aspetti dinamici e in interazione tra loro, modificabili nel corso della vita di u» ‖ «li, sono risultate 3 milioni e 150 mila (il 5,2% della popolazione). Quasi 1 milione e mezzo di anziani ultra settantacinquenni sono risultati in condizione di disabilità (il 22% della popolazione in quella fascia di età), di cui 1 milione di essi donne. Nell’anno scolastico 2019/2020 gli alunni con disabilità che frequentavano» ‖ «i lavoro sia pubblici, sia privati ai sensi del D.Lgs. 81/08, quindi con una valutazione del rischio e una gestione dell’emergenza che consideri le persone con disabilità e quelle con specifiche necessità in funzione delle condizioni ambientali. Il D.M. 02/09/2021 (Decreto GSA – Gestione Sicurezza Antincendio), uno dei tre Decr»
- allerta: «Abilitazione e Qualificazione Corsi Tecnico – Progettuali Corsi E-Learning Corsi Settore Sanitario Calendario Corsi Preiscrizione Corsi e Seminari in Aula e Videoconferenza Preiscrizione Corsi E-Learning Referenze Contatti +39 02 84 10 80 76» ‖ «9 02 84 10 80 76 info@im-servizitecnici.com Accedi / Registrati Chiamaci al 02.84.10.80.76 Richiedi Informazioni Iscriviti alla Newsletter Download Brochure Elenco Completo Corsi Calendario Corsi Scopri il Network Home Info Presentazione Il N»
- documenti linkati: [SCARICA LA SCHEDA DEL CORSO](https://www.im-servizitecnici.com/wp-content/uploads/2017/09/Corso_C25_soccorso-emergenza-disabili.pdf) · [certificato_alta_formazione_ARCH._IVAN_MASCIADRI_IM-SERVIZI_TECNICI.pdf](https://www.im-servizitecnici.com/wp-content/uploads/2017/09/certificato_alta_formazione_ARCH._IVAN_MASCIADRI_IM-SERVIZI_TECNICI.pdf) · [Brochure Generale](https://www.im-servizitecnici.com/wp-content/uploads/2017/06/Brochure_Generale_IM-ServiziTecnici.pdf) · [Brochure Area Formazione](https://www.im-servizitecnici.com/wp-content/uploads/2017/06/Brochure-Area-Formazione_IM-ServiziTecnici.pdf) · [Listino Corsi](https://www.im-servizitecnici.com/wp-content/uploads/2017/06/Listino_corsi_formazione_IM-ServiziTecnici.pdf) · [Calendario](https://www.im-servizitecnici.com/wp-content/uploads/2017/06/Calendario_Corsi_IM-ServiziTecnici.pdf)

### ENS Ente Nazionale sordi | Comune di Venezia.

`https://www.comune.venezia.it/it/content/citt-tutti-associazionismo-e-volontariato-ens-ente-nazionale-la-protezione-e-lassistenza-dei` · html · da: seme · prof. 0 · 4036 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- accessibilità/disabilità: «ENS Ente Nazionale sordi | Comune di Venezia. Continuando a navigare questo sito acconsenti all'utilizzo dei cookie sul browser come descritto nella nostra Cookie Policy Vai al Conten» ‖ «EnjoyRespectVenezia webcam Portale del turismo "Venezia Unica" Regione Veneto Accedi ai servizi Città di Venezia Seguici su: Home › ENS Ente Nazionale sordi Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp ENS Ente Nazionale sordi Se» ‖ «io 1942 n. 889 l'E.N.S. è stato eretto a ente morale ed ai sensi della legge 21 agosto 1950 n. 698 è stato riconosciuto quale ente morale per la protezione dei Sordi con l'espresso scopo, tra gli altri, di avviare i sordi alla vita sociale, aiutandoli a partecipare all'attività produttiva ed intellettuale, di agvolare nel p» ‖ «collaborare con le competenti Amministrazioni dello Stato, nonché con gli Enti e gli Istituti che hanno per oggetto l'assistenza, l'educazione e l'attività dei sordi, nonché di rappresentare e difendere gli interessi morali, civili, culturali ed economici dei minorati dell'udito e della favella presso le Pubbliche Amministr»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp ENS Ente Nazionale sordi Sede: via Gazzera Alta, 44 Mestre (Ve) Tel 041.54 40 501- 041.54 40 866 fax/dts 041.54 40 5»

### Un seminario per migliorare i soccorsi alle persone sorde - Foto 1 di 11 - Chioggia Notizie

`https://www.chioggianotizie.it/cronaca/2026/09/24/gallery/un-seminario-per-migliorare-i-soccorsi-alle-persone-sorde-404363/` · html · da: C7 esterno q9 · prof. 0 · 3414 car.
- accessibilità/disabilità: «Un seminario per migliorare i soccorsi alle persone sorde - Foto 1 di 11 - Chioggia Notizie Chioggia Notizie Home Diretta Cronaca Multimedia Interviste Servizi Pagina Facebook Pagina Instagram Pagina Youtube» ‖ «Pagina Instagram Pagina Youtube INTERVISTE Innovazione sei in > Chioggia Notizie > Cronaca veneto Un seminario per migliorare i soccorsi alle persone sorde Oltre cinquanta operatori dei vigli del fuoco provenienti dai sette comandi provinciali del Veneto si sono confrontati su comunicazione, accessibilità e gesti» ‖ «rsi le barriere della comunicazione anche nelle situazioni d'emergenza più complesse: è questo l'obiettivo del seminario formativo “L’approccio con le persone sorde”, ospitato oggi presso l’auditorium del Comando dei Vigili del Fuoco di Venezia, nella sede di Mestre. L'incontro, organizzato dalla Direzione Interregionale V» ‖ «tiva degli interventi di soccorso, ma anche per promuovere una cultura dell'inclusione e una maggiore consapevolezza nelle relazioni quotidiane con i cittadini non udenti. A farle eco è stato il Comandante provinciale di Venezia, l'ingegner Alberto Maiolo, che ha ribadito come l'accessibilità e la tutela delle persone con disab»

### Regione Autonoma Friuli Venezia Giulia - Notizie dalla GiuntaRegione Autonoma Friuli Venezia Giulia -

`https://www.regione.fvg.it/rafvg/comunicati/comunicato.act?dir=/rafvg/cms/RAFVG/notiziedallagiunta/&nm=20200811164522002` · html · da: C7 esterno q9 · prof. 0 · 3792 car.
- accessibilità/disabilità: «whatsapp youtube Notizie dalla Giunta HOME Notizie dalla Giunta Dettaglio news 11.08.2020 16:45 Salute: Regione partecipa bando per progetti a favore persone sorde Palmanova, 11 ago - La Regione aderirà al bando dell'Ufficio per le politiche sociali delle persone con disabilità della Presidenza del Consiglio dedicato a» ‖ «della Presidenza del Consiglio dedicato alle persone sorde e ne condividerà la progettualità con l'Ens (Ente nazionale per la protezione e l'assistenza dei sordi). L'obiettivo è quello di promuovere delle azioni volte al superamento delle barriere comunicative e agevolare l'accessibilità delle persone sorde e con ipo» ‖ «tà dell'Amministrazione regionale di partecipare all'avviso pubblico per il finanziamento di progetti afferenti le politiche di inclusione delle persone con disabilità uditiva. L'esponente della Giunta regionale ha evidenziato la necessità di una linea comune per individuare le esigenze e le priorità da inserire nel proget» ‖ «nuto anche il segretario generale dell'Ens che ha spiegato l'iniziativa evidenziando l'opportunità di offrire servizi per le persone con questa tipologia di disabilità favorendo loro una condizione di vita migliore. Una delle possibili proposte da inserire nel progetto, emerse durante l'incontro, riguarderà la messa in camp»
- allerta: «igation la Regione aree tematiche informazioni dalla A alla Z persone e uffici facebook twitter instagram linkedIn whatsapp youtube Notizie dalla Giunta HOME Notizie dalla Giunta Dettaglio news 11.08.2020 16:45 Salute: Regione partecipa band»

### Lis | Comune di Venezia.

`https://www.comune.venezia.it/it/content/lis` · html · da: seme · prof. 0 · 3300 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- accessibilità/disabilità: «Lis | Comune di Venezia. Continuando a navigare questo sito acconsenti all'utilizzo dei cookie sul browser come descritto nella nostra Cookie Policy Vai al Conten» ‖ «Veneto Accedi ai servizi Città di Venezia Seguici su: Home › Biblioteche › LINK › * Bambini e ragazzi › VEZ Junior › Attività › Archivio › Eventi 2021 › Lis Condividi Correlati Lis VEZ junior Mercoledì, 24 Novembre, 2021 Ore: 17.30 PRENOTAZIONE CONCLUSA Chiusura prenotazioni: 24/11/2021 15:00 Letture» ‖ «e Segnate Grazie alla collaborazione con l'Associazione Lisabilità APS verranno proposte delle straordinarie brevi letture per ragazzi che saranno tradotte in LIS (Lingua dei Segni Italiana) per bambine e bambini fra i 7 e i 10 anni che avranno la possibilità di sperimentare loro stessi la LIS tramite delle divertenti at»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Lis - Letture segnate | Comune di Venezia.

`https://www.comune.venezia.it/it/content/lis-letture-segnate` · html · da: seme · prof. 0 · 3259 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- accessibilità/disabilità: «Lis - Letture segnate | Comune di Venezia. Continuando a navigare questo sito acconsenti all'utilizzo dei cookie sul browser come descritto nella nostra Cookie Pol» ‖ «Accedi ai servizi Città di Venezia Seguici su: Home › Biblioteche › LINK › * Bambini e ragazzi › Bettini Junior › Attività › Archivio › Archivio 2021 › Lis - Letture segnate Condividi Correlati Lis - Letture segnate Biblioteca Bettini Junior Mercoledì, 10 Novembre, 2021 Ore: 17.15 Letture Segnate Graz» ‖ «e Segnate Grazie alla collaborazione con l'Associazione Lisabilità APS verranno proposte delle straordinarie brevi letture per ragazzi che saranno tradotte in LIS (Lingua dei Segni Italiana) per bambine e bambini fra i 7 e i 10 anni che avranno la possibilità di sperimentare loro stessi la LIS tramite delle divertenti at»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Letture segnate - LIS | Comune di Venezia.

`https://www.comune.venezia.it/it/content/letture-segnate-1` · html · da: seme · prof. 0 · 3575 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- accessibilità/disabilità: «Letture segnate - LIS | Comune di Venezia. Continuando a navigare questo sito acconsenti all'utilizzo dei cookie sul browser come descritto nella nostra Cookie Policy Vai al Conten» ‖ «Regione Veneto Accedi ai servizi Città di Venezia Seguici su: Home › Cultura › Biblioteche › Iniziative › Archivio Eventi RBV › 2021 › Letture segnate - LIS Condividi Correlati Letture segnate - LIS La Rete Biblioteche Venezia organizza, in collaborazione con l’Associazione Lisabilità, delle straordinarie brevi» ‖ «Lingua dei Segni Italiana). L’evento è indirizzato alla fascia di età fra i 7 e i 10 anni; i partecipanti avranno la possibilità di sperimentare loro stessi la LIS tramite delle divertenti attività ludiche. Bettini Junior mercoledì 10 Novembre ore 17.15 Castello 4704/a - Venezia iscrizioni: 0412747630, bettinijunior@comun»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «le norme sanitarie Anti-Covid vigenti Condividi su Facebook Condividi su Twitter Condividi su Google Plus Condividi su WhatsappCondividi Ultimo aggiornamento: 02/11/2021 ore 17:00 Recapiti e contatti Sede di Venezia Ca' Farsetti San Marco 4136»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [Lido%202021%20LiS.png](https://www.comune.venezia.it/sites/comune.venezia.it/files/cultura/Lido%202021%20LiS.png)

### “Catalonia in Venice, la Venezia che non si vede” | Live - Comune di Venezia

`https://live.comune.venezia.it/it/2025/04/catalonia-venice-la-venezia-che-non-si-vede` · html · da: seme · prof. 0 · 4121 car.
- accessibilità/disabilità: «iennale di Venezia dell’artista catalano Antoni Abad. “La 'Venezia che non si vede' - ha spiegato Abad - mostra Venezia dal punto di vista della percezione dei ciechi, che mappano la città e ci fanno sentire come la vivono". Per raggiungere questo fine, è stata progettata un’applicazione per dispositivi mobili chiamata Blind» ‖ «permette di registrare file sonori che costituiscono la vera e propria mappa di differenti luoghi della città. Frutto di un’elaborazione collettiva di persone non vedenti, ipovedenti e vedenti, e con la collaborazione degli studenti delle due università veneziane e di volontari, la mappa è un insieme di registrazioni sonore che» ‖ «à. Al progetto, che ha avuto il sostegno del Servizio "Città per tutti” del Comune di Venezia, hanno partecipato sessantatre persone composte da una ventina di non vedenti e ipovedenti, cui si aggiungono gli studenti e i volontari del servizio civile che hanno accompagnato i non vedenti in sicurezza durante gli spostamenti neces»
- allerta: «enezia Salta al contenuto principale Citta di Venezia Social menu intestazione Youtube Facebook Instagram Twitter Telegram Sezioni Menu secondario LIVE Streaming Cerca Cerca nel sito Chiudi Navigazione principale ATTIVITÀ ISTITUZIONALI» ‖ «Lido Pellestrina Marghera Chirignago Zelarino Media LIVE Streaming Podcast Accade in città Menu profilo utente ISCRIVITI ALLA NEWSLETTER Accedi Social menu Youtube Facebook Instagram Twitter Telegram Marea Livello attuale: -9 cm 16:50»

### Ondate di calore, rafforzata la rete di assistenza | Live - Comune di Venezia

`https://live.comune.venezia.it/it/2026/06/ondate-di-calore-il-comune-di-venezia-rafforza-la-rete-di-assistenza-e-informazione-la` · html · da: seme · prof. 0 · 8458 car.
- materiali citati: «pestivi, qualificati e realmente vicini ai cittadini”. Per favorire la diffusione delle informazioni utili alla prevenzione, sono già stati distribuiti opuscoli informativi nelle farmacie, negli studi medici e nelle sedi comunali. Molti dei disagi legati alle alte temperature possono essere» ‖ «mune di Venezia e l'Ulss 3 Serenissima, prevede una capillare informazione preventiva alla cittadinanza, grazie alla distribuzione di 8.000 volantini e alcune centinaia di poster, con l'indicazione dei corretti comportamenti che devono essere adottati per difendersi dal caldo. In caso di»
- accessibilità/disabilità: «i aggiuntive durante l’emergenza climatica. “Il caldo non è uguale per tutti: la risposta alle alte temperature varia da persona a persona e, nei soggetti più fragili, può comportare conseguenze anche molto gravi, fino a rappresentare un rischio per la vita - ha evidenziato Federica Boin - Per questo è fondamentale prestare» ‖ «prevenzione è una responsabilità collettiva. Ognuno di noi può dare un contributo concreto, prestando attenzione ai familiari, ai vicini e alle persone sole o fragili, affinché nessuno venga lasciato senza supporto durante i periodi di temperature elevate”. Poi l’appello alla cittadinanza a rafforzare la rete di solidarietà» ‖ «ento di un modello organizzato ed efficiente di servizi sociali, capace di lavorare in rete e in modo integrato, mettendo al centro la tutela delle persone più fragili e garantendo interventi tempestivi, qualificati e realmente vicini ai cittadini”. Per favorire la diffusione delle informazioni utili alla prevenzione, sono g»
- allerta: «enezia Salta al contenuto principale Citta di Venezia Social menu intestazione Youtube Facebook Instagram Twitter Telegram Sezioni Menu secondario LIVE Streaming Cerca Cerca nel sito Chiudi Navigazione principale ATTIVITÀ ISTITUZIONALI» ‖ «Lido Pellestrina Marghera Chirignago Zelarino Media LIVE Streaming Podcast Accade in città Menu profilo utente ISCRIVITI ALLA NEWSLETTER Accedi Social menu Youtube Facebook Instagram Twitter Telegram Marea Livello attuale: -9 cm 16:50»

### Cannaregio: esercitazione tra maltempo e salvaguardia dei tesori artistici | Live - Comune di Venezia

`https://live.comune.venezia.it/it/2026/11/venezia-la-protezione-civile-azione-cannaregio-esercitazione-tra-maltempo-e-salvaguardia` · html · da: seme · prof. 0 · 5096 car.
- accessibilità/disabilità: «la preparazione degli operatori di Protezione Civile, l’efficacia delle procedure e la collaborazione tra le diverse componenti operative. "A Venezia, dove la fragilità del territorio si intreccia con la straordinaria ricchezza del patrimonio storico e artistico, prepararsi significa anche proteggere la memoria e l’identità»
- allerta: «enezia Salta al contenuto principale Citta di Venezia Social menu intestazione Youtube Facebook Instagram Twitter Telegram Sezioni Menu secondario LIVE Streaming Cerca Cerca nel sito Chiudi Navigazione principale ATTIVITÀ ISTITUZIONALI» ‖ «Lido Pellestrina Marghera Chirignago Zelarino Media LIVE Streaming Podcast Accade in città Menu profilo utente ISCRIVITI ALLA NEWSLETTER Accedi Social menu Youtube Facebook Instagram Twitter Telegram Marea Livello attuale: -9 cm 16:50»

### Consigli utili | Comune di Venezia.

`https://www.comune.venezia.it/it/content/consigli-utili` · html · da: seme · prof. 0 · 3926 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj» ‖ «vvisi alla popolazione e aggiornamenti relativi all'evento in corso E' utile tenere a portata di mano: - una radiolina a batterie/a carica manuale - una torcia a batterie / a carica manuale - candele e accendino/fiammiferi Essere consapevoli che in ogni momento e luogo ci si potrebbe t»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Consigli utili Ricorda che la tua protezione dipende soprattutto dalla tua capacità di risposta alla situazione di em»

### La Protezione civile incontra i cittadini | Live - Comune di Venezia

`https://live.comune.venezia.it/it/2026/10/alluvione-strade-come-fiumi-fango-e-detriti-piazza-ferretto-la-protezione-civile-spiega` · html · da: seme · prof. 0 · 4268 car.
- materiali citati: «n gesto di responsabilità e di vicinanza verso il prossimo, oltre cha alla propria città", ha concluso l'assessore. Sul sito internet della campagna di comunicazione https://iononrischio.protezionecivile.it è possibile consultare i materiali informativi sui rischi cui sono sottoposti le comunità e i terr»
- allerta: «enezia Salta al contenuto principale Citta di Venezia Social menu intestazione Youtube Facebook Instagram Twitter Telegram Sezioni Menu secondario LIVE Streaming Cerca Cerca nel sito Chiudi Navigazione principale ATTIVITÀ ISTITUZIONALI» ‖ «Lido Pellestrina Marghera Chirignago Zelarino Media LIVE Streaming Podcast Accade in città Menu profilo utente ISCRIVITI ALLA NEWSLETTER Accedi Social menu Youtube Facebook Instagram Twitter Telegram Marea Livello attuale: -9 cm 16:50»

### Rischio idraulico: servizio di allerta | Comune di Venezia.

`https://www.comune.venezia.it/it/content/rischio-idraulico-servizio-allerta` · html · da: seme · prof. 0 · 4135 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «Rischio idraulico: servizio di allerta | Comune di Venezia. Continuando a navigare questo sito acconsenti all'utilizzo dei cookie sul browser come descritto n» ‖ «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Rischio industriale | Comune di Venezia.

`https://www.comune.venezia.it/it/content/rischio-industriale` · html · da: seme · prof. 0 · 2576 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Rischio industriale Condividi su Facebook Condividi su Twitter Condividi su Google Plus Condividi su WhatsappCondivi»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Biblioteca amministrativa, libri, opuscoli | Comune di Venezia.

`https://www.comune.venezia.it/it/content/biblioteca-amministrativa-libri-opuscoli-0` · html · da: seme · prof. 0 · 5064 car.
- materiali citati: «Biblioteca amministrativa, libri, opuscoli | Comune di Venezia. Continuando a navigare questo sito acconsenti all'utilizzo dei cookie sul browser come descritto nella nostra Cookie P» ‖ «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj» ‖ «Venezia Seguici su: Home › Protocollo Generale e Archivio Generale › Archivio generale › Biblioteca › Biblioteca amministrativa, libri, opuscoli Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Bibliote»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Biblioteca amministrativa, libri, opuscoli Durante l'Ottocento - e precisamente a cominciare dal 1874 - e i primi dec»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Rischio di incidente rilevante di origine industriale | Comune di Venezia.

`https://www.comune.venezia.it/it/content/rischio-incidente-rilevante-origine-industriale` · html · da: seme · prof. 0 · 8594 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Rischio di incidente rilevante di origine industriale Il rischio industriale è un rischio imprevedibile, non c'è modo»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### home | Comune di Venezia.

`https://www.comune.venezia.it/` · html · da: seme · prof. 0 · 3813 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «i Accesso Altri servizi online Anagrafe semplice Anagrafe e stato civile IRIS, manutenzione urbana Altri servizi online Notifiche rischio idraulico Altri servizi online Imposta di soggiorno Tributi Sanzioni amministrative Pagamenti Sportello del t»

### Area Download e Moduli | Comune di Venezia.

`https://www.comune.venezia.it/it/content/area-download-e-moduli` · html · da: seme · prof. 0 · 5174 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj» ‖ «witter Condividi su Facebook Condividi su Whatsapp Area Download e Moduli In questa sezione si mettono a disposizione alcune risorse come opuscoli informativi, il testo e la cartografia relativi al Piano Comunale di Protezione Civile, ecc... Modulo privacy per raccolta segnalazioni di» ‖ «cleari Con Decreto del Prefetto di Venezia, è stato approvato il Piano Provinciale per la gestione delle emergenze radiologiche e nucleari. Opuscolo Piano Provinciale per le emergenze radiologiche e nucleari (formato pdf) Rischio industriale Piano di Emergenza Esterna: Polo industriale d»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Area Download e Moduli In questa sezione si mettono a disposizione alcune risorse come opuscoli informativi, il testo»
- documenti linkati: [Informativa sul trattamento dei dati personali](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/signed_INFORMATIVA_Richiesta_segnalazioni_e_contributi_rev._2026.pdf) · [Modulo di iscrizione](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Modulo%20Iscrizione_2026.pdf) · [Modulo di iscrizione](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Modulo%20Iscrizione_OPEN_2026.pdf) · [Regolamento del Servizio comunale di Protezione Civile](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Delibera%2015%20del%2015%20febbraio%202012_Approvazione%20Nuovo%20Regolamento.pdf) · [Delibera istitutiva del Servizio Comunale di Protezione Civile](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Delibera%20141_1997.pdf) · [Opuscolo Piano Provinciale per le emergenze radiologiche e nucleari](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Opuscolo_Prefettura.pdf) · [Cliccare qui per scaricare il P.E.E.](https://www.comune.venezia.it/sites/comune.venezia.it/files/protezione_civile/PEE_Porto_Marghera_pubblico_2021.pdf) · [Cliccare qui per scaricare la scheda per i residenti](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_residenti.pdf) · [Cliccare qui per scaricare la scheda per le attività produttive](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_ditte.pdf) · [Modulo di richiesta di allaccio alla rete idrica antincendio (.pdf editabile)](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/RICHIESTA%20OPEN%202024.pdf) · [Modulo di richiesta preventivo e di fornitura del servizio antincendio](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Richiesta%20preventivo%20per%20rete%20antincendio%20VE_93.pdf) · [Tabella prezzi](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/prezzi.pdf)

### Prevenzione in Comune di Venezia | Comune di Venezia.

`https://www.comune.venezia.it/it/content/prevenzione-comune-venezia` · html · da: seme · prof. 0 · 5062 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj» ‖ «nformazione, anche con la collaborazione di altre istituzioni e associazioni. A questo scopo sono stati prodotti nel corso degli anni, vari opuscoli che sono stati distribuiti poi alla popolazione sui vari rischi che interessano il territorio comunale (rischio industriale, rischio idraul»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Prevenzione in Comune di Venezia Sono diverse le iniziative intraprese dal Comune di Venezia che rientrano tra le att»

### Profilo utente | Comune di Venezia.

`https://www.comune.venezia.it/it/user/login?destination=node/1210` · html · da: seme · prof. 0 · 2667 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di»

### Protezione Civile | Comune di Venezia.

`https://www.comune.venezia.it/it/protezionecivile` · html · da: seme · prof. 0 · 6756 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Protezione Civile La Protezione Civile tutela la vita, l’integrità fisica, i beni, gli insediamenti, gli animali e l'»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [Cliccare qui per scaricare il P.E.E.](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%20Porto%20Marghera.pdf) · [Cliccare qui per scaricare la scheda per i residenti](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_residenti.pdf) · [Cliccare qui per s](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_ditte.pdf) · [caricare la scheda per le attività produttive](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_ditte.pdf) · [Visualizza qui la posizione degli stabilimenti, cliccando qui](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T17F01_STABILIMENTI%20RIFIUTI%20PEE.pdf)

### Cartografia del Piano Comunale di Protezione Civile | Comune di Venezia.

`https://www.comune.venezia.it/it/content/cartografia-piano-comunale-protezione-civile` · html · da: seme · prof. 0 · 4523 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Cartografia del Piano Comunale di Protezione Civile Di seguito è riportata la cartografia del Piano Comunale di Prote»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [Tavola 1 - Permeabilità (scala 1:25.000) (890 KB) - Terraferma](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T01F01_PERMEABILITA.pdf) · [Tavola 1 - Permeabilità (scala 1:25.000) (660 KB) - Venezia e Isole](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T01F02_PERMEABILITA.pdf) · [Tavola 2 - Geomorfologia (scala 1:25.000) (1.5 KB)-Terraferma](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T02F01_GEOMORFOLOGIA.pdf) · [Tavola 2 - Geomorfologia (scala 1:25.000) (1 KB)-Venezia e Isole](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T02F02_GEOMORFOLOGIA.pdf) · [Tavola 3 - Microrilievo (scala 1:25.000) (1.5 KB)-Terraferma](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T03F01_MICRORILIEVO.pdf) · [Tavola 3 - Microrilievo (scala 1:25.000) (788 KB)-Venezia e Isole](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T03F02_MICRORILIEVO.pdf) · [Tavola 4 - Idrografia (scala 1:25.000) (1260 KB)](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T04F00_RETE_IDROGRAFICA.pdf) · [Tavola 5 - Metodi di allertamento (scala 1:25.000) (1.200 KB)- Terraferma](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T05F01_METODI_DI_ALLERTAMENTO.pdf) · [Tavola 5 - Metodi di allertamento (scala 1:25.000) (790 KB) -Venezia e Isole](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T05F02_METODI_DI_ALLERTAMENTO.pdf) · [Tavola 11 - Risorse attive (scala 1:15.000) (1076 KB) -Terraferma](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T11F01_RISORSE%20ATTIVE.jpeg) · [Tavola 11 - Risorse attive (scala 1:15.000) (772 KB) - Venezia e Isole](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T11F02_RISORSE%20ATTIVE.pdf)

### Cartografia del Piano di Protezione civile - Opere infrastrutturali strategiche | Comune di Venezia.

`https://www.comune.venezia.it/it/content/cartografia-piano-protezione-civile-opere-infrastrutturali-strategiche` · html · da: seme · prof. 0 · 3297 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Cartografia del Piano di Protezione civile - Opere infrastrutturali strategiche Cartografia allegata al Piano comunal»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [Tavola 8 - Opere infrastrutturali strategiche, Foglio 1 (1409 KB).](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T08F01_OPERE%20INFRASTRUTTURALI%20STRATEGICHE.pdf) · [T](https://www.comune.venezia.it/sites/comune.venezia.it/files/immagini/08_OPERE%20INFRASTRUTTURALI%20STRATEGICHE_F02.jpg) · [avola 8 - Opere infrastrutturali strategiche, Foglio 2 1051 kb).](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T08F02_OPERE%20INFRASTRUTTURALI%20STRATEGICHE.pdf) · [Tavola 8 - Opere infrastrutturali strategiche, Foglio 3 (1243 KB).](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T08F03_OPERE%20INFRASTRUTTURALI%20STRATEGICHE.pdf) · [Tavola 8 - Opere infrastrutturali strategiche, Foglio 4 (1243 kB).](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T08F04_OPERE%20INFRASTRUTTURALI%20STRATEGICHE.pdf) · [Tavola 8 - Opere infrastrutturali strategiche, Foglio 5 (690 KB).](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T08F05_OPERE%20INFRASTRUTTURALI%20STRATEGICHE.pdf) · [Tavola 8 - Opere infrastrutturali strategiche, Foglio 6 (609 KB).](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T08F06_OPERE%20INFRASTRUTTURALI%20STRATEGICHE.pdf)

### Protezione Civile | Comune di Venezia.

`https://www.comune.venezia.it/it/content/protezione-civile-0` · html · da: seme · prof. 0 · 6756 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Protezione Civile La Protezione Civile tutela la vita, l’integrità fisica, i beni, gli insediamenti, gli animali e l'»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [Cliccare qui per scaricare il P.E.E.](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%20Porto%20Marghera.pdf) · [Cliccare qui per scaricare la scheda per i residenti](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_residenti.pdf) · [Cliccare qui per s](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_ditte.pdf) · [caricare la scheda per le attività produttive](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_ditte.pdf) · [Visualizza qui la posizione degli stabilimenti, cliccando qui](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T17F01_STABILIMENTI%20RIFIUTI%20PEE.pdf)

### Protezione civile | Comune di Venezia.

`https://www.comune.venezia.it/it/content/protezione-civile` · html · da: seme · prof. 0 · 2570 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Protezione civile Condividi su Facebook Condividi su Twitter Condividi su Google Plus Condividi su WhatsappCondividi»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Terremoto | Comune di Venezia.

`https://www.comune.venezia.it/it/content/comune-protezione-civile-linstancabile-difesa-la-gestione-dellemergenza-eventi-sismici` · html · da: seme · prof. 0 · 6952 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Terremoto Cosa fa la Protezione Civile Visto che non è possibile prevedere data ed intensità di un evento sismico, pe»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### La Protezione Civile a Venezia | Comune di Venezia.

`https://www.comune.venezia.it/it/content/la-protezione-civile-comune-venezia` · html · da: seme · prof. 0 · 6019 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp La Protezione Civile a Venezia Come è organizzata la Protezione Civile in Comune di Venezia ? La Protezione Civile de»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Post emergenza | Comune di Venezia.

`https://www.comune.venezia.it/it/content/post-emergenza` · html · da: seme · prof. 0 · 4666 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Post emergenza Cosa si intende per "post emergenza" o "superamento dell'emergenza" in Protezione Civile ? Dopo le att»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Il Rischio Industriale | Comune di Venezia.

`https://www.comune.venezia.it/it/content/il-rischio-industriale` · html · da: seme · prof. 0 · 9432 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Il Rischio Industriale Il rischio industriale è un rischio imprevedibile, non c'è modo di prevedere quando accadrà e»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [Clicca qui per scaricare la scheda informativa sul rischio industriale](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_residenti.pdf)

### Protezione Civile | Comune di Venezia.

`https://www.comune.venezia.it/protezionecivile` · html · da: seme · prof. 0 · 6756 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Protezione Civile La Protezione Civile tutela la vita, l’integrità fisica, i beni, gli insediamenti, gli animali e l'»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [Cliccare qui per scaricare il P.E.E.](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%20Porto%20Marghera.pdf) · [Cliccare qui per scaricare la scheda per i residenti](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_residenti.pdf) · [Cliccare qui per s](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_ditte.pdf) · [caricare la scheda per le attività produttive](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_ditte.pdf) · [Visualizza qui la posizione degli stabilimenti, cliccando qui](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T17F01_STABILIMENTI%20RIFIUTI%20PEE.pdf)

### Profilo utente | Comune di Venezia.

`https://www.comune.venezia.it/it/user/login?destination=node/3477` · html · da: seme · prof. 0 · 2667 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di»

### Piano comunale di protezione civile: resilienza, resistenza, inclusione | Comune di Venezia.

`https://www.comune.venezia.it/it/content/piano-comunale-protezione-civile-resilienza-resistenza-inclusione` · html · da: seme · prof. 0 · 4205 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Piano comunale di protezione civile: resilienza, resistenza, inclusione Programma cui fa capo il progetto: La cura de»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [Esercitazione%202019_Tutela%20BBCC.jpg](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Servizio_Civile/Esercitazione%202019_Tutela%20BBCC.jpg) · [All.1_Piano comunale di Protezione Civile.pdf](https://www.comune.venezia.it/sites/comune.venezia.it/files/page/files/All.1_Piano%20comunale%20di%20Protezione%20Civile.pdf)

### Contatti | Comune di Venezia.

`https://www.comune.venezia.it/it/content/xxx` · html · da: seme · prof. 0 · 3955 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Contatti Area Polizia Locale e Sicurezza del Territorio Direttore: Dott. Marco Agostini Settore Protezione Civile, Ri»

### Cartografia del Piano Comunale di Protezione Civile. Aree di emergenza | Comune di Venezia.

`https://www.comune.venezia.it/it/content/aree-emergenza` · html · da: seme · prof. 0 · 3142 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Cartografia del Piano Comunale di Protezione Civile. Aree di emergenza Cartografia allegata al Piano Comunale di Prot»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [Tavola 6 - Aree di emergenza, Foglio 1 (1.200 KB)](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T06F01_AREE%20EMERGENZA24.pdf) · [Tavola 6 - Aree di emergenza, Foglio 2 (936 kB)](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T06F02_AREE%20EMERGENZA.pdf) · [Tavola 6 - Aree di emergenza, Foglio 3 (1099 KB)](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T06F03_AREE%20EMERGENZA.pdf) · [Tavola 6 - Aree di emergenza, Foglio 4 (899 KB)](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T06F04_AREE%20EMERGENZA.pdf) · [Tavola 6 - Aree di emergenza, Foglio 5 (635 KB)](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T06F05_AREE%20EMERGENZA.pdf) · [Tavola 6 - Aree di emergenza, Foglio 6 (587 KB)](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T06F06_AREE%20EMERGENZA.pdf)

### Piano Comunale di Protezione Civile | Comune di Venezia.

`https://www.comune.venezia.it/it/content/piano-comunale-protezione-civile-revisione` · html · da: seme · prof. 0 · 6567 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Piano Comunale di Protezione Civile Relazione del Piano Comunale di Protezione Civile Allegati Allegato 1 - Appendice»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [Piano Comunale di Protezione Civile](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/36_2026_Piano%202025.pdf) · [Appendice normativa](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Allegato_1_Normativa_22_5.pdf) · [Quadro demografico](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Allegato_2_Quadro%20Demografico.pdf) · [Stabilimenti a rischio di incidente rilevante](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Allegato_3_%20Aziende%20Seveso.pdf) · [Piano di Emergenza Esterna (P.E.E.) relativo ai rischi industriali di Porto Marghera](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Allegato_4_PEE_Porto_Marghera.pdf) · [Procedure di attivazione del sistema comunale di Protezione Civile](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Allegato_5_Procedure_operative.pdf) · [Mezzi e attrezzature del sistema comunale di Protezione Civile](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Allegato_6_Mezzi_attrezzature_PER_PUBBLICO.pdf) · [Aree e Centri di accoglienza](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Allegato_7_Aree%20e%20centri%20di%20asistenza.pdf) · [elenco degli impianti](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Allegato_8_%20PEE_rifiuti.pdf) · [AGSM AIM spa](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/AGSM%20AIM%20spa%20PEE%202023_pubblico.pdf) · [Busolin](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Busolin%20PEE%202023_pubblico.pdf)

### 6 - piano comunale | Comune di Venezia.

`https://www.comune.venezia.it/it/content/6-piano-comunale` · html · da: seme · prof. 0 · 4986 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp 6 - piano comunale Attività Il progetto ha fondamentalmente due obiettivi: - 1. tenere aggiornato il Piano comunale»

### Servizi di allertamento | Comune di Venezia.

`https://www.comune.venezia.it/it/content/servizi-allertamento` · html · da: seme · prof. 0 · 5673 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «Servizi di allertamento | Comune di Venezia. Continuando a navigare questo sito acconsenti all'utilizzo dei cookie sul browser come descritto n» ‖ «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Cerca | Comune di Venezia.

`https://www.comune.venezia.it/it/search/node/allertamento%20maree` · html · da: seme · prof. 0 · 6032 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «ish French German Arabic Russian Japanese Chinese, Simplified Korean Portuguese, International Sirene allertamento acqua alta ... segnalazione via SMS. Un nuovo e migliore impianto di allertamento per la città L'introduzione di nu»

### Servizio informativo sul rischio industriale - S.I.M.A.G.E. | Comune di Venezia.

`https://www.comune.venezia.it/it/content/servizio-informativo-sul-rischio-industriale-simage` · html · da: seme · prof. 0 · 4068 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj» ‖ «fono sul quale si desidera ricevere l’sms informativo. Si precisa che la modalità di iscrizione, attraverso il sito dedicato, indicata nell'opuscolo Rischio Industriale edizione 2012, non è più attiva. N.B.: Chi è già iscritto al servizio informativo via sms non dovrà re-iscriversi, perc»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Servizio informativo sul rischio industriale - S.I.M.A.G.E. Il S.I.M.A.G.E. - Sistema Integrato per il Monitoraggio A»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Notifiche rischio idraulico | Comune di Venezia.

`https://www.comune.venezia.it/it/content/notifiche-rischio-idraulico` · html · da: seme · prof. 0 · 3026 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «Notifiche rischio idraulico | Comune di Venezia. Continuando a navigare questo sito acconsenti all'utilizzo dei cookie sul brow» ‖ «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Incendi boschivi | Comune di Venezia.

`https://www.comune.venezia.it/it/content/incendi-boschivi` · html · da: seme · prof. 0 · 6782 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Incendi boschivi La Regione del Veneto ha organizzato il proprio sistema antincendi boschivi (AIB) puntando su due co»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Prevenzione | Comune di Venezia.

`https://www.comune.venezia.it/it/content/protezione-civile-prevenzione` · html · da: seme · prof. 0 · 4279 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Prevenzione Cosa si intende con "prevenzione" in Protezione Civile ? Prevenzione in Protezione Civile significa svolg»

### Rete idrica antincendio di Venezia e Burano | Comune di Venezia.

`https://www.comune.venezia.it/it/content/rete-idrica-antincendio-venezia-e-burano` · html · da: seme · prof. 0 · 11716 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Rete idrica antincendio di Venezia e Burano Cos'è la rete antincendio ? E' un reticolo di condotte che alimenta un in»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [Clicca qui per vedere e scaricare la planimetria](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Tav01_RETEANTINCENDIO_VENEZIA_BURANO_3_3_2025.pdf)

### I rischi del territorio | Comune di Venezia.

`https://www.comune.venezia.it/it/content/i-rischi-territorio` · html · da: seme · prof. 0 · 5458 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp I rischi del territorio Cosa s'intende per rischio? Il rischio è la possibilità che un fenomeno di origine naturale o»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Protezione Civile - PEC | Comune di Venezia.

`https://www.comune.venezia.it/it/content/protezione-civile-pec` · html · da: seme · prof. 0 · 2890 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Protezione Civile - PEC A questo indirizzo PEC: protezionecivile.centromaree@pec.comune.venezia.it è possibile richie»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Protezione Civile | Comune di Venezia.

`https://www.comune.venezia.it/it/protezionecivile` · html · da: seme · prof. 0 · 6756 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Protezione Civile La Protezione Civile tutela la vita, l’integrità fisica, i beni, gli insediamenti, gli animali e l'»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [Cliccare qui per scaricare il P.E.E.](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%20Porto%20Marghera.pdf) · [Cliccare qui per scaricare la scheda per i residenti](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_residenti.pdf) · [Cliccare qui per s](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_ditte.pdf) · [caricare la scheda per le attività produttive](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_ditte.pdf) · [Visualizza qui la posizione degli stabilimenti, cliccando qui](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T17F01_STABILIMENTI%20RIFIUTI%20PEE.pdf)

### 6.Protezione civile e salvaguardia dei beni culturali | Comune di Venezia.

`https://www.comune.venezia.it/it/content/6protezione-civile-e-salvaguardia-dei-beni-culturali` · html · da: seme · prof. 0 · 4107 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj» ‖ «041 274 9001 servizio.civile@comune.venezia.it Documenti Allegati 6. Protezione civile_allegato 2 Descrizione progetto Protezione civile_Brochure Condividi su Facebook Condividi su Twitter Condividi su Google Plus Condividi su WhatsappCondividi Ultimo aggiornamento: 22/08/2023 ore»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp 6.Protezione civile e salvaguardia dei beni culturali Protezione Civile Posti disponibili:2 Effettuare una verifica»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [6. Protezione civile_allegato 2 Descrizione progetto](https://www.comune.venezia.it/sites/comune.venezia.it/files/page/files/6-Protezione%20Civile%20%28allegato%202%29.pdf) · [Protezione civile_Brochure](https://www.comune.venezia.it/sites/comune.venezia.it/files/page/files/6.18.pdf)

### Polizia locale, sicurezza, protezione civile e volontariato | Comune di Venezia.

`https://www.comune.venezia.it/it/content/polizia-municipale-sicurezza-protezione-civile-e-volontariato` · html · da: seme · prof. 0 · 2860 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Polizia locale, sicurezza, protezione civile e volontariato Puoi trovare i regolamenti di Polizia locale, sicurezza,»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Servizio di informazione per i livelli di allerta del PM10 (TELEGRAM) | Comune di Venezia.

`https://www.comune.venezia.it/it/content/servizio-telegram-i-livelli-allerta-pm10` · html · da: seme · prof. 0 · 4579 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj» ‖ «enetoBot sono disponibili inoltre le informazioni sulle allerte attive in tutte le Province del Veneto e nei relativi Comuni. Visualizza il tutorial per l'utilizzo del BOT di Telegram Si ringrazia ARPAV e il Comune di Padova per l'attivazione di questo utile servizio disponibile per tutt»
- allerta: «Servizio di informazione per i livelli di allerta del PM10 (TELEGRAM) | Comune di Venezia. Continuando a navigare questo sito acconsenti all'utilizzo dei cookie sul brow» ‖ «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### "Io non rischio", la Protezione Civile in piazza Ferretto sabato 10 ottobre | Live - Comune di Venezia

`https://live.comune.venezia.it/it/2026/10/protezione-civile-sabato-10-ottobre-torna-piazza-ferretto-la-campagna-di-comunicazione-io` · html · da: https://live.comune.venezia.it/it/2026/10/alluvione-strade-come-fiumi-fango-e-detriti-piaz · prof. 1 · 4935 car.
- materiali citati: «eme ai volontari che sabato saranno in Piazza Ferretto per incontrare la cittadinanza. Anche quest’anno il Comune di Venezia partecipa alla campagna di comunicazione, che sarà dedicata in particolare al rischio alluvione, con informazioni su cosa sapere e cosa fare prima, durante e dopo l’emergenza e sul» ‖ «dianamente al servizio della comunità e rendono possibile anche questa importante iniziativa di sensibilizzazione”. Sul sito internet della campagna di comunicazione https://iononrischio.protezionecivile.it è possibile consultare i materiali informativi su cosa sapere e cosa fare prima, durante e dopo un»
- allerta: «enezia Salta al contenuto principale Citta di Venezia Social menu intestazione Youtube Facebook Instagram Twitter Telegram Sezioni Menu secondario LIVE Streaming Cerca Cerca nel sito Chiudi Navigazione principale ATTIVITÀ ISTITUZIONALI» ‖ «Lido Pellestrina Marghera Chirignago Zelarino Media LIVE Streaming Podcast Accade in città Menu profilo utente ISCRIVITI ALLA NEWSLETTER Accedi Social menu Youtube Facebook Instagram Twitter Telegram Marea Livello attuale: -9 cm 16:50»

### Rischio idraulico: servizio di allerta | Comune di Venezia.

`https://www.comune.venezia.it/content/rischio-idraulico-servizio-allerta` · html · da: https://www.comune.venezia.it/it/content/prevenzione-comune-venezia · prof. 1 · 4135 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «Rischio idraulico: servizio di allerta | Comune di Venezia. Continuando a navigare questo sito acconsenti all'utilizzo dei cookie sul browser come descritto n» ‖ «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Rischio Idraulico | Comune di Venezia.

`https://www.comune.venezia.it/it/content/rischio-idraulico` · html · da: https://www.comune.venezia.it/it/content/i-rischi-territorio · prof. 1 · 6729 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Rischio Idraulico Cosa fa la Protezione Civile Essendo il rischio idraulico direttamente correlato alle precipitazion»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Rischio Idropotabile | Comune di Venezia.

`https://www.comune.venezia.it/it/content/rischio-idropotabile` · html · da: https://www.comune.venezia.it/it/content/i-rischi-territorio · prof. 1 · 5043 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj» ‖ «avità ed in accordo con Prefettura, Regione e Provincia, dovrà essere diramato il messaggio per invitare la popolazione a non usare l'acqua distribuita dalla rete idrica. Saranno inoltre attivate le procedure per l'organizzazione della distribuzione di acqua potabile per la popolazione, con»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Rischio Idropotabile Cosa fa la Protezione Civile Al manifestarsi dell'evento, qualora l'intensità del fenomeno sia t»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Casa allagata: cerca di proteggerti dai rischi | Comune di Venezia.

`https://www.comune.venezia.it/it/content/casa-allagata-proteggiti-dai-rischi` · html · da: https://www.comune.venezia.it/it/content/consigli-utili · prof. 1 · 8300 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Casa allagata: cerca di proteggerti dai rischi Anche nella normale vita di tutti i giorni è molto importante adottare»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### "Io non rischio", la Protezione Civile in piazza Ferretto sabato 10 ottobre | Live - Comune di Venezia

`https://live.comune.venezia.it/it/2026/10/io-non-rischio-la-protezione-civile-piazza-ferretto-sabato-10-ottobre` · html · da: https://live.comune.venezia.it/it/2026/10/alluvione-strade-come-fiumi-fango-e-detriti-piaz · prof. 1 · 3803 car.
- materiali citati: «le che sabato 10 ottobre farà tappa a Mestre, in Piazza Ferretto, dalle ore 9 alle 19. Anche quest’anno il Comune di Venezia partecipa alla campagna di comunicazione, che sarà dedicata in particolare al rischio alluvione, con informazioni su cosa sapere e cosa fare prima, durante e dopo l’emergenza e sul» ‖ «contribuendo a diffondere la cultura della prevenzione attraverso un’informazione semplice, diretta e accessibile. Sul sito internet della campagna di comunicazione https://iononrischio.protezionecivile.it è possibile consultare i materiali informativi su cosa sapere e cosa fare prima, durante e dopo un»
- allerta: «enezia Salta al contenuto principale Citta di Venezia Social menu intestazione Youtube Facebook Instagram Twitter Telegram Sezioni Menu secondario LIVE Streaming Cerca Cerca nel sito Chiudi Navigazione principale ATTIVITÀ ISTITUZIONALI» ‖ «Lido Pellestrina Marghera Chirignago Zelarino Media LIVE Streaming Podcast Accade in città Menu profilo utente ISCRIVITI ALLA NEWSLETTER Accedi Social menu Youtube Facebook Instagram Twitter Telegram Marea Livello attuale: -9 cm 16:50»

### Notifiche rischio idraulico | Comune di Venezia.

`https://www.comune.venezia.it/content/notifiche-rischio-idraulico` · html · da: https://www.comune.venezia.it/it/content/rischio-idraulico-servizio-allerta · prof. 1 · 3026 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «Notifiche rischio idraulico | Comune di Venezia. Continuando a navigare questo sito acconsenti all'utilizzo dei cookie sul brow» ‖ «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Cartografia Nevicate e Gelate Eccezionali | Comune di Venezia.

`https://www.comune.venezia.it/node/3616` · html · da: https://www.comune.venezia.it/it/content/rischio-incidente-rilevante-origine-industriale · prof. 1 · 3273 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Cartografia Nevicate e Gelate Eccezionali Le mappe pubblicate di seguito sono state aggiornate a novembre 2025. Tavol»
- documenti linkati: [Tavola 13 A Foglio 01 - Percorsi carrabili in Terraferma](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T13AF01_RISCHIO%20NEVE%20VIABILITA%20CARRABILE%20TERRAFERMA.jpeg) · [Tavola 13 A Foglio 01 - Percorsi carrabili in Terraferma (alta definizione)](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T13AF01_RISCHIO%20NEVE%20VIABILITA%20CARRABILE%20TERRAFERMA.pdf) · [Tavola 13 Foglio 02 - Percorsi primari e secondari carrabili e pedonali in Venezia centro storico e ](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T13BF02_Rischio%20neve%20CS_Isole.jpeg) · [Tavola 13 Foglio 02 - Percorsi primari e secondari carrabili e pedonali in Venezia centro storico e ](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T13BF02_Rischio%20neve%20CS_Isole.pdf) · [Tavola 13 B Foglio 01 – Percorsi primari e secondari pedonali terraferma](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T13BF01_RISCHIO%20NEVE%20VIABILITA%20PEDONALE%20TERRAFERMA.jpeg) · [Tavola 13 B Foglio 01 – Percorsi primari e secondari pedonali terraferma (alta definizione)](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/T13BF01_RISCHIO%20NEVE%20VIABILITA%20PEDONALE%20TERRAFERMA.pdf) · [Elenco vie carrabili terraferma](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/all.%202%20-%20Percorsi%20SPAZZANEVE%20-%202025-2026.pdf)

### Piani di Emergenza Esterna | Comune di Venezia.

`https://www.comune.venezia.it/it/content/piani-emergenza-esterna-dicembre-2023` · html · da: https://www.comune.venezia.it/it/content/area-download-e-moduli · prof. 1 · 3287 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Piani di Emergenza Esterna Azienda AGSM AIM S.p.A. Busolin srl Colombara srl CONEPO SERVIZI Soc. Coop a r.l. Dani srl»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [Azienda AGSM AIM S.p.A.](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%202023_AGSM%20AIM%20spa_pubblico.pdf) · [Busolin srl](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%202023_Busolin_pubblico.pdf) · [Colombara srl](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%202023_Colombara%20srl_pubblico.pdf) · [CONEPO SERVIZI Soc. Coop a r.l.](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%202023_Conepo_pubblico.pdf) · [Dani srl](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%202023_Dani_pubblico.pdf) · [ECO+ECO Srl - sede Riciclo](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%202023_ECO%2BECO%20sede%20Riciclo_pubblico.pdf) · [ECO+ECO Srl - sede Valorizza](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%202023_Eco%2BEco%20sede%20Valorizza_pubblico.pdf) · [F.lli Artuso Group srl](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%202023_F.lli%20Artuso_pubblico.pdf) · [Guardie ai Fuochi del Porto di Venezia](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%202023_Guardie%20ai%20Fuochi_pubblico.pdf) · [Il Grillo soc. coop sociale](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%202023_Il%20Grillo_pubblico.pdf) · [In’s Mercato Spa](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/PEE%202023_Ins%20Mercato_pubblico.pdf)

### Rete idrica antincendio di Venezia e Burano | Comune di Venezia.

`https://www.comune.venezia.it/node/1208` · html · da: https://www.comune.venezia.it/it/content/prevenzione-comune-venezia · prof. 1 · 11716 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Rete idrica antincendio di Venezia e Burano Cos'è la rete antincendio ? E' un reticolo di condotte che alimenta un in»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf) · [Clicca qui per vedere e scaricare la planimetria](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Tav01_RETEANTINCENDIO_VENEZIA_BURANO_3_3_2025.pdf)

### Area Download e Moduli | Comune di Venezia.

`https://www.comune.venezia.it/content/area-download-e-moduli` · html · da: https://www.comune.venezia.it/it/content/prevenzione-comune-venezia · prof. 1 · 5174 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj» ‖ «witter Condividi su Facebook Condividi su Whatsapp Area Download e Moduli In questa sezione si mettono a disposizione alcune risorse come opuscoli informativi, il testo e la cartografia relativi al Piano Comunale di Protezione Civile, ecc... Modulo privacy per raccolta segnalazioni di» ‖ «cleari Con Decreto del Prefetto di Venezia, è stato approvato il Piano Provinciale per la gestione delle emergenze radiologiche e nucleari. Opuscolo Piano Provinciale per le emergenze radiologiche e nucleari (formato pdf) Rischio industriale Piano di Emergenza Esterna: Polo industriale d»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Area Download e Moduli In questa sezione si mettono a disposizione alcune risorse come opuscoli informativi, il testo»
- documenti linkati: [Informativa sul trattamento dei dati personali](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/signed_INFORMATIVA_Richiesta_segnalazioni_e_contributi_rev._2026.pdf) · [Modulo di iscrizione](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Modulo%20Iscrizione_2026.pdf) · [Modulo di iscrizione](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Modulo%20Iscrizione_OPEN_2026.pdf) · [Regolamento del Servizio comunale di Protezione Civile](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Delibera%2015%20del%2015%20febbraio%202012_Approvazione%20Nuovo%20Regolamento.pdf) · [Delibera istitutiva del Servizio Comunale di Protezione Civile](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Delibera%20141_1997.pdf) · [Opuscolo Piano Provinciale per le emergenze radiologiche e nucleari](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Opuscolo_Prefettura.pdf) · [Cliccare qui per scaricare il P.E.E.](https://www.comune.venezia.it/sites/comune.venezia.it/files/protezione_civile/PEE_Porto_Marghera_pubblico_2021.pdf) · [Cliccare qui per scaricare la scheda per i residenti](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_residenti.pdf) · [Cliccare qui per scaricare la scheda per le attività produttive](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_ditte.pdf) · [Modulo di richiesta di allaccio alla rete idrica antincendio (.pdf editabile)](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/RICHIESTA%20OPEN%202024.pdf) · [Modulo di richiesta preventivo e di fornitura del servizio antincendio](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Richiesta%20preventivo%20per%20rete%20antincendio%20VE_93.pdf) · [Tabella prezzi](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/prezzi.pdf)

### Prevenzione | Comune di Venezia.

`https://www.comune.venezia.it/node/1195` · html · da: https://www.comune.venezia.it/it/protezionecivile · prof. 1 · 4279 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Prevenzione Cosa si intende con "prevenzione" in Protezione Civile ? Prevenzione in Protezione Civile significa svolg»

### Rischio idraulico: servizio di allerta | Comune di Venezia.

`https://www.comune.venezia.it/content/rischio-idraulico-servizio-allerta#main` · html · da: http://www.comune.venezia.it/content/rischio-idraulico-servizio-allerta · prof. 2 · 4135 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «Rischio idraulico: servizio di allerta | Comune di Venezia. Continuando a navigare questo sito acconsenti all'utilizzo dei cookie sul browser come descritto n» ‖ «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Rischio idraulico: servizio di allerta | Comune di Venezia.

`https://www.comune.venezia.it/it/content/rischio-idraulico-servizio-allerta` · html · da: https://www.comune.venezia.it/it/content/rischio-idraulico · prof. 2 · 4135 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «Rischio idraulico: servizio di allerta | Comune di Venezia. Continuando a navigare questo sito acconsenti all'utilizzo dei cookie sul browser come descritto n» ‖ «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

### Rischio Idraulico a Venezia | Comune di Venezia.

`https://www.comune.venezia.it/it/content/rischio-idraulico-venezia` · html · da: https://www.comune.venezia.it/it/content/rischio-idraulico · prof. 2 · 8058 car.
- materiali citati: «abilità Opere pubbliche Urbanistica e territorio Patrimonio Edilizia Tributi Associazionismo Diritti tutela e istituti della partecipazione Manuale di gestione dei Documenti Per l'Impresa Sportello Cinema Edilizia Sviluppo economico SUAP -imprese Per i Visitatori Benvenuti a Venezia Enj»
- allerta: «regolamenti Bandi avvisi e concorsi Gare di appalto ed avvisi Bilanci e indicatori Amministrazione Trasparente Atti di notifica Società partecipate Polizia municipale Centro Maree Demanio Marittimo URP Ufficio Relazioni con il Pubblico Europe Di» ‖ «Condividi sui social network Condividi Condividi su Facebook Condividi su Twitter Condividi su Facebook Condividi su Whatsapp Rischio Idraulico a Venezia Il rischio idraulico nel territorio comunale di Venezia si verifica con precipitazioni ch»
- documenti linkati: [Manuale di gestione dei Documenti](http://test.comune.venezia.it/sites/comune.venezia.it/files/page/files/Manuale_di_gestione_dei_documenti_small.pdf)

Pagine aperte senza segnali né documenti:

- Presentato il nuovo Piano comunale di Protezione Civile | Live - Comune di Venezia — `https://live.comune.venezia.it/it/2025/11/presentato-il-nuovo-piano-comunale-di-protezione-civile`
- Protezione civile - diretta streaming | Live - Comune di Venezia — `https://live.comune.venezia.it/it/streaming-protezione-civile`
- Protezione Civile | Live - Comune di Venezia — `https://live.comune.venezia.it/it/taxonomy/term/3160`
- Live Streaming | Live - Comune di Venezia — `https://live.comune.venezia.it/it/streaming`
- Chiarimenti della Protezione civile sul sistema di allertamento | Live - Comune di Venezia — `https://live.comune.venezia.it/it/2026/08/porto-marghera-chiarimenti-della-protezione-civile-sul-sistema-di-allertamento-acustico`
- Il Comune presenta il Piano comunale di Protezione Civile ai cittadini | Live - Comune di  — `https://live.comune.venezia.it/it/2025/11/il-comune-presenta-il-piano-comunale-di-protezione-civile-ai-cittadini`
- Comunicazione d’emergenza, prosegue la sperimentazione del servizio di allerta telefonica  — `https://live.comune.venezia.it/index.php/it/2025/04/comunicazione-demergenza-prosegue-la-sperimentazione-del-servizio-di-allerta-telefonica`
- Sicurezza | Live - Comune di Venezia — `https://live.comune.venezia.it/it/taxonomy/term/139`
- Prova sirene a Marghera il 25 novembre | Live - Comune di Venezia — `https://live.comune.venezia.it/index.php/it/2026/11/protezione-civile-prova-sirene-marghera-il-25-novembre`
- Protezione Civile | Live - Comune di Venezia — `https://live.comune.venezia.it/index.php/it/taxonomy/term/3160`
- Protezione Civile, il Gips traccia il bilancio di un anno di attività | Live - Comune di V — `https://live.comune.venezia.it/it/2026/10/protezione-civile-il-gips-di-marghera-traccia-il-bilancio-di-un-anno-di-attivita`

## C7 — risultati fuori dal sito su comune ed emergenza (36, 7 con segnali di accessibilità)

- [q9] Accessibilità dei servizi alle persone sorde nell'ambito della sicurezza - Veneto - Ansa.it — `https://www.ansa.it/pressrelease/veneto/2023/06/07/accessibilita-dei-servizi-alle-persone-sorde-nellambito-della-sicurezza_01783630-5133-4fc3-9173-56fea256585b.html` · aperto: robots_blocco (regola: /)
  «È stato presentato oggi a Venezia, nella sala stampa Oriana Fallaci di palazzo Ferro Fini, sede del Consiglio regionale del Veneto, lo stato dell’arte dei progetti attivati nel 2022 dall’Ente Nazionale Sordi del Veneto grazie al sostegno della Regione del Vene»
- [q9] CRV - Accessibilità dei servizi alle persone sorde nell'ambito della sicurezza: a palazzo Ferro Fini i risulta — `https://www.consiglioveneto.it/web/crv/dettaglio?id=64750488&backLink=https%3A%2F%2Fwww.consiglioveneto.it%2Fcomunicati-stampa%3Fp_p_id&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&type=comunicato&pageTitle=Comunicati+stampa&title=CRV+-+Accessibilit%C3%A0+dei+servizi+alle+persone+sorde+nell%27ambito+della+sicurezza%3A+a+palazzo+Ferro+Fini+i+risultati+della+collaborazione+di+ENS+Veneto+con+Croce+Rossa+Italiana+e+Iuav&image=%2Fdocuments%2F34871%2F8bd0c29c-5e6e-79cc-398c-323ad0608217` · aperto: HTTP 403
  «È stato presentato oggi a Venezia, nella sala stampa Oriana Fallaci di palazzo Ferro Fini, sede del Consiglio regionale del Veneto, lo stato dell’arte dei progetti attivati nel 2022 dall’Ente Nazionale Sordi del Veneto grazie al sostegno della Regione del Vene»
- [q9] "Emergenza sordi": quando un'app ti salva la vita - Vita.it — `https://www.vita.it/storie-e-persone/emergenza-sordi-quando-unapp-ti-salva-la-vita/` · aperto: ok
  «Attualmente il servizio è attivo in 11 territori: Lombardia, Piemonte, Liguria, Val d’Aosta, Friuli Venezia Giulia, Sicilia, Umbria, Marche, Toscana e nelle province di Trento e Bolzano. «Il nostro punto di forza è la collaborazione con AREU Lombardia, grazie »
  → «"Emergenza sordi": quando un'app ti salva la vita - Vita.it About Accedi Abbònati / Regala Magazine Newsletter Menù About Accedi Abbònati / Regala Sezioni Non profit Mondo Eco»
  → «I più letti Longform Infografiche Magazine Approfondimenti Podcast Newsletter Novembre 2026 Periferie, qui si fa l’Italia Abbònati / Regala Magazine Newsletter Disabilità “Emergenza sordi”: quando un’app ti salva la vita di Sara Bellingeri 20 Giugno 2022 “Emergenza sordi”: quando un’app ti salva la vita Commenta e condividi Li»
  → «Link copiato! Restare intrappolati sotto le macerie senza la possibilità di sentire la voce dei soccorritori e rispondere loro: nelle emergenze una persona con disabilità corre un rischio maggiore. Spesso si dà per scontato che ci sia qualcuno pronto a salvarla, ma non è così. Per questo serve un cambio culturale, che passa dal»
- [q9] Un seminario per migliorare i soccorsi alle persone sorde - Foto 1 di 11 - Chioggia Notizie — `https://www.chioggianotizie.it/cronaca/2026/09/24/gallery/un-seminario-per-migliorare-i-soccorsi-alle-persone-sorde-404363/` · aperto: ok
  «d&#x27;emergenza più complesse: è questo l&#x27;obiettivo del seminario formativo “L’approccio con le persone sorde”, ospitato oggi presso l’auditorium del Comando dei Vigili del Fuoco di Venezia, nella sede di Mestre.»
  → «Un seminario per migliorare i soccorsi alle persone sorde - Foto 1 di 11 - Chioggia Notizie Chioggia Notizie Home Diretta Cronaca Multimedia Interviste Servizi Pagina Facebook Pagina Instagram Pagina Youtube»
  → «Pagina Instagram Pagina Youtube INTERVISTE Innovazione sei in > Chioggia Notizie > Cronaca veneto Un seminario per migliorare i soccorsi alle persone sorde Oltre cinquanta operatori dei vigli del fuoco provenienti dai sette comandi provinciali del Veneto si sono confrontati su comunicazione, accessibilità e gesti»
  → «rsi le barriere della comunicazione anche nelle situazioni d'emergenza più complesse: è questo l'obiettivo del seminario formativo “L’approccio con le persone sorde”, ospitato oggi presso l’auditorium del Comando dei Vigili del Fuoco di Venezia, nella sede di Mestre. L'incontro, organizzato dalla Direzione Interregionale V»
- [q9] Regione Autonoma Friuli Venezia Giulia - Notizie dalla Giunta — `https://www.regione.fvg.it/rafvg/comunicati/comunicato.act?dir=/rafvg/cms/RAFVG/notiziedallagiunta/&nm=20200811164522002` · aperto: ok
  «L&#x27;obiettivo è quello di promuovere delle azioni volte al superamento delle barriere comunicative e agevolare l&#x27;accessibilità delle persone sorde e con ipoacusia. Lo ha comunicato il vicegovernatore e assessore alla Salute, Politiche sociali e Disabil»
  → «whatsapp youtube Notizie dalla Giunta HOME Notizie dalla Giunta Dettaglio news 11.08.2020 16:45 Salute: Regione partecipa bando per progetti a favore persone sorde Palmanova, 11 ago - La Regione aderirà al bando dell'Ufficio per le politiche sociali delle persone con disabilità della Presidenza del Consiglio dedicato a»
  → «della Presidenza del Consiglio dedicato alle persone sorde e ne condividerà la progettualità con l'Ens (Ente nazionale per la protezione e l'assistenza dei sordi). L'obiettivo è quello di promuovere delle azioni volte al superamento delle barriere comunicative e agevolare l'accessibilità delle persone sorde e con ipo»
  → «tà dell'Amministrazione regionale di partecipare all'avviso pubblico per il finanziamento di progetti afferenti le politiche di inclusione delle persone con disabilità uditiva. L'esponente della Giunta regionale ha evidenziato la necessità di una linea comune per individuare le esigenze e le priorità da inserire nel proget»
- [q9] La polizia rinnova il sistema che permette ai sordi di contattare il 113 in caso di emergenze — `https://www.veneziatoday.it/attualita/chiamate-emergenza-sordi.html` · aperto: ok
  «Giovedì il questore e il presidente ... di intesa denominato &quot;SOS sordi&quot;, grazie al quale le persone con problemi di udito possono contattare la centrale operativa 113 in caso di emergenze....»
  → «La polizia rinnova il sistema che permette ai sordi di contattare il 113 in caso di emergenze Ci stai leggendo con un adblocker Raccontiamo la tua città ogni giorno, con una redazione sul territorio. La pubblic»
  → «i Aggiorna piano Accedi La redazione 05 luglio 2018 16:22 Condividi Un aiuto per i più deboli: rinnovato il sistema di emergenza 113 dedicato ai sordi - VIDEO Giovedì il questore e il presidente provinciale Ens (Ente nazionale sordi) hanno rinnovato il protocollo di intesa denominato "SOS sordi", grazie al q»
  → «la prima volta che la questura di Venezia attiva un sistema del genere: qualcosa di simile (SMS per la vita) era già attivo dal 2009 e consentiva alle persone sorde di inviare segnalazioni di emergenza attraverso sms ad utenza dedicata. Con il protocollo in vigore ed oggi rinnovato, il sistema di comunicazione con il 113 c»
- [q10] Il Soccorso alle persone disabili in caso di emergenza | Corso cod. C25 — `https://www.im-servizitecnici.com/icorsi/corso-cod-c25-il-soccorso-alle-persone-disabili-in-caso-di-emergenza/` · aperto: ok
  «Saranno inoltre date indicazioni per la corretta implementazione del Piano di Emergenza e di Evacuazione aziendale, anche attraverso esempi di specifiche procedure operative secondo le diverse disabilità individuate. ... Architetto, ex Direttore Vice-Dirigente»
  → «tato no Lezioni 0 Premessa ed Obiettivi Premessa ed Obiettivi L’Organizzazione Mondiale della Sanità (O.M.S.) ha sviluppato un sistema di classificazione della disabilità denominato in sigla ICF – International Classification of Functioning, Disability and Health (Classificazione internazionale del funzionamento, della disabili»
  → «ndizioni fisiche (disturbo o malattia) valutano le funzioni e strutture corporee (ex menomazione), le attività personali intese come capacità e performance (ex disabilità) e la partecipazione sociale (ex handicap). La classificazione li considera aspetti dinamici e in interazione tra loro, modificabili nel corso della vita di u»
  → «li, sono risultate 3 milioni e 150 mila (il 5,2% della popolazione). Quasi 1 milione e mezzo di anziani ultra settantacinquenni sono risultati in condizione di disabilità (il 22% della popolazione in quella fascia di età), di cui 1 milione di essi donne. Nell’anno scolastico 2019/2020 gli alunni con disabilità che frequentavano»

Senza segnali di accessibilità:

- [q1] Volontari Protezione Civile Venezia — `https://www.protezionecivilevenezia.it/`
- [q1] Protezione civile della Citta' metropolitana di Venezia — `https://protezionecivile.cittametropolitana.ve.it/`
- [q1] Pubblicazioni varie | Protezione civile della Citta' metropolitana di Venezia — `https://protezionecivile.cittametropolitana.ve.it/pubblicazioni-varie`
- [q1] Abili a proteggere : Presentato il nuovo Piano comunale di Protezione Civile di Venezia — `https://www.abiliaproteggere.net/2025/11/17/presentato-il-nuovo-piano-comunale-di-protezione-civile-di-venezia/`
- [q1] Protezione civile - Regione del Veneto — `https://www.regione.veneto.it/web/protezione-civile/`
- [q1] Venezia | Protezione civile della Citta' metropolitana di Venezia — `https://protezionecivile.cittametropolitana.ve.it/associazioni-e-gruppi-comunali/venezia`
- [q1] Protezione Civile | Città metropolitana di Venezia — `https://old.cittametropolitana.ve.it/uffici-servizi/protezione-civile.html`
- [q1] Protocolli e accordi | Protezione civile della Citta' metropolitana di Venezia — `https://protezionecivile.cittametropolitana.ve.it/protocolli-e-accordi`
- [q1] Area 5 - Protezione civile, difesa civile e coord. del soccorso pubblico | Prefettura - Ufficio Terr — `https://prefettura.interno.gov.it/it/prefetture/venezia/uffici/aree-e-servizi/area-5-protezione-civile-difesa-civile-e-coord-soccorso-pubblico`
- [q1] Protezione Civile VeneziaTerraferma Volontari | Mestre | Facebook — `https://www.facebook.com/gcpcveneziaterraferma/`
- [q2] Emergenze Protezione Civile | Prefettura - Ufficio Territoriale del Governo di Venezia — `https://prefettura.interno.gov.it/it/prefetture/venezia/emergenze-protezione-civile`
- [q2] I Piani di Protezione Civile comunali | Protezione civile della Citta' metropolitana di Venezia — `https://protezionecivile.cittametropolitana.ve.it/i-piani-di-protezione-civile-comunali`
- [q2] Piano Provinciale | Protezione civile della Citta' metropolitana di Venezia — `https://protezionecivile.cittametropolitana.ve.it/piano-provinciale`
- [q2] Protezione Civile - Prefettura - Ufficio Territoriale del Governo di Venezia — `https://www1.prefettura.it/venezia/contenuti/Protezione_civile-11965.htm`
- [q2] Dopo i disastri climatici, nasce una guida per "vivere in sicurezza" in Veneto — `https://www.veneziatoday.it/attualita/legambiente-guida-vivere-in-sicurezza-in-veneto.html`
- [q3] Protezione Civile Venezia (@protezionecivilevenezia) • Instagram photos and videos — `https://www.instagram.com/protezionecivilevenezia/`
- [q3] La protezione civile in azione a Cannaregio — `https://www.veneziatoday.it/cronaca/esercitazione-protezione-civile-venezia-cannaregio-oggi-7-novembre.html`
- [q3] Venezia, la Protezione Civile in azione a Cannaregio: esercitazione tra maltempo e salvaguardia dei  — `https://agenparl.eu/2026/11/09/venezia-la-protezione-civile-in-azione-a-cannaregio-esercitazione-tra-maltempo-e-salvaguardia-dei-tesori-artistici/`
- [q3] Veneto, Protezione Civile in formazione per eventi estremi — `https://www.rainews.it/tgr/veneto/video/2024/02/veneto-protezione-civile-in-formazione-per-eventi-estremi--87b71c75-211f-45aa-97db-a4ee5d4172d7.html`
- [q3] Protezione Civile :: Notizie su VeneziaToday — `https://www.veneziatoday.it/tag/protezione-civile/`
- [q5] Contatti | Protezione civile della Citta' metropolitana di Venezia — `https://protezionecivile.provincia.venezia.it/contatti`
- [q6] Venezia, il Comune approva il nuovo Piano di Protezione Civile - Energia Oltre — `https://energiaoltre.it/venezia-il-comune-approva-il-nuovo-piano-di-protezione-civile/`
- [q7] Venezia aggiorna il Piano comunale di Protezione Civile: nuove mappe e siti sensibili per affrontare — `https://www.lapiazzaweb.it/news/attualita/565484/venezia-aggiorna-il-piano-comunale-di-protezione-civile-nuove-mappe-e-siti-sensibili-per-affrontare-i-rischi-del-territorio.html`
- [q7] COMUNE DI VENEZIA * : «ALLUVIONE: PROTEZIONE CIVILE SPIEGA COME COMPORTARSI DURANTE UN'EMERGENZA» -  — `https://www.agenziagiornalisticaopinione.it/opinionmix/comune-di-venezia-alluvione-protezione-civile-spiega-come-comportarsi-durante-unemergenza/`
- [q10] Interventi straordinari e di emergenza | Città metropolitana di Venezia — `https://old.cittametropolitana.ve.it/trasparenza/interventi-straordinari-e-di-emergenza.html`
- [q11] Il Comune di Venezia aggiorna il Piano di Protezione civile per affrontare meglio le emergenze sul t — `https://www.lapiazzaweb.it/news/attualita/646043/il-comune-di-venezia-aggiorna-il-piano-di-protezione-civile-per-affrontare-meglio-le-emergenze-sul-territorio.html`
- [q11] Il Comune presenta il Piano comunale di Protezione Civile ai cittadini – VenetoNews — `https://www.venetonews.it/2025/11/il-comune-presenta-il-piano-comunale-di-protezione-civile-ai-cittadini/`
- [q12] Allerta acqua alta con sms, tutte le regole — `https://www.lavocedivenezia.it/allerta-acqua-alta-con-sms-tutte-le-regole/`
- [q12] Sistemi di comunicazione | Protezione Civile - Friuli Venezia Giulia — `https://www.protezionecivile.fvg.it/it/sistemi-di-comunicazione`

## C2 — video (92)

La traccia di sottotitoli è quella caricata a parte; i sottotitoli **impressi** non sono rilevabili dall'API (protocollo v0.2 §3).

| id | da | canale | data | traccia | titolo |
|---|---|---|---|---|---|
| UJd-VCBVgxo | ricerca | ARI Venezia | 2019-10-29 | no | SETTIMANA DELLA PROTEZIONE CIVILE - VENEZIA |
| _zX3I2EK1Z4 | ricerca | ARI Venezia | 2016-12-22 | no | Campo Avventura della Protezione Civile e CP4ALL Limana (BL) |
| XtkTer20TfU | ricerca | Comune di Venezia | 2016-12-02 | no | Esercitazione di Protezione civile a Torcello, Mazzorbo e Mazzorbetto |
| MyxvdZX89aQ | canale | Comune di Venezia | 2024-12-19 | no | Progetto "Panchine animate – semi di cittadinanza attiva" |
| UxWNvAcKBl4 | canale | Comune di Venezia | 2023-06-07 | no | Lavori di restyling del Teatro Goldoni: a settembre si rialza il sipario |
| xMCiu4F5B-k | canale | Comune di Venezia | 2022-07-27 | no | Lido di Venezia: procede il restauro dell'ex Casinò |
| Ab94Vmst484 | canale | Comune di Venezia | 2022-03-22 | no | Emergenza Ucraina: la Giunta stanzia 870mila euro. Il commento del sindaco Brugnaro |
| yBptPUr4aEQ | canale | Comune di Venezia | 2021-10-30 | no | 183 – #SpazioAssociazioni GRUPPO EMERGENZA BURANO |
| VN3IcZ_Vsto | canale | Comune di Venezia | 2021-07-20 | no | Enzo Iacchetti a Venezia e Mestre presenta il suo libro e raccoglie fondi per la Croce ros |
| Pl9N0Ez5m1k | canale | Comune di Venezia | 2021-04-12 | no | #LudotecaPerBimbi / Taumatropio |
| PRoAOBrI1NM | canale | Comune di Venezia | 2021-04-12 | no | #LudotecaPerBimbi / Flipbook |
| PjtVI--jloE | canale | Comune di Venezia | 2021-04-12 | no | #LudotecaPerBimbi / 18 Aprile giornata dei fiori |
| zktqOGlX91Q | canale | Comune di Venezia | 2021-04-07 | no | Emergenza Covid: dal Pala Expo di Marghera- Il più grande hub del Veneto |
| 2aE1VPWxn-c | canale | Comune di Venezia | 2021-03-27 | no | Emergenza Covid: al via le vaccinazioni a Burano e Pellestrina |
| 8ood9hmzYBQ | canale | Comune di Venezia | 2021-03-26 | no | #LudotecaPerBimbi / #Venezia1600 - Statue in Campo dei Mori |
| yDg0DkfP5ME | canale | Comune di Venezia | 2021-03-15 | no | #LudotecaPerBimbi / Libretto sensoriale |
| 9xDBKE9antU | canale | Comune di Venezia | 2021-02-22 | no | #LudotecaPerBimbi / Pittura in     trasparenza !!! |
| 8xdBwAoiT3c | canale | Comune di Venezia | 2021-02-20 | no | Donare il sangue - Protezione Civile e AVIS Mestre |
| gWbgtT78NcU | canale | Comune di Venezia | 2021-02-04 | no | #LudotecaPerBimbi / Speciale Carnevale: Colombina |
| Dd5KMi_8GGY | canale | Comune di Venezia | 2020-12-21 | no | #LudotecaPerBimbi / La scopa della Befana 1 |
| AfSC4GLNscQ | canale | Comune di Venezia | 2020-12-21 | no | #LudotecaPerBimbi / Il cestino dei tesori di Natale |
| lKKpONQAmtU | canale | Comune di Venezia | 2020-12-21 | no | #LudotecaPerBimbi / Cristalli di Natale |
| plSHj5T5zOA | canale | Comune di Venezia | 2020-12-21 | no | #LudotecaPerBimbi / Renna NATALIZIA 7 |
| Uud27geyUec | canale | Comune di Venezia | 2020-11-23 | no | Coronavirus: 660 kit alimentari in arrivo alla Protezione civile di Mestre |
| Q3098e_45Sk | canale | Comune di Venezia | 2020-10-11 | no | Nel chiostro del Museo M9 "Io non rischio - buone pratiche di protezione civile" |
| 0gDUWBIqsXM | canale | Comune di Venezia | 2020-09-11 | no | #LudotecaPerBimbi: BOTTIGLIETTE SONORE E...! |
| BaS8D9DHHYE | canale | Comune di Venezia | 2020-07-08 | no | Emergenza Covid-19: la Giunta dà l'ok al rimborso delle rette per Nido e trasporto scolast |
| xWRFlTUgjzM | canale | Comune di Venezia | 2020-07-02 | no | #LudotecaPerBimbi - Gioca Con...Tatto!!! |
| MDkf5EzRZSo | canale | Comune di Venezia | 2020-06-25 | no | #LudotecaPerBimbi / Sacchetti sensoriali!! |
| FJWbNnylSho | canale | Comune di Venezia | 2020-06-18 | no | #LudotecaPerBimbi - Fare la pasta! |
| MdnttIR0ovU | canale | Comune di Venezia | 2020-05-15 | no | Incendio in zona industriale a Malcontenta: le immagini |
| YlSSch8H30I | canale | Comune di Venezia | 2020-05-03 | no | Coronavirus, prosegue la consegna di kit alimentari |
| eoqWci7xSOg | canale | Comune di Venezia | 2020-04-07 | no | Il vademecum del Comune per il rapporto dei minori con il digitale |
| pON9XjY35-w | canale | Comune di Venezia | 2020-04-04 | no | Polizia locale nei mercati pe rispetto delle norme, Protezione civile consegna guanti e ma |
| FYgGxzx_igU | canale | Comune di Venezia | 2020-04-02 | no | Emergenza Coronavirus: come chiedere la spesa a domicilio |
| U-4HSoxTZMg | canale | Comune di Venezia | 2020-03-20 | no | Emergenza Coronavirus: la città gemellata di Suzhou dona 20mila mascherine al Comune di Ve |
| hDi4ffQZyXo | canale | Comune di Venezia | 2020-03-14 | no | Da lunedì 16 marzo al via il  rilascio delle credenziali Spid da casa, via webcam. |
| pYo81jkN40s | canale | Comune di Venezia | 2019-10-21 | no | Presentazione Piano integrato degli interventi in caso di alta e bassa marea |
| 5sDRZulJfao | canale | Comune di Venezia | 2019-02-12 | no | Carpenedo: intitolazione parco di via don Luigi Sturzo a Eunice Kennedy |
| pOjKrVg75bM | canale | Comune di Venezia | 2018-12-18 | no | Parto in emergenza a Piazzale Roma. |
| S5KkjzpQIVY | canale | Comune di Venezia | 2018-11-07 | no | Presentato a Ca' Farsetti il Piano aggiornato delle acque |
| tLFHE7P4twY | canale | Comune di Venezia | 2018-10-13 | no | Al via “Scirocco 2018”: un’imponente esercitazione di Protezione civile |
| _sL5ol8NZ94 | canale | Comune di Venezia | 2018-05-23 | no | Testimonial per la #ProtezioneCivile |
| tJ4nm9JaMws | canale | Comune di Venezia | 2018-04-16 | no | L'assessore alla Protezione civile Giorgio D'Este ringrazia i volontari |
| kqh9gzinuBE | canale | Comune di Venezia | 2017-08-04 | no | Ondate di calore: i consigli dei medici del 118 |
| P6Z7c2_DmYc | canale | Comune di Venezia | 2017-07-18 | no | Visiter #Venise en fauteuil roulant!  Wheelchair access in #Venice! |
| nMco87QzwW0 | canale | Comune di Venezia | 2017-06-07 | no | Incendio del capannone Veritas di Fusina. Sopralluogo dell'assessore  Giorgio D'Este |
| Et8h6S5B6Vw | canale | Comune di Venezia | 2017-06-07 | no | Incendio del capannone Veritas di Fusina. Sopralluogo dell'assessore Massimiliano De Marti |
| Giiik73q8yA | canale | Comune di Venezia | 2017-01-20 | no | Nevicate e terremoto in Centro Italia: 29 volontari della Protezione civile verso Ascoli P |
| Ie3xkKsrKxQ | canale | Comune di Venezia | 2017-01-09 | no | #EmergenzaFreddo / Tg3 Veneto |
| _ctSbnFwCF8 | canale | Comune di Venezia | 2016-12-15 | no | EmergenzaInverno 2016 - Casa dell'Ospitalità |
| stxxRt1D3UY | canale | Comune di Venezia | 2016-11-19 | no | I ragazzi del Servizio Civile 2016/2017 |
| YFKNyggvKCw | canale | Comune di Venezia | 2016-10-21 | no | Teatro La Fenice AQUAGRANDA |
| aJT55LmPamk | ricerca | Antenna Tre | 2021-10-12 | no | MESTRE DEDICA UN FINE SETTIMANA ALLA PROTEZIONE CIVILE / 12/10/2021 |
| iiPHP9Scgdc | ricerca | Antenna Tre | 2020-02-22 | no | 22/02/2020 / UNITA' DI CRISI FIUME A MARGHERA, ZAIA: ORA LINEE UNITARIE |
| MTK-DycJp80 | ricerca | Corriere della Sera | 2020-03-08 | no | Coronavirus, la Protezione Civile: «Stiamo trasferendo 13 pazienti dalla Lombardia in altr |
| pXP4LfU0Wy8 | ricerca | Enstreviso | 2011-08-07 | no | Comunicato di Don Paolo a tutti i sordi - Ens Treviso |
| rISfedO2JBM | ricerca | Enstreviso | 2011-09-20 | no | Don Paolo ringrazia i sordi...  - Ens Treviso |
| 8Ecz-AyI1eM | ricerca | Ente Nazionale Sordi | 2020-03-21 | sì | La pagina ENS dedicata all'Emergenza Coronavirus |
| Ajxsu42VrAk | ricerca | ISSR istituto Statale Sordi -  | 2018-09-04 | sì | Bando Servizio Civile 2018 |
| OBm2adH-0HA | ricerca | Istituto Flora PN | 2017-11-07 | no | FLORA Turistico - Progetto LIS 2016-17 con il patrocinio della Fondazione FRIULI |
| E0LnzFPibYc | ricerca | La Goccia | 2012-05-21 | no | Protezione Civile Campo zone terremotate Emilia Romagna.mpg |
| getbEcfGrCw | ricerca | Lido Oro Benon | 2023-01-01 | no | Protezione Civile e Bistrot de Mar ☀ Auguri dal Lido di Venezia con gli Ibernisti Venezian |
| b-YpzW8AjvE | ricerca | Michele Regini | 2009-02-04 | no | Servizio Civile alla Protezione Civile - Comune di Venezia |
| OXHNbYjWw8I | ricerca | Michele Regini | 2007-06-20 | no | Servizio Civile - Protezione Civile - Comune di Venezia |
| 718M7UjdKrc | ricerca | MrTorch1970 | 2014-12-09 | no | Nucleo Disinfestatori Protezione Civile Venezia |
| 7v5b5pVbGzg | ricerca | MultimediaEnsMilano | 2013-01-31 | no | n.9/2013 - WEB TV - Progetto 118 |
| APkSHPEzLuw | ricerca | Nik Emergency  | 2026-08-24 | no | MEGA TEMPORALE - Intervento Vigili del Fuoco + Protezione Civile + Polizia Locale al Lido  |
| 19LnoIpXpZg | ricerca | Provincia di Monza e della Bri | 2020-10-15 | no | Io Non Rischio 2020 - alluvione e terremoto nella Provincia di Monza e della Brianza |
| s83tP4qwh0g | ricerca | Radio Veneto Uno | 2023-11-14 | no | Presentati nuovi mezzi Polizia Locale e Protezione Civile comune di Venezia |
| fjKrXoQOVZk | ricerca | Rete Veneta | 2016-12-07 | no | TG VENEZIA (06/12/2016) - I VOLONTARI DELLA PROTEZIONE CIVILE RIENTRANO DALLE ZONE TERREMO |
| EVJ-gBZMpM0 | ricerca | Rete Veneta | 2016-09-03 | no | TG VENEZIA (03/09/2016) - PROTEZIONE CIVILE: SQUADRE SPECIALI PER I TERREMOTI |
| bb59ZeK5Y_g | ricerca | Rete Veneta | 2020-03-25 | no | TG BASSANO / 25/03/2020 / CORONAVIRUS, ZAIA: «NON ABBASSATE LA GUARDIA, STATE A CASA» |
| LBvarYDGdZw | ricerca | Roma Capitale | 2016-03-21 | no | Punto Lis |
| 4-E9vs-j3zI | ricerca | Roma Capitale | 2016-03-25 | no | Punto Lis Protezione Civile del 27 marzo 2016 |
| 30gf-d-u_rc | ricerca | Rovigo IN Diretta | 2022-10-26 | no | "La Protezione civile siamo noi" |
| lEtqEywcjrk | ricerca | TV 12 | 2026-06-20 | no | INAUGURATA NUOVA AREA LOGISTICA DELLA PROTEZIONE CIVILE / 20/06/2026 |
| JN6-hHnSIwo | ricerca | TV 12 | 2026-06-20 | no | INAUGURATA NUOVA AREA LOGISTICA DELLA PROTEZIONE CIVILE / 20/06/2026 |
| Tkf7oTPO3u8 | ricerca | TV 12 | 2026-04-21 | no | ARRIVA IL DRONE PER LA PROTEZIONE CIVILE, TIRELLI: «GRANDE IMPATTO PER LA CITTA'» / 20/04/ |
| RzeBxASWKbw | ricerca | Telecittà Official Channel | 2025-03-25 | no | Protezione civile Veneto: sala operativa H24 25.03.2025 |
| EnXYfUIP7cs | ricerca | Telecittà Official Channel | 2024-10-08 | no | Lido di Venezia. Esercitazione Europea di Protezione Civile 08.10.2024 |
| _lDiZEzf6wE | ricerca | Telecittà Official Channel | 2023-02-14 | no | Venezia. Comune consegna due imbarcazioni alla Protezione Civile 14.02.2023 |
| _1vSI7q9n2U | ricerca | Telepace | 2025-05-22 | no | Prima serata -  Vigilare e intervenire: la protezione civile oggi |
| ozrUq47pKA8 | ricerca | To Be Plus Edizioni | 2026-08-30 | no | Protezione Civile: come si diventa volontari? Intervista ad Andrea Minto, GIPS TG Plus FOC |
| 04gxK7aBv9M | ricerca | To Be Plus Edizioni | 2026-08-30 | no | Protezione Civile: come funziona? Intervista al Dott. Francesco Vascellari - TG Plus FOCUS |
| gVUItSFKz2w | ricerca | To Be Plus Edizioni | 2026-09-03 | no | Protezione Civile: ecco come funzionano mezzi e macchinari - TG Plus FOCUS Venezia |
| -hlAYNvuDks | ricerca | VEASYT | 2020-04-17 | no | Lettera aperta alle Istituzioni, di VEASYT e Pedius - 6 aprile 2020 |
| m0yrjScycOY | ricerca | VEASYT | 2020-04-10 | no | Provincia autonoma di Bolzano - Conferenza stampa COVID19 09/04/20 in LIS e ÖGS |
| qDMpYlzrAA0 | ricerca | Veneto Notizie | 2017-11-03 | no | Esercitazione protezione civile, difesa e VVF a Venezia |
| 71-O20VYEBY | ricerca | Vista Agenzia Televisiva Nazio | 2020-04-01 | no | Coronavirus, Raggi: "Complimenti ai romani per il loro senso civico" |
| sL9F2i3TLcw | ricerca | Volontari Protezione Civile Gr | 2017-02-18 | no | Corso LIS Volontari Protezione Civile Granarolo |
| AHdh_8uYnSc | ricerca | nico32rosso | 2011-07-12 | no | Nucleo Protezione Civile Venezia |

Video con segnali di accessibilità nel titolo o nella descrizione:

- `sL9F2i3TLcw` Corso LIS Volontari Protezione Civile Granarolo — «In questo video si vuole fare vedere l'impegno messo dai volontari della protezione civile di Granarolo nell'imparare i primi passi del LIS (lingua Italiana dei Segni). Il tutto in una chiave ironica e divertente»
- `LBvarYDGdZw` Punto Lis — «Nell'ambito delle celebrazioni per l'ostensione delle spoglie di San Pio da Pietrelcina e San Leopoldo Mandic, nelle giornate del 6 e 7 febbraio, la Protezione Civile di Roma Capitale ha inaugurato una postazione L.I.S. (Lingua dei Segni Italiana) in piazza Pio XII, nell'area antistante la Basilica »
- `4-E9vs-j3zI` Punto Lis Protezione Civile del 27 marzo 2016 — «»
- `-hlAYNvuDks` Lettera aperta alle Istituzioni, di VEASYT e Pedius - 6 aprile 2020 — «Lettera aperta alle Istituzioni, di VEASYT e Pedius - 6 aprile 2020 PDF: https://bit.ly/LetteraApertaPediusVEASYT_covid19 Egregia Redazione “Abili a proteggere”, Egregio Dipartimento Protezione Civile, Egregio Ufficio per le politiche in favore delle persone con disabilità, Egregia Presidenza del Co»
- `pXP4LfU0Wy8` Comunicato di Don Paolo a tutti i sordi - Ens Treviso — «Il 10 settembre 2011 si terrà presso la parrocchia di Santa Maria di Sala (VE) in occasione dei festeggiamenti della Natività della Beata Vergine Maria, una santa messa celebrata dallo stesso Don Paolo interamente in Lingua dei Segni Italiana. Tutti i Sordi sono invitati a partecipare e al termine d»
- `m0yrjScycOY` Provincia autonoma di Bolzano - Conferenza stampa COVID19 09/04/20 in LIS e ÖGS — «Conferenza stampa del Presidente della Provincia autonoma di Bolzano, Arno Kompatscher, e rappresentanti delle istituzioni e del mondo sanitario, tradotta in lingua dei segni italiana (LIS) e lingua dei segni austriaca (Österreichische Gebärdensprache ÖGS) - 09/04/2020. Traduzione a cura di VEASYT s»
- `OBm2adH-0HA` FLORA Turistico - Progetto LIS 2016-17 con il patrocinio della Fondazione FRIULI — «Progetto "La LIS a scuola: un futuro sostenibile". Indirizzo Commerciale dell'Istituto Flora di Pordenone. NB - il video non ha nessun suono in quanto è stato progettato per comunicare con i sordi. Gli udenti potranno altresì cogliere il mondo silenzioso dei sordi dove la relazione comunicativa avvi»
- `7v5b5pVbGzg` n.9/2013 - WEB TV - Progetto 118 — «Trascrizione del video: Il 13 Dicembre 2012 la Regione Lombardia ha fatto partire il progetto 118-SMS per i sordi, delegando all'ENS di Milano la possibilità di informare. C'è il depliant che spiega tutto chiaro con informazioni piene su come funziona questo progetto, come inserire nome/cognome e nu»
- `8Ecz-AyI1eM` La pagina ENS dedicata all'Emergenza Coronavirus — «Le persone sorde hanno il diritto di essere informate e tutelate al pari di tutti gli altri cittadini! USCIAMO INSIEME DA QUESTO MOMENTO DIFFICILE: https://ens.it/coronavirus»
- `rISfedO2JBM` Don Paolo ringrazia i sordi...  - Ens Treviso — «Dopo la celebrazione della festa "Madonna della Natività" che si è svolta a Santa Maria di Sala (VE) scorso 10 settembre 2011, Don Paolo vuole RINGRAZIARE DI CUORE tutti gli amici SORDI che hanno partecipato NUMEROSI una adesione inaspettata e molto molto gradita. www.enstreviso.it»
- `MyxvdZX89aQ` Progetto "Panchine animate – semi di cittadinanza attiva" — «A Chirignago la presentazione del progetto "Panchine Animate - semi di cittadinanza attiva" promosso dal Comune di Venezia, con il sostegno di Enel, frutto della collaborazione tra Centro Don Orione di Chirignago, Cooperativa Sociale La Rosa Blu e Manuele Boscolo in arte Manucomix. L'iniziativa è vo»
- `5sDRZulJfao` Carpenedo: intitolazione parco di via don Luigi Sturzo a Eunice Kennedy — «Venerdì 8 febbraio 2019 il parco di via don Luigi Sturzo, nel cuore di Carpenedo, è stato ufficialmente intitolato a Eunice Kennedy, fondatrice nel 1968 di “Special Olympics”, il più diffuso programma di attività sportive nel mondo per persone con disabilità intellettive. Presenti alla cerimonia, in»
- `P6Z7c2_DmYc` Visiter #Venise en fauteuil roulant!  Wheelchair access in #Venice! — «Grazie all'associazione @handilolOfficiel, il video contiene dei sottotitoli, scegli la lingua che preferisci cliccando sull'asterisco.»

## Altri risultati di C7 (solo titolo, 75)

- [q1] Bollettini - Regione del Veneto — `https://www.regione.veneto.it/web/protezione-civile/cfd`
- [q2] Gestione emergenze - veneto in action - Regione Veneto — `https://venetoinaction.regione.veneto.it/gestione-emergenze`
- [q3] archivio materiale video e foto - Regione del Veneto — `https://www.regione.veneto.it/web/protezione-civile/archivio-materiale-video-e-foto`
- [q3] Mose a Venezia, il video delle dighe mobili dal drone: il progetto nato dopo l'alluvione del 1966 pe — `https://video.corrieredelveneto.corriere.it/mose-a-venezia-il-video-delle-dighe-mobili-dal-drone-il-progetto-nato-dopo-l-alluvione-del-1966-per-proteggere-la-citta/209bfedf-e3d1-484b-9034-aa2867a4fxlk`
- [q3] Protezione Civile Regione del Veneto (@protezionecivileregioneveneto) • Instagram photos and videos — `https://www.instagram.com/protezionecivileregioneveneto/`
- [q3] Protezione Civile Pellestrina - San Pietro in Volta | Venice | ... — `https://www.facebook.com/procivpellestrina/`
- [q4] Il glossario della protezione civile in LIS per una prevenzione inclusiva | Dipartimento della Prote — `https://www.protezionecivile.gov.it/it/notizia/il-glossario-della-protezione-civile-lis-una-prevenzione-inclusiva/`
- [q4] Lingua italiana dei segni | Regione del Veneto — `https://salute.regione.veneto.it/organizzazione-sssr/il-servizio-socio-sanitario-regionale/assistenza-distrettuale/assistenza-sociosanitaria/persone-con-disabilit%C3%A0/lingua-italiana-dei-segni`
- [q4] Susanna Di Pietra, interprete lingua dei segni Protezione Civile | TusciaUp — `https://www.tusciaup.com/susanna-di-pietra-interprete-lingua-dei-segni-protezione-civile/161389`
- [q4] Emergenza Coronavirus: gli aggiornamenti della Protezione civile in Lis - Redattore Sociale — `https://www.redattoresociale.it/article/notiziario/emergenza_coronavirus_gli_aggiornamenti_della_protezione_civile_in_lis`
- [q4] LIS e LISt : due eccellenze veneziane in Italia - Metropolitano.it — `https://www.metropolitano.it/lis-e-list-comunicazione/`
- [q4] Emergenza Coronavirus: conferenze stampa in LIS - Abili a proteggere — `https://www.abiliaproteggere.net/2020/02/25/conferenze-stampa-lis/`
- [q4] Lingua dei Segni Italiana (LIS) — `https://www.aulss3.veneto.it/home/dettaglio/come-fare-per/lingua-dei-segni-italiana-lis`
- [q4] Susanna Di Pietra, interprete lingua dei segni Protezione Civile: "I miei genitori sono sordi" — `https://tv.fanpage.it/susanna-di-pietra-interprete-linguaggio-dei-segni-protezione-civile-i-miei-genitori-sono-sordi/`
- [q4] Corso LIS Venezia – Listube – LIS — `https://listube.it/corso-lis-venezia/`
- [q4] A Venezia nascono i tour guidati in Lingua dei Segni — `https://www.artribune.com/turismo/2020/08/visite-turistiche-lingua-segni-venezia-go-guide/`
- [q4] L.I.S.- Lingua dei Segni Italiana nel settore delle Emergenze - LAZIOcrea — `https://www.laziocrea.it/laziocrea/l-i-s-lingua-dei-segni-italiana-nel-settore-delle-emergenze/`
- [q4] Non uno di meno! Riconoscimento della LIS ed esercizio dei diritti di cittadinanza - Linguisticament — `https://www.linguisticamente.org/non-uno-di-meno-riconoscimento-della-lis-ed-esercizio-dei-diritti-di-cittadinanza/`
- [q4] Camera — `https://documenti.camera.it/_dati/leg16/lavori/stampati/html/testoarticoli/16PDL0011880.html`
- [q4] Proteggersi dai rischi, nel linguaggio dei segni — `https://old.romagnafaentina.it/I-servizi/Protezione-civile/In-evidenza/Proteggersi-dai-rischi-nel-linguaggio-dei-segni`
- [q4] In spiaggia con la lingua dei segni — `https://www.veasyt.com/it/post/turismoinclusivo_veneto.html`
- [q6] Easy-to-Read per le scuole — Protezione Civile Genzano di Roma — `https://www.protezionecivilegenzano.it/formazione/easy-to-read-scuola/`
- [q6] 09 November 2026 POLITECNICO DI TORINO Repository ISTITUZIONALE — `https://iris.polito.it/retrieve/handle/11583/2994265/87228a72-5809-4b28-aadc-e570e7ea3d0b/:Users:luisa:Library:Caches:Adobe%20InDesign:Version%2019.0:it_IT:InDesign%20ClipboardScrap1.pdf`
- [q7] Schede CAA - risk-pedia — `https://www.risk-pedia.it/schede-caa.html`
- [q7] Le Guide CAA - Regione del Veneto — `https://www.regione.veneto.it/web/turismo/le-guide-caa`
- [q7] Comunicazione aumentativa e alternativa - Wikipedia — `https://it.wikipedia.org/wiki/Comunicazione_aumentativa_e_alternativa`
- [q7] Maltempo in Veneto, parola d'ordine prevenzione: "Al via un nuovo sistema di comunicazione alla citt — `https://www.lapiazzaweb.it/news/attualita/207891/maltempo-in-veneto-parola-d-ordine-prevenzione-al-via-un-nuovo-sistema-di-comunicazione-alla-cittadinanza.html`
- [q7] Abili a proteggere : Comunicazione Aumentativa e Alternativa: che cos’è? — `https://www.abiliaproteggere.net/2020/09/19/comunicazione-aumentativa-e-alternativa-che-cose/`
- [q7] Scheda stampabile: Comunicare con i simboli in emergenza (CAA) — Scuola Primaria — `https://www.protezionecivilegenzano.it/formazione/schede-stampabili/tabella-caa-emergenza-primaria/`
- [q7] Il Dipartimento della Protezione Civile a ExpoAID 2026: le schede CAA per le emergenze — Protezione  — `https://www.protezionecivilegenzano.it/comunicazioni/2026-06-26-protezione-civile-expoaid-2026-schede-caa/`
