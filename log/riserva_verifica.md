# Riserva di verifica — i comuni che il codebook non citera' mai

*Decisa il 20/10/2026. Non e' un elenco di comuni speciali: e' la condizione
perche' fra sei mesi si possa ancora misurare la chiarezza del codebook in cieco.*

## Perche'

Il codebook cita il **caso d'origine** di ogni regola — e' la sua forza, perche' rende
ogni regola contestabile. Ma ogni caso nominato **toglie un comune** da quelli su cui la
chiarezza si puo' misurare in cieco: il bacino dei non nominati era **58** quando il
RUNBOOK lo scrisse, **38** alla v1.25, e l'arbitraggio delle 27 ambiguita' sta per
nominare i **12** comuni appena doppia-codificati, portandolo a **26**.

Di questo passo la prossima verifica di affidabilita' non avra' un campione cieco da
cui attingere, e la misura piu' importante sullo strumento diventera' impossibile
proprio perche' lo strumento e' migliorato. La riserva rompe il circolo.

## La regola

⚠️ **I 16 comuni elencati qui sotto non compaiono per nome in `codebook.md`, mai.**

Non significa che non possano essere casi d'origine: significa che, quando lo sono, il
codebook **descrive il caso senza nominarlo** e il nome vive soltanto in
`log/arbitraggio.md`, che il prompt del secondo codificatore vieta di leggere. Una
regola resta cosi' contestabile da un revisore — che `log/` puo' leggerlo — senza
bruciare il comune per le verifiche future.

**Il vincolo e' verificato, non promesso:** `scripts/coerenza.py` controlla a ogni
esecuzione che nessun nome della riserva compaia nel codebook, e **fallisce con un
errore** se accade. Un impegno metodologico che nessuno controlla dura quanto la
memoria di chi lo ha preso.

## Come e' stata estratta

A caso, con seme dichiarato **20261020**, dal bacino dei comuni non nominati dal codebook
alla v1.25 (38), **meno i 12 appena doppia-codificati**, che l'arbitraggio nominera':
restavano **26** disponibili, se ne riservano **16**.

A caso e non a mano: una riserva scelta da chi conosce i dati sarebbe una riserva
comoda, e la sua rappresentativita' non sarebbe difendibile.

## I 16 comuni riservati

| id_comune | comune |
|---|---|
| `033032` | Piacenza |
| `036023` | Modena |
| `039014` | Ravenna |
| `040012` | Forlì |
| `045010` | Massa |
| `050026` | Pisa |
| `056059` | Viterbo |
| `060038` | Frosinone |
| `067041` | Teramo |
| `070006` | Campobasso |
| `075035` | Lecce |
| `077014` | Matera |
| `081021` | Trapani |
| `101010` | Crotone |
| `110001` | Andria |
| `110009` | Trani |

## I 10 che restano citabili fra i non nominati

*Per trasparenza: sono i comuni ancora liberi e non riservati. Citarli ha un costo —
li toglie dal bacino — e va fatto sapendolo.*

Reggio nell'Emilia (035033), Rieti (057059), Imperia (008031), Lecco (097042), Mantova (020030), Barletta (110002), Brindisi (074001), Arezzo (051002), Lucca (046017), Siena (052032)
