# Coerenza interna della codifica

Generato da `scripts/coerenza.py` su `raccolta/` (95 comuni).

Copre i controlli che `consolida.py` non fa: i tre campi multi-valore fuori dal suo dizionario ENUM, e le regole **fra campi** del codebook (R3, R4, R5, R8, soglia del §2.2, §2.5, §2.6, zero documentato del §3).

**Esito: 1 errori e 1 avvisi su 95 comuni.**

## Dettaglio

### 066049 — L'Aquila (1 errori, 1 avvisi)

- **[AVVISO]** `§2.2` — `piano_presente = si` con 0 file ma `piano_reperimento = pagina_viva`: la soglia del §2.2 prevede `attestato_non_pubblicato`
- **[ERRORE]** `§2.2` — piano non pubblicato (0 file) ma `piano_tipo_documento = piano_completo`: il §2.2 impone `non_determinabile`, non si attribuisce un tipo sulla fiducia

