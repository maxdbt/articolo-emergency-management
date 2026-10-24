# Affidabilita della Fase 2 — doppia codifica cieca

**GENERATO** da `scripts/fase2_affidabilita.py`: non si modifica a mano.

Comuni confrontati: **1** (Lecco).

⚠️ Codificati da uno solo e quindi esclusi: primo codificatore ['Ancona', 'Ascoli Piceno', 'Avellino', 'Fermo', 'Genova', 'La Spezia', 'Napoli', 'Pesaro', 'Trieste']; secondo nessuno.

> ⚠️ **Perche tre coefficienti e non il solo kappa.** Il kappa di Cohen stima la concordanza attesa dai marginali dei due codificatori: quando
> un codificatore usa una sola categoria su tutti i casi, la concordanza attesa coincide con quella osservata e il kappa collassa a 0
> **qualunque sia l'accordo reale**. Su questi dati non e' un'ipotesi: nel pilota `ob_applicabilita_misure` vale 2 in nove casi su nove
> per il primo codificatore. Si riportano quindi anche **AC1 di Gwet** e **Brennan-Prediger**, costruiti per resistere alla prevalenza
> estrema, e la colonna `deg.` segnala i marginali degeneri, dove il kappa **non va letto**.

## Obiettivi — scala 0-3, pesi quadratici

| Variabile | n | accordo | esatto | Cohen | Gwet AC1 | Brennan-Prediger | deg. | Lettura |
|---|---|---|---|---|---|---|---|---|
| `ob_accessibilita_informazioni` | 0 | - | - | - | - | - |  | non definito |
| `ob_applicabilita_misure` | 0 | - | - | - | - | - |  | non definito |
| `ob_sistemazione_alloggiativa` | 0 | - | - | - | - | - |  | non definito |
| `ob_continuita_terapeutica` | 0 | - | - | - | - | - |  | non definito |
| **tutte insieme** | **0** | **-** | **-** | - | **-** | - |  | non definito |

## Requisiti — scala 0-3, pesi quadratici

| Variabile | n | accordo | esatto | Cohen | Gwet AC1 | Brennan-Prediger | deg. | Lettura |
|---|---|---|---|---|---|---|---|---|
| `req_coordinamento` | 0 | - | - | - | - | - |  | non definito |
| `req_reti_supporto` | 0 | - | - | - | - | - |  | non definito |
| `req_dati` | 0 | - | - | - | - | - |  | non definito |
| `req_censimento_risorse` | 0 | - | - | - | - | - |  | non definito |
| `req_informazione_sul_piano` | 0 | - | - | - | - | - |  | non definito |
| `req_piano_comunicazione` | 0 | - | - | - | - | - |  | non definito |
| `req_formazione_esercitazioni` | 0 | - | - | - | - | - |  | non definito |
| `req_valutazione_necessita` | 0 | - | - | - | - | - |  | non definito |
| **tutte insieme** | **0** | **-** | **-** | - | **-** | - |  | non definito |

## Tipi_disabilita — scala 0-3, pesi quadratici

| Variabile | n | accordo | esatto | Cohen | Gwet AC1 | Brennan-Prediger | deg. | Lettura |
|---|---|---|---|---|---|---|---|---|
| `tipo_motoria` | 0 | - | - | - | - | - |  | non definito |
| `tipo_uditiva` | 0 | - | - | - | - | - |  | non definito |
| `tipo_visiva` | 0 | - | - | - | - | - |  | non definito |
| `tipo_intellettiva` | 0 | - | - | - | - | - |  | non definito |
| `tipo_sanitaria` | 0 | - | - | - | - | - |  | non definito |
| **tutte insieme** | **0** | **-** | **-** | - | **-** | - |  | non definito |

## Formati accessibili — nominale

| Variabile | n | accordo | Cohen | Gwet AC1 | Brennan-Prediger | deg. |
|---|---|---|---|---|---|---|
| `fmt_lis` | 1 | 1,000 | - | 1,000 | 1,000 | entrambe |
| `fmt_sottotitoli` | 1 | 1,000 | - | 1,000 | 1,000 | entrambe |
| `fmt_caa` | 1 | 1,000 | - | 1,000 | 1,000 | entrambe |
| `fmt_easy_to_read` | 1 | 1,000 | - | 1,000 | 1,000 | entrambe |
| `fmt_braille` | 1 | 1,000 | - | 1,000 | 1,000 | entrambe |
| `fmt_lingua_straniera` | 1 | 1,000 | - | 1,000 | 1,000 | entrambe |
| `fmt_pittogrammi` | 1 | 1,000 | - | 1,000 | 1,000 | entrambe |
| `fmt_segnale_sonoro` | 1 | 1,000 | - | 1,000 | 1,000 | entrambe |
| **tutti insieme** | **8** | **1,000** | - | **1,000** | 1,000 | entrambe |

## ⚠️ Il confine fra 1 e 2, isolato

*Il §6 del codebook dice che questo gradino «e il discriminante del paper»: separa il requisito nominato come principio da quello con un
*soggetto responsabile e una procedura. Un coefficiente su tutta la scala lo nasconde, perche gli zeri concordi lo diluiscono.*

Nessun caso con 1 o 2: il confronto non e esercitabile.

## Tutti i disaccordi, da arbitrare

Nessun disaccordo.

