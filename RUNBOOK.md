# Runbook — come completare la Fase 1

Stato al **12 ottobre 2026**: 34 comuni su 109 codificati, codebook v1.11, QA a 0 errori.
Mancano la **doppia codifica** (κ mai calcolato) e i **75 comuni** rimanenti.

> **Perché in locale.** Tre pezzi del lavoro possono girare solo sul PC: `piani/`,
> `materiali/` e `snapshot/` sono in `.gitignore` e contengono i 164 documenti e le 95
> pagine già archiviate; `scripts/ocr.ps1` usa le API OCR di Windows; e la sessione cloud
> del 10-12/10 aveva la policy di rete che negava tutto il traffico in uscita
> (`log/blocco_rete_sessione_cloud.md`). In locale non c'è nulla da configurare.

---

## Ordine di esecuzione

I due blocchi **non sono commutabili**: la doppia codifica può cambiare una regola, e una
regola che cambia impone di ri-codificare i 34 già fatti *prima* di scalare ai 75.
Scalare prima significherebbe ri-codificarne 109 invece di 34.

```
1. doppia codifica (12 comuni)  →  2. kappa  →  3. arbitraggio  →  4. ri-codifica dei 34
                                                                          ↓
                                                              5. i 75 comuni (18 lotti)
                                                                          ↓
                                                              6. consolidamento e risultati
```

---

## 1. Doppia codifica cieca — 12 comuni

**Prompt:** `log/prompt_doppia_codifica.md` (adatta il percorso della directory di lavoro).
**Assegnazioni:** la tabella in `log/campione_interim.md`, colonna **2º coder**.

Il secondo codificatore è **sempre di modello diverso** dal primo: un κ fra due istanze
dello stesso modello misurerebbe il bias condiviso invece della chiarezza del codebook.
Risultano 8 comuni a Opus e 4 a Sonnet 5.5.

| Agente | Modello | Comuni | `coder` |
|---|---|---|---|
| A | Opus | Venezia `027042`, Trieste `032006`, Pesaro `041044` | `doppia-opus-A` |
| B | Opus | Ancona `042002`, Avellino `064008`, Salerno `065116` | `doppia-opus-B` |
| C | Opus | Palermo `082053`, Catania `087015` | `doppia-opus-C` |
| D | Sonnet 5.5 | Milano `015146`, Perugia `054039` | `doppia-sonnet55-A` |
| E | Sonnet 5.5 | Catanzaro `079023`, Isernia `094023` | `doppia-sonnet55-B` |

**La cecità va garantita dal prompt**, perché la prima codifica è nel repo: l'agente non
deve leggere `raccolta/`, `censimento_fase1.csv`, `RISULTATI_fase1.md`, `reperti.md`,
`valutazione_critica.md`, `log/` né la cronologia git. Il §1 del prompt lo elenca.
**Non riportare mai i codici della prima codifica dentro il prompt.**

Output: un JSON per comune in `verifica/`, stesso schema di `raccolta/`, `coder` che
inizia per `doppia` — è il prefisso con cui `affidabilita.py` li riconosce.

A 2-3 agenti in parallelo sono due o tre ondate.

---

## 2. Il kappa

```
python -I scripts/affidabilita.py
```

Scrive `affidabilita.md` con i coefficienti e l'elenco puntuale dei disaccordi.
Calcola il κ nominale per `piano_presente`, `materiali_comunicativi`,
`coordinamento_locale`, `censimento_persone`; il κ **pesato quadratico** per la scala
ordinale `coinvolgimento_disabili`; e la versione binarizzata, che è quella usata nei
risultati. **Soglia adottata: κ ≥ 0,70.**

Se un κ resta sotto soglia, la variabile va **ri-codificata su tutto il campione** dopo
aver chiarito la regola — non riportata con la sua debolezza.

---

## 3. Arbitraggio

Ogni disaccordo lo arbitra l'orchestratore (Opus), non gli agenti di raccolta. Per
ciascuno:

1. decidere il codice corretto e **perché**, citando la regola;
2. se il disaccordo nasce da una regola ambigua — ed è il caso interessante — scrivere la
   **regola di decisione** nel **§1 di `codebook.md`**, incrementare la versione e
   aggiungere la riga al **registro §8**;
3. se nasce da un errore di applicazione, correggere il JSON e annotarlo in `note` con la
   marca di normalizzazione.

Il §8 è **materiale supplementare del paper**: è il verbale che rende il congelamento del
codebook un argomento metodologico e non una formalità. Va tenuto aggiornato.

---

## 4. Ri-codifica dei 34 — solo se una regola è cambiata

Se l'arbitraggio ha modificato una regola di codifica, applicarla ai 34 già fatti prima di
scalare. Se le modifiche sono solo additive (valori di enum mancanti, precisazioni),
dichiararlo nel §8 e procedere.

**Attenzione a un errore già commesso due volte:** le v1.5 e v1.8 hanno ri-codificato il
comune *nuovo* che aveva fatto emergere la regola, senza tornare sui casi a cui lo
stavano allineando — Milano e Pescara sono rimaste sbagliate per sei versioni. Dopo ogni
modifica di regola:

```
python -I scripts/coerenza.py     # intercetta le ri-codifiche mancate
```

---

## 5. I 75 comuni — 18 lotti

**Prompt:** `log/prompt_stadio2.md`. **Lotti:** `log/lotti_stadio2.md`, una sezione per
agente. Modello **Sonnet 5.5** (Opus solo per orchestrazione, arbitraggio e giudizio).
**Massimo 2-3 agenti in parallelo**, quindi 6-9 ondate.

Rigenerare i lotti dopo ogni ondata, così l'elenco resta allineato a ciò che manca:

```
python -I scripts/lotti.py
```

Note sui lotti:

- **Toscana, Piemonte e Liguria non sono mai state toccate** — nessun pattern di
  piattaforma già imparato, quindi i primi comuni di quelle regioni costano più tempo.
- **Piemonte:** tutte e 8 le celle vuote del registro DPC sono piemontesi. **Non**
  equivalgono ad assenza: sono una lacuna di rilevazione regionale, da trattare come dato
  mancante. È sistematica per regione e va dichiarata nel paper.
- **Como, Pavia, Enna, Prato:** gli unici 4 comuni ancora da fare per cui una fonte
  ufficiale attesta l'assenza del piano, e quindi i soli candidati legittimi a
  `piano_presente = no` ai sensi di R4. Altrove l'esito negativo è `nr`.
- **Toscana:** il KML regionale è un **controllo incrociato**, non una fonte, e non entra
  nella gerarchia di `piano_anno_fonte`.
- **Puglia:** l'elenco regionale è incompleto (mancano 4 capoluoghi su 8). **Mai** usarlo
  come prova di assenza.

Vincoli operativi che non si violano: `robots.txt` si verifica **prima** di interrogare un
host; i CAPTCHA non si risolvono; i blocchi WAF non si aggirano, si registrano in
`ostacoli_tecnici` e si cerca l'atto altrove; ~1 richiesta/secondo per dominio con header
`From: max.dbt@gmail.com`; timeout espliciti, due tentativi poi si passa oltre; `HEAD`
invece del download completo. Nessun elenco nominativo di persone con disabilità viene
conservato.

---

## 6. Consolidamento

```
python -I scripts/coerenza.py      # 0 errori obbligatorio
python -I scripts/consolida.py     # rigenera censimento_fase1.csv
python -I scripts/statistiche.py   # rigenera log/statistiche.md
python -I scripts/scarica.py       # Stadio 4: documenti (solo in locale)
python -I scripts/snapshot.py      # archiviazione locale delle pagine citate (R7)
python -I scripts/audit_robots.py  # conformita robots.txt dei file scaricati
```

`censimento_fase1.csv` è **generato**: non si modifica a mano. La fonte di verità sono i
JSON in `raccolta/`.

Poi aggiornare a mano `RISULTATI_fase1.md` e `reperti.md`, che sono documenti analitici e
non generati.

---

## Questioni aperte, da decidere con l'utente

| | |
|---|---|
| **Accesso civico** | per i comuni `attestato_non_pubblicato` (Milano, Pescara, Salerno, Agrigento) è l'unica via al contenuto del piano, e in Fase 2 trasformerebbe un'esclusione in un dato. Un silenzio ha un termine di legge ed è a sua volta un dato |
| **Ratifica del Consiglio di Palermo** | da verificare |
| **Caserta** | adozione vs approvazione (R6-bis) |
| **Isernia** | anno del piano irrisolto: la migrazione del sito ha reso irreperibili sia l'atto sia l'anno. È l'unico dei 3 zeri senza evidenza la cui ragione non è documentata |
| **Pescara** | conferma dell'atto: è la verifica a più alto valore del censimento, perché sposterebbe un comune nel gruppo post-decreto |
| **OCR** | le delibere in scansione incontrate dai lotti cloud non sono state passate all'OCR: `scripts/ocr_delibere.py` misura l'estraibilità e passa all'OCR quelle sotto soglia |
