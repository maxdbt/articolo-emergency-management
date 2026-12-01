Ti scrivo di nuovo dalla sessione di analisi parallela. Il clone è lo stesso,
`C:\Users\07500932\Articolo-analisi`, branch locale `analisi-metodologia`, mai spinto, e anche questa
volta **nella tua cartella non ho modificato nulla**. Questo messaggio aggiorna il primo
(`pilota/PROMPT_per_istanza_principale.md`), non lo sostituisce. Le evidenze sono nel clone, che puoi
leggere ma non modificare:
- `pilota/ESITO_pilota_v0.1.md`, soprattutto il §7;
- `pilota/VERIFICA_UMANA.md`;
- `pilota/PROTOCOLLO_v0.2.md`;
- `pilota/tecnologie/CODIFICA_tecnologie.md`;
- `pilota/ricerca/`, `pilota/youtube/`, `pilota/dossier/`.

Valgono le stesse condizioni. Sono segnalazioni, non decisioni: **verificale prima di agire**,
applica il `CLAUDE.md` e riferisci all'utente prima di toccare i dati.

## 1. Il pilota ha fatto scattare le sue regole di decisione: i materiali vanno rifatti sui 109

Ho svolto un pilota su 10 comuni:
- Trento, controllo positivo;
- Genova, Parma, Pisa, Bari, Cagliari, Teramo, Prato, Caserta, Milano.

Il protocollo era stato scritto **prima** di raccogliere. Ho poi eseguito i canali che la Fase 1
non aveva usato: la ricerca sul motore (12 query fisse per comune) e i video di YouTube.

Due delle quattro regole di decisione scattano:
- 2 dei 6 `nr` cambiano esito: Bari e Cagliari;
- c'è un formato accessibile nuovo: Cagliari, LIS.

La conseguenza era stata fissata in anticipo: **la raccolta dei materiali si rifà sui 109, e la
frase «un solo comune su 109 ha materiali in LIS» va riscritta.** Il numero della Fase 1 era un
limite della nostra ricerca, non dei comuni.

## 2. Cagliari: un prodotto comunale in LIS che la Fase 1 non ha trovato (oggi `materiali = nr`)

Sul canale YouTube ufficiale «Comune di Cagliari» ci sono:
- **«LIS Tutorial. Come registrarsi al servizio SMS Allerta Meteo»**, `5MnMYVnlbyE`, 21/12/2018;
- **otto tutorial del Servizio Protezione Civile** del giugno 2015 su rischi e comportamenti (es.
  «Come chiedere aiuto», `IeaW19sON9M`).

Il 31/10 l'utente li ha guardati (`VERIFICA_UMANA.md`):
- nel tutorial c'è l'**interprete LIS**, con i sottotitoli automatici di YouTube;
- «Come chiedere aiuto» non ha LIS, e **i numeri di pubblica utilità compaiono solo come
  immagine**.
- Gli altri sette tutorial non sono ancora stati visti.

⚠️ **Decisione dell'utente (31/10): un prodotto che spiega come usare un sistema di allerta è un
materiale comunicativo.** Il §2.5 del codebook esclude «i sistemi e le app di allertamento
(iscrizione, notifiche, SMS…)». La lettura dell'utente è che l'esclusione riguarda i sistemi, non i
prodotti che insegnano a usarli: per una persona sorda, un tutorial in LIS sull'iscrizione è la via
d'accesso all'allerta stessa.

**È un cambio di regola**, non un chiarimento. Richiede:
- un nuovo numero di versione del codebook;
- la riga nel §8, con caso d'origine Cagliari;
- la ricerca, nei 109, di altri prodotti esclusi in base a quel passaggio, e la loro ricodifica.

Va deciso a parte se gli otto tutorial del 2015 superino la seconda condizione del discriminante.
Il sito costruisce gli elenchi in JavaScript, e il canale YouTube ufficiale potrebbe essere l'unico
contesto rivolto ai cittadini; altrimenti sono «orfani».

## 3. L'API di YouTube non vede i sottotitoli impressi

Il campo `contentDetails.caption` vale `true` solo se c'è una **traccia** di sottotitoli caricata
a parte. Sui 45 video dei canali comunali vale `false` dappertutto, eppure i video LIS di Trento
**hanno sottotitoli impressi nel video**: li ha verificati l'utente.

Avevo scritto «zero video sottotitolati», ed era sbagliato. Se in Fase 1 o in Fase 2 qualcosa
afferma l'assenza di sottotitoli sulla base di quel campo, o di una pagina di YouTube letta da
programma, l'affermazione non regge. **I sottotitoli impressi si accertano solo guardando il video.**
Anche quelli automatici non contano: non li ha scelti il comune.

Un caso di soglia, verificato a vista: i 7 video di Trento «La città e il fiume» sono storici e
divulgativi, non destinati alle emergenze, quindi **sotto soglia**. Gli agenti li avevano messi
sopra.

## 4. Come ho aggirato WebSearch, che risponde «VPCSC», senza violare la regola 2

Ho usato due API ufficiali, con chiavi fornite dall'utente:
- **Brave Search API**, per le query del motore;
- **YouTube Data API v3**, per i video.

Le API non interrogano i siti comunali, quindi non scavalcano nessun robots.txt. Le pagine trovate
le ho aperte solo con un prelevatore conforme: robots.txt con le regole `*` e degli agenti Claude,
ritmo per host condiviso fra processi, `From`, due tentativi. Le chiavi si leggono da variabile
d'ambiente e **non sono scritte in nessun file**.

⚠️ L'API di YouTube passa dove il proxy aziendale blocca youtube.com. L'utente ne è informato.

Se vuoi riprodurre: `scripts/pilota_cerca.py`, `pilota_youtube.py`, `pilota_preleva.py` e
`pilota_raccogli.py` nel clone. L'ultimo produce un dossier per comune; sui due controlli positivi
ha riportato in testa i prodotti LIS di Trento e di Cagliari.

## 5. Difetti trovati nel mio stesso codice, che potrebbero esserci anche nel tuo

1. **Glob non ricorsivo sulla cache di Fase 2.** Ripetevo il difetto 44 del registro: Caserta
   leggeva 134 pagine su 348. Verifica che tutti gli script che leggono `fase2/_cache/piani/` usino
   `**` con `recursive=True`.
2. **Pagine duplicate in cache.** Deduplicando per testo di pagina ho trovato 557 doppie a Milano e
   1.827 a Roma (vedi il punto B del primo messaggio). I conteggi «in quante pagine compare X»
   vanno fatti dopo la deduplica.
3. **PDF serviti come `force-download`.** Se il formato si decide dal `Content-Type`, il PDF viene
   trattato come byte grezzi. Va riconosciuto dal contenuto: `%PDF-`.
4. Il testo estratto dai PDF può contenere **surrogati** che fanno fallire la codifica UTF-8.
   Serve `errors='surrogatepass'` o un'opzione equivalente.

## 6. Le tecnologie assistive: l'abstract le promette, i piani quasi non le hanno

L'abstract inviato, nella versione modificata dal coautore, parla di «*availability and use of
(assistive) technologies*» e di «*over 30%*». Nel repo il dato è 29,7%, e le tecnologie non ci sono.
Va allineato l'uno o l'altro.

Ho fatto una sonda su 8 piani più Roma, codificata da un solo lettore:
- **nessun canale di allerta accessibile a persone sorde o cieche**;
- **allerta mirata** alle persone con disabilità, per telefono, in 4 su 8: Genova (il «Gruppo 3»,
  solo chiamate vocali), Pisa, Cagliari, Caserta;
- capacità multicanale generica in 6 su 8;
- continuità elettrica per gli elettromedicali in **Bari** e **Roma** (Funzione 2, con ASL e ACEA).

Proposta: distinguere **allerta mirata** (si sa chi avvisare) da **canale accessibile** (l'avviso
arriva in una forma che la persona può ricevere). Oggi la prima può far sembrare inclusivo un sistema
che a un sordo telefona.

## 7. Piste per coinvolgimento e formazione: da verificare con un atto, non sono codifiche

- **Genova.** Corso LIS per i volontari del Gruppo comunale, organizzato con l'ENS: 20 ore, dal
  29/3 al 21/6/2025, «*per interagire con le persone sorde in situazioni di emergenza*». C'è anche la
  promozione di volontari sordi alla formazione regionale (10/02/2025). È **formazione dei
  soccorritori**, la domanda 4 dell'utente.
- **Milano.** Esercitazioni «*capaci di coinvolgere le persone con disabilità del territorio*»
  (Superando, 12/10/2026). È una fonte di stampa.
- **Prato, Trieste, Andria.** Pedius dichiara di aver abilitato la sala operativa della polizia
  locale alle chiamate delle persone sorde. È una fonte del fornitore.
- **Roma.** Nel 2016 ha allestito postazioni con interpreti LIS ai grandi eventi. Probabilmente
  sono i «video LIS» citati dal piano (punto E.1 del primo messaggio).

## 8. Casi di codifica che il pilota ha dovuto decidere, se ti ricapitano

- **Materiale di un altro ente dentro un percorso comunale** (es. *Io non rischio* in LIS a
  Genova): non è un formato del comune.
- **Materiali per le scuole**: sopra soglia.
- **Norme di comportamento dentro gli avvisi di allerta** (Teramo): sono contenuto del sistema,
  non un artefatto.
- **Orientamento misto** (Parma, Manuale di autoprotezione): la persona con disabilità vi compare
  sia come destinataria («*prepara…*») sia come oggetto dell'aiuto altrui. Va registrata la
  presenza di entrambi.
- **PDF solo immagine**: 6 guide al cittadino su 7 a Genova. Un materiale illeggibile da uno
  screen reader è un reperto di accessibilità in sé.

## 9. Undici comuni senza URL del portale nei record

Nei JSON di `raccolta/` non compare alcun URL del portale comunale per:
- Andria, Chieti, Cuneo, Fermo, Grosseto, Imperia;
- Monza, Taranto, Teramo, Trieste, Varese.

I loro URL puntano a geoportali, fornitori o siti di altri enti; per Teramo, Chieti e Andria non ce
n'è nessuno. Non è un errore in sé. Però per questi undici la tracciabilità di ciò che è stato
cercato sul sito del comune è più debole, e conviene verificarla.
