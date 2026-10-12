# Statistiche descrittive — Fase 1

Generato da `scripts/statistiche.py`. **Non modificare a mano.**

**Comuni codificati: 57 su 109** (52% dell'universo).

Popolazione coperta: **12.821.132 abitanti**, pari al 73% dei capoluoghi e a circa il 22% della popolazione italiana.

---

## 1. La variabile dipendente: il coinvolgimento

### Scala del coinvolgimento (0-3)

| Valore | n | % |
|---|---|---|
| 0 | 53 | 93% |
| 1 | 2 | 4% |
| 2 | 2 | 4% |

### La natura dello zero

È la misura più importante per la tenuta del dato: uno zero per assenza di tracce non è uno zero constatato.

| | n | % degli zeri |
|---|---|---|
| Zeri totali | 53 | 100% |
| di cui con una qualche evidenza | 40 | 75% |
| di cui **documentati da un atto** | 25 | 47% |
| per **assenza di tracce** | 13 | 25% |

### Forza dell'evidenza

| Valore | n | % |
|---|---|---|
| atto | 27 | 47% |
| piano_capitolo_redazione | 16 | 28% |
| nessuna | 12 | 21% |
| comunicato_comunale | 2 | 4% |

### Stato della delibera di approvazione

La lettura dell'atto è ciò che converte l'assenza osservata in assenza documentata.

| Valore | n | % |
|---|---|---|
| letta | 30 | 53% |
| non_reperibile | 22 | 39% |
| bloccata_da_waf | 3 | 5% |
| bloccata_da_robots | 1 | 2% |
| non_cercata | 1 | 2% |

---

## 2. Il piano

### Presenza del piano

| Valore | n | % |
|---|---|---|
| si | 53 | 93% |
| nr | 4 | 7% |

### Reperibilità del piano

| Valore | n | % |
|---|---|---|
| pagina_viva | 42 | 74% |
| nessuno | 4 | 7% |
| portale_regionale | 4 | 7% |
| attestato_non_pubblicato | 3 | 5% |
| documenti_vivi_pagina_morta | 2 | 4% |
| documenti_vivi_pagina_non_reperita | 1 | 2% |
| pagina_viva_link_rotti | 1 | 2% |

### Tipo di documento

| Valore | n | % |
|---|---|---|
| piano_completo | 44 | 77% |
| non_determinabile | 10 | 18% |
| piano_speditivo | 1 | 2% |
| piano_stralcio_per_rischio | 1 | 2% |
| settoriale_multiplo | 1 | 2% |

### Rispetto alle Indicazioni operative (soglia 22/03/2025)

**La variabile indipendente centrale.**

| Valore | n | % |
|---|---|---|
| pre | 40 | 70% |
| post | 12 | 21% |
| non determinato | 5 | 9% |

### I piani post-decreto, uno per uno

Il sottoinsieme più informativo: questi comuni avevano le Indicazioni operative a disposizione.

| Comune | Approvazione | Coinvolgimento | Natura dello zero | Materiali |
|---|---|---|---|---|
| Cuneo | 2025-06-23 | **0** | osservato | nr |
| Ancona | 2025-07-10 | **0** | parziale (piano_capitolo_redazione) | si |
| Bergamo | 2025-07-14 | **0** | parziale (piano_capitolo_redazione) | nr |
| Novara | 2025-07-24 | **0** | osservato | nr |
| Belluno | 2025-11-28 | **0** | parziale (piano_capitolo_redazione) | si |
| Venezia | 2026-03-26 | **0** | parziale (piano_capitolo_redazione) | no |
| Lucca | 2026-05-19 | **0** | documentato (atto) | no |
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
| nr | 25 | 44% |
| si | 17 | 30% |
| no | 15 | 26% |

### Livello del materiale

| Valore | n | % |
|---|---|---|
| nessuno | 25 | 44% |
| opuscolo_dedicato | 18 | 32% |
| pagina_web_divulgativa | 9 | 16% |
| modulistica_autoprotezione | 5 | 9% |

### Ambito del materiale

| Valore | n | % |
|---|---|---|
| non_applicabile | 26 | 46% |
| per_rischio | 17 | 30% |
| piano_generale | 13 | 23% |
| per_evento | 1 | 2% |

### Formati accessibili

| Formato | comuni |
|---|---|
| lis | **0** |
| caa | **0** |
| easy-to-read | **0** |
| braille | **0** |
| sottotitoli | **0** |

Su 57 comuni codificati.

---

## 4. I requisiti organizzativi delle Indicazioni 2025

### Coordinamento locale

| Valore | n | % |
|---|---|---|
| nr | 56 | 98% |
| parziale | 1 | 2% |

### Censimento delle persone

| Valore | n | % |
|---|---|---|
| nr | 54 | 95% |
| si | 3 | 5% |

### Impegno formale all'inclusione

| Valore | n | % |
|---|---|---|
| nr | 52 | 91% |
| si | 5 | 9% |

> Questi tre campi sono quasi costanti su `nr`. **Non è un dato sui comuni, è un dato sullo strumento:** una struttura di coordinamento interna o una banca dati non lasciano traccia pubblica, quindi una ricognizione desk non può vederle. Va dichiarato nei limiti.

---

## 5. Qualità della rilevazione

### Confidenza

| Valore | n | % |
|---|---|---|
| media | 35 | 61% |
| bassa | 15 | 26% |
| alta | 7 | 12% |

### Ostacoli tecnici incontrati

Un ostacolo tecnico riduce la probabilità di trovare prove *di qualunque cosa*: è la principale fonte di falsi negativi.

| Valore | n | % |
|---|---|---|
| nessuno | 29 | 51% |
| waf_403 | 7 | 12% |
| robots_blocco | 6 | 11% |
| sito_in_migrazione | 5 | 9% |
| spa_javascript | 5 | 9% |
| http_5xx | 3 | 5% |
| pdf_non_estraibile | 3 | 5% |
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

