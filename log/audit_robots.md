# Audit di conformita' a robots.txt

Generato da `scripts/audit_robots.py`.

**Motivo.** Lo Stadio 4 ha scaricato i documenti **senza controllare `robots.txt`**, mentre il codebook ne prescrive il rispetto. La violazione e' stata segnalata per Macerata; questo audit copre tutti gli host del manifest.

| File controllati | Conformi | **Non conformi** | Indeterminati |
|---|---|---|---|
| 600 | 593 | **7** | 0 |

## Non conformi — da rimuovere

| Comune | host | regola violata | file |
|---|---|---|---|
| Venezia | www.comune.venezia.it | `/sites/comune.venezia.it/files/*` | `piani/Venezia/Venezia_2026_01_PianoComunaleDiProtezioneCivile362026Pia.pdf` |
| Venezia | www.comune.venezia.it | `/sites/comune.venezia.it/files/*` | `piani/Venezia/Venezia_2026_02_AppendiceNormativaAllegato1Normativa225P.pdf` |
| Venezia | www.comune.venezia.it | `/sites/comune.venezia.it/files/*` | `piani/Venezia/Venezia_2026_03_QuadroDemograficoAllegato2QuadroDemograf.pdf` |
| Venezia | www.comune.venezia.it | `/sites/comune.venezia.it/files/*` | `piani/Venezia/Venezia_2026_04_ProcedureDiAttivazioneDelSistemaComunale.pdf` |
| Venezia | www.comune.venezia.it | `/sites/comune.venezia.it/files/*` | `piani/Venezia/Venezia_2026_05_MezziEAttrezzatureDelSistemaComunaleDiPr.pdf` |
| Venezia | www.comune.venezia.it | `/sites/comune.venezia.it/files/*` | `piani/Venezia/Venezia_2026_06_AreeECentriDiAccoglienzaAllegato7AreeECe.pdf` |
| Venezia | www.comune.venezia.it | `/sites/comune.venezia.it/files/*` | `piani/Venezia/Venezia_2026_07_PianoIntegratoDegliInterventiInCasoDiAlt.pdf` |

