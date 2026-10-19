# Fase 2 — accessibilita dei documenti e sonda di fattibilita

Generato da `scripts/fase2_accessibilita.py`. **Non modificare a mano.**

142 file esaminati: **112 documenti leggibili**, 0 PDF illeggibili, 30 senza contenuto utilizzabile.

27 file sono **documenti HTML con contenuto**, analizzati come tali: per loro l'accessibilita si misura su `lang`, intestazioni e testo alternativo, non sui tag del PDF. Un piano pubblicato in HTML non e un errore: per un lettore di schermo e spesso meglio di un PDF.

⚠️ 30 file non sono ne PDF ne HTML con contenuto: gusci di SPA, pagine di servizio, viewer. **La causa e da accertare caso per caso** — puo essere il nostro scarico che ha preso la pagina invece del documento (ricette di piattaforma al §7 del codebook) oppure il sito del comune. Finche non e accertata, su quei documenti non si afferma nulla.

## §5.5 Accessibilita del documento

| Misura | n | % dei leggibili |
|---|---|---|
| PDF taggato (`/StructTreeRoot`) | 74 | 66% |
| lingua dichiarata (`/Lang`) | 61 | 54% |
| titolo nei metadati | 63 | 56% |
| testo estraibile | 102 | 91% |
| scansione senza testo | 7 | 6% |

Peso: mediana **0.6 MB**, massimo **22.5 MB**.

Pagine: totale **839**, mediana **2**, massimo **59**.


## Sonda di fattibilita della codifica di contenuto

Pagine da leggere **per singolo termine**. L'aggregato per gruppo nascondeva che un solo termine puo pesare piu di tutti gli altri insieme, e non sempre per la ragione giusta.

| Gruppo | Termine | file | occorrenze | pagine | quota |
|---|---|---|---|---|---|
| `altri_gruppi` | `anzian\w*` | 31 | 43 | **42** | 24.3% |
| `ambigui_da_disambiguare` | `vulnerabil\w*` | 26 | 44 | **38** | 22.0% |
| `disabilita` | `disabil\w*` | 26 | 47 | **29** | 16.8% |
| `fragilita` | `non autosufficien\w*` | 8 | 11 | **10** | 5.8% |
| `fragilita` | `fragil\w*` | 7 | 8 | **8** | 4.6% |
| `misure_per_tipo` | `\bsms\b` | 7 | 8 | **8** | 4.6% |
| `misure_per_tipo` | `(?:farmac|terapi|medicinal)\w*\s+salvavita` | 6 | 7 | **7** | 4.0% |
| `misure_per_tipo` | `elettromedical\w*` | 6 | 11 | **6** | 3.5% |
| `ambigui_da_disambiguare` | `accessibil\w*` | 5 | 6 | **5** | 2.9% |
| `tipo_uditiva` | `sord\w*` | 4 | 4 | **4** | 2.3% |
| `altri_gruppi` | `stranier\w*` | 3 | 4 | **3** | 1.7% |
| `fragilita` | `specifiche necessit\w*` | 1 | 2 | **2** | 1.2% |
| `misure_per_tipo` | `(?:segnal[ei]\b|segnalazion\w*|allarm\w*|avvisator\w*)\s+(?:luminos|visiv)\w*` | 2 | 2 | **2** | 1.2% |
| `tipo_motoria` | `(?:disabilit|difficolt|menomazion|minorazion|deficit)\w*\s+motor\w*` | 1 | 1 | **1** | 0.6% |
| `formati_accessibili` | `lingua dei segni` | 1 | 1 | **1** | 0.6% |
| `lessico_datato` | `sordomut\w*` | 1 | 1 | **1** | 0.6% |
| `disabilita` | `portator\w+\s+di\s+handicap` | 1 | 1 | **1** | 0.6% |
| `procedure` | `evacuazion\w* preventiv\w*` | 1 | 1 | **1** | 0.6% |
| `disabilita` | `diversamente abil\w*` | 1 | 1 | **1** | 0.6% |
| `accessibilita` | `barriere architettonich\w*` | 1 | 1 | **1** | 0.6% |
| `tipo_visiva` | `non\s+vedent\w*` | 1 | 1 | **1** | 0.6% |
| `misure_per_tipo` | `can[ei]\s+guida` | 1 | 1 | **1** | 0.6% |

⚠️ **La colonna `pagine` qui sopra non si somma.** Una pagina che contiene due termini compare in due righe: sommarle conta la stessa pagina due volte. La somma ingenua darebbe **173**.

**Pagine distinte da leggere: 62** — unione degli insiemi, contate una volta per file, sui soli gruppi che nominano persone.

Comprendendo anche formati accessibili, misure per tipo, procedure e barriere architettoniche: **84 pagine**. Resta fuori `ambigui_da_disambiguare`.


## I cinque tipi di disabilita, e se il piano da a ciascuno il suo canale

Le Indicazioni 2025 elencano i tipi in modo chiuso e, per ognuno, nominano la misura che gli serve. Sono due domande distinte: **il piano nomina il gruppo?** e **gli da il canale?** Un piano che scrive «disabili» e chiude la questione non puo fare ne una ne l altra.

Comuni con almeno un documento leggibile: **41**.

| Tipo (lessico della norma) | comuni che lo nominano | misura che la norma gli associa | ...sulla **stessa pagina** | ...da qualche parte nel comune |
|---|---|---|---|---|
| `motoria` | **1** | trasporto senza barriere, servizi igienici accessibili | **0** | 0 |
| `uditiva` | **4** | sms o avvisi testuali, segnale luminoso, LIS, sottotitoli | **0** | 0 |
| `visiva` | **1** | segnale sonoro riconoscibile, braille | **1** | 1 |
| `intellettiva` | **0** | easy to read, CAA, figure di prossimita | **0** | 0 |
| `sanitaria` | **0** | apparecchiature elettromedicali, farmaci salvavita, continuita terapeutica | **0** | 0 |

**Le due ultime colonne sono due domande diverse, e la differenza fra loro e un dato.** La penultima chiede che il gruppo e la misura compaiano **sulla stessa pagina**: e il legame piu debole verificabile senza leggere, e la norma lo richiede espressamente («*invio di sms o avvisi testuali ALLE PERSONE con disabilita uditiva/sorde*»). L ultima li accetta ovunque nel comune, ed e **inaffidabile all insu**: `sms` da solo compare su centinaia di pagine dei piani come allertamento generico alla cittadinanza, senza alcun rapporto con le persone sorde. **Nel paper va la colonna stretta**; l altra serve solo a misurare quanto si sarebbe gonfiato il risultato.

Entrambe restano conteggi di parole, non verifiche che la misura sia operativa: quello e il lavoro di codifica, con la scala del §6 del codebook di Fase 2.

### Quanti tipi nomina ciascun comune

| tipi nominati | comuni |
|---|---|
| 0 | 35 |
| 1 | 6 |

**35 comuni su 41 non nominano nemmeno un tipo.** Di questi, **20** usano solo il lessico generico (`disabil*`, `fragil*`) e **15** non nominano affatto la disabilita in questi termini. Nominare i tipi non e una raffinatezza lessicale: le misure che la norma prescrive sono **diverse per tipo**, e un piano che non distingue i gruppi non puo prescrivere misure distinte.

**Lessico datato:** 3 comuni su 41 usa almeno una fra «handicappati», «portatori di handicap», «invalidi», «sordomuti», «minorati», «diversamente abili». Il lessico e un indicatore in se (§5.6 del codebook di Fase 2): non misura la qualita della misura, misura l aggiornamento del documento.

