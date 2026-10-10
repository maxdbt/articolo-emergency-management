# Audit di conformita' a robots.txt

Generato da `scripts/audit_robots.py`.

**Motivo.** Lo Stadio 4 ha scaricato i documenti **senza controllare `robots.txt`**, mentre il codebook ne prescrive il rispetto. La violazione e' stata segnalata per Macerata; questo audit copre tutti gli host del manifest.

| File controllati | Conformi | **Non conformi** | Indeterminati |
|---|---|---|---|
| 199 | 116 | **12** | 71 |

## Non conformi — da rimuovere

| Comune | host | regola violata | file |
|---|---|---|---|
| Macerata | www.comune.macerata.it | `/wp-content/blogs.dir/78/files/` | `piani/Macerata/Macerata_2021_01_0RelazioneGeneralePianoDiProtezioneCivil.pdf` |
| Macerata | www.comune.macerata.it | `/wp-content/blogs.dir/78/files/` | `piani/Macerata/Macerata_2021_02_1DistribuzioneDellaPopolazioneResidente.pdf` |
| Macerata | www.comune.macerata.it | `/wp-content/blogs.dir/78/files/` | `piani/Macerata/Macerata_2021_03_2StruttureStrategicheERilevanti.pdf` |
| Macerata | www.comune.macerata.it | `/wp-content/blogs.dir/78/files/` | `piani/Macerata/Macerata_2021_04_3SuddivisioneDelTerritorioComunaleInSett.pdf` |
| Macerata | www.comune.macerata.it | `/wp-content/blogs.dir/78/files/` | `piani/Macerata/Macerata_2021_05_5ModulisticaDIntervento.pdf` |
| Macerata | www.comune.macerata.it | `/wp-content/blogs.dir/78/files/` | `piani/Macerata/Macerata_2021_06_6ContattiNumeriDiEmergenzaEUtilita.pdf` |
| Macerata | www.comune.macerata.it | `/wp-content/blogs.dir/78/files/` | `piani/Macerata/Macerata_2021_07_8ElencoDelleAttrezzatureComunali.pdf` |
| Macerata | www.comune.macerata.it | `/wp-content/blogs.dir/78/files/` | `piani/Macerata/Macerata_2021_08_9ElencoAssociazioniDiVolontariato.pdf` |
| Macerata | www.comune.macerata.it | `/wp-content/blogs.dir/78/files/` | `piani/Macerata/Macerata_2021_09_10ElencoImpreseDiFiduciaEConvenzionate.pdf` |
| Macerata | www.comune.macerata.it | `/wp-content/blogs.dir/78/files/` | `piani/Macerata/Macerata_2021_10_11DocumentiProtezioneCivileDigheValleDel.pdf` |
| Macerata | www.comune.macerata.it | `/wp-content/blogs.dir/78/files/` | `piani/Macerata/Macerata_2021_11_12PianoDiEmergenzaProvincialePianoRischi.pdf` |
| Macerata | www.comune.macerata.it | `/` | `materiali/Macerata/Macerata_2021_GuidaAlPianoComunaleDiProtezioneCivileOp.pdf` |

## Indeterminati — `robots.txt` non leggibile

Non si afferma la conformita' dove la regola non e' verificabile. Vanno trattati con prudenza e dichiarati.

| Comune | host | motivo |
|---|---|---|
| Belluno | www.comune.belluno.it | robots.txt non servito (pagina HTML) |
| Treviso | www.comune.treviso.it | robots.txt non servito (pagina HTML) |
| Ancona | municipium-images-production.s3-eu-west-1.amazonaws.com | HTTP 403 sul robots.txt |
| Ascoli Piceno | www.comune.ap.it | robots.txt non servito (pagina HTML) |
| Roma | www.comune.roma.it | HTTP 500 sul robots.txt |
| Napoli | static-www.comune.napoli.it | HTTP 403 sul robots.txt |
| Messina | cloud.comune.messina.it | robots.txt non servito (pagina HTML) |
| Siracusa | static-www.comune.siracusa.it | HTTP 403 sul robots.txt |
| Isernia | isernia-api.municipiumapp.it | robots.txt non servito (pagina HTML) |

## Rimozione eseguita

0 file rimossi e altrettante righe eliminate dal manifest. I documenti non sono stati aperti ne' usati per la codifica.

