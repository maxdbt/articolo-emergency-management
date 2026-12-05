# Fase 2, primi risultati: i tipi di disabilità, i formati accessibili, l'accessibilità dei documenti

> ## ⚠️ STORICO — nessuna cifra di questo file va citata
>
> **Marcato storico il 05/12/2026**, su decisione dell'utente. Il file fotografa il 19/10/2026,
> quando il corpus era di **72 comuni su 109** e lo Stadio 4 non aveva ancora scaricato 25 piani
> esistenti: le sue cifre le dichiara non pubblicabili da sé (§ «Il perimetro»), e il riscarico
> che chiedeva è stato fatto. Resta in repository come diario metodologico: è qui che sono nate
> la regola «il denominatore massimo è 91, non 97» e le voci 11-12 e 16-23 di
> `log/difetti_strumenti.md`.
>
> **Dove stanno adesso le cifre valide:**
>
> | che cosa | fonte attuale |
> |---|---|
> | accessibilità tecnica dei file del piano (§3) | `fase2/accessibilita.csv`, generato da `scripts/fase2_accessibilita.py`; aggregata in `TABELLA_comuni.*` e nella sintesi esecutiva: 97 comuni con file PDF, 76 con tutti i file leggibili, 23 tutti taggati, 43 nessuno |
> | tipi di disabilità nominati e formati prescritti dal piano (§1, §2) | `fase2/RISULTATI_fase2_v07.md`, generato da `scripts/fase2_risultati_v07.py`, sul censimento di 98 comuni (92 eleggibili). I campi `tipo_*` sono codificati e, per decisione del 27/11, **non analizzati nel paper** |
> | quadro d'insieme | `SINTESI_esecutiva_completa.md` |
>
> Il §4 («il lavoro che resta») e il § finale («che cosa va fatto prima di pubblicare queste cifre»)
> sono **esauditi**: la Fase 2 è chiusa dal 04/12. Verbale in
> `consegne/sessione_verifica_convergenza.md`.

Misurato il 19/10/2026 da `scripts/fase2_accessibilita.py` su `piani/`. **Nessun giudizio
umano**: sono misure sulla struttura dei file e conteggi di occorrenze su testo estratto.

Lo strumento passa il cancello di `scripts/fase2_autotest.py` (77 pattern, 77 frasi positive,
14 trappole, 3 casi di sillabazione). Le versioni precedenti di questo documento contenevano
cifre poi risultate difettose: la storia è nelle voci 16-23 di `log/difetti_strumenti.md`, e
quelle cifre **non vanno più citate**.

---

## ⚠️ Il perimetro, che va dichiarato prima di ogni cifra

| | n |
|---|---|
| File esaminati | 459 |
| Documenti leggibili | **402** |
| File senza contenuto utilizzabile (gusci di SPA, viewer, pagine di servizio) | 57 |
| **Comuni con almeno un documento leggibile** | **72 su 109** |

**I 37 comuni mancanti non sono un risultato sui comuni.** Dodici non hanno un piano
reperibile (Fase 1); **venticinque hanno il piano ma il nostro scarico non lo ha preso** —
Agrigento, Alessandria, Ancona, Bari, Barletta, Caltanissetta, Cosenza, Enna, Firenze,
Foggia, Imperia, L'Aquila, La Spezia, Lecce, Macerata, Novara, Pescara, Potenza, Reggio
nell'Emilia, Rieti, Rimini, Salerno, Taranto, Torino, Vibo Valentia. È il difetto dello
Stadio 4 registrato nelle voci 11-12 di `log/difetti_strumenti.md`, e **va corretto prima di
pubblicare qualunque percentuale**.

Tutte le cifre che seguono valgono su **72 comuni**, non su 109, e sono da rifare dopo il
riscarico. **Il denominatore massimo raggiungibile è 91, non 97** (correzione del 19/10): dei
25 mancanti, sei sono `attestato_non_pubblicato` — Agrigento, Caltanissetta, Cosenza, Enna,
Pescara, Salerno — dove il piano esiste con numero e data dell'atto ma il comune non lo
pubblica, quindi non c'è nulla da scaricare. Più i 12 senza piano reperibile, **18 capoluoghi
su 109 restano fuori per costruzione, ed è un risultato della Fase 1, non un buco del nostro
lavoro**: il 16,5% dei capoluoghi non rende leggibile online un piano di emergenza.

---

## 1. Il risultato principale: i gruppi sono nominati, i canali no

Le Indicazioni 2025 elencano i tipi di disabilità **in modo chiuso**, due volte (§2.1 fra le
condizioni da considerare, §2.2 fra le informazioni da acquisire), e **a ciascun tipo
attaccano la misura che gli serve**. Sono due domande distinte, e la differenza fra le
risposte è il reperto:

| Tipo (lessico della norma) | comuni che lo nominano | misura che la norma gli associa | …sulla **stessa pagina** |
|---|---|---|---|
| motoria | 24 | trasporto senza barriere, servizi igienici accessibili | **2** |
| uditiva | 20 | sms o avvisi testuali, segnale luminoso, LIS, sottotitoli | **1** |
| visiva | 12 | segnale sonoro riconoscibile, braille | **3** |
| intellettiva | 16 | easy to read, CAA, figure di prossimità | **1** |
| supporto sanitario | 17 | elettromedicali, farmaci salvavita, continuità terapeutica | **4** |

**Venti comuni nominano le persone sorde. Uno solo** nomina, nella stessa pagina, un canale
che le raggiunga. **Sedici nominano la disabilità intellettiva o cognitiva. Uno solo** nomina
easy-to-read, CAA o figure di prossimità.

⚠️ **Perché «stessa pagina» e non «stesso comune».** La norma dice «*invio di sms o avvisi
testuali **alle persone** con disabilità uditiva/sorde*»: la misura conta se è legata al
gruppo. Accettando la compresenza ovunque nel comune, il gruppo uditivo passerebbe da **1 a
17** — ma `sms` compare su centinaia di pagine come allertamento generico alla cittadinanza,
senza alcun rapporto con le persone sorde. La colonna larga misura solo **quanto il risultato
si gonfierebbe** (voce 19 dei difetti). Nel paper va la colonna stretta.

### Un terzo dei comuni non distingue affatto i gruppi

| tipi nominati | comuni |
|---|---|
| 0 | **28** |
| 1 | 19 |
| 2 | 13 |
| 3-5 | 12 |

**Ventotto comuni su 72 non nominano nemmeno un tipo.** Diciannove si fermano al lessico
generico («disabili», «fragili»); nove non nominano affatto la disabilità in questi termini.

**Non è una raffinatezza lessicale.** Le misure che la norma prescrive **sono diverse per
tipo** — sms per chi non sente, segnale sonoro per chi non vede, easy-to-read per chi ha una
disabilità intellettiva. Un piano che non distingue i gruppi **non può** prescrivere misure
distinte: è la differenza fra recepire la norma e citarla.

**Lessico datato:** 29 comuni su 72 usano almeno una fra «handicappati», «portatori di
handicap», «invalidi», «sordomuti», «minorati», «diversamente abili». Misura l'aggiornamento
del documento, non la qualità delle misure, e **non va usato per abbassare un codice**.

## 2. I formati accessibili nominati dalla norma

| Formato | occorrenze | comuni |
|---|---|---|
| **LIS** / lingua dei segni | 2 | Roma, Trento |
| **braille** | 2 | Padova, Trento |
| **easy-to-read** | 1 | Bergamo |
| **sottotitoli** | 1 | Trapani *(piano del 2006)* |
| **CAA** / comunicazione aumentativa | **0** | — |
| pittogrammi | 35 | 9 comuni |

Le Indicazioni prescrivono espressamente «*impiego di interpreti in Lingua dei segni-LIS/LIS
tattile; utilizzo della CAA […] e del linguaggio "Easy to read"*». Il formato che la norma
nomina per primo compare due volte in tutto il corpus; quello che nomina per secondo, mai.

⚠️ *I 35 «pittogrammi» sono quasi certamente legende cartografiche — compaiono in relazioni
generali e modelli di intervento — ma **non è stato verificato aprendo le pagine**.*

⚠️ **È un limite inferiore, per tre ragioni dichiarate:** è un conteggio di parole, e un piano
può prevedere l'interpretariato senza usare l'acronimo; i 23 documenti che sono scansioni
sono invisibili al conteggio perché il loro testo non esiste; e 25 comuni non sono nel
corpus.

## 3. L'accessibilità del documento che pianifica l'inclusione

| Misura | n | % dei 402 leggibili |
|---|---|---|
| struttura di tag (`/StructTreeRoot`) | 206 | 51% |
| lingua dichiarata (`/Lang`) | 216 | 54% |
| titolo nei metadati | 140 | **35%** |
| testo estraibile | 368 | 92% |
| **scansione senza testo** | **23** | **6%** |

Peso mediano 1,6 MB, massimo **39 MB**. Pagine: mediana 25, massimo **704**.

**Il dato che regge meglio è quello per comune:** dei 72 comuni, **54 non hanno nemmeno un
documento** che soddisfi i tre minimi insieme (tag, lingua e titolo). **Cinque** li
soddisfano su tutti i propri documenti.

⚠️ **Il 51% di «taggati» non significa 51% accessibili.** La `/StructTreeRoot` è condizione
necessaria e non sufficiente: Word e LibreOffice la inseriscono da sé. La quota è uniforme
fra documenti di 5 e di 700 pagine, il che indica che misura **quale software ha generato il
file**. Per affermare qualcosa sull'accessibilità vera servono ordine di lettura, testo
alternativo, marcatura delle tabelle — vedi `bibliografia/comunicazione_e_accessibilita.md`.

### Le 23 scansioni: undici comuni, e un caso che vale da solo

**L'intero piano di Avellino è una scansione**: otto documenti, 257 pagine, zero testo. Una
persona che usa un lettore di schermo non ne ricava nulla — nemmeno il titolo. Seguono Fermo
(fra cui il «Manuale norme comportamentali», cioè proprio il documento divulgativo), Caserta,
Ferrara e altri sette.

Non è un difetto di forma: **l'art. 1 par. 4 della direttiva UE 2016/2102 non esenta i
documenti anteriori al 2018 se servono a processi amministrativi attivi**, e le Linee guida
AgID impongono, per un documento non accessibile, un sommario accessibile **e** un canale di
contatto. Un piano in scansione senza nessuno dei due è una doppia inadempienza.

## 4. Il lavoro che resta: 1.554 pagine

**1.554 pagine distinte** contengono almeno un termine che nomina persone; **2.014**
comprendendo anche formati accessibili, misure per tipo, procedure e barriere
architettoniche.

⚠️ **Il conteggio per termine non si somma.** Una pagina con «disabili» e «anziani» compare
in due righe della tabella per termine: sommarle darebbe 5.366, e conterebbe la stessa pagina
più volte. Le cifre qui sopra sono **unioni di insiemi, contate una volta per file** (voce 17
dei difetti). Le cifre «4.379» e «2.219» delle versioni precedenti di questo documento erano
somme ingenue e **vanno considerate ritirate**.

I termini `vulnerabil*` e `accessibil*` restano contati ma in un gruppo a parte: in un piano
di protezione civile significano vulnerabilità **sismica degli edifici** e **raggiungibilità
stradale** (codebook §7, caso Ancona). Da soli facevano il 49% del carico apparente.

Due termini meritano una nota: **`SVEI`** e **`evacuazione preventiva`** compaiono in una
quindicina di file ciascuno — entrambe procedure che le Indicazioni richiedono, e fra i pochi
segnali che qualche piano le recepisce. Vanno guardati per primi. **`continuità terapeutica`,
che è uno dei quattro obiettivi del decreto, compare in zero comuni.**

È lavoro di settimane, non di mesi: **la codifica del contenuto entro gennaio è fattibile**,
delegando in parallelo e partendo dai documenti più densi.

## Che cosa va fatto prima di pubblicare queste cifre

1. **Riscaricare i 25 comuni** il cui piano non è stato preso (voci 11-12 dei difetti), e
   rifare la misura su 97 comuni invece di 72. *La cache del testo rende la riesecuzione
   rapida: si riestraggono solo i file nuovi.*
2. **Verificare i 35 «pittogrammi»**: se sono legende cartografiche, i formati accessibili
   nominati restano sei occorrenze in cinque comuni.
3. **OCR sulle 23 scansioni**, altrimenti quei piani restano fuori da ogni conteggio di testo
   e le cifre sui formati accessibili sono sottostimate.
4. **Affinare la misura di accessibilità** oltre la presenza dei tag, se si vuole affermare
   qualcosa sull'accessibilità vera e non solo sulla struttura.
5. **Verificare a campione l'incrocio «stessa pagina»** aprendo le pagine dei comuni che
   risultano dare il canale: sono pochi (2, 1, 3, 1, 4) e si controllano a mano in un'ora.
   Un conteggio di parole che regge un risultato va visto almeno una volta con gli occhi.
