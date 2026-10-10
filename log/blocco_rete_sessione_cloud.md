# Blocco di rete della sessione cloud — 10 ottobre 2026

Verbale di una sessione interrotta. Va tenuto perche' spiega **perche' il kappa non e'
ancora calcolato** e perche' in `verifica/` non c'e' nulla.

## Che cosa si stava facendo

Doppia codifica cieca sui 12 comuni di `campione_interim.md`, con tre agenti lanciati
in parallelo (2 Opus su Venezia/Trieste/Pesaro e Ancona/Avellino/Salerno, 1 Sonnet 5.5
su Milano/Perugia).

## Che cosa ha bloccato

**La policy di rete dell'ambiente cloud nega tutto l'egress non-Anthropic.** Non e' il
WAF di un comune, non e' `robots.txt`, non e' un rate limit: e' il proxy dell'ambiente.

Riscontri, tutti indipendenti:

- il proxy risponde **403 al CONNECT**. Dal suo endpoint di stato,
  `recentRelayFailures` elenca `connect_rejected — gateway answered 403 to CONNECT
  (policy denial or upstream failure)` per `www.comune.venezia.it:443` e
  `web.archive.org:443`;
- verifica diretta su 7 host: `www.comune.torino.it`, `www.comune.firenze.it`,
  `comune.genova.it`, `www.protezionecivile.gov.it`, `web.archive.org`,
  `servizio-nazionale.protezionecivile.gov.it` e **`example.com`** rispondono tutti
  `000`. Anche `example.com`: quindi il blocco e' generale, non un filtro sui domini
  comunali;
- `web.archive.org` non risolve nemmeno il nome host, quindi **la Wayback CDX API —
  passo 2 del protocollo §5 — e' inservibile**;
- i tre agenti hanno riportato lo stesso blocco in modo indipendente prima di essere
  fermati.

**`WebSearch` funziona**, perche' passa dall'API di Anthropic e non dal proxy.

## Perche' ci si e' fermati invece di codificare con la sola `WebSearch`

Questa e' la decisione che conta, e va motivata.

Il protocollo del §5 poggia su strumenti che **tutti** richiedono egress: la ricerca
interna del sito comunale (`?s=`, lo strumento a resa piu' alta), la Wayback CDX, le
verifiche HEAD sui documenti, l'apertura dei materiali comunicativi imposta da
R1-bis(c), la lettura delle delibere. Senza di essi resta solo lo snippet di un motore.

Codificare in quelle condizioni non avrebbe prodotto dati fiacchi: avrebbe prodotto
**dati falsi in una direzione precisa**. Per R4 `nr` non e' un segnaposto, e' una
misura sostanziale: dice *il comune non rende reperibile il documento*, cioe' attribuisce
al comune un deficit di trasparenza. Un `nr` generato dal blocco del **nostro** proxy
attribuirebbe al comune un deficit che e' nostro. Su 12 comuni avrebbe inquinato il
kappa; sui 75 avrebbe inquinato la variabile centrale del paper.

Vale anche il principio che il codebook applica ai gusci SPA (§5): *un ostacolo tecnico
non autorizza mai a codificare `nr`, e' il segnale che serve scavare*. Qui non si poteva
scavare, quindi non si poteva codificare.

## Che cosa e' stato messo in quarantena

L'agente Sonnet, prima di fermarsi, aveva scritto due JSON quasi vuoti (Milano e
Perugia: tutti i campi sostanziali `nr`, `confidenza = bassa`, e un
`ostacoli_tecnici = blocco_egress_sandbox` fuori enum, inventato per segnalare il
problema). Sono stati **spostati fuori da `verifica/`** in
`log/scartati_blocco_rete/`, perche' `scripts/affidabilita.py` seleziona per prefisso
`doppia` del campo `coder` e li avrebbe inclusi, calcolando un kappa su due comuni di
rumore. Si conservano come traccia, non come dati.

## Stato lasciato

- `verifica/` e' **vuota**: nessuna doppia codifica e' stata prodotta.
- `raccolta/` e' **intatta**: 34 comuni, nessuna modifica.
- `censimento_fase1.csv` rigenerato da `consolida.py` e **byte-identico** al committato,
  che conferma l'integrita' della pipeline e dei 34 JSON.

## Che cosa serve per ripartire

Una delle due:

1. **Alzare l'accesso di rete dell'ambiente cloud** — menu dell'ambiente nella barra del
   titolo della sessione, poi *Edit*, voce *Network access*: un livello piu' ampio,
   oppure i domini necessari sotto *Allowed domains* lasciando spuntata la casella dei
   package manager. La lista minima sarebbe molto lunga (109 domini comunali piu'
   `web.archive.org`, `prefettura.interno.gov.it`, i portali regionali e
   `abiliaproteggere.net`), quindi conviene il livello piu' ampio.
2. **Eseguire la raccolta in locale**, dove gli Stadi 4 e l'OCR vanno comunque rifatti:
   `piani/`, `materiali/` e `snapshot/` sono in `.gitignore` e vivono solo sul PC.

## Nota per la nota metodologica del paper

Questo episodio e' citabile come limite di rilevazione, e va distinto con cura dai
limiti che riguardano i comuni: **non dice nulla sui comuni.** Dice che una parte della
rilevazione e' stata eseguita in un ambiente con egress ristretto, e che in quell'ambiente
la codifica e' stata **sospesa invece di essere completata al ribasso**. E' la stessa
distinzione fra assenza osservata e assenza documentata che il §3 applica agli zeri.
