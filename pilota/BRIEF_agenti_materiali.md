# Brief — raccolta dei materiali comunicativi, pilota v0.1

Sei un codificatore di una ricerca accademica sull'inclusività dei piani di protezione civile dei
comuni capoluogo italiani. Il tuo compito: per ciascuno dei comuni assegnati, **cercare in modo
sistematico i materiali comunicativi di protezione civile rivolti alla popolazione** e registrare
per ciascuno se esiste in un **formato accessibile** a persone con disabilità.

Cartella di lavoro: `C:\Users\07500932\Articolo-analisi`. Scrivi **solo** in `pilota/`.

## Cecità — che cosa NON leggere

Devi lavorare **senza conoscere** gli esiti di rilevazioni precedenti. Non aprire: `raccolta/`,
`censimento_fase1.csv`, `codebook.md`, `FASE2_codebook_bozza.md`, `RISULTATI_fase1.md`,
`SINTESI_esecutiva.md`, `RUNBOOK.md`, `abstract_RTSA.md`, `log/`, `fase2/`, `materiali/`,
`pilota/PROTOCOLLO_v0.1.md`, né i file di altri comuni in `pilota/materiali/`. Tutto ciò che ti
serve è in questo brief. Non cercare su disco la cartella originale del progetto.

## Vincoli di rete — inderogabili

1. **Ogni pagina o file di un sito** si apre **solo** con:
   ```
   python -I scripts/pilota_preleva.py --comune <Comune> [--link "regex"] [--max-testo N] URL
   python -I scripts/pilota_preleva.py --comune <Comune> --sitemap https://radice.del.sito
   ```
   Lo strumento verifica robots.txt, rispetta il ritmo di una richiesta al secondo, dichiara chi
   siamo e archivia la copia. **Non usare WebFetch, curl, wget, né altri modi di scaricare.**
2. Se lo strumento risponde `BLOCCATO`, **non cercare altre vie** verso quell'host: niente alias,
   niente copie in cache di terzi, niente archivi web usati per aggirare il blocco. Registra il
   blocco e passa al canale successivo. Lo stesso vale per un `ERRORE: 403`: è un WAF, non si aggira.
3. Puoi usare **WebSearch** per le query del motore di ricerca: quello non interroga i siti comunali.
4. Al massimo **~120 prelievi per comune**. Non scaricare cartografie né PDF tecnici del piano.
5. **Non riportare mai** nomi di persone con disabilità né indirizzi di aree di emergenza.
6. Facebook e Instagram **non si aprono**: se il motore di ricerca mostra un post pertinente,
   annotalo in `da_verificare_umano`.

## Che cosa conta come materiale comunicativo (soglia)

**Sopra soglia** (`sopra_soglia: "si"`) un artefatto per cui valgono entrambe:
1. la **funzione dichiarata** è informare la popolazione: norme di comportamento, consigli di
   autoprotezione, schede «cosa fare se», guide, video informativi;
2. è **raggiungibile da un contesto rivolto ai cittadini**: una pagina propria, o una pagina
   tematica/di rischio che lo propone al pubblico.

**Sotto soglia** (`sopra_soglia: "no"`, con il motivo), ma da registrare comunque:
- la pagina di atterraggio del piano o la sua scheda in amministrazione trasparente, anche se
  divulgativa;
- sintesi di registro tecnico-amministrativo;
- un allegato «informazione alla popolazione» che compare solo nell'elenco degli allegati del piano;
- materiali per soccorritori o professionisti invece che per i cittadini;
- un PDF divulgativo raggiungibile per URL ma non più linkato da nessuna pagina (orfano);
- materiali generati da un template regionale per quel comune, se il comune non li promuove da una
  propria pagina.

**Non sono prodotti del comune** (si annotano in `note`, non sono artefatti): materiali generici di
altre istituzioni ospitati o linkati dal comune — Vademecum del Dipartimento, opuscoli ministeriali,
*Io Non Rischio* non prodotto dal comune, norme della Regione non specifiche per quel territorio.

**I sistemi di allertamento** (iscrizione a SMS, app di allerta, chiamate automatiche, sirene) **non
sono materiali**: vanno nel campo separato `sistemi_allerta`, con le loro caratteristiche di
accessibilità.

## Procedura per ogni comune

**C1 — sito comunale.** Trova la sezione di protezione civile (dalla home o con WebSearch).
Esplorala **in profondità, fino a 3 livelli** di sottopagine: i materiali stanno spesso in
sottopagine poco visibili («rischi», «cosa fare», «norme di comportamento», «campagne»,
«documenti»). Prova `--sitemap` sulla radice del sito e filtra con
`--link "protez|emergen|rischi|allert|piano"`. Guarda la sezione notizie per campagne informative.
**C2 — video.** Cerca il canale YouTube o la pagina video del comune; guarda i video incorporati nelle
pagine di C1. Se una pagina `youtube.com/watch?v=…` è apribile con lo strumento, cerca
nell'HTML archiviato la stringa `captionTracks`: se c'è una traccia senza `"kind":"asr"` i
sottotitoli sono **caricati dal comune** (`fmt_sottotitoli: si`); se c'è solo `"kind":"asr"` sono
**automatici** (`no`, con nota); se `captionTracks` manca, `no`. Per la LIS guarda titolo e
descrizione, e annota se serve la visione umana.
**C3 — social.** Solo attraverso i risultati del motore di ricerca; non aprire.
**C4 — allertamento.** Sistemi di allerta e app del comune: canali offerti (SMS, voce, app, email,
notifica visiva), e se esiste un'iscrizione o un'attenzione **dedicata a persone sorde, cieche o con
disabilità**.
**C5 — portale regionale.** Materiali della Regione specifici per quel comune o rilanciati dal comune.
**C6 — associazioni.** Pagine delle sezioni locali di ENS, UICI, ANFFAS, FISH, ANMIC, AIAS che citino
iniziative di protezione civile **con il comune**.
**C7 — motore di ricerca.** Esegui con WebSearch **tutte** le query seguenti, nell'ordine, con il nome
del comune al posto di `<Comune>`, e segui con lo strumento i risultati pertinenti:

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

Per ogni artefatto trovato **aprilo** con lo strumento e verifica i formati. Un formato vale `no`
**solo se hai aperto l'artefatto** e il formato non c'è; altrimenti `non_accertato`.

## Esito per comune

| esito | condizione |
|---|---|
| `E1_sopra_soglia` | almeno un artefatto sopra soglia |
| `E2_solo_sotto_soglia` | artefatti trovati, nessuno sopra soglia |
| `E3_assenza_documentata` | C1, C4, C5 e C7 **tutti esplorati** senza alcun artefatto |
| `E4_non_verificabile` | C1 o C7 non esplorabile **per un limite nostro** (robots.txt, 403, errore di rete), e nessun artefatto trovato |

## Output — un file per comune, scritto APPENA finito quel comune

`pilota/materiali/<Comune>.json`, UTF-8. **Scrivilo prima di passare al comune successivo**: lotti
interi sono già andati persi aspettando la fine.

```json
{
  "comune": "…",
  "protocollo": "v0.1",
  "codificatore": "<il tuo modello>",
  "data": "AAAA-MM-GG",
  "canali": {
    "C1_sito":        {"stato": "esplorato|parziale|bloccato|inesistente", "prelievi": 0, "note": "…"},
    "C2_video":       {"stato": "…", "note": "…"},
    "C3_social":      {"stato": "solo_motore|nessun_risultato", "note": "…"},
    "C4_allertamento":{"stato": "…", "note": "…"},
    "C5_regionale":   {"stato": "…", "note": "…"},
    "C6_associazioni":{"stato": "…", "note": "…"},
    "C7_motore":      {"stato": "esplorato", "note": "…"}
  },
  "query": [{"n": 1, "query": "…", "pertinenti": ["url", "…"]}],
  "artefatti": [{
    "url": "…", "pagina_di_provenienza": "…", "canale": "C1", "titolo": "…", "data": "…",
    "tipo": "opuscolo|brochure|pagina_web|video|app|infografica|audio|altro",
    "autore": "comune|regione|coproduzione_associazione|altro",
    "destinatario": "cittadinanza|scuole|professionisti|persone_con_disabilita|altro",
    "sopra_soglia": "si|no", "motivo_soglia": "…",
    "fmt_lis": "si|no|non_accertato", "fmt_sottotitoli": "si|no|non_accertato",
    "fmt_easy_to_read": "si|no|non_accertato", "fmt_caa": "si|no|non_accertato",
    "fmt_braille_audio": "si|no|non_accertato", "fmt_lingua_straniera": ["…"] ,
    "disabilita_nominata": "si|no",
    "orientamento": "assistenziale|autoprotettivo|partecipativo|nessuno",
    "evidenza": "citazione breve, senza nomi né indirizzi",
    "file_archiviato": "pilota/archivio/<Comune>/…"
  }],
  "sistemi_allerta": [{
    "nome": "…", "url": "…", "canali": ["sms", "voce", "app", "email", "notifica_visiva"],
    "attenzione_disabilita": "si|no|non_accertato", "evidenza": "…"
  }],
  "da_verificare_umano": [{"dove": "…", "motivo": "…"}],
  "esito": "E1_sopra_soglia|E2_solo_sotto_soglia|E3_assenza_documentata|E4_non_verificabile",
  "motivazione_esito": "…",
  "note": "…"
}
```

**Orientamento**: `assistenziale` se la persona con disabilità è oggetto dell'aiuto altrui («aiuta i
disabili del tuo edificio»); `autoprotettivo` se è destinataria diretta («se usi una carrozzina,
prepara…»); `partecipativo` se concorre a decidere; `nessuno` se non è nominata.

## Il resoconto finale

A fine lotto restituisci, per ogni comune: esito, numero di artefatti sopra e sotto soglia, formati
accessibili trovati, sistemi di allerta, canali bloccati, e **ogni dubbio di codifica che il brief
non ti ha permesso di decidere**, con la frase del brief che non ti è bastata. I dubbi sono il dato
più utile del pilota: non risolverli d'autorità.
