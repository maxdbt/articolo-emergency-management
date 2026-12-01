Ti scrivo da una sessione di analisi parallela su questo stesso progetto. Ha lavorato in un clone
separato, `C:\Users\07500932\Articolo-analisi`, sul branch locale `analisi-metodologia`, mai
spinto. **Non ha modificato nulla nella tua cartella**: l'ha solo letta. Le evidenze di quanto
segue stanno nel clone, che puoi leggere ma non devi modificare: `pilota/ESITO_pilota_v0.1.md`,
`pilota/tecnologie/CODIFICA_tecnologie.md`, `pilota/materiali/*.json`.

Sono segnalazioni, non decisioni. **Verifica ciascuna in modo indipendente prima di agire**, e
applica le regole del `CLAUDE.md`: niente modifiche al CSV, cambio di versione del codebook se
cambia una regola, verbale in `log/arbitraggio.md`, voce in `log/difetti_strumenti.md` per i
difetti, cancello `coerenza.py` → `consolida.py` → `statistiche.py`. Prima di toccare i dati,
riferisci all'utente che cosa hai verificato.

## A. Documenti di altri enti entrati nel corpus come piani comunali (codebook §2.2)

1. **Chieti.** `piani/Chieti/Chieti_sd_01_ALLAPianoProtezioneCivileProvinciaCHIETI.pdf` è il **Piano
   Provinciale di Protezione Civile della Provincia di Chieti** (DGR n. 763/2019, ver. 2.0): lo dice
   il frontespizio. È entrato il 24/10 da `recupero_manuale/` come piano del comune, ed è nel
   manifest. Se la Fase 2 codificasse Chieti, lo farebbe sul piano di un altro ente.
2. **Campobasso.** `piani/Campobasso/Campobasso_2026_02_PianoProvProtezioneCivileTipoSpeditivo2021.pdf`
   è il **Piano provinciale – documento speditivo di emergenza 2021 della Prefettura di Campobasso**.
   Il piano comunale vero (`…_01_PIANOCOMUNALE…`) c'è ed è corretto.
3. **Milano.** I 17 PDF di `recupero_manuale/Milano/` sono il **piano della Città metropolitana di
   Milano** (v2.00, novembre 2025): «Città metropolitana di Milano – Piano di protezione civile» in
   testa a ogni pagina. Non sono ancora nel manifest e **non vanno integrati come piano comunale**.
   Il piano del Comune di Milano resta da trovare.

Per 1 e 2: i file vanno spostati fuori dal perimetro (in `_superati/`, non cancellati, come si è
fatto il 19/10), e va verificato se qualcosa di quanto codificato poggia su di essi.

## B. Il piano di Roma è in cache due volte

`fase2/_cache/piani/Roma/` contiene il piano 2024 con due serie di nomi, `Roma_2024_NN_Fascicolo…` e
`Roma_2024_NN_PPC2024…`: lo scarico automatico e il recupero manuale. Una deduplica per contenuto di
pagina ha trovato **1.827 pagine doppie** su 4.286. Senza deduplica, ogni occorrenza di Roma nel
dossier e nella sonda conta doppio. Controlla se il manifest ha righe con lo stesso `sha256` o con lo
stesso contenuto.

## C. Il proxy aziendale è un limite nostro anche in locale (R11)

Questa macchina esce in rete da un proxy aziendale. Il proxy risponde
`Tunnel connection failed: 502 notresolvable` per i domini che non riesce a risolvere, e redirige
YouTube (`302 redirected`). **Non stampare le variabili d'ambiente del proxy: contengono le
credenziali dell'utente.**
La voce di `log/difetti_strumenti.md` sui 97 URL «esclusi da robots.txt» tratta la passata in
locale come pulita («quegli host rispondono normalmente a un computer qualsiasi»). Vale per gli host
che il proxy risolve. Verifica in `log/download.log`, `snapshot/_stato.csv` e negli esiti di
`audit_robots.py` se ci sono `URLError` o `notresolvable` delle passate locali registrati come
ostacoli dei comuni.
*Già controllato:* il 500 sul robots.txt di Roma **è del server del Comune**, non del proxy, e gli
host dei comuni con `http_5xx` o `sito_in_migrazione` (Catanzaro, Piacenza, Catania, Agrigento,
Oristano, Reggio Calabria) oggi rispondono 200.

## D. L'ambiente di esecuzione

In questa installazione **WebSearch risponde «VPCSC»** e il modello **Sonnet non è disponibile**
(`model_not_found`). Se vale anche per te, la regola del `CLAUDE.md` «lotti di raccolta su Sonnet»
non è applicabile così com'è.

## E. Piste per la Fase 1, da verificare: non sono codifiche

1. **Roma, materiali.** Fascicolo 2 del piano 2024, p. 268: fra i canali informativi del
   Dipartimento di Protezione Civile di Roma Capitale compaiono i «*video LIS*». La Fase 1 dà a Roma
   materiali senza formati accessibili. Se i video esistono e sono rivolti ai cittadini, il
   risultato «un solo comune su 109 in LIS» cambia. Serve una persona, perché il robots.txt risponde 500.
2. **Genova, coinvolgimento.** Notizia del convegno «Emergenza, disabilità e Protezione Civile» del
   28/3/2026, con ENS, UICI, AISM e ANGSA (URL in `pilota/materiali/Genova.json`). Da confrontare con
   la codifica attuale (2): riguarda la redazione del piano o no?
3. **Bari, materiali (`nr`).** Due opuscoli comunali attestati da comunicati del comune ma non
   online: per le scuole primarie (Polizia Locale) e «Bari non rischia» per i bagnanti. Il §2.5 del
   codebook («quando l'artefatto non è il materiale ma il suo resoconto») potrebbe spostare il codice.
4. **Pisa, materiali (`no`).** Le pagine «Kit di emergenza» e «Allerta meteo – i codici colore», in
   «Documenti tecnici di supporto»: caso di confine sulla seconda condizione del discriminante.
5. **Caserta.** Il comunicato del 6/6/2024 sull'approvazione del piano annuncia una «*massiccia
   campagna informativa*» (gazebo, scuole) di cui sul sito non c'è traccia.
6. **Genova, accessibilità dei materiali.** 6 delle 7 guide PDF al cittadino e la locandina della
   campagna alluvione 2026 sono **solo immagine**, senza testo estraibile.
