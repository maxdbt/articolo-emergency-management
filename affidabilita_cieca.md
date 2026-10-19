# Affidabilita della codifica — Fase 1

Tornata: **campione cieco estratto dal bacino dei comuni che il codebook non nomina**.
Doppia codifica cieca su **10 comuni**.
Campione estratto con seme **20261019** dal bacino dei **38 comuni che il codebook NON nomina** (su 109; ne nomina 71). Bacino completo e campione in `log/campione_doppia_codifica.txt`, rifacibile. Primi codificatori: Sonnet; secondi codificatori: Opus — un coefficiente fra due istanze dello stesso modello misurerebbe il bias condiviso, non la chiarezza del codebook.
Soglia di accettabilita adottata: **0,70**.

> ⚠️ **Due avvertenze da leggere prima dei numeri.**
>
> **1. Il kappa di Cohen non e affidabile quando un marginale e costante**, e non per un difetto dei dati. Il kappa stima la concordanza attesa per caso dai marginali dei due codificatori; quando un codificatore assegna la stessa categoria a **tutti** i casi, la concordanza attesa diventa uguale a quella osservata e il coefficiente collassa a 0 qualunque sia l'accordo reale. E il **paradosso di Cohen**. Si riportano percio sempre anche **AC1 di Gwet** e **Brennan-Prediger**, costruiti per resistere alla prevalenza estrema, e la concordanza osservata grezza.
>
> In questa tornata il marginale e costante su **3 variabili su 5**: `coordinamento_locale` (accordo 100%, kappa non definito), `censimento_persone` (accordo 100%, kappa non definito), `coinvolgimento_disabili` (accordo 90%, kappa 0.000). Su quelle il kappa **non va letto**.
>
> **2. La cecita di questo campione e PIENA**, ed e il motivo per cui esiste questa tornata. Nessuno dei 10 comuni e nominato dal codebook, verificato al momento del calcolo. La prima tornata aveva il difetto opposto — il codebook nominava 11 dei suoi 12 comuni — e i suoi coefficienti erano gonfiati verso l'alto.
>
> ⚠️ **Tensione strutturale da dichiarare nel paper:** il bacino si restringe a ogni versione del codebook, perche ogni regola nuova cita il suo caso d'origine. Era 58 comuni quando il RUNBOOK lo scrisse, e **38** alla v1.25. Il codebook diventa piu chiaro nominando casi, e ogni caso nominato toglie un comune da quelli su cui la chiarezza si puo misurare in cieco.
>
> ⚠️ **n = 10 e un campione sottile.** Con cosi pochi casi l'intervallo di confidenza di un coefficiente e largo e un solo disaccordo lo sposta di molto: serve a decidere se ricodificare, non a essere citato come se fosse stabile.

## Coefficienti

| Variabile | Tipo | n | accordo | Cohen | Gwet AC1 | Brennan-Prediger | Lettura |
|---|---|---|---|---|---|---|---|
| `piano_presente` | nominale | 10 | 1.000 | 1.000 | 1.000 | 1.000 | molto buono |
| `materiali_comunicativi` | nominale | 10 | 0.700 | 0.483 | 0.583 | 0.550 | moderato |
| `coordinamento_locale` | nominale | 10 | 1.000 | — | 1.000 | 1.000 | concordanza totale su un unico valore: nessuna varianza da spiegare, kappa non definito |
| `censimento_persone` | nominale | 10 | 1.000 | — | 1.000 | 1.000 | concordanza totale su un unico valore: nessuna varianza da spiegare, kappa non definito |
| `coinvolgimento_disabili` | ordinale 0-3 (pesi quadratici) | 10 | 0.956 | -0.000 | 0.954 | 0.941 | **paradosso di Cohen**: marginale della prima codifica costante, kappa non informativo - leggere AC1 e BP |
| `coinvolgimento_binario` | derivata | 10 | 0.900 | 0.000 | 0.890 | 0.800 | **paradosso di Cohen**: marginale della prima codifica costante, kappa non informativo - leggere AC1 e BP |
| `piano_anno` | anno (concordanza esatta) | 10 | 1.000 | — | — | — | 10/10 identici |

## Disaccordi da riconciliare

- **La Spezia** (011015): `materiali_comunicativi`: scout=**nr** / doppia=**si**
- **Brescia** (017029): `materiali_comunicativi`: scout=**si** / doppia=**no**
- **Chieti** (069022): `materiali_comunicativi`: scout=**nr** / doppia=**no**
- **Reggio di Calabria** (080063): `coinvolgimento_disabili`: scout=**0** / doppia=**2**

Comuni con almeno un disaccordo: **4 su 10**.

## Riconciliazione

Ogni disaccordo va arbitrato e la regola di decisione emersa va aggiunta
al §1 del `codebook.md`, con incremento di versione. Se un kappa resta
sotto 0,70, la variabile va ricodificata su tutto il campione dopo aver
chiarito la regola, non semplicemente riportata con la sua debolezza.
