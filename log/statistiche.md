# Statistiche descrittive — Fase 1

Generato da `scripts/statistiche.py`. **Non modificare a mano.**

**Comuni codificati: 34 su 109** (31% dell'universo).

Popolazione coperta: **9.111.636 abitanti**, pari al 52% dei capoluoghi e a circa il 15% della popolazione italiana.

---

## 1. La variabile dipendente: il coinvolgimento

### Scala del coinvolgimento (0-3)

| Valore | n | % |
|---|---|---|
| 0 | 32 | 94% |
| 1 | 2 | 6% |

### La natura dello zero

È la misura più importante per la tenuta del dato: uno zero per assenza di tracce non è uno zero constatato.

| | n | % degli zeri |
|---|---|---|
| Zeri totali | 32 | 100% |
| di cui con una qualche evidenza | 26 | 81% |
| di cui **documentati da un atto** | 19 | 59% |
| per **assenza di tracce** | 6 | 19% |

### Forza dell'evidenza

| Valore | n | % |
|---|---|---|
| atto | 20 | 59% |
| piano_capitolo_redazione | 10 | 29% |
| nessuna | 4 | 12% |

### Stato della delibera di approvazione

La lettura dell'atto è ciò che converte l'assenza osservata in assenza documentata.

| Valore | n | % |
|---|---|---|
| letta | 20 | 59% |
| non_reperibile | 12 | 35% |
| bloccata_da_waf | 2 | 6% |

---

## 2. Il piano

### Presenza del piano

| Valore | n | % |
|---|---|---|
| si | 34 | 100% |

### Reperibilità del piano

| Valore | n | % |
|---|---|---|
| pagina_viva | 25 | 74% |
| portale_regionale | 4 | 12% |
| attestato_non_pubblicato | 2 | 6% |
| documenti_vivi_pagina_morta | 2 | 6% |
| pagina_viva_link_rotti | 1 | 3% |

### Tipo di documento

| Valore | n | % |
|---|---|---|
| piano_completo | 26 | 76% |
| non_determinabile | 5 | 15% |
| piano_speditivo | 1 | 3% |
| piano_stralcio_per_rischio | 1 | 3% |
| settoriale_multiplo | 1 | 3% |

### Rispetto alle Indicazioni operative (soglia 22/03/2025)

**La variabile indipendente centrale.**

| Valore | n | % |
|---|---|---|
| pre | 26 | 76% |
| post | 6 | 18% |
| non determinato | 2 | 6% |

### I piani post-decreto, uno per uno

Il sottoinsieme più informativo: questi comuni avevano le Indicazioni operative a disposizione.

| Comune | Approvazione | Coinvolgimento | Natura dello zero | Materiali |
|---|---|---|---|---|
| Ancona | 2025-07-10 | **0** | parziale (piano_capitolo_redazione) | si |
| Belluno | 2025-11-28 | **0** | parziale (piano_capitolo_redazione) | si |
| Venezia | 2026-03-26 | **0** | parziale (piano_capitolo_redazione) | si |
| Udine | 2026-05-25 | **0** | documentato (atto) | no |
| Vicenza | 2026-07-02 | **0** | documentato (atto) | no |
| Pescara | 2026-09-01 | **0** | documentato (atto) | no |

---

## 3. La comunicazione alla popolazione

### Materiali comunicativi

| Valore | n | % |
|---|---|---|
| nr | 14 | 41% |
| si | 13 | 38% |
| no | 7 | 21% |

### Livello del materiale

| Valore | n | % |
|---|---|---|
| nessuno | 13 | 38% |
| opuscolo_dedicato | 13 | 38% |
| modulistica_autoprotezione | 5 | 15% |
| pagina_web_divulgativa | 3 | 9% |

### Ambito del materiale

| Valore | n | % |
|---|---|---|
| non_applicabile | 14 | 41% |
| per_rischio | 10 | 29% |
| piano_generale | 9 | 26% |
| per_evento | 1 | 3% |

### Formati accessibili

| Formato | comuni |
|---|---|
| lis | **0** |
| caa | **0** |
| easy-to-read | **0** |
| braille | **0** |
| sottotitoli | **0** |

Su 34 comuni codificati.

### Formato tecnico dei documenti scaricati

Rilevato sui 187 file in `piani/` e `materiali/`. Una scansione è inaccessibile a uno screen reader.

| Valore | n | % |
|---|---|---|
| pdf_testo | 147 | 79% |
| non_pdf | 22 | 12% |
| pdf_scansione | 16 | 9% |
| pdf_incerto | 2 | 1% |

**Materiali divulgativi che sono scansioni** — pensati per i cittadini e illeggibili da una macchina:

- Belluno — `Belluno_2025_NormeComportamentaliPianoProtezioneCivil.pdf`
- Roma — `Roma_2024_ScaricaLOpuscoloOpuscoloPianoProtezioneC.pdf`
- Roma — `Roma_2024_DownloadTheBrochureBrochureTheCivilProte.pdf`
- Palermo — `Palermo_2016_RischioIdraulicoAlluvioneOpuscoloIllustr.pdf`
- Fermo — `Fermo_2022_ManualeNormeComportamentali.pdf`

---

## 4. I requisiti organizzativi delle Indicazioni 2025

### Coordinamento locale

| Valore | n | % |
|---|---|---|
| nr | 33 | 97% |
| parziale | 1 | 3% |

### Censimento delle persone

| Valore | n | % |
|---|---|---|
| nr | 31 | 91% |
| si | 3 | 9% |

### Impegno formale all'inclusione

| Valore | n | % |
|---|---|---|
| nr | 30 | 88% |
| si | 4 | 12% |

> Questi tre campi sono quasi costanti su `nr`. **Non è un dato sui comuni, è un dato sullo strumento:** una struttura di coordinamento interna o una banca dati non lasciano traccia pubblica, quindi una ricognizione desk non può vederle. Va dichiarato nei limiti.

---

## 5. Qualità della rilevazione

### Confidenza

| Valore | n | % |
|---|---|---|
| media | 23 | 68% |
| bassa | 6 | 18% |
| alta | 5 | 15% |

### Ostacoli tecnici incontrati

Un ostacolo tecnico riduce la probabilità di trovare prove *di qualunque cosa*: è la principale fonte di falsi negativi.

| Valore | n | % |
|---|---|---|
| nessuno | 16 | 47% |
| sito_in_migrazione | 5 | 15% |
| spa_javascript | 5 | 15% |
| waf_403 | 4 | 12% |
| http_5xx | 2 | 6% |
| pdf_non_estraibile | 2 | 6% |
| robots_blocco | 2 | 6% |
| robots_blocco_host_atti | 1 | 3% |
| wayback_429 | 1 | 3% |

---

## 6. Varianza disponibile per l'analisi

Una variabile costante non può essere né dipendente né predittore.

| Variabile | valori distinti | utilizzabile |
|---|---|---|
| `coinvolgimento_disabili` | 2 | sì |
| `piano_presente` | 1 | **NO** |
| `piano_reperimento` | 5 | sì |
| `materiali_comunicativi` | 3 | sì |
| `materiali_livello` | 4 | sì |
| `impegno_inclusivo` | 2 | sì |
| `coordinamento_locale` | 2 | sì |
| `censimento_persone` | 2 | sì |

| `piano_pre_post_2025` (derivata) | 3 | sì |

