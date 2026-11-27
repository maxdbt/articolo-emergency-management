# Piano di lavoro per chiudere il paper

**Scritto il 27/11/2026, aggiornato lo stesso giorno con i tagli decisi dall'utente** · scadenza del paper completo: **31/01/2027** (RTSA) · budget API 30 € al
giorno, azzerato a mezzanotte (ora di Roma). Con Opus valgono circa 1 milione di token al giorno.

Decisioni dell'utente su cui poggia il piano (26/11/2026):
- **Fase 1:** vale la versione unica della cartella condivisa (`master`). Non ce ne sono altre.
- **Fase 2:** **censimento** di tutti i comuni con il piano, non un campione: l'abstract promette
  «all 109, a complete enumeration».
- **Materiali:** vale l'analisi più recente e completa, cioè quella del clone
  (`C:\Users\07500932\Articolo-analisi`, ramo `analisi-metodologia`). I campi `materiali_*` della
  Fase 1 non si riallineano: servono solo da controllo.

---

## Dove siamo, parametro per parametro

| parametro dell'abstract | dove | stato al 27/11 |
|---|---|---|
| 1. partecipazione delle persone con disabilità alla redazione | Fase 1, `raccolta/` | ✅ chiuso: 102 zeri su 109 |
| 2. accessibilità tecnica del piano come documento | Fase 2, `fase2/RISULTATI_accessibilita.md` | ⚠️ misurato il 19/10 su 72 comuni; va rifatto sul corpus attuale (vedi B4) |
| 3. misure di inclusione in allerta ed evacuazione | Fase 2, `fase2/codifica/` | ❌ **il buco principale**: strumento pronto (v0.7, accordo 0,731), 32 comuni codificati con la v0.6, di cui 6 tutti `nr`; mancano circa 66 comuni |
| 4. materiali e formati accessibili | clone, `pilota/materiali_v034/` | 🔄 revisione v0.3.4 in corso, 41 su 109 al mattino del 27/11 |
| doppia codifica cieca | Fase 2 sì (6 comuni); materiali no | ❌ manca sui materiali |
| confronto prima/dopo il decreto | dai dati della Fase 2 | ❌ dipende dalla Fase 2 |

**Sui materiali.** I 109 comuni sono stati codificati tutti già due volte: v0.3 entro il 20/11, poi
la revisione v0.3.3 chiusa il 24/11. La v0.3.4 è la terza passata. Applica le decisioni
dell'utente del 24 e del 26/11, che cambiano i conteggi: ogni link ad altri enti conta, le
ordinanze diventano materiali, gli audiovisivi di crisi si giudicano dal contenuto. Senza questa
passata metà dei comuni seguirebbe regole diverse dall'altra metà.

---

## A. Materiali (clone): finire e chiudere (circa 4 giorni di budget)

| | che cosa | costo stimato | chi |
|---|---|---|---|
| A1 | revisione v0.3.4 dei 68 comuni restanti, lotti da 5, 3 revisori Opus in parallelo, un commit per lotto | circa 4,3 M token, **circa 4 giorni** | sessione del clone |
| A2 | ricalcolo dei risultati (esiti; formati per autore; con e senza Covid, con e senza `dichiarato`; LIS separata per autore, v0.3.4.2a); aggiornare `pilota/STATO_codifica_v03.md` | script, quasi gratis | sessione del clone |
| ~~A3~~ | ~~doppia codifica cieca su circa 20 comuni~~ **tagliata il 27/11** per guadagnare tempo: l'affidabilità del paper poggia sulla doppia codifica cieca della Fase 2 (0,731). Per i materiali si dichiara il codificatore singolo, con le verifiche umane a vista e le tre passate di revisione | 0 | — |
| A4 | verifica umana della lista «Da vedere a mano» (video LIS, conferenza di Potenza, …) | tempo dell'utente | **utente** |

## B. Fase 2 (cartella condivisa): il censimento (circa 4-5 giorni di budget)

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

## C. Fusione (una sola volta, a fine A)

1. Nella cartella condivisa: `git remote add analisi /c/Users/07500932/Articolo-analisi`, poi
   `git fetch analisi` e `git merge analisi/analisi-metodologia`. Il ramo tocca solo `pilota/`,
   `scripts/pilota_*.py` e `.gitignore`, quindi non entra in conflitto con la Fase 1 e la Fase 2.
2. Nei record della Fase 1 si correggono solo i sottotitoli di Trento (impressi, validi) e di
   Cagliari (automatici di YouTube, non validi), come dicono le verifiche a vista dell'utente del
   31/10. Poi `coerenza.py` (0 errori), `consolida.py` e `statistiche.py`.
3. Confronto Fase 1 / clone sui materiali, comune per comune: è una prova di validità convergente
   per il paper, non una riconciliazione dei record.
4. Push su GitHub solo con l'ok dell'utente. Poi revocare le chiavi Brave e YouTube.

## D. Scrittura (gennaio)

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
