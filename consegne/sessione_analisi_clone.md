# Consegna della sessione di analisi: i materiali comunicativi (domanda 3)

**Stato al 01/12/2026: chiusa.** La revisione è completa (109 su 109) e i risultati sono calcolati.
Il lavoro è **fuso in `master`** (commit `8b8aaf1`). Il clone `C:\Users\07500932\Articolo-analisi`
resta su disco, ma non serve più: tutto è qui.
**Periodo:** 30/10 – 01/12/2026 · **Ruolo:** domanda 3, materiali comunicativi e formati
accessibili.

*Questa consegna sostituisce la versione dell'11/11, ferma a «20 comuni su 109 codificati».*
*«Verificato» vuol dire aperto o contato da chi scrive; «verifica umana» vuol dire guardato a vista
dall'utente, con la data.*

---

## 1. In breve, per chi arriva adesso

- **La domanda.** I comuni capoluogo propongono ai cittadini materiali di protezione civile
  (opuscoli, pagine «cosa fare», video, ordinanze)? E li propongono in **formati accessibili** (LIS,
  sottotitoli, easy-to-read, CAA, braille o audio, audiodescrizione)?
- **I risultati:** `pilota/RISULTATI_materiali_v034.md`. È **generato**: non si modifica a mano, si
  rigenera con `python -I scripts/pilota_risultati_v034.py`.
- **I dati:** `pilota/materiali_v034/<Comune>.json`, un file per comune. È la fonte di verità
  della domanda 3.
- **Le regole:** `pilota/BRIEF_v0.3.md` (il brief di codifica, con le sezioni di modifica fino alla
  v0.3.4.2) e `pilota/REGISTRO_brief.md` (il registro delle versioni, con motivazioni e casi
  d'origine: è il materiale supplementare per il paper).
- **Rapporto con la Fase 1.** I campi `materiali_*` dei record in `raccolta/` sono una misura più
  vecchia e più povera della stessa cosa. **Per il paper vale `pilota/`** (decisione dell'utente del
  26-27/11). I campi della Fase 1 non si riallineano: servono da controllo indipendente.

## 2. I numeri principali (01/12/2026)

| | |
|---|---|
| esiti | **E1 104** · E2 2 (Isernia, Treviso) · E3 1 (Campobasso) · E4 2 (Novara, Potenza) |
| comuni con materiali **propri** sopra soglia | 102 su 109 |
| comuni con almeno un'ordinanza ai cittadini | 67 |
| comuni con un materiale proprio che nomina la disabilità | 24 |
| comuni con un materiale rivolto alle persone con disabilità | 11 |
| LIS propria e **vista** | 8 comuni; **4 senza Covid**: Cagliari, Lecco, Trento, Viterbo |
| sottotitoli impressi propri | 2 (Lecco, Trento) |
| easy-to-read, CAA, braille o audio propri | **0** |
| LIS solo da altri enti messi a disposizione (soprattutto IT-alert) | 12 comuni |

**Lettura:** quasi tutti i capoluoghi comunicano, ma solo 4 su 109 producono materiali in un formato
accessibile fuori dal Covid, e nessuno per le disabilità intellettive o visive.

Gli esiti sono:
- **E1:** almeno un materiale sopra soglia;
- **E2:** solo materiali sotto soglia;
- **E3:** assenza documentata;
- **E4:** non verificabile per limiti nostri, come siti in JavaScript o `robots.txt`.

E4 **non è un giudizio sul comune** (regola R11 del `CLAUDE.md`).

## 3. Come è stato fatto

1. **Raccolta per script** (`scripts/pilota_raccogli.py`, con `pilota_preleva.py`,
   `pilota_cerca.py` e `pilota_youtube.py`). Per ogni comune:
   - sitemap e pagine del sito, rispettando `robots.txt`;
   - 12 query fisse su Brave Search API;
   - ricerca e canale ufficiale su YouTube Data API.

   Tutto è salvato:
   - `pilota/dossier/<Comune>.md|json`: il dossier che legge il codificatore;
   - `pilota/ricerca/`: le risposte dei motori;
   - `pilota/youtube/`: le risposte di YouTube;
   - `pilota/archivio/<Comune>/_index.csv`: l'indice delle copie. Le copie stesse non si versionano.
2. **Codifica dai dossier** con agenti Opus, ciechi rispetto alla Fase 1 (`BRIEF_v0.3.md`). Prima
   passata v0.3, completata entro il 20/11.
3. **Due revisioni** dopo le decisioni dell'utente sui dubbi dei codificatori:
   - **v0.3.3** (21-24/11, `materiali_v033/`);
   - **v0.3.4** (24/11-01/12, `materiali_v034/`).

   Ogni revisione riapre solo ciò che le regole nuove toccano (`BRIEF_revisione_v034.md`).
4. **Controllo di schema** su ogni file: `python -I scripts/pilota_valida_v034.py`, 0 difetti
   obbligatorio.
5. **Verifiche a vista dell'utente**:
   - i file `VERIFICA_UMANA*.md`;
   - `pilota/verifiche_umane_v034.json`, che le traduce in correzioni puntuali. Lo script dei
     risultati le applica **in memoria**: i JSON dei revisori restano intatti e il file dei
     risultati elenca che cosa cambiano. Quando una verifica umana e la codifica divergono, prevale la
     verifica umana.

Le cartelle `materiali/`, `materiali_v02/`, `materiali_v03/` e `materiali_v033/` sono le passate
precedenti: si conservano come storia, non vanno usate per i risultati.

## 4. Le regole che pesano di più sui numeri

Il dettaglio è nel registro. Per il paper vanno dichiarate almeno queste:
- **v0.3.4-3 · ogni link conta.** Un link del comune a un sito di un altro ente (Dipartimento,
  Regione, IT-alert) conta come materiale proposto, con `autore: altro_ente`. La misura del comune
  che *informa* diventa quindi larga. La misura discriminante è quella del comune che *produce*.
- **v0.3.4.2a · i formati di altri enti valgono.** Basta che il comune li metta a disposizione.
  Per questo la LIS si conta **separata per autore**, altrimenti un solo link a IT-alert rende un
  comune «con la LIS».
- **v0.3.4-5 · `dichiarato` ≠ visto.** Un formato annunciato dall'autore ma non visto vale
  `dichiarato`. I formati si danno con e senza i dichiarati.
- **v0.3.4-1/-2 · crisi e Covid decisi per contenuto.** Un videomessaggio conta solo se dà
  informazioni utili ad agire. Le cifre si danno con e senza Covid.
- **v0.3.4-7 e v0.3.4.2b · le ordinanze sono materiali**, comprese quelle antincendio stagionali.

## 5. Limiti da dichiarare

- **Codificatore singolo** sui materiali. La doppia codifica cieca è stata tagliata dall'utente il
  27/11 per i tempi; l'affidabilità del paper poggia su quella della Fase 2 (0,731). Compensano tre
  passate di revisione e le verifiche a vista.
- **Siti in JavaScript e `robots.txt`.** Per Gorizia, Treviso, Roma, Pavia, Novara e Campobasso il
  sito non si legge del tutto. Alessandria, Asti e Prato escludono il sito con `robots.txt`.
- **`raggiungibilita: verificata`** è stata usata anche per link non aperti, perché lo schema non ha
  un valore «non provato». Il campo non prova che un link funzioni.
- **Il cell broadcast di IT-alert** è registrato come `sms`, il valore più vicino dello schema.
- **YouTube `contentDetails.caption`** vede solo le tracce di sottotitoli caricate, non quelle
  impresse nel video. Per questo i sottotitoli si accertano a vista.
- Nei file di **Parma e Pisa** i conteggi scritti in `motivazione_esito` sono sbagliati di uno. I
  risultati contano dagli artefatti, quindi non ne risentono.

## 6. Che cosa resta aperto (facoltativo)

- **Verifica a vista, parte 2** (`pilota/VERIFICA_UMANA_v03_parte2.md`): mai compilata. Due casi
  possono cambiare un esito:
  - Potenza, E4: se la conferenza stampa esiste, passa a E1;
  - Vercelli, E1 su un solo video Covid.
- **Novara**: verifica in attesa di un chiarimento dell'utente.
- **Tecnologie assistive**: c'è solo una sonda su 8 piani più Roma (`pilota/tecnologie/`). È fuori
  dall'abstract per decisione dell'utente del 19/10 (vedi `abstract_RTSA.md`).
- **Le chiavi API** Brave e YouTube vanno revocate: la raccolta è finita. Non sono scritte in nessun
  file.

## 7. Come rigenerare e verificare

```
python -I scripts/pilota_valida_v034.py      # schema dei 109 file: 0 difetti
python -I scripts/pilota_risultati_v034.py   # rigenera pilota/RISULTATI_materiali_v034.md
```

Per cambiare un dato si modifica il JSON del comune in `pilota/materiali_v034/`, oppure si aggiunge
una riga motivata in `pilota/verifiche_umane_v034.json`, e poi si rigenera. Se cambia una regola, si
aggiunge una riga a `pilota/REGISTRO_brief.md`. Vale la regola 5 del `CLAUDE.md`.
