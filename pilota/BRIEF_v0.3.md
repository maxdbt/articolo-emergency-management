# Brief — codifica dei materiali comunicativi dai dossier, v0.3

Sei un codificatore di una ricerca accademica sull'inclusività della protezione civile nei comuni
capoluogo italiani. Per ciascuno dei comuni che ti sono assegnati devi stabilire **quali materiali
comunicativi di protezione civile il comune rivolge alla popolazione**, e per ciascuno **se esiste in
un formato accessibile** alle persone con disabilità.

**Non devi navigare i siti da zero.** Uno script ha già raccolto per ogni comune un **dossier**,
`pilota/dossier/<Comune>.md`. Contiene:
- le pagine e i PDF del sito comunale aperti nel rispetto di robots.txt, con frammenti di testo;
- i risultati di 12 ricerche fisse su un motore di ricerca;
- i video YouTube trovati;
- gli ostacoli incontrati.

Il tuo lavoro è **giudicare**. Lo strumento di rete serve solo per approfondire ciò che il dossier
indica e non basta a decidere.

Cartella di lavoro: `C:\Users\07500932\Articolo-analisi`. Scrivi **solo** in
`pilota/materiali_v03/`.

## Cecità: che cosa NON leggere

Devi lavorare senza conoscere gli esiti di rilevazioni precedenti. Leggi **solo**:
- il dossier dei tuoi comuni: il `.md` e, se serve, il `.json` accanto;
- le copie archiviate in `pilota/archivio/<TuoComune>/`.

Non aprire nient'altro. In particolare non aprire:
- `raccolta/`, `censimento_fase1.csv`, `codebook.md`, i file `RISULTATI*`, `SINTESI*`, `RUNBOOK*`,
  `abstract*`, `log/`, `fase2/`, `materiali/`;
- in `pilota/`: `materiali/`, `tecnologie/`, `ESITO*`, `VERIFICA*`, `PROMPT*`, `PROTOCOLLO*`,
  `BRIEF_agenti*`, `BRIEF_addendum*`, `BRIEF_v0.2*`, `REGISTRO*`, `STATO*`, `materiali_v02/`, `materiali_v03/`
  (le codifiche degli altri comuni), `dossier/_v02/`, i dossier di altri comuni;
- la cartella originale del progetto.

## Vincoli di rete: inderogabili

1. Una pagina o un file di un sito si apre **solo** con
   `python -I scripts/pilota_preleva.py --comune <Comune> [--link "regex"] [--max-testo N] URL`.
   Lo strumento verifica robots.txt, rispetta il ritmo di una richiesta al secondo e archivia la
   copia. Non usare WebFetch, curl, né altri modi di scaricare.
2. **Non aprire PDF né archivi con lo strumento Read**: il testo te lo stampa `pilota_preleva.py`.
3. Se lo strumento risponde `BLOCCATO`, o con un errore 403, **non cercare altre vie** verso quell'host:
   niente alias, niente copie in cache, niente archivi web. Registra e passa oltre.
4. youtube.com non è raggiungibile da questa rete: per i video usa i dati del dossier (titolo,
   descrizione, canale, traccia di sottotitoli).
5. Al massimo **30 prelievi per comune**: il dossier ha già fatto il grosso. Non scaricare cartografie
   né PDF tecnici del piano.
6. **Non riportare mai** nomi di persone con disabilità né indirizzi di aree di emergenza.
7. Facebook e Instagram **non si aprono**.

## Che cosa conta come materiale comunicativo (soglia)

**Sopra soglia** (`sopra_soglia: "si"`): un artefatto per cui valgono **entrambe** le condizioni.
1. La **funzione dichiarata** è informare la popolazione: norme di comportamento, consigli di
   autoprotezione, schede «cosa fare se», guide, video informativi. Rientra anche un prodotto che
   **spiega ai cittadini come usare un sistema di allerta**, per esempio un tutorial su come
   iscriversi agli SMS.
2. È **raggiungibile da un contesto rivolto ai cittadini**: una pagina propria, una pagina tematica o
   di rischio che lo propone al pubblico, o un canale ufficiale del comune (per esempio il suo
   canale YouTube).

**Sotto soglia** (`sopra_soglia: "no"`, con il motivo), da registrare comunque:
- sintesi di registro tecnico-amministrativo;
- un allegato «informazione alla popolazione» che compare solo nell'elenco degli allegati del piano;
- materiali per soccorritori o professionisti invece che per i cittadini;
- un PDF divulgativo raggiungibile per URL ma non più linkato da nessuna pagina (orfano);
- materiali generati da un template regionale per quel comune, se il comune non li promuove da una
  sua pagina;
- video storici o culturali sul rischio che non informano su comportamenti.

**Non sono artefatti affatto** (non vanno in `artefatti`, al più in `note`):
- la **pagina di atterraggio del piano** o la sua scheda in amministrazione trasparente;
- il **comunicato sull'approvazione del piano**;
- notizie su eventi, convegni, esercitazioni;
- materiali generici di altre istituzioni ospitati o linkati dal comune (Vademecum del Dipartimento,
  *Io non rischio* non prodotto dal comune, norme regionali non specifiche per quel territorio). Se
  sono in un formato accessibile, annotalo in `note`: **non** è un formato del comune.

**I sistemi di allertamento** (SMS, app, chiamate automatiche, sirene, Telegram) **non sono
materiali**: vanno in `sistemi_allerta`. Le norme di comportamento contenute negli avvisi di allerta
sono contenuto del sistema e vanno lì.

**Materiale noto solo da un resoconto.** Se un comunicato del comune attesta un opuscolo che non è
online, registralo come artefatto con `noto_da_resoconto: true` e i formati `non_accertato`. **Può
essere sopra soglia** se dal resoconto risultano le due condizioni (funzione informativa,
destinato ai cittadini): quel materiale esiste, anche se noi non lo vediamo.

**Artefatto attestato ma bloccato.** Se una pagina del comune linka un materiale che noi non possiamo
aprire (robots.txt, 403), e l'etichetta o il contesto ne dicono la funzione, trattalo come il
materiale noto da resoconto: registralo con `raggiungibilita: "bloccata_da_noi"`, formati
`non_accertato`, sopra soglia se l'etichetta basta a stabilirne la funzione.

**Amministrazione trasparente.** Se l'unico contesto da cui un materiale è raggiungibile è una pagina
di Amministrazione trasparente (procedimenti, modulistica, atti), registralo come se fosse sopra
soglia ma aggiungi `contesto_trasparenza: true`. **La regola su questo caso non è ancora decisa**: il
campo serve a decidere dopo senza ricodificare.

**Unità di conteggio.** Una serie (otto video della stessa collana, sette guide della stessa
campagna) si registra come **un** artefatto con `n_elementi`; se i formati differiscono fra gli
elementi, si registrano separatamente. Le traduzioni dello stesso materiale non sono artefatti
distinti: vanno in `fmt_lingua_straniera`.

**Contenuti dentro un'app comunale.** Schede di autoprotezione consultabili nell'app in ogni momento,
non solo durante un avviso, sono un materiale; se non hai visto l'app, registrale con
`noto_da_resoconto: true`. Le norme che arrivano solo dentro un avviso restano contenuto del sistema.

**Pagina del comune che rimanda soltanto a materiali di altri enti** (es. al sito del Dipartimento):
non è un artefatto del comune; annotala in `note`.

**Codici colore dell'allerta.** Una pagina che spiega che cosa fare a ciascun livello di allerta è un
materiale (rientra nei «prodotti che spiegano come usare un sistema di allerta»); una pagina che
elenca soltanto i colori, senza comportamenti, è sotto soglia.

**Canali YouTube.** Il dossier elenca i canali ufficiali trovati e i loro video sul tema. Se il
dossier dice che nessun canale è stato trovato ma tu ne vedi uno linkato dal sito, scrivilo in
`dubbi`: non è un'assenza.

## Formati accessibili

- Un formato vale `no` **solo se hai visto l'artefatto** (testo aperto, descrizione completa) e il
  formato non c'è; altrimenti vale `non_accertato`.
- `fmt_lis`: `si` se interprete o LIS sono dichiarati nel titolo o nella descrizione dall'autore;
  in quel caso aggiungi una voce in `da_verificare_umano`.
- `fmt_sottotitoli`: per un video di YouTube l'API vede solo la traccia caricata a parte
  (`sottotitoli_traccia`), **non i sottotitoli impressi nel video**. Quindi:
  - con traccia caricata: `traccia_comune`;
  - senza traccia: `non_accertato`, mai `no`, salvo che la descrizione dica altro;
  - i sottotitoli automatici non contano.
- `testo_estraibile` per PDF e immagini: è riportato nel dossier (`si`, `parziale`, `no`). Un PDF senza
  testo è illeggibile da uno screen reader.
- `info_solo_visiva`: `si` se un'informazione essenziale (per esempio i numeri da chiamare) è data
  solo per immagine; altrimenti `no` o `non_accertato`. Si giudica sull'artefatto, non sulla pagina
  che lo contiene.
- `dichiarazione_accessibilita`: `si` se l'artefatto o la sua pagina dichiarano conformità a
  standard di accessibilità (es. per un corso online); non sostituisce i `fmt_*`.
- Un tutorial accessibile su un sistema di allerta (es. in LIS) **non** rende accessibile il sistema:
  `attenzione_sensoriale` del sistema resta da giudicare sul canale con cui arrivano gli avvisi.

## Esito per comune

| esito | condizione |
|---|---|
| `E1_sopra_soglia` | almeno un artefatto sopra soglia |
| `E2_solo_sotto_soglia` | artefatti trovati, nessuno sopra soglia |
| `E3_assenza_documentata` | sito esplorato, ricerca eseguita, video cercati: nessun artefatto |
| `E4_non_verificabile` | sito o ricerca non eseguibili **per un limite nostro** (robots.txt, 403, errore di rete), e nessun artefatto |

Un blocco di robots.txt o un 403 sono un limite **nostro**, non del comune.

**Chiarimenti v0.3.1 (10/11/2026, additivi: non cambiano le codifiche già fatte).**
- **Sito costruito in JavaScript** (SPA: Kportal, MyPortal e simili; ogni URL restituisce lo stesso
  guscio): è un limite **nostro**, come robots.txt. Se nient'altro emerge, l'esito è `E4`, mai `E3`.
- **Domini dedicati alla protezione civile** del comune (es. un portale «<Comune> non rischia», una
  piattaforma di allerta con sezione di autoprotezione) che compaiono fra i risultati di C7 o fra i
  siti collegati: **aprili**, sono spesso il posto dei materiali.
- **Pagina che risponde 404** dopo un rifacimento del sito: è un fatto del comune (il materiale non è
  più raggiungibile), non un limite nostro.
- **Canali YouTube «ufficiali»**: il dossier li prende dai link del sito o dal titolo; verifica dal
  titolo e dalla descrizione se sono del comune o di un'associazione, di un consiglio, di un altro ente.

**Modifiche v0.3.2 (19/11/2026). Sono CAMBI DI REGOLA: prevalgono su quanto scritto sopra.**
Il registro con le motivazioni è in `pilota/REGISTRO_brief.md` (non leggerlo).

1. **Conta che il cittadino sia informato, non chi ha prodotto il materiale.** Un materiale di
   un altro ente (Dipartimento, *Io non rischio*, Regione, Ministero, ASL, Prefettura, gestori di
   impianti) è **sopra soglia** se il comune **lo propone attivamente ai cittadini**: lo linka o lo
   incorpora in una sua pagina, lo annuncia in una sua notizia, lo distribuisce in una sua
   campagna. Registralo come artefatto con `"autore": "altro_ente"` e `"ente": "…"`; i suoi
   formati (`fmt_lis`, `fmt_easy_to_read`, …) **contano** come formati offerti dal comune.
   Questo sostituisce le righe «materiali generici di altre istituzioni…» e «Pagina del comune che
   rimanda soltanto a materiali di altri enti» di sopra.
   - **Non** è proposto attivamente: un materiale trovato solo dal motore di ricerca o su un sito
     terzo che nessuna pagina del comune linka. Va in `altri_enti_accessibili`, come prima.
   - **Modulo standard di una piattaforma** (per esempio «Sei preparato?» di Municipium, con
     schede del Dipartimento comparse nel menu senza intervento del comune): **non** è proposto
     attivamente, salvo che il comune lo richiami da una sua pagina o notizia o lo abbia
     personalizzato. Registralo sotto soglia con `"motivo_soglia": "modulo standard non promosso"`.
2. **Associazioni.** Un materiale di un'associazione vale come materiale del comune se
   l'associazione opera **per delega o convenzione** del comune, o ha un ruolo nel piano (per
   esempio una funzione del COC). Campo `"delega": "si|non_accertato|n/a"`. Un **gruppo comunale**
   di volontariato è il comune.
3. **Emergenze sanitarie (Covid-19 e simili).** I materiali rientrano, **comprese** le dirette e
   le conferenze stampa del sindaco rivolte alla popolazione. Aggiungi `"emergenza_sanitaria": true`
   (false negli altri casi). Le ondate di calore non sono «emergenza sanitaria» ai fini di questo
   campo: sono un rischio di protezione civile ordinario.
4. **Disabilità o fragilità.** `disabilita_nominata` prende i valori `si|fragilita|no|non_accertato`.
   `fragilita` quando il materiale nomina solo categorie fragili generiche («non autosufficienti»,
   «persone fragili», «soggetti vulnerabili») senza nominare la disabilità.
5. **Canali accessibili: la direzione.** In `sistemi_allerta` aggiungi a ogni sistema
   `"direzione": "ente_cittadino|bidirezionale"`. `ente_cittadino`: l'avviso arriva alla persona
   (SMS, voce, app, sirena). `bidirezionale`: la persona chiede aiuto e riceve risposta (per esempio
   un canale SOS su Telegram o WhatsApp per persone sorde, una videochiamata con la sala operativa).
   `attenzione_sensoriale` si giudica per entrambi, sempre solo se il canale è **dichiarato** per
   persone sorde o cieche. Un **tutorial** che spiega ai cittadini come usare un canale
   bidirezionale vale come un tutorial su un sistema di allerta.
6. **Esito E3.** E3 richiede che **ogni sezione di protezione civile nota** del sito (dal dossier,
   dalla sitemap, dai risultati di ricerca) sia stata aperta. Se una sezione nota è rimasta chiusa
   per un limite nostro (robots.txt, 403, sito in JavaScript, tetto di richieste non compensato da
   un tuo prelievo), l'esito è **E4** e la sezione va in `da_verificare_umano` con l'URL.
7. **Siti in JavaScript e interfacce interne.** Non interrogare le interfacce interne (API) dei
   siti: annota il sito in `da_verificare_umano`, lo guarderà una persona.
8. **Schema.** `fmt_sottotitoli` ammette `n/a` per i materiali che non sono video o audio;
   `autore` ammette anche `intercomunale` (unioni e servizi associati di comuni, che valgono come
   comune).

**Chiarimenti v0.3.2.1 (19/11/2026, additivi).**
- **Crisi idrica** (siccità, razionamenti, regole per il risparmio d'acqua): rientra nel perimetro
  come rischio di protezione civile.
- **Informazione sui rischi senza comportamenti** (mappe o ricerche dei rischi per indirizzo,
  storymap, descrizioni dei rischi del territorio): **sotto soglia**, con `"motivo_soglia":
  "rischi senza comportamenti"`. La condizione 1 richiede indicazioni su che cosa fare.

**Modifiche v0.3.3 (21/11/2026). Prevalgono su quanto scritto sopra.**
1. **Comunicazione di crisi.** Dirette, conferenze stampa e videomessaggi del sindaco o del comune
   alla popolazione **durante un'emergenza in corso** (alluvione, piena, terremoto, incendio, oltre
   al Covid) sono **sopra soglia**, marcati con `"comunicazione_di_crisi": true` (false negli altri
   casi). Per il Covid valgono entrambi i campi.
2. **Esito con soli materiali sotto soglia e una sezione chiusa da noi:** l'esito è **E2**, con la
   sezione in `da_verificare_umano`. E4 resta riservato ai comuni **senza alcun artefatto**.
3. **Portali di allerta di un fornitore adottati dal comune** (dichiarati «soluzione adottata»,
   linkati da pagine o notizie del comune): i loro contenuti sono **proposti attivamente**
   (`autore: altro_ente`, `ente`: il fornitore). Resta non promosso il modulo standard che compare
   nel menu senza intervento del comune.
4. **Coproduzione con un ente:** `"autore": "coproduzione_ente"` per i materiali firmati dal comune
   insieme a un altro ente (Prefettura, Regione, gestore); `ente`: l'altro firmatario.
5. **Perimetro:** rientrano anche gli **ordigni bellici** (evacuazioni per disinnesco),
   l'**inquinamento dell'aria** (consigli durante gli episodi), gli **animali domestici** in
   emergenza e le **epidemie animali** (es. peste suina africana).
6. **Orientamento:** si registra anche quando `disabilita_nominata` = `fragilita`.
7. **Link a una raccolta di un altro ente** (galleria video, sezione di un portale): se il comune la
   linka da una sua pagina, i materiali che contiene sono **proposti attivamente**, e i loro
   formati (per esempio una collana in LIS) contano.

**Modifiche v0.3.4 (24/11/2026). Prevalgono su quanto scritto sopra, comprese le v0.3.3.**
1. **Comunicazione di crisi: decide il contenuto** (sostituisce v0.3.3-1). È sopra soglia, con
   `"comunicazione_di_crisi": true`, un audiovisivo in cui un rappresentante del comune (sindaco,
   giunta, dirigenti, protezione civile) si rivolge ai cittadini durante un'emergenza in corso, in
   **qualsiasi formato** (diretta, conferenza o punto stampa, videomessaggio, servizio del notiziario
   del comune, intervista montata e pubblicata dal comune), **solo se dà informazioni utili ad
   agire**: che cosa fare, dove andare, quali servizi sono attivi, lo stato del pericolo.
   - **Non sono sopra soglia:** ringraziamenti, cronaca, sopralluoghi senza indicazioni, riprese
     dell'evento, sedute consiliari, resoconti di delibere, servizi di testate terze. Si registrano
     sotto soglia con `"motivo_soglia": "crisi senza informazioni utili ad agire"`, se sono sul
     canale del comune.
   - Se il contenuto non si può accertare (descrizione vuota, video non visibile), metti
     `sopra_soglia: "no"` con `"motivo_soglia": "contenuto non accertato"` e una voce in
     `da_verificare_umano`.
2. **Covid: stesso criterio** (restringe v0.3.2-3 per gli audiovisivi). Un audiovisivo Covid del
   comune è sopra soglia solo se dà informazioni utili ad agire; l'annuncio di un servizio attivo
   (spesa a domicilio, numero di assistenza) conta. `emergenza_sanitaria: true` resta.
3. **Ogni link conta** (estende v0.3.2-1 e v0.3.3-7). Ogni link del comune a un sito o a una
   raccolta di un altro ente rende **proposti attivamente** i materiali per i cittadini che contiene,
   comprese:
   - le home dei portali di allerta regionali;
   - gli elenchi di link («Info utili»);
   - i link fatti per un altro scopo (per esempio un questionario).
   Registra **un artefatto per ogni sito o raccolta linkati che contengano materiali per i
   cittadini**, con `autore: altro_ente`, `ente`, `n_elementi` se noto, e i formati che vi trovi
   (`non_accertato` se non l'hai aperto; in quel caso `"raggiungibilita": "verificata"` solo se il
   link risponde). Un sito linkato che non contiene materiali per i cittadini (home istituzionale
   senza sezioni informative note) non si registra. Il **modulo standard di piattaforma** mai
   richiamato dal comune resta sotto soglia come prima.
4. **Inquinamento dell'aria** (precisa v0.3.3-5): sopra soglia i consigli sanitari **e** le misure
   temporanee decise per un episodio (blocchi del traffico, limiti al riscaldamento); i sistemi che
   le comunicano sono sistemi di allerta. Sotto soglia le buone pratiche generiche non legate a un
   episodio (`"motivo_soglia": "buone pratiche generiche"`).
5. **Formati dichiarati e non visti.** Tutti i campi `fmt_*` (tranne `fmt_lingua_straniera`)
   ammettono `dichiarato`: l'autore afferma il formato, ma non l'hai visto. `si` vale solo per ciò
   che hai visto, o che il dossier documenta (traccia caricata, testo aperto). **Eccezione
   invariata:** `fmt_lis` resta `si` quando interprete o LIS sono dichiarati nel titolo o nella
   descrizione **del video stesso**, con la voce in `da_verificare_umano`; usa `dichiarato` per la LIS
   affermata altrove (per esempio in una pagina che presenta una collana). Nuovo campo
   `"fmt_audiodescrizione": "si|dichiarato|no|non_accertato|n/a"` per gli audiovisivi (`n/a` per il
   resto); l'audiodescrizione **non** va in `fmt_braille_audio`.
6. **Coproduzione per attribuzione** (precisa v0.3.3-4): `coproduzione_ente` quando il materiale, o
   la pagina del comune che lo presenta, **attribuisce il contenuto anche a un altro ente** («in
   collaborazione con», «a cura di», loghi leggibili, più enti che intervengono nello stesso
   audiovisivo, misure trasmesse dal comune ma decise da un altro ente). Senza alcuna attribuzione
   l'autore resta `comune`.
7. **Perimetro.**
   - **Dentro:** le epidemie umane trasmesse da vettori (West Nile, Chikungunya, Dengue), e le
     **ordinanze** pubblicate che danno ai cittadini indicazioni di comportamento in un'emergenza.
     L'ordinanza conta come materiale: `tipo: "altro"`, `"motivo_soglia": "ordinanza con
     prescrizioni"`. Vale anche se si trova solo in Amministrazione trasparente, con
     `contesto_trasparenza: true`.
   - **Fuori:** le persone scomparse (non sono un'emergenza collettiva) e l'accoglienza dei profughi.
8. **Destinatario prima della proposta attiva.** Il link del comune decide l'autore, non la soglia:
   un materiale scritto per tecnici o amministrazioni (documenti tecnici, piani, relazioni) resta
   sotto soglia anche se il comune lo linka (`"motivo_soglia": "registro tecnico"`).
9. **`emergenza_sanitaria: true`** solo per le epidemie umane (Covid, arbovirosi). Le epidemie animali
   sono nel perimetro, ma con `false`.

**Chiarimenti v0.3.4.2 (26/11/2026), decisi dall'utente.**
- **Formati di altri enti.** Se un materiale di un altro ente che il comune mette a disposizione
  (link, allegato, raccolta) è in un formato accessibile, il campo `fmt_*` corrispondente vale `si`
  (o `dichiarato`), come per i materiali del comune. Il comune non deve produrlo da sé: conta che lo
  metta a disposizione. Per una raccolta registrata come un solo artefatto basta un elemento nel
  formato, ad esempio un video in LIS su IT-alert: annota quale elemento in `evidenza`. La
  distinzione fra il comune che *produce* e quello che *mette a disposizione* resta affidata ad
  `autore`.
- **Ordinanze antincendio stagionali.** Le ordinanze di prevenzione degli incendi per il periodo di
  pericolo dichiarato (divieti di abbruciamento e di fuochi, obblighi di pulizia dei fondi) sono
  sopra soglia come «ordinanza con prescrizioni» (v0.3.4-7), anche fuori da un incendio in corso.
  Se si ripetono ogni anno, si registrano come una serie (`n_elementi`).

## Output: un file per comune, scritto APPENA finito quel comune

`pilota/materiali_v03/<Comune>.json`, in UTF-8. **Scrivilo prima di passare al comune successivo.**

```json
{
  "comune": "…", "protocollo": "v0.3.4", "codificatore": "<modello>", "data": "AAAA-MM-GG",
  "prelievi_aggiuntivi": 0,
  "canali": {"C1_sito": "esplorato|parziale|bloccato", "C2_video": "…", "C4_allertamento": "…",
             "C7_motore": "…", "note": "…"},
  "artefatti": [{
    "url": "…", "provenienza": "…", "canale": "C1|C2|C7", "titolo": "…", "data": "…",
    "tipo": "opuscolo|pagina_web|video|infografica|audio|altro",
    "autore": "comune|intercomunale|coproduzione_associazione|coproduzione_ente|associazione|altro_ente", "ente": "…", "delega": "si|non_accertato|n/a", "emergenza_sanitaria": false, "comunicazione_di_crisi": false, "destinatario": "cittadinanza|scuole|persone_con_disabilita|altro",
    "sopra_soglia": "si|no", "motivo_soglia": "…", "noto_da_resoconto": false,
    "raggiungibilita": "verificata|bloccata_da_noi", "contesto_trasparenza": false, "n_elementi": 1,
    "dichiarazione_accessibilita": "si|no",
    "fmt_lis": "si|dichiarato|no|non_accertato",
    "fmt_sottotitoli": "impressi|traccia_comune|dichiarato|no|non_accertato|n/a", "sottotitoli_traccia": "si|no|n/a",
    "fmt_easy_to_read": "si|dichiarato|no|non_accertato", "fmt_caa": "si|dichiarato|no|non_accertato",
    "fmt_braille_audio": "si|dichiarato|no|non_accertato", "fmt_audiodescrizione": "si|dichiarato|no|non_accertato|n/a", "fmt_lingua_straniera": [],
    "testo_estraibile": "si|parziale|no|n/a", "info_solo_visiva": "si|no|non_accertato",
    "disabilita_nominata": "si|fragilita|no|non_accertato",
    "orientamento": ["assistenziale", "autoprotettivo", "partecipativo"],
    "evidenza": "citazione breve, senza nomi né indirizzi"
  }],
  "sistemi_allerta": [{"nome": "…", "url": "…", "canali": ["sms","voce","app","email","telegram","sirena","web"],
    "direzione": "ente_cittadino|bidirezionale", "attenzione_mobilita": "si|no|non_accertato", "attenzione_sensoriale": "si|no|non_accertato",
    "evidenza": "…"}],
  "altri_enti_accessibili": [{"url": "…", "ente": "…", "formato": "…"}],
  "da_verificare_umano": [{"dove": "…", "motivo": "…"}],
  "esito": "E1_sopra_soglia|E2_solo_sotto_soglia|E3_assenza_documentata|E4_non_verificabile",
  "motivazione_esito": "…",
  "dubbi": [{"caso": "…", "frase_del_brief_insufficiente": "…"}]
}
```

**Orientamento.** È una lista; registra **ciascuno** degli orientamenti presenti.
- `assistenziale`: la persona con disabilità è oggetto dell'aiuto altrui («aiuta i disabili»).
- `autoprotettivo`: è destinataria diretta («se usi una carrozzina, prepara…»).
- `partecipativo`: concorre a decidere.

La lista resta vuota se la disabilità non è nominata.

**Attenzione dei sistemi di allerta.**
- `attenzione_mobilita`: il sistema individua e avvisa le persone con disabilità, per esempio
  elenchi per chiamate mirate.
- `attenzione_sensoriale`: offre un canale che una persona sorda o cieca può ricevere, ed è
  **dichiarato per loro**. Una generica capacità multicanale non basta.

## Resoconto finale

Per ogni comune riporta:
- l'esito;
- il numero di artefatti sopra e sotto soglia;
- i formati accessibili trovati;
- i prelievi aggiuntivi;
- **ogni dubbio che il brief non ti ha permesso di decidere**, con la frase che non ti è bastata.

Riporta anche **se il dossier era sufficiente**, e che cosa mancava. È lo scopo di questa prova. Non
risolvere i dubbi d'autorità.
