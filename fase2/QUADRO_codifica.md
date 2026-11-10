# Quadro della codifica di Fase 2

**GENERATO** da `scripts/fase2_quadro.py`: non si modifica a mano, si modificano i JSON in `fase2/codifica/` e si rigenera.

Comuni codificati: **32**.

> ⚠️ **La somma e' non pesata e i `nr` sono esclusi, non contati come zero.** Un `nr` dice che non abbiamo guardato, non che il comune
> non ha fatto: sommarlo come zero gli attribuirebbe un deficit nostro, che e' R11. La colonna `su` dichiara su quanti campi la
> somma e' calcolata, e due somme con `su` diverso non sono confrontabili.

## Requisiti (§5.3), scala 0-3

| comune | anno | p/p | F1 | coordiname | reti_suppo | dati | censimento | informazio | piano_comu | formazione | valutazion | caregiver | somma | su |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ancona | None |  | None | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | **10** | 9 |
| La Spezia | None |  | None | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | **10** | 9 |
| Roma | None |  | None | 2 | 2 | 2 | 1 | 0 | 1 | 1 | 1 | 0 | **10** | 9 |
| Ascoli Piceno | None |  | None | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | **9** | 9 |
| Viterbo | None |  | None | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 0 | 1 | **9** | 9 |
| Pescara | None |  | None | 1 | 2 | 1 | 1 | 0 | 2 | 0 | 1 | 0 | **8** | 9 |
| Trento | None |  | None | 1 | 1 | 2 | 1 | 1 | 1 | 0 | 0 | 1 | **8** | 9 |
| Avellino | None |  | None | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | **7** | 9 |
| Caserta | None |  | None | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | **7** | 9 |
| Firenze | None |  | None | 2 | 1 | 1 | 1 | 0 | 0 | 0 | 2 | 0 | **7** | 9 |
| Genova | None |  | None | 1 | 1 | 1 | 1 | 0 | 2 | 0 | 1 | 0 | **7** | 9 |
| Taranto | None |  | None | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | **7** | 9 |
| Torino | None |  | None | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | nr | **7** | 8 |
| Fermo | None |  | None | 1 | 1 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | **6** | 9 |
| Lecce | None |  | None | 1 | 0 | 1 | 1 | 0 | 2 | 0 | 0 | 1 | **6** | 9 |
| Cremona | None |  | None | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | **5** | 9 |
| Rieti | None |  | None | 2 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | **5** | 9 |
| Enna | None |  | None | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | **4** | 9 |
| Imperia | None |  | None | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | **4** | 9 |
| Macerata | None |  | None | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | **4** | 9 |
| Napoli | None |  | None | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **4** | 9 |
| Agrigento | None |  | None | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | **3** | 9 |
| Alessandria | None |  | None | 1 | 0 | 1 | nr | 0 | 0 | 1 | 0 | 0 | **3** | 8 |
| Pesaro | None |  | None | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **3** | 9 |
| Venezia | None |  | None | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | **3** | 9 |
| Caltanissetta | None |  | None | nr | nr | nr | nr | nr | nr | nr | nr | nr | - | 0 |
| Campobasso | None |  | None | nr | nr | nr | nr | nr | nr | nr | nr | nr | - | 0 |
| Chieti | None |  | None | nr | nr | nr | nr | nr | nr | nr | nr | nr | - | 0 |
| Lecco | None |  | None | nr | nr | nr | nr | nr | nr | nr | nr | nr | - | 0 |
| Novara | None |  | None | nr | nr | nr | nr | nr | nr | nr | nr | nr | - | 0 |
| Trieste | None |  | None | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 9 |
| Vibo Valentia | None |  | None | nr | nr | nr | nr | nr | nr | nr | nr | nr | - | 0 |

## Obiettivi (§5.2), scala 0-3

| comune | accessibilit | applicabilit | sistemazione | continuita_t | somma |
|---|---|---|---|---|---|
| Agrigento | 0 | 1 | 1 | 1 | **3** |
| Alessandria | 0 | 1 | 0 | 0 | **1** |
| Ancona | 1 | 2 | 1 | 1 | **5** |
| Ascoli Piceno | 1 | 2 | 1 | 1 | **5** |
| Avellino | 1 | 2 | 1 | 1 | **5** |
| Caltanissetta | nr | nr | nr | nr | - |
| Campobasso | nr | nr | nr | nr | - |
| Caserta | 0 | 2 | 1 | 1 | **4** |
| Chieti | nr | nr | nr | nr | - |
| Cremona | 1 | 1 | 0 | 2 | **4** |
| Enna | 0 | 1 | 1 | 0 | **2** |
| Fermo | 1 | 1 | 1 | 1 | **4** |
| Firenze | 0 | 2 | 2 | 2 | **6** |
| Genova | 1 | 1 | 1 | 0 | **3** |
| Imperia | 0 | 2 | 1 | 2 | **5** |
| La Spezia | 1 | 2 | 1 | 1 | **5** |
| Lecce | 1 | 2 | 1 | 2 | **6** |
| Lecco | nr | nr | nr | nr | - |
| Macerata | 0 | 2 | 1 | 1 | **4** |
| Napoli | 0 | 2 | 1 | 0 | **3** |
| Novara | nr | nr | nr | nr | - |
| Pesaro | 0 | 2 | 2 | 1 | **5** |
| Pescara | 1 | 2 | 2 | 2 | **7** |
| Rieti | 0 | 2 | 2 | 1 | **5** |
| Roma | 1 | 2 | 2 | 1 | **6** |
| Taranto | 1 | 2 | 1 | 2 | **6** |
| Torino | 1 | 2 | 2 | 1 | **6** |
| Trento | 1 | 2 | 1 | 1 | **5** |
| Trieste | 0 | 1 | 0 | 0 | **1** |
| Venezia | 0 | 1 | 1 | 0 | **2** |
| Vibo Valentia | nr | nr | nr | nr | - |
| Viterbo | 1 | 2 | 2 | 1 | **6** |

## Formati accessibili (§5.4)

`pr` = prescritto · `pa` = prescritto_attuato · `as` = assente · `nr` = non rilevato

| comune | lis | sottotito | caa | easy_to_r | braille | lingua_st | pittogram | segnale_s | n. pr |
|---|---|---|---|---|---|---|---|---|---|
| Agrigento | as | as | as | as | as | as | as | as | 0 |
| Alessandria | as | as | as | as | as | as | as | as | 0 |
| Ancona | pr | pr | pr | pr | pr | pr | as | as | 6 |
| Ascoli Piceno | as | as | as | as | as | as | nr | as | 0 |
| Avellino | as | as | as | as | as | as | as | as | 0 |
| Caltanissetta | nr | nr | nr | nr | nr | nr | nr | nr | 0 |
| Campobasso | nr | nr | nr | nr | nr | nr | nr | nr | 0 |
| Caserta | as | as | as | as | as | as | as | as | 0 |
| Chieti | nr | nr | nr | nr | nr | nr | nr | nr | 0 |
| Cremona | as | as | as | as | as | as | as | as | 0 |
| Enna | as | as | as | as | as | as | as | as | 0 |
| Fermo | as | as | as | as | as | as | as | as | 0 |
| Firenze | as | as | as | as | as | pa | as | as | 1 |
| Genova | as | as | as | as | as | as | as | as | 0 |
| Imperia | as | as | as | as | as | as | as | as | 0 |
| La Spezia | pr | pr | as | pr | as | pr | pr | pr | 6 |
| Lecce | as | as | as | as | as | pf | as | as | 0 |
| Lecco | nr | nr | nr | nr | nr | nr | nr | nr | 0 |
| Macerata | as | as | as | as | as | as | as | as | 0 |
| Napoli | as | as | as | as | as | as | as | as | 0 |
| Novara | nr | nr | nr | nr | nr | nr | nr | nr | 0 |
| Pesaro | as | as | as | as | as | as | as | as | 0 |
| Pescara | as | as | as | as | as | as | as | as | 0 |
| Rieti | as | as | as | as | as | as | as | as | 0 |
| Roma | pr | as | as | as | as | pa | as | as | 2 |
| Taranto | as | as | as | as | as | pf | as | as | 0 |
| Torino | as | as | as | as | as | as | as | as | 0 |
| Trento | pa | as | as | as | as | pr | as | as | 2 |
| Trieste | as | as | as | as | as | as | as | as | 0 |
| Venezia | as | as | as | as | as | as | as | as | 0 |
| Vibo Valentia | nr | nr | nr | nr | nr | nr | nr | nr | 0 |
| Viterbo | as | as | as | as | as | as | as | as | 0 |

## Tipi di disabilita (§5.4-bis), scala 0-3

| comune | motoria | uditiva | visiva | intellettiv | sanitaria | somma | nominati |
|---|---|---|---|---|---|---|---|
| Agrigento | 0 | 0 | 0 | 1 | 1 | **2** | 2 |
| Alessandria | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| Ancona | 1 | 1 | 1 | 1 | 1 | **5** | 5 |
| Ascoli Piceno | 1 | 1 | 1 | 1 | 1 | **5** | 5 |
| Avellino | 0 | 0 | 0 | 0 | 1 | **1** | 1 |
| Caltanissetta | nr | nr | nr | nr | nr | - | 0 |
| Campobasso | nr | nr | nr | nr | nr | - | 0 |
| Caserta | 1 | 0 | 0 | 0 | 1 | **2** | 2 |
| Chieti | nr | nr | nr | nr | nr | - | 0 |
| Cremona | 0 | 0 | 0 | 0 | 2 | **2** | 1 |
| Enna | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| Fermo | 1 | 0 | 0 | 1 | 1 | **3** | 3 |
| Firenze | 2 | 0 | 0 | 0 | 2 | **4** | 2 |
| Genova | 0 | 0 | 0 | 0 | 1 | **1** | 1 |
| Imperia | 1 | 0 | 0 | 0 | 2 | **3** | 2 |
| La Spezia | 1 | 2 | 2 | 1 | 1 | **7** | 5 |
| Lecce | 1 | 1 | 1 | 1 | 2 | **6** | 5 |
| Lecco | nr | nr | nr | nr | nr | - | 0 |
| Macerata | 0 | 0 | 0 | 0 | 1 | **1** | 1 |
| Napoli | 0 | 0 | 0 | 0 | 1 | **1** | 1 |
| Novara | nr | nr | nr | nr | nr | - | 0 |
| Pesaro | 0 | 0 | 0 | 0 | 1 | **1** | 1 |
| Pescara | 1 | 1 | 0 | 1 | 2 | **5** | 4 |
| Rieti | 0 | 0 | 0 | 0 | 1 | **1** | 1 |
| Roma | 1 | 1 | 0 | 1 | 1 | **4** | 4 |
| Taranto | 1 | 1 | 1 | 1 | 2 | **6** | 5 |
| Torino | 1 | 1 | 1 | 1 | 2 | **6** | 5 |
| Trento | 2 | 1 | 1 | 0 | 1 | **5** | 4 |
| Trieste | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| Venezia | 1 | 0 | 0 | 0 | 0 | **1** | 1 |
| Vibo Valentia | nr | nr | nr | nr | nr | - | 0 |
| Viterbo | 0 | 0 | 0 | 0 | 0 | **0** | 0 |

## Qualita della codifica

| comune | pagine | copertura sonda | confidenza | template |
|---|---|---|---|---|
| Agrigento | 0 | - | media | None |
| Alessandria | 0 | - | media | None |
| Ancona | 0 | - | media | None |
| Ascoli Piceno | 0 | - | bassa | None |
| Avellino | 0 | - | media | None |
| Caltanissetta | 0 | - | alta | None |
| Campobasso | 0 | - | alta | None |
| Caserta | 0 | - | media | None |
| Chieti | 0 | - | alta | None |
| Cremona | 0 | - | media | None |
| Enna | 0 | - | media | None |
| Fermo | 0 | - | media | None |
| Firenze | 0 | - | media | None |
| Genova | 0 | - | media | None |
| Imperia | 0 | - | media | None |
| La Spezia | 0 | - | media | None |
| Lecce | 0 | - | media | None |
| Lecco | 0 | - | alta | None |
| Macerata | 0 | - | media | None |
| Napoli | 0 | - | bassa | None |
| Novara | 0 | - | alta | None |
| Pesaro | 0 | - | media | None |
| Pescara | 0 | - | media | None |
| Rieti | 0 | - | media | None |
| Roma | 0 | - | media | None |
| Taranto | 0 | - | media | None |
| Torino | 0 | - | media | None |
| Trento | 0 | - | media | None |
| Trieste | 0 | - | media | None |
| Venezia | 0 | - | bassa | None |
| Vibo Valentia | 0 | - | alta | None |
| Viterbo | 0 | - | media | None |

