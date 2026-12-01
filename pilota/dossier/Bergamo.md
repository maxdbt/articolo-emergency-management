# Dossier — Bergamo

Raccolto il 2026-11-03T19:37:01 con `pilota_raccogli.py` (protocollo v0.3). Host: `www.comune.bergamo.it`. Tempo: 209 s.

## Canali

```
{
 "C1": {
  "sitemap_lette": 4,
  "url_pertinenti_da_sitemap": 36,
  "richieste": 88,
  "tetto_raggiunto": false
 },
 "C7": {
  "query": 12,
  "risultati": 222,
  "errori": [],
  "esterni_pertinenti": 56
 },
 "C2": {
  "id_da_pagine": 0,
  "video": 51,
  "errori": [],
  "canali_ufficiali": [
   {
    "rif": "user:comunebg",
    "origine": "sito",
    "id": "UCo7J2XxEAV3a7LH8qX0f7Kw",
    "titolo": "Comune di Bergamo",
    "video_caricati_letti": 1000,
    "errore": "",
    "fuori_tema_scartati": 980
   }
  ]
 }
}
```

## Ostacoli (18 richieste non riuscite o non fatte)

robots_blocco × 16, robots_non_verificabile × 1, HTTP 404 × 1

- `https://pagamentipa.comune.bergamo.it/it/civil-defence-alerts` — robots_non_verificabile (HTTP 500 sul robots.txt: irraggiungibile, divieto) — link: «Allerte di Protezione civile - Comune di Bergamo»
- `https://www.comune.bergamo.it/document:s_italia:utilizzo.locali.sotterranei.semisotterranei;emergenza` — robots_blocco (regola: /document:*) — link: «Piano di gestione dell’emergenza e di evacuazione con relative planimetrie | Sportello Tel»
- `https://www.comune.bergamo.it/unita-organizzativa/servizio-pronto-intervento-e-protezione-civile` — HTTP 404 — link: «Servizio pronto intervento e protezione civile»
- `https://www.comune.bergamo.it/document:r_lombar:opere.strutturali;opere.zona.sismica;modulistica.regionale` — robots_blocco (regola: /document:*) — link: «scarica il file regionale»
- `https://www.comune.bergamo.it/api/modulo/v1/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Btrasmissione.documentazione/download_pdf` — robots_blocco (regola: /api/*)
- `https://www.comune.bergamo.it/api/modulo/v1/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bmodulisticaxml/download_attachment_pdf` — robots_blocco (regola: /api/*)
- `https://www.comune.bergamo.it/api/modulo/v1/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Brispetto.normativa.antisismica%3Bdichiarazione.sostitutiva/download_pdf` — robots_blocco (regola: /api/*)
- `https://www.comune.bergamo.it/api/modulo/v1/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bcongruita.conformita.progetto.strutturale%3Basseverazione/download_pdf` — robots_blocco (regola: /api/*)
- `https://www.comune.bergamo.it/api/modulo/v1/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bcongruita.conformita.progetto.architettonico%3Bdichiarazione.sostitutiva/download_pdf` — robots_blocco (regola: /api/*)
- `https://www.comune.bergamo.it/api/modulo/v1/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Binterventi.sopraelevazione%3Battestazione/download_pdf` — robots_blocco (regola: /api/*)
- `https://www.comune.bergamo.it/api/modulo/v1/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bcongruita.contenuti.relazione.geologica%3Bdichiarazione/download_pdf` — robots_blocco (regola: /api/*)
- `https://www.comune.bergamo.it/api/modulo/v1/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bcongruita.relazione.geologica%3Bdichiarazione.sostitutiva/download_pdf` — robots_blocco (regola: /api/*)
- `https://www.comune.bergamo.it/api/modulo/v1/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Binterventi.opere.sistemi.geotecnici%3Bdichiarazione.sostitutiva/download_pdf` — robots_blocco (regola: /api/*)
- `https://www.comune.bergamo.it/api/modulo/v1/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Brelazione.tecnica/download_pdf` — robots_blocco (regola: /api/*)
- `https://www.comune.bergamo.it/api/modulo/v1/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bfine.lavori%3Bcomunicazione/download_pdf` — robots_blocco (regola: /api/*)
- `https://www.comune.bergamo.it/api/modulo/v1/document%3Ar_lombar%3Atrasmissione.integrazioni%3Bedilizia.sismica%3Btrasmissione.documentazione/download_pdf` — robots_blocco (regola: /api/*)
- `https://www.comune.bergamo.it/api/modulo/v1/document%3As_italia%3Aedilizia.privata%3Bautorizzazione.sismica%3Bvolturazione%3Bdomanda/download_pdf` — robots_blocco (regola: /api/*)
- `https://www.comune.bergamo.it/api/modulo/v1/document%3As_italia%3Aedilizia.privata%3Bcambio.intestazione%3Bdeposito.sismico%3Bcomunicazione/download_pdf` — robots_blocco (regola: /api/*)

## Canali YouTube del comune (1)

- Comune di Bergamo (`UCo7J2XxEAV3a7LH8qX0f7Kw`, da sito): 1000 video caricati letti, 980 fuori tema scartati

## Siti collegati dalle pagine pertinenti (non aperti)

- `whatsapp://send?text=%20https://www.comune.bergamo.it/action%3Ac_a794%3Avolontari.protezione.civile` «Whatsapp» — da `https://www.comune.bergamo.it/action:c_a794:volontari.protezione.civile`
- `https://storage.googleapis.com/stu-bergamo-public-prod/2026-06/2026.51.pdf` «documento n. 2026.51 ore 13:56 per rischio idro-meteo» — da `https://www.comune.bergamo.it/notizie/allerta-meteo%3A-criticit%C3%A0-gialla-per-rischio-idrogeologico-e-rischio-temporali-su-bergamo`
- `https://www.geoportale.regione.lombardia.it/it/metadati?p_p_id=detailSheetMetadata_WAR_gptmetadataportlet&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_detailSheetMetadata_WAR_gptmetadataportlet_identifier=r_lombar%3Ac020b7d6-e5d3-45af-9759-636756a0ed40&_jsfBridgeRedirect=true` «Rischio Incendio Boschivo» — da `https://www.comune.bergamo.it/notizie/incendi-boschivi-stato-di-alto-rischio-in-tutta-la-lombardia`
- `http://www.indicenormativa.it/norme/procedimenti/lavori.zona.sismica?istituzione=Comune%20di%20Bergamo` «Normativa di riferimento» — da `https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica%3Bautorizzazione.inizio.lavori`
- `http://www.protezionecivile.gov.it/jcms/it/rischio_sismico.wp` «sito della Protezione civile» — da `https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica`
- `https://nginx.stu3-master-lombardia.prod.globogis.srl/sites/default/files/2019-02/Mappa_sismica_Lombardia.pdf` «Consulta la mappa della Regione Lombardia» — da `https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica`
- `https://www.fondazionebergamo.it/solidarieta-per-lalluvione-del-9-settembre-2024/` «Leggi il bando» — da `https://www.comune.bergamo.it/action%3Ac_a794%3Achiedere.contributo.fondo.solidarieta.alluvione`
- `https://www.procedimenti.servizirl.it/mutaprocedimenti20/services/pratichePublicServlet/downloadPDF/SISMICA` «Scarica il file regionale» — da `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bmodulistica.regionale`

## C1 — pagine e documenti aperti (33 con segnali o documenti, 53 senza)

### Grande affluenza dei presenti al seminario App 112 Where Are U e LombardiaLIS a Bergamo - Emergenza Sordi APS

`https://www.emergenzasordi.org/it/news/133653/grande-affluenza-dei-presenti-al-seminario-app-112-where-are-u-e-lombardialis-a-bergamo` · html · da: C7 esterno q9 · prof. 0 · 3676 car.
- accessibilità/disabilità: «Grande affluenza dei presenti al seminario App 112 Where Are U e LombardiaLIS a Bergamo - Emergenza Sordi APS Salta al contenuto principale Regione Lazio Emergenza Sordi APS Seguici su Cerca Emergenza Sordi APS Home Chi siamo Progetti Come sostenerci Tra» ‖ «tezione Civile , Salute , Sociale Si è concluso sabato sera il seminario a Bergamo, con grande affluenza dei partecipanti, organizzato dall’Unione Sportiva Sordi Bergamo A.S.D., in stretta collaborazione con Emergenza Sordi APS, AREU Lombardia ed ATS Città Metropolitana di Milano sull'App “112 Where Are U” dell’AREU Lom» ‖ «UE 112. È stato illustrato in maniera dettagliata il Servizio LombardiaLIS (www.lombardialis.it), un servizio innovativo e gratuito di video-interpretariato in lingua dei segni italiana (LIS) accessibile da qualunque smartphone, tablet e computer che consente di avere a disposizione interpreti professionisti collegati in video-chiamat» ‖ «ondazione Protettorato di S. Giuseppe ETS Stalettì (CZ) quarto comune della Calabria e terzo comune di Catanzaro ad attivare presto il servizio "SOS Emergenza Sordi" tramite l’App Municipium Emergenza Sordi APS al Convegno ANS per la Giornata Mondiale del Sordo 2026 Emergenza Sordi al Meeting Giovani ANPAS Emilia-Romagna»
- allerta: «Grande affluenza dei presenti al seminario App 112 Where Are U e LombardiaLIS a Bergamo - Emergenza Sordi APS Salta al contenuto principale Regione Lazio Emergenza» ‖ «di Patrocinio Contatti Seguici su Home > Notizie> Pari opportunità > Grande affluenza dei presenti al seminario App 112 Where Are U e LombardiaLIS a Bergamo Grande affluenza dei presenti al seminario App 112 Where Are U e LombardiaLIS»

### Consegnati due importanti premi Municipium-Emergenza Sordi - Emergenza Sordi APS

`https://www.emergenzasordi.org/it/news/consegnati-due-importanti-premi-municipium-emergenza-sordi` · html · da: C7 esterno q9 · prof. 0 · 2590 car.
- materiali citati: «rogetto “Emergenza Sordi” al Comune di Aprilia Premio Speciale Progetto “Emergenza Sordi” provincia di Bergamo al Comune di Dalmine Abbiamo distribuito gratuitamente, in collaborazione con la Dienpi, le mascherine trasparenti alle istituzioni presenti all'Assemblea ANCI per sensibilizzare l»
- accessibilità/disabilità: «Consegnati due importanti premi Municipium-Emergenza Sordi - Emergenza Sordi APS Salta al contenuto principale Regione Lazio Emergenza Sordi APS Seguici su Cerca Emergenza Sordi APS Home Chi siamo Progetti Co» ‖ «Privacy Sistema Qualità Collaborazioni Richiesta di Patrocinio Contatti Seguici su Home > Notizie> Consegnati due importanti premi Municipium-Emergenza Sordi Consegnati due importanti premi Municipium-Emergenza Sordi Pubblicato il 24 novembre 2022 • Emergenza Sordi , Sociale Mercoledì 23 novembre a Bergamo, du» ‖ «voce del Paese”, sono stati consegnati, in stretta collaborazione con il Gruppo Maggioli-Municipium, due importanti premi: Premio Speciale Progetto “Emergenza Sordi” al Comune di Aprilia Premio Speciale Progetto “Emergenza Sordi” provincia di Bergamo al Comune di Dalmine Abbiamo distribuito gratuitamente, in collaborazione» ‖ «a Dienpi, le mascherine trasparenti alle istituzioni presenti all'Assemblea ANCI per sensibilizzare l'importanza della comunicazione accessibile con le persone sorde. Condividi: Facebook Twitter Whatsapp Telegram LinkedIn Vedi azioni Invia Stampa Ascolta Notizie correlate Emergenza Sordi al Meeting Giovani ANPAS»
- allerta: «I per sensibilizzare l'importanza della comunicazione accessibile con le persone sorde. Condividi: Facebook Twitter Whatsapp Telegram LinkedIn Vedi azioni Invia Stampa Ascolta Notizie correlate Emergenza Sordi al Meeting Giovani ANPAS E» ‖ «munali, nelle Farmacie Comunali, nella Biblioteca Comunale e nella stazione della Polizia Locale Concluso il seminario App 112 Where Are U a Montepaone Lido (CZ) Presentato un Poster “Servizio Accessibile per le Persone Sorde nel Sistema Soc»

### Bergamo, nascono 14 Unità territoriali per l’emergenza sociale Covid-19 - BergamoNews

`https://www.bergamonews.it/2020/03/21/bergamo-nascono-14-unita-territoriali-per-lemergenza-sociale-covid-19/361668/` · html · da: C7 esterno q11 · prof. 0 · 12406 car.
- accessibilità/disabilità: «ci e la Fondazione della Comunità Bergamasca hanno messo a punto un piano d’azione per rispondere in modo adeguato ai bisogni delle persone, soprattutto le più fragili Il passaggio dei malati Covid-19 in dimissione dagli ospedali e il loro ritorno sul territorio rischiano, nelle prossime settimane, di mettere sotto stress il» ‖ «onoscenza del territorio, daranno vita ad altrettante Unità Territoriali per l’Emergenza Sociale–Covid-19, per svolgere attività di informazione, sostegno alle fragilità e gestione logistica. “Il progetto, finanziato con risorse pubbliche e private, avrà come catalizzatore finanziario la Fondazione della Comunità Bergamasca» ‖ «Bergamo, delle 14 Unità di Emergenza Sociale ”. Cosa farà in concreto ogni unità territoriale? Interverrà su tre livelli di azione: informazione, sostegno alla fragilità, logistica. L’informazione al cittadino verrà assicurata attraverso l’attivazione di un call center o la messa in rete dei contatti dei singoli Comuni per u» ‖ «sociali. Il servizio di ascolto si occuperà inoltre di orientare anche le richieste ai successivi livelli di intervento sociale territoriale. Il sostegno alla fragilità prevede la strutturazione di modalità operative per la presa in carico e la gestione dei bisogni sociali delle persone Covid-19 in condizione di dimissione»
- documenti linkati: [Pubblicità](https://cdn.bergamonews.it/wp-content/uploads/2026/01/Comunicazione-2026.pdf)

### Vademecum%20r03.pdf

`https://www.comune.bergamo.it/sites/default/files/allegatinews/Vademecum%20r03.pdf` · pdf · da: seme · prof. 0 · 15305 car.
PDF, 26 pagine, **testo estraibile: si**, disabilità nominata nel testo letto: sì
- materiali citati: «liotecarie raccontano le fiabe su facebook per i bambini; i negozianti si sono attrezzati per consegnare a casa la spesa o i pasti. Questo vademecum aiuterà a orientarsi, a sapere che potete contare su di noi e sulle migliori energie della nostra città, che reagisce al virus e che cont»
- accessibilità/disabilità: «e dedicato ai servizi per la domiciliarità. • Attivazione della Linea Diretta a favore delle persone disabili e delle loro famiglie in carico ai servizi alla disabilità, gestita dagli operatori dei servizi sospesi temporaneamente per l’emergenza COVID-19 in grado di fornire informazioni, ascolto e orientamento di eventuali» ‖ «teriali di lavoro a scuola. Per vedere e utilizzare i materiali aprire nel browser il seguente link: padlet.com/idrisorse/primaria Monitoraggio per alunni con disabilità La fase di grande incertezza dovuta alla diffusione del Covid-19 costringe ad affrontare una situazione che ha ricadute importanti sulla vita delle persone» ‖ «ssorato all’Istruzione e le cooperative sociali Serena e Alchimia, per effettuare un monitoraggio diretto della situazione che stanno vivendo gli alunni con disabilità, per i quali è attivo il Servizio di Assistenza I SERVIZI PER L’INFANZIA E L’EDUCAZIONE 10 Educativa Scolastica, e le loro famiglie. Tale monitoraggio è ef»
- allerta: «tenendo conto del Piano educativo individualizzato di ciascun alunno/a. Sostegno psicopedagogico 329 9061047 scrivere sms via whatsapp lasciando nome, cognome e recapito telefonico e sarai ricontattato. Il Comune fornisce anche sostegno psi»

### Homepage | Comune di Bergamo

`https://www.comune.bergamo.it/` · html · da: seme · prof. 0 · 5016 car.
- accessibilità/disabilità: «enemerenze Le segnalazioni entro il 12 novembre 2026.Leggi di piùsu Conferimento delle Civiche Benemerenze Avviso 21-10-2026 Trasporto scolastico di alunni con disabilità: contributi alle famiglie per l'anno scolastico 2026/2027 Domande online entro il 15 novembre 2026.Leggi di piùsu Trasporto scolastico di alunni con disabilit»
- allerta: «UMS) Bergamo in chiaro Leggi di piùsu Bergamo in chiaro Bergamo2030 Leggi di piùsu Bergamo2030 PNRR Leggi di piùsu PNRR Allerte di Protezione Civile Leggi di piùsu Allerte di Protezione Civile Cerca per parola chiave Link utili Cerca un defunto Se»

### A un anno dall’alluvione del 9 settembre 2024: il bilancio del comune di Bergamo tra solidarietà, interventi e nuove opere per la sicurezza della città | Comune di Bergamo

`https://www.comune.bergamo.it/notizie/a-un-anno-dall%E2%80%99alluvione-del-9-settembre-2024%3A-il-bilancio-del-comune-di-bergamo-tra-solidariet%C3%A0-interventi-e-nuove-opere-per-la-sicurezza-della-citt%C3%A0` · html · da: seme · prof. 0 · 28901 car.
- materiali citati: «di riordino in valle di Astino Nella valle di Astino, oltre alla realizzazione delle nuove vasche di laminazione, sono previsti interventi distribuiti per migliorare la regimazione idraulica locale e garantire un migliore deflusso delle acque meteoriche verso le vasche V2 e V3. Si tratta d»
- accessibilità/disabilità: «i organi competenti. Parallelamente hanno garantito assistenza diretta alla popolazione, collaborando alle evacuazioni nelle aree più esposte, aiutando persone fragili, anziani e disabili, e distribuendo beni di prima necessità. Fondamentale è stato anche il lavoro di sicurezza e logistica, con la messa in sicurezza di strad»
- allerta: «solidarietà 9 settembre 2024" destinate al recupero del campo sportivo di Valtesse. Condividi Twitter Facebook Linkedin Whatsapp Indice della pagina Descrizione A cura di Persone Altro Descrizione Comunicato stampa Bergamo, 8 settembre 2025 - A un» ‖ «caso di emergenze. Le domande devono essere compilate online sul sito del Comune di Bergamo al seguente link: Modulo di iscrizione volontari Protezione Civile (previa autenticazione con SPID, CIE o CNS). INTERVENTI DI MANUTENZIONE ORDINARIA E STRAORD»

### Comune di Bergamo | Sportello Telematico - Comune di Bergamo

`https://www.comune.bergamo.it/activity` · html · da: https://www.comune.bergamo.it/activity/1313 · prof. 2 · 2976 car.
- accessibilità/disabilità: «iani Vai alla pagina Accedere al centro socio educativo (CSE) Vai alla pagina Accedere al cimitero con mezzi propri Vai alla pagina Accedere al Fondo Nazionale Non Autosufficienze (Misura B1) Vai alla pagina Accedere al Fondo Nazionale Non Autosufficienze (Misura B2) Vai alla pagina Accedere al Fondo Sociale Regionale Vai alla pagina A»

### Iscrizione al gruppo comunale volontari di protezione civile | Comune di Bergamo

`https://www.comune.bergamo.it/procedure:c_a794:volontari.protezione.civile;iscrizione` · html · da: seme · prof. 0 · 4552 car.
- allerta: «Iscrizione al gruppo comunale volontari di protezione civile | Comune di Bergamo Salta al contenuto principale Skip to footer con» ‖ «ergamo Richiesta assistenza Tutti gli argomenti Briciole di pane Home/ Servizi/ Polizia locale e sicurezza pubblica/ Iscrizione al gruppo comunale volontari di protezione civile Iscrizione al gruppo comunale volontari di protezione civile(Regolam»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Allerta meteo: criticità gialla per temporali su Bergamo | Comune di Bergamo

`https://www.comune.bergamo.it/notizie/allerta-meteo%3A-criticit%C3%A0-gialla-per-temporali-su-bergamo` · html · da: seme · prof. 0 · 2826 car.
- allerta: «Allerta meteo: criticità gialla per temporali su Bergamo | Comune di Bergamo Salta al contenuto principale Skip to footer cont» ‖ «zione Novità Servizi Vivere Bergamo Richiesta assistenza Tutti gli argomenti Briciole di pane Home/ Novità/ Notizia/ Allerta meteo: criticità gialla per temporali su Bergamo Allerta meteo: criticità gialla per temporali su Bergamo Dalle ore 6:»
- documenti linkati: [documento n. 2026.46 ore 12:49](https://storage.googleapis.com/stu-bergamo-public-prod/2026-05/Bollettino_Regione_Lombardia_2026.46.pdf) · [Bollettino_Regione_Lombardia_2026.46.pdf](https://storage.googleapis.com/stu-bergamo-public-prod/2026-05/Bollettino_Regione_Lombardia_2026.46.pdf)

### Allerta meteo: criticità gialla per rischio idrogeologico e rischio temporali su Bergamo | Comune di Bergamo

`https://www.comune.bergamo.it/notizie/allerta-meteo%3A-criticit%C3%A0-gialla-per-rischio-idrogeologico-e-rischio-temporali-su-bergamo` · html · da: seme · prof. 0 · 3295 car.
- allerta: «Allerta meteo: criticità gialla per rischio idrogeologico e rischio temporali su Bergamo | Comune di Bergamo Salta al contenut» ‖ «zione Novità Servizi Vivere Bergamo Richiesta assistenza Tutti gli argomenti Briciole di pane Home/ Novità/ Notizia/ Allerta meteo: criticità gialla per rischio idrogeologico e rischio temporali su Bergamo Allerta meteo: criticità gialla per r»
- documenti linkati: [documento n. 2026.51 ore 13:56 per rischio idro-meteo](https://storage.googleapis.com/stu-bergamo-public-prod/2026-06/2026.51.pdf) · [2026.51.pdf](https://storage.googleapis.com/stu-bergamo-public-prod/2026-06/2026.51.pdf)

### Bergamo, allerta meteo arancione dalle ore 14 del 15 luglio alla mezzanotte | Comune di Bergamo

`https://www.comune.bergamo.it/notizie/bergamo-allerta-meteo-arancione-dalle-ore-14-del-15-luglio-alla-mezzanotte` · html · da: seme · prof. 0 · 3362 car.
- allerta: «Bergamo, allerta meteo arancione dalle ore 14 del 15 luglio alla mezzanotte | Comune di Bergamo Salta al contenuto principale Skip to f» ‖ «i Vivere Bergamo Richiesta assistenza Tutti gli argomenti Briciole di pane Home/ Novità/ Comunicato stampa/ Bergamo, allerta meteo arancione dalle ore 14 del 15 luglio alla mezzanotte Bergamo, allerta meteo arancione dalle ore 14 del 15 luglio»
- documenti linkati: [allerta n. 2026.71 del 15/07/2026, ore 13:12](https://storage.googleapis.com/stu-bergamo-public-prod/2026-07/15%20luglio%2026_Allerta%20RL.pdf) · [documento di allerta n° 2026.71 del 15/07/2026 ore 13:12](https://storage.googleapis.com/stu-bergamo-public-prod/2026-07/15%20luglio%2026_Allerta%20RL.pdf) · [15 luglio 26_Allerta RL.pdf](https://storage.googleapis.com/stu-bergamo-public-prod/2026-07/15 luglio 26_Allerta RL.pdf)

### Incendi boschivi: stato di alto rischio in tutta la Lombardia | Comune di Bergamo

`https://www.comune.bergamo.it/notizie/incendi-boschivi-stato-di-alto-rischio-in-tutta-la-lombardia` · html · da: seme · prof. 0 · 6482 car.
- allerta: «i: stato di alto rischio in tutta la Lombardia Divieti e comportamenti da adottare. Condividi Twitter Facebook Linkedin Whatsapp Indice della pagina Descrizione A cura di Allegati Descrizione Notizia Bergamo, 14 agosto 2026 - Dal 10 agosto 2026, Re» ‖ «ice arancione per rischio incendi boschivi, con passaggio al codice giallo fino al prossimo aggiornamento. In allegato: Allerta di Protezione Civile n° 2026.88 del 19/08/2026 ore 13:46 Rischio Idro-meteo. A cura di Direzione polizia locale e prote»
- documenti linkati: [Allerta di Protezione Civile n° 2026.88 del 19/08/2026 ore 13:46 Rischio Idro-meteo](https://storage.googleapis.com/stu-bergamo-public-prod/2026-08/2026.88.pdf) · [2026.88.pdf](https://storage.googleapis.com/stu-bergamo-public-prod/2026-08/2026.88.pdf)

### Allerta meteo, giovedì 20 agosto chiusi i parchi cittadini | Comune di Bergamo

`https://www.comune.bergamo.it/notizie/allerta-meteo-20-agosto-chiusi-parchi` · html · da: seme · prof. 0 · 3350 car.
- allerta: «Allerta meteo, giovedì 20 agosto chiusi i parchi cittadini | Comune di Bergamo Salta al contenuto principale Skip to footer co» ‖ «tà Servizi Vivere Bergamo Richiesta assistenza Tutti gli argomenti Briciole di pane Home/ Novità/ Comunicato stampa/ Allerta meteo, giovedì 20 agosto chiusi i parchi cittadini Allerta meteo, giovedì 20 agosto chiusi i parchi cittadini Disposta»
- documenti linkati: [Allerta di Protezione Civile n. 2026.87](https://storage.googleapis.com/stu-bergamo-public-prod/2026-08/Allerta_Protezione_Civile_n_2026.87.pdf) · [Allerta di Protezione Civile n° 2026.87 del 19/08/2026 ore 13:39 Rischio Idro-meteo](https://storage.googleapis.com/stu-bergamo-public-prod/2026-08/Allerta_Protezione_Civile_n_2026.87.pdf) · [Allerta_Protezione_Civile_n_2026.87.pdf](https://storage.googleapis.com/stu-bergamo-public-prod/2026-08/Allerta_Protezione_Civile_n_2026.87.pdf)

### Allerta meteo, mercoledì 9 settembre chiusi i parchi cittadini fino a cessata emergenza | Comune di Bergamo

`https://www.comune.bergamo.it/notizie/allerta-meteo-mercoled%C3%AC-9-settembre-chiusi-i-parchi-cittadini-fino-a-cessata-emergenza` · html · da: seme · prof. 0 · 3599 car.
- allerta: «Allerta meteo, mercoledì 9 settembre chiusi i parchi cittadini fino a cessata emergenza | Comune di Bergamo Salta al contenuto» ‖ «tà Servizi Vivere Bergamo Richiesta assistenza Tutti gli argomenti Briciole di pane Home/ Novità/ Comunicato stampa/ Allerta meteo, mercoledì 9 settembre chiusi i parchi cittadini fino a cessata emergenza Allerta meteo, mercoledì 9 settembre c»
- documenti linkati: [Allerta di Protezione Civile n. 2026.95](https://storage.googleapis.com/stu-bergamo-public-prod/2026-09/2026.95.pdf) · [Allerta di Protezione Civile n. 2026.94](https://storage.googleapis.com/stu-bergamo-public-prod/2026-09/2026.94.pdf) · [2026.94.pdf](https://storage.googleapis.com/stu-bergamo-public-prod/2026-09/2026.94.pdf) · [2026.95.pdf](https://storage.googleapis.com/stu-bergamo-public-prod/2026-09/2026.95.pdf)

### Denunciare opere in zona sismica o chiedere l'autorizzazione per opere in zona sismica | Comune di Bergamo

`https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica` · html · da: seme · prof. 0 · 24491 car.
- allerta: «unciare opere in zona sismica o chiedere l'autorizzazione per opere in zona sismica Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina Descrizione Servizi Attività correlate Domande frequenti Descrizione L'int»
- documenti linkati: [Consulta la mappa della Regione Lombardia](https://nginx.stu3-master-lombardia.prod.globogis.srl/sites/default/files/2019-02/Mappa_sismica_Lombardia.pdf)

### Chiedere il contributo per fondo di solidarietà alluvione 9 settembre 2024 | Comune di Bergamo

`https://www.comune.bergamo.it/action%3Ac_a794%3Achiedere.contributo.fondo.solidarieta.alluvione` · html · da: seme · prof. 0 · 8664 car.
- allerta: «re 2024 Chiedere il contributo per fondo di solidarietà alluvione 9 settembre 2024 Condividi Twitter Facebook Linkedin Whatsapp Indice della pagina Descrizione Requisiti Descrizione Nella notte del 9 settembre 2024, il territorio del Comune di Ber»
- documenti linkati: [Leggi le FAQ (Frequently Asked Questions)](https://www.fondazionebergamo.it/wp-content/uploads/2024/11/faq-per-sito_bando_alluvione.pdf)

### Costruzioni in zona sismica: autorizzazione per l'inizio dei lavori in zona sismica | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3Ar_lombar%3Alavori.zona.sismica%3Bautorizzazione.inizio.lavori` · html · da: seme · prof. 0 · 6431 car.
- allerta: «nto di autorizzazione per l'inizio dei lavori in zona sismica Accedi al servizio Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina A chi è rivolto Approfondimenti Come fare Costi Cosa serve Cosa si ottiene»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Costruzioni in zona sismica: deposito del progetto per l'inizio dei lavori in zona sismica | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3Ar_lombar%3Alavori.zona.sismica%3Bdeposito.progetto` · html · da: seme · prof. 0 · 6490 car.
- allerta: «deposito del progetto per l'inizio dei lavori in zona sismica Accedi al servizio Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina A chi è rivolto Approfondimenti Come fare Costi Cosa serve Cosa si ottiene»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Costruzioni in zona sismica: dichiarazione di fine lavori | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3Ar_lombar%3Alavori.zona.sismica%3Bfine.lavori` · html · da: seme · prof. 0 · 4245 car.
- allerta: «Servizio attivo Procedimento di dichiarazione di fine lavori Accedi al servizio Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina A chi è rivolto Approfondimenti Come fare Costi Cosa serve Cosa si ottiene»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Trasmissione di integrazioni documentali per istanze edilizie per costruzioni in zona sismica | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3Ar_lombar%3Aprocedimenti.amministrativi%3Bintegrazioni.edilizia.sismica` · html · da: seme · prof. 0 · 4457 car.
- allerta: «umentali per istanze edilizie per costruzioni in zona sismica Accedi al servizio Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina A chi è rivolto Approfondimenti Come fare Costi Cosa serve Cosa si ottiene»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Volturazione dell'autorizzazione sismica | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3As_italia%3Aedilizia.privata%3Bautorizzazione.sismica%3Bvolturazione%3Bdomanda` · html · da: seme · prof. 0 · 3806 car.
- allerta: «380) Servizio attivo Procedimento per la volturazione dell'autorizzazione sismica Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina A chi è rivolto Approfondimenti Come fare Costi Cosa serve Cosa si ottiene»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Cambio di intestazione del deposito/denuncia per opere in zone sismiche | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3As_italia%3Aedilizia.privata%3Bcambio.intestazione%3Bdeposito.sismico%3Bcomunicazione` · html · da: seme · prof. 0 · 4134 car.
- allerta: «nto per il cambio di intestazione del deposito/denuncia per opere in zone sismiche Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina A chi è rivolto Approfondimenti Come fare Costi Cosa serve Cosa si ottiene»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Piano di Protezione Civile | Comune di Bergamo

`https://www.comune.bergamo.it/node/765880` · html · da: https://www.comune.bergamo.it/argomento-di-ricerca/protezione-civile · prof. 1 · 2733 car.
- allerta: «le strategie operative per la gestione delle emergenze di origine naturale e antro Condividi Twitter Facebook Linkedin Whatsapp Indice della pagina Descrizione Documento Ufficio responsabile Formati disponibili Licenza di distribuzione Info Descri»
- documenti linkati: [PPC2025_RELAZIONE.pdf](https://storage.googleapis.com/stu-bergamo-public-prod/2025-09/PPC2025_RELAZIONE.pdf)

### Iscrizione al gruppo comunale volontari di protezione civile | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3Ac_a794%3Avolontari.protezione.civile%3Biscrizione?source=37537` · html · da: https://www.comune.bergamo.it/action:c_a794:volontari.protezione.civile · prof. 1 · 4552 car.
- allerta: «Iscrizione al gruppo comunale volontari di protezione civile | Comune di Bergamo Salta al contenuto principale Skip to footer con» ‖ «ergamo Richiesta assistenza Tutti gli argomenti Briciole di pane Home/ Servizi/ Polizia locale e sicurezza pubblica/ Iscrizione al gruppo comunale volontari di protezione civile Iscrizione al gruppo comunale volontari di protezione civile(Regolam»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Iscrizione al gruppo comunale volontari di protezione civile | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3Ac_a794%3Avolontari.protezione.civile%3Biscrizione?utm_source=chatgpt.com` · html · da: https://www.comune.bergamo.it/notizie/a-un-anno-dall%E2%80%99alluvione-del-9-settembre-202 · prof. 1 · 4552 car.
- allerta: «Iscrizione al gruppo comunale volontari di protezione civile | Comune di Bergamo Salta al contenuto principale Skip to footer con» ‖ «ergamo Richiesta assistenza Tutti gli argomenti Briciole di pane Home/ Servizi/ Polizia locale e sicurezza pubblica/ Iscrizione al gruppo comunale volontari di protezione civile Iscrizione al gruppo comunale volontari di protezione civile(Regolam»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Costruzioni in zona sismica: autorizzazione per l'inizio dei lavori in zona sismica | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3Ar_lombar%3Alavori.zona.sismica%3Bautorizzazione.inizio.lavori?source=22654` · html · da: https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica%3Bautorizzazione.ini · prof. 1 · 6431 car.
- allerta: «nto di autorizzazione per l'inizio dei lavori in zona sismica Accedi al servizio Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina A chi è rivolto Approfondimenti Come fare Costi Cosa serve Cosa si ottiene»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Costruzioni in zona sismica: deposito del progetto per l'inizio dei lavori in zona sismica | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3Ar_lombar%3Alavori.zona.sismica%3Bdeposito.progetto?source=22656` · html · da: https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica%3Bdeposito.progetto · prof. 1 · 6490 car.
- allerta: «deposito del progetto per l'inizio dei lavori in zona sismica Accedi al servizio Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina A chi è rivolto Approfondimenti Come fare Costi Cosa serve Cosa si ottiene»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Costruzioni in zona sismica: dichiarazione di fine lavori | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3Ar_lombar%3Alavori.zona.sismica%3Bfine.lavori?source=22659` · html · da: https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica%3Bfine.lavori · prof. 1 · 4245 car.
- allerta: «Servizio attivo Procedimento di dichiarazione di fine lavori Accedi al servizio Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina A chi è rivolto Approfondimenti Come fare Costi Cosa serve Cosa si ottiene»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Costruzioni in zona sismica: autorizzazione per l'inizio dei lavori in zona sismica | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3Ar_lombar%3Alavori.zona.sismica%3Bautorizzazione.inizio.lavori?source=22661` · html · da: https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica · prof. 1 · 6431 car.
- allerta: «nto di autorizzazione per l'inizio dei lavori in zona sismica Accedi al servizio Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina A chi è rivolto Approfondimenti Come fare Costi Cosa serve Cosa si ottiene»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Costruzioni in zona sismica: deposito del progetto per l'inizio dei lavori in zona sismica | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3Ar_lombar%3Alavori.zona.sismica%3Bdeposito.progetto?source=22661` · html · da: https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica · prof. 1 · 6490 car.
- allerta: «deposito del progetto per l'inizio dei lavori in zona sismica Accedi al servizio Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina A chi è rivolto Approfondimenti Come fare Costi Cosa serve Cosa si ottiene»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Costruzioni in zona sismica: dichiarazione di fine lavori | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3Ar_lombar%3Alavori.zona.sismica%3Bfine.lavori?source=22661` · html · da: https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica · prof. 1 · 4245 car.
- allerta: «Servizio attivo Procedimento di dichiarazione di fine lavori Accedi al servizio Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina A chi è rivolto Approfondimenti Come fare Costi Cosa serve Cosa si ottiene»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Trasmissione di integrazioni documentali per istanze edilizie per costruzioni in zona sismica | Comune di Bergamo

`https://www.comune.bergamo.it/procedure%3Ar_lombar%3Aprocedimenti.amministrativi%3Bintegrazioni.edilizia.sismica?source=24621` · html · da: https://www.comune.bergamo.it/action%3Ar_lombar%3Aprocedimenti.amministrativi%3Bintegrazio · prof. 1 · 4457 car.
- allerta: «umentali per istanze edilizie per costruzioni in zona sismica Accedi al servizio Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina A chi è rivolto Approfondimenti Come fare Costi Cosa serve Cosa si ottiene»
- documenti linkati: [Termini e condizioni di servizio](https://nginx.stu3-master-italia.prod.globogis.srl/sites/default/files/Termini%20e%20condizioni%20di%20servizio.pdf)

### Denunciare opere in zona sismica o chiedere l'autorizzazione per opere in zona sismica | Comune di Bergamo

`https://www.comune.bergamo.it/action:r_lombar:lavori.zona.sismica` · html · da: https://www.comune.bergamo.it/procedure%3Ar_lombar%3Alavori.zona.sismica%3Bautorizzazione. · prof. 1 · 24491 car.
- allerta: «unciare opere in zona sismica o chiedere l'autorizzazione per opere in zona sismica Condividi Twitter Facebook Linkedin Whatsapp Normativa di riferimento Indice della pagina Descrizione Servizi Attività correlate Domande frequenti Descrizione L'int»
- documenti linkati: [Consulta la mappa della Regione Lombardia](https://nginx.stu3-master-lombardia.prod.globogis.srl/sites/default/files/2019-02/Mappa_sismica_Lombardia.pdf)

Pagine aperte senza segnali né documenti:

- Protezione civile | Comune di Bergamo — `https://www.comune.bergamo.it/argomento-di-ricerca/protezione-civile`
- Iscriversi al gruppo comunale volontari di protezione civile | Comune di Bergamo — `https://www.comune.bergamo.it/action:c_a794:volontari.protezione.civile`
- U.O. Protezione civile | Comune di Bergamo — `https://www.comune.bergamo.it/unita-organizzativa/u.o.-protezione-civile`
- Informativa privacy - Volontari protezione civile | Comune di Bergamo — `https://www.comune.bergamo.it/action:c_a794:privacy.protezione.civile;privacy`
- Direzione polizia locale e protezione civile | Comune di Bergamo — `https://www.comune.bergamo.it/unita-organizzativa/direzione-polizia-locale-e-protezione-civile`
- Protezione Civile e Polizia Locale attivati per fronteggiare l’emergenza maltempo | Comune — `https://www.comune.bergamo.it/notizie/maltempo`
- Lavori post-incendio alla scuola Donadoni: modificata la viabilità | Comune di Bergamo — `https://www.comune.bergamo.it/notizie/lavori-post-incendio-alla-scuola-donadoni%3A-modificata-la-viabilit%C3%A0`
- Selezione volontari per il Gruppo comunale di Protezione Civile - Comune di Bergamo | Comu — `https://www.comune.bergamo.it/notizie/selezione-volontari-per-il-gruppo-comunale-di-protezione-civile-comune-di-bergamo`
- Appello della Sindaca di Bergamo Elena Carnevali per l’emergenza energetica in Ucraina | C — `https://www.comune.bergamo.it/notizie/appello-della-sindaca-di-bergamo-elena-carnevali-per-l%E2%80%99emergenza-energetica-in-ucraina`
- Contributo economico una tantum per i danni causati dall'incendio presso l'Istituto Donado — `https://www.comune.bergamo.it/notizie/contributo-economico-una-tantum-per-i-danni-causati-dallincendio-presso-listituto-donadoni-di-via-tasso`
- Lavori di rimozione delle alberature a rischio di cedimento in via Pascolo del Rizzolo: mo — `https://www.comune.bergamo.it/notizie/lavori-di-rimozione-delle-alberature-a-rischio-di-cedimento-in-via-pascolo-del-rizzolo%3A-modificata-la-viabilit%C3%A0`
- Bergamo, Protezione Civile: accolti 10 nuovi volontari | Comune di Bergamo — `https://www.comune.bergamo.it/notizie/bergamo-protezione-civile%3A-accolti-10-nuovi-volontari`
- Scuola Savoia, approvato dalla Giunta in linea tecnica il progetto di miglioramento sismic — `https://www.comune.bergamo.it/notizie/scuola-savoia-approvato-dalla-giunta-in-linea-tecnica-il-progetto-di-miglioramento-sismico-ed-efficientamento-energetico`
- E-Distribuzione: intervento urgente sulla rete elettrica a Bergamo per fronteggiare l'onda — `https://www.comune.bergamo.it/notizie/e-distribuzione%3A-intervento-urgente-sulla-rete-elettrica-a-bergamo-per-fronteggiare-londata-di-calore`
- Costruzioni in zona sismica: autorizzazione per l'inizio dei lavori in zona sismica | Comu — `https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica%3Bautorizzazione.inizio.lavori`
- Costruzioni in zona sismica: comunicare il deposito della documentazione sismica | Comune  — `https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica%3Bdeposito.progetto`
- Costruzioni in zona sismica: comunicazione di fine lavori | Comune di Bergamo — `https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica%3Bfine.lavori`
- Costruzioni in zona sismica: deposito del certificato di collaudo | Comune di Bergamo — `https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica%3Bdeposito.certificato.collaudo`
- Trasmettere comunicazioni alla Pubblica Amministrazione: integrazioni documentali per ista — `https://www.comune.bergamo.it/action%3Ar_lombar%3Aprocedimenti.amministrativi%3Bintegrazioni.edilizia.sismica`
- Costruzioni in zona sismica: deposito dichiarazione regolare esecuzione | Comune di Bergam — `https://www.comune.bergamo.it/action%3Ar_lombar%3Alavori.zona.sismica%3Bdeposito.dichiarazione.regolare.esecuzione`
- Chiedere la volturazione dell'autorizzazione sismica | Comune di Bergamo — `https://www.comune.bergamo.it/action%3As_italia%3Aedilizia.privata%3Bautorizzazione.sismica%3Bvolturazione%3Bdomanda`
- Comunicare o chiedere il cambio di intestazione (volturazione) delle pratiche per opere in — `https://www.comune.bergamo.it/action%3As_italia%3Aedilizia.privata%3Bcambio.intestazione%3Bdeposito.sismico%3Bcomunicazione`
- Come faccio a trasmettere la documentazione per costruzioni in zona sismica tramite il por — `https://www.comune.bergamo.it/faq%3Ar_lombar%3Acome.faccio.trasmettere.documentazione.costruzioni.zona.sismica.tramite.portale`
- Ditta esterna - Impianti antincendio | Comune di Bergamo — `https://www.comune.bergamo.it/unita-organizzativa/ditta-esterna-impianti-antincendio`
- Assessorato sicurezza, protezione civile, innovazione e semplificazione, servizi demografi — `https://www.comune.bergamo.it/unita-organizzativa/assessorato-sicurezza-protezione-civile-innovazione-e-semplificazione-servizi-demografici-ed-elettorale-servizi-cimiteriali`
- Protezione civile e volontariato | Comune di Bergamo — `https://www.comune.bergamo.it/activity/1313`
- Informativa privacy - Volontari protezione civile | Comune di Bergamo — `https://www.comune.bergamo.it/action%3Ac_a794%3Aprivacy.protezione.civile%3Bprivacy`
- Istanze edilizia sismica e cementi armati | Comune di Bergamo — `https://www.comune.bergamo.it/activity/12544`
- Come faccio a trasmettere la documentazione per costruzioni in zona sismica tramite il por — `https://www.comune.bergamo.it/faq:r_lombar:come.faccio.trasmettere.documentazione.costruzioni.zona.sismica.tramite.portale`
- Modulistica regionale per costruzioni in zona sismica | Comune di Bergamo — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bmodulistica.regionale`
- File XML generato dalla compilazione del modulo di istanza per costruzioni in zona sismica — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bmodulisticaxml`
- Dichiarazione del progettista (coordinatore) delle strutture (Modulo 4) | Comune di Bergam — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Brispetto.normativa.antisismica%3Bdichiarazione.sostitutiva`
- Asseverazione di congruità e conformità del progetto architettonico (Modulo 7) | Comune di — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bcongruita.conformita.progetto.architettonico%3Bdichiarazione.sostitutiva`
- Dichiarazione del progettista per interventi di sopraelevazione (Modulo 8) | Comune di Ber — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Binterventi.sopraelevazione%3Battestazione`
- Dichiarazione/asseverazione del geologo (Modulo 9) | Comune di Bergamo — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bcongruita.contenuti.relazione.geologica%3Bdichiarazione`
- Dichiarazione/asseverazione dell'estensore della relazione geotecnica (Modulo 10) | Comune — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bcongruita.relazione.geologica%3Bdichiarazione.sostitutiva`
- Dichiarazione del progettista strutturale relativa agli aspetti geotecnici dell'intervento — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Binterventi.opere.sistemi.geotecnici%3Bdichiarazione.sostitutiva`
- Relazione illustrativa e scheda sintetica dell'intervento (Modulo 12) | Comune di Bergamo — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Brelazione.tecnica`
- Copia del certificato previsto dalla Legge 05/11/1971, n. 1086, art. 9 per strutture prefa — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bstrutture.prefabbricate%3Bcertificato`
- Elaborati grafici e particolari costruttivi delle strutture | Comune di Bergamo — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Belaborati.grafici.particolari.costruttivi.strutture%3Belaborato.grafico`
- Fascicolo dei calcoli delle strutture portanti | Comune di Bergamo — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bfascicolo.calcoli.strutture.portanti%3Bdocumentazione`
- Piano di manutenzione | Comune di Bergamo — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bpiano.manutenzione%3Brelazione.tecnica`
- Progetto architettonico | Comune di Bergamo — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bprogetto.architettonico%3Bprogetto`
- Relazione di calcolo delle strutture | Comune di Bergamo — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bcalcolo.strutture%3Brelazione.tecnica`
- Relazione geologica R1 | Comune di Bergamo — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Brelazione.geologica.r1%3Brelazione.tecnica`
- Relazione geologica R3 | Comune di Bergamo — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Brelazione.geologica.r3%3Brelazione.tecnica`
- Relazione geotecnica R2 | Comune di Bergamo — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Brelazione.geotecnica.r2%3Brelazione.tecnica`
- Relazione sui materiali impiegati | Comune di Bergamo — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bmateriali.impiegati%3Brelazione.tecnica`
- Relazione sulle opere di fondazione | Comune di Bergamo — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bopere.fondazione%3Brelazione.tecnica`
- Validazione del progetto e provvedimento di approvazione del progetto definitivo e/o esecu — `https://www.comune.bergamo.it/document%3Ar_lombar%3Aopere.strutturali%3Bopere.zona.sismica%3Bvalidazione.progetto.provvedimento.approvazione.progetto.definitivo.esecutivo%3Bdocumentazione`
- Comunicare o chiedere il cambio di intestazione (volturazione) delle pratiche per opere in — `https://www.comune.bergamo.it/action:s_italia:edilizia.privata;cambio.intestazione;deposito.sismico;comunicazione`
- Sistema Documentale | Comune di Bergamo — `https://www.comune.bergamo.it/uri-res/N2Ls?urn%3Anir%3Acomune_bergamo%3Aprotocollo%3A2025-08-07%3B0355456=`
- Iscriversi al gruppo comunale volontari di protezione civile | Comune di Bergamo — `https://www.comune.bergamo.it/action%3Ac_a794%3Avolontari.protezione.civile`

## C7 — risultati fuori dal sito su comune ed emergenza (56, 3 con segnali di accessibilità)

- [q9] Grande affluenza dei presenti al seminario App 112 Where Are U e LombardiaLIS a Bergamo - Emergenza Sordi APS — `https://www.emergenzasordi.org/it/news/133653/grande-affluenza-dei-presenti-al-seminario-app-112-where-are-u-e-lombardialis-a-bergamo` · aperto: ok
  «Emergenza Sordi APS · Seguici ... a Bergamo, con grande affluenza dei partecipanti, organizzato dall’Unione Sportiva Sordi Bergamo A.S.D., in stretta collaborazione con Emergenza Sordi APS, AREU Lombardia ed ATS Città ...»
  → «Grande affluenza dei presenti al seminario App 112 Where Are U e LombardiaLIS a Bergamo - Emergenza Sordi APS Salta al contenuto principale Regione Lazio Emergenza Sordi APS Seguici su Cerca Emergenza Sordi APS Home Chi siamo Progetti Come sostenerci Tra»
  → «tezione Civile , Salute , Sociale Si è concluso sabato sera il seminario a Bergamo, con grande affluenza dei partecipanti, organizzato dall’Unione Sportiva Sordi Bergamo A.S.D., in stretta collaborazione con Emergenza Sordi APS, AREU Lombardia ed ATS Città Metropolitana di Milano sull'App “112 Where Are U” dell’AREU Lom»
  → «UE 112. È stato illustrato in maniera dettagliata il Servizio LombardiaLIS (www.lombardialis.it), un servizio innovativo e gratuito di video-interpretariato in lingua dei segni italiana (LIS) accessibile da qualunque smartphone, tablet e computer che consente di avere a disposizione interpreti professionisti collegati in video-chiamat»
- [q9] Consegnati due importanti premi Municipium-Emergenza Sordi - Emergenza Sordi APS — `https://www.emergenzasordi.org/it/news/consegnati-due-importanti-premi-municipium-emergenza-sordi` · aperto: ok
  «Premio Speciale Progetto “Emergenza Sordi” provincia di Bergamo al Comune di Dalmine · Abbiamo distribuito gratuitamente, in collaborazione con la Dienpi, le mascherine trasparenti alle istituzioni presenti all&#x27;Assemblea ANCI per sensibilizzare l&#x27;imp»
  → «Consegnati due importanti premi Municipium-Emergenza Sordi - Emergenza Sordi APS Salta al contenuto principale Regione Lazio Emergenza Sordi APS Seguici su Cerca Emergenza Sordi APS Home Chi siamo Progetti Co»
  → «Privacy Sistema Qualità Collaborazioni Richiesta di Patrocinio Contatti Seguici su Home > Notizie> Consegnati due importanti premi Municipium-Emergenza Sordi Consegnati due importanti premi Municipium-Emergenza Sordi Pubblicato il 24 novembre 2022 • Emergenza Sordi , Sociale Mercoledì 23 novembre a Bergamo, du»
  → «voce del Paese”, sono stati consegnati, in stretta collaborazione con il Gruppo Maggioli-Municipium, due importanti premi: Premio Speciale Progetto “Emergenza Sordi” al Comune di Aprilia Premio Speciale Progetto “Emergenza Sordi” provincia di Bergamo al Comune di Dalmine Abbiamo distribuito gratuitamente, in collaborazione»
- [q11] Bergamo, nascono 14 Unità territoriali per l’emergenza sociale Covid-19 - Bergamo News — `https://www.bergamonews.it/2020/03/21/bergamo-nascono-14-unita-territoriali-per-lemergenza-sociale-covid-19/361668/` · aperto: ok
  «I quattordici Ambiti distrettuali e i loro Uffici di Piano, che da vent’anni gestiscono i servizi sociali in forma associata in provincia di Bergamo, grazie alla loro competenza e alla loro conoscenza del territorio, daranno vita ad altrettante Unità Territori»
  → «ci e la Fondazione della Comunità Bergamasca hanno messo a punto un piano d’azione per rispondere in modo adeguato ai bisogni delle persone, soprattutto le più fragili Il passaggio dei malati Covid-19 in dimissione dagli ospedali e il loro ritorno sul territorio rischiano, nelle prossime settimane, di mettere sotto stress il»
  → «onoscenza del territorio, daranno vita ad altrettante Unità Territoriali per l’Emergenza Sociale–Covid-19, per svolgere attività di informazione, sostegno alle fragilità e gestione logistica. “Il progetto, finanziato con risorse pubbliche e private, avrà come catalizzatore finanziario la Fondazione della Comunità Bergamasca»
  → «Bergamo, delle 14 Unità di Emergenza Sociale ”. Cosa farà in concreto ogni unità territoriale? Interverrà su tre livelli di azione: informazione, sostegno alla fragilità, logistica. L’informazione al cittadino verrà assicurata attraverso l’attivazione di un call center o la messa in rete dei contatti dei singoli Comuni per u»

Senza segnali di accessibilità:

- [q1] Protezione civile — `https://www.provincia.bergamo.it/cnvpbgrm/zf/index.php/servizi-aggiuntivi/index/index/idtesto/220`
- [q1] Albo del volontariato di Protezione civile — `https://www.provincia.bergamo.it/cnvpbgrm/zf/index.php/servizi-aggiuntivi/index/index/idtesto/222`
- [q1] Comune di Curno Provincia di Bergamo 1 Piano Comunale di Protezione Civile — `https://www.comune.curno.bg.it/sites/default/files/2023-11/piano_comunale_di_protezione_civile.pdf`
- [q1] Homepage - CCV Bergamo — `https://www.ccv-bg.it/`
- [q1] Protezione Civile | Prefettura - Ufficio Territoriale del Governo di Bergamo — `https://prefettura.interno.gov.it/it/prefetture/bergamo/protezione-civile`
- [q1] Protezione civile - pagine interne — `https://www.provincia.bergamo.it/cnvpbgrm/zf/index.php/servizi-aggiuntivi/index/index/idtesto/252`
- [q1] Home Page - PROTEZIONE VOLONTARIA CIVILE BERGAMO — `http://www.pvcbergamo.it/`
- [q1] Homepage - Protezione Civile Bergamo Ovest — `https://protezionecivilebergamoovest.it/`
- [q1] Provincia di Bergamo - Vivi la Provincia — `https://www.provincia.bergamo.it/cnvpbgrm/zf/index.php/servizi-aggiuntivi/index/index/idtesto/234`
- [q1] Volontari Protezione Civile della Provincia di Bergamo — `https://www.facebook.com/volontariprotezionecivilebergamo`
- [q1] CCV Bergamo | Albano Sant'Alessandro — `https://www.facebook.com/ccvbergamo/?locale=it_IT`
- [q1] PROTEZIONE CIVILE A.N.A. - Sezione A.N.A. di Bergamo — `https://www.anabergamo.it/protezione-civile-ana/`
- [q1] Protezione civile ed emergenze a Bergamo | italianonprofit.it — `https://italianonprofit.it/enti/citta/bergamo/servizi/protezione-civile-ed-emergenze/`
- [q1] Protezione Civile Bergamo Sud | Pagazzano — `https://www.facebook.com/BergamoSud/?locale=it_IT`
- [q2] Emergenze Protezione Civile | Prefettura - Ufficio Territoriale del Governo di Bergamo — `https://prefettura.interno.gov.it/it/prefetture/bergamo/emergenze-protezione-civile`
- [q2] Diventare Volontario - PROTEZIONE VOLONTARIA CIVILE BERGAMO — `https://www.pvcbergamo.it/diventare-volontario.html`
- [q2] Bergamo, calamità ed emergenze: tempi, scenari e gli 87 volontari nel nuovo piano di Protezione civi — `https://bergamo.corriere.it/notizie/cronaca/25_luglio_10/bergamo-calamita-ed-emergenze-tempi-scenari-e-gli-87-volontari-nel-nuovo-piano-di-protezione-civile-674fa3ac-0544-43ba-9bd3-22b4fedb5xlk.shtml`
- [q2] Allerta Meteo Bergamo (BG) Oggi e Domani — `https://allertameteo.app/lombardia/bergamo/bergamo`
- [q2] La Protezione civile: cosa fare in un’allerta meteo — `https://www.ecodibergamo.it/stories/premium/LEcodiBergamoIncontra/la-protezione-civile-pioggia-forte-mai-scendere-garage-salvare-lauto-o_2673156_11/`
- [q2] Provincia di Bergamo - Vivi la Provincia — `https://www.provincia.bergamo.it/cnvpbgrm/zf/index.php/servizi-aggiuntivi/index/index/idtesto/233`
- [q2] Bergamo e l’emergenza maltempo, i cittadini possono segnalare i disagi - Ecco come fare — `https://www.ecodibergamo.it/stories/premium/bergamo-citta/bergamo-lemergenza-maltempo-cittadini-possono-segnalare-disagi-ecco-o_3166733_11/`
- [q2] FARE SISTEMA, BUONA PRASSI GESTIONE EMERGENZE DI PROTEZIONE CIVILE | Prefettura - Ufficio Territoria — `https://prefettura.interno.gov.it/it/prefetture/bergamo/notizie/fare-sistema-buona-prassi-gestione-emergenze-protezione-civile`
- [q2] Fare sistema – la buona prassi della gestione delle emergenze di protezi | Prefettura - Ufficio Terr — `https://prefettura.interno.gov.it/it/prefetture/bergamo/notizie/fare-sistema-buona-prassi-gestione-emergenze-protezi`
- [q2] Bergamo, il Comune cerca nuovi volontari della Protezione civile — `https://www.ecodibergamo.it/stories/premium/volontariato/bergamo-comune-cerca-nuovi-volontari-della-protezione-civile-o_3293543_11/`
- [q3] Alpini, Bergamo, lungo il Sentierone la cittadella della protezione civile e della sanità alpine — `https://www.ecodibergamo.it/videos/bergamo-tv/tg/alpini-bergamo-lungo-il-sentierone-la-cittadella-della-protezione-civile-e-del-o_1331047_44/`
- [q3] video TG BergamoTV L'Eco di Bergamo - Notizie di Bergamo e provincia — `https://www.ecodibergamo.it/videos/premium/bergamo-tv/tg/esercitazioni-protezione-civile-provincia-o_1241976_44/`
- [q3] BergamoTV - BERGAMO TG - sabato 9 novembre 2024 — `https://bergamotv.ecodibergamo.it/tv/video/bergamo-tg-09-11-2024-161183-1171/?service_slug=esercitazioni-protezione-civile-provincia-o_1241976_44`
- [q3] video TG BergamoTVL'Eco di Bergamo - Notizie di Bergamo e provincia — `https://www.ecodibergamo.it/videos/bergamo-tv/tg/bolgare-maxi-esercitazione-della-protezione-civile-o_1304756_44/`
- [q3] BergamoTV - BERGAMO TG ORE12 - sabato 5 ottobre 2024 — `https://bergamotv.ecodibergamo.it/tv/video/bergamo-tg-05-10-2024-52542-1171/?service_slug=a-bagnatica-120-protezione-civile-o_1181049_44`
- [q3] BergamoTV - BERGAMO TG - sabato 19 ottobre 2024 — `https://bergamotv.ecodibergamo.it/tv/video/bergamo-tg-19-10-2024-149511-1171/?service_slug=trescore-balneario-lesercitazione-della-protezione-civile-o_1239291_44`
- [q3] PROTEZIONE CIVILE BERGAMO OVEST - YouTube — `https://www.youtube.com/watch?v=gSySwZO_2yU`
- [q3] video CronacaL'Eco di Bergamo - Notizie di Bergamo e provincia — `https://www.ecodibergamo.it/videos/premium/cronaca/leco-bergamo-incontra-massimo-cocchi-o_1244931_44/`
- [q3] “Fare sistema - la buona prassi della gestione delle emergenze di protezione civile”, giornata di fo — `https://www.interno.gov.it/it/notizie/fare-sistema-buona-prassi-gestione-emergenze-protezione-civile-giornata-formazione-bergamo`
- [q3] Protezione Civile Bergamo Ovest | Facebook — `https://www.facebook.com/ProtezioneCivileBergamoOvest`
- [q5] Organizzazioni iscritte all'Albo di protezione civile: elenco — `https://www.provincia.bergamo.it/cnvpbgrm/zf/index.php/servizi-aggiuntivi/index/index/idtesto/255`
- [q5] Provincia di Bergamo - Vivi la Provincia — `https://www.provincia.bergamo.it/cnvpbgrm/zf/index.php/servizi-aggiuntivi/index/index/idtesto/225`
- [q5] GRUPPO INTERCOMUNALE DI PROTEZIONE CIVILE BERGAMO SUD | ASSOCIAZIONI BERGAMO — `https://www.associazioni.bergamo.it/gruppo-intercomunale-di-protezione-civile-bergamo-sud/`
- [q5] Unione Comunale dei Colli : Protezione Civile — `https://www.unionedeicolli.it/servizi-dell-unione/protezione-civile/`
- [q5] Vivi la Provincia Online — `https://provincia.bergamo.it/ProvBgSettori/provBgSettoriHomePageProcess.jsp?folderID=151407&myAction=&page=`
- [q6] Protezione Civile della zona di Bergamo — `https://www.paginebianche.it/lombardia/bergamo/protezione-civile.html`
- [q6] Protezione civile: a Bergamo, con la pandemia, 300 volontari in più e 5 nuovi gruppi comunali - Berg — `https://www.bergamonews.it/2022/03/06/protezione-civile-a-bergamo-con-la-pandemia-300-volontari-in-piu-e-5-nuovi-gruppi-comunali/497929/`
- [q6] A Bergamo dieci nuovi volontari della Protezione civile — `https://www.ecodibergamo.it/stories/premium/bergamo-citta/a-bergamo-dieci-nuovi-volontari-della-protezione-civile-o_3809333_11/`
- [q7] Nuovi canali di comunicazione per attivare con tempestività il CCS | Prefettura - Ufficio Territoria — `https://prefettura.interno.gov.it/it/prefetture/bergamo/notizie/nuovi-canali-comunicazione-attivare-tempestivita-ccs`
- [q11] Piano di emergenza provinciale — `https://www.provincia.bergamo.it/cnvpbgrm/zf/index.php/servizi-aggiuntivi/index/index/idtesto/276`
- [q11] IL PIANO DI EMERGENZA COMUNALE - Convegno - OAB - Ordine architetti Bergamo — `https://architettibergamo.it/il-piano-di-emergenza-comunale/`
- [q11] PROVINCIA DI BERGAMO Settore Viabilità e Protezione Civile — `https://www.provincia.bergamo.it/cnvpbgrm/images/Protezione_Civile/Piani_Emergenza/Rischio%20sismico.pdf`
- [q11] Prefettura di Bergamo Piano di Emergenza Provinciale Rischio Industriale — `https://www1.prefettura.it/FILES/AllegatiPag/1159/PEE_BG_2019.pdf`
- [q11] COMUNE DI SERIATE PROVINCIA DI BERGAMO PIANO DI PROTEZIONE CIVILE — `https://comune.seriate.bg.it/file-ftp/Piano_emergenza_comunale/D_Enti_UCL.pdf`
- [q11] Vivi la Provincia Online — `https://provincia.bergamo.it/ProvBgSettori/provBgSettoriHomePageProcess.jsp?folderID=151471&myAction=&page=`
- [q11] Abili a proteggere : Coronavirus. Il Comune di Bergamo attiva il servizio Alert System — `https://www.abiliaproteggere.net/2020/04/09/comune-di-bergamo-alert-system/`
- [q11] PROVINCIA DI BERGAMO COMUNE DI TORRE DÈ ROVERI PIANO COMUNALE DI EMERGENZA — `https://www.comune.torrederoveri.bg.it/export/sites/default/.galleries/documenti/ufficio-territorio/Torre_de_Roveri_-_Relazione.pdf`
- [q12] IT-alert: il sistema nazionale di allarme pubblico - Regione Lombardia — `https://www.regione.lombardia.it/sicurezza-e-protezione-civile/pianificazione-allertamento-e-gestione-emergenze/monitoraggio-e-allertamento/it-alert-sistema-nazionale-allarme-pubblico`
- [q12] Provincia di Bergamo - Vivi la Provincia — `https://www.provincia.bergamo.it/cnvpbgrm/zf/index.php/servizi-aggiuntivi/index/index/idtesto/220?multiente=cnvpbgrm&pag=3`

## C2 — video (51)

La traccia di sottotitoli è quella caricata a parte; i sottotitoli **impressi** non sono rilevabili dall'API (protocollo v0.2 §3).

| id | da | canale | data | traccia | titolo |
|---|---|---|---|---|---|
| L4cnZfY_QWU | ricerca | BERGAMOTV | 2026-09-14 | no | Protezione Civile e Alpini: Operazioni e Volontariato a Bergamo #shorts |
| K0F7vwVIxpE | canale | Comune di Bergamo | 2026-10-18 | no | Pronto, Polizia Locale? - Puntata 5: Truffe bancarie e online |
| ppVRWJnl370 | canale | Comune di Bergamo | 2026-10-15 | no | Pronto, Polizia Locale? - Puntata 1: Riconoscere una truffa |
| XCQCXb9w_1c | canale | Comune di Bergamo | 2023-07-03 | no | Bergamo e Brescia unite in una catena umana: "50 MIGLIA" di solidarietà per sostenere i pi |
| ECZ9MhvP8Jc | canale | Comune di Bergamo | 2023-05-29 | no | Oltre 10mila persone alla Piadina Solidale di Bergamo |
| XMu9qobZK7g | canale | Comune di Bergamo | 2021-11-08 | no | #OcchioallaTruffa a casa |
| A104aqAWqTU | canale | Comune di Bergamo | 2021-10-26 | no | #OcchioallaTruffa: Le truffe telefoniche |
| Mu2TCtj6dqs | canale | Comune di Bergamo | 2021-03-26 | no | Partecipa al futuro della tua città |
| 5p-G70AlFxA | canale | Comune di Bergamo | 2021-01-29 | no | Vite Dedicate 29/01/2021 |
| GxMW4WEccSk | canale | Comune di Bergamo | 2020-12-02 | no | Storie di resilienza quotidiana |
| eaCPcMsfLtk | canale | Comune di Bergamo | 2020-07-13 | no | Programma Rinascimento: insieme alle imprese per ripartire |
| 7zNjbrFgeRc | canale | Comune di Bergamo | 2020-05-12 | no | Giorgio Gori racconta a BergamoTV il documento "Bergamo 2020, strategia di rilancio e adat |
| K5jvp9NArfo | canale | Comune di Bergamo | 2020-03-08 | no | La situazione del #coronavirus peggiora, l'appello del Sindaco Gori |
| YdGX2tjWTdY | canale | Comune di Bergamo | 2020-03-04 | no | #Coronavirus: le misure per i bambini messe in campo dal Comune di Bergamo |
| 5rYOVpIhs20 | canale | Comune di Bergamo | 2020-03-02 | no | Nuove misure per gli anziani |
| T8ozvUk2fsY | canale | Comune di Bergamo | 2020-01-24 | no | Il 2019 della Polizia Locale: più controlli nei quartieri, calano multe e reati |
| KnJFkrAlUfA | canale | Comune di Bergamo | 2020-01-21 | no | Bergamo celebra il Giorno della Memoria |
| lRIHR4E9ygQ | canale | Comune di Bergamo | 2019-11-13 | no | Iniziative per una Bergamo a misura di anziano |
| eFSWuNPjzVg | canale | Comune di Bergamo | 2018-03-02 | no | Lavori in corso al bastione di San Lorenzo |
| 01z7tCOk_NQ | canale | Comune di Bergamo | 2017-11-29 | no | Siamo fatti di versi: verso la Giornata Internazionale dei Diritti delle persone con disab |
| zw5_Nb2f1yU | canale | Comune di Bergamo | 2017-09-25 | no | Dopo di noi, il lavoro sul futuro della disabilità a Bergamo |
| bncdoZBwJAY | ricerca | Provincia di Bergamo | 2010-11-23 | no | Esercitazione Provinciale Protezione Civile (I) |
| oOhSPS4gbLk | ricerca | Provincia di Bergamo | 2016-12-10 | no | Ringraziamento della protezione civile |
| l_1FFGX-gqE | ricerca | Provincia di Bergamo | 2016-12-10 | no | Ringraziamento della protezione civile |
| tQEk1TzHvdQ | ricerca | Provincia di Bergamo | 2022-12-17 | no | Giornata di ringraziamento dei volontari di protezione civile |
| 2FTr70tmJsE | ricerca | Provincia di Bergamo | 2016-12-10 | no | Ringraziamento della protezione civile |
| Hpr00ZoSs9s | ricerca | Provincia di Bergamo | 2016-12-10 | no | Ringraziamento della protezione civile |
| rQsopgiazM8 | ricerca | Provincia di Bergamo | 2016-12-10 | no | Ringraziamento della protezione civile |
| ZlBirK6iGMQ | ricerca | Provincia di Bergamo | 2022-12-17 | no | Giornata di ringraziamento dei volontari di protezione civile |
| BHjuycrwUAE | ricerca | Redazione Bergamonews | 2021-03-02 | no | Bergamo, in via Coghetti nuova sede della Protezione Civile da 3 piani |
| x2zDT0ezgwM | ricerca | 24100 Cronaca | 2020-04-18 | no | Bergamo, 17/04/2020: Lockdown, automezzo Protezione Civile diffonde annuncio alla cittadin |
| W25FPr6u2Mk | ricerca | Alfredo Bollani | 2014-04-28 | no | PVC BERGAMO Squadra Speciale Ricerche USAR Protezione Civile |
| eoNXLnk0FdU | ricerca | Antenna 2 TV | 2024-12-30 | no | Protezione Civile: a Villa di Serio il raduno provinciale |
| Zd24oTtmsNE | ricerca | CGT | 2025-02-04 | no | Corso di formazione Macchine Compatte / Protezione Civile Provincia di Bergamo |
| gSySwZO_2yU | ricerca | Comune Ponte San Pietro | 2020-04-14 | no | PROTEZIONE CIVILE BERGAMO OVEST |
| dD4Pw1iLZak | ricerca | Darth Fener | 2020-03-20 | no | Protezione civile in via Condussi (Bergamo) per Corona virus - 20/3/2020 |
| 2VxHrdm5Fdc | ricerca | Ente Nazionale Sordi | 2020-03-26 | no | CORONAVIRUS   CONFERENZA STAMPA PROTEZIONE CIVILE ORE 12:00 DEL 24 FEBBRAIO 2020 TRADOTTA  |
| fVMIaylcs8E | ricerca | Ente Nazionale Sordi | 2020-03-25 | no | Video Emergenza Coronavirus: cambia di nuovo il modulo per l'autocertificazione |
| HcQ7naHUCEY | ricerca | FlashTV® | 2026-06-02 | no | TRAGEDIA A BERGAMO: ULTRALEGGERO CADE TRA LE CASE: MORTO ISTRUTTORE 26ENNE, FERITO L'ALLIE |
| FR99mB_0zls | ricerca | IZ2UUF | 2022-06-07 | no | Protezione Civile, TLC Colonna Mobile Lombardia: esercitazione del 29/30 aprile 2022 |
| jFTyUSogavw | ricerca | Local Team | 2021-12-18 | no | Sisma in Lombardia, vigili del fuoco ispezionano villetta a Bonate Sotto (Bergamo) |
| RdAtwZ142SQ | ricerca | Più Valli Tv | 2014-03-21 | no | Protocollo Avis Protezione Civile |
| YR0_dHH12tI | ricerca | Protezione Civile Taleggio | 2022-12-18 | no | 2022 Protezione Civile Sezione di Bergamo - Saluto agli 80enni |
| wOAE242UobA | ricerca | SP ENS BOLOGNA | 2020-06-29 | no | Sanificazione locali ENS di Bologna |
| 4Kjca2VLh8I | ricerca | Val Brembana Web | 2022-05-01 | no | Protezione civile a Taleggio: l’esercitazione provinciale degli alpini |
| 82YTylv1n7g | ricerca | Val Brembana Web | 2016-05-28 | no | Esercitazione dei Volontari Antincendio e Protezione Civile |
| KSXOlj3cYTE | ricerca | ZV Notizie Celebrità | 2020-03-30 | no | Chi è Susanna Di Pietra, l’interprete Lis scelta dalla Protezione Civile. La sua storia |
| Jbp-Qy_mbXE | ricerca | banmoon83 | 2010-09-30 | no | Firmate la petizione per i bambini sordi nelle scuole! |
| tVDIuDxEL3k | ricerca | garethtrooper | 2026-02-03 | no | Protezione Civile Bergamo |
| CaZFxy28rq0 | ricerca | leocardcom | 2010-12-01 | no | Ragazze istituto sordomuti ai lavatoi |
| g1_dUBNwg0A | ricerca | ☆ ZEFIRO ☆  | 2011-05-27 | no | Biella Lis |

Video con segnali di accessibilità nel titolo o nella descrizione:

- `Jbp-Qy_mbXE` Firmate la petizione per i bambini sordi nelle scuole! — «http://www.vlog-sordi.com Firmate la petizione per i bambini sordi nelle scuole!»
- `KSXOlj3cYTE` Chi è Susanna Di Pietra, l’interprete Lis scelta dalla Protezione Civile. La sua storia — «Chi è Susanna Di Pietra, l’interprete Lis scelta dalla Protezione Civile. La sua storia Da circa 3 settimane a questa parte ogni giorno, alle ore 18, gli italiani seguono la conferenza stampa in diretta dalla sala della Protezione Civile sugli aggiornamenti del coronavirus in Italia. A quell’ora il »
- `g1_dUBNwg0A` Biella Lis — «Biella nella lingua dei segni Italiana Lis»
- `2VxHrdm5Fdc` CORONAVIRUS   CONFERENZA STAMPA PROTEZIONE CIVILE ORE 12:00 DEL 24 FEBBRAIO 2020 TRADOTTA  — «Ente Nazionale Sordi ONLUS https://www.ens.it/coronavirus»
- `fVMIaylcs8E` Video Emergenza Coronavirus: cambia di nuovo il modulo per l'autocertificazione — «Ente Nazionale Sordi ONLUS - http://www.ens.it/»
- `XCQCXb9w_1c` Bergamo e Brescia unite in una catena umana: "50 MIGLIA" di solidarietà per sostenere i pi — «L'entusiasmo e la solidarietà hanno trionfato nel cuore della Lombardia durante il flash mob "50 Miglia" che si è tenuto il 4 giugno scorso: una catena umana di migliaia di persone, intervallate da strisce fatte a maglia, che ha unito le capitali della cultura 2023, Bergamo e Brescia, in 80 km di so»
- `GxMW4WEccSk` Storie di resilienza quotidiana — «Video racconto realizzato in occasione della Giornata internazionale delle Persone con Disabilità 2020»
- `5rYOVpIhs20` Nuove misure per gli anziani — «Il Sindaco Giorgio Gori illustra le misure predisposte in questi giorni a favore delle persone più anziane e fragili, come il numero di telefono attivo da oggi 342.0099675 (operativo dal lunedì al sabato, dalle ore 9 alle 18) con un coordinatore formato in grado di fornire informazioni, accogliere e»
- `lRIHR4E9ygQ` Iniziative per una Bergamo a misura di anziano — «Una città a misura di anziano: è quella che immaginano l’Amministrazione Gori e le rappresentanze sindacali dei pensionati di Bergamo, che oggi hanno siglato un protocollo d’intesa per avviare azioni concrete per poterla realizzare compiutamente. La città, come il nostro Paese, invecchia. Bergamo ve»
- `01z7tCOk_NQ` Siamo fatti di versi: verso la Giornata Internazionale dei Diritti delle persone con disab — «Una maglietta per sensibilizzare al tema della diversità in vista del #3dicembre, giornata internazionale dei diritti delle persone con disabilità. Ne parla l’assessore all’istruzione Loredana Poli, che, in collaborazione con Alchimia Società Cooperativa Sociale e Serena Cooperativa Sociale, ha lanc»
- `zw5_Nb2f1yU` Dopo di noi, il lavoro sul futuro della disabilità a Bergamo — «Con progetti come quello de "La città leggera" Bergamo pianifica il lavoro sulla disabilità e il "Dopo di Noi", il piano del Governo per garantire un futuro a persone disabili.»

## Altri risultati di C7 (solo titolo, 105)

- [q1] Protezione giuridica L’amministratore di sostegno www.asst-pg23.it — `https://www.asst-pg23.it/sites/default/files/img/upload/files/Opuscolo%20amministratore%20di%20sostegno%20(1).pdf`
- [q2] Cosa fare in caso di emergenza — `https://www.regione.lombardia.it/wps/portal/istituzionale/HP/DettaglioRedazionale/servizi-e-informazioni/cittadini/Sicurezza-e-protezione-civile/protezione-civile/allerte-come-fare-se/allerte-come-fare-se`
- [q2] Emergenze | Dipartimento della Protezione Civile — `https://domande-risposte.protezionecivile.gov.it/it/approfondimento/emergenze/`
- [q3] allertaLOM - Home Page — `https://www.allertalom.regione.lombardia.it/`
- [q3] allertaLOM - Home Page - Regione Lombardia — `https://www.allertalom.regione.lombardia.it/homepage`
- [q3] allertaLOM - Allerte di Protezione Civile - Regione Lombardia — `https://www.allertalom.regione.lombardia.it/allerta`
- [q3] Dipartimento della Protezione Civile — `https://www.protezionecivile.gov.it/`
- [q4] La Lingua dei Segni Italiana (LIS) — `https://bergamo.ens.it/canali-tematici/corsi-lis/325-la-lingua-dei-segni-italiana-lis`
- [q4] Il glossario della protezione civile in LIS per una prevenzione inclusiva | Dipartimento della Prote — `https://www.protezionecivile.gov.it/it/notizia/il-glossario-della-protezione-civile-lis-una-prevenzione-inclusiva/index.html`
- [q4] Corso di Lingua dei Segni Italiana (LIS) — `https://bergamo.ens.it/canali-tematici/corsi-lis/corso-di-lingua-dei-segni-italiana-lis`
- [q4] Corso di lingua dei segni italiana (LIS) | Università degli studi di Bergamo — `https://cla.unibg.it/it/apprendimento-lingue/servizi-utenti-esterni/corso-lingua-italiana-dei-segni-lis`
- [q4] “La Lingua dei Segni come materia scolastica: una sperimentazione per favorire l’inclusione" - Fonda — `https://www.fondazionebergamo.it/progetti/la-lingua-dei-segni-come-materia-scolastica-una-sperimentazione-per-favorire-linclusione/`
- [q4] A Bergamo protesta dei sordi per il riconoscimento della lingua dei segni - BergamoNews — `https://www.bergamonews.it/2014/11/12/a-bergamo-protesta-dei-sordiper-il-riconoscimentodella-lingua-dei-segni/197319/`
- [q4] Migliori Corsi di LIS Lingua Italiana dei Segni a Bergamo | Corsidia — `https://corsidia.com/corsi-lis-lingua-italiana-dei-segni-bergamo`
- [q4] Materiali in LIS - Diocesi di Bergamo — `https://diocesibg.it/curia/vicariati-e-uffici/vicariato-per-i-laici-e-la-pastorale/ufficio-per-la-pastorale-delle-persone-con-disabilita/materiali-in-lis/`
- [q4] Emergenza Coronavirus: gli aggiornamenti della Protezione civile in Lis - Redattore Sociale — `https://www.redattoresociale.it/article/notiziario/emergenza_coronavirus_gli_aggiornamenti_della_protezione_civile_in_lis`
- [q4] Emergenza Coronavirus: conferenze stampa in LIS - Abili a proteggere — `https://www.abiliaproteggere.net/2020/02/25/conferenze-stampa-lis/`
- [q4] Riconoscimento della lingua dei segni italiana e disposizioni — `https://documenti.camera.it/Leg18/Dossier/Pdf/AS0147.Pdf`
- [q4] Al Lazzaretto una «casa» per Conosci Lis, dove si impara la lingua dei segni — `https://www.ecodibergamo.it/stories/premium/bergamo-citta/al-lazzaretto-una-casa-per-conosci-lis-dove-si-impara-la-lingua-dei-segni-o_3957621_11/`
- [q4] Susanna Di Pietra, interprete lingua dei segni Protezione Civile | TusciaUp — `https://www.tusciaup.com/susanna-di-pietra-interprete-lingua-dei-segni-protezione-civile/161389`
- [q4] Il Piano di protezione civile comunale in Lingua dei segni italiana (Lis) / Approfondimenti / Vivere — `https://www.comune.trento.it/Vivere-il-comune/Approfondimenti/Il-Piano-di-protezione-civile-comunale-in-Lingua-dei-segni-italiana-Lis`
- [q4] https://www.provincia.bergamo.it/cnvpbgrm/zf/index... — `https://www.provincia.bergamo.it/cnvpbgrm/zf/index.php/trasparenza/index/visualizza-documento-generico/categoria/217/page/2/documento/947`
- [q4] «La lingua dei segni introdotta per Nicolò ora risorsa per tutti» — `https://www.ecodibergamo.it/stories/premium/bergamo-citta/la-lingua-dei-segni-introdotta-per-nicolo-ora-risorsa-per-tutti-o_3842105_11/`
- [q4] Corso LIS Bergamo – Listube – LIS — `https://listube.it/corso-lis-bergamo/`
- [q4] CONVERGENZE XXIV EDIZIONE BERGAMOSCIENZA PROGRAMMA PRIVATI CONVERGENZE — `https://www.bergamoscienza.it/media/fkjax1nt/programma-bergamoscienza-2026-privati.pdf`
- [q4] Movimento LIS Subito APS - — `https://www.lissubito.com/`
- [q4] Comunicazione senza barriere, al Papa Giovanni si impara la lingua dei segni | ASST Papa Giovanni XX — `https://www.asst-pg23.it/2014/07/comunicazione-senza-barriere-al-papa-giovanni-si-impara-lingua-segni`
- [q5] allertaLOM - Allerte di Protezione Civile - Regione Lombardia — `https://www.allertalom.regione.lombardia.it/allerta`
- [q6] Easy-to-Read per le scuole — Protezione Civile Genzano di Roma — `https://www.protezionecivilegenzano.it/formazione/easy-to-read-scuola/`
- [q7] Il Centro Sovrazonale di Comunicazione Aumentativa — `https://www.asst-bgovest.it/190.asp`
