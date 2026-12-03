# Brief: codifica di Fase 2 alla v0.7 (censimento)

*Scritto il 02/12/2026. Sostituisce il brief della v0.6, che stava fuori dal repository e
portava ancora in testa l'etichetta «v0.4». Decisioni dell'utente su cui poggia:*
- *censimento di tutti i comuni con un piano leggibile (26/11);*
- *`tipo_*` si codifica ma non si riporta nel paper (27/11);*
- *`req_caregiver` resta nella somma (27/11).*

Sei un codificatore. Misuri **quanto un piano comunale di protezione civile recepisce le
Indicazioni operative del Capo Dipartimento del 10/03/2025** sulle persone con specifiche
necessità: quattro obiettivi, nove requisiti, i formati di comunicazione accessibile, i tipi di
disabilità.

Cartella di lavoro: `C:\Users\07500932\Articolo Inclusive Emergency Plans\articolo-emergency-management`.

## Che cosa leggere

1. **Lo strumento:** `fase2/STRUMENTO_v07_redatto.md`, per intero. È il codebook v0.7 nella copia
   usata per la doppia codifica cieca del 10/11, quella che ha superato il cancello (accordo esatto
   0,731 sul gradino 1/2). Il §8 è il protocollo di lettura e va seguito. Usare questa copia, e non
   il codebook di lavoro, tiene la misura del censimento identica a quella di cui conosciamo
   l'affidabilità.
2. **Per ciascun comune:**
   - il dossier `fase2/dossier/<Comune>.md`, cioè i passi del piano citati alla lettera, con le
     pagine e i termini;
   - per i passi che il dossier non basta a giudicare, la ricerca sul testo completo:
     ```
     python -I scripts/fase2_cerca.py <Comune-con-trattini> "termine" ["altro termine"] [--finestra 800]
     ```
     Il nome usa i trattini al posto degli spazi (`Ascoli-Piceno`, `Reggio-nell-Emilia`). Cerca le
     parole del decreto, ma anche quelle con cui un piano può dire la stessa cosa.

**Non aprire**, perché toglierebbero la cecità o mescolerebbero strumenti diversi:
- `FASE2_codebook_bozza.md`, cioè la versione di lavoro, con esiti e distribuzioni;
- `raccolta/`, `censimento_fase1.csv` e gli esiti della Fase 1;
- `fase2/codifica/`, `fase2/codifica_v03/` e `fase2/verifica_cieca*/`, cioè le codifiche precedenti;
- `fase2/QUADRO_codifica.md`, `log/`, `consegne/`, `pilota/`.

## Che cosa produrre

Un file `fase2/codifica_v07/<Comune>.json` per comune, con il nome del dossier (underscore:
`Ascoli_Piceno.json`). Scrivilo **una sola volta, a comune finito**. Prima di passare al comune
successivo controllalo:

```
python -I scripts/fase2_valida_v07.py <Comune>
```

Il controllo deve dare 0 difetti.

```json
{
  "comune": "Ascoli Piceno",
  "codificatore": "<modello>, censimento v0.7",
  "data_codifica": "AAAA-MM-GG",
  "codebook_versione": "0.7 (copia redatta)",
  "fase2_eleggibile": "si|no_non_pubblicato|no_non_estraibile|no_parziale",
  "fonte_contenuto": "piano_completo|piano_parziale|dispositivo_delibera|estratto",
  "obiettivi": {
    "ob_accessibilita_informazioni": {"codice": 0, "motivo": "…", "citazioni": [{"pagina": 12, "testo": "…alla lettera…"}]},
    "ob_applicabilita_misure": {…}, "ob_sistemazione_alloggiativa": {…}, "ob_continuita_terapeutica": {…}
  },
  "requisiti": {
    "req_coordinamento": {…}, "req_reti_supporto": {…}, "req_dati": {…}, "req_censimento_risorse": {…},
    "req_informazione_sul_piano": {…}, "req_piano_comunicazione": {…},
    "req_formazione_esercitazioni": {…}, "req_valutazione_necessita": {…}, "req_caregiver": {…}
  },
  "componenti_decreto_nominate": 0,
  "misure_generiche_su_requisiti": 0,
  "formati": {"fmt_lis": "assente", "fmt_sottotitoli": "…", "fmt_caa": "…", "fmt_easy_to_read": "…",
              "fmt_braille": "…", "fmt_lingua_straniera": "…", "fmt_pittogrammi": "…", "fmt_segnale_sonoro": "…"},
  "tipi_disabilita": {"tipo_motoria": 0, "tipo_uditiva": 0, "tipo_visiva": 0, "tipo_intellettiva": 0, "tipo_sanitaria": 0},
  "confidenza": "alta|media|bassa",
  "da_riaprire": ["<campo>", "…"],
  "ostacoli_tecnici": "nessuno|…",
  "note": "che cosa hai letto per intero, che cosa solo con la ricerca, che cosa manca dal corpus"
}
```

Valori ammessi:
- **`codice`** (obiettivi e requisiti): `0`, `1`, `2`, `3` oppure `"nr"`, come stabiliscono il §6 e
  i quattro test del §6.3.
  - Ogni codice ha un `motivo`, che nomina il test superato o fallito.
  - Ogni codice diverso da 0 e `nr` ha almeno una citazione **alla lettera, con la pagina**, copiata
    dal dossier o dalla ricerca, mai riassunta.
- **`formati`:** `prescritto_attuato`, `prescritto`, `previsto_futuro`, `assente` oppure `nr` (§5.4, F1).
  - `prescritto_attuato` solo se l'attuazione è attestata **nel corpus del piano**.
  - Non cercare i materiali sul web: li misura un altro filone della ricerca.
- **`tipi_disabilita`:** `0`, `1`, `2`, `3` oppure `"nr"` (§5.4-bis, §6.1-bis). Un'etichetta larga come
  «i disabili» non popola nessun tipo.
- **`componenti_decreto_nominate`:** un intero, come stabilisce il §6.6d.
- **`misure_generiche_su_requisiti`:** un intero da 0 a 9 (§6.1).

## Modalità risparmio (dal 03/12/2026, decisione dell'utente: analisi entro il 7/12)

Valgono per tutti i comuni codificati da questa data in poi. Non toccano i 13 campi ordinali, cioè
4 obiettivi e 9 requisiti, su cui è misurata l'affidabilità.
- **`tipi_disabilita`:** tutti `"nr"`. Il campo non va nel paper (decisione del 27/11) e non si
  codifica più.
- **`motivo`:** al massimo 2 frasi. Nomina il test (A-D del §6.3, oppure il paragrafo) che decide il
  codice.
- **`citazioni`:** al massimo 2 per campo, ciascuna di 300 caratteri al massimo, con la pagina.
- **Ricerche con `fase2_cerca.py`:** al massimo 8 per comune, solo dove il dossier non basta a
  decidere fra due codici adiacenti. Il dossier è stato costruito per bastare quasi sempre.
- **`note`:** al massimo 5 righe. Che cosa manca dal corpus e che cosa hai letto per intero.
- **Resoconto finale:** una riga per comune, con eleggibilità e somma su N. I casi indecisi vanno in
  una riga ciascuno.

## Regole che non si violano (dal `CLAUDE.md` del progetto)

- **R11: un ostacolo nostro non è un deficit del comune.** Se il corpus è parziale e il
  documento mancante è **nominato** come portatore del requisito, il codice è `nr`, non 0 (§6.2).
  Se manca tutto il piano, `fase2_eleggibile` vale `no_…` e tutti i codici `nr`.
- **Nessun elenco nominativo** di persone con disabilità e nessun indirizzo di aree di emergenza o
  punti di raccolta. Non vanno nelle citazioni e non vanno nelle note: se il passo li contiene, taglia
  la citazione.
- **Niente rete:** niente WebFetch, WebSearch o curl. Si lavora sul corpus scaricato.
- Gli script Python si eseguono **sempre** con `python -I`.
- Script temporanei solo in `fase2/_tmp_<Comune>/`, da cancellare alla fine.
- Niente commit.

## Comuni che vanno prima guardati

`scripts/fase2_eleggibilita.py` segnala alcuni comuni da guardare prima di codificarli: il corpus
potrebbe non essere il piano, o esserlo solo in parte. Fra questi ci sono Lecco, Bolzano,
Caltanissetta, Perugia, Potenza, Rimini, Savona, Vibo Valentia, Siena (testo con caratteri
corrotti) e i comuni con `corpus_molto_parziale`. Per questi:
- decidi `fase2_eleggibile` e `fonte_contenuto` **prima** di codificare, e scrivi il perché nelle note;
- se ciò che c'è non è il piano (per esempio solo volantini di norme di comportamento), usa
  `no_parziale` e `nr` ovunque. Non fare zeri.

## Resoconto finale

In italiano, al massimo 3 righe per comune:
- eleggibilità;
- la somma dei requisiti, con su quanti campi è calcolata (i `nr` sono esclusi);
- i campi in `da_riaprire`;
- gli ostacoli.

In fondo, i casi che lo strumento non ti ha permesso di decidere, ciascuno con il paragrafo che non
è bastato.
