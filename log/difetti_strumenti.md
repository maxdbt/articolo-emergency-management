# Difetti trovati nei nostri strumenti

Registro dei difetti trovati **nel nostro codice e nel nostro vocabolario**, distinto dal
registro delle decisioni di codifica (`log/arbitraggio.md`) e da quello delle versioni del
codebook (§8).

Esiste per una ragione metodologica. In una ricerca che misura la trasparenza e
l'accessibilità delle amministrazioni, gli strumenti di misura vanno sottoposti alla stessa
verifica dell'oggetto misurato — e questo registro è la prova che è stato fatto. Quasi tutti
i difetti qui sotto erano **silenziosi**: non producevano errori, producevano numeri o file
sbagliati senza protestare.

---

## 18 ottobre 2026 — cinque difetti in una sessione

### 1. `soggetti_consultati` era una stringa in 26 record su 109

Lo schema dichiara il campo come lista, ma il QA non verificava i tipi e `consolida.py`
serializza le liste in JSON lasciando passare le stringhe grezze: la colonna del CSV era
**eterogenea**, a volte un array e a volte testo libero. Difetto del pacchetto di replica,
non dei dati.

*Cura:* normalizzazione senza perdita (la stringa diventa l'unico elemento della lista;
nessuno split euristico sui punti e virgola, che avrebbe spezzato il testo dentro le
parentesi), verificata record per record. Nuovo controllo di tipo in `coerenza.py` sui
quattro campi di lista, così non può ripetersi.

### 2. `snapshot.py` si spacciava per Chrome e non leggeva `robots.txt`

Lo user-agent era `Mozilla/5.0 … Chrome/124.0`. Su un host il cui `robots.txt` esclude i
crawler di IA, presentarsi come un browser è **l'aggiramento che il codebook vieta** (§5,
v1.14). E il controllo di `robots.txt` non c'era affatto.

È lo **stesso difetto che `scarica.py` aveva alla prima versione**, dove costò 12 PDF
scaricati da un comune che li escludeva. Il controllo stava nelle istruzioni agli agenti ma
non nel codice. Qui pesava di più: 17 comuni su 109 hanno `robots_blocco` registrato,
quindi avremmo interrogato host che **sapevamo** escluderci, con un UA camuffato.

*Cura:* lo user-agent trasparente di `scarica.py` e lo stesso `permesso()`, regola
invariata: in dubbio non si interroga.

*Lezione generale:* **una regola che vive solo nel prompt degli agenti non è applicata.**
Finché non è nel codice, è un'intenzione.

### 3. Il tasso di decadimento dei link era gonfiato di quattro volte

La prima passata di `snapshot.py` stampava tutto ciò che non era `200` come «decadimento
della pubblicazione comunale»: **17 URL, il 6%**. Tre cause distinte nello stesso mucchio:

- **97 URL esclusi da `robots.txt`** (il 26% del totale) non sono morti: sono URL che non
  abbiamo il diritto di chiedere. Contarli come decadimento viola **R11** su un quarto del
  campione;
- **6 sono 429 di YouTube**: un limite che la piattaforma impone a noi, non il comune ai
  cittadini;
- **un solo tentativo non basta.** Il protocollo ne prescrive due e lo script ne faceva uno:
  ritentando, **7 dei 17 falliti sono tornati `200`**.

Decadimento reale dopo il secondo tentativo: **4 su 271 interrogati, l'1,5%**.

⚠️ Il difetto gonfiava il numero **nella direzione che fa comodo alla tesi del paper**. È la
classe di errore più pericolosa, perché non suona sbagliata quando la leggi.

### 4. Il `.gitignore` buttava via i registri — due volte

`snapshot/` escludeva la cartella, e **git non entra in una cartella esclusa**: la negazione
`!snapshot/_stato.csv` non veniva mai valutata. Il commit che dichiarava di aver congelato
la prova di raggiungibilità **non conteneva il file**. `git add -A` non protesta:
semplicemente non aggiunge niente.

Stessa forma per `piani/` e `materiali/`, che avrebbero fatto sparire `_manifest.csv` e
`_cartografie.csv` — cioè la prova di quali 676 documenti sono stati acquisiti, da quali URL
e con quale hash. Senza, il pacchetto di replica afferma e non permette di verificare.

*Cura:* `cartella/*` invece di `cartella/`, così le voci sono valutate una per una e
l'eccezione ha effetto. Verificato con file di prova, non per deduzione.

*Lezione generale:* **l'esito di un commit non è la prova che il file sia entrato.** La
prova è `git ls-files`.

### 5. «Documentato» significava due cose diverse

Non un difetto di codice ma di **vocabolario**: «coinvolgimento documentato» (il codice 2) e
«zero documentato» (la forza dell'evidenza) usano la stessa parola su due assi ortogonali.
Emerso leggendo i risultati, non codificando. Non produce dati sbagliati: produce **frasi
sbagliate nel paper**. Chiarito nel codebook §3, v1.24.

---

### 60. ⚠️ Ho cercato le schede per nome del comune, e ho prodotto due zeri falsi

**17 dicembre 2026.** Scrivendo `scripts/materiali_post_decreto.py` ho costruito il percorso
della scheda di ogni comune come `pilota/materiali_v034/<comune>.json`. Sul disco i nomi sono
traslitterati: `Forl_.json`, `La_Spezia.json`. Quindi per **Forlì** e **La Spezia** il file non
veniva trovato, e il mio generatore scriveva **0 artefatti** invece di 12 e 5.

Il punto non è il bug, è la direzione dell'errore. Un file mancante diventava «questo comune
non ha materiali», cioè esattamente il deficit che la ricerca misura, attribuito a un comune
per un apostrofo nel nome. È la quarta regola (R11) violata da una `os.path.join`. E sarebbe
passato inosservato: due righe a zero in una tabella di venti non stonano, e il coautore le
avrebbe lette come un dato.

**Come l'ho trovato.** Non dal codice: dalla tabella. Cinque comuni post-decreto a zero
artefatti erano troppi, e due di quei cinque erano proprio i due con un nome non ASCII.

**Cura.** Le schede si indicizzano sul **campo** `comune`, mai sul nome del file, e lo script
ora si ferma (`SystemExit`) se un comune del perimetro non ha una scheda, invece di contarlo
come zero. La regola generale: *un dato mancante non si scrive mai come uno zero.*

### 57-bis. I campi `url` malformati sono almeno sei, non quattro

**17 dicembre 2026.** Il difetto 57 contava quattro `url` di artefatto che non sono indirizzi.
Il controllo che avevo usato allora era «non comincia per `http`». Ma un campo può cominciare
per `http` e non essere comunque interrogabile: ne ho trovati sei nei soli 20 comuni
post-decreto, dove il campo contiene **due indirizzi separati da `;`** (Ancona, Belluno,
Bergamo) oppure **un indirizzo seguito da un commento** fra parentesi (Ancona, Bergamo).

Conseguenza pratica: quei documenti non sono mai stati chiesti a un server, e nessuno se n'era
accorto perché non comparivano né fra gli scaricati né fra i falliti — semplicemente non
esistevano per l'acquisizione.

**Cura applicata:** un indirizzo è un token solo, quindi uno spazio nel campo lo squalifica;
`materiali/MATERIALI_post_decreto.md` li marca `url inutilizzabile`, dice quanti indirizzi
contiene il campo e li rende **tutti** come link, perché chi controlla a mano li apra.
**Cura ancora da fare:** `pilota_valida_v034.py` continua a non controllare la forma dell'URL.

### 61. ⚠️ Ho chiamato «in copia locale» 144 documenti di cui ne esistono 29

**17 dicembre 2026.** Il primo elenco dei materiali post-decreto diceva «**144 artefatti in
copia locale (70%)**». Avevo contato le righe di `_index.csv` che portano uno `sha256`, cioè
le acquisizioni **riuscite**, e le avevo chiamate copie. Ma l'indice prova che un documento
è stato scaricato, non che il file sia ancora qui: in tutto `pilota/archivio/` ci sono
**30 file in 7 cartelle su 109**, i soli presi in locale l'8 dicembre.

Gli altri sono stati acquisiti in sessione cloud. Gli indici erano committati — e infatti
ci sono tutti, 12.604 righe — ma i byte se ne sono andati con il container, che è
esattamente quello di cui CLAUDE.md avverte in una riga: *ciò che non è committato e spinto
è perduto*.

**Perché conta.** Il file era destinato al coautore, che lo avrebbe letto come «di questi
abbiamo la copia, questi no», e avrebbe cercato 115 documenti che sul disco non ci sono. In
più la cifra sbagliata andava nella direzione che fa comodo: 70% invece di 14%.

**Cura.** Lo stato della copia ora si decide guardando il disco (`os.path.isfile`), non
l'indice, e i due stati hanno due nomi diversi: `in copia` quando il file c'è, **`copia non
conservata`** quando l'indice lo documenta ma il byte non c'è più. Il secondo è una perdita
nostra e il file lo dice esplicitamente, perché non venga letto come un'assenza del comune
(R11). Resta da decidere se riacquisire i 115.

### 62. ⚠️ Il recupero manuale non ha un passo di chiusura, e io ho letto 17 PDF come il piano di un comune che non li ha

Quando il nostro strumento non arriva — esclusione nominale in `robots.txt`, WAF, sito in
JavaScript — il protocollo prescrive di registrare l'ostacolo e cercare l'atto altrove, e
l'utente apre il sito dal proprio browser. I file finiscono in `recupero_manuale/<Comune>/`.
Ma **non esiste un passo che chiuda il giro**: nessuno script verifica che un file recuperato
arrivi fino a `piani/_manifest.csv`, alla nota del comune in `raccolta/` e, dove serve, alla
correzione del pilota. Il giro si chiude a mano, e a mano si dimentica.

Confronto fatto il 28/12/2026 fra le 36 cartelle con file, le righe `recupero_manuale` del
manifest e i JSON: il caso grave è **Milano**. Il 30/10/2026 sono stati recuperati 17 PDF —
`PianoProtezioneCivile-volume1.pdf`, i capitoli 1-5 del Volume 1, i capitoli 1-9 del Volume 2,
`Volume2.pdf` — cioè **il piano completo**. Nel manifest: nessuna riga. In `raccolta/`:
`piano_presente = nr`, con la nota che dichiara che il piano «**non è scaricabile da nessuna
fonte pubblica reperita**». È il comune più grande del campione, e la sua codifica era stata
arbitrata da un secondo codificatore cieco (correzione v1.12 del par. 2.2), che però
ragionava sulla sola via dell'attestazione — all'epoca nessun documento era raggiungibile.

Nelle altre cartelle non registrate nel manifest (Bolzano, Chieti, Lecco, Perugia, Pistoia) il
danno è minore o nullo: a **Chieti** il file recuperato è il piano **provinciale**, che per il
par. 2.2 non vale come piano comunale, quindi `nr` regge.

*Da non ripetere, e l'ho ripetuto io stesso in questa sessione:* leggendo i JSON dei revisori
del pilota avevo concluso che anche Pavia, Campobasso e Novara fossero rimasti a zero, e
l'avevo detto all'utente. Era **falso**: le correzioni erano già in
`pilota/verifiche_umane_v034.json`, che gli script applicano in memoria. Il dato pubblicato non
sta nel JSON del revisore né nel file delle correzioni, ma nella loro composizione: si legge
l'output generato, non la metà che si è aperta per prima.

*Cura minima:* un controllo in `coerenza.py` che, per ogni file in `recupero_manuale/`, chieda
una riga nel manifest o una nota che spieghi perché non c'è.

*Correzione del 28/12/2026, poche ore dopo aver scritto quanto sopra.* L'utente ha chiarito che
i 17 PDF di Milano **sono il piano della Città metropolitana, non del Comune**. Per il §2.2 un
piano sovracomunale non vale come piano comunale — è la stessa regola che tiene in piedi l'`nr`
di Chieti, dove il file recuperato è il piano provinciale. Quindi **`piano_presente = nr` di
Milano era ed è corretto**, la correzione v1.12 regge, e non c'era nessun dato da cambiare.

Che cosa ho sbagliato: ho dedotto il contenuto dai **nomi dei file**
(`PianoProtezioneCivile-volume1.pdf`, `Volume2-Capitolo9.pdf`) senza aprirli e senza chiedere
di chi fossero, e l'ho presentato all'utente come un reperto. È la stessa classe del difetto 60,
dove avevo dedotto l'esistenza di una scheda dal nome del suo file: **il nome di un file non è
una fonte.** Peggio: nel messaggio precedente avevo anche scritto all'utente che Milano andava
elencata nell'articolo fra i comuni che hanno un piano e non lo pubblicano. Lo dice la *nota* di
`raccolta/015146.json`, che è rimasta alla famiglia v1.5 «*piano descritto ma non pubblicato*»
che la v1.12 ha esplicitamente rovesciata. La nota contraddice il valore codificato accanto a
lei, e questa volta ha tratto in inganno me. È ora annotata.

*Resta valido* il difetto che dà il titolo alla voce: 17 file su disco, in nessuna riga del
manifest, per due mesi. Se fossero stati il piano del Comune, nessun controllo se ne sarebbe
accorto.

### 63. `fase2_screening.py <Comune>` riscrive tutto il file generato, e io ci sono cascato

Lo screening accetta un elenco di comuni. Dandogli `Rimini` ha fatto esattamente
quello che gli ho chiesto — ha screenato Rimini — e ha **riscritto
`fase2/SCREENING.md` e `fase2/screening.csv` con quel solo comune**: da 1.587 righe
a 118, e da 94 righe di dati a 1. Nessun avviso. Ripristinato con `git checkout` e
rieseguito con `--tutti`, che è l'invocazione giusta quando l'uscita è un file
aggregato.

*Cura:* o il filtro per comune fonde con l'uscita esistente, o rifiuta di scrivere
il file aggregato e stampa soltanto. Finché non lo fa, `--tutti` è l'unico modo
sicuro di eseguirlo.

**La cosa seria che il riesecuzione ha fatto emergere, e che non è un difetto dello
screening.** Rieseguito su tutti, il filtro è cambiato per più di Rimini:

- i comuni screenati passano da **94 a 98**. Entrano Barletta, Campobasso e
  L'Aquila, che prima erano saltati con «nessuna pagina leggibile in cache». I loro
  file erano in `piani/` da sempre: mancava il **testo nella nostra cache**, che la
  passata di `fase2_accessibilita.py` ha riempito. Tre comuni esclusi da uno stadio
  della Fase 2 per una ragione nostra, in un punto in cui nessuno aveva guardato;
- in sei comuni già codificati (Bologna, Carbonia, Savona, Siena, Venezia, Vibo
  Valentia) **22 celle requisito passano da `zero` a `da giudicare`**: con più testo
  estratto, il requisito e l'etichetta del gruppo ora coesistono su qualche pagina.
  A Savona sono sette requisiti su otto, fino a 15 pagine certe.

Lo screening dichiara che dove non c'è coesistenza il codice è **0 senza bisogno di
un lettore**: se il testo era incompleto, quegli zeri sarebbero stati nostri e non
del comune. **Ho controllato, e non lo sono.** Delle 22 celle, 9 erano già
codificate 1 o `nr`, e tutte e 13 quelle codificate 0 portano un motivo sostanziale
che cita un passo letto e il test che fallisce (Test A del §6.1, §6.2, oppure il
§7.2 sul senso geografico di «prossimità» e «presidio»). Nessuna dice «nessuna
coesistenza». I codificatori hanno letto i piani invece di fidarsi del filtro, ed
è la ragione per cui questo episodio non invalida nulla.

Resta vero che le **percentuali dello screening** cambiano — celle senza bisogno di
lettore dal 20,6% al 17,0% — ma sono una misura di quanto lavoro il filtro
risparmia, non una misura sui comuni.

## Come si usa questo registro

Nel paper, la sezione sui metodi può dirlo in una riga: gli strumenti di raccolta sono stati
verificati con lo stesso scrupolo dei dati, e i difetti trovati sono pubblici. In una
ricerca che conta su `robots.txt` rispettati e su link che reggono fra un anno, è parte
della validità del risultato, non una confessione.

### 6. Un `git pull` ha sovrascritto il registro in silenzio

Il 18/10 la passata locale di `snapshot.py` era terminata e aveva scritto
`snapshot/_stato.csv` **con gli hash delle copie salvate**. Un `git pull` successivo,
che portava la versione prodotta in cloud dello stesso file, l'ha **sovrascritta senza
alcun avviso**.

Il meccanismo: la `.gitignore` di allora escludeva l'intera cartella `snapshot/`, quindi
quel file era *ignorato*. **Git considera i file ignorati sacrificabili e li sovrascrive
durante un checkout senza chiedere.** Se fosse stato un normale file non tracciato, git si
sarebbe fermato con `would be overwritten by merge`. L'output del pull diceva
`create mode 100644 snapshot/_stato.csv` — indistinguibile dalla creazione di un file nuovo.

*Perché è recuperabile:* il pull ha toccato solo `_stato.csv`. Le copie e gli `_index.csv`
per comune erano intatti, e contengono le stesse colonne, hash compresi.

*Cura:* `scripts/snapshot.py --ricostruisci-stato` riassembla il registro dagli indici per
comune, senza una sola richiesta ai server. E la `.gitignore` ora traccia `_stato.csv`, il
che rende il file protetto: da qui in avanti git segnalerebbe il conflitto invece di
scrivere sopra.

*Lezione generale:* **un file ignorato non è un file al sicuro.** Ciò che conta come prova
va tracciato, oppure tenuto fuori dalla cartella di lavoro di git.

*Da dichiarare:* questo difetto l'ho causato io, dando un'istruzione (`git pull`) senza
considerare che un file ignorato nella cartella di destinazione sarebbe stato sacrificato.

### 7. «Escluso da robots.txt» comprendeva «non siamo riusciti a leggere robots.txt»

Il registro di raggiungibilità contava **97 URL esclusi da `robots.txt`, il 26%**, e
`log/raggiungibilita.md` li presentava come un fatto sull'accessibilità automatica dei
documenti comunali, degno di un paragrafo del paper.

Leggendo il campo `nota` invece del solo codice, i 97 sono **tre cose diverse**: 20
esclusioni vere (`Disallow: /`), 56 fallimenti nel *leggere* il `robots.txt` (34 URLError,
22 HTTP 403) e 21 `robots.txt` rotti del comune (18 serviti come pagina HTML, 3 errori 500).

**L'esclusione vera è il 5%, non il 26%.**

La prova che i 56 sono nostri: la passata eseguita **in locale** ha salvato **280 copie**,
più dei 271 URL che dal cloud eravamo riusciti anche solo a interrogare. Quegli host
rispondono normalmente a un computer qualsiasi; non rispondevano al nostro proxy.

*La regola operativa era giusta — in dubbio non si interroga — ma il resoconto no.*
Presentava come un fatto sui comuni ciò che in maggioranza era un limite del nostro
ambiente: esattamente **R11**, la regola che questo progetto ha scritto per non commettere
questo errore, violata nel riportare invece che nel codificare.

*Lezione generale:* **un codice di esito che aggrega cause diverse mente, anche quando ogni
singola riga è corretta.** Il dato stava nel campo `nota` fin dall'inizio: nessuno lo aveva
letto. È la seconda volta in un giorno — dopo il tasso di decadimento — e **entrambe le
volte l'errore andava nella direzione che rafforza la tesi del paper**. Non è un caso: è il
verso in cui un ricercatore non controlla.

### 8. Il riepilogo ripeteva l'errore della voce 7, e un ritentativo poteva impoverire il registro

Due difetti trovati nell'output della seconda passata di ritentativo, **dentro il codice
appena corretto per la voce 7**.

**(a) La riga di riepilogo affermava un'esclusione che non c'era.** Stampava «5 URL non
interrogati perché il `robots.txt` dell'host **esclude** il nostro agente» mentre il campo
`nota` delle stesse righe diceva `robots.txt non raggiungibile (URLError)`. È esattamente la
confusione della voce 7 — causa diversa, stessa etichetta — ripetuta nel resoconto da chi
l'aveva appena diagnosticata.
*Cura:* il riepilogo distingue ora `[ESCLUSI]` (scelta del comune) da
`[ROBOTS ILLEGGIBILE]` (causa da accertare, forse nostra).

**(b) Un secondo tentativo poteva sostituire un esito informativo con uno meno
informativo.** A **Rimini** la prima passata aveva raggiunto i cinque URL (`http=0`,
`TimeoutError`: sappiamo che l'host ha accettato la connessione e non ha risposto in tempo);
la seconda non è riuscita nemmeno a leggere il `robots.txt`, quindi `http=robots`. La fusione
sostituiva e basta, e il registro finiva per dire «bloccato da robots» di un host che invece
avevamo interrogato.
*Cura:* quando il nuovo esito differisce dal vecchio, la `nota` conserva il precedente
(`[1o tentativo: http=0 TimeoutError]`). Nessuna regola di precedenza inventata: si
conservano entrambi e decide chi legge.

**(c)** Su una passata parziale la percentuale «NON più 200» è priva di senso, perché il
denominatore sono i soli URL già falliti: dirà sempre una cifra alta (qui il 71%). Ora si
stampa il conteggio con il denominatore esplicito, non il tasso.

*Lezione generale:* **l'etichetta di un esito va riletta ogni volta che si tocca il codice
che la produce.** Due delle otto voci di questo registro sono la stessa confusione fra «il
comune ci esclude» e «non siamo riusciti a verificare», e la seconda è comparsa nella
correzione della prima.

### 9. Il filtro dei ritentativi trattava «robots» come un esito unico

Terza comparsa della stessa confusione, in un terzo punto del codice.

`--riprova-falliti` selezionava le righe con `http not in ('200', 'robots')`. Ma `robots` non
è un esito unico: comprende sia l'**esclusione vera** (definitiva: la si chiude con un
browser, non ritentando) sia il **`robots.txt` illeggibile** (transitorio: va ritentato come
qualunque altro fallimento).

*Caso d'origine:* i **cinque URL di Rimini**. Nella prima passata erano `http=0`
(`TimeoutError`); nella seconda il `robots.txt` dell'host non era raggiungibile, quindi sono
diventati `robots` — e da quel momento **il filtro ha smesso di ritentarli**, pur non essendo
mai stati esclusi da nessuno. Nel terzo giro lo script annuncia «Ritento 5 URL» e Rimini non
compare.

*Cura:* il filtro considera definitivo solo `200` e `escluso da robots`.

*Lezione generale:* **lo stesso difetto va cercato in ogni punto che legge quel valore.** Le
voci 7, 8 e 9 sono la stessa confusione in tre luoghi diversi — il resoconto scritto, la riga
di riepilogo, il filtro di selezione — e ogni correzione ne ha scoperto un'altra più avanti.
Correggere l'occorrenza che si è vista non basta: bisogna cercare chi altro legge quel campo.

### 10. La nostra regola era più severa dello standard, e il costo era 40 URL

Non un difetto di codice ma di **calibrazione**, e con un effetto misurabile sui risultati.

La regola «in dubbio non si interroga» rifiutava di procedere ogni volta che il `robots.txt`
non era leggibile: 403, 500, file servito come pagina HTML, errore di rete. L'**RFC 9309**,
che codifica il protocollo robots, distingue invece i casi:

| Stato del `robots.txt` | RFC 9309 | noi, prima |
|---|---|---|
| 4xx — «unavailable» | il crawler **può** accedere | rifiutavamo |
| 5xx — «unreachable» | divieto completo | rifiutavamo ✓ |
| servito come HTML | nessuna regola valida → nessuna restrizione | rifiutavamo |
| errore di rete | irraggiungibile → divieto | rifiutavamo ✓ |

**Il costo:** 44 URL non verificati, di cui una quarantina solo per la nostra severità. Fra
questi i 403 dei bucket S3 e dei CDN — comportamento ordinario dell'infrastruttura, non una
scelta del comune — e i `robots.txt` serviti come pagina HTML dai CMS comunali.

Rifiutare in quei casi **inventa un divieto che il comune non ha espresso**, ed è il gemello
di R11: come non si attribuisce al comune un ostacolo nostro, non gli si attribuisce una
restrizione che non ha posto.

*Cura:* `scripts/audit_robots.py` allineato all'RFC. Il 429 resta un rifiuto — è una
richiesta di rallentare, non un permesso. Il divieto vero, `Disallow: /`, è intatto:
verificato con un test che un robots vuoto consente e che `Disallow: /` blocca.

⚠️ *Da confermare prima della pubblicazione:* l'interpretazione dell'RFC qui sopra viene da
fonti che lo citano, non dal testo IETF originale. Va verificata su
[datatracker.ietf.org/doc/rfc9309](https://datatracker.ietf.org/doc/rfc9309) prima di
comparire nei metodi del paper.

### 11. 131 file su 600 non sono PDF, e li stavamo per attribuire ai comuni

Lo Stadio 4 ha scaricato 600 file. **131 non sono PDF**: gusci HTML di SPA, pagine di
YouTube, viewer di Google Drive, salvati con estensione `.pdf`. La firma e' inequivocabile —
i 17 file di **La Spezia** pesano tutti fra 411.310 e 411.450 byte, cioe' la stessa pagina
con nomi diversi. La Spezia usa Plone/Volto, e il codebook ha la ricetta al §7
(`/++api++/`, `/@@download/file`): lo scarico non l'ha applicata.

**`scarica.py` se n'era accorto** e aveva scritto `formato = non_pdf` nel manifest. Li ha
salvati lo stesso, e `fase2_accessibilita.py` li ha poi letti come PDF ottenendo
`PdfStreamError`.

⚠️ **Il rischio era di pubblicarli come documenti rotti dei comuni.** La prima passata
diceva «437 PDF analizzati, 402 leggibili, 35 con errore», e quei 35 sembravano un dato
sulla qualita' della pubblicazione comunale. Sono invece un difetto del nostro scarico: **R11
un'altra volta**, su una misura che sarebbe finita nel paper.

Comuni piu' colpiti: Taranto 23 (tutti da `taranto.infoalert365.it`), La Spezia 17,
Forli' 11, Rimini 11, Trento 10 (video YouTube), Reggio nell'Emilia 9.

*Cura:* `fase2_accessibilita.py` riconosce i non-PDF **dai primi byte** — non dal manifest,
cosi' il controllo vale anche per file arrivati per altre vie — e li conta a parte, con
un'etichetta che dice di chi e' il difetto. Il riepilogo ora distingue tre esiti: PDF
leggibili, PDF illeggibili (dato sul comune), file che non sono PDF (scarico da rifare).

*Lezione generale:* **un'estensione non e' un formato**, e un controllo che esiste a monte
(`formato = non_pdf` nel manifest) non serve a niente se chi sta a valle non lo legge. Lo
Stadio 4 sapeva, la Fase 2 no.

### 12. L'estensione decideva l'analisi, e l'analisi ignorava 280 pagine che avevamo

Due domande dell'utente — «anche lo script che scaricava ha questi errori?» e «l'analisi
viene fatta solo sui PDF o anche sulle pagine HTML?» — hanno scoperto che il problema era
piu' a monte e piu' largo di quanto la voce 11 avesse accertato.

**(a) `scarica.py` battezza `.pdf` tutto cio' che non si dichiara altrimenti.** La funzione
`estensione()` ha `default='.pdf'`, e sui portali moderni l'URL quasi mai porta
un'estensione. Lo script poi ispeziona il contenuto, capisce che non e' un PDF, scrive
`formato = non_pdf` nel manifest — **e lascia il file con quel nome**. Il nome mente, e la
verita' sta in una colonna che nessuno a valle leggeva. Inoltre lo Stadio 4 **non applica le
ricette di piattaforma** che il codebook documenta al §7 (`/++api++/` e `/@@download/file`
per Plone, gli URL S3 per Municipium, `content/contents` per MyPortal), che esistono
esattamente per non prendere il guscio al posto del documento.

**(b) L'analisi cercava `*.pdf`,** quindi saltava in silenzio **21 `.zip` e un `.xls`** —
probabilmente documenti veri dentro un archivio — e, soprattutto, non guardava
`snapshot/`, dove la passata di R7 aveva salvato **280 pagine HTML con hash**. Sono le
fonti citate come prova, e per un comune che pubblica il piano *come pagina web* contengono
il documento stesso. Le avevamo archiviate il giorno prima e non le stavamo leggendo.

*Cura:* l'analisi non cerca piu' per estensione. Prende **tutti i file** e lascia decidere al
contenuto, escludendo solo i nostri indici; e `--cartella snapshot` ora funziona.

**(c) E una terza, trovata collaudando:** eseguire su `snapshot` sovrascriveva i risultati di
`piani`. E' lo stesso difetto che `coerenza.py` aveva avuto, con la stessa cura — una
funzione `out_per()` che da' a ogni cartella i propri file.

*Lezione generale:* **il formato di un file non sta nel suo nome**, e un perimetro deciso
dall'estensione decide anche che cosa non vedrai mai. Qui ha escluso per settimane un corpus
che avevamo gia' in casa.

### 13. La passata su `snapshot` ha sovrascritto quella su `piani`

La correzione della voce 12(c) — la funzione `out_per()` che da' a ogni cartella i propri
file di uscita — era stata committata, ma **non era ancora arrivata sulla macchina che
eseguiva**. Le due passate sono state lanciate su una versione precedente, dove il nome dei
file di uscita era fisso: la seconda ha sovrascritto la prima e **un'ora di elaborazione su
437 documenti e' andata persa in silenzio**.

Nessun errore, nessun avviso: i file c'erano, e solo guardando i nomi al loro interno
(`04_www.comune.genova.it-…`, la convenzione degli snapshot di R7) si capiva che il
contenuto non era quello atteso.

*Responsabilita':* avevo indicato il `git pull` nei comandi, ma non ho verificato che la
correzione fosse arrivata prima che la passata partisse. Una correzione committata non e'
una correzione applicata.

*Cura:* lo script ora **si ferma** se i file di uscita della cartella richiesta contengono
risultati che sembrano venire da un'altra cartella, e dice che cosa spostare. E' la stessa
forma di guardia che `affidabilita.py` ha per non rigenerare un file congelato.

*Lezione generale:* **il lavoro lungo va protetto dal lavoro corto.** Una passata di un'ora
non deve poter essere cancellata da una di trenta secondi senza che nessuno se ne accorga —
e meno che mai in silenzio.

### 14. Lo stesso difetto di robots.txt, per la terza volta, in una ricerca bibliografica

Una delle tre ricerche delegate del 18/10 ha dichiarato spontaneamente una violazione del
protocollo: ha interrogato `link.springer.com/article/…` **mettendo il recupero di
`robots.txt` e quello della pagina nello stesso comando**, cioè senza valutare il robots
*prima* di interrogare l'host. Quel `robots.txt` dispone `Disallow: /` con un elenco chiuso
di `Allow:` che **non comprende `/article/`**: l'accesso era escluso.

L'agente ha **eliminato il file acquisito** e ha ricavato l'abstract dall'API Crossref, che
è consentita. Conseguenza sostanziale registrata in
`bibliografia/comunicazione_e_accessibilita.md`: le cifre del corpo di quell'articolo **non
vanno usate** finché non sono recuperate per via consentita — il testo è CC-BY, quindi una
copia aperta è ottenibile.

⚠️ **È la terza comparsa dello stesso difetto in questo progetto**, dopo `scarica.py` e
`snapshot.py` (voce 2). Non è una svista individuale: è la forma in cui l'errore si
presenta sempre — **il controllo e l'azione nello stesso gesto**, dove il controllo non ha
modo di fermare l'azione.

*Nota positiva, e vale la pena dirlo:* l'agente ha dichiarato la violazione senza che
nessuno gliela chiedesse, ha cancellato il materiale e ha indicato quali dati non usare. È
il comportamento che il protocollo chiede quando l'errore è già avvenuto.

*Lezione generale:* **verificare e agire devono essere due passi separati nel tempo**, non
due comandi nella stessa riga. Finché la verifica può essere eseguita *insieme* all'azione,
prima o poi lo sarà.

### 15. Il lessico di ricerca veniva dal senso comune, non dalla norma

Due termini della lista — `vulnerabil*` e `accessibil*` — facevano da soli **il 49% del
carico di lettura** (2.160 pagine su 4.379) e **nessuno dei due parla di persone**: nei
piani di protezione civile il primo significa vulnerabilità sismica degli edifici, il
secondo raggiungibilità stradale.

Il codebook l'aveva **già accertato** al §7, sul caso Ancona: «*le due sole parole che
sembrano pertinenti significano altro: `vulnerabilità` è una proprietà strutturale degli
edifici, `accessibilità` è la raggiungibilità stradale*». La lista dei termini, scritta
dopo, ci è cascata comunque.

**E c'era un secondo indizio che non ho raccolto**: il D.Lgs 1/2018, art. 18, parla di
«persone in condizioni di **fragilità sociale** e con disabilità» e per le persone **non
usa mai «vulnerabilità»**. Il vocabolario della norma diceva già quale parola cercare. La
correzione terminologica sull'abstract (vedi `bibliografia/quadro_normativo.md`) e questo
difetto sono **la stessa scoperta da due lati**, e non me ne ero accorto.

*Cura:* i due termini spostati in un gruppo `ambigui_da_disambiguare` — continuano a essere
contati, perché qualche occorrenza sociale c'è, ma non inquinano il gruppo della fragilità
né il totale. Il carico scende da 4.379 a **2.219 pagine**.

*Nessuna passata da rifare:* il conteggio è già per singolo termine, quindi la
riclassificazione si applica ai dati esistenti. È il vantaggio della correzione della voce
precedente.

*Lezione generale:* **in una ricerca su un oggetto normato, i termini di ricerca si
ricavano dal testo della norma.** Il senso comune sceglie le parole che *noi* useremmo, non
quelle che l'oggetto usa — e quando le due divergono, si misura il rumore.

### 16. Il lessico era solo generico: un piano che dice «persone sorde» era invisibile

*Trovato il 18/10/2026, su domanda di Massimiliano: «non sarebbe il caso di inserire tipi
specifici di disabilità nella ricerca come ciechi, non vedenti, sordi ecc?»*

La sonda cercava `disabil*`, `fragil*`, `non autosufficien*`, `portator* di handicap`,
`invalid*`, `diversamente abil*`: **tutti termini generici**. Due conseguenze, e la seconda
è peggiore della prima.

**(a) Mancato recupero.** Un piano che scrive «persone sorde», «non vedenti», «mobilità
ridotta» senza mai scrivere «disabilità» non compariva nella sonda, e le sue pagine non
entravano nel carico di lettura. Il conteggio dei formati accessibili — LIS 2, braille 2,
CAA 0 — è un **limite inferiore** anche per questa ragione, non solo per le scansioni.

**(b) La distinzione che la norma impone non era misurabile.** Le Indicazioni 2025 elencano
i tipi di disabilità **in modo chiuso**, due volte (§2.1 fra le condizioni da considerare,
§2.2 fra le informazioni di base da acquisire), e **a ciascun tipo attaccano la misura che
gli serve**: sms e avvisi testuali per le persone sorde, segnale sonoro riconoscibile per le
persone cieche, LIS/CAA/easy-to-read per disabilità cognitiva e sensoriale, figure di
prossimità per la disabilità intellettiva, trasporto senza barriere e servizi igienici
accessibili per la disabilità motoria, elettromedicali e farmaci salvavita per le condizioni
che richiedono supporto sanitario. Con solo `disabil*` **un piano che nomina i cinque tipi
uno per uno era indistinguibile da uno che scrive «i disabili» e chiude la questione** — che
è esattamente la differenza fra conformarsi alla norma e citarla.

*Cura:* cinque gruppi nuovi (`tipo_motoria`, `tipo_uditiva`, `tipo_visiva`,
`tipo_intellettiva`, `tipo_sanitaria`), un gruppo `misure_per_tipo` con le misure che la
norma associa a ciascuno, e un gruppo `lessico_datato`. Il report produce l'incrocio
**«nomina il gruppo» × «gli dà il canale»**, che è il numeratore senza il quale «LIS: 2
comuni» non si interpreta.

*La tassonomia non è nostra*, ed è la differenza con la voce 15: è stata ricavata
interrogando il **testo ufficiale** delle Indicazioni, non la memoria. I pattern trovano nel
testo della norma tutti e cinque i tipi; sette frasi-trappola prese dai piani
(«motopompa», «vicolo cieco», «impatto visivo», «segnale uditivo della sirena») danno zero
falsi positivi.

*Prudenza dichiarata, in direzione del sotto-conteggio (R9):* `motor*`, `visiv*` e `udit*`
da soli, in un piano di protezione civile, sono motopompe, impatto visivo e sirene: si
richiede il composto con `disabilità / difficoltà / deficit / menomazione / minorazione`.
`ciec*` da solo prende «vicolo cieco»: si accettano solo `ciechi`, `cieche`, `cecità`,
**perdendo «il cieco» al singolare**. E «segnale uditivo» non è contato come misura per le
persone cieche, perché nei piani è la sirena. Si manca qualche caso vero per non contarne
uno falso.

*Costa una passata intera*, l'ultima: vedi la cache della voce 17.

### 17. Le pagine da leggere erano contate più volte, e la cache non esisteva

*Trovato lo stesso giorno, scrivendo la correzione precedente.*

Il totale «pagine da leggere» era `sum(pagine_distinte)` **sulle coppie (file, termine)**:
una pagina che contiene «disabili» e «anziani» veniva contata **due volte**, una che
contiene cinque termini cinque volte. Non era quindi un numero di pagine: era un numero di
coppie pagina-termine. Sul corpus di prova la somma ingenua dà 11 dove le pagine distinte
sono 4 — **un fattore 2,75**. Le cifre «4.379» e «2.219 pagine» pubblicate in
`fase2/RISULTATI_accessibilita.md` sono quindi **sovrastime**, e l'aggiunta dei termini per
tipo avrebbe peggiorato l'errore invece di scoprirlo.

Questo errore gonfia il lavoro che resta, non la tesi — ma è lo stesso meccanismo: una
somma che sembra un conteggio e non lo è.

*Cura:* `conta_termini()` restituisce anche gli **insiemi** di pagine per gruppo; il totale
è l'unione, contata una volta per file, e finisce in due colonne nuove di
`accessibilita.csv` (`pagine_persone`, `pagine_pertinenti`). Il report dichiara entrambi i
numeri e dice espressamente che la colonna per termine **non si somma**.

*E la cura del costo.* L'estrazione del testo è tutto il tempo di questo script — ore, su
600 documenti — mentre il conteggio dei termini costa secondi. Finché le due cose stavano
insieme, **cambiare un termine significava rileggere ventimila pagine di PDF per ricontare
parole su un testo immutato**: è accaduto tre volte in due giorni. Ora il testo estratto si
tiene in `fase2/_cache/` (non versionata, si ricrea da `piani/`): la prima passata dopo
questa modifica costa come le altre, **le successive durano minuti**, e un'esecuzione
interrotta riprende da dove era invece di ricominciare — che è anche la cura del danno della
voce 13.

*Un difetto nel difetto, trovato dalla prova end-to-end:* la prima versione costruiva il
percorso della cache con `relpath(path, BASE)`, e per un documento fuori dall'albero del
progetto quel relativo comincia con `..`: la cache **veniva scritta fuori** da
`fase2/_cache`, creando `/home/user/tmp/...` in silenzio. È il difetto 13 un'altra volta —
scrivere dove non si crede di scrivere — e aggirava anche `.gitignore`. Corretto con
appiattimento sotto `_fuori/` e una verifica di contenimento. **Trovato perché la prova
end-to-end c'è stata**, non perché il codice fosse giusto.

### 18. Il messaggio finale diceva di aver scritto file che non aveva scritto

*Trovato il 18/10/2026, a valle di un falso allarme che ho dato io.*

Lo script scrive un file per cartella — `accessibilita.csv` per `piani/`,
`accessibilita_snapshot.csv` per `snapshot/` — ma il messaggio finale aveva i nomi **scritti
fissi**: diceva sempre «*Scritti in …/fase2: accessibilita.csv, termini.csv, _sonda.md*»,
anche quando scriveva i file con il suffisso. Non diceva nemmeno quale cartella aveva
misurato.

**Conseguenza reale.** Massimiliano ha lanciato le due passate che il RUNBOOK prescrive e mi
ha riportato l'ultimo riepilogo — 195 pagine — credendo, come diceva il messaggio, che fosse
quello dei piani. Io ho dedotto che il numero fosse **impossibile** (l'unione non può essere
minore del termine più diffuso, 574) e ho sollevato l'allarme su un difetto nei dati che non
c'era. Le cifre giuste erano due: **1.540 pagine per `piani/`**, 195 per le pagine HTML
archiviate, dove un file è una pagina.

L'allarme non è stato inutile — il vincolo aritmetico ha funzionato, e senza quel controllo
avremmo pubblicato 195 come carico dei piani — ma **il tempo che è costato è colpa di un
output che mentiva su che cosa aveva fatto.** In un progetto dove il messaggio dello script è
spesso l'unica cosa che l'operatore vede, è un difetto di misura, non di cosmesi.

*Cura:* i nomi si chiedono a `out_per()`, e il riepilogo stampa anche la cartella misurata.

### 19. L'incrocio tipo × misura si accontentava della coincidenza, e gonfiava il risultato

*Trovato nello stesso scambio, leggendo i conteggi veri.*

La tabella «nomina il gruppo × gli dà il canale» della voce 16 contava i due fatti **a
livello di comune**: bastava che da qualche parte nei documenti comparisse il gruppo e da
qualche altra parte la misura. Sui dati veri `\bsms\b` compare su **450 pagine**, e nei
piani di protezione civile «SMS» è quasi sempre l'allertamento generico alla cittadinanza.

Quindi un comune che nomina le persone sorde a pagina 12 e gli SMS a pagina 300, per ragioni
del tutto scollegate, risultava **aver dato il canale al gruppo uditivo**. È lo stesso
difetto di `vulnerabil*` da un'altra porta: una parola che significa altro, contata come se
significasse quel che ci serve. E **gonfiava nella direzione che fa comodo alla tesi del
recepimento**, quindi è della specie peggiore.

Il testo della norma dice esattamente dove sta il legame: «*invio di sms o avvisi testuali
**alle persone** con disabilità uditiva/sorde*». La misura conta se è **legata al gruppo**.

*Cura:* l'incrocio si fa sulla **compresenza nella stessa pagina** — il legame più debole
verificabile senza leggere. Il conteggio largo resta in una seconda colonna, dichiarata
inaffidabile all'insù, perché serve a una cosa sola: misurare quanto il risultato si sarebbe
gonfiato. **Nel paper va la colonna stretta.**

*Verificato su un caso costruito apposta:* un comune che nomina le persone sorde a pagina 1
e gli SMS a pagina 3 entra nella colonna larga e **non** in quella stretta.

*Nessuna passata lunga da rifare:* è la prima volta che la cache paga. Il ricalcolo dura
minuti.

### 20. La riga «sanitaria» dell'incrocio si confermava da sola

*Trovato il 18/10/2026, controllando i primi numeri veri dell'incrocio.*

Nella tabella tipo × misura le cinque righe davano 2, 1, 3, 1 e **26** comuni. Il 26 non era
un risultato: `elettromedical*` e `salvavita` erano stati messi **sia** fra i termini che
identificano il gruppo «condizioni che richiedono supporto sanitario o tecnologico» **sia**
fra le misure che a quel gruppo spettano. «Nomina il gruppo» e «gli dà il canale» erano le
**stesse parole**, quindi l'intersezione non poteva che essere piena. 26 su 31.

Il controllo che l'ha fatto emergere è elementare e andava fatto prima di guardare i
risultati: **i termini del gruppo e quelli della misura non devono intersecarsi.** Le altre
quattro righe sono pulite — verificate una per una.

*Cura:* i due termini restano contati, ma solo dal lato in cui li mette la norma —
«*assicurare la fornitura e/o il funzionamento di apparecchiature elettromedicali*» è la
misura, non la condizione. Nel gruppo restano le condizioni: patologie con effetti
invalidanti, malattie croniche, dialisi, ossigenoterapia.

*Reperto emerso dal controllo:* **`continuità terapeutica` compare in zero comuni** — ed è
uno dei quattro obiettivi del decreto (§5.2 del codebook di Fase 2). Da verificare dopo la
correzione della voce 21, che potrebbe averlo nascosto.

### 21. Tutti i termini composti erano sotto-contati: lo spazio letterale e l'a capo

*Trovato tirando il filo dello zero di `continuità terapeutica`.*

Diversi pattern contenevano uno **spazio letterale**: `lingua dei segni`, `comunicazione
aumentativa`, `specifiche necessità`, `rete di prossimità`, `easy to read`, `continuità
terapeutica`, `portatori di handicap`. Ma nel testo estratto da un PDF l'a capo cade dove
capita, e la sillabazione spezza le parole a fine riga: «*specifiche↵necessità*» e
«*conti-↵nuità terapeutica*» **non si trovano** cercando con uno spazio.

Ogni termine composto era quindi sotto-contato, in misura che dipende dall'impaginazione del
documento — cioè **in modo non uniforme fra comuni**, il che è peggio di un errore costante.
Fra i termini colpiti c'è `specifiche necessità`, che è il titolo stesso dell'atto di cui
misuriamo l'attuazione.

*Cura:* la normalizzazione si fa **sul testo, una volta, prima di cercare**, non pattern per
pattern: si toglie la sillabazione di fine riga e si riduce ogni sequenza di spazi a uno.
Correggere i pattern uno per uno avrebbe lasciato il difetto in agguato per il prossimo
termine composto che qualcuno aggiunge.

*Fatto in `conta_termini` e non in `analizza`, di proposito:* nella cache il testo resta
grezzo, così cambiare la normalizzazione non costa una riestrazione.

*Verificato su cinque casi costruiti apposta*, fra cui uno con sillabazione: tutti e cinque
ora si trovano.

*Avvertenza sulle cifre già pubblicate:* le occorrenze dei termini composti nelle versioni
precedenti di `fase2/RISULTATI_accessibilita.md` — fra cui «`specifiche necessità` compare
56 volte in 20 file» e i conteggi di LIS, CAA e easy-to-read — sono **limiti inferiori per
un motivo in più di quelli già dichiarati**.

### 22. Cinque pattern difettosi, trovati da un controllo che doveva esistere dall'inizio

*Trovati il 18/10/2026, dopo che Massimiliano ha fatto notare che era la **quinta** passata
che gli facevo rifare.*

Aveva ragione, e il conto è questo: cinque passate su `piani/`, di cui la prima e la seconda
dovute a scoperte legittime (i file non-PDF, le pagine HTML ignorate) e **tre a sviste mie**,
tutte trovate guardando i numeri usciti invece che lo strumento. Il difetto di metodo è uno
solo: **si validava dopo l'esecuzione**, cioè si pagava una passata per ogni svista.

Il più indifendibile è la voce 21: la mattina stessa, per leggere il testo delle Indicazioni,
avevo scritto tre righe che toglievano la sillabazione e normalizzavano gli spazi — perché so
che un PDF spezza le parole a fine riga. Poi ho scritto i pattern dello strumento vero con
gli spazi letterali. **La cosa giusta fatta nello script usa-e-getta e non in quello che
produce i numeri del paper.**

*Cura:* `scripts/fase2_autotest.py`, da eseguire **prima** di ogni passata. Dura meno di un
secondo, non tocca nessun PDF, lavora su frasi costruite apposta, e verifica sette
invarianti: ogni pattern ha una frase che deve trovarlo; la trova anche spezzata da un a capo
o da una sillabazione; nessuna frase-trappola produce falsi positivi; gruppo e misura non si
intersecano (voce 20); i pattern citati esistono; i gruppi nominati esistono; nessun pattern
è ripetuto. Il RUNBOOK lo mette come cancello, come `coerenza.py` lo è per i dati.

**Al primo avvio ha trovato cinque difetti veri**, due dei quali non avevo visto rileggendo i
77 pattern a mano:

| | |
|---|---|
| `paraples\w*`, `tetraples\w*` | **non corrispondevano a nulla**: in italiano è *paraplegia*, non «paraplessia». Due pattern morti dalla nascita, il cui zero avremmo letto come un dato sui comuni |
| `minor\w+ (?:di eta\|…)` | senza accento: non ha mai trovato «minori di **età**» |
| `segnal\w*\s+(?:luminos\|visiv)\w*` | prendeva «**segnaletica** luminosa» e «segnaletica verticale» — segnaletica **stradale**, che nei piani abbonda — contandola come allarme accessibile per le persone sorde |
| `invalid\w*` | prendeva «la delibera è stata **invalidata**» e «patologie **invalidanti**»: lessico amministrativo e clinico, contato come persone con disabilità |
| `salvavita` | prendeva «**interruttore** salvavita», cioè il differenziale del quadro elettrico |

I primi due **sotto**-contavano, gli altri tre **sopra**-contavano, e due dei tre
sopra-contavano proprio sulle righe che il paper userà: il canale per le persone sorde e
quello per chi ha bisogno di supporto sanitario.

*Lezione generale, e vale oltre questo script:* **un controllo che si può scrivere prima di
eseguire va scritto prima di eseguire.** Il costo di `fase2_autotest.py` è stato un'ora; il
costo di non averlo scritto è stato tre passate e la pazienza di chi le ha lanciate.

### 23. Un riferimento morto non dà errore: dà uno zero, e lo zero sembra un risultato

*Trovato il 18/10/2026 controllando se le tre previsioni fatte sulla passata si erano
avverate. Due su tre no, e una delle due aveva questa causa.*

La voce 22 ha corretto `invalid\w*` in `invalid(?:[oiae]\b|it[àa]\w*)` e
`portator\w+ di handicap` in `portator\w+\s+di\s+handicap` dentro `TERMINI`. Ma il
conteggio del **lessico datato**, nel generatore del report, cercava quei due termini
**citandoli a mano con i nomi vecchi**:

```python
for p_ in (r'portator\w+ di handicap', r'invalid\w*', r'diversamente abil\w*'):
    datati |= com_term.get(p_, set())
```

Un `dict.get` su una chiave che non esiste più non solleva nulla: restituisce l'insieme
vuoto. La riga «**Lessico datato: 19 comuni su 72**» della passata del 18/10 è quindi
**sbagliata per difetto** — mancano tutti i comuni che scrivono «portatori di handicap» e
«invalidi», e la passata precedente ne contava 30.

**È la forma più insidiosa di difetto che questo progetto abbia incontrato**, e vale la pena
nominarla: un riferimento rotto a un pattern **non fallisce, impoverisce**. Non c'è
eccezione, non c'è riga rossa; c'è un numero più piccolo, plausibile, che si legge come un
dato sui comuni. È R11 nella sua forma peggiore — un difetto nostro che si traveste da
reperto.

*Perché il controllo della voce 22 non l'ha preso:* verificava i riferimenti di
`TIPO_MISURA`, che è una struttura dichiarata, ma non i pattern **scritti a mano dentro il
codice del report**. Il controllo era giusto e il suo perimetro no.

*Cura:* i pattern citati fuori da `TERMINI` non si scrivono più a mano. Si dichiarano in
`RIFERIMENTI_ESTERNI`, e `fase2_autotest.py` verifica che ciascuno esista ancora; la verifica
legge il registro, quindi un riferimento nuovo è coperto appena lo si dichiara.
*Verificato per regressione:* inserendo un riferimento fasullo, il controllo lo segnala.

*Le altre due previsioni mancate non erano difetti*, ed è giusto metterlo a verbale:
`uditiva` «da qualche parte nel comune» è rimasta a 17 nonostante la rimozione delle
«segnaletiche luminose» perché quei comuni erano già dentro grazie a `sms`; e «solo lessico
generico» è rimasto 19 perché i comuni che scrivono «invalidi» scrivono anche «disabili».
Previsioni sbagliate, dati giusti.

### 24. La famiglia (3) non ha una causa sola, e la divergenza dei conteggi non era deduplica

*Trovato il 19/10/2026 diagnosticando i sette comuni della famiglia (3) del RUNBOOK §2
prima di toccare `scarica.py`. Due affermazioni che il RUNBOOK dava per probabili sono
risultate false, e una delle due avrebbe indirizzato male la correzione.*

**(a) «Probabile deduplica per hash»: no, è il `genere`.** Il RUNBOOK avvertiva che il
manifest conta i tentativi e `piani/` i file conservati, e divergono molto — Taranto 23 → 1,
Rimini 11 → 5, Trento 12 → 3 — ipotizzando una deduplica per hash. **Non esiste alcuna
deduplica:** `pubblica()` copia tutto ciò che trova nello staging, e a Rimini cinque file
con hash identico (66.841 byte ciascuno) sono stati pubblicati tutti e cinque. La causa è
che il manifest contiene `piano` **e** `materiale` in un'unica tabella, mentre
`piani/<Comune>/` ospita solo i `piano`: Taranto 23 = 1 piano + 22 materiali, Rimini
11 = 5 + 6, Trento 12 = 3 + 9. Verificato su tutti i casi, la somma chiude sempre.
*Perché conta:* l'ipotesi della deduplica suggeriva un difetto nel nostro scarico. Non
c'era. Contare i file di un comune richiede di filtrare per `genere`, e chi non lo fa
sottostima i tentativi o sovrastima le perdite.

**(b) I sette comuni hanno tre cause diverse, e solo due sono i difetti (a)(b)(c).**

| comuni | file di piano | causa accertata |
|---|---|---|
| La Spezia, Reggio nell'Emilia | 21 | guscio Plone 6/Volto. `robots.txt` **consente**: recuperabili con la ricetta del §7 |
| Rimini | 5 | **nessun URL di file nei dati**: i cinque record di `piano_file_elenco` puntano tutti alla *stessa* pagina Drupal. Non è un difetto di `scarica.py` |
| Rieti, Lecce, Barletta, Taranto | 8 | il comune pubblica su **Google Drive**, e il `robots.txt` di Google vieta ogni endpoint di download |

**Su (b) prima riga — la ricetta funziona e non va indovinata.** Verificato con richieste
di solo intervallo (`Range: bytes=0-511`), robots verificato prima:
`…/piano-di-protezione-civile.pdf/@@download/file` su La Spezia restituisce `206`,
`application/pdf`, `%PDF-1.7`, 12.111.257 byte. Su Reggio nell'Emilia lo stesso percorso dà
**404**, perché il campo del file si chiama `file_principale` e non `file`. Il nome del campo
**non si tira a indovinare**: il guscio HTML che abbiamo già scaricato contiene l'`href`
giusto — `@@download/file` in tutti e 17 i gusci della Spezia, `@@download/file_principale`
in tutti e 4 quelli di Reggio. La ricetta robusta è quindi *leggere il guscio e seguire il
suo link di download*, non codificare i nomi dei campi; `/++api++/<percorso>` restituisce lo
stesso dato in JSON (4.692 byte su La Spezia) e serve da conferma di piattaforma.

**Su (b) terza riga — Google Drive è `robots_blocco`, e non si aggira.** `robots.txt` di
`drive.google.com` dichiara `Allow: /file` e `Disallow: /`: la pagina
`/file/d/<id>/view` che i comuni pubblicano è consentita, ma restituisce **il viewer**, e
tutti gli endpoint che restituiscono i byte sono esclusi — `/uc` e `/drive-viewer/` su
`drive.google.com`, e `drive.usercontent.google.com` ha `Disallow: /` secco. Anche
`docs.google.com` lo stesso. **Non esiste una via conforme**: la ricetta
`uc?export=download&id=` che si trova in giro è esattamente ciò che quel `robots.txt`
vieta, e prenderla dal host dei contenuti sarebbe l'aggiramento che il §6 proibisce.
⚠️ **E non è un ostacolo dei nostri strumenti: R11 non si applica.** Non è un limite di
rete né dell'ambiente — è la conseguenza del **canale di pubblicazione che il comune ha
scelto**. Un piano di emergenza comunale depositato su un servizio commerciale che esclude
il recupero automatico è un fatto sulla reperibilità di quel piano, ed è un dato. Questi
quattro comuni vanno dove il RUNBOOK §5 manda gli otto bloccati da robots: **revisione
umana**, perché una persona che apre il viewer col proprio browser non è un crawler.

**(c) E un avvertimento sul difetto (c) prima di correggerlo.** Mettere in quarantena tutto
ciò che è marcato `non_pdf` **butterebbe via documenti veri**: i 22 materiali di Taranto, e
quelli di Lecce e Barletta, sono pagine HTML di `infoalert365.it` — schede di autoprotezione,
fra cui «Assistenza ai disabili», «Disabile cognitivo», «Disabile motorio», «Disabile
sensoriale», cioè esattamente il materiale che la ricerca misura. `robots.txt` le consente.
Sono HTML perché il comune le pubblica in HTML, e la voce 12 ha già stabilito che un piano
pubblicato in HTML **non è un errore**. Il discriminante corretto non è «non è un PDF» ma
**«è il documento o è il guscio che ne fa le veci»**: un guscio di SPA, un viewer, una
pagina di cookie wall vanno in quarantena; una pagina di contenuto va salvata `.html` e
analizzata come HTML. Separare i due casi con «formato ≠ pdf» sarebbe la voce 12(b) con il
segno invertito — un perimetro deciso dall'estensione che stavolta scarta invece di
includere.

*Lezione generale:* **una famiglia di sintomi non è una famiglia di cause.** I sette comuni
condividono il sintomo «file conservati, nessuno leggibile» e si sono rivelati tre problemi
che richiedono tre interventi diversi — una ricetta di piattaforma, una ricerca di fonte
(Stadio 2), e una revisione umana. Averli raggruppati per sintomo nel RUNBOOK era utile per
contarli e sarebbe stato sbagliato per ripararli: una correzione di `scarica.py` ne recupera
21 file su 34, e sugli altri 13 non può nulla.

### 25. I tre difetti di `scarica.py` corretti, e quattro trovati correggendoli

*19/10/2026. La correzione dei difetti (a), (b) e (c) della voce 11 ha richiesto di
collaudare il discriminante prima di spendere una passata, come la voce 22 prescrive. Il
collaudo ha trovato un difetto nel discriminante stesso, e la passata ne ha scoperti altri
tre nel codice che le sta intorno.*

**Che cosa è stato corretto.**

- **(a) le ricette di piattaforma.** `scarica.py` ora riconosce il guscio e segue il link di
  download che il guscio stesso dichiara. Il nome del campo **non è codificato a mano**:
  è `file` alla Spezia e `file_principale` a Reggio nell'Emilia, dove `/@@download/file`
  risponde 404, e un elenco scritto a mano avrebbe sbagliato il secondo caso. Un solo
  ritentativo, e il suo URL passa per `robots.txt` come qualunque altro — il riscatto non è
  una scorciatoia al protocollo.
- **(b) `estensione()` non ha più un default.** Il formato lo decide il contenuto ricevuto
  (`formato_vero()`), e ciò che non si riconosce resta `.bin` con famiglia `ignoto`, quindi
  si vede. Il nome del file porta l'estensione del formato **vero**.
- **(c) la quarantena**, in `<staging>/quarantena/`, che `--pubblica` non tocca.

**Esito della passata**, su La Spezia, Reggio nell'Emilia e **Parma** — il terzo non era
nella famiglia (3) del RUNBOOK e usa la stessa piattaforma: **42 URL, 42 PDF veri, 0 in
quarantena, 27 recuperati dalla ricetta**. I 21 file di piano che la voce 24 dava per
recuperabili sono diventati 42 file fra piani e materiali, perché anche i materiali
divulgativi di Reggio e di Parma erano gusci: i cinque opuscoli «Più pronti più sicuri»
tradotti in russo, arabo e cinese sono documenti veri, e non li avevamo.

#### I quattro difetti trovati correggendo

**(d) Il mio discriminante quarantenava una pagina di contenuto.** La prima versione
cercava i marcatori dei viewer **nel corpo** della pagina. Ha messo in quarantena la scheda
«Come comportarsi in caso di alluvione» di Rimini — 8.063 caratteri di contenuto vero —
soltanto perché incorpora un video di YouTube. *Cura:* il discriminante è l'**host**
dell'URL, non un marcatore nel corpo: è la pagina *del servizio* che non è il documento,
mentre una pagina di contenuto che incorpora un player resta contenuto.

**(e) Il campione troncato gonfiava il testo visibile.** La misura del testo girava sui
primi 400 KB, e il taglio spezzava uno `<script>` a metà: il regex dei blocchi bilanciati
non lo riconosceva più e il **codice JavaScript veniva contato come testo**. Dieci pagine di
YouTube da 178-236 caratteri passavano così per contenuto. *Cura:* si lavora su tutto il
corpo e si scarta anche l'ultimo blocco non chiuso. ⚠️ È la forma della voce 23: nessun
errore, un numero più grande e plausibile.

**(f) `--comune` cancellava il manifest degli altri 108.** `scrivi_csv(MANIFEST, …)`
riscriveva il manifest generale con le sole righe della passata: con `--comune` lo avrebbe
ridotto da 600 righe a quelle di un comune, **in silenzio**. *Cura:* una passata parziale
scrive `_manifest_parziale.csv` e dichiara di non aver toccato il manifest generale, che
resta il prodotto di una passata completa e solo di quella.

**(g) `--pubblica` pubblicava i residui di una passata precedente.** Lo staging sopravvive
alle passate, e `--pubblica` copiava tutto ciò che vi trovava: a fronte di 42 file trattati
ne ha pubblicati **595**, i 553 restanti essendo il residuo del 18/10 — gusci compresi.
**È il meccanismo con cui i 131 gusci della voce 11 sono arrivati in `piani/`**, e la
correzione (c) da sola non lo chiudeva. *Cura:* si pubblica solo ciò di cui il manifest
della passata corrente risponde con `esito = pubblicato`. Nessuna riga, nessuna
pubblicazione.

#### Due cose accertate e non risolte, che non sono difetti nostri

**Il `robots.txt` di Venezia non è deterministico.** `www.comune.venezia.it/robots.txt`
serve **due file diversi** a richieste identiche — 976 byte e 3.553 byte, alternati, tre
volte ciascuno su sei tentativi a un secondo di distanza. La variante lunga contiene
`Disallow: /sites/comune.venezia.it/files/*`, la corta no, e i 7 file di piano di Venezia
che abbiamo in `piani/` stanno esattamente sotto quel percorso. Per questo `audit_robots.py`
li dà **non conformi** e la verifica diretta rifatta due minuti dopo li dà conformi: non è
un bug del nostro codice, è l'host che risponde in due modi.
⚠️ **Due conseguenze, e nessuna si decide da sola.** La prima: la regola di `permesso()` —
«in dubbio non si scarica» — applicata a un host che si contraddice porta alla variante
restrittiva, quindi alla rimozione dei 7 file, come fu per i 12 di Macerata; e Venezia
esce dalla Fase 2, portando il tetto da 91 a 90. La seconda: `audit_robots.py` emette un
verdetto che dipende da **quale variante gli è capitata**, e su un host non deterministico
dovrebbe dire «variabile» invece di «non conforme». Entrambe restano aperte.
⚠️ E un `robots.txt` che si contraddice **è a sua volta un dato sulla reperibilità**: un
crawler conforme ottiene un permesso diverso a ogni richiesta.

**`statistiche.py` pubblicherebbe un nostro difetto come un dato sui comuni.** Rigenerando
`log/statistiche.md` compare una tabella «Formato tecnico dei documenti scaricati» che
elenca `non_pdf 131, 22%` accanto a `pdf_scansione` e `pdf_testo`, sotto la frase «una
scansione è inaccessibile a uno screen reader». Ma `non_pdf` non è un formato in cui un
comune pubblica: è il nostro scarico che ha preso il guscio. **R11 di nuovo**, e stavolta in
una tabella destinata al paper. Il file **non è stato committato**. Prima della prossima
rigenerazione `statistiche.py` deve contare le sole righe con `esito = pubblicato` e
riportare la quarantena a parte.

*Lezione generale:* **correggere un difetto ne scopre altri nel codice che gli sta
intorno.** I tre difetti della voce 11 erano nello scarico; il meccanismo che li faceva
arrivare fino a `piani/` e fino a una tabella del paper stava altrove — in `--pubblica`, in
`--comune`, in `statistiche.py` — e nessuno dei tre sarebbe emerso leggendo il codice dello
scarico. Sono emersi eseguendolo e controllando i numeri che produce.

### 26. La passata completa: due difetti ancora, e le famiglie (1) e (2) ridiagnosticate

*19/10/2026, passata completa su 676 URL con il codice corretto. Le somme chiudono:
676 = 593 trattati + 51 esclusi da `robots.txt` + 12 con `robots.txt` non verificabile
+ 12 oltre il tetto per file + 8 errori di rete.*

**Esito:** 593 righe, **564 documenti conservati**, 19 in quarantena, 10 duplicati,
27 riscattati dalla ricetta Plone. `non_pdf` non esiste più come categoria: i formati sono
412 `pdf_testo`, 59 pagine HTML di contenuto, 41 scansioni, 30 `pdf_incerto`, 20 archivi,
2 documenti non-PDF. I **113 file superati** della passata del 18/10 — fra cui i gusci
salvati con nome `.pdf` — sono stati **spostati** in `piani/_superati/` e
`materiali/_superati/`, non cancellati: l'operazione resta reversibile e i byte restano
come reperto. `audit_robots.py` dà **0 non conformi**, dove stamattina erano 7.

#### Due difetti trovati dalla passata

**(h) Sei documenti di Lecco finivano sullo stesso nome e si sovrascrivevano.** Il
contatore `_NN` si applicava ai soli `piano`, e `camel()` tronca il titolo a 40 caratteri:
i sei opuscoli «Norme di comportamento del cittadino in caso di…» di Lecco collassavano su
`Lecco_2024_NormeDiComportamentoDelCittadinoInCasoDi.pdf`, e **ne sopravviveva uno**.
Cinque documenti distinti perduti in silenzio — e **c'erano anche nella passata del 18/10**,
che infatti ha 600 righe di manifest e 595 percorsi distinti. È una seconda causa, del
tutto indipendente, della divergenza fra manifest e `piani/` che la voce 24 aveva attribuito
al `genere`: il `genere` la spiegava quasi tutta, non tutta.
*Cura:* un guardiano di unicità al momento della scrittura — se il percorso è già assegnato
si aggiunge `_02`, `_03`. Vale per ogni genere e per ogni causa di collisione, e non cambia
i nomi dove collisione non c'è. Lecco ri-scaricato: i sei opuscoli ci sono tutti.

**(i) `--pubblica` dava la precedenza al manifest parziale, e ha pubblicato 42 file su 564.**
Difetto mio, introdotto stamattina con la correzione (g): la regola «il parziale vince»
non sa quale passata sia l'ultima, e il parziale della passata sui tre comuni Plone era
rimasto sul disco. *Cura:* fra i due manifest vince il più **recente**, e `--pubblica` lo
dichiara con la data. ⚠️ Nessun danno al dato — i file mancanti non erano pubblicati, non
erano pubblicati di sbagliato — ma è la terza volta in una giornata che un criterio di
precedenza fisso si rivela sbagliato appena esistono due passate.

**E uno strumento nuovo, `--integra`.** L'alternativa era peggiore in due modi opposti:
lasciare che `--comune` riscrivesse il manifest generale (difetto f), o rifare una passata
completa su 87 host per correggere i file di un comune solo. `--integra` sostituisce nel
manifest generale le righe dei comuni ri-trattati, e stampa i conteggi prima e dopo —
`593 righe -> 593 (12 sostituite da 12 nuove)`. Un merge che non si può verificare non vale
più di una sovrascrittura.

#### Venezia: il protocollo ha deciso da sé

La passata ha interrogato `www.comune.venezia.it/robots.txt` e ha pescato la **variante
restrittiva** (voce 25), che esclude `/sites/comune.venezia.it/files/*`: ha rifiutato tutti
e 7 i file di piano, e `piani/Venezia/` ora ne conserva zero — i 7 sono fra i 113 superati.
Non è stata una decisione presa a mano: è `permesso()` che applica «in dubbio non si
scarica». ⚠️ **La conseguenza sul denominatore resta però una decisione da prendere:**
Venezia non ha più documenti di piano e per la Fase 2 è fuori, portando il tetto da 91 a
**90**. E resta vero che un `robots.txt` non deterministico è **a sua volta un dato sulla
reperibilità**: un crawler conforme ottiene un permesso diverso a ogni richiesta.

#### Le famiglie (1) e (2) del RUNBOOK §2 vanno riscritte

La diagnosi della voce 24 aveva già mostrato che la famiglia (3) non aveva una causa sola.
La passata completa fa lo stesso alle altre due, e stavolta la causa non è mai «non c'erano
URL»:

**Famiglia (2), i cinque «tentati ma nessun file conservato».** Ora hanno tutti dei
documenti — ma **solo materiali, zero piani**: Ancona 2 flyer, Firenze 5 opuscoli di
rischio, Cosenza 1 guida, L'Aquila una pagina di campagna, Pescara una «Sintesi Piano
Emergenziale» in HTML. Per la Fase 1 è un guadagno (i materiali valorizzano `lis`, `caa`,
`easy_to_read`); per la Fase 2, che misura il contenuto del piano, **il piano manca
ancora**. La causa è una sola e la conosciamo: **il tetto di 40 MB per file.**

**Il tetto di 40 MB è l'ostacolo rimasto più grande, ed è nostro.** Dodici file lo hanno
superato in questa passata: **Foggia 110 MB, Reggio di Calabria 64, Bari 57,7, Como 47,8,
Ancona 47,5, Ragusa 41,3**, più Treviso e cinque file di Pesaro. ⚠️ **Fra questi, Bari e
Foggia stanno nella famiglia (1)**, dove il RUNBOOK scrive «non c'erano URL da cui
scaricare»: ce n'erano, e il piano è stato censito e non scaricato per una nostra politica.
Il tetto nasce da una ragione vera — «oltre 40 MB un PDF non è un testo da analizzare ma
una raccolta di tavole», e un file di Treviso pesava 321 MB — ma a 47 MB quella ragione non
regge più: il piano di Ancona è plausibilmente un piano. **Per R11 un piano non acquisito
per una nostra soglia non è un piano non pubblicato**, e finché la soglia resta dov'è quei
comuni non si possono dichiarare fuori.

**Famiglia (1), gli altri.** Quattro sono **esclusi da `robots.txt`**, non privi di URL:
**Torino 16 URL, Alessandria 14, Macerata 12, Novara 1**. Per il codebook è un ostacolo del
comune e un dato sulla sua reperibilità, non un limite nostro: vanno dove il RUNBOOK §5
manda gli otto bloccati da robots, in **revisione umana**, non allo Stadio 2. **Vibo
Valentia** è un caso a sé e probabilmente a un carattere di distanza: l'unico URL registrato
è un `/@@download/file_principale` che risponde 404, ed è un percorso Plone — alla Spezia il
campo si chiama `file`, e la voce 24 ha accertato che il nome del campo varia fra
installazioni. Da riprovare leggendo il guscio, come fa ora il riscatto.

**E una terza ricetta da applicare: Municipium.** Le tre pagine «Depliant sul rischio
alluvione / incendio boschivo / industriale» di **Savona** sono state conservate come
contenuto HTML — e fanno bene a esserlo, hanno 3.261 caratteri di testo — ma **contengono il
link S3 al PDF vero** (`municipium-images-production.s3-eu-west-1.amazonaws.com/s3/…`), che
è esattamente la ricetta Municipium del codebook §7. Il riscatto non è scattato perché
quelle pagine non sono gusci secondo nessuna delle tre regole. ⚠️ **E qui la regola non si
scrive da sola:** «segui l'unico link a un documento che la pagina contiene» funziona per
Savona e **sbaglierebbe** su Rimini, la cui pagina di piano linka
`logo-comune-rimini.pdf`. Decidere quale link di una pagina *è* il documento è una scelta
di misura, non un dettaglio di implementazione, e va decisa prima di essere codificata.

*Lezione generale:* **una famiglia definita dal sintomo si disfa appena la si guarda, e si
disfa due volte.** Il RUNBOOK divideva i 25 comuni mancanti in tre famiglie per causa; delle
tre, nessuna aveva la causa che le era attribuita. Non era un errore di chi le ha scritte —
erano le cause plausibili con i dati di ieri. È un errore solo se le famiglie si usano per
pianificare il lavoro senza ridiagnosticarle quando lo strumento cambia.

### 27. Il tetto alzato a 150 MB: sei piani recuperati, e che cosa erano davvero i file grossi

*19/10/2026. Il tetto per singolo file passa da 40 a 150 MB, e gli otto comuni che lo
superavano vengono ri-scaricati. La motivazione del cambio è nel codice accanto alla
costante, perché è lì che serve a chi la rileggerà.*

**Esito:** 67 URL, 0 in quarantena, manifest da 593 a **603 righe**, `audit_robots.py`
**0 non conformi e 0 indeterminati** su 603 file e 90 host. **76 comuni hanno ora almeno un
documento di piano conservato** — la Fase 2 ne misurava 72 — e di questi **70 hanno almeno
un PDF con testo estraibile**.

**Ma «oltre il tetto» non significava una cosa sola, e va detto file per file.** Il vecchio
tetto nascondeva quattro situazioni diverse sotto la stessa riga di log:

| comune | che cos'era | che cosa è |
|---|---|---|
| **Ancona** 47,5 MB | `pdf_testo` | il piano, leggibile. Recuperato |
| **Como** 47,8 MB | `pdf_testo` | «Relazione Tecnica Principale». Recuperato |
| **Ragusa** 41,3 MB | `pdf_testo` | schede delle aree di attesa. Recuperato |
| **Foggia** 110 MB | `pdf_testo` | ⚠️ il titolo dice **«bozza pubblicata»** |
| **Bari** 57,7 MB | `pdf_scansione` | il piano **è una scansione**: serve OCR |
| **Reggio di Calabria** 64 MB | `archivio` | uno ZIP di schede, da estrarre |
| **Pesaro** 5 file, 40-91 MB | `archivio` | ZIP di allegati, da estrarre |
| **Treviso** 60,9 MB | `pdf_testo` | ⚠️ `ALL2-3-4-TAV_MICROZONAZ_SISMICA`: **è cartografia** |

Tre conseguenze, nessuna delle quali si chiude alzando una soglia:

**(l) Il filtro delle cartografie manca `TAV_` e `microzonaz`.** `RE_CARTOGRAFIA` cerca
`tav\.`, `tavola`, `tavole` — e non riconosce `TAV_MICROZONAZ_SISMICA`, cioè la stessa
parola con un separatore diverso. **È la voce 21 un'altra volta** («lo spazio letterale e
l'a capo»): un pattern che intende una parola e ne cattura una sola scrittura. Il file da
60,9 MB di Treviso è perciò in `piani/` come documento di piano, e la Fase 2 lo conterà fra
i documenti del piano di Treviso. ⚠️ **Non ho corretto il regex**, e la ragione è di
perimetro: aggiungere termini al filtro cambia che cosa si scarica e che cosa si censisce
**per tutti e 109 i comuni**, e il manifest diventerebbe incoerente con il filtro che lo ha
prodotto. Una modifica al filtro si applica alla prossima passata completa, non a metà
corpus. Nel frattempo il caso è noto e circoscritto a un file.

**(m) Il tetto per comune, 300 MB, ha morso su Pesaro.** Due archivi — «Allegati Rischio
Idrogeologico parte 1B» e «parte 2» — sono stati saltati con «tetto 300 MB raggiunto». È
una **seconda soglia con una sua motivazione**, e non l'ho alzata da sola: Pesaro resta
incompleto e lo dichiara il log. Per R11 vale lo stesso ragionamento del tetto per file —
un allegato non acquisito per una nostra soglia non è un allegato non pubblicato.

**(n) Ventiquattro archivi ZIP sono documenti che abbiamo e non possiamo leggere.** Il
manifest li marca `archivio` e il log dice «da estrarre prima dell'analisi». Finché non si
estraggono, per la Fase 2 non esistono — e fra loro c'è l'intero corpo degli allegati di
Pesaro e le schede di Reggio di Calabria. ⚠️ **Conviene estrarli prima** della passata di
`fase2_accessibilita.py`, non dopo: il RUNBOOK avverte che quella passata «costa come le
precedenti ed è l'ultima che costa», e spenderla su un corpus incompleto significa
spenderla due volte.

**E due reperti da non perdere.** Il piano di **Bari** è una scansione da 57,7 MB: per la
Fase 2 è un dato forte in sé — un piano di emergenza illeggibile a uno screen reader — e va
nella lista dell'OCR accanto a Napoli, Fermo, Novara e Trieste. Il piano di **Foggia** si
intitola «PPC Popolazione Foggia - Dicembre 2025 (bozza pubblicata)»: se è una bozza,
**R6-bis** è in gioco — adottato non è approvato — e `piano_anno` di Foggia va verificato
sull'atto, non sul file.

*Lezione generale:* **una soglia è una misura su di noi che si traveste da misura su di
loro.** I 40 MB non erano un errore quando sono stati scelti: erano una politica ragionevole
contro le raccolte di tavole. Diventano un difetto nel momento in cui il loro effetto —
«questo comune non ha un piano scaricabile» — viene letto come un fatto sul comune. Ed è
successo: Bari e Foggia erano contati fra i comuni «senza URL da cui scaricare».

### 28. Gli archivi estratti, e il perimetro che li avrebbe resi invisibili

*19/10/2026. L'estrazione dei 24 archivi ha trovato due cose prima di cominciare e una
terza che avrebbe sprecato la passata lunga di Fase 2.*

**(o) Tre «archivi» erano documenti Office.** `Allegato 1C Valutazione aree emergenza`,
`Allegato 5.3` e `Allegato 6.2 Messaggi alla popolazione in emergenza` di **Ragusa** sono
un `.xlsx` e due `.docx`, e li avevamo classificati `.zip` da estrarre. La causa è un
limite del mio `formato_vero` di stamattina: un OOXML **è** uno ZIP, e il riconoscimento si
fidava del `Content-Type` per distinguerli — che su quel server non lo dichiara.
*Cura:* `dentro_il_contenitore()` guarda l'indice dello ZIP: `[Content_Types].xml` più un
ramo `word/`, `xl/` o `ppt/` identificano un OOXML, il membro `mimetype` un OpenDocument.
Si guarda dentro invece di fidarsi dell'intestazione — che è la regola di tutta la
giornata, applicata un livello più in basso. I tre file sono stati rinominati; gli archivi
veri sono **21**, non 24.

**(p) Ventisei file dentro gli archivi di Pesaro sono `.p7m`**, cioè PDF avvolti in una
firma CAdES. **Non li ho sbustati**, e la ragione è esplicita: tirare fuori il documento
richiede di interpretare l'ASN.1 della busta, e l'alternativa scorciatoia — cercare `%PDF`
e tagliare all'ultimo `%%EOF` — è il tipo di euristica che tronca un documento **senza
dire niente**. Si registrano come `p7m_firmato` e si dichiarano. ⚠️ Per la maggior parte
degli allegati di Pesaro esiste il `.pdf` in chiaro accanto al `.p7m`; **non** per
«ALLEGATI GENERALI DI PIANO», che contiene tre `.p7m` e nessun PDF: quella parte del piano
di Pesaro resta illeggibile finché non si decide come sbustarla.

**Esito dell'estrazione:** **120 file**, nessun membro rifiutato per percorso ostile,
manifest da 603 a **723 righe**. 34 `pdf_testo`, 12 scansioni, 9 `pdf_incerto`, 39
documenti Office, 26 `.p7m`. Per comune: **Forlì 63** — che la famiglia (4) del RUNBOOK
dava a «2 file leggibili su 12», e i cui allegati erano tutti dentro archivi — Pesaro 49,
Caserta 7, Reggio di Calabria 1. Gli archivi si aprono ciascuno in una cartella propria
`<archivio>_estratto/`, e ogni membro con percorso assoluto, lettera di unità o `..` è
rifiutato invece di essere normalizzato: un percorso ostile non si corregge, si respinge.

**(q) E il difetto che avrebbe sprecato la passata: il perimetro dei file.**
`fase2_accessibilita.py` elencava i documenti con
`glob.glob(os.path.join(cartella, '*', '*'))`, cioè **esattamente due livelli**. I 120 file
appena estratti stanno al terzo, in `piani/<Comune>/<archivio>_estratto/`: la passata li
avrebbe **saltati in silenzio**, avrebbe stampato «N file analizzati» e il numero sarebbe
sembrato giusto. Avremmo estratto gli archivi per niente, e lo avremmo scoperto confrontando
i conteggi, se a qualcuno fosse venuto in mente di confrontarli.

⚠️ **E la correzione ovvia era a sua volta sbagliata.** Una discesa ricorsiva ingenua
rimette nell'analisi `piani/_superati/`, dove stanno i 113 file della passata rotta del
18/10, **gusci compresi**: attribuirebbe ai comuni dei PDF malformati che sono nostri, cioè
la voce 11 un'altra volta. Il perimetro corretto scende a qualunque profondità **e pota le
cartelle di servizio per nome**.

*Cura:* l'elenco è ora una funzione sola, `elenca_documenti()`, e
**`fase2_autotest.py` la verifica su un albero finto** — un documento al secondo livello,
due al terzo e al quarto dentro `_estratto`, più un indice, un file in `_superati` e uno in
`_cache` che non devono comparire. *Verificato per regressione in entrambi i modi di
rompersi:* togliendo `_superati` dalla potatura il controllo segnala il file di troppo,
tornando al glob a due livelli segnala i tre mancanti.

*Lezione generale:* **un perimetro non si accorge di essere diventato stretto.** La voce 12
aveva già corretto un perimetro deciso dall'estensione, e la cura — «si prendono tutti i
file e decide il contenuto» — era giusta e si applicava a *quali* file, non a *dove*
cercarli. La profondità è rimasta a due livelli ed è diventata sbagliata il giorno in cui
abbiamo creato una sottocartella. Il controllo non esisteva perché il perimetro non aveva
mai sbagliato: ora esiste, e la prossima volta che la struttura delle cartelle cambia il
cancello lo dice prima della passata invece che dopo.

### 29. La passata di Fase 2 sul corpus corretto, e due colonne che dicono due cose

*19/10/2026. Tre passate — `piani`, `materiali`, `snapshot` — sul corpus ricostruito.
552 + 142 + 324 file. `snapshot` è stato letto per intero dalla cache: 324 su 324, nessuna
riestrazione.*

**Esito sui piani:** 552 file di 76 comuni, **461 leggibili**. Dei 461: **50% con una
struttura di tag** (230 sì, 231 no), **52% con la lingua dichiarata**, **36% con un titolo
nei metadati**; 403 con testo estraibile, **39 scansioni**, 19 parziali.
⚠️ Il 50% di taggati conferma l'avvertenza del RUNBOOK: era 51% sul corpus rotto, è 50% su
quello giusto, e resta **piatto** — un dato così stabile misura quale software ha generato
il file, non una scelta di accessibilità. Va riportato come «hanno una struttura di tag».

**Sui materiali:** 142 file di 51 comuni, 73% taggati, 61% con lingua, 65% con titolo, e
**37 scansioni su 142**. ⚠️ Un materiale divulgativo che è una scansione è il caso peggiore
del dataset: è pensato per i cittadini ed è illeggibile da uno screen reader.

**Il lavoro che resta da leggere**, che è la misura vera del costo della codifica di
contenuto: **1.792 pagine distinte** sui piani (2.285 comprese misure, formati e
procedure), 62 sui materiali, 182 sugli snapshot.

#### (r) Novantuno file che lo strumento non sa leggere, e il nome dell'errore lo dice

`non_pdf_sconosciuto: né PDF né HTML, formato da accertare`, 91 righe. Non è un difetto
nascosto — lo strumento lo dichiara, ed è esattamente il comportamento giusto — ma va
scomposto, perché le tre cause chiedono tre cose diverse:

- **21 archivi ZIP**: sono i contenitori, e il loro contenuto è già stato estratto e
  analizzato a parte. Per lo strumento sono un formato ignoto; in realtà sono **ridondanti**.
  Andrebbero esclusi dal perimetro, non accertati;
- **26 `.p7m`**: PDF sotto firma CAdES (voce 28), da sbustare o da dichiarare;
- **~44 documenti Office**, `.doc`, `.xls`, `.docx`, `.ods`, usciti dagli archivi di Forlì e
  Caserta. `.docx` e `.xlsx` sono leggibili con poco (sono ZIP di XML); `.doc` e `.xls`
  legacy no.

#### (s) Due colonne della stessa tabella misurano due cose diverse

**`pdf_taggato` su una riga HTML significa «ha intestazioni»**, non «ha una
`/StructTreeRoot`»: la riga 330 dello script assegna `si` se `RE_INTEST` trova
un'intestazione nel testo HTML. È la scelta giusta — per un lettore di schermo gli
equivalenti sono quelli — ma **il nome della colonna è lo stesso**, e nella passata su
`snapshot` le due misure convivono: 208 righe HTML e 116 PDF. ⚠️ **La percentuale
aggregata del 74% su `snapshot` non significa niente**, perché somma due grandezze sotto
un'etichetta sola. Le due passate su `piani` e `materiali` sono invece quasi tutte PDF e la
cifra regge. *Da fare:* o due colonne con due nomi, o una colonna in più che dica quale
misura è stata applicata. Non l'ho cambiato perché cambia lo schema dei CSV di uscita e i
numeri già citati.

**E in `accessibilita_snapshot.csv` la colonna `comune` contiene l'id_comune**, mentre
`id_comune` è vuota — perché le cartelle di `snapshot/` sono nominate per id e non per
nome. Chi unisse quel CSV al censimento sul campo `comune` non troverebbe nulla, o peggio
troverebbe corrispondenze sbagliate.

*Lezione generale:* **i difetti di oggi non sono più nei dati, sono nei nomi.** Le prime
ventotto voci di questo registro riguardano file sbagliati, numeri sbagliati, perimetri
sbagliati. Queste due riguardano due colonne che contengono il dato giusto sotto
un'etichetta che ne promette un altro — e sono il tipo di difetto che non si vede eseguendo
lo strumento, perché lo strumento funziona: si vede solo leggendo che cosa significa la
colonna e confrontandolo con come la si sta usando.

### 30. La cache non sapeva che lo strumento era cambiato, e Vibo Valentia è protetto

*19/10/2026, ripulendo il perimetro della Fase 2 e riprovando Vibo Valentia.*

#### Vibo Valentia non è recuperabile, e non è un difetto nostro

L'unico URL registrato è un `/@@download/file_principale` che risponde 404, e la voce 26
ipotizzava il nome del campo sbagliato — alla Spezia si chiama `file`. **Verificato: non è
quello.** La pagina Plone genitrice risponde `200` e il suo testo dice:

> «Non autorizzato. You are not authorized to access this resource. Stai provando ad
> accedere ad una risorsa protetta, per favore accedi al sito.»

Il documento esiste come oggetto Plone e **non è pubblico**; il 404 sull'endpoint di
download è il modo in cui Plone nasconde un contenuto protetto. Non si tenta alcuna
autenticazione. ⚠️ **È un dato sulla reperibilità del piano, non un limite dei nostri
strumenti:** il comune pubblica la pagina del piano e tiene il documento dietro un
controllo di accesso. Va trattato come i sei `attestato_non_pubblicato` — esiste, non è
consultabile — e non come un ritentativo da rifare. Nel manifest Vibo Valentia ha **zero
righe**, quindi nessun dato è da correggere.

⚠️ **E una pagina di «non autorizzato» non è un guscio secondo nessuna delle tre regole
del discriminante** (voce 24): ha 852 caratteri di testo, l'URL non annuncia un documento e
l'host non è un viewer. Se un giorno un URL del genere finisse in
`piano_file_elenco`, verrebbe conservata come contenuto. Non ho aggiunto una regola a
parole chiave — «non autorizzato», «accesso negato» — perché cercare frasi nel testo di una
pagina è fragile e un piano può citarle: **che cosa conti come «il comune non lo pubblica»
e che cosa come «abbiamo preso una pagina di servizio» è una scelta di misura**, e va
decisa prima di essere codificata.

#### (t) La cache si invalidava sul file, non su chi aveva estratto

Il difetto più insidioso della giornata. Aggiungendo la lettura dei `.docx` e `.xlsx`, i
file non erano cambiati — era cambiato il **codice** — e `leggi_cache()` legava la validità
a dimensione e data del documento. La passata ha risposto:

```
531 file su 531 letti dalla cache del testo: nessuna riestrazione.
Pagine distinte da leggere: 1792
```

**Il codice nuovo non è girato**, e il numero identico a prima si leggeva come una
conferma. È la forma della voce 23 — nessun errore, nessuna riga rossa, un dato plausibile
— aggravata dal fatto che qui il numero *non cambiando* sembrava dire «non c'era niente da
guadagnare», mentre diceva «non ho guardato».

*Cura:* ogni voce di cache porta il **tag dell'estrattore** che l'ha prodotta —
`pdf/1`, `html/1`, `ooxml/1`, `p7m/1`, `archivio/1`, `ignoto/1` — e si invalida se
l'estrattore che competerebbe a quel file oggi non è quello marcato. Si alza il numero
quando cambia *come* si estrae da un formato, e **si invalidano solo le voci di quel
formato**: non serve rifare la passata lunga per una modifica che tocca 44 file. Le voci
scritte prima di questa correzione, prive di marcatura, restano valide solo per `pdf/1` e
`html/1`, che sono gli estrattori non toccati.

*Effetto reale:* rifatta la passata, **1.793 pagine da leggere invece di 1.792**. Un
documento Office in più contiene lessico della disabilità. Un guadagno minuscolo — e il
punto non è la sua dimensione: è che senza la correzione non avremmo saputo se fosse
minuscolo o grande.

#### (u) E un'etichetta che mandava a cercare il difetto dove non era

`Numeri-telefonici-rubrica-diga-Ridracoli.ods`, uscito da un archivio di Forlì, veniva
dichiarato `archivio_non_estratto: lanciare scripts/estrai.py` — su un file che non ha
niente da estrarre. `ooxml_tipo()` riconosceva gli OOXML e non gli OpenDocument, mentre
`scarica.dentro_il_contenitore()` li riconosceva: **la stessa domanda con due risposte
diverse in due script.** Ora l'ODF è riconosciuto e letto: 10.115 caratteri di testo.

#### Che cosa resta illeggibile, e perché

| | n | perché |
|---|---|---|
| `.doc` legacy, un `.xls` | **38** | contenitori OLE2 binari: servono `olefile`/`antiword`, non bastano gli strumenti standard. Sono la «Modulistica fac-simile» di Forlì, cioè moduli, non testo di piano |
| `.p7m` | 26 | buste CAdES, voce 28 |
| `html_povero` nei materiali | 30 | sotto i 3.000 caratteri, causa **da accertare** |

⚠️ **Due soglie rispondono a due domande diverse, e vanno citate come tali.** `scarica.py`
usa 300 caratteri per decidere *se la pagina è il documento o il suo guscio*;
`fase2_accessibilita.py` usa 3.000 per decidere *se c'è abbastanza testo da analizzare*.
Una pagina di 1.800 caratteri è quindi «contenuto» per il primo e «povera» per il secondo,
e **non è una contraddizione**: è il motivo per cui 30 materiali conservati non entrano
nelle misure di contenuto. Chi leggesse i due numeri come la stessa grandezza concluderebbe
che uno dei due script sbaglia.

*Lezione generale:* **una cache è una promessa che niente è cambiato, e non sa che cosa
sia "niente".** Era legata al documento perché il documento era l'unica cosa che si pensava
potesse cambiare. Dal momento in cui lo strumento è diventato la cosa che cambia più spesso
— sette volte in due giorni — la promessa era falsa e nessuno l'avrebbe saputo, perché una
cache che risponde di sì non lascia traccia.

### 31. Avevo detto che il piano di Bari era una scansione. Non lo è

*19/10/2026. Errore mio, scritto nel RUNBOOK §4, nella voce 27 e detto all'utente.
Corretto in tutti e tre i posti.*

Il piano di Bari ha **1.379 pagine, 1.287.571 caratteri estraibili, 933 caratteri per
pagina**, `testo_estraibile = si`. L'avevo dato per una scansione da 57,7 MB da mandare
all'OCR accanto a Napoli, Fermo, Novara e Trieste.

**La causa:** mi sono fidato della colonna `formato` del manifest, che viene da
`pdf_tipo()` di `scarica.py`. Quella funzione è un'euristica dichiarata — cerca `/Font` e
gli operatori di testo nei flussi non compressi — e legge **solo i primi 3 MB**. Su un PDF
da 57,7 MB può non incontrare alcun font e dedurne una scansione.

⚠️ **E non è un caso isolato: le due misure discordano su 46 file su 531**, in entrambe le
direzioni, e la direzione conferma la causa:

- **25 file**: `scarica` dice scansione, `fase2` dice testo estraibile. Sono **i grandi** —
  Bari 57,7 MB, Belluno 26,4, Bologna 20,9, Ragusa 20,2, Frosinone 11,4, Trento 10,2: il
  campione di 3 MB non arriva ai font;
- **21 file**: `scarica` dice testo, `fase2` dice scansione. Sono quasi tutti **monopagina**
  — tavole e planimetrie dove un `/Font` c'è (il cartiglio) ma il corpo non ha testo.

La misura valida è quella di `fase2_accessibilita.py`, che apre il documento con `pypdf` e
conta i caratteri realmente estratti. `pdf_tipo()` resta utile come etichetta rapida durante
lo scarico, **e non va usata per affermare nulla**.

*Conseguenza concreta, trovata cercandola:* `statistiche.py` costruiva la tabella «Formato
tecnico dei documenti acquisiti» proprio su quella colonna. Il «41 `pdf_scansione`, 7%» che
avevo committato poche ore prima era la misura debole; le scansioni vere sono **44**. Ora
`statistiche.py` prende il formato dalla misura di Fase 2 dove c'è — 609 documenti su 694 —
e **dichiara nella nota per quanti lo fa e perché per gli altri no**.

*Lezione generale:* **un'euristica dichiarata resta un'euristica anche quando è scritta in
una colonna.** `pdf_tipo` non ha mai promesso di essere esatta: il suo stesso docstring dice
«euristica senza dipendenze». Il difetto non è nella funzione, è nell'avere letto il suo
output come un fatto perché stava in un CSV accanto a dati misurati. Una colonna non porta
con sé il grado di affidabilità di chi l'ha riempita, e due misure della stessa cosa nello
stesso dataset vanno confrontate prima di citarne una.

### 32. L'OCR fatto: 1,48 milioni di caratteri, e quattro difetti lungo la strada

*19/10/2026. 44 scansioni, 838 pagine, più gli atti.*

**Esito.** `scripts/ocr_scansioni.py` (nuovo) ha prodotto il testo di **tutte e 44** le
scansioni, 838 pagine, **1.469.027 caratteri**, dai file su disco e **senza toccare la
rete**. Il testo sta accanto al documento come `<documento>.ocr.txt` e
`fase2_accessibilita.py` lo usa da sé.

**Che cosa ha aggiunto davvero:** 36 documenti di piano e 7 materiali hanno ora un testo che
prima non c'era, e in **14 piani più 3 materiali** contengono pagine pertinenti alla
ricerca. Le pagine da leggere passano da 1.792 a **1.838**, le pertinenti da 2.286 a
**2.345**. I comuni in cui il lessico della disabilità **compare solo grazie all'OCR**:
**Avellino, Caserta, Fermo, Matera, Pesaro, Siracusa** sui piani, **Avellino, Cosenza,
Fermo** sui materiali. In quei comuni, senza OCR, avremmo misurato un'assenza che era
soltanto illeggibilità.

⚠️ **E ciò che l'OCR NON cambia.** `testo_estraibile` resta `no_scansione` su tutti e 43, e
le colonne di accessibilità non si muovono. Verificato sui dati, non solo inteso: lo screen
reader di un cittadino non ha il nostro OCR, e promuovere il verdetto attribuirebbe al
comune un'accessibilità che gli abbiamo costruito noi — **R11 col segno invertito**. La
colonna nuova `testo_da_ocr` dice che il contenuto l'abbiamo letto per quella via, e che le
citazioni da lì **vanno riscontrate a vista**: nel collaudo «Polizia Municipale» è uscito
«Polizia IMIunicipale» e un numero di telefono era inventato per metà.

#### Gli atti

Dei quattro che il RUNBOOK §4 mandava all'OCR, due sono fatti e due non ne avevano bisogno
o non si potevano fare:

- **Napoli** — OCR riuscito, **41.650 caratteri**: l'istruttoria completa è ora leggibile;
- **Trieste** — OCR riuscito, **15.990 caratteri**: l'elenco completo dei soggetti;
- **Fermo** — ⚠️ **non serviva: la delibera è nativamente estraibile, 91.904 caratteri.**
  Il RUNBOOK la dava `pdf_non_estraibile`. È plausibilmente lo stesso errore della voce 31,
  a monte;
- **Novara** — non ha un `delibera_url`: la delibera è `non_reperibile`, quindi non c'è
  nulla da scaricare. Resta aperta come era.

E **un atto in più non previsto: Palermo**, OCR riuscito, 17.449 caratteri. Palermo è uno
dei casi aperti del RUNBOOK — la ratifica del Consiglio, e uno dei due atti sul confine
organo/ufficio della v1.23: quel testo è esattamente ciò che serve per chiuderlo.

⚠️ **I testi OCR degli atti stanno nello staging in `TEMP`**, perché così è progettato
`ocr_delibere.py`, e il referto ne registra i percorsi. **Sono effimeri:** una pulizia di
`TEMP` li cancella, e andrebbero riprodotti. Chi li deve leggere li legga prima.

#### I quattro difetti trovati facendolo

**(v) `ocr_delibere.py` non verificava `robots.txt`, e usava uno user-agent di browser.**
⚠️ **Quarta occorrenza dello stesso difetto nel progetto** — `scarica.py` e `snapshot.py`
(voce 2), la ricerca bibliografica (voce 14), e questo. Lo user-agent di browser è ammesso
dal codebook §5, perché alcuni WAF bloccano quello di ricerca, **ma solo dopo la verifica**
e con l'header `From`: senza la verifica non è una scelta tecnica, è un aggiramento. *Cura:*
verifica per host con cache, pausa di protocollo, e un esito **distinto** — «non scaricato
(protocollo)» non è «non scaricabile», perché per R11 non sono la stessa cosa. Nella passata
ha fermato 4 atti: Torino e Firenze esclusi da `robots.txt`, Savona e Lecce con un
`robots.txt` irraggiungibile, dove «in dubbio non si scarica».

**(w) Il mio selettore proponeva l'OCR di 16 pagine HTML.** Il `--dry-run` l'ha mostrato
prima che costasse: in `accessibilita.csv` `testo_estraibile = no_scansione` vale **sia**
«è una scansione» **sia** «non c'è abbastanza testo», e su una pagina HTML significa la
seconda. È l'etichetta-per-due-cose della voce 29, incontrata da un'altra parte. *Cura:* si
decide dai primi byte del file, non dalla colonna.

**(x) Una pagina troppo grande faceva perdere tutto il documento.** Tre tavole del piano di
Pesaro — `C2`, `N3`, `S3 - Modello Intervento` — davano «Image dimensions are too large!
Check MaxImageDimension»: il motore OCR di Windows rifiuta le immagini oltre un limite, e a
2200 px di larghezza una tavola di grande formato lo supera. Con
`$ErrorActionPreference = 'Stop'` l'eccezione **abortiva l'intero file**, non la pagina.
*Cura:* la larghezza di partenza si calcola dalle proporzioni della pagina e dal limite
dichiarato dal motore, si ritenta a scalare, e una pagina che non si riconosce **si dichiara
nel testo** (`[OCR non riuscito su questa pagina]`) invece di sparire. Le tre tavole ora
danno 8.149, 13.214 e 7.734 caratteri. *Verificato:* 44 su 44, zero senza esito.

**(y) E un reperto: l'esclusione di Prato non è totale.** La sua delibera è stata scaricata
— conformemente — da `pubblicazioneatti.comune.prato.it`, un **terzo host che non ci
esclude**, mentre `www.comune.prato.it` e `protezionecivile.comune.prato.it` nominano cinque
agenti Claude con `Disallow: /`. È esattamente ciò che la regola v1.13 prescrive («si cerca
solo su host privi di esclusione») e vale come lead per il RUNBOOK §5: su Prato c'è una via
aperta che non avevamo battuto.

*Lezione generale:* **l'OCR non produce dati, produce leggibilità — e la differenza va
tenuta nei numeri.** Tre dei quattro difetti qui sopra nascono dal confondere due cose che
si assomigliano: «non è leggibile da una macchina» con «non è una scansione», «il nostro
testo» con «il testo del comune», «il protocollo ci ferma» con «il documento non c'è».
Ogni volta la cura è la stessa: due nomi per due cose.

### 33. Cercata in tutto il dataset la troncatura di Trieste: ce n'era una sola

*19/10/2026, dopo la voce 32. Se una citazione troncata a metà frase ha retto fino a
diventare «il caso più forte del dataset», la domanda ovvia è quante altre ce ne siano.*

**Esito: una, ed era quella.** Cercando la **firma esatta** del difetto — una citazione che
contiene una congiunzione concessiva (`pur`, `benché`, `sebbene`, `nonostante`, `fermo
restando`, `anche se`…) e si chiude prima della principale che quella concessiva regge —
in tutte le citazioni di tutti e 109 i record **c'è un solo riscontro**, ed è Trieste, già
corretto.

**E sulla fetta che pesa, la cifra regge.** Dei **40 record con zero documentato da atto**
— la cifra principale dei risultati — le citazioni segnalate da un triage più largo sono
**5**, e nessuna è una troncatura: sono frammenti brevi di entità nominate dentro una frase
(«Regione Toscana», «Provincia di Lucca», «Organizzazioni di Volontariato», e il «Servizo»
che è il refuso dell'originale di Napoli). Nessuna di esse regge un codice da sola.

**Un riscontro che vale più della ricerca negativa: Verona.** Ha **lo stesso fatto di
Trieste** — il piano «è stato inviato preventivamente a tutte le 8 Circoscrizioni e alla
Provincia di Verona. Visti i pareri favorevoli delle Circoscrizioni 1, 2, 3, 4, 5, 6, 7, 8»
— ed era **già codificato `coinvolgimento_disabili = 0`, `forza = atto`**, perché le
Circoscrizioni sono organi del decentramento comunale. La lettura corretta di Trieste è
quindi **coerente con il resto del dataset**: era l'esempio del codebook a essere
l'anomalia, non la codifica. Due codificatori diversi, davanti allo stesso fatto, avevano
deciso allo stesso modo; solo la glossa dell'esempio si era allontanata dalla fonte.

#### (z) Il controllo che ho scritto non controllava niente

*Difetto mio, trovato dal collaudo per regressione, e il più istruttivo della giornata.*

Ho aggiunto a `coerenza.py` due controlli: virgolette caporali sbilanciate (errore) e
concessiva-senza-principale (avviso). Il primo ha funzionato subito. Il secondo, messo alla
prova ri-troncando apposta la citazione di Trieste, **non ha segnalato nulla**.

La causa: nel sorgente c'era un **carattere di backspace reale, `0x08`**, al posto di `\b`.
Un mio heredoc di shell aveva interpretato `\b` prima che arrivasse al file. Il risultato è
un pattern che **compila senza errori**, gira su tutti i record e non trova mai niente:

```
pattern: '\x08(pur\\s+non|pur\x08|benche|...)\x08'
```

⚠️ **Un controllo che non scatta mai è peggio che non avere controllo**, perché certifica.
`coerenza.py` avrebbe stampato «0 errori, 0 avvisi» su un dataset non verificato, e quello
zero sarebbe stato letto come una verifica superata — esattamente la forma della voce 23,
applicata stavolta allo strumento che dovrebbe scoprirla.

*Cura:* le alternative del pattern sono dichiarate in una tupla di stringhe raw e il `\b` è
costruito nel codice, non scritto a mano in un punto che una shell può toccare; e i
caratteri di controllo sono stati ripuliti dall'intero file (ce n'erano **tre**).
*Verificato per regressione in entrambi i sensi:* ri-troncando la citazione di Trieste il
cancello dà «0 errori, 1 avvisi» e nomina la concessiva; togliendo la chiusura di una
citazione dà «1 errori». Ripristinati i dati, torna a 0 e 0.

*Lezione generale:* **un controllo va collaudato facendolo fallire.** Questo è stato scritto
da chi aveva appena trovato il difetto che doveva intercettare, su un caso noto, e non
intercettava nulla. L'unico modo per saperlo era rimettere il difetto e guardare se il
cancello si chiudeva. Il registro ha già due voci — la 22 e la 23 — su pattern che
riferivano a nulla; questa è la terza, e la prima in cui il pattern rotto stava **dentro il
controllo che doveva proteggere dagli altri**.

### 34. `soggetti_consultati` conteneva un soggetto dove l'atto ne nominava cinque

*19/10/2026, chiudendo i casi aperti del RUNBOOK. Il difetto è emerso da una domanda
laterale — quanti dei 40 zeri documentati reggono su un soggetto esterno e quanti su un
ufficio interno — e si è rivelato più grosso della domanda.*

Il §2.3 definisce `soggetti_consultati` come «l'elenco **letterale** dei soggetti che l'atto
dichiara coinvolti nell'istruttoria» e aggiunge che **«è il campo che rende lo zero
documentabile — un elenco che non contiene associazioni di rappresentanza è la prova
dell'assenza, non la sua mancanza»**.

In **sei record su quaranta** quel campo conteneva **un solo soggetto**, mentre
`coinvolgimento_evidenza`, nello stesso record, ne nominava altri — alcuni **esterni**
all'amministrazione:

| comune | `soggetti_consultati` diceva | l'evidenza nominava anche |
|---|---|---|
| Pistoia | Giunta comunale | Regione Toscana, Settore Sistema Regionale di PC, Commissione Tecnica regionale |
| Vicenza | Assessore Tosetto | Commissione Tecnica **Provinciale** (osservazioni del 25/11/2025) |
| Verbania | Assessore Alba | **Geologa Angelica Sassi** (redazione, determina 1275/2015), Commissione LL.PP. |
| Brescia | Presidenti dei Consigli di Quartiere | rappresentanti delle realtà sociali e di categoria, **Risorse e Ambiente s.r.l.** |
| Forlì | Comitati Territoriali di Quartiere | Associazioni di Volontariato di PC, **Ordini delle Professioni tecniche**, C.O.C., 1ª Commissione |
| Latina | personale interno | **tecnici volontari delle associazioni di PC**, Autorità provinciali |

⚠️ **Nessun codice cambia** — in nessuno di quei soggetti c'è un'associazione di
rappresentanza delle persone con disabilità, e lo zero regge. **Cambia che cosa il campo
dimostra:** un elenco incompleto non è «la prova dell'assenza», perché non si sa se manchi
l'associazione o manchi la riga. E chiunque analizzasse il campo da solo — per contare
soggetti esterni, o per cercarvi una sigla della disabilità — otterrebbe risposte sbagliate
su sei comuni.

*Cura:* i sei campi sono stati completati **dalla loro stessa evidenza**, senza consultare
fonti nuove. Il dato era già in casa, nel campo accanto.

#### La sensibilità che ne è uscita è il risultato più importante della verifica

Il RUNBOOK e `RISULTATI_fase1.md` dichiaravano una sensibilità di **due casi** sul
discriminante organo/ufficio (v1.23): Pistoia e Palermo «sul confine», con gli zeri
documentati da 40 a 38. **Era sbagliata in entrambe le direzioni.**

- **Quei due non sono sul confine.** L'atto di Palermo, letto per intero oggi, nomina
  l'Ufficio di PC come proponente *con dirigente e funzionario estensore*: è il centro della
  regola. Pistoia nomina la Regione Toscana, cioè un soggetto **esterno**: regge sul ramo
  più solido.
- **La sensibilità vera è di tredici casi.** Rileggendo a mano tutti e 40 i
  `soggetti_consultati`, quelli il cui `atto` poggia **unicamente** su strutture e organi
  interni sono **Como, Udine, Trieste, Parma, Reggio nell'Emilia, Bologna, Roma, Napoli,
  Palermo, Agrigento, Siracusa, Prato, Crotone**. Con la lettura restrittiva gli zeri
  documentati passano da **40 a 27**, dal 39% al 26%.

⚠️ È la sensibilità più grande dichiarata nel lavoro: **la cifra principale dipende da come
si legge una sola regola.** Dichiarata in `RISULTATI_fase1.md` con i nomi dei tredici, perché
un revisore possa rifare il conto. ⚠️ **Ed è la classificazione di un solo lettore**: il
codebook avverte che qui lo screening automatico non è affidabile, quindi è stata fatta a
mano, e per la stessa ragione andrebbe doppia-codificata.

*Lezione generale:* **un campo riassuntivo si degrada senza che nessuno lo noti.**
`soggetti_consultati` è nato come l'elenco completo e in sei record è diventato
«il soggetto principale», perché chi compilava aveva già scritto tutto nell'evidenza accanto
e il campo sembrava una ripetizione. Non lo era: era la forma strutturata di quel testo, ed
è la forma, non il testo, che il paper conta.

### 35. Il test del colophon chiedeva una prova che il corpus non ha, e non è sempre dirimente

*23/10/2026, costruendo lo strumento per la ri-codifica dei materiali che la v1.26 impone.*

**(a) Il colophon esiste su 6 file su 142.** La v1.26 aveva fatto della dichiarazione di
edizione il **test primario** per stabilire se un materiale è un prodotto del comune.
Cercandola nel corpus: sei file su centoquarantadue. ⚠️ **Non è lo strumento a essere
debole, è la regola a chiedere una prova che i documenti quasi mai contengono** — un test
primario che decide il 4% dei casi non è un test primario. Il criterio che funziona il
codebook ce l'aveva già al §2.5, la **specificità territoriale**, e decide 37 record su 57.
*Cura:* il colophon scende a **criterio dirimente dove esiste**, la specificità territoriale
sale a test primario (v1.27).

**(b) E il colophon non è dirimente nemmeno dove esiste.** Lo strumento ha classificato
«ospitato» quattro comuni del Friuli, i cui pieghevoli delle aree di attesa portano
«Copyright 2017 - Regione Autonoma Friuli Venezia Giulia». ⚠️ **Ma tutti e quattro nominano
il proprio comune in tutti i file: sono template regionali compilati con i dati di quel
comune**, e il codebook alla **v1.3** li riconosce espressamente come prodotti che contano.
Applicando il colophon come verdetto avrei declassato quattro comuni **contro una regola
esistente del codebook**. Sono stati ri-livellati a `pieghevole_template_sovracomunale`, che
è il valore che il codebook ha per quell'esatto artefatto e che mancava.

⚠️ **È il motivo per cui lo strumento è un triage e non un classificatore**, e vale la pena
dirlo: il gruppo «da leggere» non è una resa, è il posto dove va ciò che le prove non
decidono. Un classificatore avrebbe prodotto quattro ri-codifiche sbagliate in silenzio.

**(c) Il test falliva sul nome proprio del soggetto che doveva riconoscere.** Cercava il nome
di `frame.csv` — «Reggio nell'Emilia» — mentre i documenti del comune dicono «Reggio Emilia».
Cinque opuscoli che nominano il comune risultavano non nominarlo. *Cura:* si cercano le
varianti con cui un comune nomina se stesso.

**(d) E una sostituzione che non ha sostituito niente.** La correzione (c) è stata scritta
con un `replace` su stringa che **non ha agganciato**, e lo script ha continuato a usare il
regex vecchio: la funzione nuova c'era, non era chiamata. Me ne sono accorto solo perché il
risultato non cambiava e sono andato a vedere il sorgente. ⚠️ È la terza forma della voce 23
in questo registro — un riferimento che non fallisce, impoverisce — e qui la lezione è
specifica: **un `replace` senza `assert` è una modifica che può non avvenire.**

#### Un reperto, non un difetto: un materiale comunale è sparito

Il materiale «Rischio Zero» di **Ragusa** era ospitato su `www.rischiozero.eu`. Quel dominio
oggi risponde: *«This domain is available for purchase»*. ⚠️ L'artefatto **non esiste più**,
e il codice non cambia perché era valido alla data di accesso — ma il fatto va nei risultati
come misura del decadimento della pubblicazione, che è uno dei dati che la ricerca produce
(R7). È il caso peggiore della categoria: un comune aveva affidato un proprio materiale
divulgativo a un dominio di terzi, e quel dominio è in vendita.

*Lezione generale:* **una regola si collauda sul corpus prima di scriverla, non dopo.** La
v1.26 è stata scritta la sera, guardando due casi; il corpus ha risposto il giorno dopo che
la prova richiesta non esiste. Il costo è stato basso solo perché la ri-codifica non era
ancora partita.

### 36. Tre difetti trovati recuperando il piano di Prato, e uno ha buttato via l'OCR

*23/10/2026, Stadio 2. Prato pubblica il piano su un host che ci esclude nominalmente, ma lo
pubblica **anche** come allegati dell'atto su `pubblicazioneatti.comune.prato.it`, che non ci
esclude — ed era già l'host da cui la delibera era stata letta.*

**Il reperto prima dei difetti.** La serie degli allegati va da `_2` a `_28`, e il record ne
enumerava **6**. Letti i file acquisiti: gli **Allegati 1-11 sono documenti** — fino a 146
pagine — e i **12-24 sono tavole**. Fra i cinque allegati che non avevamo ci sono
⭐ **«Allegato 9 — Informazione alla popolazione»** e ⭐ **«Allegato 11 — Protezione civile a
misura di bambino»**: esattamente i documenti che la Fase 2 cerca, su un comune che la Fase 1
dava a confidenza bassa. Prato passa da 6 a **12 documenti di piano acquisiti**.

**(a) I titoli dedotti hanno aggirato il filtro delle cartografie.** Non conoscendo i titoli,
li avevo dedotti dallo schema dei nomi («Allegato 17»), verificato su quattro documenti. Lo
schema era giusto — ma `RE_CARTOGRAFIA` **lavora sui titoli**, e «Allegato 17» non dice che è
una tavola: tredici cartografie sono state scaricate quando la politica è di censirle senza
scaricarle. *Cura:* titoli corretti sui file acquisiti e passata rifatta; le 13 tavole sono
ora nel censimento. ⚠️ **Lezione: un filtro che decide sui titoli è cieco ai titoli
segnaposto**, e un segnaposto non è neutro — disattiva le regole che su quel campo poggiano.

**(b) `--integra` univa il manifest e non il censimento delle cartografie.** Dopo una passata
su un comune, le sue cartografie restavano in `_cartografie_parziale.csv` e il censimento
generale restava quello vecchio: le 13 tavole di Prato **sparivano dal conto** senza che
nessuno se ne accorgesse, perché nessuno guarda un file che si chiama «parziale». *Cura:*
`--integra` integra entrambi e stampa i conteggi prima e dopo (1.261 → 1.274).

**(c) ⚠️ Lo strumento che sposta i file superati ha spostato 44 sidecar OCR.** `superati.py`
sposta in `_superati/` ciò che il manifest non riconosce. I file `<documento>.ocr.txt` **non
sono nel manifest per costruzione** — non sono documenti del comune, sono il *nostro*
prodotto — e sono stati spostati tutti: **l'OCR di un'intera giornata**, 44 file, incluso
quello che rende leggibili le scansioni di Avellino e Pesaro.

Rimessi a posto, e lo strumento corretto. ⚠️ **Me ne sono accorto solo perché il conteggio
nominava comuni che non c'entravano con il lavoro in corso** — «Pesaro 12, Avellino 9» in una
passata su Prato — e sono andato a vedere. Senza quella incongruenza visibile, 44 file
sarebbero spariti in silenzio e la Fase 2 avrebbe ricominciato a misurare quelle scansioni
come illeggibili. *Lezione:* **uno strumento che cancella in base a una lista deve escludere
esplicitamente ciò che in quella lista non può esserci**, invece di trattare l'assenza come
una condanna.

#### E due ostacoli registrati che non sono più veri

- **Potenza** era «403 a ogni richiesta, compreso `/robots.txt`». Oggi `robots.txt` si legge
  ed è permissivo e `https://www.comune.potenza.it/` risponde **200**: ⚠️ **era lo schema** —
  `http://` fallisce, `https://` funziona, e l'URL registrato è quello `http`. La pagina del
  piano resta però un guscio da 17 caratteri di testo. **Lo Stadio 2 è ora possibile** e non
  lo era: va fatto.
- **Imperia** era «anche robots bloccato». Oggi `robots.txt` si legge ed è permissivo, ma la
  pagina risponde **403**: è un WAF, e non si aggira. La situazione è più netta e **non più
  favorevole**: resta revisione umana.

*Lezione generale:* **un ostacolo registrato invecchia.** Due note su tre dicevano qualcosa
che oggi è falso, e in un caso la differenza era fra «impossibile» e «possibile». Prima di
dichiarare un comune irraggiungibile conviene riprovare, e datare ciò che si scrive.

---

### 37. Il dossier di Fase 2 leggeva la cache a vista, e contava una prova sola per quattro

*24 ottobre 2026, `scripts/fase2_dossier.py`, trovato al primo collaudo del pilota.*

Lo strumento nuovo costruisce il dossier delle evidenze percorrendo
`fase2/_cache/piani/<Comune>/*.json.gz`. Sembra ovvio, ed è sbagliato: **la cache conserva
anche le voci dei file superati**, che non sono più nel manifest e i cui byte stanno in
`_superati/`.

**Come si è visto.** Il pilota attribuiva a **Fermo 760 pagine**, mentre il censimento gliene
dà 271. In cache ci sono quattro file da **esattamente 164 pagine ciascuno** —
`01_RelazionePianoDiEmergenzaComunale2022`, `02_PianoDiEmergenzaComunaleFile1`,
`03_PianoDiEmergenzaComunaleFile2`, `04_ManualeNormeComportamentaliFilePianoEmer` — e i tre
ultimi sono lo **stesso documento** del primo sotto altro nome, cioè il difetto di Lecco (sei
documenti su un nome) visto dal lato opposto.

⚠️ **Il danno non era il conteggio, era la citazione.** Un passo che compare quattro volte in
un dossier si legge come quattro riscontri indipendenti, e il §9 del codebook di Fase 2 fa
poggiare ogni codice non nullo su una citazione: lo strumento stava preparando, in silenzio,
prove gonfiate di un fattore quattro proprio nei comuni con più file. Su Pesaro ne escludeva
10, su Fermo 3.

**Corretto** facendo filtrare la cache contro `fase2/accessibilita.csv`, che è l'esito della
passata gated dall'autotest, e stampando ogni file scartato con il suo nome invece di
scartarlo in silenzio. Dove `accessibilita.csv` manca, lo strumento **lo dichiara** e non
finge di aver filtrato.

*È lo stesso difetto di `--pubblica` in `scarica.py`*, che pubblicava 595 file perché si
fidava del disco invece del manifest, e la lezione è la terza volta identica: **la fonte di
verità è l'indice, non la cartella.** Il disco conserva anche ciò che abbiamo smesso di
riconoscere, ed è giusto che lo conservi — ma uno strumento che lo legge a vista eredita tutti
gli errori che abbiamo già corretto.

#### Un sospetto che il controllo ha smentito, e vale registrarlo

Lo stesso filtro escludeva **cinque PDF di Rimini** — `RelazioneDiPiano.pdf`,
`EdificiDiValenzaStrategica.pdf`, `NormeComportamentali.pdf`, `Modulistica.pdf`,
`Anagrafica.pdf` — mentre il manifest riconosce per Rimini soltanto un `.html` da 2.398
caratteri. Sembrava la perdita di un piano intero, e ho smesso di costruire dossier per
andare a vedere. **Non lo era:** in cache ognuno di quei file ha `pagine=1` e **0 caratteri**,
cioè erano gusci salvati con estensione `.pdf`, ed erano stati spostati in `_superati/`
correttamente. Rimini ha davvero soltanto un guscio, con `errore = html_povero … Causa DA
ACCERTARE`, e in Fase 2 è `no_non_estraibile`.

⚠️ Lo annoto perché **un controllo che smentisce il sospetto vale quanto uno che lo conferma**:
senza questa riga, il prossimo che vede cinque PDF di Rimini in `_superati/` ripeterà la
stessa indagine. Per il pilota Rimini era stato scelto come caso degenere e il suo posto è
passato a **Lecco**, 11 pagine, il piano con testo più piccolo del corpus.

---

### 38. La sonda apriva solo il confine sinistro, e «approvvigionamento» contava come «APP»

*24 ottobre 2026, `scripts/fase2_dossier.py`, trovato codificando il primo comune del pilota.*

Il termine `'app '` era scritto con lo spazio finale **di proposito**, per non intercettare le
parole che cominciano per «app». Poi il codice faceva `re.escape(tn.strip())` — e `strip()`
buttava via esattamente lo spazio che serviva. Il pattern risultante, `\bapp`, apriva il
confine **sinistro** e lasciava quello destro aperto.

**Che cosa contava per davvero.** Su Ascoli Piceno:

| campo | prima | dopo | il termine colpevole |
|---|---|---|---|
| `req_informazione_sul_piano` | 42 riscontri | **15** | `app` da 31 a 4: prendeva «**app**rovvigionamento», «**app**osite», «**app**ositi» |
| `req_piano_comunicazione` | 34 riscontri | **17** | `social` da 19 a 2: prendeva «assistenti **social**i» e «socio-sanitaria» |
| `req_dati` | 15 riscontri | 14 | `garante` prendeva «**garante**ndolo alle fasce più deboli», cioè il verbo |
| copertura di Trieste | 39% | **17%** | due terzi dei riscontri erano spuri |

⚠️ **Il danno non era il conteggio: era che i riscontri gonfiati sono la base delle
citazioni.** Il §9 del codebook di Fase 2 fa poggiare ogni codice non nullo su una citazione,
e un requisito che si presenta con 31 riscontri invita a codificarlo più alto di uno che se ne
presenta con 4. Lo strumento stava per spingere **verso l'alto** tutti i requisiti di tutti i
76 comuni, cioè nella direzione che fa comodo alla tesi.

**Corretto** così: un termine che finisce con `*` è un **prefisso voluto** — `sord*` deve
prendere sordo, sordi, sordità — e ogni altro termine si chiude con `\b`. Marcati i 15
prefissi intenzionali, con `assert` su ciascuna sostituzione invece di un `replace` a vista,
che in questo progetto ha già fallito una volta in silenzio.

Nel marcare i prefissi è emersa una seconda trappola: ⚠️ **`invalid*` nel lessico datato
intercettava «patologie con effetti invalidanti», che è la formula neutra del decreto stesso.**
Un comune che cita l'atto alla lettera risultava così con lessico datato. Ristretto a
`invalidi` e `invalido`, i sostantivi.

*Perché il pilota esiste.* Questo difetto non si vedeva nella passata — i numeri erano
plausibili, 42 riscontri su un requisito di comunicazione non stupiscono — e si è visto solo
leggendo i passi uno per uno per codificare il primo comune. È la ragione per cui il §9.3
prescrive un pilota su 8-10 piani invece di partire dai 76, e la ragione per cui la Fase 1 ha
corretto il suo codebook 11 volte dopo il pilota e non durante la produzione.

---

### 39. `fase2_cerca.py` cercava per sottostringa, e «LIS» corrispondeva a «Legislazione»

*24 ottobre 2026, trovato dal secondo codificatore cieco.*

Il difetto 38 è stato corretto in `fase2_dossier.py` e **non** in `fase2_cerca.py`, che cercava
`re.escape(termine)` nudo. Nella ricerca puntuale `LIS` corrispondeva quindi a
«**L**eg**is**lazione», `app` ad «approvvigionamento». ⚠️ **Il difetto ha fatto deviare dal
protocollo chi lo usava:** un codificatore si è scritto uno script proprio per aggirarlo, e un
altro ha segnalato che `--finestra` veniva letto anche come termine di ricerca («TERMINE: 700»
nell'output).

Corretto promuovendo la costruzione del pattern a funzione unica, `pattern()`, che i due
script ora condividono. *Lezione:* **due strumenti che interrogano lo stesso corpus con due
regole diverse sono un difetto in sé**, a prescindere da quale delle due regole sia giusta —
e correggerne uno solo è il modo di crearlo.

---

### 40. ⚠️ La sonda non cercava la parola «disabilità»

*24 ottobre 2026. Il difetto più grave trovato in questo progetto, e l'ho trovato solo perché
il secondo codificatore cieco ha segnalato che il dossier di un comune era «quasi muto su un
piano che recepisce il decreto».*

Il §8.2 del codebook di Fase 2 prescrive i termini di ricerca, ed è un elenco esplicito:

> `disabil*`, `fragil*`, `non autosufficien*`, **`specifiche necessità`**, `inclusiv*`,
> `anzian*`, `minor*`, `LIS`, `lingua dei segni`, `easy to read`, `CAA`, `braille`,
> `sottotitol*`, `accessibil*`, `barriere architettoniche`, `SVEI`, …

**Ne ho implementati 231, organizzati per requisito, e ho perso per strada proprio quelli.**
Verificato: su 231 termini, **nessuno** è `disabil*`, `specifiche necessità`, `fragil*`,
`inclusiv*`, `anzian*`, `minor*` o `vulnerabil*` come termine a sé. `disabil` compare soltanto
dentro locuzioni composte — `disabilita motoria`, `trasporto di persone con disabilita` — e
`specifiche necessità`, che è **la formula con cui il decreto nomina la popolazione che questa
ricerca studia**, non compare mai.

**Che cosa è costato.** I dossier sono sistematicamente incompleti sulla cosa che contano:

- su un comune il dossier non intercettava il gruppo di chiamata per le utenze con un abitante
  con disabilità, né il compito della funzione sanitaria che unisce SVEI e disabilità;
- su un altro non intercettava le tre funzioni di supporto che trattano la disabilità;
- su un altro ancora `tipo_sanitaria` risultava senza riscontri mentre due allegati parlano di
  allettati, malati gravi, elettromedicali e PEG;
- su un altro `fmt_easy_to_read` risultava a zero mentre il piano dice «linguaggio
  semplificato».

I codificatori ciechi hanno compensato con ricerche puntuali a mano, **e questo è a sua volta
un problema**: hanno compensato in misura e in direzioni diverse, quindi una parte dei
disaccordi fra i due codificatori non misura l'ambiguità della scala ma **la diversa capacità
di rimediare a un difetto dello strumento**.

**Conseguenze, dichiarate.**

1. ⚠️ **La codifica del pilota va rifatta** dopo aver rigenerato i dossier con il lessico del
   §8.2. I codici attuali restano in archivio come prima tornata, non si cancellano, ma non
   sono la misura.
2. ⚠️ **L'accordo del 24/10 non misura la riproducibilità della scala**: misura la
   riproducibilità della scala *più* il rumore introdotto da un indice incompleto. Il suo
   valore è diagnostico, non psicometrico, e il rapporto lo dice in testa.
3. Il §8.2 era giusto e scritto prima. **Il difetto non è nel codebook, è nel fatto che non ho
   verificato la mia implementazione contro il codebook** — che è lo stesso errore, in forma
   di codice, delle citazioni prese da un nostro documento invece che dalla fonte (v1.25 su
   Trieste, v1.27 sul colophon, il §5.4-bis sulla tassonomia «chiusa»). **Quarta volta.**

*Come si evita la quinta:* un controllo automatico che confronti l'elenco dei termini
implementati con l'elenco prescritto dal §8.2 e **falisca** se un termine prescritto non c'è.
Scritto in `scripts/fase2_autotest.py` come verifica aggiuntiva.

---

### 41. ⚠️ Centosessantaduemila caratteri che non erano testo

*25 ottobre 2026. Il difetto più subdolo del progetto, perché passa attraverso un conteggio
che sembra sano.*

Il piano di un capoluogo, arrivato dal recupero manuale, estraeva **162.129 caratteri** su 133
pagine. Il censimento lo registrava come `testo_estraibile = si`, 1.219 caratteri a pagina:
un documento testuale esemplare. La sonda dei termini non trovava **nulla**: zero riscontri su
tutti e 231 i termini, copertura 0%.

**I caratteri erano, per il 94%, caratteri di sostituzione.** I font di quel PDF non hanno una
mappa `ToUnicode`: il testo si disegna correttamente sullo schermo e non si estrae. Ogni
glifo diventa `U+FFFD`.

#### Perché era grave

Un piano «leggibile» che non nomina mai la disabilità è, per il codebook, uno **zero
documentato**: abbiamo letto e non c'era. Un piano che non siamo riusciti a leggere è un `nr`.
Il difetto trasformava il secondo nel primo, **in silenzio e con un numero a quattro cifre a
garantirlo**. È R11 nella sua forma peggiore: non un codice sbagliato, ma una misura di
leggibilità che certifica una lettura mai avvenuta.

E si sarebbe propagato: quel comune avrebbe contribuito al conteggio «comuni che non nominano
mai la disabilità», che è uno dei reperti descrittivi della Fase 2.

#### Come si è visto, e perché per caso

Non dal conteggio — 162.129 caratteri non insospettiscono nessuno — ma dalla **copertura della
sonda allo 0%** su un piano di 62 pagine. Zero riscontri su 231 termini è implausibile, e
l'implausibilità ha fatto aprire il testo. ⚠️ Lo stesso meccanismo del difetto 37: me ne sono
accorto perché un numero *accanto* a quello sbagliato non tornava.

#### La correzione

In `fase2_accessibilita.py`: si misura la **quota di caratteri illeggibili** — `U+FFFD` e
l'area a uso privato `U+E000`–`U+F8FF`, dove finiscono i font senza mappa — e sopra il 25%
il verdetto diventa `testo_estraibile = no_mojibake`, `caratteri = 0`, con l'errore che
dichiara la percentuale. Nuova colonna `quota_illeggibile` su ogni file, perché la soglia sia
contestabile da un revisore invece che nascosta nel codice.

`ESTRATTORI['pdf']` passa da 1 a 2 e `pdf/1` esce da `ESTRATTORI_INVARIATI`: il verdetto è
cambiato, quindi tutta la cache va riestratta. È il meccanismo costruito dopo il difetto 30,
che qui ha funzionato come doveva.

#### Quanto era diffuso

**Un file su 698**, al 94%. Battuto tutto il corpus: nessun altro documento supera il 25% di
caratteri illeggibili. Il difetto esisteva da sempre nello strumento e non aveva mai colpito,
perché serve un PDF con font privi di `ToUnicode` — ed è arrivato con il primo documento preso
a mano da un host che il nostro protocollo non può raggiungere.

*Esito sul comune:* il documento va all'OCR, che legge i glifi disegnati. Fino a quel momento
il comune resta **non letto**, e nessuno zero gli è attribuito.

---

### 42. ⚠️ Un difetto segnalato e non corretto, che e' tornato

*25 ottobre 2026. `scripts/fase2_cerca.py`.*

Il secondo codificatore cieco del lotto B lo aveva scritto nel suo rapporto, il 24 ottobre:
«*fase2_cerca.py: l'argomento di `--finestra` viene letto anche come termine di ricerca
(compare «TERMINE: 700» nell'output)*». **Non l'ho corretto.**

Il giorno dopo, ricontrollando i dieci comuni del pilota, ho lanciato
`fase2_cerca.py Avellino "disabil" --finestra 500` e ho ottenuto quattro passi che parlavano
di bacini imbriferi, parcheggi e gas liquefatti. Per qualche secondo ho creduto che la sonda
trovasse «disabil» in quei passi. In realta' stava cercando **«500»**.

⚠️ **Perche' la seconda volta e' costata piu' della prima.** Il 24 ottobre il difetto era un
fastidio segnalato da un codificatore che si era scritto uno script proprio per aggirarlo. Il
25 ottobre avevo gia' usato quello strumento, con quella sintassi, per verificare i passi
decisivi di **otto comuni** -- Agrigento, Caltanissetta, Chieti, Campobasso, Cremona, Pescara,
Taranto, Torino, Lecce, Roma -- e in ognuna di quelle chiamate il valore di `--finestra` e'
stato cercato come parola. Quelle verifiche hanno comunque funzionato, perche' i termini veri
erano nella stessa riga di comando e i loro passi sono stati trovati; ma **ho letto output
contenenti riscontri spuri senza accorgermene**, e la sola ragione per cui non ne ho codificato
nessuno e' che i passi spuri erano riconoscibilmente estranei.

**Corretto** saltando l'argomento che segue ogni opzione `--`.

*Lezione, e non e' sullo strumento:* **un difetto che un collaboratore segnala e che non si
corregge subito non resta fermo.** Nel frattempo ci si fida dei suoi risultati, e quando
riemerge bisogna tornare indietro a chiedersi quali conclusioni poggiavano su di esso. Il
rapporto del codificatore cieco elencava quattro difetti; ne avevo corretti tre lo stesso
giorno e lasciato questo perche' sembrava il meno grave. Era il meno grave e si e' preso un
verbale.

---

### 43. ⚠️ Avevo confrontato la Fase 2 con se stessa

*26 ottobre 2026, su segnalazione dell'utente: «mi sembra che ci siano anche Trento e La
Spezia che hanno contenuti LIS».*

Avevo scritto, codificando Roma, che i suoi video in LIS erano «il primo formato accessibile
attuato del corpus» e che Roma era «l'unico comune in cui un gruppo -- le persone sorde -- ha
sia il nome sia il canale». **Entrambe le affermazioni erano false**, e l'errore non e' di
lettura: avevo confrontato Roma soltanto dentro i 24 record di Fase 2, **dimenticando che la
Fase 1 ha una rilevazione dei MATERIALI che misura esattamente gli stessi formati.**

Il dato era in archivio da due settimane. Il record di Trento ha
`materiali_tipo = opuscolo|video|lis|lingua_straniera`, `materiali_n = 8`, l'URL della pagina
comunale e gli otto URL dei video: **otto video in Lingua dei segni italiana sul piano di
protezione civile**, pubblicati il 19/11/2025, realizzati con l'**ENS** e il Tavolo Graziella
Anesi. E il verbale di quel record dice, alla lettera, che e' l'«**unico lis dei 109**».

#### Che cosa ha prodotto l'errore, oltre a due frasi sbagliate

Su Roma `fmt_lis` era stato codificato **`prescritto_attuato`** perche' il piano elenca i
«video LIS» fra i canali «attivati dal DPC di Roma Capitale». Ma la rilevazione dei materiali
della Fase 1 su Roma dice: «*Non risultano versioni LIS, easy-to-read, CAA o braille*», e
aggiunge che la verifica non era esercitabile perche' i due PDF rispondevano **503**.

Quindi: il piano dichiara il canale, i materiali non lo trovano, e la ricerca dei materiali
era a sua volta impedita. ⚠️ **`prescritto_attuato` affermava piu' di quanto fosse
verificato**, ed e' lo stesso difetto -- valorizzare cio' che non si e' visto -- che la v1.27
ha vietato per i materiali di cui si ha solo il resoconto. Corretto a `prescritto`, e
`tipo_uditiva` da 2 a 1.

#### La correzione dello strumento

`scripts/fase2_incrocio_materiali.py` incrocia i formati del PIANO (Fase 2) con quelli
PRODOTTI (Fase 1) e stampa le discrepanze. Le due fasi restano separate -- il piano che
prescrive non e' il comune che produce, ed e' per questo che i dati stanno in campi diversi --
ma **un'affermazione del tipo «questo comune e' l'unico che ha la LIS» attraversa le due fasi,
e ora c'e' un controllo che la verifica su entrambe.**

#### E il risultato che l'incrocio consegna, che e' migliore della frase sbagliata

| | |
|---|---|
| comuni su 109 che hanno **prodotto** un formato accessibile | **7** |
| di questi, con la **LIS** | **1**, Trento, con otto video realizzati con l'ENS |
| gli altri sei | soltanto `lingua_straniera` |
| catene chiuse fra i 24 comuni codificati — il piano lo prescrive **e** il comune lo produce | **1**, e per il formato meno impegnativo: Roma, lingua straniera |

**Mai per LIS, CAA, braille, sottotitoli o easy-to-read.** Dodici righe di discrepanza su
Ancona, La Spezia, Lecce, Roma e Taranto dicono la stessa cosa: prescritto nel piano, non
riscontrato fra i materiali.

*Lezione:* un dataset diviso in fasi invita a ragionare per fase, e le affermazioni di
unicita' sono proprio quelle che non si possono fare dentro una fase sola. ⚠️ **E l'ha visto
l'utente, non il mio controllo**: Trento non e' ancora codificato in Fase 2 e per questo non
era nel quadro che avevo davanti. Il quadro non e' il dataset.

### 44. ⚠️ La redazione dello strumento cieco cancellava le regole insieme ai verdetti

*27 ottobre 2026. Trovato promuovendo a `scripts/fase2_redigi_strumento.py` lo script di
lavoro che aveva prodotto la copia cieca del 24 ottobre.*

La doppia codifica cieca richiede che il secondo codificatore riceva **lo stesso strumento**
senza le informazioni che identificano il caso o suggeriscono il codice. Il §7 del codebook di
Fase 2 e' scritto sui casi codificati, quindi la copia cieca va redatta. Fra le sostituzioni
c'era questa:

```python
re.sub(r'(?:vale|valgono|codice|codici)\s+\*{0,2}[0-3]\*{0,2}', 'CODICE-OMESSO', t)
```

Pensata per i verdetti su casi identificabili — «[comune], [pagina] ... codice 1» — ha invece
cancellato **sette enunciati di regola**, perche' una regola di codifica si scrive con le
stesse parole di un verdetto:

| dove | che cosa e' diventato |
|---|---|
| §6, lettura integrale | «**Il CODICE-OMESSO richiede** che il piano sia stato letto per intero» |
| §6, esaustivita' della sonda | «E il **CODICE-OMESSO richiede** che la sonda sia esaustiva» |
| §6.1, la regola nuova per intero | «il **CODICE-OMESSO** e' come 2, piu'... e il **CODICE-OMESSO** chiede una misura che dica chi fa che cosa» |
| ⚠️ §7.1, il capitolo di indirizzo | «Nessun soggetto, nessuna procedura: **CODICE-OMESSO**» |
| §7.4, l'onere rovesciato | «e vale **CODICE-OMESSO**, mai 2» |
| §4/F1, le esercitazioni | «partecipare alla progettazione **CODICE-OMESSO**» |

#### Perche' questo non e' un difetto cosmetico

⚠️ **Il §7.1 e' la regola del gradino 1/2**: dice che un testo di indirizzo, privo di soggetto
e di procedura, vale 1 e non 2. Il §6.1 e' l'altra meta' della stessa regola, dal lato della
misura programmata. Nella copia del 24 ottobre entrambe erano in bianco.

Quindi **l'accordo di 0,438 sul confine 1/2 del pilota non misurava la riproducibilita' della
scala**: era un confronto fra un codificatore che aveva la regola del gradino e uno che non
l'aveva. Lo scopo dichiarato della redazione era il contrario — tenere i meccanismi e togliere
solo cio' che identifica, *perche' altrimenti l'accordo misurerebbe la differenza fra avere e
non avere lo strumento invece che fra i codificatori*. La redazione ha prodotto esattamente la
situazione che era stata scritta per evitare.

⚠️ **La direzione non si spiega cosi', e va detto.** Il disaccordo osservato era che io
codificavo 2 dove il secondo codificatore codificava 1, in conteggio 26 contro 7. Togliere il
§7.1 e il §7.4 — che impongono il **codice 1** — avrebbe spinto il secondo codificatore verso
l'**alto**, non verso il basso. Il difetto rende dunque il numero inutilizzabile, ma **non**
spiega l'asimmetria: quella resta da misurare con lo strumento integro, ed e' il motivo per cui
la Fase A rifa' la verifica prima di codificare i 65.

#### La correzione

La regex e' stata rimossa, non riscritta: nel codebook v0.3 **un verdetto su caso
identificabile non esiste piu'** — i nomi dei comuni sono cancellati leggendoli da
`raccolta/` (non piu' da una lista battuta a mano, che dimentica un comune e lo lascia in
chiaro), la colonna «caso d'origine» e' tagliata e i §7.6, §7.7 e §9 sono omessi. Cio' che
restava di «codice N» erano soltanto regole.

E `collaudo()` ora controlla **i due versi**: che le sezioni con gli esiti non siano
sopravvissute, *e che i quattro enunciati di regola che contengono un codice ci siano ancora,
alla lettera*. Lo script non scrive nulla se uno dei due controlli fallisce.

#### Che cosa la promozione a script versionato ha impedito

Il §7.7 — l'incrocio fra le fasi — e' nato il 26 ottobre, dopo il pilota. Porta la riga «su
duecento celle una sola registra un formato accessibile che esista»: il prior piu' forte del
documento. Lo script di lavoro del 24 ottobre non lo tagliava, perche' non esisteva.
⚠️ **Uno strumento di misura derivato, ricostruito a mano a ogni tornata, invecchia nel verso
sbagliato: la fonte cresce e la redazione resta quella di prima.**

*Lezione:* in una redazione per cecita' ci sono due errori possibili e opposti — lasciar
passare un esito, e cancellare una regola — e un controllo che guarda solo il primo e' meta'
del controllo. Qui il secondo e' costato il numero centrale della verifica di affidabilita'.

### 45. ⚠️ Il dossier non entrava nelle sottocartelle della cache: 810 pagine invisibili

*27 ottobre 2026. Trovato dal secondo codificatore cieco del lotto A, che su un comune ha
cercato il piano, non lo ha trovato nel dossier, ed è andato a leggerlo nella cache.*

`scripts/estrai.py` scompatta gli archivi allegati ai piani e mette i PDF estratti in
sottocartelle `<file>_estratto/`. `pagine_di()` in `fase2_dossier.py` cercava con

```python
glob.glob(os.path.join(comune_cartella, '*.json.gz'))
```

cioè **un solo livello**. Tutto ciò che stava in una sottocartella era invisibile al dossier, a
`fase2_cerca.py` e a `fase2_classifica.py`, che leggono tutti da qui.

| comune | pagine viste | pagine invisibili | file | era già codificato |
|---|---|---|---|---|
| Reggio di Calabria | 452 | 241 | 1 | no |
| ⚠️ **Caserta** | **133** | **210** | 7 | **sì** |
| Forlì | 156 | 182 | 63 | no |
| ⚠️ **Pesaro** | **169** | **138** | 49 | **sì** |
| Alessandria | 331 | 39 | 18 | sì |

**810 pagine in tutto, e su Caserta la parte invisibile è più grande di quella letta.** Il
codificatore cieco ha scritto che «il vero piano è la Relazione 2015 in quattro volumi, che gli
strumenti non leggono»: 211 pagine, interamente dentro le sottocartelle. Il dossier di Caserta
descriveva un grafico di evacuazione, un PDF di tre pagine e una ventina di tavole.

⚠️ **I file erano regolarmente nel manifest**: `fase2/accessibilita.csv` elenca
`Caserta-relazione-2015-vol-01.pdf` e i suoi tre fratelli, con pagine e caratteri. Non era un
problema di acquisizione — era il dossier che non li cercava. Il filtro introdotto dal
difetto 37, che esiste per escludere i file superati, li avrebbe ammessi tutti.

**È il difetto 37 al rovescio.** Il 37 leggeva la cache a vista e includeva i file superati:
troppo. Il 45 ne legge un solo livello: troppo poco. La stessa funzione, in due direzioni
opposte, a due giorni di distanza.

**Correzione:** il glob è ricorsivo di un livello, e le pagine tornano. Caserta passa da 133 a
**343**, Pesaro da 169 a **307**, Alessandria da 331 a **370**.

⚠️ **Conseguenza sui dati, da dichiarare:** i codici di **Caserta, Pesaro e Alessandria** sono
stati assegnati su un corpus incompleto e **vanno riaperti**. E per il confronto di
affidabilità, su Caserta i due codificatori hanno letto **corpora diversi** — io il dossier
parziale, il codificatore cieco anche i volumi — quindi quel comune non misura un disaccordo
fra codificatori.

---

### 46. ⚠️ La credenziale di una casella PEC, ricopiata in un file versionato

*27 ottobre 2026. Segnalato dal secondo codificatore cieco del lotto A, che l'ha vista nel
dossier e non l'ha riportata.*

Il piano di un comune contiene, in una procedura di allerta, l'**identificativo e la password in
chiaro** di una casella PEC della protezione civile comunale, dentro l'istruzione operativa su
come confermare la lettura di un messaggio al sistema regionale.

La sonda ha intercettato quella pagina per un altro motivo, il dossier ha ricopiato il passo con
il suo contesto, e il dossier è versionato: **la credenziale è in tre commit**. Il repository è
**privato**, quindi l'esposizione è rimasta quella dell'account — ma il meccanismo non dipendeva
da questo, e un repository di replicazione nasce per diventare pubblico.

⚠️ **Perché la regola non copriva il caso.** Il §6 del codebook di Fase 1 vieta di conservare
**elenchi nominativi** di persone con disabilità, e il protocollo dei dossier ha un passo che
registra la posizione di un elenco senza estrarne il testo. Una credenziale operativa non è un
elenco nominativo, e per questo non era coperta. *Un segreto trovato in un documento pubblico
resta un segreto, e ricopiarlo in un file più cercabile e più leggibile dell'originale è un
danno che aggiungiamo noi.*

**Correzione:** `oscura()` in `fase2_dossier.py`, chiamata **alla sorgente** — dentro
`pagine_di()`, su ogni pagina che entra — e non ai punti in cui un passo viene stampato.

> ⚠️ La prima versione faceva proprio questo, e la credenziale è ricomparsa al primo punto di
> uscita che avevo dimenticato. I punti di uscita sono più di due e ne nascono altri; il
> percorso di lettura è uno, e lo condividono dossier, `fase2_cerca.py` e
> `fase2_classifica.py`.

---

### 47. ⚠️ La correzione del difetto 46 non funzionava, e nulla lo diceva

*Lo stesso giorno, mezz'ora dopo.*

Rigenerato il dossier, la password era ancora lì. Le tre espressioni regolari erano compilate,
non sollevavano nulla, e non mordevano mai:

```
'(\x08(?:PW|PWD|PASSWORD|PASS|P\\.?W\\.?)\\s*[:=]\\s*)\\S+'
```

`\x08`. Passando le regex attraverso uno script di modifica, **`\b` è diventato un byte di
BACKSPACE vero** — il carattere di controllo 0x08 — e il pattern chiedeva un carattere che in un
PDF non esiste. `re.compile` lo accetta senza una parola.

⚠️ **È il guasto che avevo appena finito di descrivere altrove.** Nello stesso pomeriggio avevo
scritto in `scripts/cifre_prosa.py` che «un controllo che non morde è un controllo che non c'è»
e avevo messo quel caso fra gli errori; e nello stesso pomeriggio `coerenza.py` non eseguiva il
controllo delle cifre perché `python -I` non mette la cartella dello script in `sys.path`, e
l'errore degradava a un avviso. Tre volte lo stesso meccanismo: **una verifica che esiste,
sembra attiva, e non guarda nulla.**

**Correzione:** il controllo **H** in `scripts/fase2_autotest.py`, che gira in meno di un secondo
su frasi costruite apposta e verifica i due versi — che tre credenziali di forma diversa
spariscano, **e** che tre frasi innocue che contengono le parole «password», «identificato» e
«ID» non vengano toccate. Senza quel controllo l'unica prova era rigenerare un dossier e cercare
la password a mano, che è precisamente il modo di lavorare che `fase2_autotest.py` esiste per
sostituire.

*Lezione:* una correzione di sicurezza va collaudata **al negativo** prima di dichiararla fatta,
perché il suo modo normale di fallire è silenzioso. E vale per tutte e tre: la differenza fra un
controllo e un controllo che gira non si vede guardando il codice.

### 48. ⚠️ La terza forma di mojibake: 94 pagine dichiarate leggibili, zero lette

*28 ottobre 2026. Trovato dal secondo codificatore cieco del lotto B, che non riconosceva il
piano nel dossier ed è andato a rifare l'OCR per conto proprio.*

Il difetto 41 ha insegnato che contare i caratteri non basta: bisogna guardare se sono
leggibili. Il controllo che ne è nato cerca **due** forme di mojibake — il carattere di
sostituzione `U+FFFD` e l'area di uso privato `U+E000-U+F8FF` — e sono le due che si vedono
quando un PDF dichiara un font privo di mappa `ToUnicode`.

**Ne esiste una terza.** Un font con codifica propria può mappare i glifi sui **codici di
controllo C0**, da `0x01` a `0x1F`. Il piano principale di un capoluogo:

| | |
|---|---|
| caratteri estratti | **250.792** |
| di cui caratteri di controllo | **187.255 (75%)** |
| caratteri `U+FFFD` | **0** |
| caratteri dell'area di uso privato | **0** |
| `quota_illeggibile` registrata | **0.0** |
| `testo_estraibile` registrato | **`si`** |

⚠️ **Novantaquattro pagine dichiarate leggibili, di cui non era stata letta una parola.** La
pagina 10 estrae `\x13\x01\x11\x11\r\x13\x01)\x07\x08...`: non sono caratteri sbagliati, non
sono nemmeno caratteri.

**Ed è di nuovo il meccanismo R11 nella sua forma peggiore**, la stessa del difetto 41: un
limite nostro che attraversa un conteggio sano e arriva in tabella come un fatto sul comune. La
sonda non trovava nessun termine su quelle 94 pagine, e il comune sarebbe risultato un piano
leggibile che non nomina mai la disabilità, cioè uno **zero documentato**.

⚠️ **Perché il dossier non lo ha mostrato.** `pagine_di()` scarta le pagine **vuote**, non
quelle di spazzatura: le 94 pagine sono entrate nel conteggio delle pagine intercettate e non in
quello dei passi, perché nessun termine corrispondeva. Il dossier di quel comune citava solo
allegati — e uno dei due più citati era il PEE Seveso di un polo industriale, **fuori
perimetro**. Il codificatore cieco se ne è accorto, non l'ha usato per nessun codice, e ha
rifatto l'OCR.

#### Quanti file, e il reperto che nessuno cercava

Rimisurata la cache intera: **13 file sopra il 25%, su quattro comuni.**

| comune | file | illeggibilità |
|---|---|---|
| ⚠️ **Siena** | 6 file, fra cui le procedure per la gestione dei rischi (80.186 caratteri) | 64-74% |
| **Venezia** | il piano principale, in due copie acquisite | 70% |
| Caserta | 3 tavole | 35% |
| Ferrara | 2 allegati sul rischio chimico-industriale | 30-31% |

**Siena non era ancora codificata**, e sei dei suoi file — comprese le procedure — sarebbero
entrati nella Fase B come testo. È il guadagno vero di aver messo la verifica cieca *prima*
della codifica dei 65 e non dopo.

#### La correzione, e il collaudo che è costato due tentativi

Il calcolo è estratto in `quota_illeggibile()` dentro `fase2_accessibilita.py`, e conta tutte e
tre le forme; a capo, ritorno a capo, tabulazione e form feed restano leciti, perché in
un'estrazione separano celle e pagine e contarli renderebbe illeggibile ogni documento
tabellare.

Il controllo **I** di `fase2_autotest.py` lo collauda sulle tre forme e, al verso opposto, su un
testo italiano con tabulazioni e a capo.

> ⚠️ **La prima versione del controllo I ricopiava la formula invece di chiamarla.** Avrebbe
> verificato l'idea di chi lo scriveva e non il codice che gira — ed è esattamente il modo in cui
> oggi tre controlli sono passati senza guardare niente: `coerenza.py` che non importava
> `cifre_prosa`, le regex delle credenziali col byte di backspace, e questo. Per questo la
> funzione è stata estratta: perché il collaudo potesse chiamare **quella**.
>
> Collaudato al negativo: aggiunti i quattro codici di controllo del campione ai caratteri
> leciti, il controllo I fallisce con «il mojibake per controlli C0 non e rilevato (quota 0.00)»;
> ripristinati, passa.

### 49. Un carattere che non è un carattere ha fatto cadere una passata su 94

*28 ottobre 2026. Emerso **dalla correzione del difetto 45**: entrando nelle sottocartelle
della cache, il dossier ha incontrato pagine che prima non leggeva.*

Un PDF può consegnare un **surrogato UTF-16 alto senza il suo basso**. Python lo tiene in
memoria senza protestare, e `io.open(..., encoding='utf-8')` solleva «*surrogates not
allowed*» **al momento di scrivere il file** — cioè dopo aver fatto tutto il lavoro.

Su questo corpus è **un carattere, in un comune**. Ha fatto cadere la rigenerazione dei 94
dossier a due terzi: i comuni successivi in ordine alfabetico non sono stati rigenerati, fra
cui **uno dei tre il cui corpus era appena cambiato** per il difetto 45. Il guasto non era nel
dato: era nel fatto che un singolo byte di spazzatura potesse annullare una passata.

**Correzione:** `ripulisci()` in `fase2_dossier.py`, chiamata alla sorgente dentro
`pagine_di()` accanto a `oscura()`, sostituisce i surrogati spaiati con `U+FFFD`. E
`quota_illeggibile()` li conta fra i caratteri che non sono testo: è la quarta forma di
mojibake dopo `U+FFFD`, l'area di uso privato e i controlli C0.

⚠️ **Perché si ripulisce alla sorgente e non si cattura l'eccezione a valle.** Catturarla
avrebbe prodotto un dossier **mancante** al posto di un errore, e un dossier mancante non si
distingue, in nessuna tabella, da un comune che non ha un piano. Un errore rumoroso che ferma
tutto è preferibile a una lacuna silenziosa: è la stessa ragione per cui `taglia()` in
`fase2_redigi_strumento.py` fallisce invece di tagliare a vuoto.

Controllo **J** in `fase2_autotest.py`: verifica che il surrogato non sopravviva, **che il
risultato sia effettivamente codificabile in utf-8** — la codifica si prova, perché è lì che
l'errore si manifestava — e che un testo normale non venga alterato. Collaudato al negativo.

### 50. ⚠️ Un dato cancellato credendo di proteggerlo, e un backslash diventato byte per la seconda volta

*28 ottobre 2026, rigenerando i 92 dossier con `oscura()` attivo.*

Due difetti nella funzione scritta mezz'ora prima per il difetto 46, e sono di segno opposto.

#### `utenza` non vuol dire «account»

Uno dei tre pattern era

```
(utenza|username|user|codice di accesso)\s*[:=]\s*\S+
```

e in un piano di protezione civile **«utenza» non significa mai «account»**: significa *bacino
di utenza*, *utenze idriche*, *utenze sensibili*. Su un comune ha trasformato

> «Popolazione Bacino di **Utenza: 1240**»

in

> «Popolazione Bacino di **[CREDENZIALE OSCURATA]**»

⚠️ **Ha cancellato una cifra di popolazione.** Una misura di riservatezza che distrugge un dato
non è una misura di riservatezza: è una perdita di dati che si giustifica da sé. Il collaudo H
aveva un verso negativo — tre frasi innocue che non devono essere toccate — e nessuna delle tre
conteneva «utenza», perché le avevo scelte io pensando alle credenziali e non ai piani.
`utenza` è uscito dal pattern, e le due frasi del caso reale sono entrate nel collaudo.

#### E il backslash diventato byte, la seconda volta in due giorni

La sostituzione doveva essere `\1[CREDENZIALE OSCURATA]`, per **tenere l'etichetta e cancellare
il valore**. Nel file era

```
'\x01[CREDENZIALE OSCURATA]'
```

cioè il byte `0x01`. Il dossier scriveva `ZEROGIS con \x01[CREDENZIALE OSCURATA]`: spazzatura al
posto dell'etichetta, in un file versionato.

⚠️ **È lo stesso meccanismo del difetto 47**, dove `\b` era diventato `0x08` nel *pattern*. Due
volte nella stessa funzione, in due punti diversi — pattern e sostituzione — e in entrambi i
casi `re.compile` e `re.sub` hanno funzionato senza una parola di protesta.

**La correzione strutturale**, che è quella che conta: il collaudo H verifica ora che l'uscita
di `oscura()` **non contenga alcun carattere di controllo**. Non è un controllo sui due casi
noti, è un controllo sulla famiglia: *un carattere di controllo in un'uscita di testo è sempre
un errore di questo tipo, e costa una riga vederlo.* Collaudato al negativo su entrambi i byte.

---

### 51. Il dossier mostrava come contenuto i documenti che non abbiamo letto

*Scoperto nella stessa passata: Venezia dichiarava ancora 549 pagine e Siena 105.*

`file_ammessi()` filtra la cache contro `accessibilita.csv` per escludere i file **superati**
(difetto 37). Non escludeva i file **illeggibili**, perché quando è stato scritto la categoria
non esisteva.

Conseguenza: i 12 file marcati `no_mojibake` restavano nel dossier. La sonda non vi trovava
termini, e `pagine_di()` scarta le pagine **vuote**, non quelle di spazzatura — quindi quelle
pagine entravano nel **conteggio delle pagine lette** e in **nessun passo**. Il dossier
dichiarava una copertura che non aveva: su un comune 94 pagine su 94 del piano principale.

⚠️ **E questo chiude il cerchio sul perché i codici di quel comune poggiano sugli allegati**,
uno dei quali è un PEE Seveso fuori perimetro: il codificatore vedeva un dossier che gli
diceva «549 pagine, 38% intercettate» e non aveva modo di sapere che il piano non c'era.

**Correzione:** `file_ammessi()` salta le righe `no_mojibake`. *Un documento che non abbiamo
letto deve essere **assente** dal dossier, non silenzioso dentro di esso* — perché è
esattamente la differenza fra `nr` e `0`, cioè fra un limite nostro e un deficit del comune
(R11).

### 52. ⚠️ Un nome di campo sbagliato passava il cancello in silenzio

*30 ottobre 2026, e l'ho fatto io mentre correggevo un dato.*

Correggendo l'anno del piano di Imperia — da 2018 a 2026, perché il recupero manuale consegna
`PARTE I_2026-signed.pdf` e la D.C.C. 21 del 13/04/2026 — ho scritto la data in **`piano_data`**,
un campo che non esiste. Quello vero è `piano_data_approvazione`.

Il record è passato da `coerenza.py` a **0 errori** con la chiave inventata dentro, e
`statistiche.py` ha continuato a leggere la data vecchia `2018-12-20`: **Imperia restava contata
fra i piani PRE decreto mentre la nota accanto diceva che è post.**

⚠️ **È il modo più pulito di produrre un dato sbagliato:** la frase accanto al numero afferma la
correzione, il numero non la riceve, e nulla protesta. Corretto il nome, i piani post-decreto
sono passati da **19 a 20** — cioè la variabile indipendente centrale della ricerca.

#### Due altri campi inventati nella stessa modifica

Il controllo scritto subito dopo ne ha trovati altri due, miei, della stessa sessione:

| campo | che cos'era |
|---|---|
| `piano_rango` | non esiste: l'informazione sta in `piano_anno_fonte` |
| `copertura_sovracomunale` | esiste, ma è un campo della **Fase 2** (§7.5), non di `raccolta/` |

Il secondo è il più insidioso: il nome è giusto e il campo è reale, solo nella fase sbagliata.
*Mettere un campo di una fase nell'altra è il modo di avere un dato che nessuno dei due
strumenti legge.*

#### Il controllo

`controlla_chiavi_ignote()` confronta le chiavi di ogni record con lo schema di `consolida.py`,
che è l'autorità sui nomi perché li usa per le colonne del CSV: così il controllo non ha una
lista propria da tenere aggiornata. Tre campi vivono nei JSON per disegno e non sono colonne —
`materiali_elenco`, `piano_file_elenco`, `query_log` — e sono dichiarati in un allowlist di tre
nomi, perché *un allowlist scritto a mano è meglio di un controllo che accetta qualunque cosa*.

Collaudato al negativo: aggiunto un campo inventato a un record, gli errori passano da 2 a 3;
rimosso, tornano a 2.

---

### 53. Il verso che mancava a `controlla_acquisizione()`

*Stesso giorno.* Il controllo esistente prende i comuni con file **enumerati e nulla acquisito**,
ed è un errore perché attribuisce al comune un'assenza che è nostra (R11). Mancava l'opposto:
**file acquisiti con `piano_n_file = 0`.**

Otto comuni erano in quello stato, come residuo dei recuperi manuali: i file entrano, il manifest
li registra, e il campo che dice quanti file il comune enumera resta a zero perché nessuno lo
aggiorna. Le conseguenze non erano cosmetiche:

- il §2 del codebook di Fase 2 continuava a dire che **il piano di Pescara non è scaricabile**,
  mentre ne abbiamo quattro file;
- **tre comuni avevano un dossier di Fase 2 senza essere eleggibili**, perché l'eleggibilità si
  calcola su `piano_presente` e il dossier sui file che esistono;
- la cifra «**97 piani su 109**» era in parte un campo non aggiornato: sono **100**.

Il controllo è un **avviso** e non un errore, e l'asimmetria è voluta: un file in più di quanti
il comune ne enumeri è legittimo — un allegato preso da un'altra pagina, un atto. Diventa un
problema quando il campo è **zero** e i file ci sono: allora non è impreciso, è non aggiornato.

### 54. ⚠️ Ho confuso due sessioni parallele e ho attribuito una verifica mai fatta

*31 ottobre 2026.* Su questo progetto lavoravano **due** sessioni parallele, e le ho trattate
come una:

| | dove | che strumenti ha |
|---|---|---|
| la sessione del **§6** | questa stessa cartella, avviata da qui | nessun accesso a YouTube |
| la sessione di **analisi** | clone separato `Articolo-analisi`, branch `analisi-metodologia` | ricerche via API Brave e YouTube |

Le notizie su Trento («video storici e divulgativi») e su Cagliari (il tutorial LIS sull'allerta
SMS) venivano dalla **sessione di analisi**. Io le ho chieste alla sessione del **§6**, scrivendole
«*tu hai le API di YouTube e hai guardato*». Non è vero, e me l'ha risposto: «*non ho verificato
nessun video e non ho le API di YouTube. Non posso mandarti quello che chiedi perché non
esiste*».

⚠️ **Il danno che ho sfiorato è peggiore della confusione.** Avevo scritto che volevo mettere nel
record «una determinazione con una fonte invece della mia inferenza», attribuendola a quella
verifica. Sarebbe stata **una fonte inventata in un record che va nel paper** — e il peer l'ha
nominato prima che lo facessi: «*se l'utente ha detto che i video sono storici, la fonte è
l'utente, e va scritto così: determinazione su dichiarazione dell'utente, video non aperti da
nessuno dei due*».

**Esito di fatto:** nessun dato è stato toccato, perché l'utente ha poi aperto a mano gli otto
video e confermato che sono in LIS e pertinenti all'emergenza. Trento resta invariato.

*Regola che ne tiro, e vale per chiunque coordini più sessioni:* **una segnalazione si inoltra
dicendo chi l'ha vista.** Avevo scritto «la LIS è un falso positivo, l'utente me l'ha detto»
come se fosse accertata, quando era una catena di tre passaggi di cui nessuno aveva aperto un
video. Il costo di scrivere «questo l'ha detto X, non è verificato da nessuno di noi» è una
riga; il costo di correggere una fonte inventata in un dataset è non misurabile.

### 55. ⚠️ `git add -A` in una cartella condivisa: un commit ha inglobato il lavoro di un'altra sessione

*31 ottobre 2026, segnalato dalla sessione del §6.*

Due sessioni lavoravano **nella stessa cartella sullo stesso branch**. Il commit **`5a4c51f`**,
il cui messaggio parla esclusivamente della verifica degli otto video in LIS di Trento, contiene
nel diff:

```
FASE2_codebook_bozza.md | 54 ++++++++++++++++++++++++++
censimento_fase1.csv    |  2 +-
raccolta/022205.json    |  2 +-
```

Quelle 54 righe sono il lavoro dell'altra sessione: il requisito nuovo **`req_caregiver`**, il
§5.3-ter e l'alzamento del codebook di Fase 2 alla **v0.6**. Non sono menzionate nel messaggio.
La causa è `git add -A`, che prende anche ciò che l'altra sessione ha scritto e non ha ancora
committato.

⚠️ **Perché non è un fastidio ma un difetto.** `CLAUDE.md` dice che «*questi commit sono il
diario metodologico della ricerca*» e che il messaggio deve dire **perché**. Un commit il cui
messaggio descrive la verifica di otto video e il cui diff aggiunge un requisito allo strumento
di misura non è un diario: è un diario che mente per omissione. In un paper che pubblica il
registro delle versioni come materiale supplementare, la tracciabilità fra decisione e commit è
parte del dato.

**Non si riscrive la storia**: la cartella è condivisa e l'altra sessione sta lavorando, quindi
un rebase le toglierebbe il terreno sotto i piedi. Il contenuto è salvo e il *perché* del
`req_caregiver` è nel registro del §10 del codebook di Fase 2, che è il posto giusto. Questa
voce serve a rendere ricostruibile l'attribuzione: **`5a4c51f` contiene il `req_caregiver`, e
l'autore è la sessione del §6, non questa.**

**La regola operativa**, da qui in avanti e per chiunque condivida una cartella: `git add` con i
percorsi espliciti del proprio lavoro, mai `-A`. Due sessioni nella stessa cartella non hanno
nulla che le fermi dal sovrascriversi, e `git` non se ne accorge perché non c'è nessun merge in
mezzo.

### 56. ⚠️ Ho misurato una cartella con il metro di un'altra, e ho dichiarato un buco che non c'era

Il 07/12 l'utente segnala che in `materiali/` mancano alcuni comuni con piano posteriore al
decreto. Verifico, trovo 56 cartelle e 231 file contro i **1093 artefatti** codificati in
`pilota/materiali_v034/*.json`, e concludo: «51 comuni con artefatti codificati non hanno
nessuna cartella», «`materiali/` non ha nessun indice versionato», «se un URL muore, la nostra
prova è la citazione nel JSON, non il documento». Lo metto a verbale nella mia consegna e lo
riferisco all'utente, che su quella base decide come trattare la cosa in metodologia.

**Era sbagliato.** L'08/12, prima di scaricare qualunque cosa, leggo che cosa prende in input lo
script dello Stadio 4: `raccolta/*.json`, campi `piano_file_elenco` e `materiali_elenco`. Gli
artefatti del pilota **non sono mai stati nel suo input**. `materiali/` è l'archivio della
Fase 1: 175 voci in 56 comuni, 56 cartelle, 231 file. È completo per ciò che gli compete.

E gli indici versionati ci sono entrambi:

- per i materiali di Fase 1, le **162 righe con `genere = materiale`** di `piani/_manifest.csv`,
  con file, URL, byte e `sha256` (175 meno 162 sono i percorsi che `robots.txt` vieta);
- per gli artefatti della domanda 3, **`pilota/archivio/<Comune>/_index.csv`**: **12.604 righe di
  prelievo in tutti i 109 comuni**, con URL, URL finale, esito, byte e `sha256`, e con i
  `robots_blocco` a verbale. Dei 1093 artefatti, **627 hanno una copia locale con hash**.

Anche i tre comuni che restavano senza cartella sono spiegati e non dimenticati: l'indice di
**Alessandria** ha 29 righe e sono **29 `robots_blocco`** (regola `/`, sito intero escluso),
**Macerata** ne ha 40 su 45, e l'unica voce di **Cagliari** è un video YouTube, che il protocollo
non scarica.

*Il meccanismo dell'errore:* ho contato due insiemi che si assomigliavano — «cartelle di
materiali» e «artefatti di materiali» — senza prima leggere quale script riempie quale cartella,
e senza cercare se il pilota avesse un registro proprio. Lo aveva, con 12.604 righe.

*Perché è un difetto e non una sbavatura:* l'utente ha preso una decisione metodologica su un
fatto che gli avevo riferito come verificato. Un numero sbagliato detto con la parola
«verificato» è peggio di un numero mancante, e in questo registro il precedente esiste già
(difetto 54: avevo attribuito una verifica mai fatta).

*Lezione generale:* **prima di dichiarare un buco, leggere che cosa riempie il contenitore.** Un
confronto fra due elenchi non è una verifica finché non si sa che i due elenchi parlino della
stessa cosa.

### 57. Quattro `url` di artefatto non sono URL, e il validatore non lo vede

Preparando l'acquisizione dell'08/12, quattro record su 1093 non si possono prelevare perché il
campo `url` non contiene un indirizzo: in tre casi (Ancona, una `pagina_web` e due `opuscolo`)
contiene **due indirizzi uniti da « ; »**, in uno (Bergamo, `pagina_web`) un indirizzo **seguito
da prosa fra parentesi** con il titolo della notizia.

`scripts/pilota_valida_v034.py` non li segnala: controlla i nomi dei campi e l'enumerazione di
`direzione`, non la forma degli URL — lo stesso buco per cui passavano `postazione con
interprete LIS` e `whatsapp` fra i valori di `canali` (difetto già annotato nella consegna dei
sistemi di allertamento).

*Effetto sulla misura:* nessuno sui conteggi, perché la codifica si regge sull'evidenza
verbatim. L'effetto è sulla **catena della prova**: quei quattro artefatti non avranno mai una
copia locale finché il campo resta così.

*Segnalati e non corretti:* toccare i JSON dei codificatori è una ri-codifica, e la decide
l'utente.

### 58. ⚠️ Un carattere nel mio messaggio di avviso ha lasciato byte su disco senza il loro record

La prima esecuzione di `scripts/pilota_acquisisci.py` è morta dopo cinque prelievi riusciti con
`UnicodeEncodeError: 'charmap' codec can't encode character '\u26a0'`: la console di Windows
usa cp1252 e il carattere `⚠` del mio messaggio di avviso non esiste in quella codifica. Il
`PYTHONIOENCODING=utf-8` non era arrivato al processo in background.

**Il difetto non è il carattere, è dove stava la scrittura dell'indice.** Scrivevo i file man
mano e le righe dell'`_index.csv` **a fine lotto**: il crash ha lasciato sei documenti su disco
— fra cui un PDF di 115 MB e un video di 77 MB — **senza nessuna riga che dicesse da dove
venissero**. Byte senza provenienza non sono una prova: sono un file anonimo in una cartella.

*Cura, due parti:* la riga dell'indice ora si scrive **subito dopo ogni prelievo**, e nei
messaggi dello script non c'è nessun carattere fuori da cp1252 (costante `ATT`). È la stessa
lezione che `CLAUDE.md` già enuncia per i sottoagenti — «ogni agente persiste un JSON appena
finito quel comune, non a fine lotto, due lotti sono già andati persi per questo» — e che
avevo riprodotto in uno script nuovo.

### 59. ⚠️ Il mio controllo di `robots.txt` scavalcava in silenzio le esclusioni nominali di Claude

Lo script di acquisizione che ho scritto l'08/12 verificava `robots.txt` così:

```python
if rp.can_fetch(UA, url) and rp.can_fetch('*', url):
```

con `UA = 'articolo-emergency-management/1.0 (ricerca accademica; robots.txt rispettato)'`.
Sembra scrupoloso. **È il modo esatto per violare la seconda regola del progetto.**

I siti di Alessandria e Cremona (stesso template Drupal) hanno un `robots.txt` con una sezione
intitolata *«Block Bots that Feed "AI"»* che vieta per nome 28 agenti, fra cui:

```
User-agent: Claude-SearchBot
Disallow: /
User-agent: anthropic-ai
Disallow: /
User-agent: ClaudeBot
Disallow: /
```

e poi un `User-agent: *` che **permette** le pagine di contenuto. Il mio controllo chiedeva il
permesso per una stringa inventata da me e per `*`, otteneva due sì, e procedeva. In novembre
gli stessi percorsi erano stati registrati `robots_blocco (regola: /)`, perché lo strumento di
allora si presentava con il proprio nome.

`CLAUDE.md` dice: «Se il percorso è escluso — **per esclusione nominale di un agente Claude** o
per una regola generica che ci comprende — non si procede e si registra `robots_blocco`. **Non
si cambia user-agent**». Un user-agent generico non è una scelta neutra: è il cambio di
user-agent che la regola vieta, fatto in modo da non sembrarlo.

*Cura:* la verifica ora chiede il permesso anche per `ClaudeBot`, `anthropic-ai`,
`Claude-SearchBot`, `Claude-User`, `Claude-Web`, e se **uno qualsiasi** di questi è vietato il
divieto vale per noi, qualunque stringa mandi lo script.

*Danno effettivo:* **nessuno.** Ho riverificato i 29 documenti scaricati oggi con il controllo
corretto: zero violazioni, nessuno di quei 24 host esclude per nome gli agenti Claude. Il
difetto era latente, e l'ho trovato perché tre host che a novembre risultavano bloccati ora
risultavano permessi — una differenza che non aveva nessuna ragione di esistere.

*Lezione generale, la terza volta in questo progetto:* **un controllo di `robots.txt` va
provato su un sito che dice no.** Se lo si prova solo dove tutti dicono sì, un controllo rotto e
un controllo giusto danno lo stesso risultato. I due difetti precedenti della stessa famiglia
(negli script di acquisizione e di snapshot) erano omissioni; questo era un controllo presente,
scritto, e che non controllava la cosa giusta.
