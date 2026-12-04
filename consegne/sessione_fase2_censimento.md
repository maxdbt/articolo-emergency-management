# Fase 2: censimento con il codebook v0.7 (domanda 1)

**Stato al 04/12/2026, sera: censimento CHIUSO, con i recuperi.** 98 comuni codificati su 98 con un
dossier, 0 difetti di schema. Gli eleggibili sono **92**; 6 non sono valutabili (tutto `nr`): Bolzano,
Caltanissetta, Chieti, Lecco, Perugia, Potenza. I recuperi dell'utente del 04/12 e la correzione
dell'OCR sui file con caratteri corrotti hanno aggiunto o completato 8 comuni: Bologna, Campobasso,
Carbonia, L'Aquila, Savona, Siena, Venezia, Vibo Valentia. Le loro codifiche precedenti sono in
`fase2/codifica_v07_superate/`. Risultati in `fase2/RISULTATI_fase2_v07.md`, che è GENERATO: si
rigenera con `python -I scripts/fase2_risultati_v07.py`. Barletta è stata aggiunta in serata
(piano revisione gennaio 2024, recuperato dall'utente: 4 su 9). Novara: l'utente conferma che il PDF
del testo del piano è danneggiato anche sul sito del Comune. È il documento pubblicato a essere
inutilizzabile, non un limite nostro; i contenuti restano `nr` perché non si leggono.

**Risultati principali (definitivi, 04/12 sera, 92 comuni eleggibili; i `nr` sono esclusi dalle somme).**
Fonte: `fase2/RISULTATI_fase2_v07.md`.
- **Livello basso.** La mediana della media per requisito è 0,33 su una scala 0-3; il massimo è 1,33
  (Ancona). Nessun comune ha un codice 3.
- **Si nomina, ma senza procedura.** Il codice più frequente è 1: i piani nominano le persone con
  disabilità, ma raramente scrivono una procedura completa (2).
  - Fa eccezione `ob_applicabilita_misure`, con il 67% di codici ≥2.
  - `req_formazione_esercitazioni` e `req_censimento_risorse` non hanno nessun codice ≥2;
    l'informazione sul piano ne ha 1, il caregiver 2.
- **Prima e dopo il decreto.** I piani approvati dopo il decreto hanno una mediana di 0,44 (19 piani),
  quelli precedenti 0,33 (72 piani). Mann-Whitney: U = 866, z = 1,78, p = 0,074. È una tendenza, non
  un effetto, e il confronto è descrittivo, non causale.
- **Formati accessibili prescritti dai piani: quasi assenti.**
  - LIS: 3 prescritti, 1 previsto.
  - Sottotitoli e pittogrammi: 2 ciascuno.
  - CAA, braille, easy-to-read e segnale sonoro: 1 ciascuno.
  - Lingua straniera: 15 prescritti, 1 attuato.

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
- **Non eleggibili** (tutto `nr`). **Stato finale (04/12 sera): 6 comuni**, cioè Bolzano, Caltanissetta, Chieti,
  Lecco, Perugia e Potenza. Bologna, Carbonia, Savona, Venezia e Vibo Valentia sono stati ricodificati
  dopo i recuperi o dopo la correzione dell'OCR. Sotto c'è la storia degli 11 iniziali, che spiega ogni caso:
  - Bologna: solo i piani stralcio. Il piano generale 2016 (DGC 125/2016, 155 pp.) è online ma non
    linkato dalla pagina del piano:
    `archivio-notizie.comune.bologna.it/wp-content/uploads/2016/04/2016-04-15-Piano-Comunale-ProtCiv.pdf`
    (vedi la scheda `raccolta/037006.json`), da recuperare. Il 04/12/2026 l'utente segnala che il
    Comune ha annunciato un nuovo piano comunale
    (`comune.bologna.it/novita/notizie/nuovo-piano-comunale-protezione-civile`), senza bozza
    pubblicata. Finché non è approvato e pubblicato vale il 2016, quindi Bologna resta «pre»;

  - Bolzano: un opuscolo (estratto del piano 2017) e una relazione di attività, recuperati
    dall'utente il 04/12. Il piano completo non è pubblicato: la relazione stessa dice che online c'è
    solo «un estratto». Il Browser di protezione civile della Provincia
    (`protezione-civile.provincia.bz.it/it/area-protezione-civile/browser-protezione-civile`)
    pubblica dei piani comunali solo i **dati geografici** (aree, risorse, beni vulnerabili), non
    procedure né funzioni. Quindi non basta per la Fase 2, e Bolzano resta `no_parziale`. Nel paper
    è un limite da dire: in Alto Adige il piano si pubblica come strato GIS, non come documento.
    Il browser contiene anche «indirizzi e abitanti»: non si scarica (regola 3). La normativa
    provinciale (LP 15/2002 e direttive) è in `bibliografia/fonti/normativa_bolzano/`;
  - Caltanissetta: solo la parte sul rischio industriale;
  - Carbonia: mancavano gli Allegati 1 e 2. **Recuperati dall'utente il 04/12** (c'è anche l'Allegato 2 con il modello di intervento, 97 pp. di testo leggibile), da ricodificare;
  - Chieti;
  - Lecco: solo volantini. Verificato il 04/12 con la pagina del piano salvata dall'utente: il piano (DCC n. 42 del 26/11/2024) è pubblicato solo come «estratto per la consultazione dei cittadini», cioè aree a rischio e norme di comportamento. Resta `no_parziale`. Le norme di comportamento sono già fra i materiali (domanda 3), sono testi standard del Dipartimento e scaricano sulla famiglia il controllo («Se nella tua famiglia ci sono persone che hanno bisogno di particolare assistenza verifica che nel Piano … siano previste misure specifiche»);
  - Perugia: una sintesi di 17 pagine;
  - Potenza: solo il regolamento del 2010. L'utente conferma il 04/12 che online non c'è altro;
  - Savona: **recuperati dall'utente il 04/12** il piano e la Parte prima (note generali, scenari, procedure e regolamenti operativi). Da ricodificare;
  - Venezia: piano con caratteri corrotti, serve l'OCR, ed è un limite nostro;
  - Vibo Valentia: solo l'elenco delle tavole.

  Recuperi dell'utente del 04/12, fuori dagli 11:
  - **L'Aquila**, senza dossier finora: recuperata la Relazione del Piano di emergenza comunale (dicembre 2021, 171 pp.), da codificare. L'informativa Seveso INFN-LNGS (in italiano e in inglese) è stata aggiunta ai materiali come verifica umana;
  - **Cosenza**: online ci sono solo la delibera CC 25/2023 di approvazione e le relazioni sul rischio sismico. Una notizia annuncia la digitalizzazione del piano, ma il piano non c'è. Resta senza dossier;
  - **Pistoia**: il piano in vigore è quello del 2020 (DCC 183/2020). Il nuovo piano è stato adottato a novembre 2024, con osservazioni fino al 30/04/2025 («una volta adottato definitivamente»): non risulta approvato. Per R6-bis si codifica il piano in vigore. I nuovi allegati, fra cui All. 11 «Programmi informazione popolazione» e All. 12 «Attività addestrative», sono in `recupero_manuale/Pistoia/nuovo piano/` e si usano solo se compare la delibera di approvazione.

  *Stato finale:* Barletta e Campobasso sono stati codificati dopo i recuperi, Siena è stata ricodificata con l'OCR
  corretto, e Novara è stata codificata con il PDF danneggiato alla fonte. Restano senza dossier, fra gli
  altri, Rimini e Cosenza (vedi `TABELLA_comuni.md`). *Nota storica:* Senza dossier: Barletta, Campobasso, Rimini. Da riaprire se si recupera il testo: Novara (il testo
  del piano non è stato estratto), Siena (sei allegati con caratteri corrotti), Pistoia (mancano gli
  allegati). Da recuperare, se possibile, in `recupero_manuale/`.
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
