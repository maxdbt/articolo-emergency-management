# Dossier — Pescara

Raccolto il 2026-11-09T00:25:36 con `pilota_raccogli.py` (protocollo v0.3). Host: `www.comune.pescara.it`. Tempo: 201 s.

## Canali

```
{
 "C1": {
  "sitemap_lette": 23,
  "url_pertinenti_da_sitemap": 73,
  "richieste": 100,
  "tetto_raggiunto": true
 },
 "C7": {
  "query": 12,
  "risultati": 222,
  "errori": [],
  "esterni_pertinenti": 61
 },
 "C2": {
  "id_da_pagine": 3,
  "video": 46,
  "errori": [],
  "canali_ufficiali": [
   {
    "rif": "id:UCY3SM7iISEafkDUSzYuaRhQ",
    "origine": "sito",
    "id": "UCY3SM7iISEafkDUSzYuaRhQ",
    "titolo": "Comune di Pescara",
    "video_caricati_letti": 1000,
    "errore": "",
    "fuori_tema_scartati": 998
   },
   {
    "rif": "handle:@comunedipescara1045",
    "origine": "sito",
    "id": "UCY3SM7iISEafkDUSzYuaRhQ",
    "titolo": "Comune di Pescara",
    "video_caricati_letti": 1000,
    "errore": "",
    "fuori_tema_scartati": 998
   }
  ]
 }
}
```

## Ostacoli (6 richieste non riuscite o non fatte)

HTTP 404 × 3, robots_non_verificabile × 2, HTTP 503 × 1

- `https://poliziamunicipale.comune.pescara.it/protezione-civile/` — HTTP 404 — link: «PROTEZIONE CIVILE – Polizia Locale di Pescara»
- `https://poliziamunicipale.comune.pescara.it/volontari-protezione-civile/` — HTTP 404 — link: «VOLONTARI PROTEZIONE CIVILE – Polizia Locale di Pescara»
- `https://madri.comune.pescara.it/servizi/ente-nazionale-sordi-per-la-protezione-e-lassistenza-dei-sordi-ets-aps/` — robots_non_verificabile (HTTP 502 sul robots.txt: irraggiungibile, divieto) — link: «ENTE NAZIONALE SORDI PER LA PROTEZIONE E L'ASSISTENZA DEI SORDI ETS-APS - Ma.D.Ri.»
- `https://poliziamunicipale.comune.pescara.it/z-t-l-e-invalidi/` — HTTP 404 — link: «Z.T.L. E INVALIDI – Polizia Locale di Pescara»
- `https://infomedianews.com/pescara-festival-di-strada-artisti-sordi-inclusion/` — HTTP 503
- `https://www.youtube.com/watch?v=TgZPDomCa_8` — robots_non_verificabile (robots.txt non raggiungibile (URLError))

## Canali YouTube del comune (2)

- Comune di Pescara (`UCY3SM7iISEafkDUSzYuaRhQ`, da sito): 1000 video caricati letti, 998 fuori tema scartati
- Comune di Pescara (`UCY3SM7iISEafkDUSzYuaRhQ`, da sito): 1000 video caricati letti, 998 fuori tema scartati

## Siti collegati dalle pagine pertinenti (non aperti)

- `https://api.whatsapp.com/send?text=https://www.comune.pescara.it/novita/agenzia-delle-entrate-il-nuovo-vademecum-su-tutti-i-servizi-fiscali-catastali-e-ipotecari/` «Whatsapp» — da `https://www.comune.pescara.it/novita/agenzia-delle-entrate-il-nuovo-vademecum-su-tutti-i-servizi-fiscali-catastali-e-ipotecari/`
- `https://www.protezionecivile.gov.it/` «https://www.protezionecivile.gov.it/» — da `https://www.comune.pescara.it/approfondimenti/protezione-civile/info-utili/`
- `https://rischi.protezionecivile.gov.it/it/meteo-idro/allertamento/` «https://rischi.protezionecivile.gov.it/it/meteo-idro/allertamento/» — da `https://www.comune.pescara.it/approfondimenti/protezione-civile/info-utili/`
- `https://emergenze.protezionecivile.gov.it/` «https://emergenze.protezionecivile.gov.it/» — da `https://www.comune.pescara.it/approfondimenti/protezione-civile/info-utili/`
- `https://volontariato.protezionecivile.gov.it/` «https://volontariato.protezionecivile.gov.it/» — da `https://www.comune.pescara.it/approfondimenti/protezione-civile/info-utili/`
- `https://www.it-alert.it/` «https://www.it-alert.it/» — da `https://www.comune.pescara.it/approfondimenti/protezione-civile/info-utili/`
- `https://iononrischio.protezionecivile.it/` «https://iononrischio.protezionecivile.it/» — da `https://www.comune.pescara.it/approfondimenti/protezione-civile/info-utili/`
- `https://terremoti.ingv.it/` «https://terremoti.ingv.it/» — da `https://www.comune.pescara.it/approfondimenti/protezione-civile/info-utili/`
- `https://idrogeo.isprambiente.it/app/` «https://idrogeo.isprambiente.it/app/» — da `https://www.comune.pescara.it/approfondimenti/protezione-civile/info-utili/`
- `https://protezionecivile.regione.abruzzo.it/` «https://protezionecivile.regione.abruzzo.it/» — da `https://www.comune.pescara.it/approfondimenti/protezione-civile/info-utili/`
- `https://allarmeteo.regione.abruzzo.it/bollettini` «https://allarmeteo.regione.abruzzo.it/bollettini» — da `https://www.comune.pescara.it/approfondimenti/protezione-civile/info-utili/`
- `https://servizi.protezionecivile.abruzzo.it/` «https://servizi.protezionecivile.abruzzo.it/» — da `https://www.comune.pescara.it/approfondimenti/protezione-civile/info-utili/`
- `https://sisma2016.gov.it/guide-e-utilita/` «pagina dedicata del sito del Commissario Straordinario» — da `https://www.comune.pescara.it/approfondimenti/ambiente/servizio-vulnerabilita-del-territorio-ambiente/indicazioni-operative-per-gli-interventi-di-restauro-e-ricostruzione-degli-edifici-di-interesse-culturale-integrate-da-specifiche-indicazioni-per-gli-edifici-di-culto-e-la-sicurezza-sismica-degli-edif/`
- `https://mappe.protezionecivile.gov.it/it/mappe-rischi/bollettino-di-criticita/` «clicca qui» — da `https://www.comune.pescara.it/novita/bollettino-di-criticita-del-giorno-08-luglio-2026-rischio-temporali-giallo/`

## C1 — pagine e documenti aperti (57 con segnali o documenti, 32 senza)

### Emergenza caldo, al via il piano del Comune di Pescara: assistenza ad anziani e persone fragili fino al 31 agosto - Comune di Pescara

`https://www.comune.pescara.it/novita/emergenza-caldo-al-via-il-piano-del-comune-di-pescara-assistenza-ad-anziani-e-persone-fragili-fino-al-31-agosto/` · html · da: seme · prof. 0 · 5324 car.
- accessibilità/disabilità: «Emergenza caldo, al via il piano del Comune di Pescara: assistenza ad anziani e persone fragili fino al 31 agosto - Comune di Pescara Vai ai contenuti Vai al footer Regione Abruzzo Accedi all'area personale Città di Pescara Medaglia d'Oro al Merito» ‖ «menti Seguici su: Facebook Youtube Instagram Home /Novità /Notizie /Emergenza caldo, al via il piano del Comune di Pescara: assistenza ad anziani e persone fragili fino al 31 agosto Emergenza caldo, al via il piano del Comune di Pescara: assistenza ad anziani e persone fragili fino al 31 agosto Dettagli della notizia L’» ‖ «2026 il “Piano Caldo” del Comune di Pescara, il servizio attivato ogni anno durante il periodo estivo per offrire sostegno alle persone anziane e ai cittadini fragili privi di una rete familiare, particolarmente esposti ai rischi legati alle elevate temperature. L’iniziativa, che resterà attiva fino al 31 agosto 2026, è sta» ‖ «tervento. Ma non è solo il Comune a garantire l’erogazione dei servizi grazie alla collaborazione con l’Associazione ISAV (che gestisce il P. U. F. Punto Unico Fragilità) i cui numeri dedicati, 350 089 40 08 – 351 603 06 43, saranno operativi dal lunedì al venerdì dalle 8:30 alle 13:30. Per il secondo anno consecutivo del Pi»
- allerta: «6 Data di scadenza: 31 Agosto 2026 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Luoghi A cura di Data di scadenza Argomenti» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»

### Protezione civile inclusiva Pescara

`https://www.ladolcevita.tv/protezione-civile-inclusiva-pescara` · html · da: C7 esterno q7 · prof. 0 · 7646 car.
- accessibilità/disabilità: «emergenze più accessibile. In particolare, il progetto ha promosso strumenti innovativi e protocolli capaci di garantire una comunicazione efficace con persone sorde e con disabilità sensoriali durante situazioni di rischio. I risultati della protezione civile inclusiva a Pescara Nel corso delle attività, i partner hanno sv» ‖ «siva sviluppati da Rescue Net. Inoltre, la protezione civile inclusiva a Pescara dedicherà particolare attenzione alla comunicazione del rischio per le persone sorde. I visitatori potranno così approfondire le buone pratiche nate dal confronto tra i partner europei. Associazioni e volontari protagonisti della giornata La ma» ‖ «azie alla cooperazione europea Rescue Net ha puntato sulla cooperazione internazionale, sull’innovazione sociale e sul coinvolgimento diretto delle persone con disabilità. Grazie a questo approccio, il progetto ha contribuito a rafforzare la capacità delle comunità locali di affrontare le emergenze in modo più equo, accessibile» ‖ «Dolce Vita SeguiLa Dolce Vita 4.0 su Facebook, X, Instagram,Tik Toke per non perderti inoltre, le ultime novità! Tags: Aurum Pescara, comunicazione persone sorde, emergenze accessibili, erasmus plus, inclusione emergenze, progetto europeo rescue net, protezione civile inclusiva pescara, protezione civile Pescara, Rescue»

### Soccorrere i sordi durante le emergenze, a Pescara i risultati del progetto Rescue - Abruzzo Speciale

`https://www.abruzzospeciale.it/2026/06/19/soccorrere-i-sordi-durante-le-emergenze-a-pescara-i-risultati-del-progetto-rescue/` · html · da: C7 esterno q9 · prof. 0 · 6454 car.
- accessibilità/disabilità: «Soccorrere i sordi durante le emergenze, a Pescara i risultati del progetto Rescue - Abruzzo Speciale x Regione Pescara Chieti L'Aquila Teramo Suggerim» ‖ «a in tempo reale Home Cronaca Politica Economia Salute Cultura Sport Video Contatti Pescara Chieti L’Aquila Teramo Regione Lo_Speciale Cronaca Soccorrere i sordi durante le emergenze, a Pescara i risultati del progetto Rescue 19 Giugno 2026 Andrea Rapino 1 minuto di lettura Sabato in piazza Salotto dimostrazio» ‖ «la gestione delle emergenze più inclusiva e accessibile, promuovendo strumenti e protocolli innovativi per garantire una comunicazione efficace con le persone sorde e con disabilità sensoriali. Nel corso del progetto sono stati realizzati percorsi di analisi dei bisogni, attività di co-progettazione con i beneficiari, modu» ‖ «conoscere da vicino gli strumenti di comunicazione inclusiva sviluppati dal progetto, con particolare attenzione alla comunicazione del rischio per le persone sorde. Facebook X Telegram Linkedin Whatsapp Email Pescara protezione civile rescue net Articoli simili 8 Novembre 2026 Pescara, isole ecologiche»
- allerta: «viluppati dal progetto, con particolare attenzione alla comunicazione del rischio per le persone sorde. Facebook X Telegram Linkedin Whatsapp Email Pescara protezione civile rescue net Articoli simili 8 Novembre 2026 Pescara, iso»

### Grande affluenza dei presenti al seminario App 112 Where Are U e Municipium a Pescara - Emergenza Sordi APS

`https://www.emergenzasordi.org/it/news/133655/grande-affluenza-dei-presenti-al-seminario-app-112-where-are-u-e-municipium-a-pescara` · html · da: C7 esterno q9 · prof. 0 · 3523 car.
- accessibilità/disabilità: «Grande affluenza dei presenti al seminario App 112 Where Are U e Municipium a Pescara - Emergenza Sordi APS Salta al contenuto principale Regione Lazio Emergenza Sordi APS Seguici su Cerca Emergenza Sordi APS Home Chi siamo Progetti Come sostenerci Tra» ‖ «o Progetti Come sostenerci Trasparenza Privacy Sistema Qualità Collaborazioni Richiesta di Patrocinio Contatti Seguici su Home > Notizie> Emergenza Sordi > Grande affluenza dei presenti al seminario App 112 Where Are U e Municipium a Pescara Grande affluenza dei presenti al seminario App 112 Where Are U e Mun» ‖ «rio a Pescara con oltre 60 presenti, presso la Sala Aurum, sulle due App “112 Where Are U” e “Municipium” Polizia Locale. Il relatore e presidente di Emergenza Sordi APS, Dott. Luca Rotondi, ha approfondito il funzionamento dell'applicazione “112 Where Are U” dell'AREU Lombardia che copre la Regione Abruzzo e altre 13 regio» ‖ «tato anche illustrato in maniera dettagliata il funzionamento dell’App Municipium Polizia Locale del Comune di Pescara per le chiamate di emergenza per persone sorde. Questo doppio servizio vuole contribuire ad una corretta rete di comunicazione “inclusiva” per le persone sorde, tale da consentire un accesso facilitato in c»
- allerta: «Grande affluenza dei presenti al seminario App 112 Where Are U e Municipium a Pescara - Emergenza Sordi APS Salta al contenuto principale Regione Lazio Emergenza S» ‖ «a di Patrocinio Contatti Seguici su Home > Notizie> Emergenza Sordi > Grande affluenza dei presenti al seminario App 112 Where Are U e Municipium a Pescara Grande affluenza dei presenti al seminario App 112 Where Are U e Municipium a P»

### L'arte non ha barriere. L'inclusione si vive insieme. - Emergenza Sordi APS

`https://www.emergenzasordi.org/it/news/133641/l-arte-non-ha-barriere-l-inclusione-si-vive-insieme` · html · da: C7 esterno q9 · prof. 0 · 3430 car.
- materiali citati: «insieme possiamo contribuire a costruire una società sempre più accessibile, inclusiva e aperta alle differenze. Vi aspettiamo a Pescara! Locandina ufficiale dell'evento Allegato 405.69 KB formato jpg PDF Scarica Condividi: Facebook Twitter Whatsapp Telegram LinkedIn Vedi azion»
- accessibilità/disabilità: «L'arte non ha barriere. L'inclusione si vive insieme. - Emergenza Sordi APS Salta al contenuto principale Regione Lazio Emergenza Sordi APS Seguici su Cerca Emergenza Sordi APS Home Chi siamo Progetti Come sostenerci Tra» ‖ «one si vive insieme. L'arte non ha barriere. L'inclusione si vive insieme. Pubblicato il 10 luglio 2026 • Pari opportunità , Salute , Sociale Emergenza Sordi APS è lieta di partecipare e sostenere la 5ª edizione del Festival di Strada “Artisti Sordi & Inclusion”, un evento - organizzato da Accessibilità & Eventi Dea» ‖ «abato 18 luglio 2026 Ore 20:00 – 24:00 Piazza Sacro Cuore – Pescara Una serata ricca di musica, spettacoli, comicità, magia e performance artistiche, dove la Lingua dei Segni Italiana (LIS) e l’accessibilità saranno protagoniste insieme all’arte, dimostrando che il talento non conosce barriere. Siamo orgogliosi di essere presenti ac» ‖ «rriere. Siamo orgogliosi di essere presenti accanto alle associazioni che ogni giorno promuovono i diritti, l’accessibilità e la piena inclusione delle persone sorde. Invitiamo tutti i nostri soci, sostenitori e cittadini a partecipare a questo importante appuntamento: insieme possiamo contribuire a costruire una società se»
- allerta: «Pescara! Locandina ufficiale dell'evento Allegato 405.69 KB formato jpg PDF Scarica Condividi: Facebook Twitter Whatsapp Telegram LinkedIn Vedi azioni Invia Stampa Ascolta Notizie correlate NUE 112 Campania, è già partita la prima f» ‖ «quarto comune della Calabria e terzo comune di Catanzaro ad attivare presto il servizio "SOS Emergenza Sordi" tramite l’App Municipium Emergenza Sordi APS al Convegno ANS per la Giornata Mondiale del Sordo 2026 Emergenza Sordi al Meeting Gio»
- documenti linkati: [Locandina ufficiale dell'evento](https://emergenza-sordi-aps-api.municipiumapp.it/s3/20157/allegati/pescara.jpg) · [PDF Scarica](https://emergenza-sordi-aps-api.municipiumapp.it/s3/20157/allegati/pescara.jpg)

### - Emergenza Sordi APS

`https://www.emergenzasordi.org/it/news-category/133641` · html · da: C7 esterno q9 · prof. 0 · 5942 car.
- accessibilità/disabilità: «- Emergenza Sordi APS Salta al contenuto principale Regione Lazio Emergenza Sordi APS Seguici su Cerca Emergenza Sordi APS Home Chi siamo Progetti Come sostenerci Tra» ‖ «istretti telefonici 089, 0828, 0974, 0975 Ciao a tutti, questo è un VideoLIS di aggiornamento dedicato all'app Where Are U dell'AREU Lombardia, serve a tutti, sordi e udenti, per chiamare il N... Pari opportunità Protezione Civile Salute Sociale Leggi di più 1 novembre 2026 Corso di Manovre Salvavita Pediatriche e BLS» ‖ «ute Sociale Leggi di più 1 ottobre 2026 Stalettì (CZ) quarto comune della Calabria e terzo comune di Catanzaro ad attivare presto il servizio "SOS Emergenza Sordi" tramite l’App Municipium Il Comune di Stalettì compie un passo fondamentale sul fronte dell'inclusione sociale e dell'innovazione tecnologica al servizio dei» ‖ «dell'innovazione tecnologica al servizio dei cittadini. È sta... Pari opportunità Protezione Civile Salute Sociale Leggi di più 29 settembre 2026 Emergenza Sordi APS al SICC 2026 Emergenza Sordi APS presente al SICC 2026 presso Istituto Superiore Anticendi - ISA a Roma, importante appuntamento internazionale che riunisc»
- allerta: «2026 con i distretti telefonici 089, 0828, 0974, 0975 Ciao a tutti, questo è un VideoLIS di aggiornamento dedicato all'app Where Are U dell'AREU Lombardia, serve a tutti, sordi e udenti, per chiamare il N... Pari opportunità Protezione Civil» ‖ «quarto comune della Calabria e terzo comune di Catanzaro ad attivare presto il servizio "SOS Emergenza Sordi" tramite l’App Municipium Il Comune di Stalettì compie un passo fondamentale sul fronte dell'inclusione sociale e dell'innovazione tec»

### Abili a proteggere : SOS Sordi Pescara: due app per aiutare le persone sorde in caso di emergenza

`https://www.abiliaproteggere.net/2021/06/30/sos-sordi-pescara-due-app-per-sordi-in-caso-di-emergenza/` · html · da: C7 esterno q9 · prof. 0 · 4917 car.
- accessibilità/disabilità: «Abili a proteggere : SOS Sordi Pescara: due app per aiutare le persone sorde in caso di emergenza abili a proteggere [email protected] Home Chi siamo Progetto Attività News Focu» ‖ «me Chi siamo Progetto Attività News Focus Mappa del sito Abili a proteggere > News > Emergenza > SOS Sordi Pescara: due app per aiutare le persone sorde in caso di emergenza SOS Sordi Pescara: due app per aiutare le persone sorde in caso di emergenza SOS sordi Pescara è il nuovo servizio con cui dal 26 giugno» ‖ «6 giugno le persone sorde possono chiedere soccorso alla Polizia municipale tramite app Dal 26 giugno è disponibile anche nel Comune di Pescara il servizio Sos Sordi rivolto alle persone sorde per le chiamate di emergenza e soccorso. Chiedere aiuto in caso di necessità ora sarà possibile grazie al nuovo servizio di pronto i» ‖ «intervento della Polizia Locale di Pescara per le persone sorde. La centrale operativa è attiva da lunedì a domenica dalle ore 7:30 alle 24:00. Il servizio SOS Sordi a Pescara è stato presentato il 26 giugno in conferenza stampa, grazie alla collaborazione tra il Comune di Pescara con il Sindaco Carlo Masci e l’assessore al»
- allerta: «Abili a proteggere : SOS Sordi Pescara: due app per aiutare le persone sorde in caso di emergenza abili a proteggere [email protected] Home Chi siamo Progetto» ‖ «o Progetto Attività News Focus Mappa del sito Abili a proteggere > News > Emergenza > SOS Sordi Pescara: due app per aiutare le persone sorde in caso di emergenza SOS Sordi Pescara: due app per aiutare le persone sorde in caso di e»
- video incorporati: q6BPOnl4QeI, Uf2fQK54gGU

### Abili a proteggere : Corso di formazione per la comunicazione efficace con le persone sorde in caso di emergenza per i Vigili del fuoco delle Marche

`https://www.abiliaproteggere.net/2024/05/28/corso-di-formazione-per-la-comunicazione-efficace-con-le-persone-sorde-in-caso-di-emergenza-per-i-vigili-del-fuoco-delle-marche/` · html · da: C7 esterno q9 · prof. 0 · 5790 car.
- accessibilità/disabilità: «Abili a proteggere : Corso di formazione per la comunicazione efficace con le persone sorde in caso di emergenza per i Vigili del fuoco delle Marche abili a proteggere [email protected] Home Chi siamo Progetto Attività News Focus Mappa» ‖ «Attività News Focus Mappa del sito Abili a proteggere > News > Seminari e convegni > Corso di formazione per la comunicazione efficace con le persone sorde in caso di emergenza per i Vigili del fuoco delle Marche Corso di formazione per la comunicazione efficace con le persone sorde in caso di emergenza per i Vig» ‖ «lle Marche Sabato 25 maggio presso il Comando Provinciale dei Vigili del Fuoco di Ancona si è tenuto un corso di formazione per la comunicazione con le persone sorde Si è svolto sabato 25 maggio presso il comando Provinciale dei Vigili del Fuoco di Ancona, il corso di formazione organizzato dalla Direzione Regionale Marche,» ‖ «Direzione Regionale Marche, rivolto ai Vigili del Fuoco dei comandi regionali. Tema della formazione, la sordità e le tecniche di comunicazione con le persone sorde in caso di emergenza. Il corso, pianificato nell’ambito del progetto approvato dalla Regione Marche denominato “SAIS – Sensibilizzazione, Accessibilità e Indip»
- allerta: «acy e Informativa Cookie Contatti Invia mail Indirizzo: via Vitorchiano, 2 00189 - Roma Tag Cloud accessibilità app disabili disabilità emergenza esercitazione fragili inclusione persone con disabilità Piano Comunale Protezione Civile»

### Abili a proteggere : A Pescara “FormAbili”, seminario sulla disabilità in emergenza per volontari di protezione civile

`https://www.abiliaproteggere.net/2016/11/16/a-pescara-formabili-seminario-sulla-disabilita-in-emergenza/` · html · da: C7 esterno q10 · prof. 0 · 4374 car.
- materiali citati: «artecipazione, tra gli altri, del Sottosegretario Regionale con delega alla Protezione Civile, Mario Mazzocca, che relazionerà sulle "Linee guida per la pianificazione comunale di emergenza, particolari misure di salvaguardia per le persone con ridotta autonomia". "FormAbili è il seminari»
- accessibilità/disabilità: «Abili a proteggere : A Pescara “FormAbili”, seminario sulla disabilità in emergenza per volontari di protezione civile abili a proteggere [email protected] Home Chi siamo Progetto Attività News Focus Mappa del sito» ‖ «ome Chi siamo Progetto Attività News Focus Mappa del sito Abili a proteggere > News > Seminari e convegni > A Pescara “FormAbili”, seminario sulla disabilità in emergenza per volontari di protezione civile A Pescara “FormAbili”, seminario sulla disabilità in emergenza per volontari di protezione civile Si svolgerà» ‖ «bili", dedicato ai volontari di protezione civile. Il seminario nasce dalla "necessità, in caso di disastri naturali, di tenere in considerazione soprattutto i bisogni specifici delle persone con disabilità in tutte le azioni svolte, usando i meccanismi della Protezione Civile". Il seminario è stato organizzato dal Comitato Regionale» ‖ «rgenza, particolari misure di salvaguardia per le persone con ridotta autonomia". "FormAbili è il seminario formativo organizzato da Anpas sulla gestione della disabilità in emergenza - spiega Mazzocca - L'obiettivo di informare, formare, specializzare le capacità dei soccorritori di protezione civile in emergenza, nonché integ»
- allerta: «acy e Informativa Cookie Contatti Invia mail Indirizzo: via Vitorchiano, 2 00189 - Roma Tag Cloud accessibilità app disabili disabilità emergenza esercitazione fragili inclusione persone con disabilità Piano Comunale Protezione Civile»
- documenti linkati: [simulazione-formabili-seminario-formativo.jpg](https://www.abiliaproteggere.net/wp-content/uploads/2021/05/simulazione-formabili-seminario-formativo.jpg)

### Emergenza caldo, al via il piano del Comune di Pescara: assistenza ad anziani e persone fragili fino al 31 agosto - Abruzzo Popolare

`https://www.abruzzopopolare.com/2026/06/27/emergenza-caldo-al-via-il-piano-del-comune-di-pescara-assistenza-ad-anziani-e-persone-fragili-fino-al-31-agosto/` · html · da: C7 esterno q11 · prof. 0 · 16202 car.
- materiali citati: «re di essere sempre a disposizione delle varie necessità. Quest’anno abbiamo previsto anche una campagna di divulgazione con la consegna di volantini agli studi medici, farmacie, supermercati in modo da poter arrivare quasi in maniera capillare a tutte le persone che ne hanno bisogno”. Co»
- accessibilità/disabilità: «Emergenza caldo, al via il piano del Comune di Pescara: assistenza ad anziani e persone fragili fino al 31 agosto - Abruzzo Popolare Skip to content SezioniSezioni Seleziona una categoria Abruzzo Emotions Altre Notizie Ambiente Associazioni» ‖ «tra idea Privacy Policy Cookie Policy Ricerca per: Home 2026 Giugno 27 Emergenza caldo, al via il piano del Comune di Pescara: assistenza ad anziani e persone fragili fino al 31 agosto Emergenza caldo, al via il piano del Comune di Pescara: assistenza ad anziani e persone fragili fino al 31 agosto È operativo il “Piano Ca» ‖ «ativo il “Piano Caldo” del Comune di Pescara, il servizio attivato ogni anno durante il periodo estivo per offrire sostegno alle persone anziane e ai cittadini fragili privi di una rete familiare, particolarmente esposti ai rischi legati alle elevate temperature. I dettagli del piano sono stati presentati questa mattina, nel» ‖ «, commenta l’assessore alle Politiche Sociali, Adelchi Sulpizio. “L’ondata di calore di questi giorni fa capire benissimo quanto sia complicato per una persona fragile, affrontare giornate come queste. Il nostro obiettivo è quello di essere loro d’aiuto e fare in modo che nelle ore più calde della giornata, dal lunedì alla d»

### Protezione civile inclusiva, si conclude a Pescara il progetto europeo Rescue Net con una giornata aperta alla città

`https://www.ilpescara.it/attualita/protezione-civile-inclusiva-pescara-evento-rescue-net.html` · html · da: C7 esterno q7 · prof. 0 · 6260 car.
- accessibilità/disabilità: «cui il Comune di Pescara è capofila, dedicato allo sviluppo di strumenti e protocolli per rendere la gestione delle emergenze più accessibile alle persone con disabilità sensoriali. L'appuntamento, in programma dalle 10 alle 17, rappresenta il momento conclusivo del progetto finanziato dal programma Erasmus+ KA210-ADU – Small-» ‖ «i comunicazione inclusiva messi a punto dal progetto, con particolare attenzione alle soluzioni pensate per garantire una comunicazione efficace con le persone sorde durante le situazioni di emergenza. Nel corso del progetto sono stati realizzati percorsi di analisi dei bisogni, attività di coprogettazione con i beneficiari» ‖ «rontare le emergenze attraverso un approccio basato sulla cooperazione internazionale, sull'innovazione sociale e sulla partecipazione attiva delle persone con disabilità. L'ingresso all'iniziativa di sabato è libero e aperto a tutta la cittadinanza. Scegli IlPescara come fonte preferita su Google News Leggi tutte le inch»
- allerta: «te pubblicità e un sostegno diretto al nostro lavoro, al prezzo di un caffè al mese. Scegli l'abbonamento Leggi dall'app L'app è gratuita: segui la tua città ovunque, sempre a portata di mano. Scarica l'app Hai già un account? Accedi»

### Rescue Net: a Pescara la chiusura del progetto europeo sulla protezione civile inclusiva - Notizie - NUOVO Cityrumors Abruzzo Notizie

`https://www.cityrumorsabruzzo.it/pescara/rescue-net-a-pescara-la-chiusura-del-progetto-europeo-sulla-protezione-civile-inclusiva.html` · html · da: C7 esterno q9 · prof. 0 · 7247 car.
- accessibilità/disabilità: «la gestione delle emergenze più inclusiva e accessibile, promuovendo strumenti e protocolli innovativi per garantire una comunicazione efficace con le persone sorde e con disabilità sensoriali durante situazioni di rischio ed emergenza. Nel corso del progetto sono stati realizzati percorsi di analisi dei bisogni, attività» ‖ «conoscere da vicino gli strumenti di comunicazione inclusiva sviluppati dal progetto, con particolare attenzione alla comunicazione del rischio per le persone sorde. L’evento rappresenta un’importante occasione di sensibilizzazione e confronto sui temi dell’inclusione, della sicurezza e della partecipazione attiva dei citt» ‖ «SCUE NET a livello europeo. Attraverso un approccio basato sulla cooperazione internazionale, sull’innovazione sociale e sulla partecipazione delle persone con disabilità, RESCUE NET ha contribuito a rafforzare la capacità delle comunità locali di rispondere alle emergenze in modo più equo, accessibile e inclusivo. L’ingresso è»
- allerta: «ra del progetto europeo sulla protezione civile inclusiva - Notizie - NUOVO Cityrumors Abruzzo Notizie ACCEDI AL CANALE WHATSAPP E RICEVI LE TOP NEWS DEL GIORNO: ACCEDI AL CANALE lunedì, Novembre 9 2026 Ultime notizie Tortoreto, furto di oli» ‖ «a Pineto Ricercato in Romania fermato ad Alba Adriatica mentre fa spesa nel supermercato Facebook X You Tube Instagram WhatsApp Accedi Un articolo a caso Barra laterale Menu Cerca per Home Prima Pagina Teramo Pescara Chieti L’Aquila Spo»

### Covid-19: nuove regole sulle mascherine e proroga stato di emergenza al 31 gennaio 2021 - Comune di Pescara

`https://www.comune.pescara.it/novita/covid-19-nuove-regole-sulle-mascherine-e-proroga-stato-di-emergenza-al-31-gennaio-2021/` · html · da: seme · prof. 0 · 5872 car.
- accessibilità/disabilità: «ci si trovi in una situazione di continuativo isolamento“. Restano esclusi da tali obblighi i bambini di età inferiore ai sei anni, i soggetti con patologie o disabilità incompatibili con l’uso della mascherina e coloro che per interagire con questi ultimi versino nella stessa incompatibilità. Inoltre, l’uso della mascherina n»
- allerta: «n si è da soli). Data di pubblicazione: 07 Ottobre 2020 Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione A cura di Descrizione Dall’8 ottobre 2020 obbli» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»

### Pescara guida RESCUE NET: progetto europeo per una Protezione Civile inclusiva

`https://www.abruzzonews.eu/pescara-guida-rescue-net-progetto-europeo-per-una-protezione-civile-inclusiva-682296.html` · html · da: C7 esterno q4 · prof. 0 · 3714 car.
- accessibilità/disabilità: «artner. Il progetto punta a rafforzare le competenze dei volontari della Protezione Civile, promuovendo protocolli operativi accessibili anche alle persone con disabilità sensoriali. Formazione, inclusione e cooperazione europea Il progetto prevede: Formazione dei volontari sulla comunicazione accessibile e sull’uso della lingu»
- allerta: «Abruzzonews 12 Novembre 2025 scritto da Redazione Abruzzonews 12 Novembre 2025 Condividi FacebookTwitterLinkedinWhatsapp 113 PESCARA – È partito ufficialmente il progetto europeo RESCUE NET – Rete Europea per una Protezione Civile Inclusi» ‖ «L'Opinionista © since 2008 - Abruzzonews supplemento a L'Opinionista Giornale Online reg. tribunale Pescara n.08/2008 - iscrizione al ROC n°17982 - P.iva 01873660680 Informazione Abruzzo: chi siamo, contatta la Redazione, pubblicità, archivio notizie»

### Protezione civile inclusiva, a Pescara l’evento finale di Rescue Net – Notizie d'Abruzzo

`https://www.notiziedabruzzo.it/brevi/protezione-civile-inclusiva-a-pescara-levento-finale-di-rescue-net.html` · html · da: C7 esterno q9 · prof. 0 · 4276 car.
- accessibilità/disabilità: «cia. Rescue Net punta a rendere la gestione delle emergenze più inclusiva e accessibile, con strumenti e protocolli per migliorare la comunicazione con persone sorde e con disabilità sensoriali durante situazioni di rischio. Nel corso del progetto sono stati realizzati percorsi di analisi dei bisogni, attività di co-progett»
- allerta: «ngresso all’appuntamento in piazza della Rinascita è libero. Views: 415 Condividi Facebook LinkedIn Twitter Whatsapp Tags aurum pescara protezione civile rescue net Di Redazione Notizie D'Abruzzo Prec. Raccolta dei rifiuti porta a po» ‖ «Nome * Email * Sito web Salva il mio nome, email e sito web in questo browser per la prossima volta che commento. Δ Iscriviti al nostro Canale Youtube Notizie d'Abruzzo TV Video, interviste, eventi e approfondimenti dal territorio. GUARDA IL»
- documenti linkati: [protezione-civile-abruzzo_0.jpg](https://www.notiziedabruzzo.it/wp-content/uploads/2021/03/protezione-civile-abruzzo_0.jpg) · [Whatsapp](https://api.whatsapp.com/send?text=Guarda questo articolo: https://www.notiziedabruzzo.it/?p=126807&description=Protezione+civile+inclusiva%2C+a+Pescara+l%E2%80%99evento+finale+di+Rescue+Net&media=https://www.notiziedabruzzo.it/wp-content/uploads/2021/03/protezione-civile-abruzzo_0-660x330.jpg)

### Rescue Net - Comune di Pescara

`https://www.comune.pescara.it/approfondimenti/progetti-europei/rescue-net/` · html · da: seme · prof. 0 · 9962 car.
- accessibilità/disabilità: «mus+ – Educazione degli Adulti (KA210), nato per rendere i sistemi di protezione civile più inclusivi, accessibili e resilienti, soprattutto per le persone con disabilità sensoriali. Project Code: 2025-1-IT02-KA210-ADU-000357907 Erasmus+ KA210-ADU – Adult Education About the Project RESCUE NET is a European project funded by t» ‖ «mme – Adult Education (KA210), aimed at making civil protection systems more inclusive, accessible, and resilient, with a specific focus on people with sensory disabilities. Coordinated by the Municipality of Pescara (Italy), in partnership with Social Enterprise Puzzle (Greece) and the Municipality of Kapaklı (Türkiye), the pr» ‖ «ativi inclusivi, testati tramite esercitazioni pratiche. • Formare 100 volontari e operatori di protezione civile sull’uso di linguaggi accessibili, tra cui la Lingua dei Segni Internazionale (IS). • Sviluppare una piattaforma digitale interattiva con materiali formativi accessibili. • Realizzare una campagna di sensibilizzazione rivo» ‖ «otocols INTRODUCTION – VIDEO 1 from PUZZLE NEEDS ANALYSIS The RESCUE NET Needs Analysis, involving 175 participants in Italy and Turkey, found that people with disabilities—especially Deaf individuals—face significant barriers during emergencies due to inaccessible communication, limited preparedness, and inadequate inclusion i»
- allerta: «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»

### Avviso Pubblico di manifestazione di interesse all'iscrizione nell'elenco di interpreti LIS del Comune di Pescara - Comune di Pescara

`https://www.comune.pescara.it/novita/avviso-pubblico-di-manifestazione-di-interesse-alliscrizione-nellelenco-di-interpreti-lis-del-comune-di-pescara/` · html · da: seme · prof. 0 · 5894 car.
- accessibilità/disabilità: «Avviso Pubblico di manifestazione di interesse all'iscrizione nell'elenco di interpreti LIS del Comune di Pescara - Comune di Pescara Vai ai contenuti Vai al footer Regione Abruzzo Accedi all'area personale Città di Pescara Medaglia d'Oro al Mer» ‖ «omenti Seguici su: Facebook Youtube Instagram Home /Novità /Avvisi /Avviso Pubblico di manifestazione di interesse all’iscrizione nell’elenco di interpreti LIS del Comune di Pescara Avviso Pubblico di manifestazione di interesse all’iscrizione nell’elenco di interpreti LIS del Comune di Pescara Dettagli della notizia» ‖ «e Allegati A cura di Data di scadenza Argomenti Descrizione Oggetto Avviso Pubblico di manifestazione di interesse all'iscrizione nell'elenco di interpreti LIS del Comune di Pescara Istruzioni F.A.Q. Domanda 1: rispetto al requisito “corso di aggiornamento “ sono da considerarsi validi anche i corsi aventi come tema» ‖ «o di domanda deve essere sottoscritto con apposizione di firma autografa o firma digitale. Domanda 3: per attestato di due prestazioni lavorative di interprete LIS, in simultanea, fanno fede le ricevute che ho emesso ? O sono indispensabili i contratti o lettere di incarico? Risposta : Sì, sono ammesse quali attestazioni»
- allerta: «Avviso Pubblico di manifestazione di interesse all'iscrizione nell'elenco di interpreti LIS del Comune di Pescara - Comune di Pescara Vai ai contenuti Vai al footer Regione Abru» ‖ «nti Seguici su: Facebook Youtube Instagram Home /Novità /Avvisi /Avviso Pubblico di manifestazione di interesse all’iscrizione nell’elenco di interpreti LIS del Comune di Pescara Avviso Pubblico di manifestazione di interesse all’iscrizione nell’»
- documenti linkati: [determina__n.gen_._1313_approvazione_elenco_lis (PDF 424.26 kB)](https://www.comune.pescara.it/app/uploads/2025/07/determina__n.gen_._1313_approvazione_elenco_lis.pdf) · [elenco_interpreti_lis_Comune_Pescara (PDF 37.26 kB)](https://www.comune.pescara.it/app/uploads/2025/07/elenco_interpreti_lis_Comune_Pescara.pdf) · [det_nomina_commissione_n._1259_del_04.07.2022 (PDF 546.47 kB)](https://www.comune.pescara.it/app/uploads/2025/07/det_nomina_commissione_n._1259_del_04.07.2022.pdf) · [CV_CONTE (PDF 96.92 kB)](https://www.comune.pescara.it/app/uploads/2025/07/CV_CONTE.pdf) · [CV_MASSIMI (PDF 368.34 kB)](https://www.comune.pescara.it/app/uploads/2025/07/CV_MASSIMI.pdf) · [CV_MIGNOGNA (PDF 363.14 kB)](https://www.comune.pescara.it/app/uploads/2025/07/CV_MIGNOGNA.pdf) · [det_00992_27-05-2022_approvazione_Avviso (PDF 319.32 kB)](https://www.comune.pescara.it/app/uploads/2025/07/det_00992_27-05-2022_approvazione_Avviso.pdf) · [AVVISO-DA-PUBBLICARE (PDF 808.65 kB)](https://www.comune.pescara.it/app/uploads/2025/07/AVVISO-DA-PUBBLICARE.pdf) · [Allegato-A-_Modulo-domanda- (PDF 851.70 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Allegato-A-_Modulo-domanda-.pdf) · [N_15_INFORMATIVA-GENERALIZZA-SS-FORMAZIONE-ELENCHI-AZIENDE (PDF 292.36 kB)](https://www.comune.pescara.it/app/uploads/2025/07/N_15_INFORMATIVA-GENERALIZZA-SS-FORMAZIONE-ELENCHI-AZIENDE.pdf) · [verbale-n.-3 (PDF 161.31 kB)](https://www.comune.pescara.it/app/uploads/2025/07/verbale-n.-3.pdf)

### Rinnovo protocollo di intesa con l'Ente Nazionale Sordi - Questura di Pescara | Polizia di Stato

`https://questure.poliziadistato.it/it/Pescara/articolo/154759c8ac24c62fa394889101` · html · da: C7 esterno q9 · prof. 0 · 5636 car.
- accessibilità/disabilità: «Rinnovo protocollo di intesa con l'Ente Nazionale Sordi - Questura di Pescara | Polizia di Stato Navigazione Ministero dell'Interno Italia.gov Doppiavela Poliziamoderna Commissariato PS Online PON Legalità 112NUE P» ‖ «CARA ( Dove siamo) telefono: 08520571 email: Vedasi sezione Orari ed Uffici facebook Pescara Iniziative Rinnovo protocollo di intesa con l'Ente Nazionale Sordi CONDIVIDI La Polizia di Stato ha promosso con l’Ente Nazionale Sordi (ENS) il “Progetto S.O.S. Sordi”, che nella provincia di Pescara è già attivo dal mese di» ‖ «rativo un servizio di emergenza direttamente connesso alla Centrale Operativa “113” tramite una applicazione per smartphone e tablet, che consente alla persona sorda di inviare segnalazioni di emergenza alle Sale Operative delle Questure, corredata da elementi utili alla gestione dell’urgenza, permettendogli di allertare co» ‖ «odice della Strada e sulle specifiche funzionalità dell’applicativo disponibile per le chiamate di emergenza. Il Pres. ASTORE rende noto che: “L’Ente Nazionale Sordi opera dal 1932 per la tutela dei diritti e la salvaguardia degli interessi dei sordi e dei sordo-ciechi, nonché per la promozione di ogni attività volta a favo»
- allerta: «tampa Iniziative Poliziamoderna MULTIMEDIA La polizia su YouTube La polizia su Facebook La polizia su X La polizia su Telegram La polizia su Instagram Tecnologica e comunicazione I Calendari della Polizia di Stato Gallerie fotografiche La musica» ‖ «emergenza alle Sale Operative delle Questure, corredata da elementi utili alla gestione dell’urgenza, permettendogli di allertare con immediatezza le forze di polizia, e consentendo il loro pronto intervento. In data 16 Settembre scorso la Questura»
- video incorporati: BLnKr2loGW8

### Pescara attiva Piano Caldo

`https://www.ladolcevita.tv/pescara-attiva-piano-caldo` · html · da: C7 esterno q11 · prof. 0 · 8348 car.
- materiali citati: «o per cercare di essere sempre a disposizione”. Tra le azioni previste dal comune di Pescara per il Piano Emergenza Caldo rientra anche una campagna informativa più capillare. Infatti, il Comune distribuirà volantini negli studi medici, nelle farmacie e nei supermercati. In questo modo, l’amministra»
- accessibilità/disabilità: «Pescara attiva Piano Caldo Pescara attiva il Piano Emergenza Caldo: aiuti per anziani e fragili Search for: Home LDV Story Copertine Il Salotto de La Dolce Vita Editoriali News Informazione In primo piano Attualità Editoriale Sguardi dal Mondo Politica» ‖ «in arrivo Abruzzo-Utile, Attualità, In primo piano, Informazione, News, Salute 27 Giugno 2026 Pescara attiva il Piano Emergenza Caldo: aiuti per anziani e fragili da Cinzia 0 0 Pescara attiva il Piano Emergenza Caldo per assistere anziani e cittadini fragili durante le giornate segnate dalle alte temperature. Il se» ‖ «ivo è chiaro. Infatti, l’amministrazione vuole proteggere le persone più esposte ai rischi del caldo. In particolare, il piano si rivolge ad anziani, cittadini fragili e persone senza una rete familiare. Il Piano Emergenza Caldo a Pescara fino al 31 agosto Il servizio nasce in risposta all’emergenza nazionale legata all’onda» ‖ «ato l’avvio del Piano Caldo”, ha dichiarato l’assessore Adelchi Sulpizio. “L’ondata di calore di questi giorni fa capire quanto sia complicato, per una persona fragile, affrontare giornate come queste”. Secondo Sulpizio, il piano serve soprattutto a evitare uscite nelle ore più calde. Inoltre, consente alle persone fragili d»

### Comune di Pescara - Medaglia d'Oro al Merito Civile

`https://www.comune.pescara.it/` · html · da: seme · prof. 0 · 8097 car.
- accessibilità/disabilità: «ppartenenti al patrimonio disponibile del Comune di Pescara Avviso pubblico iscrizione catalogo erogatori di servizi “Fondo per l’inclusione delle persone con disabilità - Interventi a favore delle persone con disturbo dello spettro autistico” Avviso pubblico beneficiari del “Fondo per l’inclusione delle persone con disabilit»
- allerta: «ura, modifica, volturazione o revoca di passo carrabile Pagamento di una sanzione Accesso documentale Asilo nido: iscrizione al servizio Trasporto scolastico: iscrizione al servizio Tutti i servizi Tutte le notizie notizia 06 Nov 26 L'8» ‖ «pubblica per la vendita di beni immobili appartenenti al patrimonio disponibile del Comune di Pescara Avviso pubblico iscrizione catalogo erogatori di servizi “Fondo per l’inclusione delle persone con disabilità - Interventi a favore delle persone»

### Agenzia delle Entrate: il nuovo vademecum su tutti i servizi fiscali, catastali e ipotecari - Comune di Pescara

`https://www.comune.pescara.it/novita/agenzia-delle-entrate-il-nuovo-vademecum-su-tutti-i-servizi-fiscali-catastali-e-ipotecari/` · html · da: seme · prof. 0 · 5071 car.
- materiali citati: «Agenzia delle Entrate: il nuovo vademecum su tutti i servizi fiscali, catastali e ipotecari - Comune di Pescara Vai ai contenuti Vai al footer Regione Abruzzo Accedi all'area p» ‖ «Pescara100 Istruzione Tutti gli argomenti Seguici su: Facebook Youtube Instagram Home /Novità /Notizie /Agenzia delle Entrate: il nuovo vademecum su tutti i servizi fiscali, catastali e ipotecari Agenzia delle Entrate: il nuovo vademecum su tutti i servizi fiscali, catastali e ipoteca» ‖ «servizi fiscali, catastali e ipotecari dell’Agenzia delle Entrate L’Agenzia delle Entrate ha pubblicato un’interessante ed esaustiva guida/vademecum sugli ‘attrezzi’ del Fisco, cioè tutte le possibilità, le modalità e gli strumenti a disposizione per accedere ai servizi fiscali, catastal»
- allerta: «delle Entrate. Data di pubblicazione: 12 Novembre 2020 Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione A cura di Descrizione La guida illustra tutte l» ‖ «e sia alle funzionalità sul sito internet, quelle on e-mail o posta elettronica certificata (PEC), quelle fruibili dall’App mobile dell’Agenzia o prenotando un appuntamento in ufficio. I servizi del Fisco italiano: meglio online Nella premessa»

### Dichiarazione dei redditi 2020: ecco il vademecum del Fisco - Comune di Pescara

`https://www.comune.pescara.it/novita/dichiarazione-dei-redditi-2020-ecco-il-vademecum-del-fisco/` · html · da: seme · prof. 0 · 6355 car.
- materiali citati: «Dichiarazione dei redditi 2020: ecco il vademecum del Fisco - Comune di Pescara Vai ai contenuti Vai al footer Regione Abruzzo Accedi all'area personale Città di Pescara Medaglia d'Or» ‖ «00 Istruzione Tutti gli argomenti Seguici su: Facebook Youtube Instagram Home /Novità /Notizie /Dichiarazione dei redditi 2020: ecco il vademecum del Fisco Dichiarazione dei redditi 2020: ecco il vademecum del Fisco Dettagli della notizia L’Agenzia delle Entrate ha pubblicato il docu» ‖ «puntuale come ogni anno, da parte dell’Agenzia delle Entrate, la guida aggiornata alla dichiarazione dei redditi delle persone fisiche, il Vademecum per la dichiarazione dei redditi che interessa tutti i contribuenti, professionisti tecnici inclusi. Le informazioni sulla dichiarazione de»
- allerta: «dri del 730/2020. Data di pubblicazione: 08 Luglio 2020 Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione A cura di Descrizione L’Agenzia delle Entrate h» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»

### Piano Comunale Contesto Normativo - Comune di Pescara

`https://www.comune.pescara.it/approfondimenti/protezione-civile/il-piano-emergenziale/piano-comunale-contesto-normativo/` · html · da: seme · prof. 0 · 13249 car.
- materiali citati: «co e idraulico (base dei moderni sistemi di criticità/allerta). 2007–2008 – Standard operativi per i Piani e per la gestione emergenze: il “Manuale operativo” (2007) e la Direttiva PCM 03/12/2008 consolidano l’approccio per centri operativi, funzioni di supporto e procedure di attivazio» ‖ «rotezione Civile e rafforza l’assetto regionale; la legge è stata poi modificata/integrata (es. L.R. 20/2021). La Regione ha adottato Linee guida per la pianificazione comunale e intercomunale, aggiornate e coerenti con gli indirizzi nazionali; sono richiamate come riferimento operativo p» ‖ «Ufficiale – Regioni): https://www.gazzettaufficiale.it/atto/regioni/caricaDettaglioAtto/originario?atto.codiceRedazionale=22R00083 – Linee Guida per la Pianificazione Comunale e Intercomunale di Emergenza (Regione Abruzzo – documento operativo): https://protezionecivile.regione.abruzzo.i»
- allerta: «ee potenzialmente coinvolte; il modello di intervento (chi fa cosa, con quali risorse e in quali tempi); le modalità di allertamento, comunicazione ai cittadini, aree di emergenza, assistenza alla popolazione e ripristino dei servizi essenziali. Perché» ‖ «20 anni la normativa ha reso la pianificazione comunale sempre più standardizzata, coordinata e collegata ai sistemi di allertamento e ai piani sovraordinati. Tappe principali (in sintesi): 2001 – Coordinamento operativo nazionale: con il L. 343/2001 c»

### Avviso di allerta meteo - Comune di Pescara

`https://www.comune.pescara.it/novita/avviso-di-allerta-meteo/` · html · da: seme · prof. 0 · 6193 car.
- allerta: «Avviso di allerta meteo - Comune di Pescara Vai ai contenuti Vai al footer Regione Abruzzo Accedi all'area personale Città di Pescar» ‖ «escara100 Istruzione Tutti gli argomenti Seguici su: Facebook Youtube Instagram Home /Novità /Comunicati /Avviso di allerta meteo Avviso di allerta meteo Dettagli della notizia Avviso di allerta meteo Data di pubblicazione: 31 Marzo 2026»
- documenti linkati: [allerta_gialla (JPG 327.65 kB)](https://www.comune.pescara.it/app/uploads/2026/03/allerta_gialla.jpg)

### Proposta di variante al PSDA del LUGLIO 2025 – Piano Stralcio Difesa dalle Alluvioni (PSDA) – tratto terminale del Fiume Pescara - Comune di Pescara

`https://www.comune.pescara.it/approfondimenti/ambiente/servizio-vulnerabilita-del-territorio-ambiente/organizzazione-e-attivita-del-servizio-vulnerabilita-del-territorio-ambiente-2/proposta-di-variante-al-psda-del-luglio-2025-piano-stralcio-difesa-dalle-alluvioni-psda/` · html · da: seme · prof. 0 · 6660 car.
- allerta: «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [Decreto n. 145/2025](https://www.comune.pescara.it/app/uploads/2025/07/Decreto-n.-1452025.pdf) · [Decreto n. 145/2025](https://www.comune.pescara.it/app/uploads/2025/07/Decreto-n.-1452025-1.pdf) · [Proposta di aggiornamento del PSDA](https://www.comune.pescara.it/app/uploads/2025/07/psda_prop_2025_aterno_pescara_sagitt_7.2.07.pe_.01.pdf) · [Relazione illustrativa dello studio idraulico](https://www.comune.pescara.it/app/uploads/2025/07/Relazione-illustrativa-dello-studio-idraulico.pdf) · [Norme Tecniche del PSDA](https://www.comune.pescara.it/app/uploads/2025/07/Norme-Tecniche-del-PSDA.pdf) · [Relazione idrologica](https://www.comune.pescara.it/app/uploads/2026/10/RelazioneIdrologia.pdf) · [delimitazione bacino](https://www.comune.pescara.it/app/uploads/2026/10/A1.0.pdf) · [Stima delle piogge indice md – Mappa con le isolinee dei valori di m1](https://www.comune.pescara.it/app/uploads/2026/10/A1.1-m1.pdf) · [Stima delle piogge indice md – Mappa con le isolinee dei valori di n](https://www.comune.pescara.it/app/uploads/2026/10/A1.2-n.pdf) · [Tempi di ritorno 20 anni – h1](https://www.comune.pescara.it/app/uploads/2026/10/A1.3-h1-20.pdf) · [Tempi di ritorno 20 anni – n(T)](https://www.comune.pescara.it/app/uploads/2026/10/A1.4-n-20.pdf) · [Tempi di ritorno 50 anni – h1](https://www.comune.pescara.it/app/uploads/2026/10/A1.5-h1-50.pdf)

### Piano di Protezione Civile - Comune di Pescara

`https://www.comune.pescara.it/approfondimenti/protezione-civile/il-piano-emergenziale/piano-di-protezione-civile/` · html · da: seme · prof. 0 · 3344 car.
- allerta: «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [Piano Protezione civile Comunale Pescara 2026](https://www.comune.pescara.it/app/uploads/2026/10/Piano-Protezione-civile-Comunale-Pescara-2026.pdf) · [Aree di protezione civile](https://www.comune.pescara.it/app/uploads/2026/10/Aree-di-protezione-civile.pdf) · [Specifiche rischio SANITARIO – PANDEMIA](https://www.comune.pescara.it/app/uploads/2026/10/Specifiche-rischio-SANITARIO-PANDEMIA.pdf) · [Specifiche rischio blackout e manifestazioni pubbliche](https://www.comune.pescara.it/app/uploads/2026/10/Specifiche-rischio-blackout-e-manifestazioni-pubbliche.pdf) · [CR6 Localizzazione Presidi Territoriale](https://www.comune.pescara.it/app/uploads/2026/10/CR6-Localizzazione-Presidi-Territoriale.pdf) · [CR5 – Edifici Strategici](https://www.comune.pescara.it/app/uploads/2026/10/CR5-Edifici-Strategici.pdf) · [CR4 – Rischio incendi_Modulo_V1.1](https://www.comune.pescara.it/app/uploads/2026/10/CR4-Rischio-incendi_Modulo_V1.1.pdf) · [CR2 – Rischio idraulico e idrogeologico Modulo_V1.1](https://www.comune.pescara.it/app/uploads/2026/10/CR2-Rischio-idraulico-e-idrogeologico-Modulo_V1.1.pdf) · [CR1 – Comunicazione_Modulo_V1.1](https://www.comune.pescara.it/app/uploads/2026/10/CR1-Comunicazione_Modulo_V1.1.pdf) · [COC – Struttura e funzioni_Modulo_V1.1](https://www.comune.pescara.it/app/uploads/2026/10/COC-Struttura-e-funzioni_Modulo_V1.1.pdf) · [CH2 Risorse_Materiali_Modulo_V1.1](https://www.comune.pescara.it/app/uploads/2026/10/CH2-Risorse_Materiali_Modulo_V1.1.pdf) · [CH2 Risorse_ Mezzi_Modulo_V1.1](https://www.comune.pescara.it/app/uploads/2026/10/CH2-Risorse_-Mezzi_Modulo_V1.1.pdf)

### Indicazioni operative per gli interventi di restauro e ricostruzione degli edifici di interesse culturale integrate da specifiche indicazioni per gli edifici di culto e la sicurezza sismica degli edifici di interesse culturale - Comune di Pescara

`https://www.comune.pescara.it/approfondimenti/ambiente/servizio-vulnerabilita-del-territorio-ambiente/indicazioni-operative-per-gli-interventi-di-restauro-e-ricostruzione-degli-edifici-di-interesse-culturale-integrate-da-specifiche-indicazioni-per-gli-edifici-di-culto-e-la-sicurezza-sismica-degli-edif/` · html · da: seme · prof. 0 · 4497 car.
- allerta: «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [Decreto n. 456 del 13/10/2022](https://www.comune.pescara.it/app/uploads/2025/07/DECRETO-N.-456_2022-Linee-guida-edifici-culturali-e-di-culto-allegati_signed_signed.pdf)

### Piano di rischio aeroportuale - Comune di Pescara

`https://www.comune.pescara.it/approfondimenti/urbanistica/pianificazione_generale_e_di_settore/piano-regolatore-generale-vigente-prg/piano-di-rischio-aeroportuale/` · html · da: seme · prof. 0 · 4176 car.
- allerta: «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [Delibera CC 41 del 23:04:24](https://www.comune.pescara.it/app/uploads/2025/11/Delibera-CC-41-del-230424.pdf) · [Tav.-9-Planimetrie-volumi-esistenti-e-di-previsione.pdf-signed_signed](https://www.comune.pescara.it/app/uploads/2025/11/Tav.-9-Planimetrie-volumi-esistenti-e-di-previsione.pdf-signed_signed.pdf) · [Tav.-8.2-Mappa-tematica-della-densita-di-edifici-ad-uso-residenziale_signed](https://www.comune.pescara.it/app/uploads/2025/11/Tav.-8.2-Mappa-tematica-della-densita-di-edifici-ad-uso-residenziale_signed-2.pdf) · [Tav.-8.1-Mappa-tematiche-delle-densita-di-edifici-ad-uso-residenziale-distinte-per-numero-di-piani_s](https://www.comune.pescara.it/app/uploads/2025/11/Tav.-8.1-Mappa-tematiche-delle-densita-di-edifici-ad-uso-residenziale-distinte-per-numero-di-piani_signed-1.pdf) · [Tav.-8-Mappa-tematica-della-densita-abitativa_signed](https://www.comune.pescara.it/app/uploads/2025/11/Tav.-8-Mappa-tematica-della-densita-abitativa_signed-2.pdf) · [Tav.-7-Iindividuazione-degli-elementi-sensibili-Circolare-ENAC-del-20.10.2011_signed](https://www.comune.pescara.it/app/uploads/2025/11/Tav.-7-Iindividuazione-degli-elementi-sensibili-Circolare-ENAC-del-20.10.2011_signed.pdf) · [Tav.-6-Monitoraggio-degli-interventi-edilizio-urbanistici_signed](https://www.comune.pescara.it/app/uploads/2025/11/Tav.-6-Monitoraggio-degli-interventi-edilizio-urbanistici_signed-2.pdf) · [Tav.-5-Ricognizione-delle-sottozone-del-PRG-ricadenti-allinterno-delle-aree-di-rischio_signed](https://www.comune.pescara.it/app/uploads/2025/11/Tav.-5-Ricognizione-delle-sottozone-del-PRG-ricadenti-allinterno-delle-aree-di-rischio_signed-2.pdf) · [Tav.-4-Sottozone-del-PRG-ricadenti-allinterno-delle-aree-di-rischio_signed](https://www.comune.pescara.it/app/uploads/2025/11/Tav.-4-Sottozone-del-PRG-ricadenti-allinterno-delle-aree-di-rischio_signed-2.pdf) · [Tav.-3-Estensione-aree-di-rischio-sul-territorio-comunale_signed](https://www.comune.pescara.it/app/uploads/2025/11/Tav.-3-Estensione-aree-di-rischio-sul-territorio-comunale_signed-2.pdf) · [Tav.-2.2-Piano-Regionale-Paesistico_signed](https://www.comune.pescara.it/app/uploads/2025/11/Tav.-2.2-Piano-Regionale-Paesistico_signed-2.pdf) · [Tav.-2.1-Piano-Stralcio-Difesa-Alluvioni_signed](https://www.comune.pescara.it/app/uploads/2025/11/Tav.-2.1-Piano-Stralcio-Difesa-Alluvioni_signed-2.pdf)

### Normativa antisismica e idrogeologica - Comune di Pescara

`https://www.comune.pescara.it/approfondimenti/ambiente/servizio-vulnerabilita-del-territorio-ambiente/organizzazione-e-attivita-del-servizio-vulnerabilita-del-territorio-ambiente-2/normativa-antisismica-e-idrogeologica-organizzazione-e-attivita-del-servizio-vulnerabilita-del-territorio/` · html · da: seme · prof. 0 · 4284 car.
- allerta: «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [Relazione Illustrativa](https://www.comune.pescara.it/app/uploads/2025/07/Relazione-Illustrativa.pdf) · [Attestato di Validazione](https://www.comune.pescara.it/app/uploads/2025/07/Attestato-di-Validazione.pdf) · [Delibera di Consiglio Comunale n. 19 del 25 febbraio 2016](https://www.comune.pescara.it/app/uploads/2025/07/Delibera-di-Consiglio-Comunale-n.-19-del-25-febbraio-2016.pdf)

### La proposta di variante al PSDA del LUGLIO 2025 - Piano Stralcio Difesa dalle Alluvioni (PSDA) - Comune di Pescara

`https://www.comune.pescara.it/approfondimenti/ambiente/servizio-vulnerabilita-del-territorio-ambiente/organizzazione-e-attivita-del-servizio-vulnerabilita-del-territorio-ambiente-2/piano-stralcio-difesa-dalle-alluvioni-psda-organizzazione-e-attivita-del-servizio-vulnerabilita-del-territorio/la-proposta-di-variante-al-psda-del-luglio-2025-piano-stralcio-difesa-dalle-alluvioni-psda/` · html · da: seme · prof. 0 · 4938 car.
- allerta: «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [Decreto n. 145/2025](https://www.comune.pescara.it/app/uploads/2025/07/memdoc_creapdf_1151468123876360671125361669833984.pdf) · [Decreto n. 145/2025](https://www.comune.pescara.it/app/uploads/2025/07/memdoc_creapdf_1151468123876360671125361669833984-1.pdf) · [Proposta di aggiornamento del PSDA](https://www.comune.pescara.it/app/uploads/2025/07/psda_prop_2025_aterno_pescara_sagitt_7.2.07.pe_.01-1.pdf) · [Relazione illustrativa dello studio idraulico,](https://www.comune.pescara.it/app/uploads/2025/07/Pescara-Relazione-illustrativa.pdf)

### Richieste di variante - Piano Stralcio Difesa dalle Alluvioni (PSDA) - Comune di Pescara

`https://www.comune.pescara.it/approfondimenti/ambiente/servizio-vulnerabilita-del-territorio-ambiente/organizzazione-e-attivita-del-servizio-vulnerabilita-del-territorio-ambiente-2/piano-stralcio-difesa-dalle-alluvioni-psda-organizzazione-e-attivita-del-servizio-vulnerabilita-del-territorio/richieste-di-variante-piano-stralcio-difesa-dalle-alluvioni-psda/` · html · da: seme · prof. 0 · 4672 car.
- allerta: «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [Determina Dirigenziale n. 2508 del 18:12:2024](https://www.comune.pescara.it/app/uploads/2025/07/Determina-Dirigenziale-n.-2508-del-18122024.pdf) · [Determina Dirigenziale n. 2508 del 18/12/2024](https://www.comune.pescara.it/app/uploads/2025/07/det_02508_18-12-2024.pdf) · [Avviso pubblico](https://www.comune.pescara.it/app/uploads/2025/07/All_1_Avviso_manif_interesse_istanze_varianti_PAI_PSDA.pdf) · [Modello di domanda per la manifestazione di interesse](https://www.comune.pescara.it/app/uploads/2025/07/Allegato-A_domanda.docx) · [Procura alla presentazione delle istanze telematiche](https://www.comune.pescara.it/app/uploads/2025/07/Allegato-B_Procura_Speciale_Invio_Tel.doc) · [Dichiarazione sostitutiva ai sensi del DPR n. 445/2000](https://www.comune.pescara.it/app/uploads/2025/07/Allegato-C_DIchiarazione_sostitutiva.doc)

### Bollettino di criticità del giorno 31 ottobre 2026 – Rischio Temporali Giallo - Comune di Pescara

`https://www.comune.pescara.it/novita/bollettino-di-criticita-del-giorno-31-ottobre-2026-rischio-temporali-giallo/` · html · da: seme · prof. 0 · 4316 car.
- allerta: «Data di scadenza: 02 Novembre 2026 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «escrizione Nella mattina di domani domenica 1 Novembre 2026, per la nostra area Abru-C, è prevista CRITICITA’ ORDINARIA ALLERTA GIALLA PER RISCHIO TEMPORALI. Dalle ore 00:00 alle ore 24:00 di domenica 1 novembre 2026 previste precipitazioni, da is»
- documenti linkati: [340-2026 (PDF 1.78 MB)](https://www.comune.pescara.it/app/uploads/2026/10/340-2026.pdf)

### Bollettino di criticità del giorno 20 ottobre 2026 – Rischio Temporali Giallo - Comune di Pescara

`https://www.comune.pescara.it/novita/bollettino-di-criticita-del-giorno-20-ottobre-2026-rischio-temporali-giallo/` · html · da: seme · prof. 0 · 4413 car.
- allerta: «Data di scadenza: 22 Ottobre 2026 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «scrizione Nella mattina di domani mercoledì 21 Ottobre 2026, per la nostra area Abru-C, è prevista CRITICITA’ ORDINARIA ALLERTA GIALLA PER RISCHIO TEMPORALI. Dalle ore 00:00 alle ore 24:00 di mercoledì 21 ottobre 2026 sono previste precipitazioni»
- documenti linkati: [327-2026 (PDF 1.85 MB)](https://www.comune.pescara.it/app/uploads/2026/10/327-2026.pdf)

### ALLERTA GIOCATTOLO CONTENENTE AMIANTO - Comune di Pescara

`https://www.comune.pescara.it/novita/allerta-giocattolo-contenente-amianto-2/` · html · da: seme · prof. 0 · 3325 car.
- allerta: «ALLERTA GIOCATTOLO CONTENENTE AMIANTO - Comune di Pescara Vai ai contenuti Vai al footer Regione Abruzzo Accedi all'area p» ‖ «ndimenti Pescara100 Istruzione Tutti gli argomenti Seguici su: Facebook Youtube Instagram Home /Novità /Comunicati /ALLERTA GIOCATTOLO CONTENENTE AMIANTO ALLERTA GIOCATTOLO CONTENENTE AMIANTO Dettagli della notizia Giocattolo con sabbia conta»
- documenti linkati: [Circolare Ministero giocattolo amianto (PDF 781.03 kB)](https://www.comune.pescara.it/app/uploads/2026/10/Circolare-Ministero-giocattolo-amianto.pdf)

### Bollettino di criticità del giorno 24 settembre 2026 – Rischio Temporali Giallo - Comune di Pescara

`https://www.comune.pescara.it/novita/bollettino-di-criticita-del-giorno-24-settembre-2026-rischio-temporali-giallo/` · html · da: seme · prof. 0 · 4131 car.
- allerta: «Data di scadenza: 25 Settembre 2026 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «scrizione Nella mattina di domani venerdì 25 Settembre 2026, per la nostra area Abru-C, è prevista CRITICITA’ ORDINARIA ALLERTA GIALLA PER RISCHIO TEMPORALI. Dalle ore 00:00 alle ore 24:00 di venerdì 25 settembre 2026 previste precipitazioni spars»
- documenti linkati: [297-2026 (PDF 1.75 MB)](https://www.comune.pescara.it/app/uploads/2026/09/297-2026.pdf)

### Allerta giocattolo contenente amianto - Comune di Pescara

`https://www.comune.pescara.it/novita/allerta-giocattolo-contenente-amianto/` · html · da: seme · prof. 0 · 4217 car.
- allerta: «Allerta giocattolo contenente amianto - Comune di Pescara Vai ai contenuti Vai al footer Regione Abruzzo Accedi all'area p» ‖ «rofondimenti Pescara100 Istruzione Tutti gli argomenti Seguici su: Facebook Youtube Instagram Home /Novità /Avvisi /Allerta giocattolo contenente amianto Allerta giocattolo contenente amianto Dettagli della notizia Allerta giocattolo contenen»
- documenti linkati: [prot_n_0156490_2026_Circolare Ministero giocattolo amianto (PDF 820.82 kB)](https://www.comune.pescara.it/app/uploads/2026/08/prot_n_0156490_2026_Circolare-Ministero-giocattolo-amianto.pdf)

### Ondata di calore - Comune di Pescara

`https://www.comune.pescara.it/novita/ondata-di-calore-5/` · html · da: seme · prof. 0 · 5311 car.
- allerta: «6 Data di scadenza: 12 Agosto 2026 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [BOLLETTINO N. 51 DEL 31.07.2026 (PDF 224.50 kB)](https://www.comune.pescara.it/app/uploads/2026/07/BOLLETTINO-N.-51-DEL-31.07.2026.pdf) · [BOLLETTINO N. 52 DEL 01.08.2026 (PDF 224.48 kB)](https://www.comune.pescara.it/app/uploads/2026/07/BOLLETTINO-N.-52-DEL-01.08.2026.pdf) · [BOLLETTINO N. 53 DEL 03.08.2026 (PDF 224.48 kB)](https://www.comune.pescara.it/app/uploads/2026/07/BOLLETTINO-N.-53-DEL-03.08.2026.pdf) · [BOLLETTINO N. 56 DEL 06.08.2026 (PDF 224.48 kB)](https://www.comune.pescara.it/app/uploads/2026/07/BOLLETTINO-N.-56-DEL-06.08.2026.pdf) · [BOLLETTINO N. 60 DEL 11.08.2026 (PDF 224.50 kB)](https://www.comune.pescara.it/app/uploads/2026/07/BOLLETTINO-N.-60-DEL-11.08.2026.pdf)

### Ondata di calore - Comune di Pescara

`https://www.comune.pescara.it/novita/ondata-di-calore-4/` · html · da: seme · prof. 0 · 5311 car.
- allerta: «6 Data di scadenza: 21 Luglio 2026 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [BOLLETTINO N. 38 DEL 15.07.2026 (PDF 224.49 kB)](https://www.comune.pescara.it/app/uploads/2026/07/BOLLETTINO-N.-38-DEL-15.07.2026.pdf) · [BOLLETTINO N. 39 DEL 16.07.2026 (PDF 224.48 kB)](https://www.comune.pescara.it/app/uploads/2026/07/BOLLETTINO-N.-39-DEL-16.07.2026.pdf) · [BOLLETTINO N. 40 DEL 17.07.2026 (PDF 224.48 kB)](https://www.comune.pescara.it/app/uploads/2026/07/BOLLETTINO-N.-40-DEL-17.07.2026.pdf) · [BOLLETTINO N. 41 DEL 18.07.2026 (PDF 224.48 kB)](https://www.comune.pescara.it/app/uploads/2026/07/BOLLETTINO-N.-41-DEL-18.07.2026.pdf) · [BOLLETTINO N. 42 DEL 20.07.2026 (PDF 224.50 kB)](https://www.comune.pescara.it/app/uploads/2026/07/BOLLETTINO-N.-42-DEL-20.07.2026.pdf)

### Ondata di calore - Comune di Pescara

`https://www.comune.pescara.it/novita/ondata-di-calore-3/` · html · da: seme · prof. 0 · 5115 car.
- allerta: «6 Data di scadenza: 01 Luglio 2026 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [BOLLETTINO N. 25 DEL 29.06.2026 (PDF 224.48 kB)](https://www.comune.pescara.it/app/uploads/2026/06/BOLLETTINO-N.-25-DEL-29.06.2026.pdf)

### Ondata di calore - Comune di Pescara

`https://www.comune.pescara.it/novita/ondata-di-calore-2/` · html · da: seme · prof. 0 · 5115 car.
- allerta: «6 Data di scadenza: 28 Giugno 2026 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [BOLLETTINO N. 24 DEL 26.06.2026 (PDF 224.48 kB)](https://www.comune.pescara.it/app/uploads/2026/06/BOLLETTINO-N.-24-DEL-26.06.2026.pdf)

### Ondata di calore - Comune di Pescara

`https://www.comune.pescara.it/novita/ondata-di-calore/` · html · da: seme · prof. 0 · 5115 car.
- allerta: «6 Data di scadenza: 24 Giugno 2026 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [BOLLETTINO N. 20 DEL 22.06.2026 (PDF 224.48 kB)](https://www.comune.pescara.it/app/uploads/2026/06/BOLLETTINO-N.-20-DEL-22.06.2026.pdf)

### Ricognizione danni emergenza maltempo Marzo 2026 - Comune di Pescara

`https://www.comune.pescara.it/novita/ricognizione-danni-emergenza-maltempo-marzo-2026/` · html · da: seme · prof. 0 · 5024 car.
- allerta: «6 Data di scadenza: 13 Giugno 2026 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Multimedia A cura di Data di scadenza Argome» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [Avviso Pubblico (PDF 1.09 MB)](https://www.comune.pescara.it/app/uploads/2026/06/AVVISO_signed.pdf) · [Modulo C1 (PDF 689.61 kB)](https://www.comune.pescara.it/app/uploads/2026/06/MODULO-C1.pdf) · [Modulo B1 (PDF 646.63 kB)](https://www.comune.pescara.it/app/uploads/2026/06/MODULO-B1.pdf)

### Avviso pubblico finalizzato all’aggiornamento dell’albo delle organizzazioni di volontariato di Protezione Civile convenzionate con il Comune di Pescara - Comune di Pescara

`https://www.comune.pescara.it/novita/avviso-pubblico-finalizzato-allaggiornamento-dellalbo-delle-organizzazioni-di-volontariato-di-protezione-civile-convenzionate-con-il-comune-di-pescara/` · html · da: seme · prof. 0 · 3972 car.
- allerta: «elle organizzazioni di volontariato di Protezione Civile convenzionate con il Comune di Pescara Dettagli della notizia Iscrizione di nuovi soggetti e conferma dei requisiti per i soggetti già iscritti Data di pubblicazione: 23 Marzo 2026 Data d» ‖ «6 Data di scadenza: 07 Aprile 2026 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Multimedia A cura di Data di scadenza Argome»
- documenti linkati: [AVVISO PUBBLICO ALBO (PDF 981.16 kB)](https://www.comune.pescara.it/app/uploads/2026/03/AVVISO-PUBBLICO-ALBO.pdf) · [det_00524_22-03-2026 (PDF 124.68 kB)](https://www.comune.pescara.it/app/uploads/2026/03/det_00524_22-03-2026.pdf) · [ALLEGATO 1 (PDF 457.40 kB)](https://www.comune.pescara.it/app/uploads/2026/03/ALLEGATO-1.pdf) · [ALLEGATO 2 MODULO VERIFICA REQUISITI 2026 (PDF 1.12 MB)](https://www.comune.pescara.it/app/uploads/2026/03/ALLEGATO-2-MODULO-VERIFICA-REQUISITI-2026.pdf) · [ALLEGATO A ISTANZA ISCRIZIONE ALBO ASSOCIAZIONE DI PC (PDF 775.44 kB)](https://www.comune.pescara.it/app/uploads/2026/03/ALLEGATO-A-ISTANZA-ISCRIZIONE-ALBO-ASSOCIAZIONE-DI-PC.pdf)

### Consultazione pubblica per la presentazione di contributi o suggerimenti per la predisposizione della Sezione 2.3 "Rischi corruttivi e Trasparenza" del PIAO 2026-2028 in aggiornamento del Piano Triennale di Prevenzione della corruzione e della Trasparenza - Comune di Pescara

`https://www.comune.pescara.it/novita/consultazione-pubblica-per-la-presentazione-di-contributi-o-suggerimenti-per-la-predisposizione-della-sezione-2-3-rischi-corruttivi-e-trasparenza-del-piao-2026-2028-in-aggiornamento-del-piano-trie/` · html · da: seme · prof. 0 · 4539 car.
- allerta: «Data di scadenza: 30 Gennaio 2026 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [Avviso consultazione pubblica (PDF 335.27 kB)](https://www.comune.pescara.it/app/uploads/2026/01/Avviso-consultazione-pubblica_signed-1.pdf) · [Modulo per la presentazione di contributi (DOC 282.00 kB)](https://www.comune.pescara.it/app/uploads/2026/01/Modulo-per-la-presentazione-di-contributi-2.doc) · [Informativa privacy (PDF 240.70 kB)](https://www.comune.pescara.it/app/uploads/2026/01/Informativa-privacy-1.pdf)

### Avviso di avvio procedura negoziata per l’affidamento dei lavori di “Miglioramento sismico ed eco-energetico del municipio - sede COC” - Comune di Pescara

`https://www.comune.pescara.it/novita/avviso-di-avvio-procedura-negoziata-per-laffidamento-dei-lavori-di-miglioramento-sismico-ed-eco-energetico-del-municipio-sede-coc/` · html · da: seme · prof. 0 · 4115 car.
- allerta: «Data di scadenza: 09 Ottobre 2025 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati Luoghi A cura di Data di scadenza» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [avviso di avvio procedura negoziata (PDF 1.04 MB)](https://www.comune.pescara.it/app/uploads/2025/11/avviso-di-avvio-procedura-negoziata-1.pdf) · [det_01834_02-10-2025 (PDF 197.96 kB)](https://www.comune.pescara.it/app/uploads/2025/11/det_01834_02-10-2025.pdf)

### LAVORI DI "MITIGAZIONE RISCHIO IDRAULICO FOSSO GRANDE" (CUP J28H23000470001) - APPROVAZIONE SCHEMA DI AVVISO DI MANIFESTAZIONE D’INTERESSE - Comune di Pescara

`https://www.comune.pescara.it/novita/lavori-di-mitigazione-rischio-idraulico-fosso-grande-cup-j28h23000470001-approvazione-schema-di-avviso-di-manifestazione-dinteresse/` · html · da: seme · prof. 0 · 4070 car.
- allerta: «Data di scadenza: 09 Ottobre 2024 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [det_01806_24-09-2024 (PDF 182.87 kB)](https://www.comune.pescara.it/app/uploads/2025/07/det_01806_24-09-2024.pdf) · [AVVISO-PER-MANIFESTAZIONE-DI-INTERESSE-3_signed (PDF 1.70 MB)](https://www.comune.pescara.it/app/uploads/2025/07/AVVISO-PER-MANIFESTAZIONE-DI-INTERESSE-3_signed.pdf) · [Allegato-A-Manifestazione-di-interesse-fosso-grande (DOC 130.50 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Allegato-A-Manifestazione-di-interesse-fosso-grande.doc)

### Avviso beneficiari «Pescara Solidale» 2023 - Emergenza Ucraina - Comune di Pescara

`https://www.comune.pescara.it/novita/avviso-beneficiari-pescara-solidale-2023-emergenza-ucraina/` · html · da: seme · prof. 0 · 5500 car.
- allerta: «3 Data di scadenza: 17 Luglio 2023 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [Det._n._1653_del_10.08.2023 (PDF 373.10 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Det._n._1653_del_10.08.2023.pdf) · [elenco_ammessi_esclusi (PDF 174.21 kB)](https://www.comune.pescara.it/app/uploads/2025/07/elenco_ammessi_esclusi.pdf) · [Deter._1500_del_20.07.2023 (PDF 267.90 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Deter._1500_del_20.07.2023.pdf) · [det_1338_approvazione_Avvisi (PDF 547.75 kB)](https://www.comune.pescara.it/app/uploads/2025/07/det_1338_approvazione_Avvisi.pdf) · [Avviso_beneficiari_centri_Estivi_2023 (PDF 352.14 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Avviso_beneficiari_centri_Estivi_2023.pdf) · [Avviso_Catalogo_erogatori_servizi (PDF 239.95 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Avviso_Catalogo_erogatori_servizi.pdf) · [Avviso_Contributi_emergenza_Ucraina (PDF 247.25 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Avviso_Contributi_emergenza_Ucraina.pdf) · [Modulo_di_domanda_Emergenza_Ucraina (PDF 823.49 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Modulo_di_domanda_Emergenza_Ucraina.pdf) · [modulo_domanda_beneficiari_centri_estivi_2023 (PDF 219.39 kB)](https://www.comune.pescara.it/app/uploads/2025/07/modulo_domanda_beneficiari_centri_estivi_2023.pdf) · [modulo_domanda_erogatori (PDF 120.97 kB)](https://www.comune.pescara.it/app/uploads/2025/07/modulo_domanda_erogatori.pdf) · [all.1_Scheda_servizio (PDF 674.90 kB)](https://www.comune.pescara.it/app/uploads/2025/07/all.1_Scheda_servizio.pdf) · [N_13_INFORMATIVA_GENERALIZZA_SS_SERVIZI_ASSISTENZIALI_0 (PDF 183.66 kB)](https://www.comune.pescara.it/app/uploads/2025/07/N_13_INFORMATIVA_GENERALIZZA_SS_SERVIZI_ASSISTENZIALI_0.pdf)

### Incendio zona Pineta dannunziana - Segnalazione danni - Comune di Pescara

`https://www.comune.pescara.it/novita/incendio-zona-pineta-dannunziana-segnalazione-danni/` · html · da: seme · prof. 0 · 3569 car.
- allerta: «1 Data di scadenza: 20 Agosto 2021 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [All_B-_AVVISO_PUBBLICO_istanze_danni_incendio_0 (PDF 217.24 kB)](https://www.comune.pescara.it/app/uploads/2025/07/All_B-_AVVISO_PUBBLICO_istanze_danni_incendio_0.pdf) · [scheda_danni_A_0 (PDF 73.08 kB)](https://www.comune.pescara.it/app/uploads/2025/07/scheda_danni_A_0.pdf) · [scheda_danni_B_0 (PDF 292.55 kB)](https://www.comune.pescara.it/app/uploads/2025/07/scheda_danni_B_0.pdf) · [scheda_danni_C_0 (PDF 314.27 kB)](https://www.comune.pescara.it/app/uploads/2025/07/scheda_danni_C_0.pdf)

### AFFIDAMENTO DEI LAVORI DI ADEGUAMENTO SISMICO E ANTINCENDIO SCUOLA STATALE ‘ANTONELLI’ DI VIA VIRGILIO” - CIG: 921745005F - Comune di Pescara

`https://www.comune.pescara.it/novita/affidamento-dei-lavori-di-adeguamento-sismico-e-antincendio-scuola-statale-antonelli-di-via-virgilio-cig-921745005f/` · html · da: seme · prof. 0 · 3851 car.
- allerta: «2 Data di scadenza: 06 Giugno 2022 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [avvisoproceduranegoziata-scuola-antonelli (PDF 374.14 kB)](https://www.comune.pescara.it/app/uploads/2025/07/avvisoproceduranegoziata-scuola-antonelli.pdf)

### Avviso Pubblico per Manifestazione di interesse finalizzata all'iscrizione di n.50 volontari da iscrivere al Gruppo Comunale di Protezione Civile - Comune di Pescara

`https://www.comune.pescara.it/novita/avviso-pubblico-per-manifestazione-di-interesse-finalizzata-alliscrizione-di-n-50-volontari-da-iscrivere-al-gruppo-comunale-di-protezione-civile/` · html · da: seme · prof. 0 · 4088 car.
- allerta: «Avviso Pubblico per Manifestazione di interesse finalizzata all'iscrizione di n.50 volontari da iscrivere al Gruppo Comunale di Protezione Civile - Comune di Pescara Vai ai contenuti Vai al f» ‖ «su: Facebook Youtube Instagram Home /Novità /Avvisi /Avviso Pubblico per Manifestazione di interesse finalizzata all’iscrizione di n.50 volontari da iscrivere al Gruppo Comunale di Protezione Civile Avviso Pubblico per Manifestazione di interesse»
- documenti linkati: [det_01665_29-08-2022 (PDF 112.57 kB)](https://www.comune.pescara.it/app/uploads/2025/07/det_01665_29-08-2022.pdf) · [Avvisomod (PDF 101.22 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Avvisomod.pdf) · [AllDomandadiAdesioneGruppoComunale (PDF 100.40 kB)](https://www.comune.pescara.it/app/uploads/2025/07/AllDomandadiAdesioneGruppoComunale.pdf)

### Avviso di avvio procedura negoziata - Lavori di miglioramento sismico per la messa in sicurezza dell'edificio E. Codignola di via Milite Ignoto - Pescara - Comune di Pescara

`https://www.comune.pescara.it/novita/avviso-di-avvio-procedura-negoziata-lavori-di-miglioramento-sismico-per-la-messa-in-sicurezza-delledificio-e-codignola-di-via-milite-ignoto-pescara/` · html · da: seme · prof. 0 · 3990 car.
- allerta: «Data di scadenza: 28 Ottobre 2022 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [bozza-avvisoproceduranegoziata-signed (PDF 329.00 kB)](https://www.comune.pescara.it/app/uploads/2025/07/bozza-avvisoproceduranegoziata-signed.pdf)

### Avviso di avvio procedura negoziata per l’affidamento dei lavori denominati "Manutenzione straordinaria di adeguamento impiantistico ed antincendio di scuole comunali" - Comune di Pescara

`https://www.comune.pescara.it/novita/avviso-di-avvio-procedura-negoziata-per-laffidamento-dei-lavori-denominati-manutenzione-straordinaria-di-adeguamento-impiantistico-ed-antincendio-di-scuole-comunali/` · html · da: seme · prof. 0 · 4527 car.
- allerta: «Data di scadenza: 17 Gennaio 2023 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [avvisoproceduranegoziata-signed (PDF 366.09 kB)](https://www.comune.pescara.it/app/uploads/2025/07/avvisoproceduranegoziata-signed.pdf)

### Consultazione Pubblica per la presentazione di contributi o suggerimenti per la predisposizione della sezione 2.3 rischi corruttivi e trasparenza del Piao 2023-2025 in aggiornamento del Piano Triennale di Prevenzione della Corruzione e della Trasparenza - Comune di Pescara

`https://www.comune.pescara.it/novita/consultazione-pubblica-per-la-presentazione-di-contributi-o-suggerimenti-per-la-predisposizione-della-sezione-2-3-rischi-corruttivi-e-trasparenza-del-piao-2023-2025-in-aggiornamento-del-piano-triennal/` · html · da: seme · prof. 0 · 4541 car.
- allerta: «Data di scadenza: 31 Gennaio 2023 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [Avviso-consultazione-pubblica (PDF 294.62 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Avviso-consultazione-pubblica.pdf) · [Modulo-per-la-presentazione-di-contributi (DOC 282.00 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Modulo-per-la-presentazione-di-contributi.doc) · [informativa-privacy (PDF 1.11 MB)](https://www.comune.pescara.it/app/uploads/2025/07/informativa-privacy.pdf)

### CONSULTAZIONE PUBBLICA PER LA PRESENTAZIONE DI CONTRIBUTI O DI SUGGERIMENTI PER LA PREDISPOSIZIONE DELLA SEZIONE 2.3 RISCHI CORRUTTIVI E TRASPARENZA DEL PIAO 2024-2026 - Comune di Pescara

`https://www.comune.pescara.it/novita/consultazione-pubblica-per-la-presentazione-di-contributi-o-di-suggerimenti-per-la-predisposizione-della-sezione-2-3-rischi-corruttivi-e-trasparenza-del-piao-2024-2026/` · html · da: seme · prof. 0 · 4295 car.
- allerta: «Data di scadenza: 22 Dicembre 2023 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [Avviso-consultazione-pubblica_signed_0 (PDF 334.00 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Avviso-consultazione-pubblica_signed_0.pdf) · [Modulo-per-la-presentazione-di-contributi (DOC 282.00 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Modulo-per-la-presentazione-di-contributi.doc) · [informativa-privacy (PDF 1.11 MB)](https://www.comune.pescara.it/app/uploads/2025/07/informativa-privacy.pdf)

### Procedura negoziata telematica per l’affidamento dei lavori di messa in sicurezza sismica palestra e spogliatoio plesso scolastico Troiano-Delfico succursale del Comune di Montesilvano - Comune di Pescara

`https://www.comune.pescara.it/novita/procedura-negoziata-telematica-per-laffidamento-dei-lavori-di-messa-in-sicurezza-sismica-palestra-e-spogliatoio-plesso-scolastico-troiano-delfico-succursale-del-comune-di-montesilvano/` · html · da: seme · prof. 0 · 4014 car.
- allerta: «4 Data di scadenza: 08 Luglio 2024 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [det_01231_25-06-2024 (PDF 205.68 kB)](https://www.comune.pescara.it/app/uploads/2025/07/det_01231_25-06-2024.pdf) · [G00414-avvisoproceduranegoziata_signed (PDF 352.84 kB)](https://www.comune.pescara.it/app/uploads/2025/07/G00414-avvisoproceduranegoziata_signed.pdf)

### CONSULTAZIONE PUBBLICA PER LA PRESENTAZIONE DI CONTRIBUTI/ SUGGERIMENTI/OSSERVAZIONI PER LA PREDISPOSIZIONE DELLA SEZIONE 2.3 RISCHI CORRUTTIVI E TRASPARENZA DEL PIAO 2025-2027 IN AGGIORNAMENTO DEL PIAO 2024-2026 SEZIONE 2.3 RISCHI CORRUTTIVI E TRASPARE - Comune di Pescara

`https://www.comune.pescara.it/novita/consultazione-pubblica-per-la-presentazione-di-contributi-suggerimenti-osservazioni-per-la-predisposizione-della-sezione-2-3-rischi-corruttivi-e-trasparenza-del-piao-2025-2027-in-aggiornamento-del-pi/` · html · da: seme · prof. 0 · 4544 car.
- allerta: «Data di scadenza: 29 Gennaio 2025 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [Avviso-consultazione-pubblica_signed (PDF 319.42 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Avviso-consultazione-pubblica_signed.pdf) · [Modulo-per-la-presentazione-di-contributi (DOC 282.00 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Modulo-per-la-presentazione-di-contributi.doc) · [Informativa-privacy (PDF 162.65 kB)](https://www.comune.pescara.it/app/uploads/2025/07/Informativa-privacy.pdf)

### Procedura negoziata telematica per l’affidamento dei lavori di "mitigazione rischio idraulico fosso grande" - Comune di Pescara

`https://www.comune.pescara.it/novita/procedura-negoziata-telematica-per-laffidamento-dei-lavori-di-mitigazione-rischio-idraulico-fosso-grande/` · html · da: seme · prof. 0 · 3644 car.
- allerta: «25 Data di scadenza: 18 Marzo 2025 Comunicazione scaduta Tempo di lettura: Condividi Facebook Twitter Linkedin Whatsapp Vedi azioni Stampa Ascolta Invia INDICE DELLA PAGINA Descrizione Allegati A cura di Data di scadenza Argoment» ‖ «cessibilità Preferenze cookie Piano di miglioramento del sito Seguici su Facebook Youtube Instagram Mappa del sito Iscrizione Newsletter»
- documenti linkati: [avvisoproceduranegoziata-signed (PDF 366.09 kB)](https://www.comune.pescara.it/app/uploads/2025/07/avvisoproceduranegoziata-signed.pdf)

Pagine aperte senza segnali né documenti:

- Servizio protezione civile - Comune di Pescara — `https://www.comune.pescara.it/amministrazione/unita_organizzativa/servizio-protezione-civile/`
- Protezione civile - Comune di Pescara — `https://www.comune.pescara.it/argomento/protezione-civile/`
- Info Utili - Comune di Pescara — `https://www.comune.pescara.it/approfondimenti/protezione-civile/info-utili/`
- Sintesi Piano Emergenziale - Comune di Pescara — `https://www.comune.pescara.it/approfondimenti/protezione-civile/il-piano-emergenziale/sintesi-piano-emergenziale/`
- Allerta Meteo - Comune di Pescara — `https://www.comune.pescara.it/novita/allerta-meteo/`
- Agenzia Regionale Protezione Civile - Comune di Pescara — `https://www.comune.pescara.it/approfondimenti/protezione-civile/protezione-civile-in-italia-in-abruzzo/agenzia-regionale-protezione-civile/`
- Piano Emergenza Comunale - Protezione Civile - SIT Città di Pescara — `https://maps.comune.pescara.it/index.php/view/map/?repository=pc1&project=pc`
- Progetti - SIT Città di Pescara — `https://maps.comune.pescara.it/`
- Il Piano Emergenziale - Comune di Pescara — `https://www.comune.pescara.it/approfondimenti/protezione-civile/il-piano-emergenziale/`
- Protezione Civile - Comune di Pescara — `https://www.comune.pescara.it/approfondimenti/protezione-civile/`
- Volontariato E Protezione Civile - Comune di Pescara — `https://www.comune.pescara.it/approfondimenti/protezione-civile/protezione-civile-in-italia-in-abruzzo/volontariato-e-protezione-civile/`
- IlDPC - Comune di Pescara — `https://www.comune.pescara.it/approfondimenti/protezione-civile/protezione-civile-in-italia-in-abruzzo/ildpc/`
- Protezione Civile In Italia - In Abruzzo - Comune di Pescara — `https://www.comune.pescara.it/approfondimenti/protezione-civile/protezione-civile-in-italia-in-abruzzo/`
- Indicazioni Allerta Meteo - Comune di Pescara — `https://www.comune.pescara.it/approfondimenti/protezione-civile/il-piano-emergenziale/indicazioni-allerta-meteo/`
- Il Gruppo Comunale - Comune di Pescara — `https://www.comune.pescara.it/approfondimenti/protezione-civile/il-gruppo-comunale/`
- Deposito sismico - Comune di Pescara — `https://www.comune.pescara.it/approfondimenti/sue/servizi/procedimenti-sue-e-condoni/deposito-sismico/`
- Allerta Vento - Comune di Pescara — `https://www.comune.pescara.it/novita/allerta-vento-4/`
- Bollettino di criticità del giorno 24 ottobre 2026 – Rischio Temporali Giallo - Comune di  — `https://www.comune.pescara.it/novita/bollettino-di-criticita-del-giorno-24-ottobre-2026-rischio-temporali-giallo/`
- Allerta Vento - Comune di Pescara — `https://www.comune.pescara.it/novita/allerta-vento-3/`
- Allerta Vento - Comune di Pescara — `https://www.comune.pescara.it/novita/allerta-vento-2/`
- Allerta Vento - Comune di Pescara — `https://www.comune.pescara.it/novita/allerta-vento/`
- Bollettino di criticità del giorno 10 ottobre 2026 – Rischio Temporali Giallo - Comune di  — `https://www.comune.pescara.it/novita/bollettino-di-criticita-del-giorno-07-ottobre-2026-rischio-temporali-giallo/`
- Il rischio meteorologico - Comune di Pescara — `https://www.comune.pescara.it/novita/il-rischio-meteorologico/`
- Bollettino di criticità del giorno 21 luglio 2026 – Rischio Temporali Giallo - Comune di P — `https://www.comune.pescara.it/novita/bollettino-di-criticita-del-giorno-21-luglio-2026-rischio-temporali-giallo/`
- Bollettino di criticità del giorno 10 luglio 2026 – Rischio Temporali Giallo - Comune di P — `https://www.comune.pescara.it/novita/bollettino-di-criticita-del-giorno-10-luglio-2026-rischio-temporali-giallo/`
- Bollettino di criticità del giorno 08 luglio 2026 - Rischio Temporali Giallo - Comune di P — `https://www.comune.pescara.it/novita/bollettino-di-criticita-del-giorno-08-luglio-2026-rischio-temporali-giallo/`
- Bollettino di criticità del giorno 01 luglio 2026 - Rischio Temporali Giallo - Comune di P — `https://www.comune.pescara.it/novita/bollettino-di-criticita-del-giorno-01-luglio-2026-rischio-temporali-giallo/`
- Bollettini allerta meteo - Comune di Pescara — `https://www.comune.pescara.it/novita/bollettini-allerta-meteo/`
- Superamento limite di allarme del fiume Pescara, il Comune chiude le golene - Comune di Pe — `https://www.comune.pescara.it/novita/superamento-limite-di-allarme-del-fiume-pescara-il-comune-chiude-le-golene/`
- Emergenza Covid-19, tutti i cambi di colore da domenica 15 novembre 2020: Italia sempre di — `https://www.comune.pescara.it/novita/emergenza-covid-19-tutti-i-cambi-di-colore-da-domenica-15-novembre-2020-italia-sempre-divisa-in-3/`
- Emergenza Covid-19: contributo a fondo perduto per i centri storici - Comune di Pescara — `https://www.comune.pescara.it/novita/emergenza-covid-19-contributo-a-fondo-perduto-per-i-centri-storici/`
- Protezione Civile :: Notizie su IlPescara — `https://www.ilpescara.it/tag/protezione-civile/`

## C7 — risultati fuori dal sito su comune ed emergenza (61, 18 con segnali di accessibilità)

- [q4] Pescara guida RESCUE NET: progetto europeo per una Protezione Civile inclusiva — `https://www.abruzzonews.eu/pescara-guida-rescue-net-progetto-europeo-per-una-protezione-civile-inclusiva-682296.html` · aperto: ok
  «Formazione dei volontari sulla comunicazione accessibile e sull’uso della lingua dei segni internazionale · Creazione di una piattaforma digitale con materiali formativi inclusivi · Esercitazioni pratiche per testare protocolli di emergenza ...»
  → «artner. Il progetto punta a rafforzare le competenze dei volontari della Protezione Civile, promuovendo protocolli operativi accessibili anche alle persone con disabilità sensoriali. Formazione, inclusione e cooperazione europea Il progetto prevede: Formazione dei volontari sulla comunicazione accessibile e sull’uso della lingu»
- [q4] Protezione Civile :: Notizie su IlPescara — `https://www.ilpescara.it/tag/protezione-civile/` · aperto: ok
  «Una realtà in continua crescita ... di volontari di protezione civile: da inizio 2024 tante iniziative con il corso Lis (Lingue dei segni) solo l&#x27;ultima delle belle novità l&#x27;anno scorso, a maggio...»
- [q7] Protezione civile inclusiva, si conclude a Pescara il progetto europeo Rescue Net con una giornata aperta alla — `https://www.ilpescara.it/attualita/protezione-civile-inclusiva-pescara-evento-rescue-net.html` · aperto: ok
  «Saranno presenti le principali associazioni di protezione civile del territorio, che allestiranno stand informativi e dimostrativi dedicati alla prevenzione, alla gestione delle emergenze e alle buone pratiche operative. I visitatori potranno inoltre conoscere»
  → «cui il Comune di Pescara è capofila, dedicato allo sviluppo di strumenti e protocolli per rendere la gestione delle emergenze più accessibile alle persone con disabilità sensoriali. L'appuntamento, in programma dalle 10 alle 17, rappresenta il momento conclusivo del progetto finanziato dal programma Erasmus+ KA210-ADU – Small-»
  → «i comunicazione inclusiva messi a punto dal progetto, con particolare attenzione alle soluzioni pensate per garantire una comunicazione efficace con le persone sorde durante le situazioni di emergenza. Nel corso del progetto sono stati realizzati percorsi di analisi dei bisogni, attività di coprogettazione con i beneficiari»
  → «rontare le emergenze attraverso un approccio basato sulla cooperazione internazionale, sull'innovazione sociale e sulla partecipazione attiva delle persone con disabilità. L'ingresso all'iniziativa di sabato è libero e aperto a tutta la cittadinanza. Scegli IlPescara come fonte preferita su Google News Leggi tutte le inch»
- [q7] Protezione civile inclusiva a Pescara: Rescue Net chiude il progetto europeo con una giornata aperta a tutti — `https://www.ladolcevita.tv/protezione-civile-inclusiva-pescara` · aperto: ok
  «Durante l’evento sarà possibile conoscere da vicino gli strumenti di comunicazione inclusiva sviluppati da Rescue Net. Inoltre, la protezione civile inclusiva a Pescara dedicherà particolare attenzione alla comunicazione del rischio per le persone sorde.»
  → «emergenze più accessibile. In particolare, il progetto ha promosso strumenti innovativi e protocolli capaci di garantire una comunicazione efficace con persone sorde e con disabilità sensoriali durante situazioni di rischio. I risultati della protezione civile inclusiva a Pescara Nel corso delle attività, i partner hanno sv»
  → «siva sviluppati da Rescue Net. Inoltre, la protezione civile inclusiva a Pescara dedicherà particolare attenzione alla comunicazione del rischio per le persone sorde. I visitatori potranno così approfondire le buone pratiche nate dal confronto tra i partner europei. Associazioni e volontari protagonisti della giornata La ma»
  → «azie alla cooperazione europea Rescue Net ha puntato sulla cooperazione internazionale, sull’innovazione sociale e sul coinvolgimento diretto delle persone con disabilità. Grazie a questo approccio, il progetto ha contribuito a rafforzare la capacità delle comunità locali di affrontare le emergenze in modo più equo, accessibile»
- [q9] Soccorrere i sordi durante le emergenze, a Pescara i risultati del progetto Rescue - Abruzzo Speciale — `https://www.abruzzospeciale.it/2026/06/19/soccorrere-i-sordi-durante-le-emergenze-a-pescara-i-risultati-del-progetto-rescue/` · aperto: ok
  «Rescue Net vuole rendere la gestione delle emergenze più inclusiva e accessibile, promuovendo strumenti e protocolli innovativi per garantire una comunicazione efficace con le persone sorde e con disabilità sensoriali.»
  → «Soccorrere i sordi durante le emergenze, a Pescara i risultati del progetto Rescue - Abruzzo Speciale x Regione Pescara Chieti L'Aquila Teramo Suggerim»
  → «a in tempo reale Home Cronaca Politica Economia Salute Cultura Sport Video Contatti Pescara Chieti L’Aquila Teramo Regione Lo_Speciale Cronaca Soccorrere i sordi durante le emergenze, a Pescara i risultati del progetto Rescue 19 Giugno 2026 Andrea Rapino 1 minuto di lettura Sabato in piazza Salotto dimostrazio»
  → «la gestione delle emergenze più inclusiva e accessibile, promuovendo strumenti e protocolli innovativi per garantire una comunicazione efficace con le persone sorde e con disabilità sensoriali. Nel corso del progetto sono stati realizzati percorsi di analisi dei bisogni, attività di co-progettazione con i beneficiari, modu»
- [q9] Protezione civile inclusiva, a Pescara l’evento finale di Rescue Net - Notizie d'Abruzzo — `https://www.notiziedabruzzo.it/brevi/protezione-civile-inclusiva-a-pescara-levento-finale-di-rescue-net.html` · aperto: ok
  «Rescue Net punta a rendere la gestione delle emergenze più inclusiva e accessibile, con strumenti e protocolli per migliorare la comunicazione con persone sorde e con disabilità sensoriali durante situazioni di rischio.»
  → «cia. Rescue Net punta a rendere la gestione delle emergenze più inclusiva e accessibile, con strumenti e protocolli per migliorare la comunicazione con persone sorde e con disabilità sensoriali durante situazioni di rischio. Nel corso del progetto sono stati realizzati percorsi di analisi dei bisogni, attività di co-progett»
- [q9] Grande affluenza dei presenti al seminario App 112 Where Are U e Municipium a Pescara - Emergenza Sordi APS — `https://www.emergenzasordi.org/it/news/133655/grande-affluenza-dei-presenti-al-seminario-app-112-where-are-u-e-municipium-a-pescara` · aperto: ok
  «Pubblicato il 7 aprile 2024 • ... il seminario a Pescara con oltre 60 presenti, presso la Sala Aurum, sulle due App “112 Where Are U” e “Municipium” Polizia Locale....»
  → «Grande affluenza dei presenti al seminario App 112 Where Are U e Municipium a Pescara - Emergenza Sordi APS Salta al contenuto principale Regione Lazio Emergenza Sordi APS Seguici su Cerca Emergenza Sordi APS Home Chi siamo Progetti Come sostenerci Tra»
  → «o Progetti Come sostenerci Trasparenza Privacy Sistema Qualità Collaborazioni Richiesta di Patrocinio Contatti Seguici su Home > Notizie> Emergenza Sordi > Grande affluenza dei presenti al seminario App 112 Where Are U e Municipium a Pescara Grande affluenza dei presenti al seminario App 112 Where Are U e Mun»
  → «rio a Pescara con oltre 60 presenti, presso la Sala Aurum, sulle due App “112 Where Are U” e “Municipium” Polizia Locale. Il relatore e presidente di Emergenza Sordi APS, Dott. Luca Rotondi, ha approfondito il funzionamento dell'applicazione “112 Where Are U” dell'AREU Lombardia che copre la Regione Abruzzo e altre 13 regio»
- [q9] L'arte non ha barriere. L'inclusione si vive insieme. - Emergenza Sordi APS — `https://www.emergenzasordi.org/it/news/133641/l-arte-non-ha-barriere-l-inclusione-si-vive-insieme` · aperto: ok
  «Siamo orgogliosi di essere presenti accanto alle associazioni che ogni giorno promuovono i diritti, l’accessibilità e la piena inclusione delle persone sorde. Invitiamo tutti i nostri soci, sostenitori e cittadini a partecipare a questo importante appuntamento»
  → «L'arte non ha barriere. L'inclusione si vive insieme. - Emergenza Sordi APS Salta al contenuto principale Regione Lazio Emergenza Sordi APS Seguici su Cerca Emergenza Sordi APS Home Chi siamo Progetti Come sostenerci Tra»
  → «one si vive insieme. L'arte non ha barriere. L'inclusione si vive insieme. Pubblicato il 10 luglio 2026 • Pari opportunità , Salute , Sociale Emergenza Sordi APS è lieta di partecipare e sostenere la 5ª edizione del Festival di Strada “Artisti Sordi & Inclusion”, un evento - organizzato da Accessibilità & Eventi Dea»
  → «abato 18 luglio 2026 Ore 20:00 – 24:00 Piazza Sacro Cuore – Pescara Una serata ricca di musica, spettacoli, comicità, magia e performance artistiche, dove la Lingua dei Segni Italiana (LIS) e l’accessibilità saranno protagoniste insieme all’arte, dimostrando che il talento non conosce barriere. Siamo orgogliosi di essere presenti ac»
- [q9] Pescara: "Festival di Strada Artisti Sordi & Inclusion" - Info Media News — `https://infomedianews.com/pescara-festival-di-strada-artisti-sordi-inclusion/` · aperto: HTTP 503
  «Non solo intrattenimento puro, ma anche un messaggio di sensibilizzazione, con la partecipazione dei volontari del Gruppo Comunale Volontari Protezione Civile Comune di Pescara che promuoveranno la consapevolezza contro gli incendi boschivi, alluvione e emerge»
- [q9] News - Emergenza Sordi APS — `https://www.emergenzasordi.org/it/news-category/133641` · aperto: ok
  «Emergenza Sordi APS: “Quando ... le persone sorde possono essere protagoniste anche nelle situazioni di emerg... ... Ieri sera, al Teatro Villa Lazzaroni, è andato in scena “Ride di me, Signorina?”, con Maria Sofia Palmieri: un intenso viaggio emotivo ne... ..»
  → «- Emergenza Sordi APS Salta al contenuto principale Regione Lazio Emergenza Sordi APS Seguici su Cerca Emergenza Sordi APS Home Chi siamo Progetti Come sostenerci Tra»
  → «istretti telefonici 089, 0828, 0974, 0975 Ciao a tutti, questo è un VideoLIS di aggiornamento dedicato all'app Where Are U dell'AREU Lombardia, serve a tutti, sordi e udenti, per chiamare il N... Pari opportunità Protezione Civile Salute Sociale Leggi di più 1 novembre 2026 Corso di Manovre Salvavita Pediatriche e BLS»
  → «ute Sociale Leggi di più 1 ottobre 2026 Stalettì (CZ) quarto comune della Calabria e terzo comune di Catanzaro ad attivare presto il servizio "SOS Emergenza Sordi" tramite l’App Municipium Il Comune di Stalettì compie un passo fondamentale sul fronte dell'inclusione sociale e dell'innovazione tecnologica al servizio dei»
- [q9] Abili a proteggere : SOS Sordi Pescara: due app per aiutare le persone sorde in caso di emergenza — `https://www.abiliaproteggere.net/2021/06/30/sos-sordi-pescara-due-app-per-sordi-in-caso-di-emergenza/` · aperto: ok
  «SOS sordi Pescara è il servizio con cui dal 26 giugno le persone sorde possono chiedere soccorso alla Polizia municipale tramite app»
  → «Abili a proteggere : SOS Sordi Pescara: due app per aiutare le persone sorde in caso di emergenza abili a proteggere [email protected] Home Chi siamo Progetto Attività News Focu»
  → «me Chi siamo Progetto Attività News Focus Mappa del sito Abili a proteggere > News > Emergenza > SOS Sordi Pescara: due app per aiutare le persone sorde in caso di emergenza SOS Sordi Pescara: due app per aiutare le persone sorde in caso di emergenza SOS sordi Pescara è il nuovo servizio con cui dal 26 giugno»
  → «6 giugno le persone sorde possono chiedere soccorso alla Polizia municipale tramite app Dal 26 giugno è disponibile anche nel Comune di Pescara il servizio Sos Sordi rivolto alle persone sorde per le chiamate di emergenza e soccorso. Chiedere aiuto in caso di necessità ora sarà possibile grazie al nuovo servizio di pronto i»
- [q9] Rescue Net: a Pescara la chiusura del progetto europeo sulla protezione civile inclusiva - Notizie - NUOVO Cit — `https://www.cityrumorsabruzzo.it/pescara/rescue-net-a-pescara-la-chiusura-del-progetto-europeo-sulla-protezione-civile-inclusiva.html` · aperto: ok
  «RESCUE NET nasce con l’obiettivo di rendere la gestione delle emergenze più inclusiva e accessibile, promuovendo strumenti e protocolli innovativi per garantire una comunicazione efficace con le persone sorde e con disabilità sensoriali ...»
  → «la gestione delle emergenze più inclusiva e accessibile, promuovendo strumenti e protocolli innovativi per garantire una comunicazione efficace con le persone sorde e con disabilità sensoriali durante situazioni di rischio ed emergenza. Nel corso del progetto sono stati realizzati percorsi di analisi dei bisogni, attività»
  → «conoscere da vicino gli strumenti di comunicazione inclusiva sviluppati dal progetto, con particolare attenzione alla comunicazione del rischio per le persone sorde. L’evento rappresenta un’importante occasione di sensibilizzazione e confronto sui temi dell’inclusione, della sicurezza e della partecipazione attiva dei citt»
  → «SCUE NET a livello europeo. Attraverso un approccio basato sulla cooperazione internazionale, sull’innovazione sociale e sulla partecipazione delle persone con disabilità, RESCUE NET ha contribuito a rafforzare la capacità delle comunità locali di rispondere alle emergenze in modo più equo, accessibile e inclusivo. L’ingresso è»
- [q9] Rinnovo protocollo di intesa con l'Ente Nazionale Sordi - Questura di Pescara | Polizia di Stato — `https://questure.poliziadistato.it/it/Pescara/articolo/154759c8ac24c62fa394889101` · aperto: ok
  «In sintonia con il Protocollo d’Intesa stipulato con l’ENS, è operativo un servizio di emergenza direttamente connesso alla Centrale Operativa “113” tramite una applicazione per smartphone e tablet, che consente alla persona sorda di inviare segnalazioni di em»
  → «Rinnovo protocollo di intesa con l'Ente Nazionale Sordi - Questura di Pescara | Polizia di Stato Navigazione Ministero dell'Interno Italia.gov Doppiavela Poliziamoderna Commissariato PS Online PON Legalità 112NUE P»
  → «CARA ( Dove siamo) telefono: 08520571 email: Vedasi sezione Orari ed Uffici facebook Pescara Iniziative Rinnovo protocollo di intesa con l'Ente Nazionale Sordi CONDIVIDI La Polizia di Stato ha promosso con l’Ente Nazionale Sordi (ENS) il “Progetto S.O.S. Sordi”, che nella provincia di Pescara è già attivo dal mese di»
  → «rativo un servizio di emergenza direttamente connesso alla Centrale Operativa “113” tramite una applicazione per smartphone e tablet, che consente alla persona sorda di inviare segnalazioni di emergenza alle Sale Operative delle Questure, corredata da elementi utili alla gestione dell’urgenza, permettendogli di allertare co»
- [q9] Abili a proteggere : Corso di formazione per la comunicazione efficace con le persone sorde in caso di emergen — `https://www.abiliaproteggere.net/2024/05/28/corso-di-formazione-per-la-comunicazione-efficace-con-le-persone-sorde-in-caso-di-emergenza-per-i-vigili-del-fuoco-delle-marche/` · aperto: ok
  «Formare i Vigili del fuoco sulle buone prassi di comunicazione con persone con sordità permette di colmare quel ritardo nel passaggio delle informazioni che può essere determinante». ... Convegno Vigili del Fuoco di Roma: linee Guida di intervento per persone »
  → «Abili a proteggere : Corso di formazione per la comunicazione efficace con le persone sorde in caso di emergenza per i Vigili del fuoco delle Marche abili a proteggere [email protected] Home Chi siamo Progetto Attività News Focus Mappa»
  → «Attività News Focus Mappa del sito Abili a proteggere > News > Seminari e convegni > Corso di formazione per la comunicazione efficace con le persone sorde in caso di emergenza per i Vigili del fuoco delle Marche Corso di formazione per la comunicazione efficace con le persone sorde in caso di emergenza per i Vig»
  → «lle Marche Sabato 25 maggio presso il Comando Provinciale dei Vigili del Fuoco di Ancona si è tenuto un corso di formazione per la comunicazione con le persone sorde Si è svolto sabato 25 maggio presso il comando Provinciale dei Vigili del Fuoco di Ancona, il corso di formazione organizzato dalla Direzione Regionale Marche,»
- [q9] Pescara. I servizi del COC saranno più inclusivi - YouTube — `https://www.youtube.com/watch?v=TgZPDomCa_8` · aperto: robots_non_verificabile (robots.txt non raggiungibile (URLError))
  «Protezione civile più Inclusiva a Pescara. Il comune attiva un numero per videochiamate WhatsApp dedicato alle persone sorde che vogliono contattare il COC i...»
- [q10] Abili a proteggere : A Pescara “FormAbili”, seminario sulla disabilità in emergenza per volontari di protezion — `https://www.abiliaproteggere.net/2016/11/16/a-pescara-formabili-seminario-sulla-disabilita-in-emergenza/` · aperto: ok
  «&quot;FormAbili è il seminario formativo organizzato da Anpas sulla gestione della disabilità in emergenza - spiega Mazzocca - L&#x27;obiettivo di informare, formare, specializzare le capacità dei soccorritori di protezione civile in emergenza, nonché integrar»
  → «Abili a proteggere : A Pescara “FormAbili”, seminario sulla disabilità in emergenza per volontari di protezione civile abili a proteggere [email protected] Home Chi siamo Progetto Attività News Focus Mappa del sito»
  → «ome Chi siamo Progetto Attività News Focus Mappa del sito Abili a proteggere > News > Seminari e convegni > A Pescara “FormAbili”, seminario sulla disabilità in emergenza per volontari di protezione civile A Pescara “FormAbili”, seminario sulla disabilità in emergenza per volontari di protezione civile Si svolgerà»
  → «bili", dedicato ai volontari di protezione civile. Il seminario nasce dalla "necessità, in caso di disastri naturali, di tenere in considerazione soprattutto i bisogni specifici delle persone con disabilità in tutte le azioni svolte, usando i meccanismi della Protezione Civile". Il seminario è stato organizzato dal Comitato Regionale»
- [q11] Emergenza caldo, al via il piano del Comune di Pescara: assistenza ad anziani e persone fragili fino al 31 ago — `https://www.abruzzopopolare.com/2026/06/27/emergenza-caldo-al-via-il-piano-del-comune-di-pescara-assistenza-ad-anziani-e-persone-fragili-fino-al-31-agosto/` · aperto: ok
  «Come Croce Rossa siamo al fianco del Comune di Pescara, per il secondo anno di fila, in questo Piano Caldo. Un servizio utilissimo per le persone che sono sole e che hanno bisogno. A ogni chiamata che riceveremo daremo seguito nel più breve tempo possibile per»
  → «Emergenza caldo, al via il piano del Comune di Pescara: assistenza ad anziani e persone fragili fino al 31 agosto - Abruzzo Popolare Skip to content SezioniSezioni Seleziona una categoria Abruzzo Emotions Altre Notizie Ambiente Associazioni»
  → «tra idea Privacy Policy Cookie Policy Ricerca per: Home 2026 Giugno 27 Emergenza caldo, al via il piano del Comune di Pescara: assistenza ad anziani e persone fragili fino al 31 agosto Emergenza caldo, al via il piano del Comune di Pescara: assistenza ad anziani e persone fragili fino al 31 agosto È operativo il “Piano Ca»
  → «ativo il “Piano Caldo” del Comune di Pescara, il servizio attivato ogni anno durante il periodo estivo per offrire sostegno alle persone anziane e ai cittadini fragili privi di una rete familiare, particolarmente esposti ai rischi legati alle elevate temperature. I dettagli del piano sono stati presentati questa mattina, nel»
- [q11] Pescara attiva il Piano Emergenza Caldo: aiuti per anziani e fragili — `https://www.ladolcevita.tv/pescara-attiva-piano-caldo` · aperto: ok
  «Pescara attiva il Piano Emergenza ... da oggi, resterà attivo fino al 31 agosto. Il Comune di Pescara ha presentato il piano nella sede della Croce Rossa Italiana, in via Teramo 49....»
  → «Pescara attiva Piano Caldo Pescara attiva il Piano Emergenza Caldo: aiuti per anziani e fragili Search for: Home LDV Story Copertine Il Salotto de La Dolce Vita Editoriali News Informazione In primo piano Attualità Editoriale Sguardi dal Mondo Politica»
  → «in arrivo Abruzzo-Utile, Attualità, In primo piano, Informazione, News, Salute 27 Giugno 2026 Pescara attiva il Piano Emergenza Caldo: aiuti per anziani e fragili da Cinzia 0 0 Pescara attiva il Piano Emergenza Caldo per assistere anziani e cittadini fragili durante le giornate segnate dalle alte temperature. Il se»
  → «ivo è chiaro. Infatti, l’amministrazione vuole proteggere le persone più esposte ai rischi del caldo. In particolare, il piano si rivolge ad anziani, cittadini fragili e persone senza una rete familiare. Il Piano Emergenza Caldo a Pescara fino al 31 agosto Il servizio nasce in risposta all’emergenza nazionale legata all’onda»

Senza segnali di accessibilità:

- [q1] Opuscolo PROTEZIONE CIVILE ETR — `https://www.anffas.net/dld/files/9_%20ANFFAS%20PESCARA%20-%20OPUSCOLO%20ETR.pdf`
- [q1] Gruppo Comunale di Protezione Civile “GCVPC” Comune di Pescara — `https://pescara.trasparenza-valutazione-merito.it/web/trasparenza/papca-p?p_p_id=jcitygovalbopubblicazioni_WAR_jcitygovalbiportlet&p_p_lifecycle=2&p_p_state=pop_up&p_p_mode=view&p_p_resource_id=downloadAllegato&p_p_cacheability=cacheLevelPage&_jcitygovalbopubblicazioni_WAR_jcitygovalbiportlet_downloadSigned=true&_jcitygovalbopubblicazioni_WAR_jcitygovalbiportlet_id=5522446&_jcitygovalbopubblicazioni_WAR_jcitygovalbiportlet_action=mostraDettaglio&_jcitygovalbopubblicazioni_WAR_jcitygovalbiportlet_fromAction=recuperaDettaglio`
- [q1] Pescara, il Comune difende il nuovo Piano di Protezione Civile – Notizie d'Abruzzo — `https://www.notiziedabruzzo.it/politica-abruzzo/pescara-il-comune-difende-il-nuovo-piano-di-protezione-civile.html`
- [q1] 2023 Piano Provinciale di Protezione Civile Provincia di Pescara — `https://bura.regione.abruzzo.it/sites/bura.regione.abruzzo.it/files/bollettini/2023-05-04/all-piano-provinciale-di-protezione-civile-pe-def.pdf`
- [q1] Home | VAL PESCARA Protezione Civile ODV — `https://www.pcvalpescara.it/`
- [q1] Gruppo Comunale Volontari Protezione Civile Pescara | Pescara | Facebook — `https://www.facebook.com/p/Gruppo-Comunale-Volontari-Protezione-Civile-Pescara-61551524573499/`
- [q1] VAL PESCARA – Protezione Civile | L’opera umana più bella è di essere utile al prossimo — `https://pcvalpescara.wordpress.com/`
- [q1] VAL PESCARA - Protezione Civile - Scheda - Associazioni no Profit: il portale al servizio delle asso — `https://www.viainternet.org/nonprofit/scheda.asp?id_utente=8173`
- [q1] Protezione Civile a Pescara: trova numero — `https://www.paginegialle.it/abruzzo/pescara/protezione_civile.html`
- [q1] Volontari senza frontiere protezione civile Pescara | Pescara | ... — `https://www.facebook.com/volontarisenzafrontierepescara/`
- [q1] Modavi Pescara: corso di Protezione civile – CSV ABRUZZO — `https://www.csvabruzzo.it/pescara/bacheca-associazioni-pescara/modavi-pescara-corso-di-protezione-civile/`
- [q1] FISA-Protezione Civile- Unita' Cinofile Pescara | Pescara | Facebook — `https://www.facebook.com/FisaPescara/mentions/`
- [q1] Valtrigno Pescara Protezione Civile | Pescara — `https://www.facebook.com/valtrignopescara/`
- [q1] Protezione Civile Val Pescara... Colonna Protezione Civile ... — `https://www.facebook.com/pcvalpescara/videos/protezione-civile-val-pescaracolonna-protezione-civile-della-regione-abruzzo-in-/197628793218943/`
- [q2] Pescara, la Protezione civile si prepara alle emergenze invernali con due giorni di esercitazioni — `https://www.abruzzospeciale.it/2026/10/27/pescara-la-protezione-civile-si-prepara-alle-emergenze-invernali-con-due-giorni-di-esercitazioni/`
- [q2] Area 5 - Protezione Civile | Prefettura - Ufficio Territoriale del Governo di Pescara — `https://prefettura.interno.gov.it/it/prefetture/pescara/area-5-protezione-civile`
- [q2] Emergenze Protezione Civile - Prefettura - Ufficio Territoriale del Governo di Pescara — `https://www1.prefettura.it/pescara/contenuti/5704.htm`
- [q2] Protezione Civile | Prefettura - Ufficio Territoriale del Governo di Pescara — `https://prefettura.interno.gov.it/it/prefetture/pescara/protezione-civile`
- [q2] Esonda il fiume Pescara: protezione civile in campo, ma è solo un'esercitazione [FOTO] — `https://www.ilpescara.it/attualita/esondazione-fiume-pescara-esercitazione-protezione-civile.html`
- [q2] Area 5 - Protezione Civile, Difesa Civile e Coordinamento del Soccorso Pubblico | Prefettura - Uffic — `https://prefettura.interno.gov.it/it/prefetture/pescara/uffici/aree-e-servizi/area-5-protezione-civile-difesa-civile-e-coordinamento-soccorso-pubblico`
- [q2] Terremoto Centro Italia, Pescara si mette a disposizione della Protezione Civile con uomini e mezzi — `https://www.pescaranews.net/notizie/attualita/15440/terremoto-centro-italia-pescara-si-mette-a-disposizione-della-protezione-civile-con-uomini-e-mezzi`
- [q2] Allerta Meteo Pescara (PE) Oggi e Domani — `https://allertameteo.app/abruzzo/pescara/pescara`
- [q3] Gruppo Comunale Volontari Protezione Civile Pescara | Pescara | ... — `https://www.facebook.com/61551524573499/videos/cad00eeb/25399219023075271/`
- [q3] Val Pescara Protezione Civile odv | Pescara | Facebook — `https://www.facebook.com/pcvalpescara/videos/campo-scuola-2024-preparativi/995685441933173/`
- [q3] Protezione Civile - A Pescara corsi di formazioni per volontari - YouTube — `https://www.youtube.com/watch?v=k4BDK6-huuk`
- [q3] Gruppo Comunale Volontari Protezione Civile Pescara ... — `https://www.instagram.com/gcvpc_pescara/`
- [q3] Protezione civile: corso base nel weekend a Pescara — `https://www.ilpescara.it/formazione/corsi-formazione/protezione-civile-corso-base-weekend-pescara-aprile-2026.html`
- [q3] Protezione civile: open day per diventare volontario e aiutare gli altri — `https://www.ilpescara.it/formazione/corsi-formazione/protezione-civile-open-day-volontario-aiutare-altri.html`
- [q3] Pescara: la macchina della protezione civile comunale si esercita simulando l'esondazione del fiume  — `https://www.rete8.it/cronaca/pescara-la-macchina-della-protezione-civile-comunale-si-esercita-simulando-lesondazione-del-fiume/`
- [q3] FISA-Protezione Civile- Unita' Cinofile Pescara | Pescara | Facebook — `https://www.facebook.com/FisaPescara/`
- [q5] Protezione civile, scontro sullo spostamento delle aree d’emergenza tra ritardi e Nuova Pescara — `https://www.ilpescara.it/politica/delocalizzazione-aree-emergenza-polemica-delibera-comunale.html`
- [q5] Protezione Civile della zona di Pescara — `https://www.paginebianche.it/abruzzo/pescara/protezione-civile.html`
- [q6] Agenzia di Protezione Civile Regione Abruzzo: sito ufficiale — `https://protezionecivile.regione.abruzzo.it/`
- [q6] Lite sul piano di Protezione civile - Pescara — `https://www.ilcentro.it/pescara/lite-sul-piano-di-protezione-civile-1.2900455`
- [q7] Il sindaco di Pescara Masci e il Piano di Protezione Civile: "Un lavoro certosino e utile" - Abruzzo — `https://www.abruzzopopolare.com/2026/09/02/il-sindaco-di-pescara-masci-e-il-piano-di-protezione-civile-un-lavoro-certosino-e-utile/`
- [q7] Esercitazione di protezione civile a Pescara per testare le radiocomunicazioni in emergenza | Minist — `https://www.interno.gov.it/it/notizie/esercitazione-protezione-civile-pescara-testare-radiocomunicazioni-emergenza`
- [q7] Protezione civile e prevenzione, a Pescara confronto tra istituzioni — `https://www.abruzzonews.eu/protezione-civile-e-prevenzione-a-pescara-confronto-tra-istituzioni-696736.html`
- [q10] Pescara sarà il palcoscenico della conclusione del progetto europeo Rescue Net sulla Protezione civi — `https://www.abruzzonews24.com/pescara-sara-il-palcoscenico-della-conclusione-del-progetto-europeo-rescue-net-sulla-protezione-civile-inclusiva/`
- [q11] Piano di Protezione civile di Pescara, Masci: «Altro che copia e incolla, oltre 700 strutture mappat — `https://www.abruzzospeciale.it/2026/09/02/piano-di-protezione-civile-di-pescara-masci-altro-che-copia-e-incolla-oltre-700-strutture-mappate/`
- [q11] Pescara: approvato il Piano di Protezione civile 2026 - Rete8 — `https://www.rete8.it/cronaca/pescara-approvato-il-piano-di-protezione-civile-2026/`
- [q11] Pescara. Piano di Protezione civile: le analogie con il Piano di Montesilvano nella prospettiva dell — `https://giornaledimontesilvano.com/41868-pescara-piano-di-protezione-civile-le-analogie-con-il-piano-di-montesilvano-nella-prospettiva-della-nuova-pescara`
- [q11] Piano di emergenza esterna | Prefettura - Ufficio Territoriale del Governo di Pescara — `https://prefettura.interno.gov.it/it/prefetture/pescara/notizie/piano-emergenza-esterna`
- [q11] Super pioggia, il Pescara fa paura: «Superata la soglia del pre allarme». Scontro politico sull’emer — `https://www.ilmessaggero.it/abruzzo/pescara_aterno_sagittario_pre_allarme_allagamenti-9864774.html`

## C2 — video (46)

La traccia di sottotitoli è quella caricata a parte; i sottotitoli **impressi** non sono rilevabili dall'API (protocollo v0.2 §3).

| id | da | canale | data | traccia | titolo |
|---|---|---|---|---|---|
| AYdZmKFK5Yw | ricerca | CSV Abruzzo - delegazione Pesc | 2019-10-01 | no | CSV Pescara e Protezione Civile Valpescara: "In sicurezza, buone pratiche di Protezione Ci |
| N_h3tHSzEF0 | canale | Comune di Pescara | 2022-07-06 | no | Presentazione Pescara LIS |
| rmCpoMG_Bs0 | canale | Comune di Pescara | 2017-04-07 | no | Riprende il servizio di interpretariato per cittadini non udenti |
| CctmAYpP2R8 | ricerca | Anpasnazionale | 2020-10-09 | no | Io non rischio 2020 in LIS |
| IIHfksRu7gY | ricerca | Anpasnazionale | 2018-10-15 | no | Io non rischio 2018 in LIS - Sicilia |
| 9u_b3PqUOj8 | ricerca | Anpasnazionale | 2020-10-11 | no | Io non rischio alluvione in LIS |
| O2xyHdiRFyA | ricerca | Anpasnazionale | 2018-10-15 | no | Scandicci: io non rischio 2018 in LIS |
| mLHvVeVr2Bc | ricerca | CSV Lazio ETS | 2020-05-16 | no | Marco Lorentini, COV Protezione Civile Lazio - Gli esperti sul campo... (versione LIS) |
| Y8XxlUllYbA | ricerca | Corriere della Sera | 2021-02-12 | no | Covid, Rezza: «Preoccupano le varianti, dobbiamo velocizzare le vaccinazioni» |
| q6BPOnl4QeI | pagina | Emergenza Sordi | 2021-06-26 | no | App Telegram - Servizio SOS Emergenza collegato con la Polizia Locale di Pescara |
| Uf2fQK54gGU | pagina | Emergenza Sordi | 2021-06-26 | no | App Municipium - Servizio SOS Emergenza collegato con la Polizia Locale di Pescara |
| 0pCmoOrnMdw | ricerca | Ente Nazionale Sordi | 2020-03-18 | no | Emergenza Coronavirus: il quinto Bollettino Informativo ENS su scuola e università |
| ohKkwa-smwg | ricerca | G.C.V. Protezione Civile Bucci | 2020-10-04 | no | IO NON RISCHIO - Buccinasco |
| fWy7guF8lsk | ricerca | Gianfranco Zaccagnini | 2022-10-15 | no | App Protezione Civile - Comune di Bussi sul Tirino - By Appinnova |
| z16w2yYm-8Y | ricerca | Io non rischio | 2018-10-13 | no | Io non rischio 2018 - La piazza di Pescara in LIS |
| nHNpeBbvaSA | ricerca | LAQTV | 2025-11-27 | no | Pescara. Protezione Civile regionale: dal 27 al 30 novembre "Volontari di futuro" |
| nb2bAjlmMxc | ricerca | LAQTV | 2025-04-01 | no | Corso per volontari di Protezione Civile a Pescara |
| VZKX3q_6RMc | ricerca | LAQTV | 2026-09-01 | no | Pescara. Approvato l'aggiornamento del piano di Protezione Civile |
| a2JKhXcJPNY | ricerca | LAQTV | 2026-06-20 | no | Si chiude a Pescara il progetto "Rescue Net": per una protezione civile inclusiva |
| 7QTISDLZo2c | ricerca | LAQTV | 2025-12-08 | no | Pescara. La Protezione Civile nelle scuole |
| NBpq6zSkyU4 | ricerca | Pasquarelli Auto | 2025-12-09 | no | Dongfeng Pasquarelli Auto - Protezione Civile Pescara - VolontaRI di Futuro |
| 2znql36jhzo | ricerca | Protezione Civile Varazze ODV | 2020-10-11 | no | TRADUZIONE in LINGUA dei SEGNI ITALIANA (LIS) Scheda Alluvione - IO NON RISCHIO 2020 |
| gRT2RHgcbqo | ricerca | Pubblica Assistenza S.R. Pisa | 2017-10-09 | no | IoNonRischio 2017 |
| WRaTVmp4520 | ricerca | Pupia News | 2025-11-30 | no | Marsilio - Anche Gianni Morandi ha fatto visita all’evento di Protezione Civile a Pescara  |
| zuwiuLM5lyA | ricerca | Rete8 | 2019-05-15 | no | Pescara – Un corso base per la Protezione Civile |
| -QoKakQs_Cs | ricerca | Rete8 | 2019-11-09 | no | Pescara – Protezione Civile, volontari nelle scuole |
| afcBt1cjgNE | ricerca | SUPER J | 2025-11-29 | no | Pescara / Protezione Civile: l'unicità dell'ospedale da campo in piazza Salotto |
| d-wkc1XTgDM | ricerca | SUPER J | 2026-09-01 | no | Pescara / PD segnala il piano di protezione civile con imbarazzanti refusi |
| CMtM0bZ1JgY | ricerca | SUPER J | 2025-04-01 | no | Pescara / Corso base per aspiranti volontari di protezione civile sabato e domenica |
| yalNdVm8ZVs | ricerca | SUPER J | 2025-01-18 | no | Pescara / Promozione della conoscenza nella rete di protezione civile |
| WpJdZUOqc0E | ricerca | SUPER J | 2024-11-25 | no | Pescara. A scuola di Protezione Civile in tre Istituti scolastici |
| -ZZJVTJECTg | ricerca | SUPER J | 2025-11-27 | no | Pescara / "Volonta-ri di futuro": sabato grande esercitazione di protezione civile |
| CeHpZw3mhEk | ricerca | Storytime Haven | 2026-11-06 | sì | The Kidnapped President by Guy Boothby / Adventure Fiction Full Audiobook |
| d4nCuEPkIMw | ricerca | TG2000 | 2016-10-18 | no | Terremoto:addio alle tendopoli ad Amatrice. Ad Arquata del Tronto arrivano i fondi per ric |
| 0qzpHCci-6o | ricerca | TV SEI | 2025-11-27 | no | Protezione Civile, sabato maxi esercitazione in provincia di Pescara |
| lbnvi1VJSW8 | ricerca | TV SEI | 2022-06-08 | no | Pescara. Via libera alla Protezione Civile Comunale |
| VKq1bkehdE8 | ricerca | TV SEI | 2024-08-06 | no | Incendi e nubifragi, per la Protezione Civile di Pescara giornate intense |
| z8kJEhvEvf0 | ricerca | TV SEI | 2013-09-28 | no | Pescara. Pronto il piano di Protezione Civile |
| fpGP62k9F8U | ricerca | TV SEI | 2024-11-25 | no | Pescara, studenti a scuola di Protezione Civile |
| hKq-d9waoGE | ricerca | TV SEI | 2016-04-30 | no | Pescara. Le buone pratiche di protezione civile |
| azVkmgH9aik | ricerca | TV SEI | 2026-01-06 | no | Maltempo a Pescara. Protezione civile in allerta |
| 1dV0Z-78lEg | ricerca | Telemax | 2013-05-15 | no | Protezione civile, si estende modello Val Pescara |
| dzLgE7SFQGg | ricerca | io non rischio - Livorno 2020 | 2020-10-06 | no | io non rischio 2020 in LIS |
| BLnKr2loGW8 | pagina | poliziadistato | 2026-10-24 | no | Il Capo della Polizia a SkyTG24: nelle proteste “non siamo controparte dei giovani” |
| kKU8jj93Qgg | ricerca | stefano faggian | 2020-03-13 | no | LIS Coronavirus / protezione civile / un metro dal marito, dalla moglie e dagli figli, etc |
| g1_dUBNwg0A | ricerca | ☆ ZEFIRO ☆  | 2011-05-27 | no | Biella Lis |

Video con segnali di accessibilità nel titolo o nella descrizione:

- `z16w2yYm-8Y` Io non rischio 2018 - La piazza di Pescara in LIS — «Uno sguardo ad una delle nostre piazze dell'edizione del 2018 di Io non rischio e ai nostri volontari, cuore della Campagna nazionale di buone pratiche di protezione civile. Nel video, una volontaria di Pescara, Fabrizia Longa, invita nella lingua dei segni (LIS) i cittadini a partecipare in piazza »
- `2znql36jhzo` TRADUZIONE in LINGUA dei SEGNI ITALIANA (LIS) Scheda Alluvione - IO NON RISCHIO 2020 — «Io non rischio è una campagna di comunicazione nazionale sulle buone pratiche di protezione civile. Ma ancora prima di questo, Io non rischio è un proposito, un’esortazione che va presa alla lettera. L’Italia è un paese esposto a molti rischi naturali, e questo è un fatto. Ma è altrettanto vero che »
- `mLHvVeVr2Bc` Marco Lorentini, COV Protezione Civile Lazio - Gli esperti sul campo... (versione LIS) — «Versione Lis del video in cui Marco Lorentini, presidente del Coordinamento delle Organizzazioni di Volontariato di Protezione Civile della Regione Lazio, ci parla delle attività dei 4500 volontari del coordinamento, attivi per l'emergenza Coronavirus in tutto il Lazio. Le attività consistono in: mo»
- `CctmAYpP2R8` Io non rischio 2020 in LIS — «👋Elisa presenta #iononrischio2020 nella lingua dei segni. 😷💛😷🧡😷Un'edizione che faremo online, distanti ma uniti 🖥️🤳Dirette video, letture animate, spiegazioni dei piani di emergenza comunali, presentazioni in LIS, eventi divulgativi per raccontare il nostro territorio e i rischi che lo caratterizzan»
- `IIHfksRu7gY` Io non rischio 2018 in LIS - Sicilia — «Dalla Sicilia Io non rischio 2018 in LIS»
- `g1_dUBNwg0A` Biella Lis — «Biella nella lingua dei segni Italiana Lis»
- `9u_b3PqUOj8` Io non rischio alluvione in LIS — «Sai cosa fare in caso di alluvione? Elisa ce lo racconta nella lingua dei segni»
- `kKU8jj93Qgg` LIS Coronavirus | protezione civile | un metro dal marito, dalla moglie e dagli figli, etc — «»
- `dzLgE7SFQGg` io non rischio 2020 in LIS
- `O2xyHdiRFyA` Scandicci: io non rischio 2018 in LIS — «Una condivisione di #iononrischio2018 in LIS Video Daniele Santabarbara»
- `N_h3tHSzEF0` Presentazione Pescara LIS
- `rmCpoMG_Bs0` Riprende il servizio di interpretariato per cittadini non udenti

## Altri risultati di C7 (solo titolo, 57)

- [q4] La lingua dei segni nelle scuole: il progetto a Pescara - Notizie - NUOVO Cityrumors Abruzzo Notizie — `https://www.cityrumorsabruzzo.it/pescara/la-lingua-dei-segni-nelle-scuole-il-progetto-a-pescara.html`
- [q4] Riconoscimento Ufficiale della LIS e LIST - SP ENS Pescara — `https://pescara.ens.it/index.php/20-normativa/45-riconoscimento-della-lis-lingua-dei-segni-italiana`
- [q4] “Segni in Gioco”: LIS e inclusione nella scuola dell’Infanzia Colle Pineta di Pescara - Il Pomeriggi — `https://www.ilpomeriggio.it/dipescara/segni-in-gioco-lis-e-inclusione-nella-scuola-dellinfanzia-colle-pineta-di-pescara/`
- [q4] Interpreti Lis (Lingua dei segni): con un'avviso pubblico l'amministrazione crea la prima graduatori — `https://www.ilpescara.it/attualita/interpreti-lis-bando-comune-graduatoria.html`
- [q4] Emergenza Coronavirus: gli aggiornamenti della Protezione civile in Lis - Redattore Sociale — `https://www.redattoresociale.it/article/notiziario/emergenza_coronavirus_gli_aggiornamenti_della_protezione_civile_in_lis`
- [q4] Al Comune di Pescara si parlerà la lingua dei segni — `http://www.ilpescara.it/cronaca/comune-di-pescara-lingua-dei-segni.html`
- [q4] A Pescara il Comune parlerà la Lingua dei Segni — `http://www.rete8.it/cronaca/12345a-pescara-il-consiglio-parlera-la-lingua-dei-segni/`
- [q4] Corso LIS Pescara 2025 GRATUITO - LISTube — `https://listube.it/corso-lis-pescara/`
- [q4] Susanna Di Pietra, interprete lingua dei segni Protezione Civile | TusciaUp — `https://www.tusciaup.com/susanna-di-pietra-interprete-lingua-dei-segni-protezione-civile/161389`
- [q4] Emergenza Coronavirus: conferenze stampa in LIS - Abili a proteggere — `https://www.abiliaproteggere.net/2020/02/25/conferenze-stampa-lis/`
- [q4] 2 Corsi lis lingua italiana dei segni in provincia di PESCARA 2026 — `https://www.tuttoformazione.com/corsi-lis-lingua-italiana-dei-segni_pescara_spe_t.html`
- [q4] Coronavirus Italia, aggiornamenti Protezione Civile in LIS — `https://www.abilitychannel.tv/coronavirus-italia-aggiornamenti-protezione-civile-in-lis/`
- [q4] Il Piano di protezione civile comunale in Lingua dei segni italiana (Lis) / Approfondimenti / Vivere — `https://www.comune.trento.it/Vivere-il-comune/Approfondimenti/Il-Piano-di-protezione-civile-comunale-in-Lingua-dei-segni-italiana-Lis`
- [q4] Movimento LIS Subito APS - — `https://www.lissubito.com/`
- [q6] Easy-to-Read per le scuole — Protezione Civile Genzano di Roma — `https://www.protezionecivilegenzano.it/formazione/easy-to-read-scuola/`
- [q7] CORSO ONLINE: La CAA-COMUNICAZIONE AUMENTATIVA ALTERNATIVA NELLA PRATICA QUOTIDIANA | Corsi Online G — `https://www.igeacps.it/prodotto/corso-online-la-caa-comunicazione-aumentativa-alternativa-nella-pratica-quotidiana/`
- [q7] Ausilioteca : CAA e tecnologie assistive per la comunicazione - Fondazione Paolo VI — `https://www.fondazionepaolosesto.org/ausilioteca-caa-tecnologie-assistive-la-comunicazione/`
- [q7] La Comunicazione Aumentativa Alternativa: cos'è e quali sono i vantaggi — `https://www.igeacps.it/la-comunicazione-aumentativa-alternativa-cose-e-quali-sono-i-vantaggi/`
- [q7] Abili a proteggere : Comunicazione Aumentativa e Alternativa: che cos’è? — `https://www.abiliaproteggere.net/2020/09/19/comunicazione-aumentativa-e-alternativa-che-cose/`
- [q7] Comunicazione aumentativa alternativa CAA - YouTube — `https://www.youtube.com/playlist?list=PL2UxculqCIVLOpJm7TuhsruIopgEvvD_G`
- [q7] Scheda stampabile: Comunicare con i simboli in emergenza (CAA) — Scuola Primaria — `https://www.protezionecivilegenzano.it/formazione/schede-stampabili/tabella-caa-emergenza-primaria/`
- [q7] ACA Pescara — `https://www.aca.pescara.it/notizie`
- [q7] Cosa è la CAA – CTS Bologna — `https://bo.cts.istruzioneer.it/caa/cosa-e-la-caa/`
- [q8] Home - Unione Italiana dei Ciechi e degli ipovedenti di Pescara — `https://www.uicipe.it/`
- [q8] UNIONE ITALIANA DEI CIECHI E DEGLI IPOVEDENTI Progetto: SIGHT FIRST — `https://www.uicchi.it/wp-content/uploads/2026/03/SCU-Progetto-SIGHT-FIRST-2026-2027.pdf`
- [q8] UICI Abruzzo — `https://www.uiciechi.it/abruzzo/`
- [q8] UNIONE ITALIANA DEI CIECHI E DEGLI IPOVEDENTI Progetto: MEDIA MEDIA Allegato A — `https://www.uiciechi.it/serviziocivile/bando2026/PROG_MEDIA.pdf`
- [q8] centro regionale di trascrizione braille – entita' autorizzata — `https://www.uiciechi.it/abruzzo/stamperia.htm`
- [q8] IL SUPERAMENTO DELLE BARRIERE PERCETTIVE PER I DISABILI VISIVI — `https://www.mobilitaautonoma.org/documenti/Il%20superamento%20delle%20barriere%20percettive%20per%20i%20disabili%20visivi_Nardone%202021.pdf`
- [q8] Uiciechi — `https://www.uiciechi.it/abruzzo/normeregionali.htm`
