# Consegna della sessione di integrazione

**Cartella:** `C:\Users\07500932\Articolo Inclusive Emergency Plans\articolo-emergency-management`
**Ramo:** `master`, spinto su GitHub · **periodo:** fino al 31/10/2026, consegna scritta il 09/11/2026
**Ruolo:** Fase 1 (i 109 record), recupero manuale, integrazione dei dati, coordinamento delle altre sessioni.

*Le affermazioni portano la fonte. «Verificato» vuol dire che ho aperto io il documento o eseguito io il conteggio; «riferito» vuol dire che me l'ha detto qualcun altro.*

---

## 1. Che cosa ho fatto

### Fase 1
- **Codebook alla v1.28.** Regola nuova: *il tutorial su come usare un servizio di emergenza è un materiale*. Caso d'origine: Cagliari (commit `5bd4459`).
- **Integrato il recupero manuale dell'utente**: 23 file su 40 proposti. Ho escluso i 17 PDF di Milano, che sono il piano della **Città metropolitana** (`6cae2bb`). `integra_manuale.py` ha ora la lista `ALTRI_ENTI`.
- **Tolti due documenti di altri enti entrati come piani comunali** e spostati in `piani/_superati/`: il Piano Provinciale di Chieti (DGR 763/2019) e il documento speditivo della Prefettura di Campobasso.
- **Anni dei piani verificati sui documenti** (`b32c4df`, `3a23a7a`):
  - **Imperia**: il piano è del 2026, non del 2018 (D.C.C. 21 del 13/04/2026), quindi passa a post-decreto;
  - **Viterbo**: 2023 con riserva; il 2020 che compare nell'URL è escluso perché il piano contiene dati al 01/01/2022;
  - **Novara**: 2025 confermato dalla delibera di approvazione, la D.C.C. 43 del 24/07/2025, che ho letto;
  - **Campobasso**: il documento in nostro possesso è un piano dell'era L. 225/1992 (zero citazioni del D.Lgs 1/2018), quindi è superato; il piano vigente del 2026 non lo abbiamo;
  - **Enna**: il documento è la versione «Anno 2025» **adottata** ma non approvata, e non contiene la formula «specifiche necessità».
- **Cifre di Fase 1 oggi** (verificate con `statistiche.py`):
  - piani presenti **100 su 109**; piani post-decreto **20**;
  - zeri di coinvolgimento documentati da un atto **42 su 102**; delibere lette **53**;
  - materiali: 32 `si`, 26 `no`, 51 `nr`.
- **Trento**: gli 8 video in LIS sono stati verificati a mano dall'**utente**, che li ha trovati in LIS e relativi all'emergenza. Il record resta com'era (`5a4c51f`).

### Controlli nuovi in `coerenza.py`
- `chiavi_ignote` (errore): un campo con un nome inesistente passava il cancello senza segnalazioni. È nato da un mio errore: `piano_data` al posto di `piano_data_approvazione`.
- `acquisiti_senza_enumerati` (avviso): file presenti nel manifest con `piano_n_file = 0`.

### Fase 2
- **Messi al sicuro i 17 record v0.6** che la sessione del §6 non aveva committato (`ebbfc14`).
- **Codificati i 15 restanti** con tre lotti Sonnet, usando il brief di quella sessione: **32 record alla v0.6** (`a498181`).
- **Screening** (`scripts/fase2_screening.py`) e **collaudo** contro i 32 record (`fase2_screening_collaudo.py`). Esito più sotto.
- **`scripts/decreto_lessico.py`**: confronta il lessico del decreto con tutte le nostre liste di termini (`f73a4b5`).

### Altro
- Analisi dell'abstract del coautore, in `abstract_RTSA.md`.

---

## 2. Che cosa ho capito

### Le quattro domande dell'utente

| domanda | stato | risposta oggi |
|---|---|---|
| 1. i piani sono inclusivi? | strumento validato, dati da rifare | scala **v0.7**, cancello superato il 10/11 (sotto, §3 punto 1). I 32 record esistenti sono però alla v0.6: su di essi 36% a 0, 56% a 1, 8% a 2, **nessun 3**, somme da 0 a 10, mediana 6 |
| 2. coinvolgimento nella redazione? | ✅ chiusa | **102 zeri su 109**, nessun codice 3; 42 zeri documentati da un atto; in 44 atti letti nessuno motiva l'esclusione |
| 3. comunicazione accessibile? | provvisoria | la LIS c'è in **2 comuni**, Trento e Cagliari, ed è di natura opposta: Trento traduce il *piano*, Cagliari l'*accesso all'allerta SMS*. È un limite inferiore: la raccolta del clone è ancora in corso |
| 4. caregiver formati o attrezzati? | misurata da poco | `req_caregiver`: 0 in 17 comuni, 1 in 8, `nr` in 7, **mai 2** |

### Dal decreto (verificato sul PDF in `bibliografia/fonti/`)
- ⚠️ **«caregiver» compare 6 volte, in quattro disposizioni** (§2.1.3, la tassonomia dei bisogni, §2.5, §4). Quindi `req_caregiver` **non è una variabile estranea al decreto**, e tenerlo fuori dalla somma sottostima ogni comune.
- ⚠️ **«fragilità sociale» riferita alle persone è nel decreto**: è la clausola di apertura. Conta la locuzione, non la radice `fragil*` presa da sola. Questo risolve il dubbio che due codificatori avevano segnalato come primo punto.
- Delle 58 espressioni del decreto, solo `partecipa` e `coinvolgiment` non sono cercate da nessuna nostra lista, e riguardano la Fase 1. Per il contenuto, **la copertura è completa**.

### Sullo screening (verificato)
- ⚠️ **6 falsi zero su 207 celle**, tutti in tre requisiti: `req_reti_supporto`, `req_dati`, `req_censimento_risorse`. In quei requisiti il piano nomina l'*oggetto* (RSA, elenchi, mezzi) e non la persona. Quindi **lo screening non può produrre zeri**: serve solo a ordinare il lavoro, e toglie circa il 21% della lettura.
- Il censimento dei 66 comuni restanti costerebbe circa 5 milioni di token, un campione di 25 circa 1.

### Lezioni di metodo, scritte nel registro dei difetti
- **Il nome di un file non è una fonte**: `integra_manuale.py` lo costruisce dal record.
- **La norma citata data un piano meglio del frontespizio**: un piano scritto dopo il 2018 cita il D.Lgs 1/2018.
- **Il testo da modello è trans-regionale**: la catena della Funzione 2 è identica a Napoli, Macerata, Avellino e La Spezia, cioè in quattro regioni diverse. La regola F2 non lo prevede. Riferito dal lotto B.
- **Due sessioni nella stessa cartella si sovrascrivono** (voce 55). **Una verifica non va attribuita a chi non l'ha fatta** (voce 54).

---

## 3. Problemi aperti

1. ✅ **Il cancello della Fase 2 è superato, ma con due riserve, e i 32 record vanno rifatti.**
   *Aggiornato il 10/11/2026: quando ho scritto questo resoconto la doppia codifica cieca non era mai stata fatta, ed era il problema numero uno. La sessione del §6 l'ha eseguita.* Codebook alla **v0.7**, commit `5d76b5f`, log in `log/fase2_affidabilita_v07.md`:
   - accordo esatto sul confine 1/2 **0,731** contro la soglia dichiarata di 0,60, dove la v0.3 era a 0,306;
   - la variabile che stava a **0,000**, `req_formazione_esercitazioni`, è a **0,833**;
   - ✅ **`req_caregiver` è stato rimesso nella somma** (commit `8943ccf`), sul reperto del decreto riportato qui al §2.
   - ⚠️ **Prima riserva: la tornata è su 6 comuni** (Ascoli Piceno, Avellino, Caserta, Fermo, Pescara, Trento), scelti come sottocampione per risparmiare token. L'intervallo di Wilson dichiarato è **[0,615–0,823]**: il limite inferiore sfiora la soglia. Un revisore guarderà questo numero, e va dichiarato nel paper con l'ampiezza dell'intervallo, non col solo 0,731.
   - ⚠️ **Seconda riserva: l'asimmetria sistematica non è scomparsa, si è spostata.** Era sul gradino 1/2, ora è sul confine **0/1**, 9 casi contro 3. E `req_reti_supporto` ha accordo esatto **0,333** su 6 comuni.
   - ⚠️ **Conseguenza operativa: i 32 record in `fase2/codifica/` sono alla v0.6 e lo strumento è alla v0.7.** Un corpus misto mescola due strumenti, e la regola 5 del `CLAUDE.md` impone la ricodifica dei comuni toccati. **I numeri della prima domanda non sono ancora leggibili.**
2. **Venezia (Fase 2)** poggia su un OCR che non sta nel dossier: la lettura onesta è `nr` su quasi tutto.
3. **Imperia**: la D.C.C. 21/2026 l'abbiamo ma non l'abbiamo letta.
4. **Novara**: fra gli allegati c'è un «3.A Piano di Comunicazione», forse il primo documento dedicato del corpus.
5. **La rilevazione non cercava i tutorial**: Cagliari è emerso solo perché l'ha trovato l'utente.
6. **I §1 e §2 del codebook di Fase 2** portano le cifre della v0.2.
7. **Il `RUNBOOK.md`** è fermo al 30/10.
8. **I 66 comuni non ancora codificati**: manca la decisione dell'utente fra campione e censimento.

---

## 4. Disaccordi con le altre sessioni, e cose da verificare

- **Sessione del §6**:
  - ha dichiarato `req_caregiver` estraneo al decreto e l'ha tolto dalla somma: per il decreto è sbagliato (§2 qui sopra);
  - il suo `BRIEF_ricodifica_v06.md` dice ancora «versione 0.4».
- **Sessione di analisi**: dalle sue verifiche risultano i **sottotitoli impressi a Trento** e **automatici a Cagliari**. I miei record dicono il contrario: Cagliari ha `sottotitoli`, Trento no. Se i sottotitoli di Cagliari sono quelli automatici di YouTube, non li ha prodotti il comune. **Non ho ancora corretto i record.**
- **Un'informazione sbagliata è circolata il 31/10**: «i video di Trento sono storici e divulgativi». Mi è arrivata attraverso l'utente e poi l'utente stesso l'ha smentita aprendo i video. Non è accertato quale sessione l'abbia prodotta.

## 5. Errori miei, già corretti e messi a verbale
- Tre nomi di campo inventati in un solo giorno (`piano_data`, `piano_rango`, `copertura_sovracomunale`).
- Una verifica attribuita alla sessione sbagliata: ho confuso la sessione del §6 con quella di analisi.
- `git add -A` in una cartella condivisa.
- Una segnalazione su Trento inoltrata come fatto accertato quando non lo era.

## 6. Decisioni che servono dall'utente
1. Campione o censimento sui 66 comuni.
2. Correggere subito i sottotitoli di Trento e Cagliari, oppure aspettare la fine della raccolta del clone.
3. Se chiedere con un accesso civico il piano 2026 di Campobasso.
4. Se spingere su GitHub il ramo del clone, che oggi esiste solo su disco.
