# Runbook — che cosa resta da fare, e perché va fatto in locale

## ⚠️ STATO AL 28 OTTOBRE 2026 — LA FASE B È FERMA AL CANCELLO

**Questa sezione supera tutto ciò che segue.** Le sezioni più sotto sono il diario del 24-26
ottobre e restano per il verbale: la priorità su Trento è **chiusa** (Trento è codificato, somma
18, la più alta del corpus), e il pilota a cui si riferiscono è stato rifatto.

### Che cosa è accaduto

La **Fase A** — la doppia codifica cieca sullo strumento v0.3, dodici comuni, tre codificatori
Sonnet indipendenti — è stata eseguita e **non ha superato il proprio cancello**:

| | |
|---|---|
| accordo esatto sul confine 1/2 | **0,306** (soglia dichiarata: 0,60) |
| escludendo i due comuni con corpus difettoso | **0,282** — peggiora, quindi non è la contaminazione |
| `req_formazione_esercitazioni`, accordo esatto su 12 comuni | ⚠️ **0,000**, e l'AC1 pesato lo chiama «discreto» |
| tutti i requisiti: AC1 pesato contro accordo esatto | **0,863** contro **0,337** |

⚠️ **La Fase B non parte.** Codificare 65 comuni con una scala il cui gradino centrale non si
riproduce produrrebbe 65 record che misurano chi li ha codificati. Verbale completo in
`log/arbitraggio.md`, rapporto in `log/fase2_affidabilita_v03.md`.

### La decisione che blocca tutto, e che è dell'utente

Il §6 va riscritto con **regole di decisione esplicite** al posto di «soggetto e procedura», e i
tre codificatori hanno consegnato l'ordine del giorno: **34 segnalazioni convergenti su nove
domande**, ciascuna con la frase esatta che non li ha decisi (elencate nel verbale). Due sono
contraddizioni interne del codebook.

Resta da decidere **su quale lettura ancorare la riscrittura**: la mia, o quella — più bassa e
convergente — dei tre codificatori. Il disaccordo è sistematico, non casuale: dico 2 dove loro
dicono 1 in 38 casi contro 7, e **nessuno dei tre ha usato il codice 3**, che io ho usato
quattordici volte. È un cambio di regola, quindi impone la ricodifica dei 29 record esistenti e
una nuova Fase A.

### Che cosa è stato fatto nel frattempo, e non va rifatto

- **Fase C chiusa.** Degli undici atti recuperati a mano, nove erano già letti. Firenze e
  Barletta passano a zero documentato: gli zeri documentati da un atto vanno da 39 a **41 su
  102**.
- **Sette difetti degli strumenti**, voci **44-51** di `log/difetti_strumenti.md`. I tre più
  gravi: la redazione cieca cancellava gli enunciati di regola (quindi **lo 0,438 del pilota non
  misurava la scala**); il dossier non entrava nelle sottocartelle della cache (**810 pagine
  invisibili**, e su Caserta il piano vero); una **credenziale PEC** ricopiata in un file
  versionato.
- **Due controlli nuovi nel cancello:** `scripts/cifre_prosa.py`, che verifica le cifre scritte
  a mano nelle analisi contro i record (**otto erano alla deriva**), e `controlla_atto_muto()` in
  `coerenza.py`.
- **I corpora corretti**, e sono il quadro onesto: Caserta 133 → **343** pagine, Pesaro 169 →
  **307**, Alessandria 331 → **370**; Siena 105 → **28** e Venezia 549 → **455**, perché i file
  illeggibili sono ora esclusi invece di essere silenziosi dentro il dossier.

### ⚠️ Da riaprire quando il §6 è deciso

Oltre ai 29 che la ricodifica tocca comunque: **Caserta, Pesaro e Alessandria** (codificati su
un corpus incompleto), **Venezia** (il piano principale non era mai stato letto da nessuno
strumento) e **Ascoli Piceno** (mancano la Relazione Generale e tre allegati, e
`fase2_eleggibilita.py` non lo segnala né può segnalarlo).

### Una decisione di riservatezza, non di metodo

Il piano di Genova contiene in chiaro l'ID e la password di una casella PEC della protezione
civile comunale. Il dossier l'ha ricopiata e **la credenziale è in tre commit** di questo
repository, che è **privato**. Lo strumento ora la oscura e i dossier sono puliti, ma restano
due scelte che sono dell'utente: **riscrivere la storia di git**, e **avvisare il comune** —
perché il segreto è nel loro PDF pubblico e noi non possiamo togliercelo da lì.

---

## ⚠️ PRIORITA' AGGIUNTA IL 26/10/2026: Trento

Trento e' **l'unico dei 109 comuni che ha prodotto materiali in LIS**: otto video sul piano di
protezione civile, pubblicati il 19/11/2025, realizzati con l'**ENS** e il Tavolo Graziella
Anesi, registrati in Fase 1 con otto URL (`materiali_tipo = opuscolo|video|lis|lingua_straniera`).
Ha anche `coinvolgimento_disabili = 2`, uno dei quattro piu' alti del campione.

**E non e' ancora codificato in Fase 2**, benche' i suoi 198 pagine di piano siano in cache e
leggibili. E' il caso piu' importante dei 66 restanti, per due ragioni:

1. e' il solo comune in cui si puo' verificare se il piano **prescriva** il formato che il
   comune **produce**, cioe' se la catena si chiuda. Su 24 comuni codificati la catena si
   chiude una volta sola, e per la lingua straniera;
2. con `coinvolgimento = 2` e materiali in LIS realizzati **con l'ENS**, e' il candidato piu'
   forte alla cella «processo presente + contenuto ricco» della tabella del §1 — la sola cella
   del disegno che nessun caso ha ancora occupato.

Il controllo che mancava e' ora in `scripts/fase2_incrocio_materiali.py` (voce 43 dei difetti).

---

## Stato al 24 ottobre 2026 — la Fase 2 e' cominciata

**Il decreto e' stato verificato sulla fonte** (23/10) e il codebook di Fase 2 e' alla
versione **0.2**: i §5.2 e §5.3 sono rinumerati sull'articolato reale, un requisito su otto
e' stato eliminato perche' non esiste nel decreto, e il PDF ufficiale e' archiviato in
`bibliografia/fonti/`.

**Il pilota su 10 piani e' chiuso** (24/10). I record stanno in `fase2/codifica/*.json`, il
quadro in `fase2/QUADRO_codifica.md` (generato), il verbale in `log/arbitraggio.md`.
Strumenti nuovi: `fase2_dossier.py`, `fase2_cerca.py`, `fase2_eleggibilita.py`,
`fase2_quadro.py`.

**Quattro difetti trovati dal pilota**, due dei quali spingevano i codici verso l'alto: voci
**37** e **38** di `log/difetti_strumenti.md`. E il §7 del codebook di Fase 2 e' passato da
sette falsi positivi previsti a una trentina trovati.

⚠️ **I 66 comuni restanti non si codificano ancora.** Prima vanno chiuse tre cose, nell'ordine:

1. **La doppia codifica cieca del pilota** con un modello diverso (§8.5). La scala 0-3 e' piu'
   interpretativa di quelle della Fase 1 e il confine 1/2 -- che e' il discriminante del paper
   -- non e' ancora stato messo alla prova da un secondo codificatore.
2. **Le due decisioni sui campi senza varianza**: `ob_applicabilita_misure` vale 2 in nove casi
   su nove, `req_coordinamento` in sette su nove.
3. **La decisione sul punteggio aggregato** (§9.2), che il pilota rende urgente: Genova e La
   Spezia mostrano che recepimento organizzativo e accessibilita' comunicativa sono due assi
   indipendenti, e sommarli in un indice unico perderebbe il reperto.

**Da fare a mano** (nulla di bloccante): i 14 file di `RECUPERO_MANUALE.md`, e L'Aquila, dove
il piano e' stato LOCALIZZATO ma l'API richiede un token che l'ambiente ha negato -- ostacolo
nostro, R11, nessun codice cambia.

---

Stato al **19 ottobre 2026**: **Fase 1 chiusa, 109 comuni su 109.** Codebook v1.24,
`scripts/coerenza.py` a 0 errori e 0 avvisi, `censimento_fase1.csv` e `log/statistiche.md`
rigenerati, analisi in `RISULTATI_fase1.md`, sintesi in `SINTESI_esecutiva.md`.

**Il 19/10/2026 lo Stadio 4 è stato rifatto da capo** con lo strumento corretto (voci 24-29
di `log/difetti_strumenti.md`): manifest a 723 righe, `audit_robots.py` a 0 non conformi,
archivi estratti, e le tre passate di accessibilità eseguite — **461 documenti di piano
leggibili di 76 comuni**.

Quello che resta non è quasi più raccolta automatica: è **la revisione umana dei 13 comuni
che `robots.txt` e i viewer di terzi ci vietano**, chiudere le verifiche aperte e rifare
l'affidabilità su basi valide. Il §2 dice chi sono e perché.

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

## Stato al 23 ottobre 2026 — dove siamo, in venti righe

**Fase 1: chiusa, verificata, e per la prima volta *misurata*.** 109/109, codebook **v1.27**,
`coerenza.py` a 0 errori e 0 avvisi. Risultati: **19 piani post-2025** su 79 pre, 1
indeterminato, 10 senza anno; sul coinvolgimento **102 zeri**, 3 al codice 1, 4 al codice 2,
nessun 3; sui materiali **31 `si`, 26 `no`, 52 `nr`**. Degli zeri, **39 sono documentati da
un atto (38%)** e **35 non hanno alcuna fonte (34%)**.

**La doppia codifica cieca è fatta, ed è la novità che conta.** Campione di 12 estratto dai
comuni che il codebook non nomina, secondi codificatori **Opus** contro primi **Sonnet**,
referto congelato in `affidabilita_cieca.md`. Esito: `piano_anno` **12/12 identici**,
`piano_presente` perfetto, e sulla **variabile dipendente AC1 di Gwet 0,962**.
⚠️ **`materiali_comunicativi` invece ha fallito** (0,667, AC1 0,533) **per la seconda volta**,
ed è stato ricodificato con le v1.26-27 — con esito piccolo: una variabile, non il dataset.

**Fase 2: gli input ci sono, il contenuto no.** 700 documenti acquisiti, **76 comuni con un
documento di piano**, accessibilità misurata (50% con struttura di tag, 39 scansioni),
**1.838 pagine da leggere** per la codifica di contenuto, che non è iniziata.

**Il registro dei difetti è a 36 voci** e 134 commit. È materiale supplementare del paper.

### Che cosa resta, in ordine

1. **Stadio 2 su L'Aquila** (portale SPA, `robots.txt` consente, il sito risponde) **e su
   Potenza** (⚠️ ora possibile: era `http://` a fallire, `https://` risponde).
2. **La revisione umana dei 21 comuni** che `robots.txt`, i WAF e i viewer di terzi ci
   vietano: è il collo di bottiglia, ed è in `RECUPERO_MANUALE.md` con gli URL.
3. **La codifica di contenuto della Fase 2**, 1.838 pagine: è il lavoro grosso.
4. Gli archivi `.p7m` di Pesaro, i 38 `.doc` legacy, il tetto di 300 MB per comune, il filtro
   delle cartografie che manca `TAV_` — tutti dichiarati nel registro.

---

## Ordine di esecuzione

**Fatto il 18/10/2026:** il passo 1, registro di raggiungibilità congelato, 341 URL su 368.
**Fatto il 19/10/2026:** i passi 2 e 3, dopo aver corretto sette difetti dello scarico.

```
1. snapshot ✅  →  2. scarico documenti ✅  →  2b. archivi estratti ✅
                                                      ↓
                                      3. accessibilità dei documenti ✅
                                                      ↓
4. OCR  →  5. i 21 comuni che una persona deve aprire  →  6. Viterbo  →  7. i 18 a confidenza bassa
                                                                                ↓
                                                              8. affidabilità sui 58 non nominati
```

⚠️ **Il passo 5 è diventato il collo di bottiglia, ed è l'unico che non si automatizza.**
Erano 8 comuni, sono 21: gli otto bloccati da `robots.txt` del §5, più i 13 che il §2
elenca — esclusioni di `robots.txt`, piani pubblicati su Google Drive, un `robots.txt` che
risponde 500 e uno che si contraddice. Tutto il resto del lavoro di raccolta è fatto.

⚠️ **Il passo 3 si può rilanciare a costo quasi nullo.** Il testo estratto sta in
`fase2/_cache/`: cambiare la lista dei termini e rilanciare dura minuti. La passata che
«costava» è stata spesa il 19/10 sul corpus corretto.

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

## 2. Acquisire i documenti — `scarica.py` ✅ fatto il 19/10/2026

*Questo paragrafo è stato riscritto il 19/10/2026. La versione precedente divideva i
comuni mancanti in tre famiglie per causa, e **nessuna delle tre aveva la causa che le era
attribuita**: la diagnosi è alle voci 24-29 di `log/difetti_strumenti.md`. Non era un errore
di chi le aveva scritte — erano le cause plausibili con i dati di allora. Diventa un errore
solo se le famiglie si usano per pianificare senza ridiagnosticarle quando lo strumento
cambia.*

```
python -I scripts/scarica.py --dry-run                 # elenco, non tocca la rete
python -I scripts/scarica.py                           # passata completa -> staging
python -I scripts/scarica.py --comune 011015,034027    # uno o piu' comuni
python -I scripts/scarica.py --integra                 # parziale -> manifest generale
python -I scripts/scarica.py --pubblica                # staging validato -> piani/
python -I scripts/estrai.py                            # apre gli archivi acquisiti
python -I scripts/audit_robots.py                      # conformita' di quanto scaricato
```

**Stato.** Passata completa eseguita il 19/10/2026 con lo strumento corretto, più tre
passate parziali (i comuni Plone, Lecco, gli otto oltre il vecchio tetto). **Manifest a 723
righe**, `audit_robots.py` a **0 non conformi e 0 indeterminati** su 90 host, e
`non_pdf` non esiste più come categoria. I 113 file superati della passata rotta del 18/10
sono in `piani/_superati/` e `materiali/_superati/`: **spostati, non cancellati**, e potati
dal perimetro della Fase 2.

### Che cosa ha cambiato lo strumento

Sette difetti corretti (voci 24-29). I tre che il RUNBOOK prevedeva:

- **le ricette di piattaforma** si applicano: se la risposta è una pagina dove si attendeva
  un documento, si segue il link di download che la pagina stessa dichiara. Il nome del
  campo **non è codificato a mano**, perché varia — `@@download/file` alla Spezia,
  `@@download/file_principale` a Reggio nell'Emilia, dove il primo dà 404;
- **il formato lo decide il contenuto**, non l'URL. `estensione()` non ha più un default, e
  ciò che non si riconosce resta `.bin` famiglia `ignoto`, quindi si vede;
- **la quarantena** in `<staging>/quarantena/`, che `--pubblica` non tocca.

E quattro che sono emersi correggendoli, tutti silenziosi: `--comune` riscriveva il manifest
generale cancellando gli altri 108 comuni; `--pubblica` copiava i residui di una passata
precedente (**è così che i 131 gusci erano arrivati in `piani/`**, e la quarantena da sola
non lo chiudeva); sei opuscoli di Lecco finivano sullo stesso nome e si sovrascrivevano; e
tre «archivi» di Ragusa erano un `.xlsx` e due `.docx`, perché un OOXML *è* uno ZIP.

⚠️ **Il discriminante della quarantena non è «non è un PDF».** È «è il documento, o è il
guscio che ne fa le veci»: un guscio di SPA, un viewer di servizio terzo, una pagina vuota
vanno in quarantena; **una pagina di contenuto in HTML è un documento legittimo e si
conserva.** Quarantenare per estensione sarebbe il difetto 12 col segno invertito, e
butterebbe via le schede di autoprotezione — «Assistenza ai disabili», «Disabile
cognitivo», «Disabile motorio», «Disabile sensoriale» — che sono il materiale che la
ricerca misura.

### Il tetto per file è 150 MB, non 40

Alzato il 19/10/2026. La motivazione dei 40 MB — oltre quella soglia un PDF è una raccolta
di tavole — non regge a 47 MB, e il tetto escludeva i piani di **Ancona (47,5 MB), Como
(47,8), Ragusa (41,3), Bari (57,7), Reggio di Calabria (64) e Foggia (110)**.
⚠️ **Bari e Foggia erano contati fra i comuni «senza URL da cui scaricare»:** per R11 un
piano non acquisito per una nostra soglia non è un piano non pubblicato, e la soglia
misurava noi attribuendolo a loro.

⚠️ **Il tetto per comune, 300 MB, è ancora in vigore e ha morso su Pesaro**, saltando due
archivi di allegati («Rischio Idrogeologico parte 1B» e «parte 2»). Pesaro è incompleto e
lo dichiara `log/download.log`. È una seconda soglia con una sua motivazione: va decisa,
non alzata di riflesso.

### Gli archivi si estraggono — `estrai.py`

Un archivio è un documento che abbiamo e non possiamo leggere. `scripts/estrai.py` apre i
21 archivi veri, riconosce il formato di ogni membro dal contenuto e **registra il
contenuto nel manifest**, perché per la Fase 2 esista: **120 file estratti**, 0 membri
rifiutati per percorso ostile. Ogni archivio in una cartella propria `<archivio>_estratto/`,
e ogni membro con percorso assoluto, lettera di unità o `..` è **respinto, non
normalizzato**.

Per comune: **Forlì +63** — che la vecchia famiglia (4) dava a «2 file leggibili su 12», e
i cui allegati erano tutti dentro archivi — Pesaro 49, Caserta 7, Reggio di Calabria 1.

⚠️ **Ventisei file di Pesaro sono `.p7m`**, PDF sotto firma CAdES. **Non vengono sbustati:**
tirarne fuori il documento richiede di interpretare l'ASN.1, e la scorciatoia — cercare
`%PDF` e tagliare all'ultimo `%%EOF` — è l'euristica che tronca un documento senza dirlo.
Si registrano come `p7m_firmato`. Per quasi tutti esiste il PDF in chiaro accanto; **non**
per «ALLEGATI GENERALI DI PIANO», che ha tre `.p7m` e nessun PDF: quella parte del piano di
Pesaro resta illeggibile finché non si decide come sbustarla.

### I 21 comuni che hanno un piano e di cui non abbiamo il documento

*Ricavato il 19/10/2026 incrociando `censimento_fase1.csv` e `piani/_manifest.csv`:
97 comuni con `piano_presente = si`, meno i 76 che hanno almeno un documento di piano
conservato.* **Sostituisce l'elenco dei «25 in tre famiglie», che non descriveva le cause
reali.**

**(A) Fuori per costruzione — 6 comuni.** Agrigento, Caltanissetta, Cosenza, Enna, Pescara,
Salerno: `attestato_non_pubblicato`, il piano esiste con numero e data dell'atto e il comune
non lo pubblica. **Non c'è nulla da scaricare, né oggi né dopo qualunque correzione.** Si
escludono dal denominatore con motivazione; l'unica via al contenuto è l'accesso civico.

**(B) Serve una persona con un browser — 13 comuni.** Non è lavoro di codice, ed è il
gruppo più grande:

| comuni | ostacolo |
|---|---|
| Torino (16 URL), Alessandria (14), Macerata (12), Novara (1), Firenze (1) | `robots.txt` **esclude** il percorso |
| Barletta, Lecce, Rieti, Taranto | il comune pubblica su **Google Drive**, e Google vieta ogni endpoint di download |
| Roma (12 URL) | `robots.txt` risponde **HTTP 500**: non verificabile, quindi non si scarica |
| Venezia (7 URL) | `robots.txt` **bifronte**: due file diversi a richieste identiche |
| Imperia, Potenza | nessun URL nei dati: serve lo **Stadio 2** |

Il divieto di `robots.txt` vale per i **crawler**: una persona che apre il sito col proprio
browser non viola nulla. Questi 13 vanno insieme agli otto del §5 qui sotto, e il loro
esito attuale **misura il nostro vincolo, non il comune** — per R11 non gli si attribuisce
un deficit che è nostro.

⚠️ **Su Google Drive non si cerca una via d'uscita.** `drive.google.com` dichiara
`Allow: /file` e `Disallow: /`: la pagina `/file/d/<id>/view` è consentita ma restituisce il
viewer, e tutti gli endpoint che danno i byte sono esclusi — `/uc`, `/drive-viewer/`, e
`drive.usercontent.google.com` ha `Disallow: /` secco. La ricetta `uc?export=download&id=`
che si trova in giro **è esattamente ciò che quel `robots.txt` vieta**. E non è R11: è il
canale di pubblicazione che il comune ha scelto, quindi è un dato sulla reperibilità del suo
piano.

**(C) Un ritentativo e due casi aperti — 2 comuni.** **Vibo Valentia**: l'unico URL
registrato è un `/@@download/file_principale` che dà 404, ed è un percorso Plone dove il
campo si chiama probabilmente `file`. Da riprovare leggendo il guscio, come fa ora il
riscatto. **L'Aquila**: conserva solo un materiale, da riaprire.

### Il tetto del denominatore, oggi

| | n | che cosa sono |
|---|---|---|
| **con almeno un documento di piano** | **76** | misurabili in Fase 2 adesso |
| recuperabili da una persona | 13 | `robots.txt`, Google Drive, Stadio 2 |
| da riprovare o riaprire | 2 | Vibo Valentia, L'Aquila |
| `attestato_non_pubblicato` | 6 | il piano esiste, il comune non lo pubblica |
| `piano_presente = nr` | 12 | nessun piano reperibile online |
| **totale** | **109** | |

**Il tetto raggiungibile resta dunque 91** — 76 + 13 + 2 — e **90 se Venezia esce**, cioè se
si accetta la variante restrittiva del suo `robots.txt`. **Quella decisione è aperta.** Se
Viterbo (§6) salta fuori, i numeri diventano 92 e 11.

⚠️ **Finché i 13 non sono fatti, su quei comuni non si afferma nulla riguardo ai
documenti:** non li abbiamo mai avuti, e attribuire loro PDF mancanti o malformati sarebbe
R11 applicato alla Fase 2.

### Due cose da decidere prima di codificarle

**La ricetta Municipium.** Le tre pagine «Depliant sul rischio alluvione / incendio
boschivo / industriale» di **Savona** sono conservate come contenuto HTML — e fanno bene a
esserlo, hanno 3.261 caratteri di testo — ma **contengono il link S3 al PDF vero**
(`municipium-images-production.s3-eu-west-1.amazonaws.com/s3/…`), che è la ricetta Municipium
del codebook §7. Il riscatto non scatta perché quelle pagine non sono gusci.
⚠️ **La regola non si scrive da sola:** «segui l'unico link a un documento che la pagina
contiene» funziona per Savona e **sbaglierebbe su Rimini**, la cui pagina di piano linka
`logo-comune-rimini.pdf`. Quale link di una pagina *sia* il documento è una scelta di
misura, non un dettaglio di implementazione.

**Il filtro delle cartografie manca `TAV_` e `microzonaz`.** `RE_CARTOGRAFIA` cerca `tav\.`,
`tavola`, `tavole` e non riconosce `TAV_MICROZONAZ_SISMICA`: è il difetto della voce 21 —
un pattern che intende una parola e ne cattura una sola scrittura. L'effetto noto è un file
di **Treviso da 60,9 MB** che sta in `piani/` come documento di piano ed è cartografia.
⚠️ Correggere il regex cambia che cosa si scarica **per tutti e 109 i comuni**, e il
manifest diventerebbe incoerente con il filtro che lo ha prodotto: **si applica alla
prossima passata completa, non a metà corpus.**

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

### Fatta il 19/10/2026 — e ora costa minuti

Tre passate sul corpus corretto: **552 file di piano, 142 materiali, 324 snapshot**.

| | file | leggibili | con struttura di tag | lingua | titolo | scansioni |
|---|---|---|---|---|---|---|
| piani (76 comuni) | 552 | 461 | **50%** | 52% | 36% | 39 |
| materiali (51 comuni) | 142 | 142 | 73% | 61% | 65% | **37** |
| snapshot | 324 | 324 | — | 71% | 78% | 116 |

**Il 50% di taggati conferma l'avvertenza qui sopra:** era 51% sul corpus rotto, è 50% su
quello giusto, e resta piatto. Un dato così stabile misura **quale software ha generato il
file**, non una scelta di accessibilità.

**I 37 materiali divulgativi che sono scansioni** sono il caso peggiore del dataset: sono
pensati per i cittadini e sono illeggibili da uno screen reader. È il reperto più diretto
che la Fase 2 produce.

**Il lavoro di lettura che resta: 1.792 pagine distinte** sui piani (2.285 comprese misure,
formati e procedure), 62 sui materiali, 182 sugli snapshot. È questa, non il numero di
piani, la misura del costo della codifica di contenuto.

⚠️ **Non si riporta la percentuale di tag di `snapshot`.** Su una riga HTML `pdf_taggato`
significa «ha intestazioni», non «ha una `/StructTreeRoot`» — la scelta è giusta, il nome
della colonna è lo stesso — e in quella passata convivono 208 righe HTML e 116 PDF: il 74%
aggregato somma due grandezze sotto un'etichetta sola e **non significa niente** (voce 29).
Da sistemare: due colonne con due nomi. E in `accessibilita_snapshot.csv` la colonna
`comune` contiene l'**id_comune**, perché le cartelle di `snapshot/` sono nominate per id.

**Novantuno file che lo strumento dichiara di non saper leggere** — e lo dichiara, che è il
comportamento giusto: 21 archivi (ridondanti, il contenuto è estratto e analizzato a parte,
e andrebbero esclusi dal perimetro), 26 `.p7m` firmati, ~44 documenti Office usciti dagli
archivi di Forlì e Caserta. I `.docx` e `.xlsx` sono leggibili con poco, essendo ZIP di XML.

## 4. OCR delle delibere in scansione

```
python -I scripts/ocr_delibere.py     # misura l'estraibilità e passa all'OCR le peggiori
```

**Perché.** Un atto che esiste ma non si legge produce lo stesso risultato di un atto che
non esiste — e la lettura dell'atto è ciò che converte un'assenza *osservata* in un'assenza
*documentata*, cioè la cifra principale dei risultati.

| Comune | situazione |
|---|---|
| **Napoli** | ✅ **fatto il 19/10**: OCR riuscito, 41.650 caratteri. L'istruttoria completa è leggibile |
| **Fermo** | ✅ **non serviva**: la delibera è nativamente estraibile, 91.904 caratteri. Era dato `pdf_non_estraibile`, plausibilmente per lo stesso errore della voce 31 |
| **Novara** | delibera `non_reperibile`, quindi **non c'è alcun URL da scaricare**: resta aperta. È anche un `post` che poggia su un'inferenza, e va chiuso leggendo l'atto |
| **Trieste** | ✅ **fatto il 19/10**: OCR riuscito, 15.990 caratteri, l'elenco completo dei soggetti |
| **Palermo** *(non previsto)* | ✅ OCR riuscito, 17.449 caratteri. Serve a chiudere due casi aperti: la ratifica del Consiglio e il confine organo/ufficio della v1.23 |

⚠️ **Bari era stato messo in questa lista il 19/10 e non ci va: il suo piano NON è una
scansione.** 1.379 pagine, 1.287.571 caratteri estraibili, 933 caratteri per pagina. Era
stato classificato `pdf_scansione` da `pdf_tipo()` di `scarica.py`, che è un'euristica e
legge **solo i primi 3 MB**: su un PDF da 57,7 MB può non incontrare alcun font e dedurne
una scansione. La misura valida è quella di `fase2_accessibilita.py`, che legge il
documento con `pypdf`. Errore messo a verbale alla voce 31; **le due misure discordano su
46 file su 531**, e per qualunque affermazione vale la seconda.

## 5. I comuni che una persona deve aprire col proprio browser

**Perché serve una persona.** Il protocollo vieta di aggirare l'esclusione: niente cambio
di user-agent, niente alias dell'host. Ma il divieto vale per i **crawler automatici** — un
essere umano che apre il sito con il proprio browser non viola nulla. In questi comuni
il risultato attuale misura il nostro vincolo, non il comune, e per **R11** non si può
attribuire loro un deficit che è nostro.

⚠️ **Dal 19/10/2026 questo passo vale 21 comuni, non 8.** Agli otto qui sotto — dove manca
il *dato di Fase 1* — si aggiungono i **13 del §2**, dove manca il *documento del piano*:
Torino, Alessandria, Macerata, Novara e Firenze (percorsi esclusi da `robots.txt`),
Barletta, Lecce, Rieti e Taranto (piano pubblicato su Google Drive, che vieta ogni endpoint
di download), Roma (`robots.txt` risponde HTTP 500), Venezia (`robots.txt` bifronte), più
Imperia e Potenza che richiedono lo Stadio 2. **È il collo di bottiglia del progetto e
l'unico passo che non si automatizza.**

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
| **Caserta** | adozione contro approvazione (R6-bis). ⚠️ *Verificato il 19/10: gli estremi dell'atto non sono nei quattro volumi della relazione né negli allegati estratti — i riferimenti a delibere che contengono sono ad atti regionali. **Non è chiudibile senza la delibera**, che è `bloccata_da_waf` (403): serve una persona, come per i comuni del §5* |
| ~~**Isernia**~~ | ✅ **chiuso il 19/10**: l'OCR delle *Procedure* (Determinazione 367 del 09/11/2012) cita «Delibera di C.C. n. 51 del 21 luglio 2005 (Approvazione del Piano Generale di Protezione Civile)», verificato a vista. Piano del **2005**, quindi `pre`; la Determinazione 2012 va in `piano_anno_ultimo_stralcio`. `delibera_stato` resta `non_reperibile`: gli estremi sono attestati da un altro atto |
| ~~**Lucca**~~ | ✅ **chiuso il 19/10**: l'Allegato A è **constatativo**, non prescrittivo — «I Partner tecnici del progetto *sono stati*», «Il ruolo della CRL *è consistito* nel supportare il Comune nella revisione». Codice **0** confermato, e rafforzato: Lucca ha svolto un processo partecipato vero (workshop, focus group, consulta permanente, due partner di ricerca) e **le persone con disabilità non vi compaiono mai**. Non è assenza di partecipazione: è una partecipazione da cui questo gruppo è fuori |
| ~~**Pistoia e Palermo**~~ | ✅ **risolti il 19/10, e la sensibilità era sbagliata in entrambe le direzioni.** Non sono sul confine: l'atto di Palermo nomina l'Ufficio di PC *con dirigente e funzionario estensore*, Pistoia nomina la **Regione Toscana**, cioè un soggetto esterno. ⚠️ **La sensibilità vera è di tredici casi, non due**: rileggendo a mano tutti e 40 i `soggetti_consultati`, quelli che poggiano solo su strutture interne sono Como, Udine, Trieste, Parma, Reggio nell'Emilia, Bologna, Roma, Napoli, Palermo, Agrigento, Siracusa, Prato, Crotone. Con la lettura restrittiva gli zeri documentati passano da **40 a 27** (39% → 26%). Dichiarata in `RISULTATI_fase1.md` con i nomi; è la classificazione di **un solo lettore** e andrebbe doppia-codificata |

---

## ⚠️ AGGIORNAMENTO 30 OTTOBRE 2026 — il §6 è alla v0.5, i 29 record vanno ricodificati

**Supera la sezione precedente su un punto:** la decisione su quale lettura ancorare il §6 **è
stata presa** (la lettura dei codificatori ciechi, scelta dall'utente), il §6 è riscritto, e il
codebook è alla **v0.5**.

### Due versioni in un giorno, e perché

| | |
|---|---|
| **v0.4** | §6 riscritto a condizioni verificabili: §6.1 pertinenza, §6.3 quattro test congiunti, §6.4 i sei elementi del codice 3 definiti, §6.6 sei domande decise. Creato il §10, il registro delle versioni, che il §6.1 citava e che non esisteva. |
| **v0.5** | ⚠️ Applicata la v0.4 ai 29 comuni, **137 codici requisito su 168 sono finiti a 1, l'82%**: la scala era diventata una costante. Due codificatori indipendenti hanno nominato la causa come primo punto delle rispettive liste — il §6.1 diceva «al massimo 1» dove il §6.2 diceva 0. Corretto: **una misura generica non concorre al codice e vale 0**, e la capacità generica si dichiara nel campo nuovo `misure_generiche_su_requisiti`. Più sei altri punti, tutti segnalati da due codificatori su due. |

### ⚠️ Che cosa resta da fare, nell'ordine

1. **Ricodificare i 29 con la v0.5.** I record attualmente in `fase2/codifica/` sono **v0.4 e non
   valgono**: sono quelli collassati. Brief pronto in
   `…/3b22c9c8-e443-4ab1-909e-3a32240296db/scratchpad/BRIEF_ricodifica_v05.md`, strumento cieco in
   `STRUMENTO_v05.md`. La tornata v0.3 è archiviata in `fase2/codifica_v03/`.
2. **Il terzo lotto della tornata v0.4 potrebbe avere scritto record dopo l'ultimo commit**
   (Ancona, Pescara, Venezia, Genova, Torino, Taranto, La Spezia, Lecce, Roma): sono v0.4, quindi
   da ricodificare come gli altri. Si riconoscono da `codebook_versione`.
3. **Rifare la Fase A** sugli stessi 12 comuni, stesso seme (`fase2/verifica_cieca_v04/_campione.json`
   — il campione resta fisso di proposito, così l'unica variabile è lo strumento), e misurare con
   `python -I scripts/fase2_affidabilita.py --secondo fase2/verifica_cieca_v05 --fuori log/fase2_affidabilita_v05.md`.
   **Cancello: accordo esatto sul confine 1/2 ≥ 0,60.**
4. **Misurare la deriva fra versioni**, che è un dato sul metodo per il materiale supplementare:
   `python -I scripts/fase2_affidabilita.py --secondo fase2/codifica_v03 --fuori log/_deriva_v03_v05.md`.

### ⚠️ E una soglia da rispettare, scritta prima di sapere l'esito

Tre passate su 29 comuni sono già molte. **Se la tornata v0.5 rivela un sesto problema
strutturale** — un'altra contraddizione interna, o un'altra concentrazione dei codici su un solo
valore — **non si applica una quarta correzione**: va dichiarato che la scala 0-3 su otto requisiti
non è lo strumento giusto per questo corpus, e va riprogettata (per esempio come presenza/assenza
per requisito, che è più povera e si riproduce). Continuare a correggere uno strumento che non
tiene è il modo di arrivare a un numero che non significa niente.
