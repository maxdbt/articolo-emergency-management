# Audit di conformita' a robots.txt

Generato da `scripts/audit_robots.py`.

**Motivo.** Lo Stadio 4 ha scaricato i documenti **senza controllare `robots.txt`**, mentre il codebook ne prescrive il rispetto. La violazione e' stata segnalata per Macerata; questo audit copre tutti gli host del manifest.

| File controllati | Conformi | **Non conformi** | Indeterminati |
|---|---|---|---|
| 729 | 711 | **0** | 18 |

## Indeterminati — `robots.txt` non leggibile

Non si afferma la conformita' dove la regola non e' verificabile. Vanno trattati con prudenza e dichiarati.

| Comune | host | motivo |
|---|---|---|
| Messina | cloud.comune.messina.it | robots.txt non raggiungibile (ConnectionResetError) |

