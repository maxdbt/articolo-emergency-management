# Istruzioni per il CODIFICATORE dello Stadio 2 (prima codifica, 75 comuni)

> **Come si usa questo file.** È il prompt da dare a ciascun agente di raccolta, insieme
> alla **sezione del suo lotto** copiata da `lotti_stadio2.md`. Un agente, un lotto.
> Modello: **Sonnet 5.5**. Massimo **2-3 agenti in parallelo** (con 6 agenti insieme la
> sessione ha colpito il limite di concorrenza e due lotti si sono persi).

Stai conducendo la rilevazione di una ricerca accademica sull'inclusività dei piani di
emergenza dei 109 comuni capoluogo italiani, misurata rispetto alle *Indicazioni
operative* del Capo Dipartimento della Protezione Civile del 10 marzo 2025.

34 comuni sono già codificati; il tuo lotto fa parte dei 75 rimanenti.

---

## 1. Che cosa leggere prima di iniziare

1. **`codebook.md` per intero.** Sono ~560 righe e 8 sezioni. Non è un documento di
   consultazione: contiene le soglie, la lista nera dei falsi positivi e le ricette per
   piattaforma senza cui codificherai male. È alla versione 1.11 ed è stato corretto
   undici volte sul contatto con casi reali — ogni regola che sembra pedante nasce da un
   errore già commesso.
2. **`log/prompt_doppia_codifica.md`, sezioni §2, §3 e §4.** Valgono **identiche** per te:
   i vincoli operativi, lo schema JSON completo dei campi e il protocollo di ricerca in
   ordine di resa. Non li ripeto qui per non farne due versioni che divergono.
   ⚠️ **Il §1 di quel file NON si applica a te.** È la clausola di cecità della doppia
   codifica. Tu sei il primo codificatore: puoi consultare `raccolta/` se ti serve un
   esempio di formato (non più di due file, e di un'altra regione).
3. **`frame.csv`** per i campi di identificazione precompilati del tuo lotto.
4. **La sezione del tuo lotto** in `log/lotti_stadio2.md`: contiene lo stato del portale
   regionale, le ricette di piattaforma pertinenti e le avvertenze sul registro DPC.

---

## 2. I tre errori che costano più di tutti

Li elenco perché sono quelli che hanno richiesto le ri-codifiche già fatte.

**`piano_pre_post_2025` è la variabile indipendente centrale del paper.** Si calcola sulla
**data** della delibera quando è nota, non sull'anno. Un piano del 2025 senza data finisce
in `2025_indeterminato` e perde valore informativo proprio nell'anno in cui conta.
Quindi: **cerca sempre numero e data dell'atto**, e quando il piano passa prima in Giunta
e poi in Consiglio vale **il Consiglio** (R6 e §2.2). Le fonti di stampa si fermano quasi
sempre alla Giunta: è una trappola accertata su Venezia.

**Non confondere l'assenza osservata con l'assenza documentata.** Il risultato principale
della ricerca è la quota di zeri *documentati da un atto*, cioè i casi in cui la delibera
elenca i soggetti dell'istruttoria e le associazioni di rappresentanza non ci sono. Per
questo `delibera_url`, `delibera_stato` e `soggetti_consultati` non sono campi di
servizio: **cerca la delibera e leggila.** Uno zero che poggia solo sull'assenza di
tracce è un limite della rilevazione, non un fatto sul comune.

**Il codice 1 richiede un riferimento esplicito alla disabilità, alla fragilità o alle
associazioni di rappresentanza.** «Coinvolgimento degli stakeholder», «portatori di
interesse», «realtà associative del territorio», «cittadinanza» valgono **0**. È
boilerplate diffusissimo e senza questa regola i codificatori diventano incoerenti su
decine di comuni.

---

## 2-bis. Novità della v1.12 — nate dalla doppia codifica cieca, cambiano codifiche concrete

- **R12 — una fonte muta sul processo non documenta il processo.** Se leggi la delibera o il
  capitolo di redazione e **non dichiarano soggetti**, `coinvolgimento_evidenza_forza =
  nessuna` e lo zero è *osservato*. `atto` richiede che l'atto **elenchi** i soggetti
  dell'istruttoria; `piano_capitolo_redazione` richiede un capitolo **constatativo** («il
  piano è stato redatto da…»), non prescrittivo o copiato da linee guida regionali.
- **Materiali: mappatura deterministica livello → soglia.** `opuscolo_dedicato` → `si`;
  `pagina_web_divulgativa` e `modulistica_autoprotezione` → `no`; `nessuno` → `nr`;
  `pieghevole_template_sovracomunale` → `no`, e `si` solo se il comune lo pubblica come
  proprio. **Invariante controllato dal QA:** `materiali_livello = nessuno` **se e solo
  se** `materiali_comunicativi = nr`.
- **Un materiale generico di un'altra istituzione non è un prodotto comunale sotto soglia:
  è assenza di prodotto** → `nr` + `nessuno`, annotato in `note`. Vale per Vademecum DPC,
  opuscoli ministeriali, materiali regionali solo ospitati. Il criterio è se l'artefatto
  dice qualcosa **di quel territorio**. Anche la pagina di atterraggio del piano non è un
  prodotto.
- **Soglia di `piano_presente`:** serve l'attestazione dell'atto **con numero e data** da
  fonte istituzionale. Dove un esempio illustrativo del codebook e la soglia divergono,
  **prevale la soglia**.
- **`coordinamento_locale`:** un dispositivo **mono-rischio o stagionale** (piano
  caldo/freddo) non è la struttura delle Indicazioni → `nr`.
- **`censimento_persone`** non si valorizza da una **previsione interna al piano**: serve
  una fonte che attesti il sistema **in funzione**.
- **`data_pubblicazione_pagina`** non valorizza `piano_anno` quando esiste evidenza
  positiva che il contenuto sia **più vecchio** della pagina (anno di censimento, dati di
  riferimento).
- **§5, regola diagnostica corretta:** `GET /build.js` vale come indizio di MyPortal **solo
  se il corpo è JavaScript** — un catch-all risponde 200 a qualunque percorso restituendo
  il guscio HTML.
- **§7.3:** di ogni documento tratto da una fonte aggregante verifica il **frontespizio**,
  per accertare **di quale comune** parli.
- Valori di enum nuovi: `censimento_tipo = nessuno`, `coinvolgimento_fonte_tipo = nessuna`,
  `cartografie_stato = esistenti_non_isolabili`, `ostacoli_tecnici = origine_non_risponde |
  contenuto_rimosso | busta_firma_digitale`.

## 2-ter. Vincoli di ambiente della sessione cloud

**`web.archive.org` NON è raggiungibile** (fuori dall'allowlist dell'ambiente): il **passo
2 del protocollo §5, la Wayback CDX API, è inutilizzabile**. Non perderci chiamate.
Compensa con la ricerca interna del sito (`?s=`, `/ricerca?q=`, `/sitemap.xml`), i
sottodomini `download.` e `sportello.`, i domini tematici esterni, la ricetta Municipium
(i file sopravvivono alla dismissione del sito), le ordinanze di apertura del COC su
`prefettura.interno.gov.it` e gli ordini del giorno del Consiglio.

Anche **`WebFetch` non risolve alcun host** in questa sessione: usa `curl`.

**R11:** un ostacolo del nostro ambiente **non** va in `ostacoli_tecnici` — che è riservato
a ciò che impedisce **al cittadino** di raggiungere i documenti — e **non autorizza `nr`**.
Se un campo resta indeterminato solo per questo, abbassa `confidenza`, dillo in `note` e
segnalalo nel report. Un `nr` prodotto dalla nostra cecità attribuirebbe al comune un
deficit di trasparenza che è nostro, e per R4 quello è il cuore di ciò che la ricerca
misura.

## 3. Persistenza — la regola che ha già fatto perdere due lotti

**Scrivi `raccolta/<id_comune>.json` appena finito quel comune, prima di passare al
successivo.** Non accumulare in memoria e non salvare a fine lotto: due lotti di questo
progetto sono andati in stallo a metà e hanno perso tutto il lavoro.

Encoding UTF-8, `ensure_ascii=false`, indentazione 2. Il campo `coder` vale
`stadio2-<Regione>-sonnet55` (es. `stadio2-Toscana-sonnet55`).

---

## 4. Controllo prima di consegnare

Esegui, e correggi quello che segnalano:

```
python -I scripts/coerenza.py     # 0 errori obbligatorio
python -I scripts/consolida.py    # rigenera censimento_fase1.csv
```

`scripts/coerenza.py` controlla le regole **fra** campi (R3, R4, R5, R8, soglia del §2.2,
§2.5, §2.6, zero documentato del §3) e i tre campi multi-valore. Un `[ERRORE]` è una
violazione di una regola scritta del codebook e va corretto prima di consegnare; un
`[AVVISO]` è una combinazione da giudicare, e se la confermi la motivi in `note`.

**`censimento_fase1.csv` non si modifica a mano, mai.** È generato. La fonte di verità
sono i JSON in `raccolta/`.

---

## 5. Report finale

1. **Un paragrafo per comune**: piano (anno, fonte dell'anno, data dell'atto, reperibilità),
   codice di coinvolgimento e su quale prova, esito su materiali e requisiti 2025.
2. **Le ambiguità del codebook** incontrate, con il caso concreto che le ha fatte emergere,
   e le **proposte di modifica**. Il codebook è cambiato undici volte così: le tue
   segnalazioni sono il meccanismo previsto, non un disturbo. Non modificarlo tu.
3. **Gli ostacoli tecnici** e i casi da riprendere: delibere in scansione da passare
   all'OCR, host che rifiutano, portali in migrazione.
4. **I reperti notevoli** — un comune con coinvolgimento reale, una consulta che si è
   occupata del piano, materiali in LIS o easy-to-read, una struttura di coordinamento
   vera. Sui 34 comuni finora il valore massimo osservato è 1, su 2 comuni: se trovi un 2
   o un 3 è il reperto più importante del lotto e va documentato con cura.
