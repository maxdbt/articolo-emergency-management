# Registro delle versioni del brief di codifica dei materiali

Materiale supplementare: è questo registro, non la tabella finale, che rende la misura
contestabile. Per ogni modifica: che cosa cambia, perché, da quale caso nasce, se è un **cambio
di regola** (impone di ricodificare i comuni toccati) o un **chiarimento additivo** (no).

| versione | data | modifica | tipo | caso d'origine e motivazione |
|---|---|---|---|---|
| v0.3 | 01/11/2026 | Brief B1-B10 per la codifica dai dossier | — | approvato dall'utente (`PROTOCOLLO_v0.2.md` §10) |
| v0.3.1 | 10/11/2026 | Siti in JavaScript = limite nostro (E4, mai E3); aprire i domini dedicati alla protezione civile; 404 = fatto del comune; verificare la titolarità dei canali YouTube | chiarimento additivo | Avellino, Barletta, Belluno (siti SPA); materiali su domini dedicati visibili solo in C7 |
| v0.3.2-1 | 19/11/2026 | **Materiali di altri enti proposti attivamente dal comune sono sopra soglia** (`autore: altro_ente`), e i loro formati contano come formati offerti dal comune. Non contano i materiali trovati solo per ricerca né i moduli standard di piattaforma non richiamati dal comune | **cambio di regola** | Decisione dell'utente: «è importante che il cittadino sia informato, non chi lo faccia; è intelligente sfruttare risorse che già ci sono», coerente con il decreto, che chiede che le persone siano informate. Casi: Chieti (quaderno *Io non rischio* proposto in una notizia), Gorizia (pagina che rimanda a *Io non rischio*), Lucca e Massa (video in LIS del Dipartimento linkati da pagine del comune). La distinzione `autore` permette in analisi due misure: il comune che **informa** e il comune che **produce** |
| v0.3.2-2 | 19/11/2026 | Materiali di associazioni con delega, convenzione o ruolo nel piano valgono come comune; il gruppo comunale è il comune | **cambio di regola** | Padova (gruppo comunale con dominio proprio, codificato comune) contro Modena (codificato associazione); Macerata (schede di un'associazione con funzione nel COC) |
| v0.3.2-3 | 19/11/2026 | Materiali Covid inclusi, comprese dirette e conferenze del sindaco, con `emergenza_sanitaria: true` | **cambio di regola** | Latina (27 dirette con LIS, sopra soglia) contro L'Aquila (27 conferenze con LIS, sotto soglia); Padova (2 video di comportamenti in LIS). Scelta dell'utente: tutto sopra soglia, con il campo per poter escludere in analisi |
| v0.3.2-4 | 19/11/2026 | `disabilita_nominata` = `fragilita` per categorie fragili generiche; in analisi conta con la disabilità | **cambio di regola** | «Non autosufficienti»: sì a Ferrara, Messina, Perugia; no a Oristano. Il decreto parla di fragilità |
| v0.3.2-5 | 19/11/2026 | Campo `direzione` dei sistemi (`ente_cittadino` / `bidirezionale`); tutorial su canali bidirezionali = tutorial su sistema di allerta | **cambio di regola** | Monza (Telegram SOS per persone sorde codificato attenzione sensoriale), Pescara (WhatsApp videochiamate), Lecco (VideoLIS sul canale SOS, sotto soglia), Livorno (fax/SMS per non udenti che ricevono l'allerta) |
| v0.3.2-6 | 19/11/2026 | E3 solo se ogni sezione di protezione civile nota è stata aperta; altrimenti E4 con la sezione in `da_verificare_umano` | **cambio di regola** | Nuoro (E3 con la pagina del vecchio portale bloccata) e Lodi (tetto del raccoglitore, compensato dai prelievi). R11: un limite nostro non produce assenza |
| v0.3.2-7 | 19/11/2026 | Niente interrogazione delle interfacce interne dei siti in JavaScript: si passa alla verifica umana | **cambio di regola** | La Spezia (opuscolo trovato via `++api++`) contro Campobasso (astensione). La Spezia resta: il materiale è quello che una persona vede con il browser |
| v0.3.2-8 | 19/11/2026 | `fmt_sottotitoli` ammette `n/a`; `autore` ammette `intercomunale` | chiarimento additivo | Caserta, Lecco (sottotitoli di un PDF codificati `no`); Ferrara, Forlì (servizi associati e unioni) |
| v0.3.2.1 | 19/11/2026 | Crisi idrica nel perimetro; informazione sui rischi senza comportamenti sotto soglia | chiarimento additivo (il brief taceva sulla crisi idrica; la condizione 1 già richiedeva comportamenti) | Decisione dell'utente. Ragusa (regole di risparmio idrico non registrate), Prato («I rischi di casa tua», ricerca per indirizzo messa sopra soglia), Ravenna (storymap dei rischi sopra soglia per etichetta): da allineare nella revisione |
| — | 19/11/2026 | Estrazione del testo dei PDF con pypdf | dichiarazione, nessuna ricodifica | Usata solo per Enna, Fermo, Ferrara il 15/11; vietata dal 16/11. Nessun esito dipende da essa |

## Verifica umana

Dal 19/11/2026 ciò che lo strumento non raggiunge (robots.txt, 403, siti in JavaScript, video) è
guardato da una persona e registrato in `pilota/VERIFICA_UMANA_v03.md`, separato dalla codifica
cieca, per misurare di quanto la verifica umana sposta la misura.
