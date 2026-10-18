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
