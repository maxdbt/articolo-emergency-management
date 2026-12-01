# Pilota — materiali comunicativi e tecnologie assistive

**Protocollo v0.1, scritto il 30/10/2026 prima di qualunque raccolta.** Le regole di decisione
del §6 sono fissate qui e non si modificano dopo aver visto gli esiti: se il pilota le smentisce,
si scrive una v0.2 con la motivazione, non si riscrive la v0.1.

Branch `analisi-metodologia`, clone `C:\Users\07500932\Articolo-analisi`. Nulla di questo pilota
tocca `raccolta/` né `censimento_fase1.csv`: i record del pilota stanno in `pilota/` e si
confrontano con la Fase 1, non la sostituiscono.

---

## 1. Perché un pilota

L'abstract inviato promette cinque parametri. Due sono oggi deboli:

- **Materiali comunicativi.** La Fase 1 dà 31 `si`, 26 `no`, 52 `nr`. Ma la ricerca dei materiali
  era il passo 6 dello Stadio 2 — due query generiche, indicato come primo candidato al taglio —
  e **nessuna query cercava un formato accessibile**. Dei 52 `nr`, **26 hanno un ostacolo tecnico
  registrato** (robots.txt, WAF, sito in migrazione): almeno in parte misurano il nostro limite, e
  per R11 non andrebbero attribuiti al comune. Il recupero manuale di 28 comuni ha mostrato che i
  documenti stanno spesso «nei meandri del sito», dove due query non arrivano.
- **Tecnologie assistive.** L'abstract le nomina; il codebook no. Non esiste alcun dato.

Il pilota risponde a due domande, e solo a queste:

1. **Il protocollo nuovo cambia l'esito sui materiali?** Se sì, la raccolta va rifatta sui 109.
2. **I piani prevedono tecnologie assistive, e in che forma si possono misurare?**

## 2. Il campione — 10 comuni, scelti e non estratti

Un pilota serve a mettere alla prova lo strumento sui casi che possono romperlo: la scelta è
**ragionata**, e per questo i suoi esiti **non si estendono per proporzione** ai 109.

| strato | comuni | che cosa mette alla prova |
|---|---|---|
| controllo positivo | **Trento** | il protocollo deve ritrovare gli otto video in LIS. Se non li trova, il protocollo è difettoso e il resto del pilota non si legge |
| `si` senza formati accessibili | **Genova** (post, video), **Parma** (lingue straniere) | una ricerca mirata trova formati sfuggiti? |
| `no` | **Pisa** | la soglia regge? |
| `nr`, nessun ostacolo | **Bari**, **Cagliari** (post), **Teramo** | il `nr` era assenza o ricerca superficiale? |
| `nr` con ostacolo, recuperati a mano | **Prato** (robots), **Caserta** (WAF), **Milano** (WAF) | il sospetto R11 |

## 3. Materiali comunicativi — il protocollo di ricerca

### 3.1 Definizione e soglia

Si conserva **la soglia della Fase 1** (codebook §2.5, v1.0 e successive): prodotti progettati per
la cittadinanza e distinti dal piano e dalla sua scheda. Cambiare la soglia e il protocollo insieme
renderebbe impossibile dire quale dei due ha cambiato l'esito. Un artefatto sotto soglia si
registra comunque, con `sopra_soglia = no`.

### 3.2 Canali obbligatori, per ogni comune

| canale | che cosa si fa | se è bloccato |
|---|---|---|
| **C1 sito comunale** | sezione di protezione civile e **tutte** le sue sottopagine fino a 3 livelli; `sitemap.xml` se consentita; sezione notizie filtrata per protezione civile / emergenza / allerta | `non_verificabile` con motivo |
| **C2 video** | canale YouTube o pagina video del comune, trovato da motore di ricerca; video incorporati nelle pagine di C1 | `da_verificare_umano` |
| **C3 social ufficiali** | **solo** ciò che il motore di ricerca restituisce: Facebook e Instagram vietano l'accesso automatico | sempre `da_verificare_umano` se pertinenti |
| **C4 app e allertamento** | app comunali, sistemi di allertamento iscrivibili (SMS, telefonata, app), pagine che li descrivono | come C1 |
| **C5 portale regionale** | materiali della Regione adottati o rilanciati dal comune (regola del template sovracomunale della Fase 1) | come C1 |
| **C6 associazioni** | pagine delle sezioni locali di ENS, UICI, ANFFAS, FISH, ANMIC, AIAS che citino iniziative di protezione civile **con il comune** | come C1 |
| **C7 motore di ricerca** | la batteria fissa del §3.3, tutta, per ogni comune | — |

### 3.3 La batteria di query — fissa, uguale per tutti

`<Comune>` sostituito dal nome del comune. Si eseguono tutte, nell'ordine.

1. `<Comune> protezione civile opuscolo`
2. `<Comune> protezione civile cosa fare in caso di emergenza`
3. `<Comune> protezione civile video`
4. `<Comune> protezione civile LIS lingua dei segni`
5. `<Comune> protezione civile sottotitoli`
6. `<Comune> protezione civile facile da leggere OR "easy to read"`
7. `<Comune> protezione civile CAA comunicazione aumentativa`
8. `<Comune> protezione civile braille OR audio OR "non vedenti" OR ciechi`
9. `<Comune> protezione civile sordi OR "persone sorde"`
10. `<Comune> protezione civile disabilità emergenza guida`
11. `<Comune> piano di emergenza comunale cittadini informazione`
12. `<Comune> sistema di allertamento SMS iscrizione protezione civile`

### 3.4 Esito per comune — quattro valori invece di tre

| esito | condizione |
|---|---|
| `E1_sopra_soglia` | almeno un artefatto sopra soglia |
| `E2_solo_sotto_soglia` | artefatti trovati, nessuno sopra soglia |
| `E3_assenza_documentata` | **tutti** i canali C1, C4, C5, C7 esplorati senza esito |
| `E4_non_verificabile` | almeno uno fra C1 e C7 non esplorabile **per un nostro limite**, e nessun artefatto trovato |

`E4` è R11 applicato ai materiali: **non** si attribuisce al comune.

### 3.5 Codifica per artefatto

Per ogni artefatto trovato, sopra o sotto soglia:

| campo | valori |
|---|---|
| `url`, `canale`, `titolo`, `data` | — |
| `tipo` | opuscolo · brochure · pagina_web · video · app · infografica · audio · altro |
| `autore` | comune · regione · coproduzione_associazione · altro |
| `destinatario` | cittadinanza · scuole · professionisti · persone_con_disabilita · altro |
| `sopra_soglia` | si · no (con motivo) |
| `fmt_lis` · `fmt_sottotitoli` · `fmt_easy_to_read` · `fmt_caa` · `fmt_braille_audio` | `si` · `no` · `non_accertato` |
| `fmt_lingua_straniera` | elenco delle lingue, o `no` |
| `disabilita_nominata` | si · no |
| `orientamento` | assistenziale · autoprotettivo · partecipativo · nessuno (definizioni del codebook di Fase 2, §4 F3) |
| `evidenza` | citazione breve, **mai** nomi di persone né indirizzi di aree di emergenza |

⚠️ **`fmt_*` = `no` solo se l'artefatto è stato aperto e il formato verificato assente.** Un video
non aperto ha `fmt_sottotitoli = non_accertato`. I sottotitoli **generati automaticamente** dalla
piattaforma si registrano `no` con nota: non sono una scelta del comune.

### 3.6 Misure automatiche, dopo la raccolta

Sugli artefatti archiviati: struttura di tag, lingua, scansione (lo strumento di
`fase2_accessibilita.py`), e **indice di leggibilità Gulpease** sui testi in italiano, che rende
misurabile `easy_to_read` invece di lasciarlo a una dichiarazione.

## 4. Tecnologie assistive — che cosa si cerca nei piani

### 4.1 Definizione

Si misura se il piano **prevede** tecnologie o ausili che compensano una limitazione funzionale in
una fase dell'emergenza. **Non** si misura se esistono né se funzionano (F1 della Fase 2). Le
categorie seguono la tabella del §5.4-bis del codebook di Fase 2, cioè il decreto, che nomina SMS,
app senza notifiche sonore, interpreti LIS, apparecchiature elettromedicali.

| cat. | che cosa | esempi che contano | che cosa NON conta |
|---|---|---|---|
| **T1** allerta non sonora o non visiva | canali di allertamento per chi non sente o non vede | SMS o avvisi testuali per persone sorde; app con notifica visiva o vibrazione; chiamata vocale per persone cieche | la sirena, l'altoparlante, il porta a porta a voce: **solo sonori**, e si annotano come reperto contrario |
| **T2** comunicazione assistita | mediazione della comunicazione in emergenza | interpreti LIS in presenza o da remoto; video-interpretariato; 112 accessibile via app o SMS; tabelle CAA nelle aree | «comunicazione alla popolazione» generica |
| **T3** supporto vitale ed energia | continuità dei dispositivi da cui dipende la vita | apparecchiature elettromedicali, ventilazione, ossigeno, dialisi domiciliare; priorità nel ripristino elettrico; gruppi elettrogeni dedicati | gruppi elettrogeni per il COC o per edifici pubblici |
| **T4** ausili per evacuazione e accoglienza | ausili alla mobilità e all'assistenza | mezzi attrezzati con pedana; sedie o teli di evacuazione; sollevatori; ausili nelle aree di accoglienza | «mezzi» o «ambulanze» senza riferimento all'accessibilità |
| **T5** teleassistenza | tecnologie di individuazione e contatto a distanza | telesoccorso, teleassistenza, monitoraggio remoto usati per individuare chi assistere | — |

**Fuori dalla definizione, ma si registra a parte:** l'accessibilità dei luoghi (aree senza
barriere architettoniche) è accessibilità, non tecnologia assistiva. La citazione di **IT-alert**
si registra a parte: è il sistema nazionale e la sua menzione non è una misura del comune.

### 4.2 Valori, per categoria

| codice | condizione |
|---|---|
| **0** | la categoria non compare |
| **1** | nominata, senza misura: principio, elenco, intenzione |
| **2** | misura operativa: un soggetto **e** un'azione o una risorsa individuata |
| `nr` | il documento che la conterrebbe non è disponibile o leggibile |

Scala di tre gradini per costruzione: la Fase 2 ha mostrato che il gradino 1/2 è il più fragile, e
qui la condizione del 2 è una congiunzione verificabile, non un giudizio.

### 4.3 Procedura

1. **Sonda automatica** sui testi in cache e sui PDF recuperati a mano, con la lista di termini in
   `scripts/pilota_tecnologie.py` e il numero di pagina di ogni occorrenza.
2. **Lettura** di ogni occorrenza nel suo contesto per eliminare i falsi positivi noti (§7 del
   codebook di Fase 2: `sms` = Scuola Media Statale, `app` dentro altre parole, ecc.).
3. Codifica per categoria con **citazione e pagina**.

## 5. Vincoli — gli stessi del progetto, senza eccezioni

- **robots.txt verificato prima di ogni richiesta** a un host, con le regole generiche e quelle
  rivolte agli agenti Claude (`audit_robots.py`). Esclusione → nessuna richiesta, si registra.
  Lo strumento è `scripts/pilota_preleva.py`: **ogni** accesso a un sito comunale passa da lì.
- Circa 1 richiesta al secondo per host, header `From: max.dbt@gmail.com`, user-agent dichiarato,
  timeout espliciti, due tentativi poi si passa oltre.
- Niente CAPTCHA, niente aggiramento di WAF, niente cambio di user-agent né alias dell'host.
- **Nessun elenco nominativo** di persone con disabilità, **nessun indirizzo** di area di emergenza
  nei nostri output.

## 6. Regole di decisione — fissate prima

| esito del pilota | conseguenza |
|---|---|
| Trento: i video in LIS **non** ritrovati | protocollo difettoso; si corregge e si ripete il pilota |
| almeno **2 dei 6** comuni `nr` cambiano esito verso `E1` o `E2` | la raccolta dei materiali **si rifà sui 109** con questo protocollo |
| almeno **1** formato accessibile nuovo in un comune dove la Fase 1 non lo aveva | come sopra, e il risultato «un comune su 109» va riscritto |
| almeno **2 dei 3** comuni con ostacolo finiscono in `E4` | il protocollo non supera l'ostacolo: la quota `E4` va dichiarata nel paper e i comuni passano alla verifica umana |
| nessuna delle condizioni sopra | la Fase 1 sui materiali regge; si rifà solo la separazione `nr` → `E3`/`E4` sui 52 |
| tecnologie: il codice 2 compare in **meno di 1 comune su 10** | il parametro si riporta come presenza/assenza della menzione, non come scala |
