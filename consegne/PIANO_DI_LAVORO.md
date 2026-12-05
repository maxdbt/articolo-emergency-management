# Piano di lavoro per chiudere il paper

**Scritto il 27/11/2026 · aggiornato il 04/12/2026: A, B e C fatti; D (scrittura) avviata con la sintesi esecutiva** · scadenza del paper completo: **31/01/2027** (RTSA) · budget API 30 € al
giorno, azzerato a mezzanotte (ora di Roma). Con Opus valgono circa 1 milione di token al giorno.

Decisioni dell'utente su cui poggia il piano (26/11/2026):
- **Fase 1:** vale la versione unica della cartella condivisa (`master`). Non ce ne sono altre.
- **Fase 2:** **censimento** di tutti i comuni con il piano, non un campione: l'abstract promette
  «all 109, a complete enumeration».
- **Materiali:** vale l'analisi più recente e completa, cioè quella del ramo `analisi-metodologia`,
  **fusa in `master` il 01/12** (`pilota/`). I campi `materiali_*` della Fase 1 non si
  riallineano: servono solo da controllo.

---

## Dove siamo, parametro per parametro

| parametro dell'abstract | dove | stato al 04/12 |
|---|---|---|
| 1. partecipazione delle persone con disabilità alla redazione | Fase 1, `raccolta/` | ✅ chiuso: 102 zeri su 109 |
| 2. accessibilità tecnica del piano come documento | `fase2/accessibilita.csv` (generato), riportato in `TABELLA_comuni.*` e nella sintesi esecutiva | ✅ chiuso: su **97 comuni con file PDF del piano**, 76 hanno tutti i file con testo leggibile, 21 almeno un file illeggibile (scansione o caratteri corrotti), 23 tutti i file taggati per i lettori di schermo e 43 nessun file taggato |
| 3. misure di inclusione in allerta ed evacuazione | Fase 2, `fase2/codifica_v07/` | ✅ **chiuso il 04/12**: censimento di 98 comuni, 92 valutabili; risultati in `fase2/RISULTATI_fase2_v07.md`, guida in `consegne/sessione_fase2_censimento.md` |
| 4. materiali e formati accessibili | `pilota/materiali_v034/` | ✅ **chiuso il 01/12**: 109 su 109, risultati in `pilota/RISULTATI_materiali_v034.md`, guida in `consegne/sessione_analisi_clone.md` |
| doppia codifica cieca | Fase 2 sì (6 comuni); materiali no | tagliata sui materiali il 27/11: si dichiara il codificatore singolo |
| confronto prima/dopo il decreto | dai dati della Fase 2 | ✅ 0,44 contro 0,33 (19 piani post, 72 pre), Mann-Whitney p = 0,074: tendenza, non effetto |

**Nota del 05/12 sulla riga 2.** Le cifre precedenti (94 / 25 / 26) non si riproducevano da
`fase2/accessibilita.csv` con nessuna definizione: mescolavano il conteggio su tutti i file con
quello sui soli PDF. Le cifre qui sopra sono quelle di `scripts/tabella_comuni.py`, cioè solo i file
PDF del piano, con `testo_estraibile` `si` oppure `parziale`: sono le stesse della sintesi esecutiva
e della tabella per comune, e sono la versione da citare. **`fase2/RISULTATI_accessibilita.md` non è
più la fonte di questo parametro:** è fermo al 19/10, su 72 comuni, e dichiara da sé che le sue cifre
non vanno citate. Verbale in `consegne/sessione_verifica_convergenza.md`.

**Sui materiali.** I 109 comuni sono stati codificati tutti già due volte: v0.3 entro il 20/11, poi
la revisione v0.3.3 chiusa il 24/11. La v0.3.4 è la terza passata. Applica le decisioni
dell'utente del 24 e del 26/11, che cambiano i conteggi: ogni link ad altri enti conta, le
ordinanze diventano materiali, gli audiovisivi di crisi si giudicano dal contenuto. Senza questa
passata metà dei comuni seguirebbe regole diverse dall'altra metà.

---

## A. Materiali: ✅ FATTO il 01/12/2026 (A4 resta facoltativo, per l'utente)

| | che cosa | costo stimato | chi |
|---|---|---|---|
| A1 | revisione v0.3.4 dei 68 comuni restanti, lotti da 5, 3 revisori Opus in parallelo, un commit per lotto | circa 4,3 M token, **circa 4 giorni** | sessione del clone |
| A2 | ricalcolo dei risultati (esiti; formati per autore; con e senza Covid, con e senza `dichiarato`; LIS separata per autore, v0.3.4.2a); aggiornare `pilota/STATO_codifica_v03.md` | script, quasi gratis | sessione del clone |
| ~~A3~~ | ~~doppia codifica cieca su circa 20 comuni~~ **tagliata il 27/11** per guadagnare tempo: l'affidabilità del paper poggia sulla doppia codifica cieca della Fase 2 (0,731). Per i materiali si dichiara il codificatore singolo, con le verifiche umane a vista e le tre passate di revisione | 0 | — |
| A4 | verifica umana della lista «Da vedere a mano» (video LIS, conferenza di Potenza, …) | tempo dell'utente | **utente** |

## B. Fase 2: ✅ censimento CHIUSO il 04/12/2026 (B1, B2, B4, B5 fatti; B3: recuperi dell'utente del 04/12 fatti, restano 6 non valutabili). Risultati: `fase2/RISULTATI_fase2_v07.md`; guida: `consegne/sessione_fase2_censimento.md`

| | che cosa | costo stimato | chi |
|---|---|---|---|
| B0 | riscrivere il brief di codifica per la v0.7 (quello della v0.6 stava nello scratchpad e portava ancora l'etichetta «v0.4») | poco | sessione condivisa |
| B1 | ricodificare alla v0.7 i 26 comuni già codificati con un corpus valido | circa 1,5 M token | sessione condivisa |
| B2 | codificare i circa 66 comuni mai codificati (censimento) | circa 5 M token: con Sonnet, come nelle tornate precedenti, 3-4 giorni; da misurare sul primo lotto | sessione condivisa |
| B3 | i 6 comuni tutti `nr` (Caltanissetta, Campobasso, Chieti, Lecco, Novara, Vibo Valentia): recuperare il piano o dichiararli non valutabili, per R11, senza farne degli zeri | manuale | sessione condivisa + utente |
| B4 | rifare `scripts/fase2_accessibilita.py` sul corpus attuale (il 19/10 i comuni con un documento leggibile erano 72) | script | sessione condivisa |
| B5 | analisi: distribuzione per requisito, confronto prima/dopo il decreto (20 piani post-decreto), intervallo di Wilson dell'affidabilità dichiarato accanto a 0,731 | script | sessione condivisa |

**Decise dall'utente il 27/11/2026, con il criterio «nessun passaggio in più, siamo in ritardo»:**
1. **`tipo_*` non si riporta nel paper.** Si codifica come prevede la v0.7, ma non si analizza:
   il valore 1 confonde «gruppo nominato senza misura» con «misura che non passa i test». Nessun
   cambio di codebook, quindi nessuna v0.8. Nei limiti del paper: non distinguiamo quali tipi di
   disabilità i piani considerano.
2. **`req_caregiver` resta nella somma**, e nel paper si dichiara la sovrapposizione parziale con
   `req_formazione_esercitazioni`.

## C. Fusione: ✅ FATTA il 01/12/2026, con l'ok dell'utente

1. ✅ Il ramo `analisi-metodologia` è fuso in `master` (commit `8b8aaf1`), senza conflitti: tocca
   solo `pilota/`, `scripts/pilota_*.py` e `.gitignore`. Spinto su GitHub (repository privato).
2. ✅ Nei record della Fase 1 sono corretti i sottotitoli di Trento (+, impressi) e di Cagliari (−,
   automatici di YouTube), come dicono le verifiche a vista dell'utente del 31/10. `coerenza.py` dà 0
   errori; il CSV è rigenerato; il verbale è in `log/arbitraggio.md`.
3. Facoltativo, non fatto: confronto Fase 1 / `pilota/` sui materiali, comune per comune, come prova
   di validità convergente per il paper.
4. Da fare: revocare le chiavi API Brave e YouTube.

## D. Scrittura: avviata il 04/12/2026

Fatto il 04/12: **`SINTESI_esecutiva_completa.md`** (con la versione Word, `.docx`) contiene la sinossi, la tabella dei
parametri, la metodologia in sintesi e la tabella per comune (`TABELLA_comuni.md`/`.csv`, con lo stato
attuale del piano e i recuperi marcati †). Guida: `consegne/sessione_sintesi_esecutiva.md`.

Resta da fare: il testo del paper.

Risultati per parametro, metodo (codebook e registri delle versioni come materiale
supplementare), limiti dichiarati: siti in JavaScript, `robots.txt`, `nr` contro zero. Da
correggere nell'abstract: «over 30%» → **29,7%**.

---

## Calendario indicativo (giorni di budget, non di calendario)

| giorni | che cosa |
|---|---|
| 27/11 – 1/12 | A1 (materiali), B0 in parallelo (non costa) |
| 2/12 | A2 (ricalcolo materiali: **primi risultati della domanda 3 disponibili**) |
| 3/12 – 8/12 | B1, B2, B3, B4 |
| 9/12 – 15/12 | B5, C, margine per gli imprevisti (finora il budget è finito a metà lotto quasi ogni giorno) |
| gennaio | D |

## Regole per le sessioni che lavorano in parallelo

- Ogni sessione scrive **solo il proprio file** in `consegne/`, con «stato al GG/MM» in testa, e lo
  aggiorna a ogni tappa. I file degli altri non si toccano.
- Nella cartella condivisa si committa **per percorso, mai `git add -A`** (commit `a77aec9`).
- A ogni lotto: un JSON scritto appena finito ogni comune, un commit con il perché. Il budget si
  esaurisce a metà giornata, e quello che non è committato si recupera a fatica.
