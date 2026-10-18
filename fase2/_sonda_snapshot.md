# Fase 2 — accessibilita dei documenti e sonda di fattibilita

Generato da `scripts/fase2_accessibilita.py`. **Non modificare a mano.**

324 file esaminati: **217 documenti leggibili**, 0 PDF illeggibili, 107 senza contenuto utilizzabile.

101 file sono **documenti HTML con contenuto**, analizzati come tali: per loro l'accessibilita si misura su `lang`, intestazioni e testo alternativo, non sui tag del PDF. Un piano pubblicato in HTML non e un errore: per un lettore di schermo e spesso meglio di un PDF.

⚠️ 107 file non sono ne PDF ne HTML con contenuto: gusci di SPA, pagine di servizio, viewer. **La causa e da accertare caso per caso** — puo essere il nostro scarico che ha preso la pagina invece del documento (ricette di piattaforma al §7 del codebook) oppure il sito del comune. Finche non e accertata, su quei documenti non si afferma nulla.

## §5.5 Accessibilita del documento

| Misura | n | % dei leggibili |
|---|---|---|
| PDF taggato (`/StructTreeRoot`) | 149 | 69% |
| lingua dichiarata (`/Lang`) | 136 | 63% |
| titolo nei metadati | 147 | 68% |
| testo estraibile | 205 | 94% |
| scansione senza testo | 9 | 4% |

Peso: mediana **0.2 MB**, massimo **7.2 MB**.

Pagine: totale **1906**, mediana **1**, massimo **190**.


## Sonda di fattibilita della codifica di contenuto

Pagine da leggere **per singolo termine**. L'aggregato per gruppo nascondeva che un solo termine puo pesare piu di tutti gli altri insieme, e non sempre per la ragione giusta.

| Gruppo | Termine | file | occorrenze | pagine | quota |
|---|---|---|---|---|---|
| `ambigui_da_disambiguare` | `vulnerabil\w*` | 46 | 216 | **131** | 23.4% |
| `disabilita` | `disabil\w*` | 62 | 234 | **82** | 14.7% |
| `altri_gruppi` | `anzian\w*` | 42 | 104 | **69** | 12.3% |
| `fragilita` | `fragil\w*` | 23 | 91 | **48** | 8.6% |
| `ambigui_da_disambiguare` | `accessibil\w*` | 30 | 88 | **47** | 8.4% |
| `fragilita` | `non autosufficien\w*` | 14 | 57 | **42** | 7.5% |
| `misure_per_tipo` | `\bsms\b` | 16 | 48 | **32** | 5.7% |
| `misure_per_tipo` | `elettromedical\w*` | 13 | 21 | **14** | 2.5% |
| `altri_gruppi` | `stranier\w*` | 10 | 34 | **13** | 2.3% |
| `tipo_uditiva` | `sord\w*` | 9 | 17 | **13** | 2.3% |
| `misure_per_tipo` | `(?:farmac|terapi|medicinal)\w*\s+salvavita` | 9 | 10 | **10** | 1.8% |
| `accessibilita` | `barriere architettonich\w*` | 4 | 5 | **4** | 0.7% |
| `tipo_motoria` | `(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+motor\w*` | 4 | 4 | **4** | 0.7% |
| `tipo_intellettiva` | `(?:disabilit|disturb|deficit|menomazion)\w*\s+(?:intellettiv|psichic|cognitiv|mental)\w*` | 4 | 4 | **4** | 0.7% |
| `fragilita` | `specifiche necessit\w*` | 4 | 4 | **4** | 0.7% |
| `procedure` | `evacuazion\w* preventiv\w*` | 3 | 4 | **4** | 0.7% |
| `disabilita` | `invalid(?:[oiae]\b|it[àa]\w*)` | 3 | 5 | **4** | 0.7% |
| `formati_accessibili` | `lingua dei segni` | 3 | 3 | **3** | 0.5% |
| `formati_accessibili` | `pittogramm\w*` | 2 | 3 | **3** | 0.5% |
| `tipo_visiva` | `non\s+vedent\w*` | 3 | 3 | **3** | 0.5% |
| `misure_per_tipo` | `can[ei]\s+guida` | 3 | 3 | **3** | 0.5% |
| `procedure` | `\bSVEI\b` | 1 | 3 | **2** | 0.4% |
| `tipo_motoria` | `carrozzin\w*` | 2 | 2 | **2** | 0.4% |
| `tipo_motoria` | `sedi\w*\s+a\s+rotelle` | 2 | 2 | **2** | 0.4% |
| `disabilita` | `portator\w+\s+di\s+handicap` | 2 | 2 | **2** | 0.4% |
| `tipo_sanitaria` | `ossigeno[\s-]?terapi\w*` | 2 | 2 | **2** | 0.4% |
| `formati_accessibili` | `easy[ -]to[ -]read` | 1 | 1 | **1** | 0.2% |
| `tipo_intellettiva` | `autistic\w*` | 1 | 1 | **1** | 0.2% |
| `misure_per_tipo` | `caregiver` | 1 | 3 | **1** | 0.2% |
| `tipo_motoria` | `allettat\w*` | 1 | 1 | **1** | 0.2% |
| `tipo_sanitaria` | `malatti\w*\s+(?:cronic|rar|degenerativ)\w*` | 1 | 1 | **1** | 0.2% |
| `lessico_datato` | `sordomut\w*` | 1 | 1 | **1** | 0.2% |
| `misure_per_tipo` | `(?:segnal[ei]\b|segnalazion\w*|allarm\w*|avvisator\w*)\s+(?:luminos|visiv)\w*` | 1 | 1 | **1** | 0.2% |
| `misure_per_tipo` | `(?:segnal[ei]\b|segnalazion\w*|allarm\w*|avvisator\w*)\s+(?:sonor|acustic)\w*` | 1 | 1 | **1** | 0.2% |
| `misure_per_tipo` | `mezz\w*\s+idone\w*\s+al\s+trasporto` | 1 | 2 | **1** | 0.2% |
| `tipo_motoria` | `deambulazion\w*` | 1 | 1 | **1** | 0.2% |
| `formati_accessibili` | `\bLIS\b` | 1 | 1 | **1** | 0.2% |
| `tipo_sanitaria` | `dialis\w*` | 1 | 1 | **1** | 0.2% |

⚠️ **La colonna `pagine` qui sopra non si somma.** Una pagina che contiene due termini compare in due righe: sommarle conta la stessa pagina due volte. La somma ingenua darebbe **559**.

**Pagine distinte da leggere: 182** — unione degli insiemi, contate una volta per file, sui soli gruppi che nominano persone.

Comprendendo anche formati accessibili, misure per tipo, procedure e barriere architettoniche: **237 pagine**. Resta fuori `ambigui_da_disambiguare`.


## I cinque tipi di disabilita, e se il piano da a ciascuno il suo canale

Le Indicazioni 2025 elencano i tipi in modo chiuso e, per ognuno, nominano la misura che gli serve. Sono due domande distinte: **il piano nomina il gruppo?** e **gli da il canale?** Un piano che scrive «disabili» e chiude la questione non puo fare ne una ne l altra.

Comuni con almeno un documento leggibile: **79**.

| Tipo (lessico della norma) | comuni che lo nominano | misura che la norma gli associa | ...sulla **stessa pagina** | ...da qualche parte nel comune |
|---|---|---|---|---|
| `motoria` | **5** | trasporto senza barriere, servizi igienici accessibili | **0** | 0 |
| `uditiva` | **7** | sms o avvisi testuali, segnale luminoso, LIS, sottotitoli | **1** | 1 |
| `visiva` | **3** | segnale sonoro riconoscibile, braille | **3** | 3 |
| `intellettiva` | **5** | easy to read, CAA, figure di prossimita | **1** | 1 |
| `sanitaria` | **3** | apparecchiature elettromedicali, farmaci salvavita, continuita terapeutica | **2** | 3 |

**Le due ultime colonne sono due domande diverse, e la differenza fra loro e un dato.** La penultima chiede che il gruppo e la misura compaiano **sulla stessa pagina**: e il legame piu debole verificabile senza leggere, e la norma lo richiede espressamente («*invio di sms o avvisi testuali ALLE PERSONE con disabilita uditiva/sorde*»). L ultima li accetta ovunque nel comune, ed e **inaffidabile all insu**: `sms` da solo compare su centinaia di pagine dei piani come allertamento generico alla cittadinanza, senza alcun rapporto con le persone sorde. **Nel paper va la colonna stretta**; l altra serve solo a misurare quanto si sarebbe gonfiato il risultato.

Entrambe restano conteggi di parole, non verifiche che la misura sia operativa: quello e il lavoro di codifica, con la scala del §6 del codebook di Fase 2.

### Quanti tipi nomina ciascun comune

| tipi nominati | comuni |
|---|---|
| 0 | 62 |
| 1 | 13 |
| 2 | 2 |
| 3 | 2 |

**62 comuni su 79 non nominano nemmeno un tipo.** Di questi, **28** usano solo il lessico generico (`disabil*`, `fragil*`) e **34** non nominano affatto la disabilita in questi termini. Nominare i tipi non e una raffinatezza lessicale: le misure che la norma prescrive sono **diverse per tipo**, e un piano che non distingue i gruppi non puo prescrivere misure distinte.

**Lessico datato:** 1 comuni su 79 usa almeno una fra «handicappati», «portatori di handicap», «invalidi», «sordomuti», «minorati», «diversamente abili». Il lessico e un indicatore in se (§5.6 del codebook di Fase 2): non misura la qualita della misura, misura l aggiornamento del documento.

