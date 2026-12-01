# Verifica umana sulla codifica v0.3

Qui si registra ciò che **una persona con il browser** ha visto dove il nostro strumento non
arriva (robots.txt, 403, siti in JavaScript, video su YouTube/Vimeo). È separata dalla codifica
cieca: i JSON in `materiali_v03/` restano come li ha scritti il codificatore, e l'esito
corretto dalla verifica umana si registra qui, con la data. Così si può misurare di quanto la
verifica umana sposta la misura cieca.

Regole: non annotare nomi di persone né indirizzi delle aree di emergenza.

---

## A. Già verificati dall'utente il 19/11/2026

| comune | esito cieco | che cosa ha visto l'utente | esito dopo verifica |
|---|---|---|---|
| Nuoro | E3 | La pagina attuale `https://www.comune.nuoro.it/it/argomenti/protezione-civile` permette di scaricare il piano; **nessun materiale comunicativo**. (Il vecchio portale `old.comune.nuoro.it/.../PROCIV` resta non visto, ma la sezione attuale c'è ed è vuota di materiali.) | **E3 confermato** |
| Chieti | E4 | Il «quaderno incendi» è della **campagna nazionale** Io non rischio, proposto dal comune in una sua notizia. | dipende dalla regola sui materiali di altri enti (vedi risposta in chat): E1 se contano, altrimenti E4 → E3/E2 |
| Macerata | E4 | La guida al piano è stata **spedita ai cittadini**, ma non se ne trova traccia digitale. Da prendere per buona anche se non analizzabile. | **E1** (noto da resoconto, formati `non_accertato`) |
| Pavia | E4 | Sul sito c'è un documento con **norme di comportamento** molto utili: `https://www.comune.pavia.it/media/3743`. È l'«Elaborato 4 – Norme di comportamento per la popolazione» del piano (febbraio 2025), già presente in `materiali/Pavia/` e `recupero_manuale/Pavia/` (file identici). | **E1** se il documento è proposto ai cittadini come file a sé (da confermare: ☐ sì ☐ no, è solo nell'elenco degli elaborati del piano) |
| Novara (?) | E4 | Nessun materiale comunicativo. *(L'utente ha scritto «Macerata»: da confermare se intendeva Novara.)* | E3 se confermato |
| Belluno | E4 | Un PPT che descrive **la struttura** della protezione civile, non comportamenti. | **E2** (un artefatto sotto soglia) |
| Campobasso | E4 | *non ancora guardato* | — |

---

## B. Comuni che risultano E1 solo per il **titolo** di una pagina che non abbiamo potuto aprire

**Che cosa è successo.** Il nostro strumento ha visto un link con un titolo come «Cosa fare in
caso di emergenza», ma non ha potuto aprire la pagina (robots.txt o 403). Il codificatore
l'ha contata come materiale **solo in base al titolo**. Se la pagina non esiste più, o è solo
un rimando al sito del Dipartimento, quel comune scende.

**Che cosa fare.** Apri il link e rispondi a tre domande:
1. la pagina **esiste**?
2. contiene **indicazioni di comportamento per i cittadini**? (non solo numeri utili o colori dell'allerta)
3. **chi l'ha scritta**: il comune, oppure è copiata o linkata dal Dipartimento, dalla Regione, dal Ministero?

| comune | link da aprire | 1 esiste? | 2 comportamenti? | 3 autore | note |
|---|---|---|---|---|---|
| Milano | https://www.comune.milano.it/aree-tematiche/polizia-locale-e-sicurezza/sistema-di-allerta-della-protezione-civile (titolo: «Sistema di allerta della Protezione civile: cos'è, come funziona») |il link che hai non funziona, ho trovato questo https://www.comune.milano.it/servizi/polizia-locale-e-sicurezza/sistema-di-allerta-della-protezione-civile | non spiega comportamenti ma come installare l'app di allerta  | comune | |
| Milano | La «Presentazione_Protezione_Civile» che hai in `recupero_manuale/Milano/`: **da quale pagina** l'avevi scaricata? | | | | |
| Cremona | https://www.comune.cremona.it/schede-informative/cosa-fare-caso-emergenza-vademecum-comportamenti | si|si, cosa fare in caso di emergenza, chi chiamare e vademecum con comportamenti | la pagina è del comune i vademecum sono qquelli nazionali o della regione lombardia |il link al vademecum della regione lombardia è rotto |
| Cremona | https://www.comune.cremona.it/schede-informative/neve-cosa-fare |si | si molto dettagliata|comune | |
| Cremona | https://www.comune.cremona.it/novita/avvisi/ondate-calore-come-affrontare-caldo-estivo | no ma ho trovato questo pdf https://www.comune.cremona.it/media/3978 credo sia stato tolto perché è finita l'emergenza caldo| si sul pdf | comune | |
| Bologna | https://www.comune.bologna.it/informazioni/cosa-fare-emergenza | si|si, dettagliato |comune | |
| Bologna | https://www.comune.bologna.it/domande-frequenti/cosa-fare-alluvione |si |si |comune | |
| Padova | https://www.comune.padova.it/cosa-fare-caso-di-emergenza | si|si, rimanda alla protezione civile nazionale |comunee protezione civile nazionale  | |
| Cosenza | Il file `Relazione rischio sismico.pdf` (anche in `recupero_manuale/Cosenza/`), linkato sul sito come «Guida Protezione Civile»: è una **guida per i cittadini** o una **relazione tecnica**? |si |informa sulle attività fatte dal Comune e parla di opuscoli informativi distribuiti |comune | |
| Gorizia | Sito in JavaScript, non letto. Sulla pagina di protezione civile del comune c'è qualche materiale? E il depliant «Emergenza caldo» citato da Il Meridiano è online? |Si |rimanda ai contenuti di https://iononrischio.protezionecivile.it/ il depliant non si trova ma è citato da vari giornali| https://iononrischio.protezionecivile.it/ | |
| Campobasso | Sito in JavaScript, non letto. Sezione protezione civile: c'è qualche materiale per i cittadini? |si |c'è il piano di protezione civile ma non è formulato direttamente per i cittadini | comune| |

---

## C. Video in LIS da guardare

Per ogni video:
- **LIS**: si vede un interprete o una persona che segna? ☐ sì ☐ no
- **Sottotitoli**: ci sono sottotitoli **impressi** nel video (non quelli automatici di YouTube)? ☐ sì ☐ no
- **Contenuto**: ☐ norme di comportamento / come prepararsi ☐ aggiornamenti o conferenza stampa ☐ altro
- **Autore**: chi lo pubblica e chi lo ha prodotto (comune, Dipartimento, associazione)?

| comune | video | LIS | sottotitoli impressi | contenuto | autore | note |
|---|---|---|---|---|---|---|
| Ascoli Piceno | https://vimeo.com/190710252 («Progetto disabilità in emergenza – videocomunicato in LIS», 2016) |link rotto | | | | |
| Latina | canale https://www.youtube.com/channel/UC_ZYEwE_n009Lunz0rVnC1A, serie «Emergenza Covid-19, il punto del Sindaco» (basta guardarne 2-3) | si ma il link è questo https://youtu.be/6UZ-du1jwwU?is=SKp5k7DiiWVX-XA_| no| aggiornamenti|comune |sul canale ci sono altre guide ma senza lis |
| L'Aquila | https://www.youtube.com/watch?v=lIYZu3SuCjk (conferenze stampa Covid con LIS) | si| no| conferenza stampa| comune| |
| Padova | https://www.youtube.com/watch?v=FWfFKFESdoo («Comportamenti da seguire contro il Coronavirus nella lingua dei segni») | si, manca totalmente l'audio|no |comportamenti |comune | |
| Lecco | https://www.youtube.com/watch?v=hOw3H5FDAVQ («VideoLIS – Emergenza Sordi») |si |si |istruzioni per segnalare emergenze  | comune| |
| Lucca | https://www.youtube.com/watch?v=DbGSeVbDLCg (linkato dalla pagina Alluvione) | si|no |comportamenti | iononrischio.protezionecivile.it | |
| Lucca | https://www.youtube.com/watch?v=tQmqOQJEArY (pagina Terremoto)| si|no |comportamenti | iononrischio.protezionecivile.it | |
| Lucca | https://www.youtube.com/watch?v=9tYSNBQY7OY (pagina Incendio) | si|no |comportamenti | iononrischio.protezionecivile.it | |
| Massa | https://www.youtube.com/watch?v=eYJF3ou_2fM («IT-alert: che cos'è e come funziona – Versione LIS», del Dipartimento)| si|no |comportamenti | iononrischio.protezionecivile.it | |
| Livorno | https://www.youtube.com/watch?v=dzLgE7SFQGg («io non rischio 2020 in LIS») | si|no |comportamenti | iononrischio.protezionecivile.it | |

Gli ultimi due e i tre di Lucca contano solo se passa la regola sui materiali di altri enti
promossi dal comune (vedi risposta in chat).

---

*Compilato da:* Max______ *il* 19/11/2026
---

## D. Esiti dopo la verifica umana del 19/11/2026, con le regole v0.3.2

*Scritto dal coordinatore sulla base delle parti A-C compilate dall'utente. Pavia: l'utente
conferma che il documento è proposto come file a sé.*

| comune | esito cieco v0.3 | esito dopo verifica (v0.3.2) | perché |
|---|---|---|---|
| Nuoro | E3 | **E3** | sezione attuale vista dall'utente: solo il piano |
| Chieti | E4 | **E1** | quaderno *Io non rischio* proposto in una notizia del comune (regola v0.3.2-1, `altro_ente`) |
| Macerata | E4 | **E1** | guida spedita ai cittadini, nota da resoconto, formati `non_accertato` |
| Pavia | E4 | **E1** | «Norme di comportamento per la popolazione» (Elaborato 4, feb. 2025), proposto come documento a sé |
| Novara | E4 | *in attesa* | da confermare se il «Macerata non ha materiale» dell'utente si riferiva a Novara |
| Belluno | E4 | **E2** | PPT sulla struttura della protezione civile, sotto soglia |
| Campobasso | E4 | **E3** | sezione vista dall'utente: solo il piano, non rivolto ai cittadini |
| Milano | E1 (per etichetta) | **E1 confermato** | la pagina esiste (nuovo URL `/servizi/...`) e spiega come installare l'app di allerta: tutorial su un sistema di allerta |
| Cremona | E1 (per etichetta) | **E1 confermato** | «Cosa fare in caso di emergenza» e «Neve» del comune; PDF caldo del comune (`media/3978`); vademecum nazionali e regionali linkati (`altro_ente`; il link regionale è rotto) |
| Bologna | E1 (per etichetta) | **E1 confermato** | entrambe le pagine esistono, dettagliate, del comune |
| Padova | E1 | **E1 confermato** | la pagina esiste e rimanda alla protezione civile nazionale (`altro_ente` promosso) |
| Cosenza | E1 (fragile) | **E1** | il file è una relazione sulle attività del comune (sotto soglia) che **attesta opuscoli informativi distribuiti**: questi sono sopra soglia come noti da resoconto |
| Gorizia | E1 (fragile) | **E1** | la pagina di protezione civile rimanda a *Io non rischio* (`altro_ente` promosso); depliant caldo citato da più testate |

**Video in LIS**

| comune | esito |
|---|---|
| Ascoli Piceno | **non verificabile**: il link Vimeo è rotto. La LIS resta non confermata |
| Latina | LIS confermata; nessun sottotitolo impresso; aggiornamenti del sindaco (Covid); altre guide sul canale senza LIS |
| L'Aquila | LIS confermata; nessun sottotitolo; conferenza stampa (Covid) |
| Padova | LIS confermata; **il video è senza audio**: accessibile solo a chi conosce la LIS, non a chi non vede; comportamenti (Covid) |
| Lecco | **LIS e sottotitoli impressi**, del comune: istruzioni per segnalare emergenze (canale bidirezionale). Con la regola v0.3.2-5 il tutorial è **sopra soglia**: primo materiale del comune, non Covid, con LIS e sottotitoli |
| Lucca | 3 video *Io non rischio* con LIS, comportamenti, linkati dalle pagine di rischio del comune: con la regola v0.3.2-1 contano come **formato LIS offerto dal comune** (`altro_ente`) |
| Massa | video del Dipartimento su IT-alert in LIS, linkato dalla pagina IT-alert del portale comunale: conta (`altro_ente`) |
| Livorno | video *Io non rischio 2020* in LIS: trovato solo per ricerca, nessuna pagina del comune lo linka: **non conta**, resta in `altri_enti_accessibili` |
