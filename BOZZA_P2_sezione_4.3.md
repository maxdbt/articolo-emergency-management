# Bozza del §4.3 — P2, presenza di misure per l'inclusione

**Stato al 29/12/2026.** Testo proposto per la sezione che nella bozza del coautore è ancora
vuota («per discutere bene questo sarebbe necessario espandere i dati»), insieme alla riga
corrispondente nelle conclusioni. Tutte le cifre vengono dalle 93 codifiche di Fase 2 in
`fase2/codifica_v07/` e sono ricontrollate una per una il 29/12/2026; quelle di sintesi stanno
anche nel registro di `scripts/cifre_prosa.py`, che le ricalcola a ogni esecuzione del cancello.
La colonna P2 della Tabella 1 si può ora riempire: si veda il §«Che cosa cambia nella Tabella 1».

---

## 4.3 P2 — Presenza di misure per l'inclusione nelle fasi di allertamento ed evacuazione

### Perché il criterio dichiarato non basta, e che cosa usiamo al suo posto

Il criterio con cui P2 era stato definito — *«Yes if inclusive measures are mentioned in the
plan»* — non discrimina. Applicato ai 93 piani valutabili darebbe **«Yes» a 87**, il 94%: quasi
tutti i piani, da qualche parte, nominano le persone con specifiche necessità. Un parametro che
assegna lo stesso valore a nove decimi dei casi non misura una differenza fra comuni: misura
soltanto che la parola esiste.

La ragione non è che i piani siano inclusivi, ma che *menzionare* è l'operazione meno costosa che
un piano possa compiere. Perciò la misura è stata graduata: non «c'è o non c'è», ma **a quale
profondità** il piano arriva. La scala, descritta per intero nel codebook di Fase 2, distingue
quattro gradini, uguali per ogni elemento misurato:

| | che cosa dice del piano |
|---|---|
| **0** | il piano è stato letto e per questa popolazione non c'è nulla su quel punto. Un capitolo generico dello stesso tema — esercitazioni che non nominano la disabilità — **non toglie lo 0**: resta registrato a parte come misura generica |
| **1** | il gruppo è nominato in relazione a quel punto, ma la misura non è operativa |
| **2** | la misura è operativa: nomina le persone come destinatarie, indica **chi** la esegue (un ufficio, una funzione con il suo responsabile, un ruolo: non «il Comune» né «il COC»), dice **come** si fa, ed è scritta all'indicativo presente e non come intenzione futura |
| **3** | come il 2, più un elemento che la rende verificabile: un termine datato, una periodicità, una risorsa quantificata o un indicatore |

La distanza fra 1 e 2 è il discriminante di tutta la sezione, ed è anche il punto in cui una misura
di questo tipo può rompersi: nella prima versione dello strumento, affidata a una definizione
discorsiva, tre codificatori indipendenti e ciechi concordavano sul confine 1/2 solo nel 30,6% dei
casi. La scala è stata riscritta come congiunzione di quattro test espliciti e la concordanza è
salita a **0,731**, con intervallo di Wilson al 95% **[0,615-0,823]** su 67 casi al confine: supera
la soglia dichiarata di 0,60, ma di poco, e l'intervallo va riportato accanto al coefficiente.
Resta che **circa un confine su quattro è opinabile**, e le cifre che seguono vanno lette con
quel margine.

Gli elementi misurati sono quelli che le Indicazioni operative stesse elencano: i **quattro
obiettivi** del §1 e i **nove requisiti operativi** dei §2-§4 (coordinamento locale, reti di
supporto, trattamento dei dati, censimento delle risorse, diffusione del piano, piano di
comunicazione, formazione ed esercitazioni, presidio di valutazione nelle aree di emergenza,
caregiver). Dove un limite nostro — non del comune — ha impedito la lettura, il codice è `nr` e
non vale zero: esce sia dal numeratore sia dal denominatore di ogni quota.

### Quanto sono inclusivi: la risposta in breve

**Poco, e in un modo molto preciso: i piani nominano, non organizzano.**

Su una scala da 0 a 3, il piano mediano italiano sta a **0,33**. Tradotto: su nove requisiti ne
nomina tre senza prevedere nulla di operativo su nessuno, e sugli altri sei non dice niente. Non è
un'approssimazione: diciotto piani stanno esattamente sulla mediana e in diciassette di essi la
composizione è proprio questa, tre requisiti nominati e zero organizzati. Il
piano migliore d'Italia, Ancona, sta a **1,33**; nessun piano arriva a 2 di media, e **nessun
piano su 93 raggiunge il codice 3 su alcun requisito** — nessuno, cioè, attacca a una misura per
le persone con specifiche necessità una scadenza, una periodicità, una risorsa o un indicatore.

Il salto dal nominare all'organizzare è dove quasi tutto si ferma:

- **87 piani su 93 (94%)** nominano le persone con specifiche necessità in relazione ad almeno un
  requisito;
- **24 piani su 93 (26%)** hanno almeno **una** misura operativa, su almeno uno dei nove;
- **6 piani** (Gorizia, Novara, Pistoia, Pordenone, Trieste, Udine) non contengono nulla su nessuno
  dei nove requisiti: indice 0,00.

Il piano medio contiene inoltre **3,9 misure generiche** che toccano un requisito senza nominare le
persone — un capitolo di esercitazioni, un paragrafo sulla comunicazione, un censimento di
strutture. È il materiale che un criterio di sola menzione avrebbe contato come inclusione, e che
la misura graduata tiene separato: il piano fa quella cosa, ma non la fa *per loro*.

### Dove si ferma, requisito per requisito

| requisito (§ del decreto) | 0 | 1 | 2 | 3 | n.r. | con misura operativa |
|---|---|---|---|---|---|---|
| coordinamento locale (2.1.2) | 15 | 63 | 13 | 0 | 2 | 14% |
| trattamento dei dati (2.2) | 9 | 74 | 7 | 0 | 3 | 8% |
| piano di comunicazione (3.1-3.2) | 54 | 31 | 6 | 0 | 2 | 7% |
| presidio di valutazione (4) | 63 | 23 | 5 | 0 | 2 | 5% |
| reti di supporto (2.1.3) | 62 | 26 | 4 | 0 | 1 | 4% |
| caregiver | 81 | 10 | 2 | 0 | 0 | 2% |
| diffusione del piano (2.4) | 81 | 9 | 1 | 0 | 2 | 1% |
| censimento delle risorse (2.3) | 39 | 46 | **0** | 0 | 8 | **0%** |
| formazione ed esercitazioni (2.5) | 80 | 11 | **0** | 0 | 2 | **0%** |

Tre risultati meritano di essere letti ad alta voce.

**Due requisiti non sono operativi in nessun comune d'Italia.** Il censimento delle risorse —
strutture sociosanitarie con capacità di accoglienza per persone con elevata intensità di
sostegno, alberghi e campeggi privi di barriere, mezzi di trasporto accessibili — compare in 46
piani ma non è mai organizzato: nessun piano dice chi lo tiene aggiornato e come. La formazione e
le esercitazioni stanno peggio: **80 piani su 93 non ne parlano affatto** in relazione alla
disabilità, 11 la nominano, nessuno la prevede come procedura. Chi dovrà soccorrere non è formato
a farlo da nessuna parte, e il piano non programma di formarlo.

**Il coordinamento locale esiste sulla carta ma quasi mai al completo.** È il requisito più
frequente — 76 piani su 93 lo nominano — e il decreto ne elenca la composizione in cinque voci,
fra cui le associazioni di rappresentanza delle persone con disabilità. Quante ne nomina il piano:
**20 piani nessuna, 16 una, 27 due, 26 tre, 3 quattro e un solo piano tutte e cinque** (La Spezia).
Il tavolo che dovrebbe mettere insieme sanità territoriale, servizi sociali, terzo settore,
rappresentanza e medici di base è, nella pianificazione italiana, un tavolo con metà dei posti
vuoti.

**Il caregiver è il grande assente.** Chi assiste quotidianamente la persona non compare in 81
piani su 93; due soli lo trattano in modo operativo.

### I quattro obiettivi del decreto

Gli obiettivi mostrano lo stesso profilo, con un'eccezione che conviene spiegare:

| obiettivo (§1) | 0 | 1 | 2 | n.r. | tradotto in procedura |
|---|---|---|---|---|---|
| applicabilità delle misure di tutela | 0 | 29 | 61 | 3 | **68%** |
| continuità dei protocolli terapeutici | 33 | 46 | 13 | 1 | 14% |
| sistemazione alloggiativa adeguata | 20 | 61 | 9 | 3 | 10% |
| accessibilità delle informazioni | 51 | 39 | **0** | 3 | **0%** |

L'unico obiettivo spesso tradotto in procedura è l'**applicabilità delle misure di tutela**: il 68%
dei piani dice chi raggiunge le persone non autosufficienti e come. È il minimo operativo del
soccorso — andare a prendere qualcuno — ed è anche l'unico punto in cui la pianificazione italiana
riconosce da tempo che esiste una popolazione non autonoma. Nessun piano è a 0 su questo obiettivo.

All'estremo opposto, l'**accessibilità delle informazioni** non è operativa in nessun comune: 51
piani non ne parlano, 39 la nominano, **zero** la organizzano. Questo risultato si salda con i
parametri P1b e P4 e dice la stessa cosa da tre angoli diversi: il documento che pianifica
l'inclusione non è accessibile, i materiali per informare non esistono, e il piano non prevede di
renderli accessibili. **62 piani su 93 traducono in procedura almeno un obiettivo; 31 nessuno; due
soli — Firenze e Verbania — ne traducono tre su quattro; nessuno tutti e quattro.**

### Prima e dopo le Indicazioni operative

Fra i 20 piani approvati dopo il 22 marzo 2025 l'indice ha mediana **0,50**, contro **0,33** nei 72
anteriori. La differenza va nella direzione attesa ma **non è dimostrata**: il test di
Mann-Whitney dà p = 0,058, appena sopra la soglia convenzionale. Con venti casi da un lato e
settantadue dall'altro è un indizio, non un effetto, e va scritto come tale — tanto più che il
gruppo «dopo» comprende piani adottati pochi mesi dopo l'atto, quando il recepimento non poteva
ancora essere avvenuto. Nessuno dei due requisiti a zero si sblocca nel gruppo recente: anche fra i
piani nuovi, la formazione non è mai una procedura. E **due dei sei piani che non contengono nulla
sono posteriori al decreto** (Novara e Udine): la data di approvazione, da sola, non garantisce
neppure una menzione.

### I limiti di questa misura

L'indice per comune è la **media dei codici dei nove requisiti**: un riassunto descrittivo, non una
scala validata. Somma gradini ordinali come se fossero distanze uguali, e pesa allo stesso modo
requisiti di peso diverso. Serve a ordinare i casi e a mostrare la forma della distribuzione, non a
dire che un comune a 0,67 sia «il doppio» di uno a 0,33; per questo accanto a ogni indice si
riporta **su quanti requisiti** è calcolato (nove per 80 piani, otto per otto, sette per quattro,
tre per uno).

Restano fuori i 16 capoluoghi senza un piano valutabile, e il perimetro è quello dichiarato nel
§3: il documento pubblicato online. Un comune può fare per le persone con specifiche necessità più
di quanto il suo piano scriva. La misura dice che cosa il piano **prevede**, non che cosa il comune
fa — ed è la stessa cosa che il decreto chiede, perché il piano è lo strumento con cui si
organizza il soccorso prima che serva.

---

## Che cosa cambia nella Tabella 1

La colonna P2, oggi vuota in tutte e 21 le righe, si può compilare con il criterio operativo
(«almeno una misura con soggetto e procedura su uno dei nove requisiti»), che è quello su cui la
sezione discute. Nel gruppo di analisi risultano **Yes** nove comuni su venti: Ancona,
Cagliari, Cuneo, Forlì, Genova, Imperia, La Spezia, Pescara e Rimini; più Trento, se classificato
come successivo al decreto. Gli altri undici — Belluno, Bergamo, Campobasso, Foggia, Frosinone,
Lucca, Novara, Rieti, Udine, Venezia e Vicenza — sono **No**. Va dichiarato in nota alla tabella che il criterio applicato non è quello del §3 («if
mentioned»), e perché: con il criterio dichiarato tutte le righe tranne una direbbero Yes.

## Riga per le conclusioni (§5)

> **P2** mostra che l'inclusione nei piani si ferma alla menzione: il 94% dei piani nomina le
> persone con specifiche necessità, ma solo il 26% prevede almeno una misura con un responsabile e
> una procedura, nessun piano organizza la formazione di chi dovrà soccorrerle, nessuno tiene
> aggiornato il censimento delle risorse accessibili e nessuno, su nessun requisito, fissa una
> scadenza o un indicatore. La pianificazione italiana sa che queste persone esistono; non ha
> ancora deciso chi se ne occupa.
