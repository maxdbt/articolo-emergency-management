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
| Milano | https://www.comune.milano.it/aree-tematiche/polizia-locale-e-sicurezza/sistema-di-allerta-della-protezione-civile (titolo: «Sistema di allerta della Protezione civile: cos'è, come funziona») | | | | |
| Milano | La «Presentazione_Protezione_Civile» che hai in `recupero_manuale/Milano/`: **da quale pagina** l'avevi scaricata? | | | | |
| Cremona | https://www.comune.cremona.it/schede-informative/cosa-fare-caso-emergenza-vademecum-comportamenti | | | | |
| Cremona | https://www.comune.cremona.it/schede-informative/neve-cosa-fare | | | | |
| Cremona | https://www.comune.cremona.it/novita/avvisi/ondate-calore-come-affrontare-caldo-estivo | | | | |
| Bologna | https://www.comune.bologna.it/informazioni/cosa-fare-emergenza | | | | |
| Bologna | https://www.comune.bologna.it/domande-frequenti/cosa-fare-alluvione | | | | |
| Padova | https://www.comune.padova.it/cosa-fare-caso-di-emergenza | | | | |
| Cosenza | Il file `Relazione rischio sismico.pdf` (anche in `recupero_manuale/Cosenza/`), linkato sul sito come «Guida Protezione Civile»: è una **guida per i cittadini** o una **relazione tecnica**? | | | | |
| Gorizia | Sito in JavaScript, non letto. Sulla pagina di protezione civile del comune c'è qualche materiale? E il depliant «Emergenza caldo» citato da Il Meridiano è online? | | | | |
| Campobasso | Sito in JavaScript, non letto. Sezione protezione civile: c'è qualche materiale per i cittadini? | | | | |

---

## C. Video in LIS da guardare

Per ogni video:
- **LIS**: si vede un interprete o una persona che segna? ☐ sì ☐ no
- **Sottotitoli**: ci sono sottotitoli **impressi** nel video (non quelli automatici di YouTube)? ☐ sì ☐ no
- **Contenuto**: ☐ norme di comportamento / come prepararsi ☐ aggiornamenti o conferenza stampa ☐ altro
- **Autore**: chi lo pubblica e chi lo ha prodotto (comune, Dipartimento, associazione)?

| comune | video | LIS | sottotitoli impressi | contenuto | autore | note |
|---|---|---|---|---|---|---|
| Ascoli Piceno | https://vimeo.com/190710252 («Progetto disabilità in emergenza – videocomunicato in LIS», 2016) | | | | | |
| Latina | canale https://www.youtube.com/channel/UC_ZYEwE_n009Lunz0rVnC1A, serie «Emergenza Covid-19, il punto del Sindaco» (basta guardarne 2-3) | | | | | |
| L'Aquila | https://www.youtube.com/watch?v=lIYZu3SuCjk (conferenze stampa Covid con LIS) | | | | | |
| Padova | https://www.youtube.com/watch?v=FWfFKFESdoo («Comportamenti da seguire contro il Coronavirus nella lingua dei segni») | | | | | |
| Lecco | https://www.youtube.com/watch?v=hOw3H5FDAVQ («VideoLIS – Emergenza Sordi») | | | | | |
| Lucca | https://www.youtube.com/watch?v=DbGSeVbDLCg (linkato dalla pagina Alluvione) | | | | | |
| Lucca | https://www.youtube.com/watch?v=tQmqOQJEArY (pagina Terremoto) | | | | | |
| Lucca | https://www.youtube.com/watch?v=9tYSNBQY7OY (pagina Incendio) | | | | | |
| Massa | https://www.youtube.com/watch?v=eYJF3ou_2fM («IT-alert: che cos'è e come funziona – Versione LIS», del Dipartimento) | | | | | |
| Livorno | https://www.youtube.com/watch?v=dzLgE7SFQGg («io non rischio 2020 in LIS») | | | | | |

Gli ultimi due e i tre di Lucca contano solo se passa la regola sui materiali di altri enti
promossi dal comune (vedi risposta in chat).

---

*Compilato da:* ______ *il* ______
