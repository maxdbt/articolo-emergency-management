# Statistiche descrittive — Fase 1

Generato da `scripts/statistiche.py`. **Non modificare a mano.**

**Comuni codificati: 71 su 109** (65% dell'universo).

Popolazione coperta: **14.600.771 abitanti**, pari al 83% dei capoluoghi e a circa il 25% della popolazione italiana.

---

## 1. La variabile dipendente: il coinvolgimento

### Scala del coinvolgimento (0-3)

| Valore | n | % |
|---|---|---|
| 0 | 67 | 94% |
| 1 | 2 | 3% |
| 2 | 2 | 3% |

### La natura dello zero

È la misura più importante per la tenuta del dato: uno zero per assenza di tracce non è uno zero constatato.

| | n | % degli zeri |
|---|---|---|
| Zeri totali | 67 | 100% |
| di cui con una qualche evidenza | 50 | 75% |
| di cui **documentati da un atto** | 27 | 40% |
| per **assenza di tracce** | 17 | 25% |

### Forza dell'evidenza

| Valore | n | % |
|---|---|---|
| atto | 29 | 41% |
| piano_capitolo_redazione | 21 | 30% |
| nessuna | 18 | 25% |
| comunicato_comunale | 3 | 4% |

### Stato della delibera di approvazione

La lettura dell'atto è ciò che converte l'assenza osservata in assenza documentata.

| Valore | n | % |
|---|---|---|
| letta | 34 | 48% |
| non_reperibile | 30 | 42% |
| bloccata_da_robots | 3 | 4% |
| bloccata_da_waf | 3 | 4% |
| non_cercata | 1 | 1% |

---

## 2. Il piano

### Presenza del piano

| Valore | n | % |
|---|---|---|
| si | 65 | 92% |
| nr | 6 | 8% |

### Reperibilità del piano

| Valore | n | % |
|---|---|---|
| pagina_viva | 54 | 76% |
| nessuno | 6 | 8% |
| portale_regionale | 4 | 6% |
| attestato_non_pubblicato | 3 | 4% |
| documenti_vivi_pagina_morta | 2 | 3% |
| documenti_vivi_pagina_non_reperita | 1 | 1% |
| pagina_viva_link_rotti | 1 | 1% |

### Tipo di documento

| Valore | n | % |
|---|---|---|
| piano_completo | 55 | 77% |
| non_determinabile | 12 | 17% |
| estratto_sintesi | 1 | 1% |
| piano_speditivo | 1 | 1% |
| piano_stralcio_per_rischio | 1 | 1% |
| settoriale_multiplo | 1 | 1% |

### Rispetto alle Indicazioni operative (soglia 22/03/2025)

**La variabile indipendente centrale.**

| Valore | n | % |
|---|---|---|
| pre | 51 | 72% |
| post | 13 | 18% |
| non determinato | 7 | 10% |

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
| Foggia | 2026-09-29 | **0** | osservato | nr |

---

## 3. La comunicazione alla popolazione

### Materiali comunicativi

| Valore | n | % |
|---|---|---|
| nr | 32 | 45% |
| si | 22 | 31% |
| no | 17 | 24% |

### Livello del materiale

| Valore | n | % |
|---|---|---|
| nessuno | 32 | 45% |
| opuscolo_dedicato | 23 | 32% |
| pagina_web_divulgativa | 11 | 15% |
| modulistica_autoprotezione | 5 | 7% |

### Ambito del materiale

| Valore | n | % |
|---|---|---|
| non_applicabile | 33 | 46% |
| per_rischio | 22 | 31% |
| piano_generale | 15 | 21% |
| per_evento | 1 | 1% |

### Formati accessibili

| Formato | comuni |
|---|---|
| lis | **0** |
| caa | **0** |
| easy-to-read | **0** |
| braille | **0** |
| sottotitoli | **0** |

Su 71 comuni codificati.

---

## 4. I requisiti organizzativi delle Indicazioni 2025

### Coordinamento locale

| Valore | n | % |
|---|---|---|
| nr | 69 | 97% |
| parziale | 2 | 3% |

### Censimento delle persone

| Valore | n | % |
|---|---|---|
| nr | 68 | 96% |
| si | 3 | 4% |

### Impegno formale all'inclusione

| Valore | n | % |
|---|---|---|
| nr | 66 | 93% |
| si | 5 | 7% |

> Questi tre campi sono quasi costanti su `nr`. **Non è un dato sui comuni, è un dato sullo strumento:** una struttura di coordinamento interna o una banca dati non lasciano traccia pubblica, quindi una ricognizione desk non può vederle. Va dichiarato nei limiti.

---

## 5. Qualità della rilevazione

### Confidenza

| Valore | n | % |
|---|---|---|
| media | 48 | 68% |
| bassa | 16 | 23% |
| alta | 7 | 10% |

### Ostacoli tecnici incontrati

Un ostacolo tecnico riduce la probabilità di trovare prove *di qualunque cosa*: è la principale fonte di falsi negativi.

| Valore | n | % |
|---|---|---|
| nessuno | 39 | 55% |
| robots_blocco | 9 | 13% |
| waf_403 | 7 | 10% |
| sito_in_migrazione | 5 | 7% |
| spa_javascript | 5 | 7% |
| http_5xx | 4 | 6% |
| pdf_non_estraibile | 3 | 4% |
| busta_firma_digitale | 1 | 1% |
| contenuto_rimosso | 1 | 1% |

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

