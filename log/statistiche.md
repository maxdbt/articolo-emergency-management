# Statistiche descrittive — Fase 1

Generato da `scripts/statistiche.py`. **Non modificare a mano.**

**Comuni codificati: 89 su 109** (82% dell'universo).

Popolazione coperta: **16.234.942 abitanti**, pari al 93% dei capoluoghi e a circa il 28% della popolazione italiana.

---

## 1. La variabile dipendente: il coinvolgimento

### Scala del coinvolgimento (0-3)

| Valore | n | % |
|---|---|---|
| 0 | 85 | 96% |
| 1 | 2 | 2% |
| 2 | 2 | 2% |

### La natura dello zero

È la misura più importante per la tenuta del dato: uno zero per assenza di tracce non è uno zero constatato.

| | n | % degli zeri |
|---|---|---|
| Zeri totali | 85 | 100% |
| di cui con una qualche evidenza | 67 | 79% |
| di cui **documentati da un atto** | 37 | 44% |
| per **assenza di tracce** | 18 | 21% |

### Forza dell'evidenza

| Valore | n | % |
|---|---|---|
| atto | 39 | 44% |
| nessuna | 23 | 26% |
| piano_capitolo_redazione | 23 | 26% |
| comunicato_comunale | 4 | 4% |

### Stato della delibera di approvazione

La lettura dell'atto è ciò che converte l'assenza osservata in assenza documentata.

| Valore | n | % |
|---|---|---|
| letta | 46 | 52% |
| non_reperibile | 33 | 37% |
| bloccata_da_robots | 3 | 3% |
| bloccata_da_waf | 3 | 3% |
| attestata_non_raggiungibile | 2 | 2% |
| non_cercata | 2 | 2% |

---

## 2. Il piano

### Presenza del piano

| Valore | n | % |
|---|---|---|
| si | 82 | 92% |
| nr | 7 | 8% |

### Reperibilità del piano

| Valore | n | % |
|---|---|---|
| pagina_viva | 68 | 76% |
| nessuno | 7 | 8% |
| attestato_non_pubblicato | 6 | 7% |
| portale_regionale | 4 | 4% |
| documenti_vivi_pagina_morta | 2 | 2% |
| documenti_vivi_pagina_non_reperita | 1 | 1% |
| pagina_viva_link_rotti | 1 | 1% |

### Tipo di documento

| Valore | n | % |
|---|---|---|
| piano_completo | 68 | 76% |
| non_determinabile | 17 | 19% |
| estratto_sintesi | 1 | 1% |
| piano_speditivo | 1 | 1% |
| piano_stralcio_per_rischio | 1 | 1% |
| settoriale_multiplo | 1 | 1% |

### Rispetto alle Indicazioni operative (soglia 22/03/2025)

**La variabile indipendente centrale.**

| Valore | n | % |
|---|---|---|
| pre | 65 | 73% |
| post | 17 | 19% |
| non determinato | 7 | 8% |

### I piani post-decreto, uno per uno

Il sottoinsieme più informativo: questi comuni avevano le Indicazioni operative a disposizione.

| Comune | Approvazione | Coinvolgimento | Natura dello zero | Materiali |
|---|---|---|---|---|
| Rimini | 2025-04-15 | **0** | parziale (comunicato_comunale) | no |
| Cuneo | 2025-06-23 | **0** | osservato | nr |
| Ancona | 2025-07-10 | **0** | parziale (piano_capitolo_redazione) | si |
| Bergamo | 2025-07-14 | **0** | parziale (piano_capitolo_redazione) | nr |
| Novara | 2025-07-24 | **0** | osservato | nr |
| Forlì | 2025-07-30 | **0** | documentato (atto) | si |
| Belluno | 2025-11-28 | **0** | parziale (piano_capitolo_redazione) | si |
| Venezia | 2026-03-26 | **0** | parziale (piano_capitolo_redazione) | no |
| Cagliari | 2026-04-15 | **0** | documentato (atto) | nr |
| Lucca | 2026-05-19 | **0** | documentato (atto) | no |
| Udine | 2026-05-25 | **0** | documentato (atto) | no |
| Frosinone | 2026-05-27 | **0** | parziale (piano_capitolo_redazione) | nr |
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
| nr | 41 | 46% |
| si | 26 | 29% |
| no | 22 | 25% |

### Livello del materiale

| Valore | n | % |
|---|---|---|
| nessuno | 41 | 46% |
| opuscolo_dedicato | 28 | 31% |
| pagina_web_divulgativa | 15 | 17% |
| modulistica_autoprotezione | 5 | 6% |

### Ambito del materiale

| Valore | n | % |
|---|---|---|
| non_applicabile | 42 | 47% |
| per_rischio | 25 | 28% |
| piano_generale | 21 | 24% |
| per_evento | 1 | 1% |

### Formati accessibili

| Formato | comuni |
|---|---|
| lis | **0** |
| caa | **0** |
| easy-to-read | **0** |
| braille | **0** |
| sottotitoli | **0** |

Su 89 comuni codificati.

---

## 4. I requisiti organizzativi delle Indicazioni 2025

### Coordinamento locale

| Valore | n | % |
|---|---|---|
| nr | 87 | 98% |
| parziale | 2 | 2% |

### Censimento delle persone

| Valore | n | % |
|---|---|---|
| nr | 86 | 97% |
| si | 3 | 3% |

### Impegno formale all'inclusione

| Valore | n | % |
|---|---|---|
| nr | 84 | 94% |
| si | 5 | 6% |

> Questi tre campi sono quasi costanti su `nr`. **Non è un dato sui comuni, è un dato sullo strumento:** una struttura di coordinamento interna o una banca dati non lasciano traccia pubblica, quindi una ricognizione desk non può vederle. Va dichiarato nei limiti.

---

## 5. Qualità della rilevazione

### Confidenza

| Valore | n | % |
|---|---|---|
| media | 60 | 67% |
| bassa | 19 | 21% |
| alta | 10 | 11% |

### Ostacoli tecnici incontrati

Un ostacolo tecnico riduce la probabilità di trovare prove *di qualunque cosa*: è la principale fonte di falsi negativi.

| Valore | n | % |
|---|---|---|
| nessuno | 52 | 58% |
| robots_blocco | 12 | 13% |
| waf_403 | 8 | 9% |
| sito_in_migrazione | 6 | 7% |
| spa_javascript | 5 | 6% |
| http_5xx | 4 | 4% |
| pdf_non_estraibile | 3 | 3% |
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

