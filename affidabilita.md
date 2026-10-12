# Affidabilita della codifica — Fase 1

> 🔒 **SNAPSHOT PRE-ARBITRAGGIO, CONGELATO. Non rigenerare questo file.**
>
> I coefficienti qui riportati sono calcolati sulle **due codifiche indipendenti**, prima
> che l'arbitraggio del 12/10/2026 intervenisse sui disaccordi. **Sono l'unica misura di
> affidabilita valida.**
>
> Rieseguire `scripts/affidabilita.py` **dopo** l'arbitraggio produce numeri privi di
> significato, perche l'arbitraggio ha spostato la prima codifica verso la seconda su 3
> dei 7 disaccordi: i coefficienti misurerebbero allora la nostra riconciliazione, non la
> concordanza fra codificatori. A riprova, dopo l'arbitraggio `piano_presente` passa a
> 1,000 — accordo per costruzione, non affidabilita.
>
> L'esito dell'arbitraggio sta in `log/arbitraggio.md`; le regole che ne sono derivate nel
> §8 del codebook (v1.12).

Doppia codifica cieca su **12 comuni**, campione interim estratto con seme fisso **20261010** dai comuni gia codificati (`log/campione_interim.md`).
Soglia di accettabilita adottata: **0,70**.

> ⚠️ **Due avvertenze da leggere prima dei numeri.**
>
> **1. Il kappa di Cohen e inutilizzabile su tre delle quattro variabili nominali di questo campione**, e non per un difetto dei dati. Il kappa stima la concordanza attesa per caso dai marginali dei due codificatori; quando un codificatore assegna la stessa categoria a **tutti** i casi, la concordanza attesa diventa uguale a quella osservata e il coefficiente collassa a 0 qualunque sia l'accordo reale. E il **paradosso di Cohen**. Qui la prima codifica assegna lo stesso valore a tutti e 12 i comuni su `piano_presente`, `coordinamento_locale` e `censimento_persone`: l'accordo osservato e il **92%**, il kappa **0,000**. Si riportano quindi anche **AC1 di Gwet** e **Brennan-Prediger**, costruiti per resistere alla prevalenza estrema, e la concordanza osservata grezza.
>
> **2. La cecita di questo campione e parziale, per un difetto di disegno.** Il protocollo impone al secondo codificatore di leggere integralmente il codebook, ma il codebook documenta i propri casi d'origine e nomina **11 dei 12 comuni** del campione, in alcuni casi col codice assegnato. I coefficienti sono quindi **gonfiati verso l'alto** in misura disomogenea. Dettaglio e rimedio in `log/arbitraggio.md`.

## Coefficienti

| Variabile | Tipo | n | accordo | Cohen | Gwet AC1 | Brennan-Prediger | Lettura |
|---|---|---|---|---|---|---|---|
| `piano_presente` | nominale | 12 | 0.917 | 0.000 | 0.909 | 0.833 | **paradosso di Cohen**: marginale della prima codifica costante, kappa non informativo - leggere AC1 e BP |
| `materiali_comunicativi` | nominale | 12 | 0.750 | 0.636 | 0.626 | 0.625 | discreto, SOTTO SOGLIA |
| `coordinamento_locale` | nominale | 12 | 0.917 | 0.000 | 0.909 | 0.833 | **paradosso di Cohen**: marginale della prima codifica costante, kappa non informativo - leggere AC1 e BP |
| `censimento_persone` | nominale | 12 | 0.917 | 0.000 | 0.909 | 0.833 | **paradosso di Cohen**: marginale della prima codifica costante, kappa non informativo - leggere AC1 e BP |
| `coinvolgimento_disabili` | ordinale 0-3 (pesi quadratici) | 12 | 1.000 | — | 1.000 | 1.000 | concordanza totale su un unico valore: nessuna varianza da spiegare, kappa non definito |
| `coinvolgimento_binario` | derivata | 12 | 1.000 | — | 1.000 | 1.000 | concordanza totale su un unico valore: nessuna varianza da spiegare, kappa non definito |
| `piano_anno` | anno (concordanza esatta) | 12 | 0.833 | — | — | — | 10/12 identici |

## Disaccordi da riconciliare

- **Milano** (015146): `piano_presente`: scout=**si** / doppia=**nr**
- **Venezia** (027042): `materiali_comunicativi`: scout=**si** / doppia=**no**; `censimento_persone`: scout=**nr** / doppia=**si**
- **Pesaro** (041044): `materiali_comunicativi`: scout=**nr** / doppia=**no**
- **Perugia** (054039): `piano_anno`: scout=**2024** / doppia=**s.d.**
- **Salerno** (065116): `materiali_comunicativi`: scout=**nr** / doppia=**no**
- **Catanzaro** (079023): `piano_anno`: scout=**2014** / doppia=**s.d.**
- **Palermo** (082053): `coordinamento_locale`: scout=**nr** / doppia=**parziale**

Comuni con almeno un disaccordo: **7 su 12**.

## Riconciliazione

Ogni disaccordo va arbitrato e la regola di decisione emersa va aggiunta
al §1 del `codebook.md`, con incremento di versione. Se un kappa resta
sotto 0,70, la variabile va ricodificata su tutto il campione dopo aver
chiarito la regola, non semplicemente riportata con la sua debolezza.
