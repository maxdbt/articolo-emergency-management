# Materiali dei comuni con piano post-decreto: che cosa abbiamo in copia

**GENERATO** da `scripts/materiali_post_decreto.py`: non si modifica a mano. Per il controllo a mano del coautore, con il link di ogni artefatto.

Perimetro: i **20 comuni** il cui piano e' stato approvato dal 2025-03-22 in poi, cioe' quelli che avevano le Indicazioni operative a disposizione. Sono il sottoinsieme su cui il confronto prima/dopo il decreto poggia, ed e' per questo che vale la pena controllarne i materiali a mano.

**207 artefatti in tutto. 144 sono stati acquisiti** con il loro hash e la loro data (70%), ma **solo 29 sono ancora in copia sul disco**: i byte presi nelle sessioni cloud sono andati via con il container, mentre l'indice che li documenta e' versionato ed e' rimasto. Il resto si apre dal link: la colonna «stato» dice per ciascuno che cosa c'e' e che cosa no.

| stato della copia | artefatti | che cosa vuol dire |
|---|---|---|
| **in copia** | 29 | byte sul disco in `pilota/archivio/<Comune>/`, con hash e data nell'indice: si apre senza rete, ed e' quello che finisce in `materiali/post_decreto/` |
| **copia non conservata** | 115 | l'indice prova che e' stato acquisito, con hash, data e dimensione, ma il file non e' piu' sul disco. **Non e' un deficit del comune**: e' una perdita nostra. Si riacquisisce con `scripts/pilota_acquisisci.py` |
| **video non scaricato** | 48 | YouTube o Vimeo. Non si scarica: si guarda dal link (e l'analisi dei formati accessibili li tratta a parte) |
| **robots_blocco** | 3 | `robots.txt` esclude gli agenti Claude da quel percorso. **Non si aggira**: e' la seconda regola del progetto. Va aperto da una persona |
| **non riuscito** | 6 | il server ha risposto con un errore (404, 403, ...). Spesso il documento e' stato spostato: cercarlo dal sito |
| **url inutilizzabile** | 6 | il campo `url` del censimento non e' un indirizzo: difetto nostro, segnalato (difetto 57) |

> **Che cosa non e' questo file.** `materiali/` e' l'archivio della **Fase 1**, indicizzato dalle righe `genere=materiale` di `piani/_manifest.csv`. Le copie elencate qui stanno invece in `pilota/archivio/<Comune>/`, con il loro `_index.csv`. Il file vive qui solo perche' e' qui che si va a cercarlo.

> I byte non stanno su GitHub (si rigenerano con `scripts/pilota_acquisisci.py`); questo elenco e l'indice di acquisizione si', perche' sono la prova di che cosa e' stato acquisito e quando.

## Il quadro per comune

La colonna `esito` e' quella del censimento, non dell'acquisizione. **`E4_non_verificabile` vuol dire che lo zero e' nostro**, non del comune: il sito e' in JavaScript o escluso da `robots.txt`, e noi non ci siamo arrivati. Quei comuni non vanno letti come «non ha prodotto materiali» (R11): sono i primi da guardare a mano, perche' e' li' che la verifica umana puo' aggiungere cio' che lo strumento non vede.

| comune | piano approvato | esito censimento | artefatti | in copia ora | da aprire a mano |
|---|---|---|---|---|---|
| Ancona | 2025-07-10 | E1_sopra_soglia | 13 | 0 | 13 |
| Belluno | 2025-11-28 | E1_sopra_soglia | 4 | 0 | 4 |
| Bergamo | 2025-07-14 | E1_sopra_soglia | 6 | 0 | 6 |
| Cagliari | 2026-04-15 | E1_sopra_soglia | 7 | 0 | 7 |
| Campobasso | 2026-01-26 | E4_non_verificabile | 0 | 0 | — |
| Cuneo | 2025-06-23 | E1_sopra_soglia | 4 | 0 | 4 |
| Foggia | 2026-09-29 | E1_sopra_soglia | 10 | 3 | 7 |
| Forlì | 2025-07-30 | E1_sopra_soglia | 12 | 9 | 3 |
| Frosinone | 2026-05-27 | E1_sopra_soglia | 3 | 1 | 2 |
| Genova | 2026-09-29 | E1_sopra_soglia | 25 | 1 | 24 |
| Imperia | 2026-04-13 | E1_sopra_soglia | 7 | 1 | 6 |
| La Spezia | 2026-06-15 | E1_sopra_soglia | 5 | 0 | 5 |
| Lucca | 2026-05-19 | E1_sopra_soglia | 27 | 8 | 19 |
| Novara | 2025-07-24 | E4_non_verificabile | 0 | 0 | — |
| Pescara | 2026-09-01 | E1_sopra_soglia | 12 | 0 | 12 |
| Rieti | 2025-07-07 | E1_sopra_soglia | 8 | 0 | 8 |
| Rimini | 2025-04-15 | E1_sopra_soglia | 12 | 0 | 12 |
| Udine | 2026-05-25 | E1_sopra_soglia | 6 | 0 | 6 |
| Venezia | 2026-03-26 | E1_sopra_soglia | 30 | 6 | 24 |
| Vicenza | 2026-07-02 | E1_sopra_soglia | 16 | 0 | 16 |

## Gli artefatti, uno per uno

L'ordine e' quello del censimento. `sopra soglia` dice se l'artefatto e' posteriore alle Indicazioni operative: quelli marcati `si` sono i piu' interessanti da controllare, perche' sono stati prodotti quando la norma c'era gia'.

### Ancona — piano approvato il 2025-07-10

13 artefatti, 0 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C1 | Proteggi te stesso ed il territorio dagli incendi - Campagna di prevenzione incendi boschivi (edizioni 2025 e  | 2025-08-11 / 2026-06-12 | si | url inutilizzabile | il campo contiene 2 indirizzi: vanno aperti tutti | [apri 1](https://www.comune.ancona.it/it/news/proteggi-il-territorio-dagli-incendi-2007072) [apri 2](https://www.comune.ancona.it/it/news/proteggi-il-territorio-dagli-incendi) |
| 2 | C1 | Prevenire gli incendi boschivi - How to avoid a fire (cartello A3, 2026) | 2026 | si | copia non conservata | 2026-11-10, 358 KB, sha256 fe3b2b3082f4 (byte non piu' sul disco) | [apri](https://ancona-api.municipiumapp.it/s3/223/allegati/documenti-pubblici/protezione-civile/piano-antincendio-boschivo/cartello-a3.pdf) |
| 3 | C1 | Volantini Portonovo (Capannina, Portonovo, Mezzavalle, Molo) - aree di attesa rischio incendi | 2025 | si | url inutilizzabile | indirizzo seguito da un commento: aprire il primo | [apri](https://ancona-api.municipiumapp.it/s3/223/allegati/documenti-pubblici/protezione-civile/piano-antincendio-boschivo/volantino-portonovo-ita.pdf) |
| 4 | C1 | Piano di Emergenza Comune di Ancona 2023 - libretti 1° e 2° ('Siamo preparati?') | 2023 | si | url inutilizzabile | il campo contiene 2 indirizzi: vanno aperti tutti | [apri 1](https://www.comune.ancona.it/s3/223/allegati/documenti-pubblici/protezione-civile/piano-emergenza-comunale/piano-di-emergenza-ancona-1_compressed.pdf) [apri 2](https://www.comune.ancona.it/s3/223/allegati/documenti-pubblici/protezione-civile/piano-emergenza-comunale/piano-di-emergenza-ancona-2_compressed.pdf) |
| 5 | C1 | Il rischio industriale - Informazioni ai cittadini (depliant SOL, dic. 2023) | 2023-12 | si | copia non conservata | 2026-11-10, 3362 KB, sha256 4d2b151c7f6a (byte non piu' sul disco) | [apri](https://municipium-images-production.s3-eu-west-1.amazonaws.com/s3/223/allegati/documenti-pubblici/protezione-civile/pee/opuscolo-informativo.pdf) |
| 6 | C1 | Rischio industriale - informazione alla popolazione (manifesto, gen. 2024) | 2024-01-08 | si | copia non conservata | 2026-11-10, 400 KB, sha256 d1a1c2f3a41d (byte non piu' sul disco) | [apri](https://municipium-images-production.s3-eu-west-1.amazonaws.com/s3/223/allegati/documenti-pubblici/protezione-civile/pee/informazione-alla-popolazione-1.pdf) |
| 7 | C2 | EVACUAZIONE PER ORDIGNO, 20 GENNAIO 2019 | 2019-01-14 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=LbYOhrlc1ZQ) |
| 8 | C2 | LIS: Buoni spesa per cittadini colpiti da disagio economico | 2020-04-07 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=h8Rk7HEinKY) |
| 9 | C1 | Linee guida del Ministero della Salute per proteggersi dal caldo (portale ondate di calore) | non_accertato | si | copia non conservata | 2026-11-21, 12 KB, sha256 21a7933182f4 (byte non piu' sul disco) | [apri](https://www.salute.gov.it/new/it/tema/ondate-di-calore/bollettini-sulle-ondate-di-calore-0/e) |
| 10 | C7 | Rischio Industriale - informazione alla popolazione (versione 2019, U.O. Protezione Civile) | 2019-07 | no | copia non conservata | 2026-11-10, 424 KB, sha256 120ee7c61a7e (byte non piu' sul disco) | [apri](https://www.comuneancona.it/ankonline/wp-content/uploads/2019/07/Rischio-industriale.pdf) |
| 11 | C7 | Numeri e servizi essenziali in caso di emergenza (OMISSIS) | 2022-11 | no | copia non conservata | 2026-11-10, 28 KB, sha256 1942d6a61dd8 (byte non piu' sul disco) | [apri](https://www.comuneancona.it/wp-content/uploads/2022/11/numeri-e-servizi-essenziali-in-caso-di-emergenza.pdf) |
| 12 | C2 | 4 maggio: dedicato agli anconetani | 2020-05-07 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=KWxu6ggjok8) |
| 13 | C1 | Indice qualita' dell'aria - previsioni e consigli sanitari (I.Q.A.) | 2026-11-26 (aggiornamento giornaliero) | si | copia non conservata | 2026-11-25, 60 KB, sha256 36219944c961 (byte non piu' sul disco) | [apri](https://www.comuneancona.it/ankonline/anconarespira/prova-iqa/) |

### Belluno — piano approvato il 2025-11-28

4 artefatti, 0 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C2 | Aggiornamenti Coronavirus del Sindaco sulle nuove disposizioni (DPCM 10 marzo 2020; ordinanza regionale 42, 25 | 2020-03-10 / 2020-04-25 | si | url inutilizzabile | il campo contiene 2 indirizzi: vanno aperti tutti | [apri 1](https://www.youtube.com/watch?v=eOXX0fF50wE) [apri 2](https://www.youtube.com/watch?v=kSWPBMEf2tY) |
| 2 | C2 | Aggiornamento #coronavirus, a cura del Sindaco Jacopo Massaro sui buoni spesa - 1 aprile 2020 | 2020-04-01 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=NwT-D7OPUXQ) |
| 3 | C2 | Video Massaro Padrin 9 marzo 2020 | 2020-03-09 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=Pkh3aaTRJmk) |
| 4 | C2 | Massaro - Appello ANCI economia Coronavirus | 2020-02-26 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=HpqbcvQ8bm4) |

### Bergamo — piano approvato il 2025-07-14

6 artefatti, 0 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C1 | Incendi boschivi: stato di alto rischio in tutta la Lombardia - Divieti e comportamenti da adottare | 2026-08-14 | si | url inutilizzabile | indirizzo seguito da un commento: aprire il primo | [apri](https://www.comune.bergamo.it/notizie/) |
| 2 | C2 | La situazione del #coronavirus peggiora, l'appello del Sindaco Gori (8/3/2020); #Coronavirus: le misure per i  | 2020-03-04 / 2020-03-08 | si | url inutilizzabile | il campo contiene 2 indirizzi: vanno aperti tutti | [apri 1](https://www.youtube.com/watch?v=K5jvp9NArfo) [apri 2](https://www.youtube.com/watch?v=YdGX2tjWTdY) |
| 3 | C2 | Nuove misure per gli anziani | 2020-03-02 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=5rYOVpIhs20) |
| 4 | C2 | Giorgio Gori racconta a BergamoTV il documento 'Bergamo 2020, strategia di rilancio e adattamento' | 2020-05-12 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=7zNjbrFgeRc) |
| 5 | C1 | Bergamo aiuta - Emergenza Coronavirus. Informazioni e servizi (vademecum) | 2020 | no | copia non conservata | 2026-11-03, 1380 KB, sha256 82b533b7d4b0 (byte non piu' sul disco) | [apri](https://www.comune.bergamo.it/sites/default/files/allegatinews/Vademecum%20r03.pdf) |
| 6 | C1 | Pagina del Dipartimento della Protezione Civile sul rischio sismico | non indicata | no | non riuscito | HTTP 404 404 | [apri](http://www.protezionecivile.gov.it/jcms/it/rischio_sismico.wp) |

### Cagliari — piano approvato il 2026-04-15

7 artefatti, 0 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C2 | Tutorial del Servizio Protezione Civile di Cagliari (Aiutaci ad aiutarti; Come chiedere aiuto; La Protezione C | 2015-06-22/26 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=RNIKd1R-Z7M) |
| 2 | C2 | LIS Tutorial. Come registrarsi al servizio SMS Allerta Meteo | 2018-12-21 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=5MnMYVnlbyE) |
| 3 | C2 | Tutorial. Come registrarsi al servizio SMS Allerta Meteo | 2017-12-21 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=xiD7eyJxoR8) |
| 4 | C1 | Materiale divulgativo su prevenzione e comportamenti in caso di allerta meteo (distribuito al gazebo dell'Uffi | 2023-10 | si | copia non conservata | 2026-10-31, 83 KB, sha256 84a5e3bee8f7 (byte non piu' sul disco) | [apri](https://www.comune.cagliari.it/portale/page/it/cagliari_partecipa_alla_settimana_nazionale_della_protezione_civile?contentId=NVT162839) |
| 5 | C2 | Campagna nazionale di protezione civile Io Non Rischio | 2017-10-11 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=ZawUbgATKYw) |
| 6 | C2 | Alluvione | 2023-05-26 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=qQruIHIbCvI) |
| 7 | C1 | Sito della Settimana Nazionale della Protezione Civile (Dipartimento della Protezione Civile) | consultato 2026-11-26 | si | copia non conservata | 2026-11-26, 950 KB, sha256 f82bfa13deef (byte non piu' sul disco) | [apri](https://eventi.protezionecivile.gov.it/it/settimana-della-protezione-civile/) |

### Campobasso — piano approvato il 2026-01-26

**Nessun artefatto censito**, esito `E4_non_verificabile`. Motivazione del codificatore: Sito principale costruito in JavaScript (Kportal), illeggibile per lo strumento; documenti del portale egov bloccati da robots.txt. Ricerca C7 e video eseguiti senza trovare materiali del comune né materiali di altri enti proposti dal comune; le regole v0.3.4 (link ad altri enti, ordinanze, audiovisivi di crisi) non fanno emergere artefatti dal dossier e dall'archivio. Nessun artefatto, nemmeno sotto soglia, e sezioni note chiuse per un limite nostro: E4 (v0.3.2-6, v0.3.3-2).

### Cuneo — piano approvato il 2025-06-23

4 artefatti, 0 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C2 | Elmo e Pluvio / Elmo e Pluvio 2 | 2010-05-19 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=G1TLyDcZ0ms) |
| 2 | C1 | Monossido di carbonio (CO) ... un assassino silenzioso - volantino rischio monossido di carbonio | pubblicato 2025-09 (pagina aggiornata 19/11/2025) | si | copia non conservata | 2026-11-22, 238 KB, sha256 380fedbaeef7 (byte non piu' sul disco) | [apri](https://protezionecivile.comune.cuneo.it/wp-content/uploads/2025/09/volantino_co_italiano.pdf) |
| 3 | C1 | Rischio idrogeologico | aggiornata 19/11/2025 | no | copia non conservata | 2026-11-03, 358 KB, sha256 8d684fc06119 (byte non piu' sul disco) | [apri](https://protezionecivile.comune.cuneo.it/protezione-civile/rischi-territoriali-e-situazioni-di-emergenza/rischio-idrogeologico/) |
| 4 | C1 | Portale allerta di Arpa Piemonte (bollettino di allerta, livelli e scenari attesi, 'Vademecum Allertamento') | non indicata | si | copia non conservata | 2026-11-26, 680 KB, sha256 93b567d9804f (byte non piu' sul disco) | [apri](https://www.arpa.piemonte.it/rischi_naturali/snippets_arpa/allerta/index.html) |

### Foggia — piano approvato il 2026-09-29

10 artefatti, 3 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C1 | PPC Popolazione Foggia - Dicembre 2025 | 2025-12 | no | in copia | 2026-12-08, 112676 KB, sha256 696940f1ac86 | [apri](https://foggia-api.municipiumapp.it/s3/2821/allegati/ppc-per-la-popolazione-foggia-dicembre-2025_cp.pdf) |
| 2 | C1 | Portale caldo del Ministero della Salute (consigli per difendersi dal caldo) | s.d. | si | robots_blocco | robots.txt ci esclude: non si aggira (regola 2) | [apri](https://www.salute.gov.it/portale/caldo/homeCaldo.jsp) |
| 3 | C1 | Locandina del Ministero della Salute con i consigli per difendersi dal caldo, affissa negli uffici comunali | 2023-07 | si | copia non conservata | 2026-11-03, 104 KB, sha256 c93b30c76158 (byte non piu' sul disco) | [apri](https://www.comune.foggia.it/it/news/nuovo-avviso-del-comune-per-emergenza-caldo) |
| 4 | C1 | Sei preparato? | s.d. | no | copia non conservata | 2026-11-15, 101 KB, sha256 e019df64dacd (byte non piu' sul disco) | [apri](https://www.comune.foggia.it/it/civil-defence-are-you-prepared) |
| 5 | C2 | "CORONAVIRUS" messaggio da parte del sindaco di Foggia Landella del giorno 2 aprile 2020 | 2020-04-02 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=907GB-4QKv8) |
| 6 | C1 | Prevenzione incendi boschivi: ordinanza e prescrizioni per la stagione estiva (2025, 2026) | 2025; 2026-06-04 | si | in copia | 2026-12-08, 185 KB, sha256 4356ed6167a3 | [apri](https://polizialocale.comune.foggia.it/pl/wp-content/uploads/2026/06/Ordinanza-58-2026.pdf) |
| 7 | C1 | Ordinanza della sindaca per la tutela degli animali d'affezione durante il caldo (22 luglio - 15 settembre 202 | 2026-07-22 | si | copia non conservata | 2026-11-03, 104 KB, sha256 1989fa075d55 (byte non piu' sul disco) | [apri](https://www.comune.foggia.it/it/news/emergenza-caldo-le-misure-adottate-per-la-tutela-del-benessere-degli-animali-daffezione) |
| 8 | C1 | Ordinanza sindacale n. 14/2021 - Misure urgenti ulteriori per fronteggiare l'emergenza epidemiologica da Covid | 2021-04-02 | si | copia non conservata | 2026-11-03, 105 KB, sha256 1ee0639c46f3 (byte non piu' sul disco) | [apri](https://www.comune.foggia.it/it/news/ordinanza-sindacale-n-14-del-2-aprile-2021-ad-oggetto-misure-urgenti-ulteriori-per-fronteggiare-lemergenza-epidemiologica-da-covid-19-su-tutto-il-territorio-comunale-fino-al-6-aprile-2021) |
| 9 | C1 | Portale della Protezione Civile della Regione Puglia (allerta regionale) | non accertata | si | robots_blocco | robots.txt ci esclude: non si aggira (regola 2) | [apri](https://protezionecivile.puglia.it/) |
| 10 | C1 | Sito del Dipartimento della Protezione Civile (sezioni sui rischi e cosa fare) | non accertata | si | in copia | 2026-12-08, 966 KB, sha256 f971db6f5905 | [apri](https://www.protezionecivile.gov.it/it/) |

### Forlì — piano approvato il 2025-07-30

12 artefatti, 9 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C1 | Brochure informativa del Piano di Protezione Civile - 'Informati, preparati, proteggiti' | 2026-05-25 | si | in copia | 2026-12-08, 7233 KB, sha256 25378505ebb5 | [apri](https://cloud.municipiumapp.it/s3/2870/allegati/brochure_unione.pdf) |
| 2 | C1 | Immagine Piano di Protezione Civile (esterno del pieghevole della campagna, in PNG) | 2026-05-08 | si | in copia | 2026-12-08, 344 KB, sha256 544bed086b60 | [apri](https://forli-api.municipiumapp.it/s3/2870/allegati/immagine-piano-di-protezione-civile.png) |
| 3 | C1 | Video della campagna sul Piano di protezione civile (video-piano-di-protezione-civile.mp4, allegato_news_02-1. | 2026-05/2026-11 | si | in copia | 2026-12-08, 75094 KB, sha256 c07e198e5c83 | [apri](https://forli-api.municipiumapp.it/s3/2870/allegati/video-piano-di-protezione-civile.mp4) |
| 4 | C1 | Testi informativi della campagna (Zaino delle emergenze; Informazioni utili per affrontare le emergenze; Il ri | 2026-05/2026-11 | si | in copia | 2026-12-08, 108 KB, sha256 c96550287317 | [apri](https://www.comune.forli.fc.it/it/news/zaino-delle-emergenze-perche-e-importante-prepararlo) |
| 5 | C1 | Livelli d'Allerta (bollettino regionale e legenda dei codici colore) | 2026-11-03 | no | in copia | 2026-12-08, 114 KB, sha256 dffa3f1b5b39 | [apri](https://comune.forli.fc.it/it/civil-defence-alerts) |
| 6 | C7 | Libretto informativo 'Emergenza Caldo' | 2026-06-17 | si | in copia | 2026-12-08, 113 KB, sha256 094a98f25b02 | [apri](https://www.emiliaromagnanews24.it/comune-di-forli-emergenza-caldo-390447.html) |
| 7 | C2 | Comunicazioni del Sindaco durante le allerte ('15/05/2023 - Gian Luca Zattini - Allerta Meteo'; 'Allerta rossa | 2023-05-15/2024-09-18 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=u88o052cwA4) |
| 8 | C2 | Emergenza Volontari | 2023-05-18 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=ZdYLEex3aL0) |
| 9 | C1 | Pagine del Dipartimento sul terremoto: 'Sei preparato?' rischio sismico e 'In caso di terremoto' | s.d. | si | in copia | 2026-12-08, 960 KB, sha256 9607551e47db | [apri](https://rischi.protezionecivile.gov.it/it/sismico/sei-preparato/) |
| 10 | C1 | Io non rischio - 'Terremoto: cosa fare' | s.d. | si | non riuscito | HTTP 404 404 | [apri](https://www.iononrischio.gov.it/it/rischi/terremoto/cosa-fare/) |
| 11 | C1 | Sei preparato? (13 schede di rischio 'a cura del Dipartimento nazionale') | s.d. | no | in copia | 2026-12-08, 86 KB, sha256 a9ec4a237e93 | [apri](https://www.comune.forli.fc.it/it/civil-defence-are-you-prepared/4) |
| 12 | C1 | Allerta Meteo Emilia-Romagna - pagina di Forli' (sezione 'Informati e preparati', pagine 'Cosa fare in caso di | s.d. | si | in copia | 2026-12-08, 200 KB, sha256 5a61efe0730a | [apri](https://allertameteo.regione.emilia-romagna.it/web/forli) |

### Frosinone — piano approvato il 2026-05-27

3 artefatti, 1 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C1 | Progetto Emergenza Caldo 2026 - Un aiuto gratuito per persone in condizione di fragilita' (volantino) | 2026-07-09 | no | copia non conservata | 2026-11-03, 1208 KB, sha256 2238197d1152 (byte non piu' sul disco) | [apri](https://comune.frosinone.it/wp-content/uploads/2026/07/Volantino_Progetto-Emergenza-Caldo-2026.pdf) |
| 2 | C2 | Video sulla nevicata del 3 febbraio 2012 (4D0nFMDZk2E, 9K8JhpEqKSM, A329g5VPdTE, 3tu1d38cHCI) | 2014-03-14 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/channel/UCrieOZ-EGGslftYNsepxV4g) |
| 3 | C1 | Ordinanze del Sindaco per la prevenzione del rischio di incendi boschivi nel periodo di massima pericolosita'  | 2024-06-11/2026-06-22 | si | in copia | 2026-12-08, 3 KB, sha256 0815dfe69851 | [apri](https://servizi.comune.frosinone.it/openweb/albo/albo_dettagli.php?id=75507) |

### Genova — piano approvato il 2026-09-29

25 artefatti, 1 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C1 | Pagine di rischio con norme comportamentali (Prima / Durante / Dopo) | 2024-2026 | si | copia non conservata | 2026-10-31, 174 KB, sha256 928fcd24ee88 (byte non piu' sul disco) | [apri](https://www.comune.genova.it/tutti-gli-argomenti/protezione-civile/rischi-e-norme-di-comportamento) |
| 2 | C1 | Guide al cittadino 'buone pratiche di protezione civile' (serie senza strato di testo) | 2023-2024 | si | copia non conservata | 2026-10-30, 5363 KB, sha256 068f72177834 (byte non piu' sul disco) | [apri](https://www.comune.genova.it/sites/default/files/2024-02/Alluvione.pdf) |
| 3 | C1 | Guide al cittadino Vento, Maremoto, Disagio fisiologico (serie con testo) | 2025-2026 | si | copia non conservata | 2026-10-30, 4233 KB, sha256 e939766376b0 (byte non piu' sul disco) | [apri](https://www.comune.genova.it/sites/default/files/2025-04/Vento.pdf) |
| 4 | C1 | buone pratiche TEMPORALE - Guida al rischio meteorologico per attivita' commerciali all'aperto | 2026 | si | copia non conservata | 2026-10-31, 2971 KB, sha256 7ffb790265a5 (byte non piu' sul disco) | [apri](https://www.comune.genova.it/sites/default/files/2026-04/MERCATI2026.pdf) |
| 5 | C1 | Cinghiali in citta' - Guida al cittadino sul rischio cinghiali in ambito urbano | 2022 | si | copia non conservata | 2026-11-15, 806 KB, sha256 e15215f4de38 (byte non piu' sul disco) | [apri](https://smart.comune.genova.it/sites/default/files/archivio/documenti/Guida_per_il_cittadino_cinghiali_0.pdf) |
| 6 | C1 | Campagna affissioni Protezione Civile 2026 (alluvione, nevicata, vento, incendio; formati 6x3 e 50x70) | 2026 | si | copia non conservata | 2026-10-30, 12247 KB, sha256 b0162b4843fd (byte non piu' sul disco) | [apri](https://www.comune.genova.it/sites/default/files/2026-09/PROTEZIONE%20CIVILE%202026%20-%20ALLUVIONE%2050x70%20ESECUTIVO%2018-6-26.pdf) |
| 7 | C2 | Video campagne di protezione civile: Rischio Alluvione, rischio incendi boschivi, rischio caldo, Ondate di cal | 2020-2021 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=3gkHp7L19Ms) |
| 8 | C1 | Conoscere per proteggersi - percorso formativo gratuito: dispense PDF dei 4 moduli | 2026-07 | si | copia non conservata | 2026-10-30, 174 KB, sha256 dc88cd8a8d98 (byte non piu' sul disco) | [apri](https://www.comune.genova.it/tutti-gli-argomenti/protezione-civile/conoscere-proteggersi) |
| 9 | C2 | Conoscere per proteggersi - video lezioni, interviste e focus dei moduli 1-4 | 2026-07-02 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=Bgd3-EErHgs) |
| 10 | C2 | Modulo 4: Norme di autoprotezione - versione in lingua dei segni con audiodescrizione | 2026-07-02 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=QYoKfPhux24) |
| 11 | C2 | Il mese della Protezione Civile - Settimane 1-4 (interviste) | 2025-09/10 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=EDgqoIg0pTU) |
| 12 | C1 | Sicurezza senza confini - opuscolo informativo multilingue sui rischi alluvione, neve, terremoto, incendi, fra | 2016-2017 | si | copia non conservata | 2026-11-01, 7754 KB, sha256 ce6534b47ec4 (byte non piu' sul disco) | [apri](https://www.comune.genova.it/sites/default/files/2024-07/Sicurezza%20senza%20confini.pdf) |
| 13 | C1 | Cultura di Protezione Civile in Pillole - kit didattici (video narrativi e glossari) per studenti 6-19 anni | 2020-2026 | si | copia non conservata | 2026-10-30, 204 KB, sha256 b4085e4f0134 (byte non piu' sul disco) | [apri](https://www.comune.genova.it/servizi/ambiente/cultura-di-protezione-civile-pillole) |
| 14 | C1 | Cosa fare in caso di rischio Ondate di calore (portale Genova Smart) | n.d. | si | copia non conservata | 2026-10-31, 55 KB, sha256 f9c27ba092db (byte non piu' sul disco) | [apri](https://smart.comune.genova.it/content/cosa-fare-caso-di-rischio-ondate-di-calore) |
| 15 | C1 | Cosa fare in caso di allerta meteo rischio alluvione (portale Genova Smart) | n.d. | si | non riuscito | HTTP 403 403 | [apri](https://smart.comune.genova.it/pages/cosa-fare-caso-allerta-alluvione) |
| 16 | C1 | Piano di emergenza semplificato - Aree P1; Linee guida per la redazione del piano di emergenza - Aree P2-P3 | 2025-12 | no | copia non conservata | 2026-10-31, 177 KB, sha256 1ce717202fb4 (byte non piu' sul disco) | [apri](https://www.comune.genova.it/amministrazione/documenti-e-dati/modulistiche/piano-di-emergenza-semplificato-aree-p1) |
| 17 | C2 | In caso di alluvione - Spot Protezione Civile Genova | 2013-08-06 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=iPrenIhG-lU) |
| 18 | C1 | Portale della campagna 'Io non rischio' (raccolta di materiali sulle buone pratiche di protezione civile) | n.d. | si | copia non conservata | 2026-11-22, 0 KB, sha256 116218b89a31 (byte non piu' sul disco) | [apri](https://iononrischio.protezionecivile.it) |
| 19 | C2 | Spot Io non rischio Protezione civile | 2023-10-10 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=ak2zq_Pq6FA) |
| 20 | C1 | Sezione 'Rischi' del sito del Dipartimento della Protezione Civile | n.d. | si | non riuscito | HTTP 404 404 | [apri](http://www.protezionecivile.gov.it/attivita-rischi) |
| 21 | C1 | Schede informative sui rischi di incidente rilevante (D.Lgs. 105/2015) per 12 stabilimenti | 2024 | si | copia non conservata | 2026-11-23, 166 KB, sha256 b1824c32fb30 (byte non piu' sul disco) | [apri](https://www.comune.genova.it/tutti-gli-argomenti/ambiente/schede-degli-stabilimenti-rischio-incidente-rilevante) |
| 22 | C2 | Silvia Salis - Cara Genova, in questi giorni fa caldo. Davvero molto caldo. (26.06.26) | 2026-06-26 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=xbE6eK0-dPE) |
| 23 | C1 | AllertaLiguria - 'Guida all'allerta' e 'Misure di autoprotezione' | n.d. (home prelevata il 2026-11-26) | si | copia non conservata | 2026-10-30, 328 KB, sha256 be630d2f8f07 (byte non piu' sul disco) | [apri](https://allertaliguria.regione.liguria.it/) |
| 24 | C1 | Ministero della Salute - Ondate di calore (bollettini e consigli) | n.d. | si | in copia | 2026-12-08, 12 KB, sha256 81ff9fb2d77e | [apri](https://www.salute.gov.it/new/it/tema/ondate-di-calore/) |
| 25 | C1 | Ordinanze di protezione civile vigenti per allerta idrogeologica, neve, vento e mareggiata (scuole, impianti s | 2016-2026 | si | copia non conservata | 2026-10-31, 178 KB, sha256 23a0bb9e8e48 (byte non piu' sul disco) | [apri](https://www.comune.genova.it/tutti-gli-argomenti/protezione-civile/ordinanze-di-protezione-civile) |

### Imperia — piano approvato il 2026-04-13

7 artefatti, 1 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C1 | 10 consigli per prevenire gli effetti del caldo sulla salute | 2025-08-04 | si | copia non conservata | 2026-11-16, 2949 KB, sha256 fca26a7581de (byte non piu' sul disco) | [apri](https://imperia-api.municipiumapp.it/s3/3342/allegati/i_10_consigli_per_prevenire_gli_effetti_del_caldo_sulla_salute.pdf) |
| 2 | C1 | Manifesti della campagna di informazione sugli incendi boschivi e di interfaccia (Regione Liguria e Vigili del | 2026-07-03 | si | in copia | 2026-12-08, 110 KB, sha256 0b38a510e098 | [apri](https://www.comune.imperia.it/it/news/prevenzione-incendi-boschivi-i-consigli-e-le-informazioni-della-protezione-civile-comunale) |
| 3 | C1 | 'Sei preparato?': 13 schede di rischio del Dipartimento della Protezione civile nel template Municipium | s.d. | no | copia non conservata | 2026-11-16, 107 KB, sha256 528b4be463d9 (byte non piu' sul disco) | [apri](https://www.comune.imperia.it/it/civil-defence-are-you-prepared) |
| 4 | C1 | AllertaLiguria, portale regionale di allerta (sezioni 'Guida all'allerta' e 'Misure di autoprotezione') | s.d. | si | copia non conservata | 2026-11-26, 329 KB, sha256 c2e542bab0e1 (byte non piu' sul disco) | [apri](https://allertaliguria.regione.liguria.it/) |
| 5 | C1 | Portale di protezione civile di Regione Liguria | s.d. | si | robots_blocco | robots.txt ci esclude: non si aggira (regola 2) | [apri](https://www.regione.liguria.it/homepage-protezione-civile.html) |
| 6 | C1 | Ordinanza sindacale del 20 ottobre 2026 per l'allerta arancione: chiusura di scuole, cimiteri e mercato | 2026-10-19 | si | copia non conservata | 2026-11-26, 385 KB, sha256 3efa64a1a262 (byte non piu' sul disco) | [apri](https://imperia-api.municipiumapp.it/s3/3342/allegati/ordinanza-20-ottobre.pdf) |
| 7 | C1 | Decreti di Regione Liguria sullo stato di grave pericolosita' per gli incendi boschivi e relativi divieti (202 | 2026-07-02 | si | copia non conservata | 2026-11-26, 162 KB, sha256 99346e8e0dfb (byte non piu' sul disco) | [apri](https://imperia-api.municipiumapp.it/s3/3342/allegati/decreto-4992-2026-stato-grave-pericolosita-incendi-boschivi-2026.pdf) |

### La Spezia — piano approvato il 2026-06-15

5 artefatti, 0 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C1 | Protezione Civile in famiglia. La Protezione Civile siamo tutti noi | 2026-06 | si | copia non conservata | 2026-11-16, 2699 KB, sha256 9f142070481e (byte non piu' sul disco) | [apri](https://www.comune.laspezia.it/novita/notizie/brochure-protezione-civile-in-famiglia/documenti-allegati/brochure-protezione-civile.pdf/@@download/file) |
| 2 | C1 | Misure di autoprotezione | 2024-08-07 (ultimo aggiornamento) | si | copia non conservata | 2026-11-08, 431 KB, sha256 ec25a46cc612 (byte non piu' sul disco) | [apri](https://www.comune.laspezia.it/argomenti/protezione-civile/affrontare-le-emergenze/misure-di-autoprotezione) |
| 3 | C1 | Allerta Liguria online | 2024-08-07 (ultimo aggiornamento) | no | copia non conservata | 2026-11-08, 405 KB, sha256 9f4c739edeef (byte non piu' sul disco) | [apri](https://www.comune.laspezia.it/argomenti/protezione-civile/affrontare-le-emergenze/allerta-liguria-online) |
| 4 | C1 | AllertaLiguria, portale regionale di allerta (sezioni 'Guida all'allerta' e 'Misure di autoprotezione') | s.d. | si | copia non conservata | 2026-11-26, 329 KB, sha256 c2e542bab0e1 (byte non piu' sul disco) | [apri](https://allertaliguria.regione.liguria.it/) |
| 5 | C1 | Ordinanza sindacale per l'allerta arancione del 17/10/2024 (sospensione attività didattiche, chiusure, interdi | 2024-10-16 | si | copia non conservata | 2026-11-08, 424 KB, sha256 c3298d18c9c2 (byte non piu' sul disco) | [apri](https://www.comune.laspezia.it/novita/comunicati/allerta-arancione-3) |

### Lucca — piano approvato il 2026-05-19

27 artefatti, 8 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C1 | I rischi e la prevenzione (Alluvione, Frana, Terremoto, Incendio boschivo) | 2024 | si | copia non conservata | 2026-11-16, 173 KB, sha256 5de3f6abd373 (byte non piu' sul disco) | [apri](https://www.comune.lucca.it/progetti/i-rischi-e-la-prevenzione-alluvione/) |
| 2 | C1 | Come posso essere avvisato | 2024 | si | copia non conservata | 2026-11-08, 163 KB, sha256 afa84fc4be2d (byte non piu' sul disco) | [apri](https://www.comune.lucca.it/progetti/come-posso-essere-avvisato/) |
| 3 | C1 | Alert Lucca - iscrizione (locandina) | 2025-07 | si | copia non conservata | 2026-11-16, 3101 KB, sha256 e7a36634a2af (byte non piu' sul disco) | [apri](https://www.comune.lucca.it/app/uploads/2025/07/alert-lucca-iscrizione-10.pdf) |
| 4 | C1 | Come funziona l'allerta meteo (volantino) | 2025-09 | si | copia non conservata | 2026-11-16, 1036 KB, sha256 829ba2450cbb (byte non piu' sul disco) | [apri](https://www.comune.lucca.it/app/uploads/2025/09/come-funziona-lallerta-meteo.pdf) |
| 5 | C1 | Brochure 'La Protezione Civile bussa alla tua porta' | 2023-05 | si | copia non conservata | 2026-11-16, 1181 KB, sha256 9ce9e7eb3e74 (byte non piu' sul disco) | [apri](https://www.comune.lucca.it/app/uploads/2023/05/PDF_1__pc_bussa.pdf) |
| 6 | C1 | Brochure 'Quanto ne sai delle allerte Meteo?' | 2023-05 | si | copia non conservata | 2026-11-16, 469 KB, sha256 ca3d7124b926 (byte non piu' sul disco) | [apri](https://www.comune.lucca.it/app/uploads/2023/05/PDF_2__allerte__compressed.pdf) |
| 7 | C1 | Ondate di calore – Indicazioni e consigli per difendersi | 2025-08-13 | si | copia non conservata | 2026-11-08, 182 KB, sha256 92cdc77ae20f (byte non piu' sul disco) | [apri](https://www.comune.lucca.it/notizia/ondate-di-calore-indicazioni-e-consigli-per-difendersi/) |
| 8 | C1 | Conosci le allerte | 2024 | no | copia non conservata | 2026-11-08, 154 KB, sha256 a9ebbdddc5eb (byte non piu' sul disco) | [apri](https://www.comune.lucca.it/progetti/conosci-le-allerte/) |
| 9 | C1 | Rischio idrogeologico-idraulico e temporali forti: cosa e' previsto e come comportarsi per codice colore | 2024-05 | si | copia non conservata | 2026-11-23, 84 KB, sha256 f01bacb09f4f (byte non piu' sul disco) | [apri](https://www.comune.lucca.it/app/uploads/2024/05/Rischio-idrogeologico-idraulico-Regione-Toscana.pdf) |
| 10 | C1 | Video sui rischi alluvione, terremoto, incendio boschivo - versioni in LIS con sottotitoli | non accertata | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=DbGSeVbDLCg) |
| 11 | C1 | Video sui rischi alluvione, terremoto, incendio boschivo - versioni standard | non accertata | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=YDpdHRrBYT0) |
| 12 | C1 | Il kit d'emergenza | 2022-10-03 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=drzJinmfZPE) |
| 13 | C1 | Sito ufficiale della campagna Io non rischio (raccolta di materiali informativi) | s.d. | si | in copia | 2026-12-08, 0 KB, sha256 116218b89a31 | [apri](http://iononrischio.protezionecivile.it/) |
| 14 | C1 | Cittadino informato - 'Rischi e Prevenzione' (schede per 8 rischi su sito e app) | s.d. | si | copia non conservata | 2026-11-23, 63 KB, sha256 b70f59528181 (byte non piu' sul disco) | [apri](https://cittadinoinformato.it/il-progetto/) |
| 15 | C1 | Allerta Meteo Regione Toscana - 'Rischi e norme di comportamento' e 'Informazioni e consigli' | non accertata | si | copia non conservata | 2026-11-27, 152 KB, sha256 edc4007a6029 (byte non piu' sul disco) | [apri](https://www.regione.toscana.it/allertameteo) |
| 16 | C1 | Sito IT-alert (che cos'è, come funziona, FAQ, video) | non accertata | si | copia non conservata | 2026-11-27, 928 KB, sha256 a34a7970c93a (byte non piu' sul disco) | [apri](https://www.it-alert.it/it/) |
| 17 | C1 | Pagine di approfondimento del Dipartimento della Protezione Civile linkate dalle pagine di rischio (alluvione, | non accertata | si | in copia | 2026-12-08, 949 KB, sha256 609306a4a830 | [apri](https://www.protezionecivile.gov.it/it/approfondimento/in-caso-di-alluvione/) |
| 18 | C1 | Portale dei rischi del Dipartimento della Protezione Civile (home e approfondimento sull'allertamento meteo-id | non accertata | si | in copia | 2026-12-08, 947 KB, sha256 501dad109b2b | [apri](https://rischi.protezionecivile.gov.it/it/) |
| 19 | C1 | Opuscolo regionale sugli abbruciamenti dei residui vegetali | 2020 (non accertata) | si | in copia | 2026-12-08, 671 KB, sha256 633cb47e7e2e | [apri](https://www.regione.toscana.it/documents/10180/14707500/opuscolo+abbruciamenti_03_xstam%20pa_alvivo.pdf/91b06453-bf66-9de7-ec76-a0b87938ccdd?t=1589278104516) |
| 20 | C1 | Speciale regionale Antincendi boschivi | non accertata | si | in copia | 2026-12-08, 166 KB, sha256 dd84d065012a | [apri](https://www.regione.toscana.it/emergenza-e-sicurezza/speciali/aib-antincendi-boschivi) |
| 21 | C1 | 112 Numero unico europeo per le emergenze (Regione Toscana) | non accertata | si | in copia | 2026-12-08, 159 KB, sha256 430f41112dbe | [apri](https://www.regione.toscana.it/-/112-numero-unico-europeo-per-le-emergenze) |
| 22 | C1 | Sicuro+ (informazioni sul rischio sismico per comune) | non accertata | si | in copia | 2026-12-08, 15 KB, sha256 a7c1e9aaf4fc | [apri](https://www.sicuropiu.it/scelta_comune.xhtml) |
| 23 | C1 | Sito Abili a proteggere - 'Come prepararsi all'emergenza', 'Comportamento in emergenza', video in LIS | non accertata | si | copia non conservata | 2026-11-27, 61 KB, sha256 5c674006b104 (byte non piu' sul disco) | [apri](https://www.abiliaproteggere.net/) |
| 24 | C1 | Centro Funzionale Regionale della Toscana (bollettini e link alle buone pratiche) | non accertata | si | in copia | 2026-12-08, 37 KB, sha256 97e09eac0719 | [apri](https://www.cfr.toscana.it/) |
| 25 | C1 | Incendio in ambito urbano - Ordinanza contingibile e urgente per l'evacuazione degli edifici (n. 1150/2026) | 2026-04-30 | si | copia non conservata | 2026-11-08, 149 KB, sha256 865b3a7a4c2f (byte non piu' sul disco) | [apri](https://www.comune.lucca.it/notizia/incendio-in-ambito-urbano-ordinanza-contingibile-e-urgente-per-levacuazione-degli-edifici-siti-nella-frazione-di-santa-maria-del-giudice/) |
| 26 | C1 | Allerta arancione per temporali forti: ordinanze di chiusura di Mura urbane, parchi, cimiteri e impianti all'a | 2026-09-09; 2026-10-07 | si | copia non conservata | 2026-11-08, 150 KB, sha256 bd63ee5c664c (byte non piu' sul disco) | [apri](https://www.comune.lucca.it/notizia/allerta-arancione-per-forti-temporali-giovedi-10-settembre-2026-ordinanza-di-chiusura-per-mura-urbane-parchi-cimiteri-e-strutture-sportive-allaperto/) |
| 27 | C1 | Qualità dell'aria - ordinanze stagionali per la riduzione delle polveri sottili (2025-26 e 2026-27) | 2025-10-30; 2026-10-30 | no | copia non conservata | 2026-11-08, 148 KB, sha256 c80067be54ce (byte non piu' sul disco) | [apri](https://www.comune.lucca.it/notizia/qualita-dellaria-ordinanza-con-provvedimenti-per-la-riduzione-del-rischio-di-superamento-del-valore-limite-giornaliero-delle-polveri-sottili/) |

### Novara — piano approvato il 2025-07-24

**Nessun artefatto censito**, esito `E4_non_verificabile`. Motivazione del codificatore: Il sito del comune e' interamente escluso da robots.txt (limite nostro); ricerca esterna e video non fanno emergere artefatti del comune, link del comune a materiali di altri enti, ne' ordinanze; il canale YouTube segnalato come ufficiale e' una testata privata. Nessun artefatto: E4 confermato (v0.3.2-6, v0.3.3-2).

### Pescara — piano approvato il 2026-09-01

12 artefatti, 0 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C1 | Indicazioni Allerta Meteo | 2026-01-29 | si | copia non conservata | 2026-11-09, 120 KB, sha256 a1dfa88bb958 (byte non piu' sul disco) | [apri](https://www.comune.pescara.it/approfondimenti/protezione-civile/il-piano-emergenziale/indicazioni-allerta-meteo/) |
| 2 | C1 | Il rischio meteorologico | scadenza 2026-12-31 | si | copia non conservata | 2026-11-09, 141 KB, sha256 0d16bc73adae (byte non piu' sul disco) | [apri](https://www.comune.pescara.it/novita/il-rischio-meteorologico/) |
| 3 | C1 | Sintesi Piano Emergenziale | 2026-01-29 | no | copia non conservata | 2026-11-09, 129 KB, sha256 4c7956e17cd0 (byte non piu' sul disco) | [apri](https://www.comune.pescara.it/approfondimenti/protezione-civile/il-piano-emergenziale/sintesi-piano-emergenziale/) |
| 4 | C1 | RESCUE NET – video di formazione (Introduction, Emergency risk, Heatwave, Floods, Earthquake, Floods Kapakli,  | 2026 | no | copia non conservata | 2026-11-09, 135 KB, sha256 a3bf1cc9e7a7 (byte non piu' sul disco) | [apri](https://www.comune.pescara.it/approfondimenti/progetti-europei/rescue-net/) |
| 5 | C1 | Pescara Protocols – Floods / Heat (Activation handbook for civil protection volunteers) | 2026-06 | no | copia non conservata | 2026-11-17, 296 KB, sha256 fe1dc0a88d45 (byte non piu' sul disco) | [apri](https://www.comune.pescara.it/app/uploads/2026/06/PESCARA-PROTOCOLS-FLOODS.pdf) |
| 6 | C7 | Volantini del Piano Emergenza Caldo 2026 (distribuiti in studi medici, farmacie, supermercati) | 2026-06 | no | copia non conservata | 2026-11-09, 147 KB, sha256 12486db3e0f9 (byte non piu' sul disco) | [apri](https://www.ladolcevita.tv/pescara-attiva-piano-caldo) |
| 7 | C1 | Io non rischio - portale della campagna sulle buone pratiche di autoprotezione | s.d. | si | copia non conservata | 2026-11-24, 0 KB, sha256 116218b89a31 (byte non piu' sul disco) | [apri](https://iononrischio.protezionecivile.it/) |
| 8 | C1 | IT-alert - sito del sistema nazionale di allarme pubblico (come funziona, quali messaggi) | s.d. | si | copia non conservata | 2026-11-24, 0 KB, sha256 116218b89a31 (byte non piu' sul disco) | [apri](https://www.it-alert.it/) |
| 9 | C1 | Rischio meteo-idro. Sei preparato? (sezione del Dipartimento con i comportamenti prima, durante e dopo) | s.d. | si | copia non conservata | 2026-11-28, 994 KB, sha256 25f0b68406d8 (byte non piu' sul disco) | [apri](https://rischi.protezionecivile.gov.it/it/meteo-idro/sei-preparato/) |
| 10 | C1 | Allertamento meteo-idro (sezione del Dipartimento: bollettini, tabella allerte e scenari, infografica, Sei pre | s.d. | si | copia non conservata | 2026-11-28, 949 KB, sha256 af787ab48551 (byte non piu' sul disco) | [apri](https://rischi.protezionecivile.gov.it/it/meteo-idro/allertamento/) |
| 11 | C1 | Portale del Dipartimento della Protezione Civile | s.d. | si | copia non conservata | 2026-11-28, 0 KB, sha256 116218b89a31 (byte non piu' sul disco) | [apri](https://www.protezionecivile.gov.it/) |
| 12 | C1 | Portale dell'Agenzia di Protezione Civile della Regione Abruzzo (sezioni Rischi di Protezione Civile, campagne | s.d. | si | copia non conservata | 2026-11-28, 127 KB, sha256 91eecb0fd840 (byte non piu' sul disco) | [apri](https://protezionecivile.regione.abruzzo.it/) |

### Rieti — piano approvato il 2025-07-07

8 artefatti, 0 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C1 | Allerta arancione per vento: i comportamenti da adottare per ridurre i rischi | 2026-02-19 | si | copia non conservata | 2026-11-09, 188 KB, sha256 864daf4e49e8 (byte non piu' sul disco) | [apri](https://comune.rieti.it/novita/allerta-arancione-per-vento-i-comportamenti-da-adottare-per-ridurre-i-rischi/) |
| 2 | C2 | Covid19: info utili a cura del C.O.C. - Centro Operativo Comunale - del Comune di Rieti. | 2020-12-11 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=o-A1lNsIfsM) |
| 3 | C2 | Piano Ondate di Calore 2022 della Asl di Rieti | 2022-06-30 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=Z0yZNvaOZ_Y) |
| 4 | C1 | NOI LA PROTEZIONE CIVILE: un opuscolo informativo rivolto a tutti i cittadini | 2015-12 (dall'URL) | si | non riuscito | HTTP 404 404 | [apri](http://www.comune.rieti.it/article/15/12/noi-la-protezione-civile-un-opuscolo-informativo-rivolto-tutti-i-cittadini) |
| 5 | C2 | Protezione Civile: il ringraziamento dell'assessore Domeniconi ai volontari in campo per il maltempo | 2021-01-09 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=tuhIYo0YleA) |
| 6 | C1 | Virus West Nile, Sanesi: «nessuna situazione emergenziale in provincia di Rieti. E' bene comunque mettere in a | 2025-08-04 | si | copia non conservata | 2026-11-09, 190 KB, sha256 f581db43f2f5 (byte non piu' sul disco) | [apri](https://comune.rieti.it/novita/virus-west-nile-sanesi-nessuna-situazione-emergenziale-in-provincia-di-rieti-e-bene-comunque-mettere-in-atto-semplici-misure-di-prevenzione/) |
| 7 | C1 | Ordinanza n. 3 del 06-06-2025: applicazione delle misure di prevenzione rischio incendi boschivi in vista del  | 2025-06-06 | si | copia non conservata | 2026-11-09, 1632 KB, sha256 8f44c43ccb69 (byte non piu' sul disco) | [apri](https://comune.rieti.it/wp-content/uploads/2025/06/ORDINANZA_BOSCHIVA.pdf) |
| 8 | C1 | Ord. n. 10 del 08.06.2026: applicazione delle misure di prevenzione rischio incendi boschivi | 2026-06-08 | si | copia non conservata | 2026-11-30, 308 KB, sha256 b412521ec2c6 (byte non piu' sul disco) | [apri](https://comune.rieti.it/wp-content/uploads/2026/06/ORD.-N.-10-DEL-08.06.2026_APPLICAZIONE-DELLE-MISURE-DI-PREVENZIONE-RISCHIO-INCENDI-BOSCHIVI.pdf) |

### Rimini — piano approvato il 2025-04-15

12 artefatti, 0 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C1 | Protezione Civile: Cosa fare in caso di... (serie di schede 'Come comportarsi in caso di …') | 2025-08-29 (ultimo aggiornamento della pagina indice) | si | copia non conservata | 2026-11-09, 60 KB, sha256 9090f71fcdf7 (byte non piu' sul disco) | [apri](https://www.comune.rimini.it/amministrazione/documenti-e-dati/documento-tecnico-di-supporto/protezione-civile-cosa-fare-caso-di) |
| 2 | C1 | Protezione civile in famiglia | 2005 (seconda edizione), caricato 2023-11 | si | copia non conservata | 2026-11-09, 4651 KB, sha256 2620e9e51a44 (byte non piu' sul disco) | [apri](https://www.comune.rimini.it/sites/default/files/2023-11/vademecum_pc_ita_12.pdf) |
| 3 | C1 | Sintesi del nuovo Piano comunale di protezione civile | 2025 | si | copia non conservata | 2026-11-09, 77 KB, sha256 b23592caaba3 (byte non piu' sul disco) | [apri](https://www.comune.rimini.it/amministrazione/documenti-e-dati/atto-normativo/sintesi-del-nuovo-piano-comunale-di-protezione) |
| 4 | C2 | Alert System a #Rimini: cittadini sempre informati su allerte meteo ed emergenze | 2026-02-05 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=GClW4bhF600) |
| 5 | C2 | COVID19 - Il videomessaggio del Sindaco Andrea Gnassi del 9 marzo | 2020-03-09 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=1lkLhJwb3CE) |
| 6 | C1 | Allerte Meteo | 2025 | no | copia non conservata | 2026-11-19, 62 KB, sha256 aa21b886d5b7 (byte non piu' sul disco) | [apri](https://www.comune.rimini.it/amministrazione/documenti-e-dati/documento-tecnico-di-supporto/allerte-meteo) |
| 7 | C1 | Io non rischio - Buone pratiche di Protezione Civile (raccolta 'Preparati': schede cosa fare per 8 rischi e vi | non_accertato | si | copia non conservata | 2026-11-24, 949 KB, sha256 e1aaeea02d41 (byte non piu' sul disco) | [apri](https://www.iononrischio.gov.it/it/) |
| 8 | C1 | Allerta Meteo Emilia-Romagna (home del portale e schede 'Cosa fare in caso di…') | non_accertato | si | copia non conservata | 2026-11-24, 222 KB, sha256 46b4c076e79c (byte non piu' sul disco) | [apri](https://allertameteo.regione.emilia-romagna.it/) |
| 9 | C1 | Rischio meteo-idro. Sei preparato? | non_accertato | si | copia non conservata | 2026-11-30, 994 KB, sha256 25f0b68406d8 (byte non piu' sul disco) | [apri](https://rischi.protezionecivile.gov.it/it/meteo-idro/sei-preparato/) |
| 10 | C1 | Agenzia per la sicurezza territoriale e la protezione civile Emilia-Romagna (sito) | non_accertato | si | copia non conservata | 2026-11-30, 445 KB, sha256 77071d21fa32 (byte non piu' sul disco) | [apri](https://protezionecivile.regione.emilia-romagna.it/) |
| 11 | C1 | Ordinanza per il contenimento dell'inquinamento atmosferico in applicazione del PAIR2030 (prot. 349809/2026) | 2026-09-23 | si | copia non conservata | 2026-11-30, 57 KB, sha256 416f019e9a0d (byte non piu' sul disco) | [apri](https://www.comune.rimini.it/amministrazione/documenti-e-dati/documento-albo-pretorio/ordinanza-il-contenimento-2) |
| 12 | C1 | Ordinanza per l'adozione di misure urgenti finalizzate alla prevenzione ed al contrasto al rischio di incendi  | 2026-06-24 | si | copia non conservata | 2026-11-30, 63 KB, sha256 3edd2fac6428 (byte non piu' sul disco) | [apri](https://www.comune.rimini.it/amministrazione/documenti-e-dati/documento-albo-pretorio/ordinanza-ladozione-di-misure-urgenti) |

### Udine — piano approvato il 2026-05-25

6 artefatti, 0 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C2 | Comunicazione Emergenza COVID-19 dei Servizi Sociali del Comune di Udine | 2020-04-23 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=JNnbmdePGKY) |
| 2 | C1 | Ordinanze sindacali contingibili e urgenti Covid-19 (2020) | 2020 | si | copia non conservata | 2026-11-09, 238 KB, sha256 7dcbddb62204 (byte non piu' sul disco) | [apri](https://www.comune.udine.it/Amministrazione-Trasparente/Interventi-straordinari-di-emergenza) |
| 3 | C1 | Ordinanze West Nile 2018: disinfestazione in via Torino (n. 34) e chiusura temporanea di parchi per disinfesta | 2018-08-22 / 2018-08-28 | si | copia non conservata | 2026-11-09, 174 KB, sha256 bff19e8c1e9c (byte non piu' sul disco) | [apri](https://www.comune.udine.it/content/download/7655/81258/version/current/file/180822-ordinanza-34.pdf) |
| 4 | C1 | Ordinanze contingibili e urgenti Covid-19 2021 sui mercati (n. 6, 19, 21, 25/2021) | 2021-01-15 / 2021-05-05 | si | copia non conservata | 2026-11-09, 238 KB, sha256 7dcbddb62204 (byte non piu' sul disco) | [apri](https://www.comune.udine.it/Amministrazione-Trasparente/Interventi-straordinari-di-emergenza) |
| 5 | C1 | Ordinanza n. 42/2022: risparmio idrico e limitazioni all'uso dell'acqua potabile durante la siccità | 2022-07-06 | si | copia non conservata | 2026-11-09, 238 KB, sha256 7dcbddb62204 (byte non piu' sul disco) | [apri](https://www.comune.udine.it/Amministrazione-Trasparente/Interventi-straordinari-di-emergenza) |
| 6 | C1 | Ordinanze per l'allerta meteo n. 29 del 2-3 novembre 2023: chiusure straordinarie (n. 46) e ripristino parzial | 2023-11-02 / 2023-11-03 | si | copia non conservata | 2026-11-09, 238 KB, sha256 7dcbddb62204 (byte non piu' sul disco) | [apri](https://www.comune.udine.it/Amministrazione-Trasparente/Interventi-straordinari-di-emergenza) |

### Venezia — piano approvato il 2026-03-26

30 artefatti, 6 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C1 | Pagine dei rischi con «Cosa deve fare il cittadino» (I rischi del territorio, Rischio idraulico, Terremoto, Ri | non indicata | si | copia non conservata | 2026-11-09, 52 KB, sha256 4d91e066b5aa (byte non piu' sul disco) | [apri](https://www.comune.venezia.it/it/content/i-rischi-territorio) |
| 2 | C1 | Consigli utili e «palestra virtuale» (A Casa, A Scuola, Al lavoro, All'aperto) | aggiornamento 23/08/2024 | si | copia non conservata | 2026-11-09, 49 KB, sha256 251b87401df9 (byte non piu' sul disco) | [apri](https://www.comune.venezia.it/it/content/consigli-utili) |
| 3 | C1 | Casa allagata: cerca di proteggerti dai rischi | non indicata | si | copia non conservata | 2026-11-09, 55 KB, sha256 7a6f55163350 (byte non piu' sul disco) | [apri](https://www.comune.venezia.it/it/content/casa-allagata-proteggiti-dai-rischi) |
| 4 | C1 | Pagine che spiegano i servizi di allerta (Servizi di allertamento marea; Sirene allertamento acqua alta con fi | non indicata | si | copia non conservata | 2026-11-09, 50 KB, sha256 6947d004ad3c (byte non piu' sul disco) | [apri](https://www.comune.venezia.it/it/content/servizi-allertamento) |
| 5 | C1 | Il rischio idraulico (opuscolo, prima e seconda parte) | post 2007 | si | copia non conservata | 2026-11-20, 6852 KB, sha256 f95ada6081d5 (byte non piu' sul disco) | [apri](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Rischio%20idraulico_Prima%20parte.pdf) |
| 6 | C1 | Ocio che nevega - opuscolo sul rischio nevicate e gelate eccezionali | novembre 2013 | si | copia non conservata | 2026-11-20, 1820 KB, sha256 98f47bc28257 (byte non piu' sul disco) | [apri](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Ocio%20che%20nevega%20modificato.pdf) |
| 7 | C1 | Ocio al caldo - opuscolo sul rischio ondate di calore e centri climatizzati (terraferma; centro storico e isol | 2024; distribuzione attestata 2026 | si | non riuscito | HTTP 404 404 | [apri](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/OCIO%20AL%20CALDO_VE%20terraferma%202024.pdf) |
| 8 | C2 | Ondate di calore: i consigli dei medici del 118 | 2017-08-04 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=kqh9gzinuBE) |
| 9 | C2 | Emergenza Coronavirus: come chiedere la spesa a domicilio | 2020-04-02 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=FYgGxzx_igU) |
| 10 | C1 | Scheda informativa per i residenti nella zona del Polo Industriale di Porto Marghera | 2021 | si | copia non conservata | 2026-11-20, 310 KB, sha256 e753d00b365d (byte non piu' sul disco) | [apri](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_residenti.pdf) |
| 11 | C1 | Emergenza radiologica e nucleare - Informazione alla popolazione | non indicata | si | copia non conservata | 2026-11-20, 2889 KB, sha256 4e6adcc6b2b0 (byte non piu' sul disco) | [apri](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Opuscolo_Prefettura.pdf) |
| 12 | C1 | Vademecum informativo su terremoto | non indicata | si | copia non conservata | 2026-11-20, 229 KB, sha256 c7870c3a2c6e (byte non piu' sul disco) | [apri](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Vademecum%20informativo%20su%20terremoto_Regione%20Veneto.pdf) |
| 13 | C1 | Aiuto! Tu, i disastri e la Protezione civile - opuscolo su rischio sismico | non indicata | si | copia non conservata | 2026-11-20, 2048 KB, sha256 6d7e844a8856 (byte non piu' sul disco) | [apri](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Opuscolo%20su%20Rischio%20Sismico_AIUTO%20Regione%20Veneto.pdf) |
| 14 | C1 | Rischi meteo-idrogeologici e idraulici. Sei preparato? | non indicata | si | in copia | 2026-12-08, 994 KB, sha256 25f0b68406d8 | [apri](https://rischi.protezionecivile.it/it/meteo-idro/sei-preparato) |
| 15 | C1 | Materiali informativi della campagna «Io non rischio» (rischio alluvione) | 2026 | si | in copia | 2026-12-08, 949 KB, sha256 7a58ab48c6f6 | [apri](https://iononrischio.protezionecivile.it/it/) |
| 16 | C1 | Allerta PM10 Veneto - tutorial per l'uso del bot Telegram | 2018-11-20 | si | copia non conservata | 2026-11-24, 16 KB, sha256 5c8837ddd576 (byte non piu' sul disco) | [apri](https://media.comune.padova.it/category/video/Allerta-PM10-Veneto/ff795024ba219670baa25deb78489462/57) |
| 17 | C1 | Conosciamo i rischi per prevenirli - opuscolo sul significato delle allerte meteorologiche | non indicata | no | copia non conservata | 2026-11-20, 327 KB, sha256 fc1752195cb1 (byte non piu' sul disco) | [apri](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/colori_allerta.pdf) |
| 18 | C1 | Il Servizio nazionale della protezione civile (brochure) | non indicata | no | copia non conservata | 2026-11-20, 471 KB, sha256 cb989c953dbe (byte non piu' sul disco) | [apri](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Brochure%20Dipartimento%20PC.pdf) |
| 19 | C1 | Prevenire è meglio che restaurare - La tutela preventiva delle opere d'arte nei siti culturali a rischio di ca | 2004 | no | copia non conservata | 2026-11-20, 3471 KB, sha256 0be40b7d387d (byte non piu' sul disco) | [apri](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/Meglio%20Prevenire%20che%20restaurare_2004.pdf) |
| 20 | C1 | Scheda informativa per le attività produttive - Porto Marghera | 2021 | no | in copia | 2026-12-08, 313 KB, sha256 9cd314d48a50 | [apri](https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/Protezione_Civile/2021%20Porto%20Marghera%20opuscolo_ditte.pdf) |
| 21 | C2 | Da lunedì 16 marzo al via il rilascio delle credenziali Spid da casa, via webcam | 2020-03-14 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=hDi4ffQZyXo) |
| 22 | C2 | Servizi del notiziario comunale sull'emergenza Covid senza indicazioni (kit alimentari 23/11/2020 e 03/05/2020 | 2020-03-20 / 2021-04-07 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=Uud27geyUec) |
| 23 | C2 | Polizia locale nei mercati per rispetto delle norme, Protezione civile consegna guanti e mascherine | 2020-04-04 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=pON9XjY35-w) |
| 24 | C2 | Incendio del capannone Veritas di Fusina. Sopralluogo degli assessori Giorgio D'Este e Massimiliano De Martin  | 2017-06-07 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=nMco87QzwW0) |
| 25 | C2 | Incendio in zona industriale a Malcontenta: le immagini | 2020-05-15 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=MdnttIR0ovU) |
| 26 | C1 | Misure di contenimento delle polveri sottili (PM10): limitazioni per livello di allerta | 2026-2027 | si | copia non conservata | 2026-12-01, 55 KB, sha256 deae7b9699c0 (byte non piu' sul disco) | [apri](https://www.comune.venezia.it/it/content/misure-contenimento-dei-livelli-concentrazione-pm10) |
| 27 | C1 | Cartoline esplicative con le limitazioni per livello di allerta PM10 2026-2027 (verde, arancio, rosso, rosso p | 2026-2027 | si | in copia | 2026-12-08, 380 KB, sha256 24e5ef3afe82 | [apri](https://www.comune.venezia.it/sites/comune.venezia.it/files/page/files/_2026-27_LIVELLO%20ARANCIO.pdf) |
| 28 | C1 | Ordinanze n. 767/2026 (limitazione alla circolazione veicolare) e n. 769/2026 (impianti termici, falo', barbec | 2026 | si | in copia | 2026-12-08, 43 KB, sha256 7889b59b2d77 | [apri](https://www.comune.venezia.it/it/content/ordinanza?idPratica=3630115) |
| 29 | C1 | Centro Funzionale Decentrato della Regione Veneto (portale di allerta regionale: bollettini e avvisi) | s.d. | si | in copia | 2026-12-08, 57 KB, sha256 138a40ecc9ea | [apri](https://www.regione.veneto.it/web/protezione-civile/centro-funzionale-decentrato) |
| 30 | C1 | Portale di protezione civile della Citta' metropolitana di Venezia (Cosa fare in caso di.., Rischio industrial | s.d. | si | copia non conservata | 2026-12-01, 36 KB, sha256 ad8361927d7b (byte non piu' sul disco) | [apri](https://protezionecivile.cittametropolitana.ve.it) |

### Vicenza — piano approvato il 2026-07-02

16 artefatti, 0 in copia sul disco. Esito del censimento: `E1_sopra_soglia`.

| # | canale | titolo | data | sopra soglia | stato | dettaglio | link |
|---|---|---|---|---|---|---|---|
| 1 | C1 | Rischio allagamenti - cosa fare | 2026-10-15 (agg. 2026-10-26) | si | copia non conservata | 2026-11-09, 73 KB, sha256 4146d124cb40 (byte non piu' sul disco) | [apri](https://www.comune.vicenza.it/Novita/Avvisi/Rischio-allagamenti-cosa-fare) |
| 2 | C1 | Terremoto - cosa fare | 2023-10-24 (agg. 2023-11-10) | si | copia non conservata | 2026-11-09, 65 KB, sha256 a75925373962 (byte non piu' sul disco) | [apri](https://www.comune.vicenza.it/Novita/Avvisi/Terremoto-cosa-fare) |
| 3 | C1 | Incendi boschivi: cosa fare (con Vademecum contro gli incendi boschivi) | 2025-07-01 | si | copia non conservata | 2026-11-09, 67 KB, sha256 83b509d26d4a (byte non piu' sul disco) | [apri](https://www.comune.vicenza.it/Novita/Avvisi/Incendi-boschivi-cosa-fare) |
| 4 | C1 | Inquinamento atmosferico, consigli utili | 2026-09-30 | si | copia non conservata | 2026-11-09, 68 KB, sha256 8e02ac6c1f39 (byte non piu' sul disco) | [apri](https://www.comune.vicenza.it/Novita/Avvisi/Inquinamento-atmosferico-consigli-utili) |
| 5 | C1 | Indicazioni sanitarie in caso di allagamenti e alluvioni | non indicata | si | copia non conservata | 2026-11-21, 55 KB, sha256 1b2321be0481 (byte non piu' sul disco) | [apri](https://www.aulss8.veneto.it/indicazioni-sanitarie-in-caso-di-allagamenti-e-alluvioni) |
| 6 | C1 | Locandina e volantino 'SMS di allarme - Piu' informati... piu' sicuri' (iscrizione con QR code) | 2026 (autunno) | si | copia non conservata | 2026-11-09, 1072 KB, sha256 fc7ef457e029 (byte non piu' sul disco) | [apri](https://www.comune.vicenza.it/ocmultibinary/download/19860/349346/3/87bd4dac1b22240b50d9de489465f3f7.jpg/file/sms%2Bdi%2Ballarme%2Bnuovo%2Bservizio%2B1.jpg) |
| 7 | C2 | Bomba Day, come prepararsi all'evacuazione del 2 maggio | 2021-04-21 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=iLVqICw4kjA) |
| 8 | C2 | Lettere e pieghevoli in otto lingue per famiglie e attivita' da evacuare (Bomba Day 2 maggio 2021) | 2021-04-14 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=BVTalkw90RQ) |
| 9 | C2 | BOMBA DAY - Evacuazione per disinnesco venerdi' 25 aprile 2014 (spot) | 2014-04-16 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=Md12GVXpm-Y) |
| 10 | C2 | Vicenza, i comportamenti da tenere a bordo degli autobus Svt durante l'emergenza Coronavirus | 2020-06-01 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=zAzF0cmEJj4) |
| 11 | C1 | Vademecum rischio alluvione | non indicata (cita il vecchio servizio SMS via numero dedicato, dismesso) | no | copia non conservata | 2026-11-09, 769 KB, sha256 b5f8c64d66f6 (byte non piu' sul disco) | [apri](https://servizi2.comune.vicenza.it/file/196576-Vademecum_rischio_alluvione.pdf) |
| 12 | C2 | Bomba Day 2 maggio, in partenza 2000 lettere e pieghevoli per famiglie e attivita' da evacuare (sindaco e asse | 2021-04-14 | si | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=BVTalkw90RQ) |
| 13 | C2 | Riprese delle evacuazioni per ordigni bellici: «Bomba day, l'uscita dai varchi» (2021) e «Video brillamento or | 2015-04-28 / 2021-05-02 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=NPL6TMp6I5M) |
| 14 | C2 | Servizi del notiziario comunale sull'emergenza Covid senza indicazioni («Covid, in 2 anni misure per 12 milion | 2021-10-19 / 2022-02-21 | no | video non scaricato | piattaforma video: si guarda in linea | [apri](https://www.youtube.com/watch?v=rKKVr_bSd58) |
| 15 | C1 | Disposizioni antismog 2026-2027: veicoli inquinanti; riscaldamento e porte dei negozi (2 avvisi) | 2026-09-30 | si | copia non conservata | 2026-12-01, 89 KB, sha256 07ec3e299fa7 (byte non piu' sul disco) | [apri](https://www.comune.vicenza.it/Novita/Avvisi/Inquinamento-atmosferico-veicoli-inquinanti) |
| 16 | C1 | Osservatorio dei cittadini sulle piene: piattaforma amicoalpiorientali.eu e COapp (Autorita' di bacino distret | s.d. | si | copia non conservata | 2026-12-01, 4 KB, sha256 6fb58a764edd (byte non piu' sul disco) | [apri](https://www.amicoalpiorientali.eu/brenta/home) |

