# Statistiche descrittive — Fase 1

Generato da `scripts/statistiche.py`. **Non modificare a mano.**

**Comuni codificati: 67 su 109** (61% dell'universo).

Popolazione coperta: **14.127.621 abitanti**, pari al 81% dei capoluoghi e a circa il 24% della popolazione italiana.

---

## 1. La variabile dipendente: il coinvolgimento

### Scala del coinvolgimento (0-3)

| Valore | n | % |
|---|---|---|
| 0 | 63 | 94% |
| 1 | 2 | 3% |
| 2 | 2 | 3% |

### La natura dello zero

È la misura più importante per la tenuta del dato: uno zero per assenza di tracce non è uno zero constatato.

| | n | % degli zeri |
|---|---|---|
| Zeri totali | 63 | 100% |
| di cui con una qualche evidenza | 47 | 75% |
| di cui **documentati da un atto** | 26 | 41% |
| per **assenza di tracce** | 16 | 25% |

### Forza dell'evidenza

| Valore | n | % |
|---|---|---|
| atto | 28 | 42% |
| piano_capitolo_redazione | 20 | 30% |
| nessuna | 16 | 24% |
| comunicato_comunale | 3 | 4% |

### Stato della delibera di approvazione

La lettura dell'atto è ciò che converte l'assenza osservata in assenza documentata.

| Valore | n | % |
|---|---|---|
| letta | 33 | 49% |
| non_reperibile | 27 | 40% |
| bloccata_da_robots | 3 | 4% |
| bloccata_da_waf | 3 | 4% |
| non_cercata | 1 | 1% |

---

## 2. Il piano

### Presenza del piano

| Valore | n | % |
|---|---|---|
| si | 62 | 93% |
| nr | 5 | 7% |

### Reperibilità del piano

| Valore | n | % |
|---|---|---|
| pagina_viva | 51 | 76% |
| nessuno | 5 | 7% |
| portale_regionale | 4 | 6% |
| attestato_non_pubblicato | 3 | 4% |
| documenti_vivi_pagina_morta | 2 | 3% |
| documenti_vivi_pagina_non_reperita | 1 | 1% |
| pagina_viva_link_rotti | 1 | 1% |

### Tipo di documento

| Valore | n | % |
|---|---|---|
| piano_completo | 52 | 78% |
| non_determinabile | 11 | 16% |
| estratto_sintesi | 1 | 1% |
| piano_speditivo | 1 | 1% |
| piano_stralcio_per_rischio | 1 | 1% |
| settoriale_multiplo | 1 | 1% |

### Rispetto alle Indicazioni operative (soglia 22/03/2025)

**La variabile indipendente centrale.**

| Valore | n | % |
|---|---|---|
| pre | 49 | 73% |
| post | 12 | 18% |
| non determinato | 6 | 9% |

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
| nr | 29 | 43% |
| si | 21 | 31% |
| no | 17 | 25% |

### Livello del materiale

| Valore | n | % |
|---|---|---|
| nessuno | 29 | 43% |
| opuscolo_dedicato | 22 | 33% |
| pagina_web_divulgativa | 11 | 16% |
| modulistica_autoprotezione | 5 | 7% |

### Ambito del materiale

| Valore | n | % |
|---|---|---|
| non_applicabile | 30 | 45% |
| per_rischio | 22 | 33% |
| piano_generale | 14 | 21% |
| per_evento | 1 | 1% |

### Formati accessibili

| Formato | comuni |
|---|---|
| lis | **0** |
| caa | **0** |
| easy-to-read | **0** |
| braille | **0** |
| sottotitoli | **0** |

Su 67 comuni codificati.

---

## 4. I requisiti organizzativi delle Indicazioni 2025

### Coordinamento locale

| Valore | n | % |
|---|---|---|
| nr | 65 | 97% |
| parziale | 2 | 3% |

### Censimento delle persone

| Valore | n | % |
|---|---|---|
| nr | 64 | 96% |
| si | 3 | 4% |

### Impegno formale all'inclusione

| Valore | n | % |
|---|---|---|
| nr | 62 | 93% |
| si | 5 | 7% |

> Questi tre campi sono quasi costanti su `nr`. **Non è un dato sui comuni, è un dato sullo strumento:** una struttura di coordinamento interna o una banca dati non lasciano traccia pubblica, quindi una ricognizione desk non può vederle. Va dichiarato nei limiti.

---

## 5. Qualità della rilevazione

### Confidenza

| Valore | n | % |
|---|---|---|
| media | 44 | 66% |
| bassa | 16 | 24% |
| alta | 7 | 10% |

### Ostacoli tecnici incontrati

Un ostacolo tecnico riduce la probabilità di trovare prove *di qualunque cosa*: è la principale fonte di falsi negativi.

| Valore | n | % |
|---|---|---|
| nessuno | 36 | 54% |
| robots_blocco | 9 | 13% |
| waf_403 | 7 | 10% |
| sito_in_migrazione | 5 | 7% |
| spa_javascript | 5 | 7% |
| http_5xx | 3 | 4% |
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

