# Tecnologie assistive nei piani — codifica del pilota

Protocollo v0.1 §4. Codificatore: Claude (Opus 5.5), sessione di analisi, 30/10/2026, **un solo
lettore**: va doppia-codificato prima di qualunque uso nel paper. Fonti: la cache dei testi della
cartella originale e, per Milano, i PDF di `recupero_manuale/`, letti in sola lettura. Sonde
generate in `sonda_<Comune>.md` da `scripts/pilota_tecnologie.py`.

Codici: **0** non compare · **1** nominata senza misura · **2** soggetto **e** azione o risorsa ·
`nr` documento non disponibile.

## 1. La tabella

| comune | pagine lette | T1 allerta accessibile | T2 comunicazione assistita | T3 supporto vitale | T4 ausili | T5 teleassistenza | **allerta mirata** ⁽ᵃ⁾ | allerta multicanale generica ⁽ᵇ⁾ | IT-alert citato |
|---|---|---|---|---|---|---|---|---|---|
| Trento | 197 | **1** | 0 | **1** | 0 | 0 | **1** | no | si |
| Genova | 642 | 0 ⁽ᶜ⁾ | 0 | 0 | 0 | 0 | **2** | si | si |
| Parma | 277 | 0 | 0 | 0 | 0 | 0 | 0 | si | no |
| Pisa | 342 | 0 | 0 | 0 | 0 | 0 | **2** | si | si |
| Bari | 1.379 | 0 | 0 | **2** | 0 | 0 | **1** | si | no |
| Cagliari | 411 | 0 | 0 | 0 | 0 | 0 | **2** | si | si |
| Prato | 583 | 0 | 0 | 0 | 0 | 0 | 0 | si | si |
| Caserta | 348 | 0 | 0 | 0 | 0 | 0 | **2** | no | no |
| Milano | — | `nr` | `nr` | `nr` | `nr` | `nr` | `nr` | — | — |
| Teramo | — | `nr` | `nr` | `nr` | `nr` | `nr` | `nr` | — | — |

⁽ᵃ⁾ ⁽ᵇ⁾ Campi **non previsti dalla v0.1**: vedi §3. ⁽ᶜ⁾ Reperto contrario: l'allerta mirata di
Genova passa per un canale **solo vocale** (§2).

**Milano `nr`:** i 17 PDF di `recupero_manuale/Milano/` sono il **piano della Città metropolitana di
Milano** (v2.00, novembre 2025), non il piano comunale. Il codebook esclude i piani di altri enti.
**Teramo `nr`:** nessun piano reperito.

## 2. Le evidenze

### Codici diversi da 0

- **Trento T1 = 1** — p. 69, procedura di avvio della popolazione ai punti di raccolta: «*Dotarsi di
  megafoni e/o segnali luminosi o assimilabili per poter meglio raggiungere la popolazione e non
  tralasciare la possibilità che possano esserci ipovedenti/ipovedenti*». C'è una disabilità
  sensoriale nominata e c'è un mezzo non sonoro, ma la misura è **facoltativa** («e/o», «o
  assimilabili») e il testo è corrotto (ripete «ipovedenti»: per i segnali luminosi il destinatario
  logico sarebbe chi non sente). 1, non 2: una misura alternativa a sé stessa non individua una
  risorsa.
- **Trento T3 = 1** — p. 34: l'elenco riservato delle persone non autosufficienti «*è costituito da
  allettati e dipendenti da dispositivi elettromedicali, suddiviso in allettati, concentratore di
  ossigeno, ventilatore invasivo, ventilatore non invasivo*». È **individuazione**, non continuità:
  le «utenze privilegiate» a cui si garantisce l'energia (p. 73) sono strutture — COC, caserme,
  ospedali, RSA — e non le abitazioni di chi dipende da un ventilatore. Il nesso fra le due cose il
  piano non lo scrive. *(L'elenco non è stato aperto né cercato: regola 3 del progetto.)*
- **Trento allerta mirata = 1** — p. 48: la mappatura delle necessità specifiche, fatta con il
  Servizio Welfare, il Tavolo Graziella Anesi e le associazioni, «*è molto utile in caso di
  necessità di informazione preventiva diretta o evacuazione*». Utilità dichiarata, nessuna procedura.
- **Genova allerta mirata = 2** — allegato 02, pp. 37-38: «*chiamate telefoniche vocali ad utenze di
  telefonia privata abitanti in zona esondabile*», soggetto **Direzione Protezione Civile**, entro
  l'inizio dell'allerta; il **Gruppo 3** — abitazioni a rischio di allagamento «*in cui almeno n.1
  abitante con disabilità*» — riceve l'istruzione «*non pernottare né soggiornare nella tua
  abitazione*», più severa di quella del Gruppo 1. ⚠️ **Il canale è vocale**: la misura più mirata del
  pilota non raggiunge una persona sorda. È l'esempio più netto della distinzione del §3.
- **Pisa allerta mirata = 2** — VOL B p. 19: Funzione Sanità e Assistenza sociale, azione «*preavviso
  persone non autosufficienti*», con tempo («*-22 ore*»), durata («*+3 ore*») e casella di verifica
  «*eseguita / non eseguita*». VOL I p. 15: «*Rintraccia telefonicamente e/o con altri mezzi le
  famiglie dei disabili*». Canale: telefono, gli «altri mezzi» non sono specificati.
- **Bari T3 = 2** — p. 1216-1217, scenario blackout, Funzione Protezione Civile: «*localizza punti e
  aree di vulnerabilità (… pazienti in terapia con impiego ad alti flussi di ossigeno che necessita
  di apparecchiature elettromedicali, pazienti in terapia domiciliare)*» e «*reperisce le risorse
  necessarie per l'alimentazione elettrica delle aree di particolare vulnerabilità*». Soggetto e
  azione: è l'unico 2 su una categoria T del pilota.
- **Bari allerta mirata = 1** — pp. 1143, 1191, 1207: «*individua la dislocazione della popolazione
  con ridotta autonomia (anziani, disabili, bambini)*». Individuazione senza avviso.
- **Cagliari allerta mirata = 2** — Piano operativo rischio idrogeologico Pirri, p. 15: «*Il Servizio
  Politiche Sociali dovrà provvedere a: informare sullo stato dell'allerta le persone di cui
  all'elenco "individui con disabilità", da tenere sempre aggiornato*». Canale non specificato.
- **Caserta allerta mirata = 2** — relazione 2015 vol. 1, pp. 67 e 77, funzione Sanità: «*Avvisa
  telefonicamente le famiglie dei disabili da trasferire fuori dalle aree a rischio, mettendo loro a
  disposizione dei volontari*». Canale: telefono.

### Zeri che vanno detti

- **T2 è 0 ovunque.** Le occorrenze di «112» sono il numero unico d'emergenza generico; i 27
  «pittogrammi» di Cagliari sono i simboli dei bollettini meteo; la «LIS» di Trento (p. 151) sono i
  **video informativi**, che sono un materiale comunicativo e si contano lì, non un interprete in
  emergenza.
- **T4 è 0 ovunque.** Il «*mezzo furgonato con pedana sollevatrice*» di Bari (pp. 991, 1131) e
  l'«*autocarro con pedana*» di Cagliari sono mezzi della colonna mobile senza alcun riferimento al
  trasporto di persone con disabilità; gli «ausili» di Bari sono per l'allattamento.
- **T5 è 0 ovunque** fra i comuni leggibili; la sola «telemedicina» del pilota è nel piano della
  Città metropolitana di Milano.
- **Prato: zero co-occorrenze** fra un termine della disabilità e un termine dell'allerta o
  dell'evacuazione in **583 pagine**.

## 3. Che cosa la lettura ha cambiato nel protocollo — proposta per la v0.2

1. **Allerta mirata e canale accessibile sono due variabili, non una.** La v0.1 metteva in T1 «canali
   per chi non sente o non vede». Ma quattro comuni su otto hanno un'**allerta mirata** alle persone
   con disabilità con soggetto e procedura (Genova, Pisa, Cagliari, Caserta), e **nessuno dei quattro
   ne specifica un canale accessibile**: tre usano il telefono, uno non dice quale canale. Tenerle in
   un solo campo avrebbe dato a Genova un 2 per una misura che una persona sorda non riceve. Nella
   v0.2: `allerta_mirata` (0/1/2) e T1 resta il canale.
2. **La capacità generica si dichiara a parte.** Sei comuni su otto hanno un sistema di allerta
   multicanale per tutti i cittadini (Alert System, AlertPisa su Everbridge, SMS agli iscritti) che
   potrebbe servire chi non sente, ma nessun piano lo collega alla disabilità. È la regola della v0.5
   del codebook di Fase 2 (una misura generica non concorre al codice) applicata qui: T1 resta 0, e
   `allerta_multicanale_generica` registra la capacità. **Il reperto è il divario fra le due:** la
   tecnologia c'è e la persona con disabilità non è pensata come destinataria.
3. **Una misura facoltativa vale 1** («e/o», «o assimilabili»): caso d'origine Trento T1.
4. **L'individuazione non è la misura** in T3 e in `allerta_mirata`: sapere chi dipende da un
   ventilatore vale 1; garantirgli l'energia, con un soggetto, vale 2. Casi d'origine Trento e Bari.

## 4. Regola di decisione del §6 del protocollo

*«Tecnologie: il codice 2 compare in meno di 1 comune su 10 → il parametro si riporta come presenza
/ assenza della menzione.»* Un codice 2 su una categoria T in **1 comune su 8 leggibili** (Bari, T3):
la soglia non scatta, ma la supera di un caso su un campione di otto, e questo non regge una scala.
**Lettura onesta:** le tecnologie assistive in senso proprio sono quasi assenti dai piani del pilota;
quello che c'è è allerta mirata per telefono e individuazione dei dipendenti da dispositivi.

## 4-bis. Roma — caso aggiunto, fuori dal campione del protocollo

Aggiunto il 30/10 su indicazione dell'utente, **dopo** la codifica degli otto: non entra nella
regola di decisione del §4 né in alcun conteggio del pilota. Fonte: la cache, 2.459 pagine distinte
dopo aver escluso **1.827 pagine doppie** — il piano 2024 è in cache due volte, con nomi
`Fascicolo…` e `PPC2024…`, cioè lo scarico automatico e il recupero manuale. ⚠️ Da segnalare per la
Fase 2: senza deduplica ogni occorrenza di Roma conta doppio.

| T1 | T2 | T3 | T4 | T5 | allerta mirata | multicanale generica | IT-alert |
|---|---|---|---|---|---|---|---|
| 0 | 0 | **2** | 0 | 0 | 0 ⁽limite inferiore⁾ | non verificato | si |

- **T3 = 2** — Fascicolo 1, p. 99, Tab. 39 «Scheda Attività F2», stato SA-0: «*Si coordina con ASL ed
  ACEA per le necessità particolari delle persone molto fragili (attrezzature elettromedicali, etc.)
  trattate a domicilio*». Soggetto (Funzione 2) e azione con il distributore di energia nominato. Il
  passo è ripetuto nei fascicoli 2 e 3. Fascicolo 6, p. 106: le schede di incidente rilevante
  verificano zona per zona la presenza di «*pazienti disabili o legati ad apparecchiature salvavita*».
- **T4 = 0** — i «sollevatori» sono transpallet da magazzino della colonna mobile.
- ⚠️ **Una pista per i materiali, non per le tecnologie.** Fascicolo 2, p. 268, fra i canali
  informativi del Dipartimento di Protezione Civile di Roma Capitale: «*Sito Ufficiale, media locali
  e nazionali, **video LIS**, campagne informative, brochure*». La Fase 1 dà a Roma materiali senza
  alcun formato accessibile. Se i video esistono e sono rivolti ai cittadini, il risultato «un solo
  comune in LIS» va riscritto. **Non verificabile da qui:** il robots.txt di `comune.roma.it` risponde
  500 e YouTube è bloccato dal proxy. Serve una verifica umana.

## 5. Limiti

- **Un solo lettore.** Va doppia-codificato.
- La sonda per `allerta_mirata` si basa su co-occorrenze entro ±220 caratteri: un passo che nomina la
  disabilità in una pagina e l'avviso in quella dopo sfugge. Gli zeri di Parma e Prato sono quindi
  limiti inferiori; i 2 trovati sono fermi.
- Otto piani, scelti e non estratti: nessuna proporzione si estende ai 109.
