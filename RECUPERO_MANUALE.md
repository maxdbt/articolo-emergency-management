# Recupero manuale — che cosa serve che faccia una persona

*Preparato il 19/10/2026. Riguarda i comuni in cui il documento esiste ed è pubblico, ma
**il nostro protocollo ci vieta di prenderlo**. Non è un elenco di cose da fare meglio: è
l'elenco di ciò che un crawler conforme non può fare e un cittadino con un browser sì.*

---

## ⚠️ DA RIPRENDERE: due file arrivati rotti

Non sono errori tuoi di scelta, sono due trasferimenti falliti. Li segnalo perché il
contenuto c'è e ci manca per un dettaglio tecnico.

| comune | file | che cosa è successo |
|---|---|---|
| **Barletta** | `Wetransfer...PianoEmergenzaComunale2023...` | **0 byte.** Il download da WeTransfer non ha prodotto nulla. Barletta resta senza piano acquisito |
| **Novara** | `testoPianoProtezioneCivile.pdf` | **PDF troncato e NON recuperabile.** 2,1 MB senza `%%EOF` né `startxref`. Ho provato a ripararlo e **non ha funzionato**: il troncamento ha portato via **i font**, non solo la tabella degli oggetti (`pdftotext` dice «font resource is not a dictionary», «No font in show»). Senza font né l'estrazione né l'OCR possono produrre il testo: l'OCR della versione riparata ha reso 61 caratteri a pagina di puro rumore. ⚠️ **Serve una copia integra**: è l'unica via |

L'originale troncato di Novara è conservato in `piani/_superati/Novara/` con suffisso
`.troncato`: non si cancella, è il reperto di che cosa è arrivato.

⚠️ **Nessuno dei due può produrre uno zero su Novara o Barletta.** Il troncamento è avvenuto
nel trasferimento, non nella pubblicazione del comune: per R11 un nostro limite non diventa un
dato sul comune.

---

## AGGIUNTI IL 25/10/2026 — due capoluoghi che il campo `ostacoli_tecnici` non dichiarava

Trovati rispondendo alla tua domanda «da cosa sono dovuti questi errori». Il loro ostacolo
era registrato in `log/download.log` e **non** nel record, quindi non comparivano in questa
lista. Ora `coerenza.py` rende quella combinazione un errore.

| comune | che cosa c'è | ostacolo verificato il 25/10 |
|---|---|---|
| **Torino** | 8 PDF: relazione del PCPC 2020, allegati 01, 02, 03, 06, 07, «Misure di autoprotezione», più 8 pagine «cosa fare» per rischio. Base: `protezionecivile.comune.torino.it` | `User-agent: ClaudeBot` → `Disallow: /` su tutto l'host |
| **Alessandria** | 11 file: relazione tecnica generale (110 p.), piani per rischio idraulico-idrogeologico (44 p.), sismico (51 p.), industriale-tecnologico (46 p.), 3 schede bacino, 4 allegati (3 zip + 1 pdf). Base: `www.comune.alessandria.it/schede-informative/piano-comunale-protezione-civile` | `ClaudeBot`, `Claude-SearchBot` e `anthropic-ai` → `Disallow: /` |

⚠️ **Torino è prioritario**: è il quarto comune più popoloso del campione e il suo zero su
`coinvolgimento_disabili` poggia oggi su `forza = nessuna`, cioè su nessuna fonte letta.

**Taranto** resta non recuperabile per questa via: la relazione e le 71 tavole stanno su
Google Drive, che vieta il download ai crawler. Una persona può scaricarle dal browser.

### Le cartografie: non servono

Per la misura dell'inclusività **le tavole cartografiche non aggiungono nulla** e pesano:
`_cartografie.csv` esiste proprio per registrare che cosa si è scelto di non scaricare, e
quella scelta è documentata, non un buco. Salta senza remore tutto ciò che è `TAV_`, carte di
pericolosità, microzonazione sismica, planimetrie.

⚠️ **Con una sola eccezione, che non è cartografia anche se sta fra le tavole:** le **schede
delle aree di emergenza**, quelle con i campi compilati (superficie, capienza, servizi,
accessibilità). Sono il punto in cui si misura se le aree sono utilizzabili da una persona con
disabilità, e su un capoluogo del pilota il reperto principale è stato proprio che 0 schede su
58 avevano un campo di accessibilità. Se le trovi come allegato separato, servono.
Degli indirizzi non riportiamo nulla, come sempre.

---

## Perché serve una persona, e perché non è un aggiramento

Il divieto di `robots.txt` vale per i **crawler automatici**. Una persona che apre un sito
pubblico con il proprio browser non è un crawler e non viola nulla: il codebook lo dice
esplicitamente al §5 e il RUNBOOK ci costruisce sopra il passo 5.

⚠️ **Ma la provenienza va dichiarata.** Un documento scaricato a mano **non è lo stesso dato**
di un documento raggiunto dal nostro scarico: la ricerca misura anche quanto i piani sono
raggiungibili in modo automatico, e confondere le due cose falserebbe proprio quella misura.
Per questo i file recuperati a mano vanno in una cartella separata e verranno marcati nel
manifest con `ricetta = recupero_manuale`. **Il fatto che `robots.txt` ci abbia fermati resta
un risultato**, anche dopo che il documento è stato recuperato.

## Che cosa NON fare, mai

- Non cambiare user-agent, non usare alias dell'host, non usare servizi di proxy o di cache
  per prendere ciò che `robots.txt` esclude: quello sarebbe aggiramento, e vale anche se lo
  fa una persona per conto di uno script.
- Non risolvere CAPTCHA per conto nostro.
- Non autenticarsi, non creare account, non usare credenziali su nessuno di questi siti. Se
  un documento chiede un accesso, **non è pubblico**: si annota e si lascia.
- Non scaricare né conservare elenchi nominativi di persone con disabilità. Se un allegato
  ne contiene, **fermati e segnalamelo**: non va messo in questa cartella.

## Dove mettere i file

```
recupero_manuale/<Comune>/
```

I nomi dei file **non contano**: tienili come escono dal sito. Ci penso io a rinominarli
secondo la convenzione, calcolare gli hash, verificare che siano davvero il documento e non
un guscio, e inserirli nel manifest marcandone la provenienza.

Se per un comune il piano **non c'è davvero** — la pagina è morta, il link è rotto, il
documento chiede un accesso — crea comunque la cartella e metti dentro un file
`NOTA.txt` con una riga su che cosa hai visto. Un'assenza osservata da una persona vale
più di un'assenza osservata da uno script.

---

# ⚠️ Da dove cominciare, se hai mezz'ora

*Aggiornato il 23/10/2026. **Tutti e dodici i comuni qui sotto hanno zero documenti di piano
acquisiti**: ognuno che recuperi ne aggiunge uno al denominatore della Fase 2, che oggi è 76
su 109. Non c'è un ordine obbligato, ma c'è un ordine conveniente — i primi quattro sono
**14 file in tutto**.*

| | comune | file | ostacolo |
|---|---|---|---|
| 1 | **Firenze** | **1** | l'host degli atti ci esclude, il sito no |
| 2 | **Novara** | **3** | `Disallow: /` |
| 3 | **Lecce** | **3** | Google Drive |
| 4 | **Barletta** | **7** | Google Drive |
| 5 | **Torino** | 8 | `Disallow: /` |
| 6 | **Roma** | 10 | `robots.txt` risponde HTTP 500 |
| 7 | **Alessandria** | 11 | `Disallow: /` |
| 8 | **Macerata** | 13 | cartella `/wp-content/blogs.dir/78/files/` esclusa |
| 9 | **Rieti** | 13 | Google Drive |
| 10 | **Venezia** | 59 | `robots.txt` bifronte — ⚠️ richiede anche una **decisione**, v. sotto |
| 11 | **Taranto** | 72 | Google Drive |
| 12 | **Imperia** | (15, da enumerare) | ⚠️ **WAF 403**: vedi sotto, è il caso più scomodo |

⚠️ **Imperia è stata spostata qui il 23/10**, dalla sezione «quello che posso fare io». La
verifica di quel giorno ha mostrato che `robots.txt` oggi è leggibile e permissivo **ma la
pagina risponde 403**: è un WAF, e non si aggira. I 15 file erano stati contati dalla pagina
indice, che noi non possiamo più aprire: servirebbe che tu aprissi
https://trasparenza.comune.imperia.it/page/28/details/1272/piano-di-protezione-civile.html
e scaricassi ciò che elenca.

**Quando serve:** non è bloccante. La codifica di contenuto della Fase 2 può partire sui 76
comuni che abbiamo, e i comuni che recuperi dopo si aggiungono costando pochi minuti ciascuno
— il testo già estratto resta in cache. Conviene però che siano dentro **prima che la
codifica di contenuto si chiuda**, perché è da lì che escono i numeri del paper.

---

# A. I nove comuni dove `robots.txt` ci ferma sul piano

*Ostacolo **del comune**, non nostro: è una scelta di configurazione del loro sito. Questi
sono i casi in cui il recupero manuale rende di più.*

| Comune | Da dove partire | File attesi | Nota |
|---|---|---|---|
| **Torino** | https://protezionecivile.comune.torino.it/piano-comunale-di-protezione-civile/ | 8 | `Disallow: /` su tutto l'host |
| **Alessandria** | https://www.comune.alessandria.it/schede-informative/piano-comunale-protezione-civile | 11 | `Disallow: /`; i file sono link tipo `/media/839` |
| **Macerata** | https://www.comune.macerata.it/novita/piano-di-protezione-civile/ | 13 | esclusa la sola cartella `/wp-content/blogs.dir/78/files/` |
| **Novara** | https://www.comune.novara.it/amministrazione/protezione-civile | 3 | `Disallow: /`; link tipo `/media/80` |
| **Firenze** | https://protezionecivile.comune.fi.it/pagina/piano-comunale-di-protezione-civile | 1 | il sito è aperto, **l'host degli atti no**: `accessoconcertificato.comune.fi.it` ha `Disallow: /` |
| **Roma** | https://www.comune.roma.it/web/it/scheda-servizi.page?contentId=INF1170607 | 10 | ⚠️ caso diverso: il loro `robots.txt` **risponde HTTP 500**, verificato di nuovo oggi due volte. Non essendo leggibile non possiamo affermare la conformità, quindi non scarichiamo |
| **Venezia** | https://www.comune.venezia.it/it/content/piano-comunale-protezione-civile-revisione | 59 | ⚠️ vedi sotto, è un caso a sé |
| **Cremona**, **Pavia** | — | — | esclusione **nominale** degli agenti Claude; qui manca il *dato di Fase 1*, non solo il documento: vedi sezione C |

**Venezia richiede una decisione, non solo uno scarico.** Il suo `robots.txt` **non è
deterministico**: serve due file diversi a richieste identiche, uno dei quali esclude
`/sites/comune.venezia.it/files/*`, dove stanno i 59 documenti. Oggi ha risposto due volte
con la variante permissiva, il 19/10 con quella restrittiva. Abbiamo applicato «in dubbio non
si scarica» e i 7 file che avevamo sono stati tolti da `piani/`. Se li recuperi a mano,
Venezia rientra in Fase 2 **con provenienza manuale dichiarata**; se preferisci lasciarla
fuori, il tetto della Fase 2 scende di uno. ⚠️ In entrambi i casi **il `robots.txt` bifronte
resta un reperto**: un crawler conforme ottiene un permesso diverso a ogni richiesta.

---

# B. I quattro comuni che pubblicano il piano su Google Drive

*Qui l'ostacolo non è il comune: è **Google**. `drive.google.com` dichiara `Allow: /file` —
quindi la pagina `/file/d/<id>/view` che il comune linka è consentita, ma restituisce il
**viewer** — e `Disallow: /` su tutto il resto, compresi `/uc` e `/drive-viewer/`;
`drive.usercontent.google.com` ha `Disallow: /` secco. Non esiste una via conforme, e la
ricetta `uc?export=download&id=` che si trova in giro è esattamente ciò che quel file vieta.*

⚠️ **E questo è un risultato sulla reperibilità del piano, non un nostro limite:** un piano di
emergenza comunale depositato su un servizio commerciale che vieta il recupero automatico è
meno raggiungibile di uno pubblicato sul sito del comune. Va detto nel paper **anche dopo** che
i file sono stati recuperati a mano.

| Comune | Da dove partire | File attesi |
|---|---|---|
| **Taranto** | https://taranto.infoalert365.it/piano-di-emergenza/ | **72** — è il più grosso; se sono troppi, prendi almeno la relazione generale e gli allegati che nominano la popolazione |
| **Rieti** | https://comune.rieti.it/amministrazione/unita_organizzativa/polizia-locale-vigilanza-commerciale/ | 13 |
| **Barletta** | https://www.comune.barletta.bt.it/sito/documento/210516-revisione-del-piano-di-protezione-civile | 7 |
| **Lecce** | https://lecce.infoalert365.it/piano-di-emergenza/ | 2 |

Nel viewer di Drive il tasto di scaricamento è in alto a destra. Se un file è grande, Drive
mostra un avviso che non può controllarlo per virus: è normale, si procede.

---

# C. I comuni dove manca il **dato di Fase 1**, non il documento

*Qui non serve scaricare: serve **guardare** e dirmi che cosa c'è. Sono i comuni dove
`robots.txt` ci ha impedito perfino di stabilire se un piano esista.*

| Comune | Che cosa cercare | Priorità |
|---|---|---|
| **Cremona** | esiste un piano comunale di protezione civile? con quale atto è approvato? | ⚠️ alta — esclusione nominale |
| **Pavia** | idem | ⚠️ alta — esclusione nominale |
| **Vercelli** | idem | ⚠️ alta |
| **Campobasso** | idem; risulta un piano `post` del 26/01/2026 da confermare | ⚠️ alta |
| **Chieti** | idem | media |
| **Macerata**, **Massa**, **Prato** | il piano è stato trovato, serve confermare gli estremi dell'atto | media |

⚠️ **Per Como, Pavia, Enna e Prato** una fonte ufficiale attesta l'**assenza** del piano: sono
gli unici candidati legittimi a `piano_presente = no` ai sensi di R4. Ovunque altro un esito
negativo resta `nr`. Se trovi una pagina che dichiara che il piano non c'è o è in corso di
redazione, **quella pagina è un reperto**: segnalamela, cambia il codice.

**Prato ha una via aperta che non avevamo battuto.** La sua delibera sta su
`pubblicazioneatti.comune.prato.it`, un terzo host che **non ci esclude**, mentre gli altri due
nominano cinque agenti Claude. Lì posso arrivarci io: dimmi solo se vuoi che ci provi.

---

# D. Dove un recupero non è possibile, e perché

| Comune | Situazione |
|---|---|
| **Agrigento, Caltanissetta, Cosenza, Enna, Pescara, Salerno** | `attestato_non_pubblicato`: una pagina istituzionale viva attesta il piano **con numero e data dell'atto**, ma i documenti non sono pubblicati. **Non c'è niente da scaricare, né a mano né automaticamente.** L'unica via al contenuto è l'**accesso civico generalizzato** (FOIA, d.lgs. 33/2013 art. 5): ha un termine di legge di 30 giorni, e un silenzio è a sua volta un dato |
| **Vibo Valentia** | la pagina del piano risponde «Non autorizzato — stai provando ad accedere ad una risorsa protetta». Il documento esiste come oggetto del CMS e **non è pubblico**. Niente da recuperare; è un reperto sulla reperibilità |
| **Caserta** | il piano ce l'abbiamo; manca la **delibera**, che sta dietro un WAF (403). Serve aprirla col browser per chiudere la questione adozione/approvazione (R6-bis) |

---

# E. Quello che posso ancora fare io, senza di te

Tre comuni hanno **zero URL** nei dati: non è un blocco, è che la ricerca della fonte non ha
prodotto nulla. Posso rifarla io (Stadio 2), ed è lavoro automatico a tutti gli effetti:

- **Potenza** — ⚠️ **ora possibile**: verificato il 23/10 che l'ostacolo registrato non c'era
  più. Era lo **schema**: `http://` fallisce, `https://www.comune.potenza.it/` risponde 200
- **L'Aquila** — https://www.comune.laquila.it/index.php?id_sezione=1151&nome=emergenza-piano-di-p+rotezione-civile
  (portale che rende in JavaScript: serve trovare l'API dietro la pagina)

Non l'ho ancora fatto perché in questo momento tre agenti stanno facendo la doppia codifica
cieca e il protocollo del progetto dice di non superare i 2-3 in parallelo. **Appena rientrano
li faccio**, se sei d'accordo.

---

## Quando hai finito

Dimmelo e basta: leggo `recupero_manuale/`, verifico che ogni file sia davvero un documento e
non un guscio, lo rinomino, ne calcolo l'hash, lo inserisco nel manifest **marcato come
recupero manuale** e rilancio la Fase 2 sui file nuovi — che ormai costa minuti, perché il
testo già estratto sta in cache.

Non serve che tu faccia tutto in una volta: ogni comune recuperato è un comune in più nel
denominatore, e il denominatore lo ricalcolo ogni volta.
