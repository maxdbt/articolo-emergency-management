# Fase 2 — accessibilita dei documenti e sonda di fattibilita

Generato da `scripts/fase2_accessibilita.py`. **Non modificare a mano.**

698 file esaminati: **621 documenti leggibili**, 29 PDF illeggibili, 48 senza contenuto utilizzabile.



⚠️ 48 file non sono ne PDF ne HTML con contenuto: gusci di SPA, pagine di servizio, viewer. **La causa e da accertare caso per caso** — puo essere il nostro scarico che ha preso la pagina invece del documento (ricette di piattaforma al §7 del codebook) oppure il sito del comune. Finche non e accertata, su quei documenti non si afferma nulla.

## §5.5 Accessibilita del documento

| Misura | n | % dei leggibili |
|---|---|---|
| PDF taggato (`/StructTreeRoot`) | 312 | 50% |
| lingua dichiarata (`/Lang`) | 326 | 52% |
| titolo nei metadati | 247 | 40% |
| testo estraibile | 535 | 86% |
| scansione senza testo | 63 | 10% |

Peso: mediana **1.4 MB**, massimo **110.0 MB**.

Pagine: totale **34165**, mediana **17**, massimo **1383**.


## Sonda di fattibilita della codifica di contenuto

Pagine da leggere **per singolo termine**. L'aggregato per gruppo nascondeva che un solo termine puo pesare piu di tutti gli altri insieme, e non sempre per la ragione giusta.

| Gruppo | Termine | file | occorrenze | pagine | quota |
|---|---|---|---|---|---|
| `ambigui_da_disambiguare` | `vulnerabil\w*` | 272 | 3477 | **2179** | 27.2% |
| `ambigui_da_disambiguare` | `accessibil\w*` | 214 | 1408 | **1004** | 12.5% |
| `disabilita` | `disabil\w*` | 184 | 1951 | **941** | 11.8% |
| `altri_gruppi` | `anzian\w*` | 194 | 1224 | **882** | 11.0% |
| `fragilita` | `fragil\w*` | 140 | 834 | **571** | 7.1% |
| `misure_per_tipo` | `\bsms\b` | 153 | 1428 | **562** | 7.0% |
| `fragilita` | `non autosufficien\w*` | 119 | 590 | **431** | 5.4% |
| `altri_gruppi` | `stranier\w*` | 68 | 442 | **327** | 4.1% |
| `misure_per_tipo` | `elettromedical\w*` | 40 | 197 | **176** | 2.2% |
| `disabilita` | `portator\w+\s+di\s+handicap` | 44 | 145 | **143** | 1.8% |
| `fragilita` | `specifiche necessit\w*` | 25 | 104 | **65** | 0.8% |
| `tipo_uditiva` | `sord\w*` | 32 | 81 | **62** | 0.8% |
| `disabilita` | `diversamente abil\w*` | 33 | 66 | **58** | 0.7% |
| `procedure` | `evacuazion\w* preventiv\w*` | 32 | 64 | **53** | 0.7% |
| `misure_per_tipo` | `(?:segnal[ei]\b|segnalazion\w*|allarm\w*|avvisator\w*)\s+(?:sonor|acustic)\w*` | 25 | 74 | **53** | 0.7% |
| `tipo_motoria` | `allettat\w*` | 25 | 53 | **37** | 0.5% |
| `tipo_intellettiva` | `(?:disabilit|disturb|deficit|menomazion)\w*\s+(?:intellettiv|psichic|cognitiv|mental)\w*` | 19 | 42 | **36** | 0.4% |
| `formati_accessibili` | `pittogramm\w*` | 13 | 51 | **34** | 0.4% |
| `disabilita` | `invalid(?:[oiae]\b|it[àa]\w*)` | 14 | 37 | **31** | 0.4% |
| `procedure` | `\bSVEI\b` | 18 | 32 | **27** | 0.3% |
| `accessibilita` | `barriere architettonich\w*` | 14 | 24 | **24** | 0.3% |
| `tipo_motoria` | `carrozzin\w*` | 13 | 23 | **18** | 0.2% |
| `tipo_motoria` | `mobilit\w*\s+ridott\w*` | 6 | 30 | **17** | 0.2% |
| `tipo_motoria` | `(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+motor\w*` | 10 | 16 | **16** | 0.2% |
| `misure_per_tipo` | `(?:segnal[ei]\b|segnalazion\w*|allarm\w*|avvisator\w*)\s+(?:luminos|visiv)\w*` | 13 | 16 | **16** | 0.2% |
| `tipo_sanitaria` | `malatti\w*\s+(?:cronic|rar|degenerativ)\w*` | 11 | 16 | **16** | 0.2% |
| `tipo_visiva` | `ciech[ie]\b` | 11 | 17 | **15** | 0.2% |
| `tipo_intellettiva` | `alzheimer` | 9 | 21 | **15** | 0.2% |
| `tipo_motoria` | `deambulant\w*` | 10 | 20 | **15** | 0.2% |
| `tipo_motoria` | `deambulazion\w*` | 14 | 14 | **14** | 0.2% |
| `tipo_visiva` | `non\s+vedent\w*` | 9 | 12 | **12** | 0.1% |
| `misure_per_tipo` | `trasport\w*\s+(?:special\w*|dedicat\w*|attrezzat\w*)` | 11 | 17 | **12** | 0.1% |
| `misure_per_tipo` | `mezz\w*\s+idone\w*\s+al\s+trasporto` | 8 | 13 | **12** | 0.1% |
| `misure_per_tipo` | `caregiver` | 5 | 14 | **10** | 0.1% |
| `tipo_visiva` | `ipovedent\w*` | 8 | 11 | **9** | 0.1% |
| `tipo_sanitaria` | `dialis\w*` | 9 | 9 | **9** | 0.1% |
| `misure_per_tipo` | `can[ei]\s+guida` | 8 | 8 | **8** | 0.1% |
| `tipo_sanitaria` | `ossigeno[\s-]?terapi\w*` | 7 | 8 | **8** | 0.1% |
| `tipo_intellettiva` | `demenz\w*` | 6 | 8 | **8** | 0.1% |
| `lessico_datato` | `sordomut\w*` | 4 | 8 | **8** | 0.1% |
| `tipo_motoria` | `sedi\w*\s+a\s+rotelle` | 6 | 7 | **7** | 0.1% |
| `misure_per_tipo` | `(?:farmac|terapi|medicinal)\w*\s+salvavita` | 6 | 7 | **7** | 0.1% |
| `formati_accessibili` | `braille` | 3 | 6 | **6** | 0.1% |
| `altri_gruppi` | `minor\w+\s+(?:di\s+et[àa]|non\s+accompagnat\w+)` | 4 | 6 | **5** | 0.1% |
| `tipo_sanitaria` | `patologi\w*(?:\s+\w+){0,2}\s+invalidant\w*` | 5 | 5 | **5** | 0.1% |
| `formati_accessibili` | `sottotitol\w*` | 3 | 5 | **4** | 0.0% |
| `tipo_uditiva` | `(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+uditiv\w*` | 4 | 4 | **4** | 0.0% |
| `lessico_datato` | `handicappat\w*` | 4 | 4 | **4** | 0.0% |
| `tipo_visiva` | `(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+visiv\w*` | 4 | 4 | **4** | 0.0% |
| `formati_accessibili` | `\bLIS\b` | 3 | 5 | **3** | 0.0% |
| `tipo_intellettiva` | `autism\w*` | 3 | 3 | **3** | 0.0% |
| `formati_accessibili` | `lingua dei segni` | 2 | 2 | **2** | 0.0% |
| `formati_accessibili` | `\bCAA\b` | 2 | 2 | **2** | 0.0% |
| `tipo_motoria` | `parapleg\w*` | 2 | 2 | **2** | 0.0% |
| `misure_per_tipo` | `telesoccorso` | 2 | 2 | **2** | 0.0% |
| `tipo_uditiva` | `non\s+udent\w*` | 2 | 2 | **2** | 0.0% |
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

⚠️ **La colonna `pagine` qui sopra non si somma.** Una pagina che contiene due termini compare in due righe: sommarle conta la stessa pagina due volte. La somma ingenua darebbe **8006**.

**Pagine distinte da leggere: 2434** — unione degli insiemi, contate una volta per file, sui soli gruppi che nominano persone.

Comprendendo anche formati accessibili, misure per tipo, procedure e barriere architettoniche: **3067 pagine**. Resta fuori `ambigui_da_disambiguare`.


## I cinque tipi di disabilita, e se il piano da a ciascuno il suo canale

Le Indicazioni 2025 elencano i tipi in modo chiuso e, per ognuno, nominano la misura che gli serve. Sono due domande distinte: **il piano nomina il gruppo?** e **gli da il canale?** Un piano che scrive «disabili» e chiude la questione non puo fare ne una ne l altra.

Comuni con almeno un documento leggibile: **92**.

| Tipo (lessico della norma) | comuni che lo nominano | misura che la norma gli associa | ...sulla **stessa pagina** | ...da qualche parte nel comune |
|---|---|---|---|---|
| `motoria` | **36** | trasporto senza barriere, servizi igienici accessibili | **3** | 8 |
| `uditiva` | **29** | sms o avvisi testuali, segnale luminoso, LIS, sottotitoli | **3** | 23 |
| `visiva` | **20** | segnale sonoro riconoscibile, braille | **7** | 14 |
| `intellettiva` | **24** | easy to read, CAA, figure di prossimita | **2** | 2 |
| `sanitaria` | **22** | apparecchiature elettromedicali, farmaci salvavita, continuita terapeutica | **5** | 14 |

**Le due ultime colonne sono due domande diverse, e la differenza fra loro e un dato.** La penultima chiede che il gruppo e la misura compaiano **sulla stessa pagina**: e il legame piu debole verificabile senza leggere, e la norma lo richiede espressamente («*invio di sms o avvisi testuali ALLE PERSONE con disabilita uditiva/sorde*»). L ultima li accetta ovunque nel comune, ed e **inaffidabile all insu**: `sms` da solo compare su centinaia di pagine dei piani come allertamento generico alla cittadinanza, senza alcun rapporto con le persone sorde. **Nel paper va la colonna stretta**; l altra serve solo a misurare quanto si sarebbe gonfiato il risultato.

Entrambe restano conteggi di parole, non verifiche che la misura sia operativa: quello e il lavoro di codifica, con la scala del §6 del codebook di Fase 2.

### Quanti tipi nomina ciascun comune

| tipi nominati | comuni |
|---|---|
| 0 | 29 |
| 1 | 26 |
| 2 | 18 |
| 3 | 10 |
| 4 | 6 |
| 5 | 3 |

**29 comuni su 92 non nominano nemmeno un tipo.** Di questi, **21** usano solo il lessico generico (`disabil*`, `fragil*`) e **8** non nominano affatto la disabilita in questi termini. Nominare i tipi non e una raffinatezza lessicale: le misure che la norma prescrive sono **diverse per tipo**, e un piano che non distingue i gruppi non puo prescrivere misure distinte.

**Lessico datato:** 47 comuni su 92 usa almeno una fra «handicappati», «portatori di handicap», «invalidi», «sordomuti», «minorati», «diversamente abili». Il lessico e un indicatore in se (§5.6 del codebook di Fase 2): non misura la qualita della misura, misura l aggiornamento del documento.

