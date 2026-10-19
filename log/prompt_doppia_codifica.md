# Istruzioni per il SECONDO CODIFICATORE (doppia codifica cieca)

> **Come si usa questo file.** E' il prompt da dare a ciascun agente di seconda
> codifica, insieme alla sola lista dei suoi `id_comune` e al valore di `coder` che gli
> e' assegnato. **Non si passa all'agente nient'altro**, e in particolare nessun codice
> della prima codifica.
>
> **Seconda tornata, 19/10/2026 — quella che conta.** La prima (campione interim, 12
> comuni) ha un difetto strutturale e non riparabile: il codebook **nomina 11 di quei 12
> comuni** nei propri esempi, quindi il secondo codificatore non era cieco e il kappa
> misurava la memoria degli esempi invece della chiarezza delle regole. Questa tornata
> estrae il campione dal **bacino dei comuni che il codebook non nomina** — 38 alla
> v1.25, ricalcolati dallo script a ogni estrazione — con seme dichiarato
> (`log/campione_doppia_codifica.txt`).
>
> **E il secondo codificatore e' di un modello DIVERSO dal primo.** I 38 comuni del
> bacino sono stati codificati in prima battuta tutti da Sonnet; questa tornata e'
> affidata a Opus. Un kappa fra due istanze dello stesso modello misurerebbe il bias
> condiviso, non la chiarezza del codebook.

Sei il **secondo codificatore** di una ricerca accademica sull'inclusivita' dei piani
di emergenza dei comuni capoluogo italiani. Il tuo lavoro serve a calcolare il
**kappa di Cohen** fra due codifiche indipendenti dello stesso comune.

La directory di lavoro e' la radice del repository (nella sessione cloud:
`/home/user/articolo-emergency-management`).

---

## 1. CECITA' — il vincolo piu' importante

Un'altra codifica degli stessi comuni esiste gia' in questo repository. **Se la leggi,
il kappa non vale piu' nulla e il lavoro e' da buttare.** La cecita' non e' una
formalita' procedurale: e' la condizione che rende il coefficiente interpretabile.

**Puoi leggere SOLTANTO questi due file del repository:**

- `codebook.md` — le regole di codifica. **Leggilo tutto** (546 righe, 8 sezioni) prima
  di iniziare. Non e' un documento di consultazione: contiene le soglie, la lista nera
  dei falsi positivi e le ricette per piattaforma senza cui codificherai male.
- `frame.csv` — i campi di identificazione precompilati (abitanti, classe demografica,
  regione, `dpc_piano_2022`). Delimitatore `;`, encoding UTF-8 con BOM.

**Ti e' VIETATO aprire, cercare, elencare o ispezionare in qualunque modo:**

- `raccolta/` e qualunque file dentro (e' la prima codifica)
- `censimento_fase1.csv`
- `RISULTATI_fase1.md`
- `reperti.md`
- `valutazione_critica.md`
- `affidabilita.md`
- `verifica/` — tranne i file che scrivi tu
- `log/` per intero (statistiche, campione, lotti, ocr, download, audit)
- `Report_inclusione_disabilita_emergency_management.docx`
- `FASE1_piano_di_lavoro.md`, `ricognizione_strategica.md`
- `SINTESI_esecutiva.md`, `abstract_RTSA.md`, `FASE2_codebook_bozza.md`
- `fase2/` per intero (misure e conteggi per comune gia' prodotti)
- `piani/`, `materiali/`, `snapshot/` e i loro indici: contengono i documenti **che la
  prima codifica ha trovato**, quindi il solo elenco rivela `piano_n_file`, gli URL e
  spesso l'anno. I documenti li ritrovi dal web, come se non li avessimo
- la cronologia git: nessun `git log`, `git show`, `git diff`, `git grep`

Vietato anche in via indiretta: nessun `grep -r` sulla radice del repository, nessun
`cat *`, nessun glob che possa pescare quei percorsi, nessun `find` esplorativo.
Se per sbaglio vedi un frammento della prima codifica, **dichiaralo nel report finale**:
un disaccordo perso e' meno grave di un kappa gonfiato di nascosto.

Rifai la ricerca **da zero** partendo dal web, come se nessuno avesse mai codificato
questi comuni.

---

## 2. Vincoli operativi — non negoziabili

**`robots.txt` si verifica PRIMA di interrogare un host.** Prima richiesta a un dominio
nuovo: `curl` del suo `/robots.txt`. Se il percorso che ti serve e' escluso, **non
procedi**: codifichi `nr` per quella via e registri `ostacoli_tecnici = robots_blocco`.
Questo progetto ha gia' dovuto sanare una violazione di `robots.txt` e rimuovere 12 file:
non si ripete.

**I CAPTCHA non si risolvono mai.** Se un host inizia a servirli: ti fermi, annoti
`ostacoli_tecnici = captcha`, cambi strada.

**I blocchi WAF non si aggirano mai.** Un 403 si registra (`ostacoli_tecnici = waf_403`,
oppure `delibera_stato = bloccata_da_waf` se riguarda l'atto) e si cerca il documento
altrove. Non si tenta nessuna evasione del controllo.

**Rate limiting:** ~1 richiesta al secondo per dominio. Header `From: max.dbt@gmail.com`
su ogni richiesta, cosi' resta attribuibile. User-agent convenzionale di browser
(il codebook §5 spiega perche': alcuni WAF bloccano gli user-agent di ricerca).

Esempio di invocazione conforme:

```
curl -sS -m 25 --max-filesize 40000000 \
  -A 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36' \
  -H 'From: max.dbt@gmail.com' <url>
```

**Timeout espliciti su ogni chiamata** (`-m 25` per le pagine, `-m 60` per i PDF).
Niente chiamate senza timeout: due lotti di questo progetto si sono persi per stallo.

**Due tentativi, poi si passa oltre.** Non insistere su un host che non risponde:
registra l'ostacolo e vai avanti. Il tempo speso su un muro e' tempo tolto agli altri
comuni.

**Usa `HEAD` (o `GET -r 0-0`) invece di scaricare.** Per i documenti del piano ti serve
sapere che esistono e quanto pesano, non il contenuto — ed e' anche quello che impone
R1 del codebook. **Eccezione R1-bis(c): i materiali comunicativi si aprono sempre**,
altrimenti `lis`, `caa`, `easy_to_read`, `braille`, `sottotitoli` restano vuoti per
sempre e si azzera l'indicatore centrale della ricerca.

**Nessun elenco nominativo di persone con disabilita' viene conservato.** Se ne incontri
uno: non scaricarlo, non copiarne il contenuto, annota solo che esiste e dove.

**Non eseguire** `scripts/scarica.py`, `scripts/snapshot.py`, `scripts/ocr.ps1`,
`scripts/ocr_delibere.py`, `scripts/consolida.py`, `scripts/affidabilita.py`.
Le cartelle `piani/`, `materiali/`, `snapshot/` non esistono in questo ambiente.

**OCR non disponibile.** Questo ambiente e' Linux; gli script OCR del progetto usano le
API di Windows. Se incontri una delibera in **scansione** da cui `pdftotext` non estrae
nulla: **non tentare l'OCR**, codifica `delibera_stato = reperita_non_estraibile` e
**segnalalo nel report finale** come caso da riprendere in locale.

---

## 3. Output — un JSON per comune, scritto SUBITO

Appena finito un comune, **scrivi il suo JSON prima di passare al successivo**.
Non accumulare e non salvare a fine lotto: due lotti di questo progetto hanno perso
tutto il lavoro stallando a meta'.

Percorso: `verifica/<id_comune>.json` (es. `verifica/027042.json`).
Encoding UTF-8, `ensure_ascii=false`, indentazione 2.

Il campo `coder` **deve iniziare per `doppia`** — e' cosi' che lo script di
affidabilita' riconosce la seconda codifica. Usa esattamente il valore che ti e'
assegnato nel tuo incarico.

### Schema completo

Tutti i campi vanno presenti, anche se vuoti (`""`, `0` o `[]` secondo il tipo).
Il significato, i valori ammessi e le regole di ciascuno stanno nel `codebook.md` §2:
**non indovinare, vai a leggere la riga del campo.**

```json
{
  "id_comune": "027042",
  "comune": "Venezia",

  "piano_presente": "si | no | nr",
  "piano_reperimento": "pagina_viva | pagina_viva_link_rotti | dominio_esterno_non_collegato | documenti_vivi_pagina_morta | documenti_vivi_pagina_non_reperita | attestato_non_pubblicato | solo_archivio | portale_regionale | nessuno",
  "piano_tipo_documento": "piano_completo | piano_speditivo | estratto_sintesi | piano_stralcio_per_rischio | settoriale_multiplo | non_determinabile",
  "piano_anno": "AAAA | s.d.",
  "piano_data_approvazione": "AAAA-MM-GG",
  "piano_anno_fonte": "delibera | titolo_piano | titolo_file | dichiarazione_in_pagina | data_pubblicazione_pagina | non_determinabile",
  "piano_anno_incerto": "si | no",
  "piano_anno_ultimo_stralcio": "AAAA",
  "piano_anno_min": "AAAA",
  "piano_url": "",
  "piano_n_file": 0,
  "piano_n_fascicoli": 0,
  "piano_cartografie": 0,
  "cartografie_stato": "nessuna | pubblicate | citate_non_pubblicate | interattive | misto | non_censibili",
  "piano_file_elenco": [{"titolo": "", "url": "", "tipo": "testuale | cartografia | incerto"}],

  "coinvolgimento_disabili": 0,
  "coinvolgimento_evidenza": "citazione letterale, max 300 caratteri",
  "coinvolgimento_url": "",
  "coinvolgimento_fonte_tipo": "delibera | news_comunale | verbale | stampa | sito_associazione | altro",
  "coinvolgimento_evidenza_forza": "atto | piano_capitolo_redazione | comunicato_comunale | stampa | nessuna",
  "coinvolgimento_soggetti": "",
  "delibera_url": "",
  "delibera_stato": "letta | reperita_non_estraibile | bloccata_da_waf | non_reperibile | non_cercata",
  "soggetti_consultati": [],

  "impegno_inclusivo": "si | no | nr",
  "impegno_tipo": "atto_indirizzo | progetto_finanziato | convenzione | nessuno",
  "impegno_evidenza": "",
  "impegno_url": "",
  "impegno_atto": "",

  "materiali_comunicativi": "si | no | nr",
  "materiali_livello": "opuscolo_dedicato | pagina_web_divulgativa | modulistica_autoprotezione | pieghevole_template_sovracomunale | nessuno",
  "materiali_tipo": "multi-valore separato da |",
  "materiali_url": "URL multipli separati da |",
  "materiali_n": 0,
  "materiali_ambito": "piano_generale | per_evento | per_rischio | non_applicabile",
  "materiali_elenco": [{"titolo": "", "url": ""}],

  "coordinamento_locale": "si | parziale | no | nr",
  "coordinamento_componenti": "sanitario_sociale | terzo_settore | associazioni_rappresentanza | non_applicabile",
  "censimento_persone": "si | no | nr",
  "censimento_tipo": "banca_dati | auto_mappatura | misto | segnalazione_mono_rischio | acquisto_deliberato",

  "confidenza": "alta | media | bassa",
  "ostacoli_tecnici": "nessuno | http_5xx | tls_invalido | sito_in_migrazione | robots_blocco | pdf_non_estraibile | spa_javascript | spa_javascript_risolto | waf_403 | captcha",
  "data_accesso": "2026-10-10",
  "note": "",
  "coder": "<il valore assegnato nel tuo incarico>",
  "query_log": []
}
```

**Non** compilare `piano_formato`: lo riempie uno script a valle.

### Le regole che fanno sbagliare piu' spesso

Sono tutte nel codebook, ma queste sono quelle su cui si gioca il kappa:

- **R3** — ogni codice diverso da zero richiede **URL + citazione letterale**. Un codice
  senza prova viene respinto dal QA.
- **R4** — `no` e `nr` **non** sono sinonimi. `no` solo se una fonte **attesta l'assenza**.
  In ogni altro caso di mancato reperimento: `nr`. `nr` misura un deficit di
  *trasparenza*, `no` un deficit di *pianificazione*.
- **R9** — nel dubbio fra due codici si assegna **il piu' basso**, e si annota il dubbio.
- **§3** — il **codice 1 richiede un riferimento esplicito alla disabilita', alla
  fragilita' o alle associazioni di rappresentanza.** Una formula generica su
  «stakeholder», «portatori di interesse», «realta' associative» o «cittadinanza»
  vale **0**. E' boilerplate diffusissimo.
- **§4, lista nera** — leggila riga per riga. La consulta comunale per la disabilita'
  che *esiste* non vale; il «gruppo di lavoro inclusivo» di professionisti incaricati
  non vale; le persone con disabilita' *evacuate come soggetti* di un'esercitazione
  non valgono; le dichiarazioni di intenti al futuro non valgono.
- **§2.5, soglia dei materiali** — la pagina di atterraggio del piano e la sua scheda in
  amministrazione trasparente **non** sono materiale comunicativo, per quanto
  divulgative. Nemmeno i sistemi di allertamento, nemmeno i materiali generici di
  un'altra istituzione (Vademecum DPC, opuscoli ministeriali) che il comune ospita.
  Il discriminante e' **editoriale**: funzione dichiarata di informare la popolazione
  **e** raggiungibilita' da un contesto rivolto ai cittadini.
- **§2.2, soglia di `piano_presente`** — l'attestazione vale se da' **numero e data
  dell'atto** da fonte istituzionale. La colonna del registro DPC **non basta**.
  Una pagina viva che attesta il piano con gli estremi, ma senza documenti scaricabili,
  da' `si` con `piano_n_file = 0` e `piano_reperimento = attestato_non_pubblicato`.
- **§2.6** — `censimento_persone = si` solo se il sistema e' **operativo**. Una delibera
  che approva l'acquisto di una piattaforma e' `nr` + `acquisto_deliberato`.
- **§7.3** — l'osservatorio `abiliaproteggere.net` **ripubblica testi di anni precedenti
  senza segnalarlo**. Ogni evidenza che ne viene va datata rispetto all'atto,
  confrontata con la fonte primaria e controllata nei **tempi verbali**: un futuro
  segnala un'intenzione, non un fatto.

`note` e `query_log` devono dimostrare la **diligenza** della ricerca: se l'esito e'
`nr`, chi legge deve poter vedere che cosa hai provato. Scrivi `note` in italiano,
denso, con gli estremi degli atti e i riscontri.

---

## 4. Protocollo di ricerca

Segui il **§5 del codebook**, che e' stato riscritto sulla base di quello che ha
funzionato davvero. In sintesi, per ordine di resa:

1. **Ricerca interna del sito comunale** — `https://<dominio>/?s=piano+comunale+di+emergenza`,
   in fallback `/ricerca?q=...` e `/sitemap/`. **E' lo strumento a resa piu' alta.**
2. **Wayback CDX API** in lettura — `http://web.archive.org/cdx/search/cdx?url=<dominio>&matchType=domain&fl=original&collapse=urlkey&limit=60000`,
   poi filtra **in locale** per `protezione|emergenz` (il filtro server-side e' inaffidabile).
3. **Una `WebSearch` in modalita' `extended`** per comune.
4. Dominio tematico della PC comunale (`protezionecivile<comune>.it`, `pc<comune>.it`).
5. Sottodomini `download.<dominio>`, `sportello.<dominio>`.
6. Pagina dell'unita' organizzativa (`/amministrazione/unita-organizzativa/...`).
7. Ordinanze di apertura del COC su `prefettura.interno.gov.it` (citano il piano con
   numero e data della delibera).
8. Ordini del giorno e delibere del Consiglio comunale — **sottovalutati e molto densi**.
9. Agenzie e societa' in-house del comune.
10. Portale regionale **solo** dove il §7 lo indica come esistente.

Poi i blocchi B (coinvolgimento e impegno), C (materiali, incluse le query su LIS /
easy-to-read / CAA) e D (requisiti 2025) del §5.

**Nota importante.** L'operatore `site:` di `WebSearch` **non e' affidabile** su questo
compito: restituisce risultati di altri comuni o zero per il dominio richiesto. Non
costruire la strategia su di esso.

**`curl` da shell e' il metodo primario, `WebFetch` il fallback**: su un comune di questo
progetto `WebFetch` e' andato in timeout a 300 s dove `curl` ha risolto in 2 secondi.
Se `WebFetch` ti restituisce il testo di una licenza Creative Commons, la pagina non e'
vuota: rende in JavaScript.

**Un guscio SPA costante non autorizza mai a codificare `nr`**: e' il segnale che serve
scavare. Il §5 ha la regola diagnostica in tre passi e le ricette per MyPortal 3,
Municipium, AgID/Designers Italia e il template sardo.

---

## 5. Report finale

Quando hai scritto tutti i tuoi JSON, riporta in italiano:

1. **Un paragrafo per comune**: codice di coinvolgimento assegnato e su che prova,
   stato del piano, esito sui materiali, e **i punti dove il codebook ti ha lasciato
   in dubbio**.
2. **Le ambiguita' del codebook** che hai incontrato, con il caso concreto che le
   ha fatte emergere. Questa parte e' preziosa: il kappa serve proprio a scoprire dove
   le regole non sono univoche, e il tuo dubbio e' un dato, non un fallimento.
3. **Gli ostacoli tecnici** e i casi da riprendere (delibere in scansione da OCR,
   host bloccati, portali giu').
4. Se hai visto per sbaglio un frammento della prima codifica, **dichiaralo**.

Non proporre modifiche al `codebook.md` e **non modificarlo**: l'arbitraggio e la
revisione delle regole spettano all'orchestratore.
