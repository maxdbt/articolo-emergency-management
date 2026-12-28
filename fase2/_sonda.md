# Fase 2 — accessibilita dei documenti e sonda di fattibilita

Generato da `scripts/fase2_accessibilita.py`. **Non modificare a mano.**

732 file esaminati: **643 documenti leggibili**, 41 PDF illeggibili, 48 senza contenuto utilizzabile.



⚠️ 48 file non sono ne PDF ne HTML con contenuto: gusci di SPA, pagine di servizio, viewer. **La causa e da accertare caso per caso** — puo essere il nostro scarico che ha preso la pagina invece del documento (ricette di piattaforma al §7 del codebook) oppure il sito del comune. Finche non e accertata, su quei documenti non si afferma nulla.

## §5.5 Accessibilita del documento

| Misura | n | % dei leggibili |
|---|---|---|
| PDF taggato (`/StructTreeRoot`) | 327 | 51% |
| lingua dichiarata (`/Lang`) | 341 | 53% |
| titolo nei metadati | 253 | 39% |
| testo estraibile | 556 | 86% |
| scansione senza testo | 65 | 10% |

Peso: mediana **1.4 MB**, massimo **117.0 MB**.

Pagine: totale **35915**, mediana **19**, massimo **1383**.


## Sonda di fattibilita della codifica di contenuto

Pagine da leggere **per singolo termine**. L'aggregato per gruppo nascondeva che un solo termine puo pesare piu di tutti gli altri insieme, e non sempre per la ragione giusta.

| Gruppo | Termine | file | occorrenze | pagine | quota |
|---|---|---|---|---|---|
| `ambigui_da_disambiguare` | `vulnerabil\w*` | 294 | 3679 | **2301** | 27.0% |
| `ambigui_da_disambiguare` | `accessibil\w*` | 228 | 1467 | **1043** | 12.2% |
| `disabilita` | `disabil\w*` | 198 | 2083 | **1023** | 12.0% |
| `altri_gruppi` | `anzian\w*` | 215 | 1332 | **952** | 11.2% |
| `fragilita` | `fragil\w*` | 152 | 919 | **633** | 7.4% |
| `misure_per_tipo` | `\bsms\b` | 161 | 1463 | **588** | 6.9% |
| `fragilita` | `non autosufficien\w*` | 135 | 654 | **480** | 5.6% |
| `altri_gruppi` | `stranier\w*` | 75 | 466 | **341** | 4.0% |
| `misure_per_tipo` | `elettromedical\w*` | 43 | 202 | **181** | 2.1% |
| `disabilita` | `portator\w+\s+di\s+handicap` | 47 | 149 | **147** | 1.7% |
| `disabilita` | `diversamente abil\w*` | 36 | 75 | **67** | 0.8% |
| `tipo_uditiva` | `sord\w*` | 36 | 86 | **66** | 0.8% |
| `fragilita` | `specifiche necessit\w*` | 26 | 105 | **66** | 0.8% |
| `misure_per_tipo` | `(?:segnal[ei]\b|segnalazion\w*|allarm\w*|avvisator\w*)\s+(?:sonor|acustic)\w*` | 28 | 82 | **59** | 0.7% |
| `procedure` | `evacuazion\w* preventiv\w*` | 33 | 65 | **54** | 0.6% |
| `tipo_motoria` | `allettat\w*` | 26 | 54 | **38** | 0.4% |
| `tipo_intellettiva` | `(?:disabilit|disturb|deficit|menomazion)\w*\s+(?:intellettiv|psichic|cognitiv|mental)\w*` | 20 | 43 | **37** | 0.4% |
| `formati_accessibili` | `pittogramm\w*` | 13 | 51 | **34** | 0.4% |
| `disabilita` | `invalid(?:[oiae]\b|it[àa]\w*)` | 16 | 39 | **33** | 0.4% |
| `procedure` | `\bSVEI\b` | 19 | 34 | **29** | 0.3% |
| `accessibilita` | `barriere architettonich\w*` | 14 | 24 | **24** | 0.3% |
| `tipo_motoria` | `(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+motor\w*` | 12 | 21 | **21** | 0.2% |
| `misure_per_tipo` | `(?:segnal[ei]\b|segnalazion\w*|allarm\w*|avvisator\w*)\s+(?:luminos|visiv)\w*` | 16 | 19 | **19** | 0.2% |
| `tipo_motoria` | `carrozzin\w*` | 13 | 23 | **18** | 0.2% |
| `tipo_sanitaria` | `malatti\w*\s+(?:cronic|rar|degenerativ)\w*` | 12 | 17 | **17** | 0.2% |
| `tipo_motoria` | `mobilit\w*\s+ridott\w*` | 6 | 30 | **17** | 0.2% |
| `tipo_visiva` | `ciech[ie]\b` | 12 | 18 | **16** | 0.2% |
| `misure_per_tipo` | `trasport\w*\s+(?:special\w*|dedicat\w*|attrezzat\w*)` | 14 | 21 | **15** | 0.2% |
| `tipo_motoria` | `deambulazion\w*` | 15 | 15 | **15** | 0.2% |
| `tipo_intellettiva` | `alzheimer` | 9 | 21 | **15** | 0.2% |
| `tipo_motoria` | `deambulant\w*` | 10 | 20 | **15** | 0.2% |
| `tipo_visiva` | `non\s+vedent\w*` | 9 | 12 | **12** | 0.1% |
| `misure_per_tipo` | `caregiver` | 6 | 17 | **12** | 0.1% |
| `misure_per_tipo` | `mezz\w*\s+idone\w*\s+al\s+trasporto` | 8 | 13 | **12** | 0.1% |
| `tipo_visiva` | `ipovedent\w*` | 8 | 11 | **9** | 0.1% |
| `tipo_sanitaria` | `ossigeno[\s-]?terapi\w*` | 8 | 9 | **9** | 0.1% |
| `tipo_sanitaria` | `dialis\w*` | 8 | 8 | **8** | 0.1% |
| `misure_per_tipo` | `can[ei]\s+guida` | 8 | 8 | **8** | 0.1% |
| `tipo_intellettiva` | `demenz\w*` | 6 | 8 | **8** | 0.1% |
| `misure_per_tipo` | `(?:farmac|terapi|medicinal)\w*\s+salvavita` | 7 | 8 | **8** | 0.1% |
| `lessico_datato` | `sordomut\w*` | 4 | 8 | **8** | 0.1% |
| `tipo_motoria` | `sedi\w*\s+a\s+rotelle` | 6 | 7 | **7** | 0.1% |
| `formati_accessibili` | `braille` | 3 | 6 | **6** | 0.1% |
| `altri_gruppi` | `minor\w+\s+(?:di\s+et[àa]|non\s+accompagnat\w+)` | 4 | 6 | **5** | 0.1% |
| `tipo_sanitaria` | `patologi\w*(?:\s+\w+){0,2}\s+invalidant\w*` | 5 | 5 | **5** | 0.1% |
| `formati_accessibili` | `sottotitol\w*` | 3 | 5 | **4** | 0.0% |
| `tipo_uditiva` | `(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+uditiv\w*` | 4 | 4 | **4** | 0.0% |
| `lessico_datato` | `handicappat\w*` | 4 | 4 | **4** | 0.0% |
| `tipo_visiva` | `(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+visiv\w*` | 4 | 4 | **4** | 0.0% |
| `formati_accessibili` | `\bLIS\b` | 3 | 5 | **3** | 0.0% |
| `tipo_intellettiva` | `autism\w*` | 3 | 3 | **3** | 0.0% |
| `misure_per_tipo` | `telesoccorso` | 3 | 3 | **3** | 0.0% |
| `formati_accessibili` | `lingua dei segni` | 2 | 2 | **2** | 0.0% |
| `tipo_motoria` | `parapleg\w*` | 2 | 2 | **2** | 0.0% |
| `tipo_uditiva` | `non\s+udent\w*` | 2 | 2 | **2** | 0.0% |
| `formati_accessibili` | `\bCAA\b` | 1 | 1 | **1** | 0.0% |
| `misure_per_tipo` | `servizi\s+igienic\w*\s+accessibil\w*` | 1 | 1 | **1** | 0.0% |
| `misure_per_tipo` | `interpret\w*\s+(?:in\s+)?(?:lingua dei segni|LIS)` | 1 | 1 | **1** | 0.0% |
| `tipo_visiva` | `cecit[àa]` | 1 | 1 | **1** | 0.0% |
| `tipo_motoria` | `tetrapleg\w*` | 1 | 1 | **1** | 0.0% |
| `formati_accessibili` | `easy[ -]to[ -]read` | 1 | 1 | **1** | 0.0% |
| `tipo_intellettiva` | `ritardo\s+mental\w*` | 1 | 1 | **1** | 0.0% |
| `tipo_intellettiva` | `autistic\w*` | 1 | 1 | **1** | 0.0% |
| `procedure` | `rete di prossimit\w*` | 1 | 1 | **1** | 0.0% |
| `tipo_sanitaria` | `effett\w*\s+invalidant\w*` | 1 | 1 | **1** | 0.0% |
| `lessico_datato` | `subnormal\w*` | 1 | 1 | **1** | 0.0% |

⚠️ **La colonna `pagine` qui sopra non si somma.** Una pagina che contiene due termini compare in due righe: sommarle conta la stessa pagina due volte. La somma ingenua darebbe **8523**.

**Pagine distinte da leggere: 2650** — unione degli insiemi, contate una volta per file, sui soli gruppi che nominano persone.

Comprendendo anche formati accessibili, misure per tipo, procedure e barriere architettoniche: **3322 pagine**. Resta fuori `ambigui_da_disambiguare`.


## I cinque tipi di disabilita, e se il piano da a ciascuno il suo canale

Le Indicazioni 2025 elencano i tipi in modo chiuso e, per ognuno, nominano la misura che gli serve. Sono due domande distinte: **il piano nomina il gruppo?** e **gli da il canale?** Un piano che scrive «disabili» e chiude la questione non puo fare ne una ne l altra.

Comuni con almeno un documento leggibile: **98**.

| Tipo (lessico della norma) | comuni che lo nominano | misura che la norma gli associa | ...sulla **stessa pagina** | ...da qualche parte nel comune |
|---|---|---|---|---|
| `motoria` | **39** | trasporto senza barriere, servizi igienici accessibili | **3** | 8 |
| `uditiva` | **32** | sms o avvisi testuali, segnale luminoso, LIS, sottotitoli | **3** | 25 |
| `visiva` | **21** | segnale sonoro riconoscibile, braille | **7** | 15 |
| `intellettiva` | **25** | easy to read, CAA, figure di prossimita | **2** | 2 |
| `sanitaria` | **23** | apparecchiature elettromedicali, farmaci salvavita, continuita terapeutica | **6** | 16 |

**Le due ultime colonne sono due domande diverse, e la differenza fra loro e un dato.** La penultima chiede che il gruppo e la misura compaiano **sulla stessa pagina**: e il legame piu debole verificabile senza leggere, e la norma lo richiede espressamente («*invio di sms o avvisi testuali ALLE PERSONE con disabilita uditiva/sorde*»). L ultima li accetta ovunque nel comune, ed e **inaffidabile all insu**: `sms` da solo compare su centinaia di pagine dei piani come allertamento generico alla cittadinanza, senza alcun rapporto con le persone sorde. **Nel paper va la colonna stretta**; l altra serve solo a misurare quanto si sarebbe gonfiato il risultato.

Entrambe restano conteggi di parole, non verifiche che la misura sia operativa: quello e il lavoro di codifica, con la scala del §6 del codebook di Fase 2.

### Quanti tipi nomina ciascun comune

| tipi nominati | comuni |
|---|---|
| 0 | 29 |
| 1 | 30 |
| 2 | 19 |
| 3 | 11 |
| 4 | 6 |
| 5 | 3 |

**29 comuni su 98 non nominano nemmeno un tipo.** Di questi, **23** usano solo il lessico generico (`disabil*`, `fragil*`) e **6** non nominano affatto la disabilita in questi termini. Nominare i tipi non e una raffinatezza lessicale: le misure che la norma prescrive sono **diverse per tipo**, e un piano che non distingue i gruppi non puo prescrivere misure distinte.

**Lessico datato:** 52 comuni su 98 usa almeno una fra «handicappati», «portatori di handicap», «invalidi», «sordomuti», «minorati», «diversamente abili». Il lessico e un indicatore in se (§5.6 del codebook di Fase 2): non misura la qualita della misura, misura l aggiornamento del documento.

