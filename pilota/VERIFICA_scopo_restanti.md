# Da guardare a mano: 7 sistemi di allertamento di cui non sappiamo lo scopo

**Stato all'08/12/2026.** Decisione dell'utente: «entrambe le scelte sono sbagliate perché
portano a dare un dato inesatto. Vanno verificate».

Dei 218 sistemi di allertamento, 17 non dicevano a che cosa servissero. **Dieci sono stati
risolti** andando a guardare la fonte (le citazioni sono in `pilota/allerta_scopo.json`, campi
`verificato` ed `evidenza_verifica`). **Questi 7 no, e non possiamo guardarli noi**: il
`robots.txt` di quegli host vieta per nome gli agenti Claude (`ClaudeBot`, `anthropic-ai`,
`Claude-SearchBot`), e la seconda regola del progetto dice che in quel caso non si procede e non
si cambia user-agent. Una persona che apre la pagina nel proprio browser non è un robot: il
divieto riguarda noi, non te.

## Che cosa cercare

Per ciascuno, la domanda è una sola: **questo canale serve ad avvisare la popolazione di un
rischio?** Le risposte possibili sono tre, e corrispondono ai valori del codebook:

- **allerta alla popolazione** — ci passano allerte meteo, avvisi di criticità, chiusure per
  emergenza, bollettini di protezione civile;
- **informazione di servizio** — ci passano notizie, eventi, viabilità, bandi, e le misure sulla
  qualità dell'aria (PM10, antismog): niente rischi per l'incolumità;
- **non determinabile** — non si capisce nemmeno guardando (per esempio il canale è vuoto, o
  non è accessibile neanche a te).

Basta guardare gli ultimi messaggi, o la descrizione del canale. Se trovi **un solo** avviso di
allerta meteo o di criticità, è «allerta alla popolazione».

## I sette

### Canali WhatsApp (5 comuni + 1)

I canali WhatsApp si aprono nel browser o nell'app. `whatsapp.com` vieta `ClaudeBot`.

| # | comune | che cosa dice il nostro record | indirizzo | verdetto |
|---|---|---|---|---|
| 1 | **Caltanissetta** | «Linkato nel piè di pagina del sito ('Seguici su … Whatsapp'); canale di comunicazione istituzionale generale, non dichiarato come sistema di allertamento» | `whatsapp.com/channel/0029Vb39bAPDjiOUdEv1Ls2l` | |
| 2 | **Livorno** | «linkato dalle pagine del sito; non aperto» | `whatsapp.com/channel/0029VaRJ92PBvvshEq3oiZ3O` | |
| 3 | **Parma** | «linkato dalla pagina *Informazione alla popolazione*» — è il canale **della Protezione civile**, quindi è il più probabile fra i cinque | `whatsapp.com/channel/0029VaR51LxCRs1iHajtgc3a` | |
| 4 | **Ragusa** | «link nell'intestazione del sito; uso per allerte non accertato» | `whatsapp.com/channel/0029Vb3pyPGAu3aIaAnA8J1q` | |
| 5 | **Taranto** | «linkato dalla pagina dell'ufficio Protezione civile e dalle notizie di allerta» | `www.whatsapp.com/channel/0029Vac3R6G9RZATHTJYAz1T` | |
| — | *Mantova* | il canale WhatsApp sta nello stesso record del Telegram, che ho verificato (informazione di servizio). Se il WhatsApp invece porta allerte, il record cambia: `whatsapp.com/channel/0029VbCraI12f3ENcuWSeA1w` | | |

### Pagine comunali bloccate (2 comuni)

Questi due siti hanno lo stesso `robots.txt` (template Drupal con la lista «Block Bots that Feed
AI»): `User-agent: *` ci lascerebbe passare, ma `ClaudeBot` e `anthropic-ai` sono vietati per
nome.

| # | comune | che cosa dice il nostro record | indirizzo | verdetto |
|---|---|---|---|---|
| 6 | **Alessandria** | «Pagina *Collegati con la protezione civile*, contenuto non visto, bloccata da robots.txt». Da capire: la pagina offre un servizio di avviso (SMS, app, iscrizione) o è solo un elenco di link? | `www.comune.alessandria.it/servizi/polizia-urbana-e-sicurezza/protezione-civile/collegati-con-la-protezione-civile` | |
| 7 | **Cremona** | «solo etichetta del link nel dossier; non è noto se esista un servizio comunale di avviso (SMS/app) né se la pagina spieghi i comportamenti per codice colore» | `www.comune.cremona.it/schede-informative/allerte-protezione-civile` | |

## Come registro il tuo verdetto

Dimmi comune per comune quale dei tre valori hai visto, con una riga di quello che hai letto.
Lo metto in `pilota/allerta_scopo.json` nei campi `verificato` («verifica umana, GG/MM/2026») ed
`evidenza_verifica`, come già fatto per i dieci risolti e come per le verifiche umane dei
materiali. **Non tocco i JSON dei codificatori.**

Finché un verdetto non c'è, il valore resta `non determinabile`, e il file generato dice che è un
limite della nostra evidenza e non un'assenza di scopo del comune.
