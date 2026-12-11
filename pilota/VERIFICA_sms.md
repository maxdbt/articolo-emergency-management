# I servizi SMS da provare a mano

*Stato all'11/12/2026. Lista per la verifica umana, generata da `pilota/materiali_v034/` e
`pilota/allerta_scopo.json`. Non è un file generato da uno script del protocollo: le colonne
«che cosa abbiamo registrato» servono a farti confermare o smentire ciò che i codificatori
hanno scritto.*

## Perché questi

Dei 218 sistemi di allertamento censiti, **34 in 31 comuni hanno il canale `sms`**. Sei li ho
tolti dalla lista (sotto, con il motivo): restano **28 servizi in 26 comuni**, tutti in uscita
dall'ente verso il cittadino e tutti codificati `allerta alla popolazione`.

L'SMS conta per la ricerca più di quanto il suo peso numerico suggerisca: è l'unico canale di
massa che **una persona sorda può ricevere** e che **una persona cieca può farsi leggere dal
telefono**. Dove il comune allerta *solo* con la chiamata vocale registrata, chi non sente è
fuori. Per questo la domanda vera non è «esiste il servizio» ma «l'iscrizione è possibile, e
prevede qualcosa per chi ha una necessità specifica».

## Le quattro cose da guardare, per ciascuno

1. **Il servizio esiste ancora?** La pagina si apre, il modulo c'è, l'iscrizione è aperta (non
   «chiusa», non «in aggiornamento», non un 404). Se è morto, dimmelo: vale come reperto, ed è
   già capitato con Alessandria.
2. **Il modulo chiede qualcosa sulla necessità specifica?** Un campo, una casella, una voce su
   disabilità motoria, sordità, cecità, persona allettata, presenza di assistenza. **Questa è
   la domanda che misura la ricerca.** Ascoli Piceno e Fermo risultano averla: confermami che
   sia vero e dimmi come è formulata.
3. **È dichiarato un canale alternativo per chi non può usare quello principale?** Soprattutto
   dove c'è la chiamata vocale: è scritto da qualche parte che chi non sente riceve l'SMS (o un
   fax, o un'app) *al posto* della voce? Livorno lo dichiara; gli altri a quanto pare no.
4. **L'iscrizione è a sua volta una barriera?** Serve SPID/CIE (Genova e Venezia #2 sì)? C'è un
   CAPTCHA? È un PDF da stampare e consegnare a mano? Il modulo è navigabile con la tastiera?
   Un servizio accessibile dietro un'iscrizione inaccessibile resta inaccessibile.

Basta una riga per servizio: «esiste / non esiste», poi le risposte a 2, 3 e 4 dove c'è
qualcosa da dire. Quello che mi scrivi lo registro con le tue parole come
`verificato: verifica umana dell'utente`, come ho fatto per i sette canali di ieri.

## I tre da guardare per primi

Sono quelli che portano un'attenzione **dichiarata** nei nostri dati, e che quindi reggono le
poche cifre che sull'accessibilità dei canali possiamo scrivere nel paper:

- **Livorno — Informa Livorno**: l'unico canale in uscita di tutto il censimento con
  `attenzione_sensoriale: si`. Il reperto dice «esclusivamente per i cittadini non udenti», con
  fax o SMS al posto della telefonata. Da confermare che ci sia ancora e che l'iscrizione
  dedicata sia davvero praticabile.
- **Ascoli Piceno — MAC** e **Fermo — Servizio di allertamento**: i due con
  `attenzione_mobilita: si`. Nel caso di Fermo il modulo dovrebbe chiedere se si convive con
  persone con difficoltà motoria, visiva o uditiva grave: se è vero, è il miglior esempio
  italiano che abbiamo di allertamento profilato, e lo citerei nel paper.

Se uno dei tre non regge, cade una delle poche affermazioni positive della domanda 3: meglio
saperlo adesso.

## La lista

| # | comune | servizio | che cosa abbiamo registrato | indirizzo |
|---|---|---|---|---|
| 1 | **Ascoli Piceno** | MAC - Municipium Alert Center (servizio Alert di Protezione Civile com | mobilita: SI · altri canali: voce, app, email | `https://alert.comune.ap.it/it/page/iscrizione-servizio-alert-di-protezione-civile-comunale` |
| 2 | **Bari** | Bariallerta | sensoriale non_accertato, mobilita non_accertato · altri canali: telegram, app, email | `https://telegram.me/bariallerta` |
| 3 | **Bologna** | Alert System del Comune di Bologna | sensoriale non_accertato, mobilita non_accertato · altri canali: voce | `https://registrazione.alertsystem.it/bologna` |
| 4 | **Brescia** | AvvisaBrescia | sensoriale no, mobilita non_accertato · altri canali: voce, app | `https://comune.brescia.it/it/servizi/avvisabrescia` |
| 5 | **Cagliari** | SMS allerta meteo | sensoriale no, mobilita no · solo SMS | `https://www.comune.cagliari.it/portale/page/it/sms_allerta_meteo` |
| 6 | **Fermo** | Servizio di allertamento e prevenzione della Protezione Civile di Ferm | mobilita: SI · altri canali: email, voce | `https://www.protezionecivilefermo.it/comunica/iscrizione/` |
| 7 | **Genova** | Notifiche per allerta meteo via SMS (allerte arancioni e rosse, iscriz | sensoriale no, mobilita non_accertato · solo SMS | `https://www.comune.genova.it/servizi/giustizia-e-sicurezza-pubblica/notifiche-allerta-meteo` |
| 8 | **Imperia** | Sindaci in Contatto 2.0 | sensoriale no, mobilita non_accertato · altri canali: voce, email | `https://www.comune.imperia.it/it/page/emergenza-imperia-attiva-nuovo-sistema-di-comunicazione` |
| 9 | **La Spezia** | Alert System (ComunicaItalia) | sensoriale non_accertato, mobilita non_accertato · altri canali: voce, email, app | `https://www.comune.laspezia.it/argomenti/protezione-civile/alert-system` |
| 10 | **Livorno** | Informa Livorno - Sistema di allertamento telefonico | sensoriale: SI · altri canali: voce | `https://www.comune.livorno.it/it/servizi/informa-livorno` |
| 11 | **Lucca** | Alert Lucca | sensoriale no, mobilita non_accertato · altri canali: voce | `https://registrazione.alertsystem.it/lucca` |
| 12 | **Macerata** | Alert System (chiamate del sindaco) | sensoriale non_accertato, mobilita non_accertato · altri canali: voce, app | `https://registrazione.alertsystem.it/macerata` |
| 13 | **Mantova** | Nowtice / Allerte Italia | sensoriale no, mobilita non_accertato · altri canali: voce, email | `https://www.comune.mantova.it/it/news/avvisi-ai-cittadini-in-caso-di-emergenza` |
| 14 | **Modena** | Nowtice / Allerte Italia (avvisi di protezione civile del Comune) e Ap | sensoriale no, mobilita non_accertato · altri canali: voce, email, app | `https://www.comune.modena.it/argomenti/protezione-civile/avvisi-ai-cittadini-in-caso-di-emergenza` |
| 15 | **Monza** | Monza SMS | sensoriale no, mobilita non_accertato · solo SMS | `https://www.comune.monza.it/it/page/monza-sms-142761` |
| 16 | **Padova** | Comune allerta - sistema di allarme SMS in caso di emergenza (oltre a  | sensoriale non_accertato, mobilita non_accertato · solo SMS | `https://www.comune.padova.it/servizi/giustizia-e-sicurezza-pubblica/comune-allerta-sistema-di-allarme-sms-caso-di-emergenza` |
| 17 | **Parma** | Alert System (Allertati e protetti) | sensoriale no, mobilita non_accertato · altri canali: voce, app | `https://www.comune.parma.it/it/argomenti/protezione-civile/allertati-e-protetti-con-alert-system` |
| 18 | **Piacenza** | Alert System – Allerte e avvisi in caso di emergenza | sensoriale no, mobilita non_accertato · altri canali: voce, email, app | `https://www.comune.piacenza.it/it/servizi/alert-system` |
| 19 | **Pisa** | AlertPisa (piattaforma Everbridge) | sensoriale no, mobilita non_accertato · altri canali: email, voce, app | `https://www.comune.pisa.it/Servizi/AlertPisa` |
| 20 | **Pistoia** | Alert System (ComunicaItalia) | sensoriale no, mobilita no · altri canali: voce, app | `https://www.comune.pistoia.it/it/documenti_pubblici/informazioni-e-contatti-utili-in-caso-di-allerta-meteo` |
| 21 | **Ravenna** | Alert System (Comune di Ravenna) | sensoriale no, mobilita non_accertato · altri canali: voce | `https://comune.ravenna.it/servizi/giustizia-e-sicurezza-pubblica/iscrizione-ad-alert-system/` |
| 22 | **Rimini** | Alert System® | sensoriale no, mobilita no · altri canali: voce, app | `https://www.comune.rimini.it/servizi/giustizia-e-sicurezza-pubblica/iscriversi-alla-app-del-sistema-di-allerta-comunale-alert` |
| 23 | **Roma** | Piattaforma di comunicazione/avvisi di Protezione Civile (SMS ed email | sensoriale no, mobilita non_accertato · altri canali: email | `https://cloud.comunicazione.comune.roma.it/formProtezioneCivileRoma` |
| 24 | **Taranto** | Municipium Alert Center - sistema integrato di comunicazione e protezi | sensoriale no, mobilita no · altri canali: voce, app, email | `https://sportellotelematico.comune.taranto.it/procedure:s_italia:accesso.servizio.crm` |
| 25 | **Venezia** | SMS ed email di allerta marea (Centro Maree) | sensoriale no, mobilita no · altri canali: email | `https://www.comune.venezia.it/it/content/servizi-allertamento` |
| 26 | **Venezia** | Servizio di allerta rischio idraulico via SMS/email (registrazione SPI | sensoriale no, mobilita non_accertato · altri canali: email | `https://www.comune.venezia.it/it/content/rischio-idraulico-servizio-allerta` |
| 27 | **Venezia** | Sirene e SMS S.I.M.A.G.E. per il rischio industriale di Porto Marghera | sensoriale no, mobilita no · altri canali: sirena | `https://www.comune.venezia.it/it/content/servizio-informativo-sul-rischio-industriale-simage` |
| 28 | **Vicenza** | SMS di allarme (nuovo servizio, iscrizione online per vie di interesse | sensoriale no, mobilita no · solo SMS | `https://www.comune.vicenza.it/Servizi/SMS-di-allarme` |

## I sei che ho tolto, e perché

- **Brindisi** — Allerta via SMS e WhatsApp (Meteo City Alert): l'indirizzo e' un articolo di stampa: il servizio e' noto solo da un titolo, non c'e' una pagina da provare
- **Livorno** — Servizio Covid di assistenza in LIS per persone sorde (SMS e: l'etichetta `sms` e' un artefatto dell'enumerazione: il servizio Covid era in videochiamata (difetto noto)
- **Messina** — Alert System (servizio automatico di allerta, annualità 2024: l'indirizzo e' una determina di acquisto in amministrazione trasparente, non una pagina del servizio
- **Pescara** — Allertamento previsto dal piano comunale (SMS, mail, messagg: il piano PREVEDE SMS, mail e messaggi vocali: non risulta una pagina di iscrizione
- **Reggio nell'Emilia** — IT-alert: IT-alert: sistema nazionale in cell-broadcast, nessuna iscrizione da testare
- **Terni** — IT-alert (sistema nazionale), attivato nell'esercitazione PE: IT-alert: come sopra, qui attestato solo da un'esercitazione

Questi non sono «non verificati»: sono fuori dalla verifica perché non c'è un servizio da
provare. Restano nel censimento con il loro reperto.
