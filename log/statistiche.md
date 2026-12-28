# Statistiche descrittive — Fase 1

Generato da `scripts/statistiche.py`. **Non modificare a mano.**

**Comuni codificati: 109 su 109** (100% dell'universo).

Popolazione coperta: **17.507.731 abitanti**, pari al 100% dei capoluoghi e al **29.7%** della popolazione italiana (ISTAT POSAS, 1.1.2025: 58.943.464 residenti).

---

## 1. La variabile dipendente: il coinvolgimento

### Scala del coinvolgimento (0-3)

| Valore | n | % |
|---|---|---|
| 0 | 102 | 94% |
| 2 | 4 | 4% |
| 1 | 3 | 3% |

### La natura dello zero

È la misura più importante per la tenuta del dato: uno zero per assenza di tracce non è uno zero constatato.

| | n | % degli zeri |
|---|---|---|
| Zeri totali | 102 | 100% |
| di cui con una qualche evidenza | 77 | 75% |
| di cui **documentati da un atto** | 42 | 41% |
| per **assenza di tracce** | 25 | 25% |

### Forza dell'evidenza

| Valore | n | % |
|---|---|---|
| atto | 44 | 40% |
| nessuna | 33 | 30% |
| piano_capitolo_redazione | 25 | 23% |
| comunicato_comunale | 5 | 5% |
| stampa | 2 | 2% |

### Stato della delibera di approvazione

La lettura dell'atto è ciò che converte l'assenza osservata in assenza documentata.

| Valore | n | % |
|---|---|---|
| letta | 53 | 49% |
| non_reperibile | 45 | 41% |
| bloccata_da_robots | 6 | 6% |
| attestata_non_raggiungibile | 2 | 2% |
| non_cercata | 2 | 2% |
| bloccata_da_waf | 1 | 1% |

---

## 2. Il piano

### Presenza del piano

| Valore | n | % |
|---|---|---|
| si | 100 | 92% |
| nr | 9 | 8% |

### Reperibilità del piano

| Valore | n | % |
|---|---|---|
| pagina_viva | 81 | 74% |
| nessuno | 9 | 8% |
| attestato_non_pubblicato | 7 | 6% |
| portale_regionale | 4 | 4% |
| documenti_vivi_pagina_morta | 2 | 2% |
| documenti_vivi_pagina_non_reperita | 2 | 2% |
| non_verificato | 2 | 2% |
| pagina_viva_link_rotti | 2 | 2% |

### Tipo di documento

| Valore | n | % |
|---|---|---|
| piano_completo | 79 | 72% |
| non_determinabile | 24 | 22% |
| estratto_sintesi | 3 | 3% |
| piano_speditivo | 1 | 1% |
| piano_stralcio_per_rischio | 1 | 1% |
| settoriale_multiplo | 1 | 1% |

### Rispetto alle Indicazioni operative (soglia 22/03/2025)

**La variabile indipendente centrale.**

| Valore | n | % |
|---|---|---|
| pre | 78 | 72% |
| post | 20 | 18% |
| non determinato | 10 | 9% |
| 2025 indeterminato | 1 | 1% |

### I piani post-decreto, uno per uno

Il sottoinsieme più informativo: questi comuni avevano le Indicazioni operative a disposizione.

| Comune | Approvazione | Coinvolgimento | Natura dello zero | Materiali |
|---|---|---|---|---|
| Rimini | 2025-04-15 | **0** | parziale (comunicato_comunale) | no |
| Cuneo | 2025-06-23 | **0** | osservato | nr |
| Rieti | 2025-07-07 | **0** | parziale (comunicato_comunale) | nr |
| Ancona | 2025-07-10 | **0** | parziale (piano_capitolo_redazione) | si |
| Bergamo | 2025-07-14 | **0** | parziale (piano_capitolo_redazione) | nr |
| Novara | 2025-07-24 | **0** | documentato (atto) | nr |
| Forlì | 2025-07-30 | **0** | documentato (atto) | si |
| Belluno | 2025-11-28 | **0** | parziale (piano_capitolo_redazione) | si |
| Campobasso | 2026-01-26 | **0** | osservato | nr |
| Venezia | 2026-03-26 | **0** | parziale (piano_capitolo_redazione) | no |
| Imperia | 2026-04-13 | **0** | osservato | nr |
| Cagliari | 2026-04-15 | **0** | documentato (atto) | si |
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
| nr | 51 | 47% |
| si | 32 | 29% |
| no | 26 | 24% |

### Livello del materiale

| Valore | n | % |
|---|---|---|
| nessuno | 51 | 47% |
| opuscolo_dedicato | 35 | 32% |
| pagina_web_divulgativa | 18 | 17% |
| pieghevole_template_sovracomunale | 4 | 4% |
| modulistica_autoprotezione | 1 | 1% |

### Ambito del materiale

| Valore | n | % |
|---|---|---|
| non_applicabile | 52 | 48% |
| per_rischio | 30 | 28% |
| piano_generale | 25 | 23% |
| per_evento | 2 | 2% |

### Formati accessibili

| Formato | comuni |
|---|---|
| lis | **2** |
| caa | **0** |
| easy-to-read | **0** |
| braille | **0** |
| sottotitoli | **1** |

Su 109 comuni codificati.

### Formato tecnico dei documenti acquisiti

Rilevato sui 1037 documenti conservati in `piani/` e `materiali/`. Una scansione è inaccessibile a uno screen reader. Per 836 di essi il formato viene dalla misura di `fase2_accessibilita.py`, che apre il documento; per i restanti dall'euristica del manifest, che legge i primi 3 MB e sui file grandi sbaglia (difetto 31).

| Valore | n | % |
|---|---|---|
| pdf_testo | 701 | 68% |
| pdf_scansione | 85 | 8% |
| documento | 75 | 7% |
| pagina_html | 59 | 6% |
| p7m_firmato | 52 | 5% |
| pdf_incerto | 32 | 3% |
| archivio | 25 | 2% |
| immagine | 7 | 1% |
| ooxml | 1 | 0% |

> **19 URL non hanno prodotto un documento** e sono in quarantena: gusci di SPA, viewer di servizi terzi, formati non testuali. **Non sono un dato sui comuni** — sono il perimetro di ciò che il nostro scarico non ha potuto acquisire, e la colonna `esito` del manifest dice per ciascuno il perché (R11).

**Materiali divulgativi che sono scansioni** — pensati per i cittadini e illeggibili da una macchina:

- Belluno — `Belluno_2025_NormeComportamentaliPianoProtezioneCivil.pdf`
- Ravenna — `Ravenna_2022_ManualeProtCivRischioAllagamentoDeiSotto.pdf`
- Ravenna — `Ravenna_2022_ManualeProtCivRischioBlackoutElettrico.pdf`
- Ravenna — `Ravenna_2022_ManualeProtCivRischioEventiMeteoriciInte.pdf`
- Ravenna — `Ravenna_2022_ManualeProtCivRischioIdropotabile.pdf`
- Ravenna — `Ravenna_2022_ManualeProtCivRischioIncendiBoschivi.pdf`
- Ravenna — `Ravenna_2022_ManualeProtCivRischioIndustriale.pdf`
- Ravenna — `Ravenna_2022_ManualeProtCivRischioMaremoto.pdf`
- Ravenna — `Ravenna_2022_ManualeProtCivRischioMeteomarino.pdf`
- Ravenna — `Ravenna_2022_ManualeProtCivRischioOndateDiCalore.pdf`
- Ravenna — `Ravenna_2022_ManualeProtCivRischioSismico.pdf`
- Ravenna — `Ravenna_2022_ManualeProtCivRischioTrasportoMerciPeric.pdf`
- Terni — `Terni_2024_AreeDiAttesaPerLaPopolazioneVolantino15x.pdf`
- Matera — `Matera_2017_EmergenzaNeveBrochure2AlcuniConsigliInCa.pdf`
- Palermo — `Palermo_2016_RischioIdraulicoAlluvioneOpuscoloIllustr.pdf`
- Fermo — `Fermo_2022_ManualeNormeComportamentali.pdf`

---

## 4. I requisiti organizzativi delle Indicazioni 2025

### Coordinamento locale

| Valore | n | % |
|---|---|---|
| nr | 107 | 98% |
| parziale | 2 | 2% |

### Censimento delle persone

| Valore | n | % |
|---|---|---|
| nr | 105 | 96% |
| si | 4 | 4% |

### Impegno formale all'inclusione

| Valore | n | % |
|---|---|---|
| nr | 104 | 95% |
| si | 5 | 5% |

> Questi tre campi sono quasi costanti su `nr`. **Non è un dato sui comuni, è un dato sullo strumento:** una struttura di coordinamento interna o una banca dati non lasciano traccia pubblica, quindi una ricognizione desk non può vederle. Va dichiarato nei limiti.

---

## 5. Qualità della rilevazione

### Confidenza

| Valore | n | % |
|---|---|---|
| media | 72 | 66% |
| bassa | 23 | 21% |
| alta | 14 | 13% |

### Ostacoli tecnici incontrati

Un ostacolo tecnico riduce la probabilità di trovare prove *di qualunque cosa*: è la principale fonte di falsi negativi.

| Valore | n | % |
|---|---|---|
| nessuno | 62 | 57% |
| robots_blocco | 20 | 18% |
| spa_javascript | 8 | 7% |
| waf_403 | 7 | 6% |
| sito_in_migrazione | 6 | 6% |
| http_5xx | 4 | 4% |
| pdf_non_estraibile | 2 | 2% |
| spa_javascript_risolto | 2 | 2% |
| busta_firma_digitale | 1 | 1% |
| contenuto_rimosso | 1 | 1% |
| richiede_autenticazione | 1 | 1% |
| tls_invalido | 1 | 1% |

---

## 6. Varianza disponibile per l'analisi

Una variabile costante non può essere né dipendente né predittore.

| Variabile | valori distinti | utilizzabile |
|---|---|---|
| `coinvolgimento_disabili` | 3 | sì |
| `piano_presente` | 2 | sì |
| `piano_reperimento` | 8 | sì |
| `materiali_comunicativi` | 3 | sì |
| `materiali_livello` | 5 | sì |
| `impegno_inclusivo` | 2 | sì |
| `coordinamento_locale` | 2 | sì |
| `censimento_persone` | 2 | sì |

| `piano_pre_post_2025` (derivata) | 4 | sì |

