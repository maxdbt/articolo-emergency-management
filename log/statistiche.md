# Statistiche descrittive — Fase 1

Generato da `scripts/statistiche.py`. **Non modificare a mano.**

**Comuni codificati: 45 su 109** (41% dell'universo).

Popolazione coperta: **11.764.611 abitanti**, pari al 67% dei capoluoghi e a circa il 20% della popolazione italiana.

---

## 1. La variabile dipendente: il coinvolgimento

### Scala del coinvolgimento (0-3)

| Valore | n | % |
|---|---|---|
| 0 | 41 | 91% |
| 1 | 2 | 4% |
| 2 | 2 | 4% |

### La natura dello zero

È la misura più importante per la tenuta del dato: uno zero per assenza di tracce non è uno zero constatato.

| | n | % degli zeri |
|---|---|---|
| Zeri totali | 41 | 100% |
| di cui con una qualche evidenza | 33 | 80% |
| di cui **documentati da un atto** | 22 | 54% |
| per **assenza di tracce** | 8 | 20% |

### Forza dell'evidenza

| Valore | n | % |
|---|---|---|
| atto | 24 | 53% |
| piano_capitolo_redazione | 13 | 29% |
| nessuna | 6 | 13% |
| comunicato_comunale | 2 | 4% |

### Stato della delibera di approvazione

La lettura dell'atto è ciò che converte l'assenza osservata in assenza documentata.

| Valore | n | % |
|---|---|---|
| letta | 27 | 60% |
| non_reperibile | 16 | 36% |
| bloccata_da_waf | 2 | 4% |

---

## 2. Il piano

### Presenza del piano

| Valore | n | % |
|---|---|---|
| si | 44 | 98% |
| nr | 1 | 2% |

### Reperibilità del piano

| Valore | n | % |
|---|---|---|
| pagina_viva | 33 | 73% |
| portale_regionale | 4 | 9% |
| attestato_non_pubblicato | 3 | 7% |
| documenti_vivi_pagina_morta | 2 | 4% |
| documenti_vivi_pagina_non_reperita | 1 | 2% |
| nessuno | 1 | 2% |
| pagina_viva_link_rotti | 1 | 2% |

### Tipo di documento

| Valore | n | % |
|---|---|---|
| piano_completo | 35 | 78% |
| non_determinabile | 7 | 16% |
| piano_speditivo | 1 | 2% |
| piano_stralcio_per_rischio | 1 | 2% |
| settoriale_multiplo | 1 | 2% |

### Rispetto alle Indicazioni operative (soglia 22/03/2025)

**La variabile indipendente centrale.**

| Valore | n | % |
|---|---|---|
| pre | 33 | 73% |
| post | 9 | 20% |
| non determinato | 3 | 7% |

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
| nr | 17 | 38% |
| si | 16 | 36% |
| no | 12 | 27% |

### Livello del materiale

| Valore | n | % |
|---|---|---|
| nessuno | 17 | 38% |
| opuscolo_dedicato | 17 | 38% |
| pagina_web_divulgativa | 6 | 13% |
| modulistica_autoprotezione | 5 | 11% |

### Ambito del materiale

| Valore | n | % |
|---|---|---|
| non_applicabile | 18 | 40% |
| per_rischio | 15 | 33% |
| piano_generale | 11 | 24% |
| per_evento | 1 | 2% |

### Formati accessibili

| Formato | comuni |
|---|---|
| lis | **0** |
| caa | **0** |
| easy-to-read | **0** |
| braille | **0** |
| sottotitoli | **0** |

Su 45 comuni codificati.

---

## 4. I requisiti organizzativi delle Indicazioni 2025

### Coordinamento locale

| Valore | n | % |
|---|---|---|
| nr | 44 | 98% |
| parziale | 1 | 2% |

### Censimento delle persone

| Valore | n | % |
|---|---|---|
| nr | 42 | 93% |
| si | 3 | 7% |

### Impegno formale all'inclusione

| Valore | n | % |
|---|---|---|
| nr | 40 | 89% |
| si | 5 | 11% |

> Questi tre campi sono quasi costanti su `nr`. **Non è un dato sui comuni, è un dato sullo strumento:** una struttura di coordinamento interna o una banca dati non lasciano traccia pubblica, quindi una ricognizione desk non può vederle. Va dichiarato nei limiti.

---

## 5. Qualità della rilevazione

### Confidenza

| Valore | n | % |
|---|---|---|
| media | 29 | 64% |
| bassa | 10 | 22% |
| alta | 6 | 13% |

### Ostacoli tecnici incontrati

Un ostacolo tecnico riduce la probabilità di trovare prove *di qualunque cosa*: è la principale fonte di falsi negativi.

| Valore | n | % |
|---|---|---|
| nessuno | 22 | 49% |
| waf_403 | 6 | 13% |
| sito_in_migrazione | 5 | 11% |
| spa_javascript | 5 | 11% |
| robots_blocco | 4 | 9% |
| pdf_non_estraibile | 3 | 7% |
| http_5xx | 2 | 4% |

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

