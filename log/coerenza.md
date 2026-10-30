# Coerenza interna della codifica

Generato da `scripts/coerenza.py` su `raccolta/` (109 comuni).

Copre i controlli che `consolida.py` non fa: i tre campi multi-valore fuori dal suo dizionario ENUM, e le regole **fra campi** del codebook (R3, R4, R5, R8, soglia del §2.2, §2.5, §2.6, zero documentato del §3).

**Esito: 0 errori e 8 avvisi su 109 comuni.**

## Dettaglio

### Acquisizione: enumerati e non acquisiti

- **[AVV]** `acquisiti_senza_enumerati` - Cremona: 6 file di piano nel manifest ma piano_n_file = 0. Il campo non e' stato aggiornato dopo l'acquisizione: l'eleggibilita' di Fase 2 e le cifre sul corpus lo leggono.
- **[AVV]** `acquisiti_senza_enumerati` - Viterbo: 5 file di piano nel manifest ma piano_n_file = 0. Il campo non e' stato aggiornato dopo l'acquisizione: l'eleggibilita' di Fase 2 e le cifre sul corpus lo leggono.
- **[AVV]** `acquisiti_senza_enumerati` - Pescara: 4 file di piano nel manifest ma piano_n_file = 0. Il campo non e' stato aggiornato dopo l'acquisizione: l'eleggibilita' di Fase 2 e le cifre sul corpus lo leggono.
- **[AVV]** `acquisiti_senza_enumerati` - Campobasso: 1 file di piano nel manifest ma piano_n_file = 0. Il campo non e' stato aggiornato dopo l'acquisizione: l'eleggibilita' di Fase 2 e le cifre sul corpus lo leggono.
- **[AVV]** `acquisiti_senza_enumerati` - Potenza: 1 file di piano nel manifest ma piano_n_file = 0. Il campo non e' stato aggiornato dopo l'acquisizione: l'eleggibilita' di Fase 2 e le cifre sul corpus lo leggono.
- **[AVV]** `acquisiti_senza_enumerati` - Agrigento: 1 file di piano nel manifest ma piano_n_file = 0. Il campo non e' stato aggiornato dopo l'acquisizione: l'eleggibilita' di Fase 2 e le cifre sul corpus lo leggono.
- **[AVV]** `acquisiti_senza_enumerati` - Caltanissetta: 1 file di piano nel manifest ma piano_n_file = 0. Il campo non e' stato aggiornato dopo l'acquisizione: l'eleggibilita' di Fase 2 e le cifre sul corpus lo leggono.
- **[AVV]** `acquisiti_senza_enumerati` - Enna: 1 file di piano nel manifest ma piano_n_file = 0. Il campo non e' stato aggiornato dopo l'acquisizione: l'eleggibilita' di Fase 2 e le cifre sul corpus lo leggono.

