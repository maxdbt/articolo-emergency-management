# Fase 2 — accessibilita dei documenti e sonda di fattibilita

Generato da `scripts/fase2_accessibilita.py`. **Non modificare a mano.**

531 file esaminati: **465 documenti leggibili**, 26 PDF illeggibili, 40 senza contenuto utilizzabile.



⚠️ 40 file non sono ne PDF ne HTML con contenuto: gusci di SPA, pagine di servizio, viewer. **La causa e da accertare caso per caso** — puo essere il nostro scarico che ha preso la pagina invece del documento (ricette di piattaforma al §7 del codebook) oppure il sito del comune. Finche non e accertata, su quei documenti non si afferma nulla.

## §5.5 Accessibilita del documento

| Misura | n | % dei leggibili |
|---|---|---|
| PDF taggato (`/StructTreeRoot`) | 228 | 49% |
| lingua dichiarata (`/Lang`) | 240 | 52% |
| titolo nei metadati | 164 | 35% |
| testo estraibile | 409 | 88% |
| scansione senza testo | 37 | 8% |

Peso: mediana **1.4 MB**, massimo **110.0 MB**.

Pagine: totale **25057**, mediana **19**, massimo **1383**.


## Sonda di fattibilita della codifica di contenuto

Pagine da leggere **per singolo termine**. L'aggregato per gruppo nascondeva che un solo termine puo pesare piu di tutti gli altri insieme, e non sempre per la ragione giusta.

| Gruppo | Termine | file | occorrenze | pagine | quota |
|---|---|---|---|---|---|
| `ambigui_da_disambiguare` | `vulnerabil\w*` | 209 | 2603 | **1652** | 27.1% |
| `ambigui_da_disambiguare` | `accessibil\w*` | 169 | 1028 | **698** | 11.4% |
| `altri_gruppi` | `anzian\w*` | 141 | 960 | **688** | 11.3% |
| `disabilita` | `disabil\w*` | 143 | 1088 | **663** | 10.9% |
| `misure_per_tipo` | `\bsms\b` | 124 | 1289 | **485** | 7.9% |
| `fragilita` | `fragil\w*` | 105 | 642 | **442** | 7.2% |
| `fragilita` | `non autosufficien\w*` | 94 | 442 | **340** | 5.6% |
| `altri_gruppi` | `stranier\w*` | 53 | 351 | **272** | 4.5% |
| `misure_per_tipo` | `elettromedical\w*` | 31 | 170 | **160** | 2.6% |
| `disabilita` | `portator\w+\s+di\s+handicap` | 35 | 133 | **131** | 2.1% |
| `tipo_uditiva` | `sord\w*` | 25 | 62 | **47** | 0.8% |
| `fragilita` | `specifiche necessit\w*` | 20 | 74 | **46** | 0.8% |
| `procedure` | `evacuazion\w* preventiv\w*` | 24 | 50 | **41** | 0.7% |
| `tipo_intellettiva` | `(?:disabilit|disturb|deficit|menomazion)\w*\s+(?:intellettiv|psichic|cognitiv|mental)\w*` | 15 | 33 | **29** | 0.5% |
| `tipo_motoria` | `allettat\w*` | 22 | 31 | **28** | 0.5% |
| `disabilita` | `diversamente abil\w*` | 18 | 31 | **27** | 0.4% |
| `procedure` | `\bSVEI\b` | 15 | 29 | **24** | 0.4% |
| `formati_accessibili` | `pittogramm\w*` | 10 | 37 | **22** | 0.4% |
| `misure_per_tipo` | `(?:segnal[ei]\b|segnalazion\w*|allarm\w*|avvisator\w*)\s+(?:sonor|acustic)\w*` | 16 | 28 | **21** | 0.3% |
| `accessibilita` | `barriere architettonich\w*` | 10 | 18 | **18** | 0.3% |
| `tipo_motoria` | `mobilit\w*\s+ridott\w*` | 6 | 30 | **17** | 0.3% |
| `disabilita` | `invalid(?:[oiae]\b|it[àa]\w*)` | 9 | 20 | **15** | 0.2% |
| `tipo_motoria` | `(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+motor\w*` | 8 | 14 | **14** | 0.2% |
| `tipo_motoria` | `carrozzin\w*` | 9 | 17 | **14** | 0.2% |
| `tipo_sanitaria` | `malatti\w*\s+(?:cronic|rar|degenerativ)\w*` | 9 | 13 | **13** | 0.2% |
| `tipo_visiva` | `ciech[ie]\b` | 8 | 14 | **12** | 0.2% |
| `misure_per_tipo` | `mezz\w*\s+idone\w*\s+al\s+trasporto` | 8 | 13 | **12** | 0.2% |
| `tipo_motoria` | `deambulant\w*` | 8 | 17 | **12** | 0.2% |
| `tipo_motoria` | `deambulazion\w*` | 11 | 11 | **11** | 0.2% |
| `misure_per_tipo` | `(?:segnal[ei]\b|segnalazion\w*|allarm\w*|avvisator\w*)\s+(?:luminos|visiv)\w*` | 9 | 10 | **10** | 0.2% |
| `misure_per_tipo` | `trasport\w*\s+(?:special\w*|dedicat\w*|attrezzat\w*)` | 9 | 14 | **10** | 0.2% |
| `tipo_visiva` | `non\s+vedent\w*` | 6 | 9 | **9** | 0.1% |
| `misure_per_tipo` | `caregiver` | 4 | 13 | **9** | 0.1% |
| `tipo_sanitaria` | `dialis\w*` | 8 | 8 | **8** | 0.1% |
| `tipo_intellettiva` | `alzheimer` | 6 | 9 | **8** | 0.1% |
| `tipo_visiva` | `ipovedent\w*` | 6 | 9 | **7** | 0.1% |
| `tipo_sanitaria` | `ossigeno[\s-]?terapi\w*` | 6 | 7 | **7** | 0.1% |
| `tipo_intellettiva` | `demenz\w*` | 5 | 7 | **7** | 0.1% |
| `misure_per_tipo` | `(?:farmac|terapi|medicinal)\w*\s+salvavita` | 6 | 7 | **7** | 0.1% |
| `formati_accessibili` | `braille` | 3 | 6 | **6** | 0.1% |
| `tipo_motoria` | `sedi\w*\s+a\s+rotelle` | 5 | 6 | **6** | 0.1% |
| `misure_per_tipo` | `can[ei]\s+guida` | 6 | 6 | **6** | 0.1% |
| `tipo_sanitaria` | `patologi\w*(?:\s+\w+){0,2}\s+invalidant\w*` | 5 | 5 | **5** | 0.1% |
| `formati_accessibili` | `sottotitol\w*` | 3 | 5 | **4** | 0.1% |
| `tipo_uditiva` | `(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+uditiv\w*` | 4 | 4 | **4** | 0.1% |
| `lessico_datato` | `handicappat\w*` | 4 | 4 | **4** | 0.1% |
| `lessico_datato` | `sordomut\w*` | 3 | 4 | **4** | 0.1% |
| `altri_gruppi` | `minor\w+\s+(?:di\s+et[àa]|non\s+accompagnat\w+)` | 3 | 3 | **3** | 0.0% |
| `tipo_intellettiva` | `autism\w*` | 3 | 3 | **3** | 0.0% |
| `tipo_visiva` | `(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+visiv\w*` | 3 | 3 | **3** | 0.0% |
| `formati_accessibili` | `\bLIS\b` | 2 | 4 | **2** | 0.0% |
| `formati_accessibili` | `lingua dei segni` | 2 | 2 | **2** | 0.0% |
| `misure_per_tipo` | `telesoccorso` | 2 | 2 | **2** | 0.0% |
| `formati_accessibili` | `\bCAA\b` | 1 | 1 | **1** | 0.0% |
| `tipo_motoria` | `parapleg\w*` | 1 | 1 | **1** | 0.0% |
| `misure_per_tipo` | `servizi\s+igienic\w*\s+accessibil\w*` | 1 | 1 | **1** | 0.0% |
| `misure_per_tipo` | `interpret\w*\s+(?:in\s+)?(?:lingua dei segni|LIS)` | 1 | 1 | **1** | 0.0% |
| `tipo_visiva` | `cecit[àa]` | 1 | 1 | **1** | 0.0% |
| `tipo_motoria` | `tetrapleg\w*` | 1 | 1 | **1** | 0.0% |
| `formati_accessibili` | `easy[ -]to[ -]read` | 1 | 1 | **1** | 0.0% |
| `tipo_intellettiva` | `ritardo\s+mental\w*` | 1 | 1 | **1** | 0.0% |
| `tipo_intellettiva` | `autistic\w*` | 1 | 1 | **1** | 0.0% |
| `procedure` | `rete di prossimit\w*` | 1 | 1 | **1** | 0.0% |
| `tipo_uditiva` | `non\s+udent\w*` | 1 | 1 | **1** | 0.0% |
| `tipo_sanitaria` | `effett\w*\s+invalidant\w*` | 1 | 1 | **1** | 0.0% |
| `lessico_datato` | `subnormal\w*` | 1 | 1 | **1** | 0.0% |

⚠️ **La colonna `pagine` qui sopra non si somma.** Una pagina che contiene due termini compare in due righe: sommarle conta la stessa pagina due volte. La somma ingenua darebbe **6103**.

**Pagine distinte da leggere: 1793** — unione degli insiemi, contate una volta per file, sui soli gruppi che nominano persone.

Comprendendo anche formati accessibili, misure per tipo, procedure e barriere architettoniche: **2286 pagine**. Resta fuori `ambigui_da_disambiguare`.


## I cinque tipi di disabilita, e se il piano da a ciascuno il suo canale

Le Indicazioni 2025 elencano i tipi in modo chiuso e, per ognuno, nominano la misura che gli serve. Sono due domande distinte: **il piano nomina il gruppo?** e **gli da il canale?** Un piano che scrive «disabili» e chiude la questione non puo fare ne una ne l altra.

Comuni con almeno un documento leggibile: **75**.

| Tipo (lessico della norma) | comuni che lo nominano | misura che la norma gli associa | ...sulla **stessa pagina** | ...da qualche parte nel comune |
|---|---|---|---|---|
| `motoria` | **28** | trasporto senza barriere, servizi igienici accessibili | **3** | 7 |
| `uditiva` | **23** | sms o avvisi testuali, segnale luminoso, LIS, sottotitoli | **3** | 20 |
| `visiva` | **14** | segnale sonoro riconoscibile, braille | **5** | 9 |
| `intellettiva` | **19** | easy to read, CAA, figure di prossimita | **2** | 2 |
| `sanitaria` | **18** | apparecchiature elettromedicali, farmaci salvavita, continuita terapeutica | **5** | 12 |

**Le due ultime colonne sono due domande diverse, e la differenza fra loro e un dato.** La penultima chiede che il gruppo e la misura compaiano **sulla stessa pagina**: e il legame piu debole verificabile senza leggere, e la norma lo richiede espressamente («*invio di sms o avvisi testuali ALLE PERSONE con disabilita uditiva/sorde*»). L ultima li accetta ovunque nel comune, ed e **inaffidabile all insu**: `sms` da solo compare su centinaia di pagine dei piani come allertamento generico alla cittadinanza, senza alcun rapporto con le persone sorde. **Nel paper va la colonna stretta**; l altra serve solo a misurare quanto si sarebbe gonfiato il risultato.

Entrambe restano conteggi di parole, non verifiche che la misura sia operativa: quello e il lavoro di codifica, con la scala del §6 del codebook di Fase 2.

### Quanti tipi nomina ciascun comune

| tipi nominati | comuni |
|---|---|
| 0 | 26 |
| 1 | 20 |
| 2 | 15 |
| 3 | 6 |
| 4 | 6 |
| 5 | 2 |

**26 comuni su 75 non nominano nemmeno un tipo.** Di questi, **18** usano solo il lessico generico (`disabil*`, `fragil*`) e **8** non nominano affatto la disabilita in questi termini. Nominare i tipi non e una raffinatezza lessicale: le misure che la norma prescrive sono **diverse per tipo**, e un piano che non distingue i gruppi non puo prescrivere misure distinte.

**Lessico datato:** 34 comuni su 75 usa almeno una fra «handicappati», «portatori di handicap», «invalidi», «sordomuti», «minorati», «diversamente abili». Il lessico e un indicatore in se (§5.6 del codebook di Fase 2): non misura la qualita della misura, misura l aggiornamento del documento.

