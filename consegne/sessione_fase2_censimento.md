# Fase 2: censimento con il codebook v0.7 (domanda 1)

**Stato al 03/12/2026:** 41 comuni committati su 95 con un dossier. Tre lotti in corso (da Cremona
a Forlì, da Isernia a Lecco, da Livorno a Massa). Codifica finita prevista il 5/12, analisi il 6/12.
L'utente vuole l'analisi **entro il 7/12**.

## Che cosa si misura
Quanto il piano comunale recepisce le Indicazioni operative del 10/03/2025: 4 obiettivi e 9 requisiti
(scala 0-3, oppure `nr`), più gli 8 formati di comunicazione accessibile. È un censimento: tutti i
comuni con un piano leggibile (decisione del 26/11).

## Come
- **Brief:** `fase2/BRIEF_codifica_v07.md`. Dal 03/12 c'è la sezione «Modalità risparmio»:
  `tipi_disabilita` = `nr`, motivi e citazioni brevi, al massimo 8 ricerche per comune.
- **Strumento:** `fase2/STRUMENTO_v07_redatto.md`, la stessa copia che ha superato la doppia
  codifica cieca del 10/11 (accordo esatto 0,731, Wilson [0,615-0,823]).
- **Codificatori:** Sonnet, un codificatore per comune, lotti da 4-6 comuni. Ciascuno vede solo il
  dossier `fase2/dossier/<Comune>.md` e la ricerca sul testo `scripts/fase2_cerca.py`.
- **Output:** `fase2/codifica_v07/<Comune>.json`, scritto una sola volta.
  - Schema: `python -I scripts/fase2_valida_v07.py`, deve dare 0 difetti.
  - Un commit per lotto.
- **Risultati:** `python -I scripts/fase2_risultati_v07.py` scrive `fase2/RISULTATI_fase2_v07.md`
  (GENERATO). Il file contiene distribuzioni, somma per comune con il suo denominatore,
  prima/dopo il decreto e formati.
- **Accessibilità tecnica dei PDF:** rimisurata il 03/12 (`fase2/accessibilita.csv`).
  - 96 comuni, di cui 94 con testo leggibile.
  - 25 comuni hanno tutti i file taggati.
  - 26 hanno almeno un file che è solo una scansione o ha caratteri corrotti.

## Regole che decidono i numeri
- **R11:** se manca il documento che porta il requisito, il codice è `nr`, mai 0. I `nr` sono esclusi
  dalle somme e ogni somma dichiara il suo denominatore.
- **Non eleggibili** (tutto `nr`) finora: Bologna (solo i piani stralcio), Bolzano (un opuscolo),
  Caltanissetta (solo la parte sul rischio industriale), Carbonia (mancano gli Allegati 1 e 2),
  Chieti. Senza dossier: Barletta, Campobasso, Rimini. Da recuperare, se possibile, in
  `recupero_manuale/`.
- **Elenchi nominativi** previsti dai piani (Avellino, Catania, Grosseto, Imperia): annotati come
  reperto, mai citati.

## Limiti da dichiarare nel paper
- Sul censimento c'è un solo codificatore. L'affidabilità è quella misurata il 10/11 su 6 comuni.
- Casi dubbi ricorrenti, non uniformati per mancanza di tempo:
  - una riga di una tabella di funzione vale come procedura? (Test C, §6.3);
  - i minori e gli anziani contano come gruppo? (§6.1-bis);
  - il futuro procedurale («provvederà») vale come misura? (Test D).

  Vanno dichiarati come fonte di rumore sul confine 1/2.
- Le codifiche v0.6 in `fase2/codifica/` sono superate: non vanno mescolate con la v0.7.
