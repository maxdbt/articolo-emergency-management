# Fase 2 — accessibilita dei documenti e sonda di fattibilita

Generato da `scripts/fase2_accessibilita.py`. **Non modificare a mano.**

459 file esaminati: **402 documenti leggibili**, 0 PDF illeggibili, 57 senza contenuto utilizzabile.



⚠️ 57 file non sono ne PDF ne HTML con contenuto: gusci di SPA, pagine di servizio, viewer. **La causa e da accertare caso per caso** — puo essere il nostro scarico che ha preso la pagina invece del documento (ricette di piattaforma al §7 del codebook) oppure il sito del comune. Finche non e accertata, su quei documenti non si afferma nulla.

## §5.5 Accessibilita del documento

| Misura | n | % dei leggibili |
|---|---|---|
| PDF taggato (`/StructTreeRoot`) | 206 | 51% |
| lingua dichiarata (`/Lang`) | 216 | 54% |
| titolo nei metadati | 140 | 35% |
| testo estraibile | 368 | 92% |
| scansione senza testo | 23 | 6% |

Peso: mediana **1.6 MB**, massimo **39.0 MB**.

Pagine: totale **21614**, mediana **25**, massimo **704**.


## Sonda di fattibilita della codifica di contenuto

Pagine da leggere **per singolo termine**. L'aggregato per gruppo nascondeva che un solo termine puo pesare piu di tutti gli altri insieme, e non sempre per la ragione giusta.

| Gruppo | Termine | file | occorrenze | pagine | quota |
|---|---|---|---|---|---|
| `ambigui_da_disambiguare` | `vulnerabil\w*` | 210 | 2439 | **1536** | 28.6% |
| `ambigui_da_disambiguare` | `accessibil\w*` | 168 | 928 | **624** | 11.6% |
| `altri_gruppi` | `anzian\w*` | 140 | 814 | **574** | 10.7% |
| `disabilita` | `disabil\w*` | 134 | 811 | **529** | 9.9% |
| `misure_per_tipo` | `\bsms\b` | 120 | 1242 | **450** | 8.4% |
| `fragilita` | `fragil\w*` | 111 | 582 | **384** | 7.2% |
| `fragilita` | `non autosufficien\w*` | 90 | 407 | **310** | 5.8% |
| `altri_gruppi` | `stranier\w*` | 53 | 327 | **234** | 4.4% |
| `misure_per_tipo` | `elettromedical\w*` | 32 | 145 | **136** | 2.5% |
| `disabilita` | `portator\w+\s+di\s+handicap` | 31 | 109 | **107** | 2.0% |
| `tipo_uditiva` | `sord\w*` | 21 | 58 | **45** | 0.8% |
| `disabilita` | `diversamente abil\w*` | 20 | 43 | **39** | 0.7% |
| `fragilita` | `specifiche necessit\w*` | 20 | 59 | **37** | 0.7% |
| `misure_per_tipo` | `(?:segnal[ei]\b|segnalazion\w*|allarm\w*|avvisator\w*)\s+(?:sonor|acustic)\w*` | 19 | 51 | **34** | 0.6% |
| `procedure` | `evacuazion\w* preventiv\w*` | 18 | 31 | **26** | 0.5% |
| `tipo_motoria` | `allettat\w*` | 18 | 28 | **25** | 0.5% |
| `tipo_intellettiva` | `(?:disabilit|disturb|deficit|menomazion)\w*\s+(?:intellettiv|psichic|cognitiv|mental)\w*` | 14 | 25 | **22** | 0.4% |
| `procedure` | `\bSVEI\b` | 14 | 26 | **21** | 0.4% |
| `formati_accessibili` | `pittogramm\w*` | 9 | 35 | **20** | 0.4% |
| `disabilita` | `invalid(?:[oiae]\b|it[àa]\w*)` | 10 | 15 | **14** | 0.3% |
| `tipo_sanitaria` | `malatti\w*\s+(?:cronic|rar|degenerativ)\w*` | 10 | 14 | **14** | 0.3% |
| `misure_per_tipo` | `mezz\w*\s+idone\w*\s+al\s+trasporto` | 9 | 15 | **14** | 0.3% |
| `tipo_motoria` | `deambulant\w*` | 8 | 17 | **12** | 0.2% |
| `accessibilita` | `barriere architettonich\w*` | 8 | 11 | **11** | 0.2% |
| `tipo_motoria` | `mobilit\w*\s+ridott\w*` | 4 | 18 | **10** | 0.2% |
| `tipo_visiva` | `ciech[ie]\b` | 6 | 12 | **10** | 0.2% |
| `tipo_motoria` | `carrozzin\w*` | 7 | 12 | **9** | 0.2% |
| `tipo_motoria` | `deambulazion\w*` | 9 | 9 | **9** | 0.2% |
| `tipo_sanitaria` | `ossigeno[\s-]?terapi\w*` | 8 | 8 | **8** | 0.1% |
| `lessico_datato` | `sordomut\w*` | 4 | 8 | **8** | 0.1% |
| `misure_per_tipo` | `(?:segnal[ei]\b|segnalazion\w*|allarm\w*|avvisator\w*)\s+(?:luminos|visiv)\w*` | 7 | 7 | **7** | 0.1% |
| `tipo_sanitaria` | `dialis\w*` | 7 | 7 | **7** | 0.1% |
| `misure_per_tipo` | `trasport\w*\s+(?:special\w*|dedicat\w*|attrezzat\w*)` | 7 | 11 | **7** | 0.1% |
| `tipo_motoria` | `(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+motor\w*` | 6 | 6 | **6** | 0.1% |
| `misure_per_tipo` | `(?:farmac|terapi|medicinal)\w*\s+salvavita` | 5 | 5 | **5** | 0.1% |
| `tipo_visiva` | `non\s+vedent\w*` | 4 | 4 | **4** | 0.1% |
| `misure_per_tipo` | `can[ei]\s+guida` | 4 | 4 | **4** | 0.1% |
| `tipo_intellettiva` | `demenz\w*` | 4 | 4 | **4** | 0.1% |
| `tipo_sanitaria` | `patologi\w*(?:\s+\w+){0,2}\s+invalidant\w*` | 4 | 4 | **4** | 0.1% |
| `tipo_intellettiva` | `alzheimer` | 4 | 5 | **4** | 0.1% |
| `lessico_datato` | `handicappat\w*` | 4 | 4 | **4** | 0.1% |
| `tipo_intellettiva` | `ritardo\s+mental\w*` | 4 | 4 | **4** | 0.1% |
| `tipo_intellettiva` | `autistic\w*` | 4 | 4 | **4** | 0.1% |
| `tipo_visiva` | `ipovedent\w*` | 4 | 6 | **4** | 0.1% |
| `tipo_motoria` | `sedi\w*\s+a\s+rotelle` | 3 | 3 | **3** | 0.1% |
| `tipo_uditiva` | `(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+uditiv\w*` | 3 | 3 | **3** | 0.1% |
| `tipo_intellettiva` | `autism\w*` | 3 | 3 | **3** | 0.1% |
| `tipo_visiva` | `(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+visiv\w*` | 3 | 3 | **3** | 0.1% |
| `misure_per_tipo` | `telesoccorso` | 2 | 2 | **2** | 0.0% |
| `formati_accessibili` | `braille` | 2 | 2 | **2** | 0.0% |
| `formati_accessibili` | `\bLIS\b` | 2 | 2 | **2** | 0.0% |
| `misure_per_tipo` | `caregiver` | 1 | 3 | **2** | 0.0% |
| `tipo_visiva` | `cecit[àa]` | 1 | 1 | **1** | 0.0% |
| `tipo_motoria` | `tetrapleg\w*` | 1 | 1 | **1** | 0.0% |
| `formati_accessibili` | `easy[ -]to[ -]read` | 1 | 1 | **1** | 0.0% |
| `lessico_datato` | `subnormal\w*` | 1 | 1 | **1** | 0.0% |
| `tipo_motoria` | `parapleg\w*` | 1 | 1 | **1** | 0.0% |
| `formati_accessibili` | `sottotitol\w*` | 1 | 1 | **1** | 0.0% |

⚠️ **La colonna `pagine` qui sopra non si somma.** Una pagina che contiene due termini compare in due righe: sommarle conta la stessa pagina due volte. La somma ingenua darebbe **5366**.

**Pagine distinte da leggere: 1554** — unione degli insiemi, contate una volta per file, sui soli gruppi che nominano persone.

Comprendendo anche formati accessibili, misure per tipo, procedure e barriere architettoniche: **2014 pagine**. Resta fuori `ambigui_da_disambiguare`.


## I cinque tipi di disabilita, e se il piano da a ciascuno il suo canale

Le Indicazioni 2025 elencano i tipi in modo chiuso e, per ognuno, nominano la misura che gli serve. Sono due domande distinte: **il piano nomina il gruppo?** e **gli da il canale?** Un piano che scrive «disabili» e chiude la questione non puo fare ne una ne l altra.

Comuni con almeno un documento leggibile: **72**.

| Tipo (lessico della norma) | comuni che lo nominano | misura che la norma gli associa | ...sulla **stessa pagina** | ...da qualche parte nel comune |
|---|---|---|---|---|
| `motoria` | **24** | trasporto senza barriere, servizi igienici accessibili | **2** | 6 |
| `uditiva` | **20** | sms o avvisi testuali, segnale luminoso, LIS, sottotitoli | **1** | 17 |
| `visiva` | **12** | segnale sonoro riconoscibile, braille | **3** | 8 |
| `intellettiva` | **16** | easy to read, CAA, figure di prossimita | **1** | 1 |
| `sanitaria` | **17** | apparecchiature elettromedicali, farmaci salvavita, continuita terapeutica | **4** | 11 |

**Le due ultime colonne sono due domande diverse, e la differenza fra loro e un dato.** La penultima chiede che il gruppo e la misura compaiano **sulla stessa pagina**: e il legame piu debole verificabile senza leggere, e la norma lo richiede espressamente («*invio di sms o avvisi testuali ALLE PERSONE con disabilita uditiva/sorde*»). L ultima li accetta ovunque nel comune, ed e **inaffidabile all insu**: `sms` da solo compare su centinaia di pagine dei piani come allertamento generico alla cittadinanza, senza alcun rapporto con le persone sorde. **Nel paper va la colonna stretta**; l altra serve solo a misurare quanto si sarebbe gonfiato il risultato.

Entrambe restano conteggi di parole, non verifiche che la misura sia operativa: quello e il lavoro di codifica, con la scala del §6 del codebook di Fase 2.

### Quanti tipi nomina ciascun comune

| tipi nominati | comuni |
|---|---|
| 0 | 28 |
| 1 | 19 |
| 2 | 13 |
| 3 | 5 |
| 4 | 6 |
| 5 | 1 |

**28 comuni su 72 non nominano nemmeno un tipo.** Di questi, **19** usano solo il lessico generico (`disabil*`, `fragil*`) e **9** non nominano affatto la disabilita in questi termini. Nominare i tipi non e una raffinatezza lessicale: le misure che la norma prescrive sono **diverse per tipo**, e un piano che non distingue i gruppi non puo prescrivere misure distinte.

**Lessico datato:** 29 comuni su 72 usa almeno una fra «handicappati», «portatori di handicap», «invalidi», «sordomuti», «minorati», «diversamente abili». Il lessico e un indicatore in se (§5.6 del codebook di Fase 2): non misura la qualita della misura, misura l aggiornamento del documento.

