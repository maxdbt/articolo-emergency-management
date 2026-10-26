# Quadro della codifica di Fase 2

**GENERATO** da `scripts/fase2_quadro.py`: non si modifica a mano, si modificano i JSON in `fase2/codifica/` e si rigenera.

Comuni codificati: **29**.

> ⚠️ **La somma e' non pesata e i `nr` sono esclusi, non contati come zero.** Un `nr` dice che non abbiamo guardato, non che il comune
> non ha fatto: sommarlo come zero gli attribuirebbe un deficit nostro, che e' R11. La colonna `su` dichiara su quanti campi la
> somma e' calcolata, e due somme con `su` diverso non sono confrontabili.

## Requisiti (§5.3), scala 0-3

| comune | anno | p/p | F1 | coordiname | reti_suppo | dati | censimento | informazio | piano_comu | formazione | valutazion | somma | su |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trento | 2025 | 2025 | 2 | 3 | 1 | 3 | 2 | 3 | 2 | 2 | 2 | **18** | 8 |
| Genova | 2026 | post | 2 | 2 | 1 | 3 | 2 | 2 | 3 | 2 | 2 | **17** | 8 |
| La Spezia | 2026 | post | 0 | 2 | 2 | 1 | 2 | 2 | 3 | 2 | 3 | **17** | 8 |
| Ascoli Piceno | 2025 | pre | 1 | 2 | 0 | 3 | 1 | 2 | 2 | 3 | 3 | **16** | 8 |
| Lecce | 2023 | pre | 0 | 2 | 0 | 3 | 2 | 2 | 2 | 2 | 2 | **15** | 8 |
| Pescara | 2026 | post | 0 | 3 | 2 | 1 | 1 | 2 | 3 | 2 | 1 | **15** | 8 |
| Agrigento | 2022 | pre | 0 | 2 | 1 | 3 | 1 | 1 | 2 | 1 | 2 | **13** | 8 |
| Campobasso | 2026 | post | 0 | 2 | 0 | 1 | 2 | 2 | 2 | 2 | 2 | **13** | 8 |
| Cremona | 2024 | pre | 0 | 2 | 1 | 1 | 2 | 2 | 2 | 1 | 2 | **13** | 8 |
| Fermo | 2022 | pre | 0 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 1 | **13** | 8 |
| Firenze | 2024 | pre | 0 | 2 | 0 | 1 | 2 | 2 | 2 | 1 | 3 | **13** | 8 |
| Taranto | 2023 | pre | 0 | 2 | 0 | 1 | 2 | 2 | 2 | 2 | 2 | **13** | 8 |
| Alessandria | 2022 | pre | 0 | 2 | 0 | 1 | 2 | 2 | 2 | 2 | 1 | **12** | 8 |
| Ancona | 2025 | post | 0 | 2 | 1 | 1 | 1 | 1 | 2 | 1 | 3 | **12** | 8 |
| Macerata | 2021 | pre | 0 | 2 | 0 | 2 | 1 | 2 | 2 | 2 | 1 | **12** | 8 |
| Roma | 2024 | pre | 0 | 2 | 0 | 1 | 1 | 2 | 2 | 2 | 2 | **12** | 8 |
| Avellino | 2024 | pre | 0 | 2 | 0 | 1 | 1 | 2 | 2 | 2 | 1 | **11** | 8 |
| Rieti | 2022 | pre | 0 | 2 | 0 | 1 | 2 | 2 | 2 | 1 | 1 | **11** | 8 |
| Torino | 2021 | pre | 0 | 2 | 1 | 2 | 1 | 1 | 2 | 1 | 1 | **11** | 8 |
| Enna | 2016 | pre | 0 | 2 | 0 | 1 | 1 | 2 | 2 | 1 | 1 | **10** | 8 |
| Pesaro | 2023 | pre | 0 | 2 | 0 | 1 | 1 | 1 | 2 | 1 | 2 | **10** | 8 |
| Venezia | 2026 | post | 0 | 1 | 0 | 1 | 1 | 2 | 2 | 1 | 1 | **9** | 8 |
| Caserta | 2015 | pre | 0 | 1 | 0 | 0 | 1 | 1 | 2 | 1 | 1 | **7** | 8 |
| Napoli | 2012 | pre | 0 | 1 | 0 | 1 | 0 | 1 | 2 | 1 | 1 | **7** | 8 |
| Trieste | 2024 | pre | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | **4** | 8 |
| Caltanissetta | 2022 | pre | 0 | nr | nr | nr | nr | nr | nr | nr | nr | - | 0 |
| Chieti | s.d. |  | 0 | nr | nr | nr | nr | nr | nr | nr | nr | - | 0 |
| Lecco | 2024 | pre | 0 | nr | nr | nr | nr | nr | nr | nr | nr | - | 0 |
| Vibo Valentia | 2023 | pre | 0 | nr | nr | nr | nr | nr | nr | nr | nr | - | 0 |

## Obiettivi (§5.2), scala 0-3

| comune | accessibilit | applicabilit | sistemazione | continuita_t | somma |
|---|---|---|---|---|---|
| Agrigento | 0 | 2 | 2 | 1 | **5** |
| Alessandria | 1 | 2 | 2 | 1 | **6** |
| Ancona | 1 | 2 | 1 | 1 | **5** |
| Ascoli Piceno | 3 | 2 | 2 | 1 | **8** |
| Avellino | 1 | 2 | 2 | 0 | **5** |
| Caltanissetta | nr | nr | nr | nr | - |
| Campobasso | 1 | 2 | 2 | 1 | **6** |
| Caserta | 1 | 2 | 2 | 0 | **5** |
| Chieti | nr | nr | nr | nr | - |
| Cremona | 1 | 2 | 2 | 2 | **7** |
| Enna | 1 | 2 | 2 | 0 | **5** |
| Fermo | 1 | 2 | 1 | 2 | **6** |
| Firenze | 1 | 2 | 3 | 2 | **8** |
| Genova | 1 | 2 | 2 | 1 | **6** |
| La Spezia | 3 | 2 | 2 | 2 | **9** |
| Lecce | 1 | 2 | 2 | 2 | **7** |
| Lecco | nr | nr | nr | nr | - |
| Macerata | 1 | 2 | 2 | 2 | **7** |
| Napoli | 1 | 2 | 2 | 0 | **5** |
| Pesaro | 1 | 2 | 2 | 1 | **6** |
| Pescara | 1 | 2 | 2 | 1 | **6** |
| Rieti | 1 | 2 | 2 | 0 | **5** |
| Roma | 2 | 2 | 2 | 2 | **8** |
| Taranto | 1 | 2 | 2 | 1 | **6** |
| Torino | 1 | 2 | 2 | 2 | **7** |
| Trento | 3 | 3 | 2 | 2 | **10** |
| Trieste | 0 | 1 | 2 | 0 | **3** |
| Venezia | 1 | 2 | 1 | 1 | **5** |
| Vibo Valentia | nr | nr | nr | nr | - |

## Formati accessibili (§5.4)

`pr` = prescritto · `pa` = prescritto_attuato · `as` = assente · `nr` = non rilevato

| comune | lis | sottotito | caa | easy_to_r | braille | lingua_st | pittogram | segnale_s | n. pr |
|---|---|---|---|---|---|---|---|---|---|
| Agrigento | as | as | as | as | as | as | as | as | 0 |
| Alessandria | as | as | as | as | as | pr | as | as | 1 |
| Ancona | pr | pr | pr | as | pr | pr | as | as | 5 |
| Ascoli Piceno | as | as | as | as | as | pr | pr | as | 2 |
| Avellino | as | as | as | as | as | pr | as | as | 1 |
| Caltanissetta | nr | nr | nr | nr | nr | nr | nr | nr | 0 |
| Campobasso | as | as | as | as | as | as | as | as | 0 |
| Caserta | as | as | as | as | as | as | as | as | 0 |
| Chieti | nr | nr | nr | nr | nr | nr | nr | nr | 0 |
| Cremona | as | as | as | as | as | as | as | as | 0 |
| Enna | as | as | as | as | as | as | as | as | 0 |
| Fermo | as | as | as | as | as | pr | as | as | 1 |
| Firenze | as | as | as | as | as | pr | as | as | 1 |
| Genova | as | as | as | as | as | pr | as | as | 1 |
| La Spezia | pr | pr | as | pr | as | pr | pr | pr | 6 |
| Lecce | as | as | as | as | as | pr | as | as | 1 |
| Lecco | nr | nr | nr | nr | nr | nr | nr | nr | 0 |
| Macerata | as | as | as | as | as | as | as | as | 0 |
| Napoli | as | as | as | as | as | as | as | as | 0 |
| Pesaro | as | as | as | as | as | pr | as | as | 1 |
| Pescara | as | as | as | as | as | pr | as | as | 1 |
| Rieti | as | as | as | as | as | as | as | as | 0 |
| Roma | pr | as | as | as | as | pr | as | as | 2 |
| Taranto | as | as | as | as | as | pr | as | as | 1 |
| Torino | as | as | as | as | as | pr | as | as | 1 |
| Trento | pa | as | as | as | as | pr | as | as | 2 |
| Trieste | as | as | as | as | as | as | as | as | 0 |
| Venezia | as | as | as | as | as | pr | as | as | 1 |
| Vibo Valentia | nr | nr | nr | nr | nr | nr | nr | nr | 0 |

## Tipi di disabilita (§5.4-bis), scala 0-3

| comune | motoria | uditiva | visiva | intellettiv | sanitaria | somma | nominati |
|---|---|---|---|---|---|---|---|
| Agrigento | 0 | 0 | 0 | 1 | 1 | **2** | 2 |
| Alessandria | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| Ancona | 1 | 1 | 1 | 1 | 1 | **5** | 5 |
| Ascoli Piceno | 3 | 2 | 2 | 2 | 0 | **9** | 4 |
| Avellino | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| Caltanissetta | nr | nr | nr | nr | nr | - | 0 |
| Campobasso | 1 | 0 | 1 | 0 | 0 | **2** | 2 |
| Caserta | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| Chieti | nr | nr | nr | nr | nr | - | 0 |
| Cremona | 0 | 0 | 1 | 0 | 2 | **3** | 2 |
| Enna | 0 | 0 | 1 | 0 | 0 | **1** | 1 |
| Fermo | 1 | 0 | 0 | 1 | 2 | **4** | 3 |
| Firenze | 1 | 0 | 0 | 0 | 2 | **3** | 2 |
| Genova | 0 | 0 | 0 | 1 | 0 | **1** | 1 |
| La Spezia | 2 | 3 | 3 | 2 | 2 | **12** | 5 |
| Lecce | 1 | 0 | 1 | 1 | 1 | **4** | 4 |
| Lecco | nr | nr | nr | nr | nr | - | 0 |
| Macerata | 0 | 0 | 0 | 0 | 1 | **1** | 1 |
| Napoli | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| Pesaro | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| Pescara | 1 | 1 | 1 | 1 | 1 | **5** | 5 |
| Rieti | 0 | 1 | 0 | 0 | 1 | **2** | 2 |
| Roma | 1 | 1 | 1 | 1 | 2 | **6** | 5 |
| Taranto | 1 | 0 | 1 | 1 | 1 | **4** | 4 |
| Torino | 2 | 1 | 1 | 1 | 2 | **7** | 5 |
| Trento | 3 | 2 | 1 | 0 | 2 | **8** | 4 |
| Trieste | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| Venezia | 1 | 0 | 0 | 0 | 1 | **2** | 2 |
| Vibo Valentia | nr | nr | nr | nr | nr | - | 0 |

## Qualita della codifica

| comune | pagine | copertura sonda | confidenza | template |
|---|---|---|---|---|
| Agrigento | 95 | 75% | alta | no |
| Alessandria | 331 | 44% | media | no |
| Ancona | 407 | 65% | alta | si |
| Ascoli Piceno | 103 | 73% | media-alta | None |
| Avellino | 418 | 56% | media | no |
| Caltanissetta | 24 | 54% | alta | nr |
| Campobasso | 237 | 56% | media | no |
| Caserta | 133 | 77% | media | parziale |
| Chieti | 192 | 60% | alta | nr |
| Cremona | 239 | 52% | media | no |
| Enna | 141 | 52% | media | no |
| Fermo | 268 | 50% | media-alta | parziale |
| Firenze | 257 | 72% | media-alta | no |
| Genova | 639 | 66% | alta | no |
| La Spezia | 1894 | 39% | media-alta | no |
| Lecce | 1415 | 60% | media | no |
| Lecco | 11 | 73% | alta | nr |
| Macerata | 453 | 38% | media | parziale |
| Napoli | 473 | 32% | media | no |
| Pesaro | 169 | 62% | media | parziale |
| Pescara | 510 | 52% | media-alta | no |
| Rieti | 330 | 41% | media | no |
| Roma | 2128 | 53% | media | no |
| Taranto | 918 | 61% | media-alta | no |
| Torino | 572 | 55% | media | no |
| Trento | 197 | 76% | alta | no |
| Trieste | 59 | 17% | alta | si |
| Venezia | 549 | 38% | bassa | no |
| Vibo Valentia | 3 | 67% | alta | nr |

