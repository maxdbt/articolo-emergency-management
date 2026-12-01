# Protocollo v0.2 — materiali comunicativi e formati accessibili, sui 109

**31/10/2026.** Sostituisce la v0.1 per la raccolta sui 109 comuni, che le regole di decisione della
v0.1 hanno reso obbligatoria (`ESITO_pilota_v0.1.md` §7.4). La v0.1 resta valida per il pilota e
non si riscrive. Le modifiche sono **tutte motivate da un caso del pilota**: il registro è al §9.

## 1. L'architettura: lo script raccoglie, l'agente giudica

Nel pilota gli agenti hanno speso la maggior parte del lavoro a navigare i siti, e due lotti su
quattro sono stati fermati da limiti tecnici (un modello non disponibile, una conversazione troppo
grande). Nella v0.2 la parte meccanica è di uno script deterministico, `scripts/pilota_raccogli.py`,
che produce per ogni comune un **dossier** (`pilota/dossier/<Comune>.md` + `.json`). L'agente
(Opus, cieco rispetto alla Fase 1) legge il dossier e codifica; apre con `pilota_preleva.py` solo ciò
che il dossier gli indica come da approfondire.

Lo script raccoglie, rispettando i vincoli del §8:

| canale | come |
|---|---|
| **C1 sito comunale** | `sitemap.xml` (e indici di sitemap) filtrata per parole chiave; poi esplorazione della sezione di protezione civile fino a 3 livelli, solo link pertinenti; tetto 80 pagine |
| **C2 video** | YouTube Data API: due ricerche per comune («<Comune> protezione civile», «<Comune> protezione civile LIS lingua dei segni») + i video incorporati nelle pagine di C1 |
| **C4 allertamento** | dalle pagine di C1 e C7 che nominano allerta, SMS, app, Telegram, iscrizione |
| **C7 motore di ricerca** | le **12 query della v0.1, invariate**, via Brave Search API; si aprono i risultati sul dominio del comune o che nominano il comune e un formato accessibile |
| C3 social, C5 regionale, C6 associazioni | dai risultati di C7; i social **non si aprono** |

Per ogni documento candidato il dossier riporta: URL, pagina di provenienza, titolo, tipo, **se il
testo è estraibile**, le prime righe di testo, le parole chiave di accessibilità e disabilità trovate.

## 2. Che cosa conta come materiale — soglia invariata, con due precisazioni

La soglia è quella della Fase 1 (codebook §2.5), trascritta nel brief. Due precisazioni nate dal
pilota:

- **La pagina di atterraggio del piano e il comunicato sull'approvazione del piano non sono
  artefatti** (codebook §2.5, v1.12). La v0.1 li metteva sotto soglia: era un errore (Cagliari,
  Caserta).
- ⚠️ **Un prodotto che spiega ai cittadini come usare un sistema di allerta è un materiale
  comunicativo**, sopra soglia se ne ha le due condizioni. **Decisione dell'utente, 31/10/2026**,
  caso d'origine: il «*LIS Tutorial. Come registrarsi al servizio SMS Allerta Meteo*» del Comune di
  Cagliari. Il §2.5 del codebook esclude **i sistemi** di allerta — l'app, l'SMS, la sirena — non i
  prodotti che insegnano a usarli: per una persona sorda un tutorial in LIS sull'iscrizione è la
  porta d'accesso all'allerta stessa. ⚠️ **Per la Fase 1 è un cambio di regola** (codebook v1.28),
  da registrare dall'istanza principale con la ricodifica dei comuni toccati.

## 3. Formati accessibili — un campo diviso in due

| campo | valori | perché |
|---|---|---|
| `fmt_sottotitoli` | `impressi` · `traccia_comune` · `automatici` · `no` · `non_accertato` | la v0.1 aveva un solo valore. L'API di YouTube vede solo la **traccia** caricata; i sottotitoli **impressi** li vede solo chi guarda (Trento: impressi, verificati a vista); quelli **automatici** di YouTube non sono una scelta del comune (Cagliari) |
| `fmt_lis` | `si` · `no` · `non_accertato` | `si` solo con interprete visto o dichiarato dall'autore nel titolo/descrizione; `si` da titolo va confermato a vista |
| `testo_estraibile` | `si` · `no` · `parziale` | **nuovo**: a Genova 6 guide su 7 sono solo immagine. Un PDF senza testo è illeggibile da uno screen reader, qualunque cosa contenga |
| `info_solo_visiva` | `si` · `no` · `non_accertato` | **nuovo**: un'informazione essenziale data solo per immagine (Cagliari, i numeri di pubblica utilità nel tutorial) |
| `fmt_easy_to_read`, `fmt_caa`, `fmt_braille_audio`, `fmt_lingua_straniera` | come v0.1 | — |

## 4. Orientamento — si registra la presenza di ciascuno

`orientamento` diventa una lista: `assistenziale`, `autoprotettivo`, `partecipativo`, o vuota.
Caso d'origine: il Manuale di Parma contiene sia «*IN CASO DI DISABILITÀ … PREPARA*» sia «*AIUTA
GLI ANZIANI E LE PERSONE CON DISABILITÀ*». È ciò che il codebook di Fase 2 (§4 F3) già prescrive.

## 5. Sistemi di allerta — attenzione scomposta

`attenzione_disabilita` diventa due campi: `attenzione_mobilita` (il «Gruppo 3» di Genova) e
`attenzione_sensoriale` (canali per chi non sente o non vede). Coincide con la distinzione della
codifica delle tecnologie fra **allerta mirata** e **canale accessibile**.

## 6. Altri casi chiusi dal pilota

- **Materiale noto solo da resoconto** (opuscoli di Bari attestati da comunicati): si applica il
  §2.5 del codebook — il codice può restare, i formati sono `non_accertato`.
- **Materiale di un altro ente dentro un percorso comunale** (*Io non rischio* in LIS a Genova): non
  è un formato del comune; si annota.
- **Materiali per le scuole**: sopra soglia, `destinatario: scuole`.
- **Video storici o culturali** sul rischio (Trento, «La città e il fiume»): non informano su
  comportamenti → sotto soglia. *Verifica umana del 31/10.*
- **Norme di comportamento dentro gli avvisi di allerta** (Teramo): contenuto del sistema di allerta,
  non artefatto; si annota in `sistemi_allerta`.

## 7. Esiti

| esito | condizione |
|---|---|
| `E1_sopra_soglia` | almeno un artefatto sopra soglia |
| `E2_solo_sotto_soglia` | artefatti trovati, nessuno sopra soglia |
| `E3_assenza_documentata` | C1 esplorato, **C7 eseguito**, C2 eseguito, nessun artefatto |
| `E4_non_verificabile` | C1 o C7 non eseguibile per un limite nostro, nessun artefatto |

Con C7 e C2 via API, `E3` torna assegnabile.

## 8. Vincoli — invariati

robots.txt prima di ogni richiesta a un sito (`pilota_preleva.py`, regole generiche e degli agenti
Claude); ~1 richiesta al secondo per host; `From` dichiarato; due tentativi; niente CAPTCHA, niente
WAF aggirati, niente alias; nessun nome di persone con disabilità né indirizzo di aree di emergenza.
Le chiavi API si leggono da variabili d'ambiente e non si scrivono su disco.

## 9. Registro delle modifiche rispetto alla v0.1

| § | modifica | tipo | caso d'origine |
|---|---|---|---|
| 1 | raccolta affidata a uno script, agente solo giudice | metodo | lotto A interrotto per dimensione; token |
| 1 | C7 via Brave Search API, C2 via YouTube Data API | metodo | WebSearch «VPCSC»; YouTube rediretto dal proxy |
| 2 | pagina di atterraggio e comunicato sul piano non sono artefatti | **correzione di un errore della v0.1** | Cagliari, Caserta |
| 2 | il tutorial su un sistema di allerta è un materiale | **cambio di regola** (decisione dell'utente) | Cagliari, LIS Tutorial SMS |
| 3 | sottotitoli in cinque valori; `testo_estraibile`; `info_solo_visiva` | chiarimento additivo | Trento, Cagliari, Genova |
| 4 | orientamento come lista | chiarimento additivo | Parma |
| 5 | attenzione dei sistemi di allerta scomposta | chiarimento additivo | Genova |
| 6 | cinque casi di confine decisi | chiarimento additivo | Bari, Genova, Trento, Teramo |
| 7 | E3 di nuovo assegnabile | conseguenza del §1 | — |

## 10. Revisione v0.3 (01/11/2026) — dopo la prova sui dieci comuni

Motivata da `ESITO_prova_v0.2.md`. Raccolta: `pilota_raccogli.py` v0.3; codifica: `BRIEF_v0.3.md`.

| modifica | tipo | caso d'origine |
|---|---|---|
| materiale noto da resoconto può essere sopra soglia (B1) | **decisione dell'utente**, coerente con il codebook Fase 1 §2.5 | Bari, Trento |
| artefatto attestato da un link comunale ma bloccato = come B1, con `raggiungibilita: bloccata_da_noi` (B2) | **decisione dell'utente** | Prato |
| allegato raggiungibile solo da Amministrazione trasparente: registrato con `contesto_trasparenza`, **regola non ancora decisa** (B3) | sospeso, senza ricodifica futura | Caserta |
| serie = un artefatto con `n_elementi`; traduzioni in `fmt_lingua_straniera` (B4) | chiarimento additivo | Trento, Genova, Parma |
| schede permanenti in un'app = materiale (B5) | chiarimento additivo | Teramo, Bari |
| pagina che rimanda solo ad altri enti non è artefatto (B6) | chiarimento additivo | Pisa, Parma |
| `dichiarazione_accessibilita` (B8); tutorial accessibile ≠ sistema accessibile (B9); codici colore con comportamenti = materiale (B10) | chiarimento additivo | Genova, Cagliari, Pisa |
| raccolta: canali YouTube ufficiali letti per intero; coda a priorità (pagine per i cittadini e loro documenti prima dei PDF tecnici); segnale «materiali citati»; etichette dei link bloccati; siti collegati; formati Office; URL con spazi | metodo | Teramo, Bari, Genova, Caserta, Prato |

Le decisioni B1-B10 sono state approvate dall'utente il 01/11/2026 sulle proposte del rapporto; per
B3 non c'era una proposta e il caso resta aperto.
