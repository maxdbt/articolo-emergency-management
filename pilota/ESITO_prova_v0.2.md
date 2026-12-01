# Prova del protocollo v0.2 sui dieci comuni del pilota

**31/10/2026.** Tre agenti Opus 5.5, ciechi rispetto alla Fase 1 e al pilota v0.1, hanno codificato
i dieci comuni partendo dai dossier di `pilota_raccogli.py` (`BRIEF_v0.2.md`). Record in
`pilota/materiali_v02/`. Nessuna chiamata alle API di ricerca durante la codifica.

## 1. Esiti

| comune | v0.2 | v0.1 riallineato | sopra / sotto soglia | LIS | prelievi aggiuntivi | regge su |
|---|---|---|---|---|---|---|
| Trento | E1 | E1 | 11 / 5 | **8** | 11 | sito + video |
| Genova | E1 | E1 | 30 / 5 | 0 | 24 | pagine di 2° livello **non aperte dal dossier** |
| Parma | E1 | E1 | 13 / 5 | 0 | 5 | dossier |
| Pisa | E1 | E1 | 3 / 2 | 0 | 3 | dossier |
| Cagliari | E1 | E4 | 9 / 1 | **1** | 11 | **C2 e C7**: tutorial LIS + 8 tutorial 2015 |
| Bari | E1 | E2 | 2 / 0 | 0 | 14 | due opuscoli **noti solo da comunicati** |
| Caserta | E1 | E4 | 2 / 0 | 0 | 9 | due allegati **in Amministrazione trasparente** (dubbio di contesto) |
| Prato | E1 | E4 | 1 / 2 | 0 | 8 | un link comunale a schede **bloccate da robots.txt** |
| Teramo | E3 | E4 | 0 / 0 | 0 | 12 | — con riserva: canale YouTube del comune non esaminato |
| Milano | E4 | E4 | 0 / 0 | 0 | 4 | 403 su tutto il portale |

**I due controlli positivi sono superati alla cieca**: Trento, gli 8 video LIS; Cagliari, il
tutorial LIS e gli 8 tutorial. **Formati accessibili prodotti dal comune: solo LIS, solo in questi
due.** Nessun easy-to-read, CAA, braille o audio in dieci comuni. A Genova 6 guide al cittadino su 9
sono senza testo estraibile; il Manuale di Parma, in quattro lingue straniere, non nomina mai la
disabilità.

⚠️ **Quattro E1 su otto sono fragili** (Bari, Caserta, Prato, e in parte Cagliari per gli otto
tutorial senza pagina che li proponga): dipendono da regole che il brief non decide (§3).

## 2. Costo

| lotto | comuni | token | durata |
|---|---|---|---|
| A | Trento, Genova, Parma, Pisa | 355.137 | 20 min |
| B | Bari, Cagliari, Teramo | 190.524 | 11 min |
| C | Prato, Caserta, Milano | 206.790 | 9 min |
| **totale** | 10 | **752.451** | |

≈ **75.000 token per comune**; per i 109, ≈ **8 milioni**. Genova (24 prelievi aggiuntivi) mostra
che un dossier incompleto costa: ogni lacuna dello script si paga in token dell'agente.

## 3. Lacune del brief — servono decisioni, non le prendo d'autorità

| # | caso | comuni | proposta |
|---|---|---|---|
| B1 | un materiale **noto solo da resoconto** può fare E1? | Bari, Trento | sì: è la regola del codebook Fase 1 §2.5 («il codice può restare»), formati `non_accertato` |
| B2 | un artefatto **attestato da un link comunale ma bloccato** da robots.txt | Prato | trattarlo come B1 (l'attestazione è del comune), con `bloccato_da_noi: true` |
| B3 | **Amministrazione trasparente** come contesto rivolto ai cittadini | Caserta | da arbitrare: il codebook Fase 1 la esclude per la pagina del piano, non per ogni allegato |
| B4 | **unità di conteggio**: una serie di video è uno o più artefatti? traduzioni? | Trento, Genova, Parma | la serie è un artefatto, con `n_elementi`; le traduzioni sono `fmt_lingua_straniera` |
| B5 | **contenuti permanenti dentro un'app** comunale (schede di autoprotezione) | Teramo, Bari | materiale se consultabili senza un avviso in corso; `non_accertato` se l'app non è vista |
| B6 | **pagina comunale che rimanda solo a materiali di altri enti** | Pisa, Parma | non è un artefatto del comune; si annota |
| B7 | un **«non verificabile da noi» a livello di artefatto** | Genova, Prato | aggiungere `raggiungibilita: verificata|bloccata_da_noi` |
| B8 | **dichiarazione di accessibilità** di un corso (D.Lgs. 82) che nessun campo `fmt_*` copre | Genova | campo `dichiarazione_accessibilita` |
| B9 | il tutorial LIS su un sistema basta per `attenzione_sensoriale` del sistema? | Cagliari | no: il prodotto è accessibile, il canale (SMS) non è dichiarato per i sordi |
| B10 | la spiegazione dei **codici colore** dell'allerta è un «tutorial su un sistema di allerta»? | Pisa | sì se spiega che cosa fare a ciascun colore; no se solo li elenca |

## 4. Lacune del dossier — si correggono nello script (v0.3), senza costi API rilevanti

1. **I canali YouTube ufficiali dei comuni** non sono elencati: a Teramo l'E3 regge su questo
   vuoto, a Bari C2 è scoperto. Rimedio: ricavare il canale dai link del sito e dalla ricerca, e
   leggerne i caricamenti (`playlistItems`, 1 unità di quota a chiamata, contro 100 di una ricerca).
2. **Il tetto di 80 richieste** si è esaurito a Genova sui PDF del piano prima delle pagine «cosa
   fare». Rimedio: coda a priorità — prima le pagine di rischio e comportamento, poi i documenti,
   in fondo i PDF tecnici.
3. **I comunicati che citano opuscoli** non vengono segnalati. Rimedio: segnale
   «opuscolo|vademecum|pieghevole|brochure|distribuit|guida».
4. **I link verso pagine bloccate**: le etichette sono informative (Prato). Rimedio: riportarle.
5. **Formati Office** (.ppsx, .docx) non estratti; **URL con spazi** scartati come `InvalidURL`
   (34 a Caserta): difetti di `pilota_preleva.py`.
6. **Host collegati** (sito della Polizia locale, sito dell'app di allerta): elencare i link
   esterni delle pagine pertinenti.
7. **Il rumore di C7**: articoli su altri comuni con nomi simili. Si tiene: lo scarta l'agente.

## 5. Scostamenti degli agenti dal brief

Due agenti hanno scritto script temporanei fuori da `pilota/` (in `%TEMP%`, poi cancellati); uno ha
creato e subito cancellato una cartella vuota in `C:\Users\07500932`. Uno ha letto un PDF già
archiviato con pypdf e un .ppsx con zipfile, senza nuovi prelievi. Nessuna violazione dei vincoli di
rete o di cecità dichiarata.
