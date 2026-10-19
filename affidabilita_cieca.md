# Affidabilita della codifica — Fase 1

> ⚠️ **SNAPSHOT PRE-ARBITRAGGIO — congelato il 20/10/2026.**
> I coefficienti qui sotto misurano la concordanza fra due codificatori **prima** che i
> disaccordi fossero riconciliati. Dopo l'arbitraggio la prima codifica si sposta verso la
> seconda dove la seconda ha ragione: **ricalcolare da quel momento misurerebbe la nostra
> riconciliazione, non la concordanza**, e produrrebbe un accordo alto per costruzione.
> Questo file non va rigenerato. `scripts/affidabilita.py` lo protegge da sé.

Tornata: **campione cieco estratto dal bacino dei comuni che il codebook non nomina**.
Doppia codifica cieca su **12 comuni**.
Campione estratto con seme **20261019** dal bacino dei **38 comuni che il codebook NON nomina** (su 109; ne nomina 71). Bacino completo e campione in `log/campione_doppia_codifica.txt`, rifacibile. Primi codificatori: Sonnet; secondi codificatori: Opus — un coefficiente fra due istanze dello stesso modello misurerebbe il bias condiviso, non la chiarezza del codebook.
Soglia di accettabilita adottata: **0,70**.

> ⚠️ **Due avvertenze da leggere prima dei numeri.**
>
> **1. Il kappa di Cohen non e affidabile quando un marginale e costante**, e non per un difetto dei dati. Il kappa stima la concordanza attesa per caso dai marginali dei due codificatori; quando un codificatore assegna la stessa categoria a **tutti** i casi, la concordanza attesa diventa uguale a quella osservata e il coefficiente collassa a 0 qualunque sia l'accordo reale. E il **paradosso di Cohen**. Si riportano percio sempre anche **AC1 di Gwet** e **Brennan-Prediger**, costruiti per resistere alla prevalenza estrema, e la concordanza osservata grezza.
>
> In questa tornata il marginale e costante su **3 variabili su 5**: `coordinamento_locale` (accordo 100%, kappa non definito), `censimento_persone` (accordo 100%, kappa non definito), `coinvolgimento_disabili` (accordo 92%, kappa 0.000). Su quelle il kappa **non va letto**.
>
> **2. La cecita di questo campione e PIENA**, ed e il motivo per cui esiste questa tornata. Nessuno dei 12 comuni e nominato dal codebook, verificato al momento del calcolo. La prima tornata aveva il difetto opposto — il codebook nominava 11 dei suoi 12 comuni — e i suoi coefficienti erano gonfiati verso l'alto.
>
> ⚠️ **Tensione strutturale da dichiarare nel paper:** il bacino si restringe a ogni versione del codebook, perche ogni regola nuova cita il suo caso d'origine. Era 58 comuni quando il RUNBOOK lo scrisse, e **38** alla v1.25. Il codebook diventa piu chiaro nominando casi, e ogni caso nominato toglie un comune da quelli su cui la chiarezza si puo misurare in cieco.
>
> ⚠️ **n = 12 e un campione sottile.** Con cosi pochi casi l'intervallo di confidenza di un coefficiente e largo e un solo disaccordo lo sposta di molto: serve a decidere se ricodificare, non a essere citato come se fosse stabile.

## Coefficienti

| Variabile | Tipo | n | accordo | Cohen | Gwet AC1 | Brennan-Prediger | Lettura |
|---|---|---|---|---|---|---|---|
| `piano_presente` | nominale | 12 | 1.000 | 1.000 | 1.000 | 1.000 | molto buono |
| `materiali_comunicativi` | nominale | 12 | 0.667 | 0.429 | 0.533 | 0.500 | moderato |
| `coordinamento_locale` | nominale | 12 | 1.000 | — | 1.000 | 1.000 | concordanza totale su un unico valore: nessuna varianza da spiegare, kappa non definito |
| `censimento_persone` | nominale | 12 | 1.000 | — | 1.000 | 1.000 | concordanza totale su un unico valore: nessuna varianza da spiegare, kappa non definito |
| `coinvolgimento_disabili` | ordinale 0-3 (pesi quadratici) | 12 | 0.963 | 0.000 | 0.962 | 0.951 | **paradosso di Cohen**: marginale della prima codifica costante, kappa non informativo - leggere AC1 e BP |
| `coinvolgimento_binario` | derivata | 12 | 0.917 | 0.000 | 0.909 | 0.833 | **paradosso di Cohen**: marginale della prima codifica costante, kappa non informativo - leggere AC1 e BP |
| `piano_anno` | anno (concordanza esatta) | 12 | 1.000 | — | — | — | 12/12 identici |

## Disaccordi da riconciliare

- **La Spezia** (011015): `materiali_comunicativi`: scout=**nr** / doppia=**si**
- **Brescia** (017029): `materiali_comunicativi`: scout=**si** / doppia=**no**
- **Terni** (055032): `materiali_comunicativi`: scout=**no** / doppia=**si**
- **Chieti** (069022): `materiali_comunicativi`: scout=**nr** / doppia=**no**
- **Reggio di Calabria** (080063): `coinvolgimento_disabili`: scout=**0** / doppia=**2**

Comuni con almeno un disaccordo: **5 su 12**.

## Riconciliazione

Ogni disaccordo va arbitrato e la regola di decisione emersa va aggiunta
al §1 del `codebook.md`, con incremento di versione. Se un kappa resta
sotto 0,70, la variabile va ricodificata su tutto il campione dopo aver
chiarito la regola, non semplicemente riportata con la sua debolezza.

---

## Dichiarazione sulla cecità

La cecità rispetto alla **prima codifica** regge: nessuno dei tre secondi codificatori ha
aperto, cercato o elencato `raccolta/`, `censimento_fase1.csv`, `verifica/`, `fase2/`,
`piani/`, `materiali/`, `snapshot/`, il resto di `log/` oltre al prompt autorizzato, né la
cronologia git. È la condizione che rende i coefficienti interpretabili, ed è soddisfatta.

⚠️ **Tutti e tre hanno però dichiarato spontaneamente di aver elencato `verifica_cieca/`**
durante la validazione finale del proprio lavoro, vedendo così i record di **seconda**
codifica scritti dagli altri agenti su altri comuni. Entrambi hanno precisato che i propri
file erano già scritti e chiusi, e che nessuno dei propri comuni compariva con un altro
`coder`. **I coefficienti non ne sono toccati**: si calcolano fra prima e seconda codifica,
e ciò che è stato visto erano seconde codifiche di comuni diversi.

**La responsabilità è dell'incarico, non dei codificatori.** Il prompt chiede di scrivere in
una cartella condivisa e di validare il proprio lavoro, e non dice di non elencarla: due
codificatori indipendenti che fanno la stessa cosa non è una coincidenza, è un difetto di
disegno. Che l'abbiano dichiarato invece di tacerlo è il comportamento che il protocollo
chiede.

⚠️ **Un elemento da pesare, segnalato da uno di loro:** avendo visto sette record con i
marginali schiacciati su `coinvolgimento = 0`, `coordinamento = nr` e `censimento = nr`, la
sua percezione della distribuzione potrebbe esserne stata ancorata. Non tocca i suoi valori,
già scritti; su un dataset dove il paradosso di Cohen è già un problema, va detto.

**Da correggere prima della prossima tornata:** il prompt del secondo codificatore deve
imporre di validare i propri file **per nome** e di non elencare la cartella condivisa.
