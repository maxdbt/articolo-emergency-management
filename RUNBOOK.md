# Runbook — che cosa resta da fare, e perché va fatto in locale

Stato al **18 ottobre 2026**: **Fase 1 chiusa, 109 comuni su 109.** Codebook v1.23,
`scripts/coerenza.py` a 0 errori e 0 avvisi, `censimento_fase1.csv` e `log/statistiche.md`
rigenerati, analisi in `RISULTATI_fase1.md`, sintesi in `SINTESI_esecutiva.md`.

Quello che resta non è raccolta: è **congelare le prove**, chiudere le verifiche aperte e
rifare l'affidabilità su basi valide.

---

## Perché in locale, e non in cloud

Tre ragioni distinte, e solo la terza è una limitazione tecnica:

1. **Il container cloud è effimero.** Viene distrutto a fine sessione. Tutto ciò che non è
   dentro git muore con lui — e `piani/`, `materiali/` e `snapshot/` sono in `.gitignore`
   per scelta, perché un repository non è un archivio di PDF: contiene il codice che li
   recupera e il manifest che li identifica, non i byte. Scaricare 676 documenti in cloud
   significa consumare banda dei server comunali per produrre file che nessuno rivedrà.
2. **I documenti già archiviati stanno sul tuo disco.** Lo scarico è incrementale: in
   locale riprende da dove era, in cloud ripartirebbe da zero.
3. **`scripts/ocr.ps1` usa le API OCR di Windows** e in cloud non gira.

In locale non c'è niente da configurare. Il primo comando è sempre:

```
git pull origin master
```

**Dove sta il progetto.** `C:\Users\07500932\Articolo Inclusive Emergency Plans\articolo-emergency-management`,
spostato il 18/10/2026 fuori da `G:\Il mio Drive`. Il motivo: Google Drive sincronizza anche
la cartella nascosta `.git`, e se lo fa mentre git sta scrivendo può corrompere la
cronologia. Il trasloco è stato fatto **clonando da capo da GitHub** invece di spostare la
cartella, così `.git` non è mai stato mosso; l'originale su Drive è stato rinominato e non
va usato. I documenti di `piani/`, `materiali/` e `snapshot/` sono gli unici file che vanno
copiati a mano, perché su GitHub non ci sono.

---

## Ordine di esecuzione

**Fatto il 18/10/2026:** il passo 1 (registro di raggiungibilità congelato, 341 URL su 368)
e una prima esecuzione del passo 2, che ha però rivelato tre difetti da correggere prima di
rifarla.

```
1. snapshot ✅  →  2. scarico documenti ⚠️ da rifare dopo i fix
                            ↓
                   3. accessibilità dei documenti  (automatica, nessun giudizio umano)
                            ↓
4. OCR  →  5. gli 8 comuni bloccati da robots  →  6. Viterbo  →  7. i 18 a confidenza bassa
                                                                        ↓
                                                      8. affidabilità sui 58 non nominati
```

Il passo **3 non aspetta il 2**: gira sui documenti già scaricati e dà subito un risultato
pubblicabile. Lo riesegui dopo aver corretto lo scarico, sui file giusti.

---

## 1. Congelare le prove — `snapshot.py`

```
python -I scripts/snapshot.py --solo-verifica    # prima: solo stato HTTP, non salva
python -I scripts/snapshot.py                    # poi: salva le copie
```

**Perché è il passo più urgente di tutti.** Il censimento ha documentato *mentre lo faceva*
che i siti comunali marciscono: 12 piani non reperibili, portali in migrazione, domini
dismessi, sezioni commentate nell'HTML, due comuni con i documenti vivi e la pagina morta.
Ogni URL citato in `RISULTATI_fase1.md` è una prova che oggi regge e fra sei mesi può non
reggere più. Quando un revisore aprirà le note e troverà un 404, la differenza fra «il
comune non lo pubblicava» e «il comune l'ha tolto dopo» la fa solo una copia datata.

Wayback non è utilizzabile in scrittura (429 sull'API di disponibilità, timeout su
`/save/`: verificato, non è un limite dei nostri strumenti), quindi la regola **R7** del
codebook prescrive l'archiviazione locale: HTML, data e hash SHA-256.

**Che cosa produce.** `snapshot/<id_comune>/` con le copie e un `_index.csv`, più
`snapshot/_stato.csv`.

⚠️ **`snapshot/_stato.csv` va committato.** È l'unica eccezione nel `.gitignore`
(`!snapshot/_stato.csv`): è piccolo, ed è la prova di che cosa era raggiungibile e quando.
Gli URL che non rispondono più sono il dato più interessante che produce — misurano il
decadimento della pubblicazione fra la rilevazione e oggi, che è un risultato del paper e
non un sottoprodotto tecnico.

```
git add snapshot/_stato.csv && git commit -m "Stato di raggiungibilità al <data>"
```

## 2. Acquisire i documenti — `scarica.py`

```
python -I scripts/scarica.py --dry-run     # elenco di cosa farebbe, non tocca la rete
python -I scripts/scarica.py               # scarica nello staging
python -I scripts/scarica.py --pubblica    # staging validato -> piani/ e materiali/
python -I scripts/audit_robots.py          # conformità robots.txt di quanto scaricato
```

**Perché.** Senza i documenti la Fase 2 non esiste: la Fase 1 misura *chi ha partecipato*,
la Fase 2 misura *che cosa c'è scritto nel piano*, e per quella servono i testi.

**Numeri verificati con il `--dry-run`:** **676 file testuali** da scaricare, su 1.862 URL
censiti (1.689 file di piano in 88 comuni, 173 materiali in 55). La differenza sono le
**cartografie**, che non vengono scaricate ma elencate in `piani/_cartografie.csv`: pesano
moltissimo e per la Fase 1 non servono.

Lo script rispetta già i vincoli: tetto di 300 MB per comune e 40 MB per file,
`robots.txt` verificato prima di ogni host e **in caso di dubbio non si scarica**,
rinomina secondo la convenzione `<Slug>_<anno>[_NN]_<Argomento>.pdf`, calcola gli hash e
scrive `piani/_manifest.csv`. Lo staging è fuori da Google Drive: si sincronizza solo ciò
che è validato.

### ⚠️ Lo scarico è stato eseguito, e tre difetti vanno corretti prima di rifarlo

Eseguito il 18/10/2026: **600 file**, di cui **131 non sono il documento che credevamo**.
Diagnosi completa in `log/difetti_strumenti.md`, voci 11 e 12. I tre difetti, in ordine di
gravità:

**(a) Le ricette di piattaforma non vengono applicate.** Il codebook le documenta al §7 —
`/++api++/` e `/@@download/file` per Plone, gli URL S3 per Municipium, `content/contents`
per MyPortal — ed esistono esattamente per non chiedere l'URL della pagina e portarsi a casa
il guscio della SPA. `scarica.py` non le usa. *Firma del problema:* i 17 file di **La
Spezia** pesano tutti fra 411.310 e 411.450 byte, cioè la stessa pagina HTML con nomi
diversi.

**(b) `estensione()` battezza `.pdf` tutto ciò che non si dichiara altrimenti**
(`default='.pdf'`), e sui portali moderni l'URL quasi mai porta un'estensione. Lo script
poi ispeziona il contenuto, capisce che non è un PDF, scrive `formato = non_pdf` nel
manifest — **e lascia il file con quel nome**. Il nome mente, e la verità sta in una colonna
che nessuno a valle leggeva. Il file va salvato con l'estensione del formato **realmente
ricevuto**.

**(c) Un file marcato `non_pdf` viene pubblicato lo stesso.** Dovrebbe finire in
quarantena, non in `piani/` accanto ai documenti veri.

### I 25 comuni da recuperare, e il perché di ciascuno

*Ricavato dai dati il 19/10/2026 incrociando `censimento_fase1.csv`, `piani/_manifest.csv` e
`fase2/accessibilita.csv`. Sostituisce l'elenco precedente, che mescolava problemi diversi.*

Dei 109 comuni, **97 hanno un piano** secondo la Fase 1 (gli altri 12 non ce l'hanno: non è
un problema di scarico). Di quei 97, la Fase 2 ne misura **72**. I 25 mancanti si dividono in
tre famiglie, che richiedono **interventi diversi**:

**(1) Mai tentati — zero righe nel manifest (13 comuni)**
Agrigento, Alessandria, Bari, Caltanissetta, Enna, Foggia, Imperia, Macerata, Novara,
Potenza, Salerno, Torino, Vibo Valentia.
→ Non è un difetto di `scarica.py`: è che per questi comuni **non c'erano URL da cui
scaricare**. Quattro sono `attestato_non_pubblicato` (Milano, Pescara, Salerno, Agrigento:
il piano esiste, il comune non lo pubblica) e per quelli non c'è nulla da recuperare — vanno
**esclusi dal denominatore con motivazione**, non riscaricati. Per gli altri va rifatta la
ricerca della fonte, cioè **Stadio 2**, non lo Stadio 4.

**(2) Tentati ma nessun file conservato (5 comuni)**
Ancona (2 tentativi), Firenze (5), Cosenza (1), L'Aquila (1), Pescara (1).
→ Qui `scarica.py` ha provato e non ha tenuto nulla. **Da diagnosticare uno per uno** prima
di correggere: può essere il tetto di 40 MB per file (Ancona ha un PDF da 50 MB, noto), un
404, o la deduplica per hash.

**(3) File conservati ma nessuno leggibile (7 comuni)**
La Spezia (17 file), Rimini (5), Reggio nell'Emilia (4), Rieti (4), Lecce (2), Barletta (1),
Taranto (1).
→ **Questi sì sono i tre difetti (a), (b) e (c).** Sono gusci di SPA scaricati al posto dei
documenti. Si risolvono applicando le ricette di piattaforma del §7 del codebook.

**(4) Parzialmente leggibili — non bloccanti, ma da rifare insieme (6 comuni)**
Forlì (2 file leggibili su 12), Pesaro (1/6), Caserta (1/3), Trento (2/3), Ragusa (25/28),
Messina (16/18).
→ Sono già nel denominatore, ma con una parte dei documenti mancante: le loro cifre sono
**limiti inferiori**.

⚠️ **Il manifest conta i tentativi, `piani/` i file conservati, e i due numeri divergono
molto** (Taranto: 23 righe nel manifest, 1 file; Rimini 11 → 5; Trento 12 → 3). Probabile
deduplica per hash — gusci identici con nomi diversi collassano in un file solo. **Va
verificato prima di interpretare qualunque conteggio di file.**

### ⚠️ Il tetto del denominatore è 91, non 97

*Correzione del 19/10/2026: il giorno prima avevo scritto 97, ed era sbagliato.*

**Sei dei 25 sono `attestato_non_pubblicato`** — Agrigento, Caltanissetta, Cosenza, Enna,
Pescara, Salerno. In quei comuni una pagina istituzionale viva attesta il piano **con numero
e data dell'atto**, ma i documenti non sono pubblicati: non c'è nulla da scaricare, né oggi
né dopo qualunque correzione di `scarica.py`. Tutti e sei stanno nelle famiglie (1) e (2)
qui sopra, e vanno **esclusi dal denominatore con motivazione**, non inseguiti.

I 109 capoluoghi si dividono quindi così, e la somma chiude:

| | n | che cosa sono |
|---|---|---|
| già misurati in Fase 2 | **72** | |
| **recuperabili** | **19** | il piano è pubblicato e il nostro scarico non l'ha preso |
| `attestato_non_pubblicato` | **6** | il piano esiste, il comune non lo pubblica |
| `piano_presente = nr` | **12** | nessun piano reperibile online |
| **totale** | **109** | |

**Il tetto raggiungibile della Fase 2 è dunque 91 comuni su 109.** I 18 esclusi non sono un
buco del nostro lavoro: sono **un risultato della Fase 1**, e vanno riportati come tale —
*18 capoluoghi su 109, il 16,5%, non rendono leggibile online un piano di emergenza*. Per
una Fase 2 che misura il contenuto del documento sono fuori per costruzione: non si può
codificare il contenuto di un documento che non esiste.

⚠️ **Un caso dei 12 è ancora incerto: Viterbo**, che il RUNBOOK §6 prescrive di rifare da
zero. Se il piano salta fuori, i numeri diventano 92 e 11.

⚠️ **Finché non è fatto, su quei comuni non si afferma nulla riguardo ai documenti**: non
li abbiamo mai avuti. Attribuire loro PDF malformati sarebbe **R11** applicato alla Fase 2.

Da verificare anche i **21 `.zip` e l'`.xls`** marcati `non_pdf`: sono probabilmente
documenti veri dentro un archivio, e vanno estratti invece che scartati.

## 3. Misurare l'accessibilità dei documenti — `fase2_accessibilita.py`

> ⚠️ **Prima di lanciare una passata, sempre:**
> ```
> python -I scripts/fase2_autotest.py
> ```
> Dura meno di un secondo, non tocca nessun PDF, e deve dire «Tutti i controlli
> passati». **Se fallisce, non si lancia la passata:** una passata spesa su uno strumento
> difettoso va rifatta. Esiste perché cinque passate su `piani/` sono state spese così, e tre
> erano evitabili — i difetti erano tutti verificabili senza eseguire niente.

```
python -m pip install pypdf fonttools
python -I scripts/fase2_accessibilita.py                      # su piani/
python -I scripts/fase2_accessibilita.py --cartella materiali
python -I scripts/fase2_accessibilita.py --cartella snapshot  # le pagine HTML archiviate
git add fase2/ && git commit && git push
```

**Perché per primo fra i passi di Fase 2.** È l'unico parametro **misurabile senza giudizio
umano**: niente codebook, niente doppia codifica, niente arbitrato. La bozza di Fase 2 lo
indica come «potenzialmente il risultato più efficace del paper» — quanto è accessibile il
documento che pianifica l'inclusione — e si ottiene in minuti.

Misura: PDF taggato (`/StructTreeRoot`), lingua dichiarata (`/Lang`), titolo nei metadati,
testo estraibile o scansione, peso, pagine. Per i documenti **HTML** misura gli equivalenti:
attributo `lang`, presenza di intestazioni, testo alternativo alle immagini. Un piano
pubblicato in HTML **non è un errore**: per un lettore di schermo è spesso meglio di un PDF.

⚠️ **Un PDF taggato non è un PDF accessibile.** La `/StructTreeRoot` è condizione necessaria
e non sufficiente: Word e LibreOffice la inseriscono da sé, anche quando la struttura è
inservibile. La prima passata dava il 51% di taggati, uniforme fra documenti di 5 e di 700
pagine — un dato così piatto misura **quale software ha generato il file**, non una scelta.
Va riportato come «hanno una struttura di tag», e per dire qualcosa sull'accessibilità vera
servono controlli più fini (`/Alt` sulle figure, ordine di lettura, intestazioni).

Lo script produce anche la **sonda di fattibilità** della codifica di contenuto: le
occorrenze dei termini della disabilità **per singolo termine e con il numero di pagina**.
La misura del lavoro che resta non è il numero di piani, è il **numero di pagine da
leggere**, che lo script stampa.

### Questa passata va rifatta una volta, e una volta sola

Due modifiche del 18/10/2026 (voci 16-17 dei difetti) cambiano che cosa la sonda misura, e
richiedono di rileggere il testo:

- **i cinque tipi di disabilità che la norma elenca** — motoria, uditiva, visiva,
  intellettiva, supporto sanitario — più le misure che le Indicazioni attaccano a ciascuno,
  e l'incrocio «nomina il gruppo» × «gli dà il canale». Prima si cercava solo `disabil*`, e
  un piano che scrive «persone sorde» era invisibile;
- **il totale delle pagine contate una volta sola** invece di una volta per termine.

```
python -I scripts/fase2_accessibilita.py            # ricostruisce la cache: è la passata lunga
python -I scripts/fase2_accessibilita.py --cartella snapshot
```

⚠️ **Costa come le precedenti — ed è l'ultima che costa.** Il testo estratto finisce in
`fase2/_cache/` (non versionata, si ricrea da `piani/`): da lì in avanti cambiare la lista
dei termini e rilanciare **dura minuti**, perché si riconta su un testo già estratto. La
cache serve anche da ripresa: se l'esecuzione si interrompe, basta rilanciarla e riparte da
dove era, invece di ricominciare. Un documento riscaricato invalida da sé la propria voce
(la validità è legata a dimensione e data del file). `--ignora-cache` forza la
riestrazione completa.

## 4. OCR delle delibere in scansione

```
python -I scripts/ocr_delibere.py     # misura l'estraibilità e passa all'OCR le peggiori
```

**Perché.** Un atto che esiste ma non si legge produce lo stesso risultato di un atto che
non esiste — e la lettura dell'atto è ciò che converte un'assenza *osservata* in un'assenza
*documentata*, cioè la cifra principale dei risultati.

| Comune | situazione |
|---|---|
| **Napoli** | delibera letta ma `pdf_non_estraibile`: l'istruttoria completa resta fuori |
| **Fermo** | idem — ed è il caso della conferenza di servizi a 18 enti, il più ricco del dataset |
| **Novara** | delibera `non_reperibile` + PDF del piano senza trailer/xref e con font illeggibili. È anche un `post` che poggia su un'inferenza: va chiuso leggendo l'atto |
| **Trieste** | la delibera è una scansione, **letta per rendering visivo**. Il punto chiave è già citato, ma l'elenco completo dei soggetti richiede OCR |

## 5. Gli otto comuni dove `robots.txt` ci ha fermati

**Perché serve una persona.** Il protocollo vieta di aggirare l'esclusione: niente cambio
di user-agent, niente alias dell'host. Ma il divieto vale per i **crawler automatici** — un
essere umano che apre il sito con il proprio browser non viola nulla. In questi otto comuni
il risultato attuale misura il nostro vincolo, non il comune, e per **R11** non si può
attribuire loro un deficit che è nostro.

| Comune | che cosa manca | gravità |
|---|---|---|
| **Cremona** | piano non reperito, confidenza bassa | ⚠️ alta |
| **Pavia** | piano non reperito, confidenza bassa | ⚠️ alta |
| **Campobasso** | piano non reperito, confidenza bassa (piano `post` del 26/01/2026) | ⚠️ alta |
| **Vercelli** | piano non reperito, confidenza bassa | ⚠️ alta |
| **Chieti** | piano non reperito, confidenza media | media |
| **Macerata**, **Massa**, **Prato** | piano trovato, confidenza bassa | media |

Per **Como, Pavia, Enna e Prato** una fonte ufficiale attesta l'assenza del piano: sono gli
unici candidati legittimi a `piano_presente = no` ai sensi di **R4**. Ovunque altro
l'esito negativo resta `nr`.

Che cosa fare: aprire il sito nel browser, cercare il piano e la delibera, e se si trovano
aggiornare il JSON del comune in `raccolta/` — poi rigenerare (passo 6 qui sotto).

## 6. Rifare Viterbo da zero

Il record fu scritto mentre il suo agente veniva terminato ed è **internamente
contraddittorio**: le note dicono che il sito era irraggiungibile, ma `ostacoli_tecnici`
dice `nessuno`. Ho applicato la regola conservativa (`si` → `nr`) e l'ho segnalato invece
di inventare un valore di ostacolo che nessuno aveva osservato. Va ricodificato
integralmente, non corretto.

## 7. I diciotto comuni a confidenza bassa

L'Aquila, Potenza, Catanzaro, Salerno, Viterbo, Imperia, Milano, Monza, Asti, Novara,
Lecce, Agrigento, Caltanissetta, Catania, Enna, Arezzo, Grosseto, Aosta.

*(Sono 25 in tutto: gli altri 7 sono i comuni bloccati da `robots.txt` del passo 4.)*

**Perché.** `confidenza = bassa` è una dichiarazione del codificatore che il dato regge
poco: il campo esiste proprio per instradare queste verifiche, e lasciarle aperte
significa pubblicare numeri che sappiamo fragili.

Due hanno priorità perché toccano la **variabile indipendente centrale**:

- **Pescara** — la conferma dell'atto è la verifica a più alto valore del censimento.
- **Novara** — `post` ricavato dalla *convocazione* del Consiglio, non dalla delibera.

E una chiude l'unico valore indeterminato dei 109:

- **Trento** — `2025_indeterminato` perché l'atto di approvazione della revisione 2025 non
  è reperibile. Il testo pubblicato cita fatti posteriori al 22/03/2025 (Sindaco proclamato
  il 06/05/2025, Giunta costituita il 12/05/2025, schede «primavera 2025»), quindi è
  quasi certamente `post` — ma **R6-bis** impone di escludere che la revisione sia solo
  *adottata* mentre resta in vigore il piano 2015. Solo l'atto lo chiude.

## 8. L'affidabilità, rifatta su basi valide

**Perché va rifatta.** La doppia codifica cieca sui 12 comuni del campione interim ha un
difetto **strutturale**, non riparabile: il codebook **nomina 11 di quei 12 comuni** nei
propri esempi, quindi il secondo codificatore non era davvero cieco. Il κ che ne esce non
misura la chiarezza dello strumento.

Si rifà su un campione dei **58 comuni che il codebook non nomina**, doppia-codificati in
cieco dall'inizio, con il secondo codificatore sempre di **modello diverso** dal primo —
un κ fra due istanze dello stesso modello misurerebbe il bias condiviso invece della
chiarezza del codebook.

```
python -I scripts/affidabilita.py
```

Le due avvertenze che quel file dichiara in testa vanno **sempre** riportate con i numeri:
il **paradosso di Cohen** (marginale costante, κ che collassa a 0 con il 92% di accordo:
si riportano AC1 di Gwet e Brennan-Prediger, entrambi ≈ 0,9) e la cecità parziale.

---

## Dopo ogni modifica ai dati

```
python -I scripts/coerenza.py      # 0 errori obbligatorio, è il cancello
python -I scripts/consolida.py     # rigenera censimento_fase1.csv
python -I scripts/statistiche.py   # rigenera log/statistiche.md
```

`censimento_fase1.csv` è **generato**: non si modifica a mano, mai. La fonte di verità sono
i 109 JSON in `raccolta/`. `RISULTATI_fase1.md` e `SINTESI_esecutiva.md` sono invece
analitici e si aggiornano a mano.

**Se una regola del codebook cambia**, va alzata la versione, aggiunta una riga al registro
del §8 con la motivazione e il caso che l'ha generata, e ri-codificati i comuni toccati. È
quel registro, non la tabella finale, che rende la misura contestabile da un revisore.

---

## Vincoli che non si violano

`robots.txt` si verifica **prima** di interrogare un host, e l'esclusione — nominale o
generica — ferma la rilevazione su quell'host. I CAPTCHA non si risolvono mai. I blocchi
WAF non si aggirano: si registrano in `ostacoli_tecnici` e si cerca l'atto altrove.
~1 richiesta al secondo per dominio, header `From: max.dbt@gmail.com`, timeout espliciti,
due tentativi poi si passa oltre, `HEAD` invece del download completo.
**Nessun elenco nominativo di persone con disabilità viene conservato.**

---

## Questioni aperte, da decidere insieme

| | |
|---|---|
| **Accesso civico** | per i comuni `attestato_non_pubblicato` (Milano, Pescara, Salerno, Agrigento) è l'unica via al contenuto del piano: in Fase 2 trasformerebbe un'esclusione in un dato. Un silenzio ha un termine di legge ed è a sua volta un dato |
| **Tavola regionale Campania** | un agente ha segnalato un errore di fatto nel §2.2 del codebook. **Non verificato in modo indipendente, quindi non corretto** |
| **Ratifica del Consiglio di Palermo** | da verificare |
| **Caserta** | adozione contro approvazione (R6-bis) |
| **Isernia** | anno del piano irrisolto: la migrazione del sito ha reso irreperibili sia l'atto sia l'anno |
| **Lucca** | l'«Allegato A» può essere un elenco **prescrittivo** del progetto CiVa invece dell'elenco di chi è stato consultato. Da riaprire leggendo l'allegato |
| **Pistoia e Palermo** | i due atti sul confine del discriminante organo/ufficio (v1.23). Con la lettura restrittiva gli zeri documentati passano da 40 a 38: è una sensibilità da dichiarare, non da nascondere |
