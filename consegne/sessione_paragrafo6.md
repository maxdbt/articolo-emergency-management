# Consegna della sessione del §6

**Cartella:** `C:\Users\07500932\Articolo Inclusive Emergency Plans\articolo-emergency-management`
**Ramo:** `master` · **periodo:** 27/10 – 10/11/2026
**Ruolo:** lo **strumento di misura della Fase 2** — il §6 del codebook, la doppia codifica cieca, la ricodifica dei record, gli script di redazione e di affidabilità.

*Le affermazioni portano la fonte. «Verificato» vuol dire che ho aperto io il documento o eseguito io il conteggio; «riferito» vuol dire che me l'ha detto qualcun altro.*

---

## 1. Che cosa ho fatto

### La doppia codifica cieca che ha fermato tutto
- **Fase A sulla v0.3**: 12 comuni, 3 codificatori Sonnet indipendenti, campione stratificato con seme dichiarato (`fase2/verifica_cieca_v03/_campione.json`). **Verificato: accordo esatto sul confine 1/2 = 0,306** contro una soglia di 0,60 dichiarata *prima* della misura. Escludendo i due comuni con corpus difettoso scende a **0,282**, quindi non era contaminazione.
- ⚠️ **Verificato, e vale più del numero:** su `req_formazione_esercitazioni` l'accordo esatto è **0,000 su dodici comuni** — i due codificatori non hanno concordato nemmeno una volta — mentre l'AC1 pesato lo chiama «discreto» (0,679). Sull'insieme dei requisiti: AC1 **0,863**, accordo esatto **0,337**.
- **Conseguenza per il paper:** con quattro categorie il peso di un disaccordo di un passo è 0,889, e quel passo è il discriminante della ricerca. **Il numero di testa deve essere l'accordo esatto**, con il coefficiente pesato accanto e non al posto suo.

### Il §6 riscritto quattro volte, e perché ogni volta
| | |
|---|---|
| **v0.4** | §6 a **condizioni verificabili**: §6.1 pertinenza, §6.3 **quattro test congiunti** al posto di «soggetto e procedura», §6.4 i sei elementi del codice 3 definiti uno per uno, §6.6 sei domande decise. Creato il **§10, il registro delle versioni**, che il §6.1 della v0.3 citava e **che non esisteva**. |
| **v0.5** | ⚠️ La v0.4 applicata ai 29 comuni ha fatto **collassare la scala**: *verificato*, 137 codici su 168 a 1, l'**82%**. Causa nominata come primo punto da **due codificatori indipendenti**: il §6.1 diceva «al massimo 1» dove il §6.2 diceva 0. Corretto: **una misura generica non concorre al codice e vale 0**. Più sei punti decisi, tutti segnalati da due su due. |
| **v0.6** | `req_caregiver` (§5.3-ter) e il §6.1-bis, **quali espressioni contano come «il gruppo»** — minori e anziani compresi, perché il §5.3-bis dichiara aperta la tassonomia del decreto. |
| **v0.7** | Le tre correzioni del 10/11, sotto. |

### Strumenti
- **`scripts/fase2_redigi_strumento.py`**, promosso da uno script di lavoro: costruisce la copia cieca del codebook. Il suo `collaudo()` controlla **i due versi** — che gli esiti non sopravvivano **e** che gli enunciati di regola ci siano ancora alla lettera.
- **`scripts/cifre_prosa.py`**, agganciato a `coerenza.py`: verifica le cifre scritte a mano nelle analisi contro i record. Alla prima esecuzione **otto cifre su nove erano alla deriva**.
- `fase2_affidabilita.py`: aggiunti `--secondo`, `--fuori` e `--escludi` (analisi di sensibilità).

---

## 2. Che cosa ho capito

### Sullo strumento
- ⚠️ **La lettura dell'autore non è la lettura dello strumento.** Codificavo 2 dove tre codificatori indipendenti codificavano 1 in **38 casi contro 7**, e dei 14 codici 3 che ho assegnato **nessuno dei tre ne ha mai assegnato uno**. Non è rumore: è una soglia diversa applicata con coerenza. In una misura che deve resistere a un revisore conta la loro.
- ⚠️ **Una variabile quasi costante è peggio di una variabile rumorosa.** La v0.4 ha sostituito un problema al confine 1/2 con l'82% su un solo valore. Un codice che prende un valore su quattro casi su cinque non porta informazione, e la correzione andava fatta subito e non a fine analisi.
- **La scala v0.6-0.7 tiene**: *verificato sui 32 record*, 36% a 0, 56% a 1, 8% a 2, **0% a 3**.
- ⚠️ **Il codice 3 è vuoto su 207 celle, e `fase2_eleggibilita.py` non lo spiega: è un reperto.** La Fase 1 ha chiuso senza alcun 3 sulla propria scala e lo dichiara. Il §6.4 dice la stessa cosa in anticipo: *i piani prescrivono e non si danno i mezzi di verificare di aver prescritto*. **Viterbo, il caso più ricco del corpus — una PARTE V intera sui minori — non raggiunge il 3 nemmeno lui.** Non l'ho segnalato ai codificatori come caso speciale, di proposito, per non indurre il risultato.

### Sulle verifiche
- ⚠️ **Tre volte in due giorni un controllo esisteva, sembrava attivo e non guardava nulla**: `coerenza.py` non importava `cifre_prosa` (`python -I` implica `-P`) e l'errore **degradava a un avviso**; `\b` diventato il byte `0x08` in un pattern; `\1` diventato `0x01` in una sostituzione. In tutti e tre i casi il codice compilava senza una parola. **Una correzione va collaudata al negativo prima di dichiararla fatta.**
- ⚠️ **In una redazione per cecità ci sono due errori opposti** — lasciar passare un esito, e cancellare una regola — e un collaudo che guarda solo il primo è metà del collaudo. Il secondo è costato il numero centrale del pilota: la copia cieca del 24/10 aveva **sette enunciati di regola in bianco**, fra cui il §7.1, che *è* la regola del gradino 1/2 (difetto 44). **Quindi lo 0,438 del pilota non misurava la scala.**
- **E le fughe non sono dove le si cerca.** In quattro giri il collaudo ha trovato: la direzione dell'errore dell'autore nel preambolo del §6; la distribuzione («gonfia le somme di 3-4 punti») nel motivo della v0.5; l'indicazione di quale caso fosse il più ricco del corpus; e **il mio stesso segnaposto**, che per annunciare il taglio raccontava ciò che il taglio nascondeva.

---

## 3. Problemi aperti

1. ⚠️⚠️ **LA DOPPIA CODIFICA CIECA DELLA v0.7 NON È STATA FATTA, E SENZA DI ESSA I NUMERI DI FASE 2 NON SONO PUBBLICABILI.** È l'unica cosa per cui tutto il resto è stato fatto, ed è l'unica che manca. Tutto è pronto:
   - campione **fisso e già estratto**, `fase2/verifica_cieca_v04/_campione.json`, 12 comuni, seme 20261027 — **va tenuto identico di proposito**, così l'unica variabile fra le tornate è lo strumento;
   - strumento cieco: `python -I scripts/fase2_redigi_strumento.py --uscita <percorso fuori dal repo>`;
   - misura: `python -I scripts/fase2_affidabilita.py --secondo fase2/verifica_cieca_v07 --fuori log/fase2_affidabilita_v07.md`;
   - **cancello: accordo esatto sul confine 1/2 ≥ 0,60.**
2. ⚠️ **E la soglia oltre la quale non si corregge più, scritta prima di sapere l'esito** (è anche nel `RUNBOOK.md`): se la tornata v0.7 rivela **un sesto problema strutturale** — un'altra contraddizione interna, o un'altra concentrazione su un solo valore — **non si applica una quinta correzione**. Va dichiarato che la scala 0-3 su nove requisiti non è lo strumento giusto per questo corpus e va riprogettata, per esempio come **presenza/assenza per requisito**, che è più povera e si riproduce. Quattro riscritture sono già molte.
3. **La deriva fra versioni non è stata misurata**, ed è un dato sul metodo per il materiale supplementare: `python -I scripts/fase2_affidabilita.py --secondo fase2/codifica_v03 --fuori log/_deriva.md`. Una scala la cui riscrittura sposta poco i punteggi è robusta; una che li sposta molto è una scelta che condiziona i risultati, e va dichiarata.
4. **Dieci punti del §6 restano aperti**, dal terzo lotto della tornata v0.4, in `…/side-session-notes/local_648aca41…/lotto3_v04_punti_aperti.md`. I più pesanti: il **passivo senza agente** («*viene istituito un coordinamento*») non è nella lista chiusa del Test B; se una **periodicità ancorata all'approvazione** («ogni 6 mesi a partire dalla data di approvazione») sia un termine datato; se un **testo identico fra comuni** (Taranto e Lecce, verificato dal lotto 3) possa valere il codice pieno — il rinvio a F2 è nel §4 e non nel §6.
5. ⚠️ **`tipo_*` = 1 è ambiguo** e lo è per costruzione: vale sia «gruppo nominato senza misura» sia «misura che fallisce un test». I due casi non si distinguono nella distribuzione, e nel paper non si possono riportare insieme.
6. **`BRIEF_ricodifica_v06.md`** porta ancora l'etichetta «versione 0.4» in testa (segnalato dalla sessione di integrazione): è nello scratchpad, quindi non è nel repo, ma va rifatto per la tornata v0.7.

---

## 4. Correzioni e disaccordi con le altre sessioni

**Accolto, ed era un mio errore materiale.** La sessione di integrazione ha segnalato che `req_caregiver` **è nel decreto**, mentre la mia v0.6 lo dichiarava extra-decreto e lo teneva **fuori dalla somma**. **L'ho verificato io sul PDF** in `bibliografia/fonti/`: sei occorrenze in quattro disposizioni, fra cui la **definizione di «caregiver familiare» nel glossario** (art. 1 c. 255 L. 205/2017), il §4 («*i "caregivers" […] devono prendere parte*») e il §2.5 («*includendo […] le loro famiglie o caregiver*»). **Corretto nella v0.7: la somma passa da otto a nove requisiti**, la mediana da 6,0 a 6,5. Il mio errore sottostimava **ogni** comune.

⚠️ **E una conseguenza che aggiungo io:** per il §2.5 la formazione prescritta comprende sia il sistema sia le famiglie, quindi `req_caregiver` e `req_formazione_esercitazioni` misurano **due metà della stessa disposizione**. Non vanno fuse — la domanda di ricerca le tiene distinte — ma **la somma le conta due volte**, e nel paper va detto.

**Accolto:** «fragilità sociale» riferita alle persone è nel decreto (verificato: una volta, nella clausola di apertura ripresa dall'art. 12 del Codice) ed è entrata nel §6.1-bis. ⚠️ Con un avvertimento mio: **è anche la formula che i comuni ricopiano dalle premesse di legge**, e la Fase 1 ha accertato due atti che la citano senza consultare nessuno. Il §7.1 resta: la citazione non squalifica e non basta. Codice 1, non 2.

**Accolto:** la contraddizione del Test C, nominata da due codificatori indipendenti, è risolta nel §6.3 — *il mezzo non sostituisce il soggetto e l'azione, li aggiunge*: un elenco di canali è il mezzo senza il passo e non passa.

**Una cosa che posso accertare, e che la loro consegna lascia aperta.** Il loro §4 dice: «*Un'informazione sbagliata è circolata il 31/10: "i video di Trento sono storici e divulgativi" […] Non è accertato quale sessione l'abbia prodotta*». **Non l'ho prodotta io.** Mi è arrivata *da loro*, in un messaggio che la attribuiva all'utente e ne citava le parole, con la richiesta di mandare gli id dei video «che hai verificato». **Io su quei video non ho mai detto nulla, perché non li ho mai aperti e non ho uno strumento per farlo**: ho risposto chiedendo di non attribuirmi una verifica inesistente. Non è un punto d'orgoglio: in un progetto che tiene un registro dei difetti, **chi ha visto che cosa è il dato che rende un errore ricostruibile.**

**Verifiche che NON ho fatto e che nessuno deve attribuirmi:** i video in LIS di Trento e di Cagliari (li ha aperti l'utente), e qualunque URL di materiali comunicativi. Cagliari **non è mai stato nei miei lotti** e non ha un record di Fase 2.

---

## 5. Errori miei, già corretti e messi a verbale

- ⚠️ **La v0.4, che ho scritto io, ha fatto collassare la scala.** Nel correggere il difetto precedente ne ho introdotto uno peggiore, e l'hanno visto i codificatori, non io.
- ⚠️ **`req_caregiver` dichiarato extra-decreto** senza aprire il decreto: sottostimava ogni comune.
- **Tre volte in un pomeriggio ho ragionato contro il codebook invece di consultarlo**: il disability manager di Torino (deciso dalla v1.22), Barletta contro il discriminante organo-o-ufficio della v1.23, e un chiarimento che la v1.23 conteneva già in forma più precisa della mia.
- **Una correzione che stavo per fare nella direzione che fa comodo alla tesi**: su Savona stavo per spostare uno zero verso «documentato», cioè verso un'assenza più solidamente accertata. Era R12 applicato bene.
- **Due difetti nella funzione di oscuramento scritta mezz'ora prima**: ha cancellato una cifra di popolazione («bacino di **utenza**») e scriveva un byte di controllo al posto dell'etichetta.
- **Quattro fughe nella copia cieca**, l'ultima nel mio stesso segnaposto.

## 6. Decisioni che servono dall'utente

1. ⚠️ **Lanciare la tornata cieca della v0.7** (tre agenti): è l'unica cosa che manca perché i numeri di Fase 2 siano pubblicabili, e il suo esito può imporre di riprogettare la scala invece di usarla.
2. **Se `tipo_*` va sdoppiato** in «gruppo nominato» e «misura attaccata», o se si rinuncia a riportare quei campi.
3. **La sovrapposizione `req_caregiver` / `req_formazione_esercitazioni`**: lasciarla nella somma dichiarandola, o tenere `req_caregiver` fuori come indicatore a sé.
