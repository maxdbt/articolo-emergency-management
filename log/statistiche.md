# Statistiche descrittive — Fase 1

Generato da `scripts/statistiche.py`. **Non modificare a mano.**

**Comuni codificati: 47 su 109** (43% dell'universo).

Popolazione coperta: **11.880.631 abitanti**, pari al 68% dei capoluoghi e a circa il 20% della popolazione italiana.

---

## 1. La variabile dipendente: il coinvolgimento

### Scala del coinvolgimento (0-3)

| Valore | n | % |
|---|---|---|
| 0 | 43 | 91% |
| 1 | 2 | 4% |
| 2 | 2 | 4% |

### La natura dello zero

È la misura più importante per la tenuta del dato: uno zero per assenza di tracce non è uno zero constatato.

| | n | % degli zeri |
|---|---|---|
| Zeri totali | 43 | 100% |
| di cui con una qualche evidenza | 33 | 77% |
| di cui **documentati da un atto** | 22 | 51% |
| per **assenza di tracce** | 10 | 23% |

### Forza dell'evidenza

| Valore | n | % |
|---|---|---|
| atto | 24 | 51% |
| piano_capitolo_redazione | 13 | 28% |
| nessuna | 8 | 17% |
| comunicato_comunale | 2 | 4% |

### Stato della delibera di approvazione

La lettura dell'atto è ciò che converte l'assenza osservata in assenza documentata.

| Valore | n | % |
|---|---|---|
| letta | 27 | 57% |
| non_reperibile | 17 | 36% |
| bloccata_da_waf | 3 | 6% |

---

## 2. Il piano

### Presenza del piano

| Valore | n | % |
|---|---|---|
| si | 45 | 96% |
| nr | 2 | 4% |

### Reperibilità del piano

| Valore | n | % |
|---|---|---|
| pagina_viva | 34 | 72% |
| portale_regionale | 4 | 9% |
| attestato_non_pubblicato | 3 | 6% |
| documenti_vivi_pagina_morta | 2 | 4% |
| nessuno | 2 | 4% |
| documenti_vivi_pagina_non_reperita | 1 | 2% |
| pagina_viva_link_rotti | 1 | 2% |

### Tipo di documento

| Valore | n | % |
|---|---|---|
| piano_completo | 36 | 77% |
| non_determinabile | 8 | 17% |
| piano_speditivo | 1 | 2% |
| piano_stralcio_per_rischio | 1 | 2% |
| settoriale_multiplo | 1 | 2% |

### Rispetto alle Indicazioni operative (soglia 22/03/2025)

**La variabile indipendente centrale.**

| Valore | n | % |
|---|---|---|
| pre | 34 | 72% |
| post | 9 | 19% |
| non determinato | 4 | 9% |

### I piani post-decreto, uno per uno

Il sottoinsieme più informativo: questi comuni avevano le Indicazioni operative a disposizione.

| Comune | Approvazione | Coinvolgimento | Natura dello zero | Materiali |
|---|---|---|---|---|
| Ancona | 2025-07-10 | **0** | parziale (piano_capitolo_redazione) | si |
| Novara | 2025-07-24 | **0** | osservato | nr |
| Belluno | 2025-11-28 | **0** | parziale (piano_capitolo_redazione) | si |
| Venezia | 2026-03-26 | **0** | parziale (piano_capitolo_redazione) | no |
| Udine | 2026-05-25 | **0** | documentato (atto) | no |
| La Spezia | 2026-06-15 | **0** | parziale (piano_capitolo_redazione) | nr |
| Vicenza | 2026-07-02 | **0** | documentato (atto) | no |
| Pescara | 2026-09-01 | **0** | documentato (atto) | no |
| Genova | 2026-09-29 | **2** | parziale (comunicato_comunale) | si |

---

## 3. La comunicazione alla popolazione

### Materiali comunicativi

| Valore | n | % |
|---|---|---|
| nr | 19 | 40% |
| si | 16 | 34% |
| no | 12 | 26% |

### Livello del materiale

| Valore | n | % |
|---|---|---|
| nessuno | 19 | 40% |
| opuscolo_dedicato | 17 | 36% |
| pagina_web_divulgativa | 6 | 13% |
| modulistica_autoprotezione | 5 | 11% |

### Ambito del materiale

| Valore | n | % |
|---|---|---|
| non_applicabile | 20 | 43% |
| per_rischio | 15 | 32% |
| piano_generale | 11 | 23% |
| per_evento | 1 | 2% |

### Formati accessibili

| Formato | comuni |
|---|---|
| lis | **0** |
| caa | **0** |
| easy-to-read | **0** |
| braille | **0** |
| sottotitoli | **0** |

Su 47 comuni codificati.

---

## 4. I requisiti organizzativi delle Indicazioni 2025

### Coordinamento locale

| Valore | n | % |
|---|---|---|
| nr | 46 | 98% |
| parziale | 1 | 2% |

### Censimento delle persone

| Valore | n | % |
|---|---|---|
| nr | 44 | 94% |
| si | 3 | 6% |

### Impegno formale all'inclusione

| Valore | n | % |
|---|---|---|
| nr | 42 | 89% |
| si | 5 | 11% |

> Questi tre campi sono quasi costanti su `nr`. **Non è un dato sui comuni, è un dato sullo strumento:** una struttura di coordinamento interna o una banca dati non lasciano traccia pubblica, quindi una ricognizione desk non può vederle. Va dichiarato nei limiti.

---

## 5. Qualità della rilevazione

### Confidenza

| Valore | n | % |
|---|---|---|
| media | 29 | 62% |
| bassa | 12 | 26% |
| alta | 6 | 13% |

### Ostacoli tecnici incontrati

Un ostacolo tecnico riduce la probabilità di trovare prove *di qualunque cosa*: è la principale fonte di falsi negativi.

| Valore | n | % |
|---|---|---|
| nessuno | 22 | 47% |
| waf_403 | 7 | 15% |
| sito_in_migrazione | 5 | 11% |
| spa_javascript | 5 | 11% |
| robots_blocco | 4 | 9% |
| pdf_non_estraibile | 3 | 6% |
| http_5xx | 2 | 4% |
| contenuto_rimosso | 1 | 2% |

---

## 6. Varianza disponibile per l'analisi

Una variabile costante non può essere né dipendente né predittore.

| Variabile | valori distinti | utilizzabile |
|---|---|---|
| `coinvolgimento_disabili` | 3 | sì |
| `piano_presente` | 2 | sì |
| `piano_reperimento` | 7 | sì |
| `materiali_comunicativi` | 3 | sì |
| `materiali_livello` | 4 | sì |
| `impegno_inclusivo` | 2 | sì |
| `coordinamento_locale` | 2 | sì |
| `censimento_persone` | 2 | sì |

| `piano_pre_post_2025` (derivata) | 3 | sì |

