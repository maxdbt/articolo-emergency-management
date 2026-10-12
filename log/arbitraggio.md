# Registro dell'arbitraggio della doppia codifica

Raccoglie le **ambiguità del codebook** segnalate dai secondi codificatori, man mano che
i lotti chiudono, e l'esito dell'arbitraggio. Serve a due cose: decidere i disaccordi, e
alimentare la revisione del codebook con la riga nel registro §8.

> **Statuto.** Le ambiguità qui elencate sono **dati**, non errori degli agenti: il κ
> serve esattamente a scoprire dove le regole non sono univoche. Un dubbio segnalato da un
> codificatore su un caso concreto vale più di una regola scritta a tavolino.

L'arbitraggio si fa **dopo** aver raccolto tutti e 12 i comuni e calcolato il κ, non caso
per caso: una regola decisa su un comune singolo rischia di non reggere sugli altri.

---

## Ambiguità segnalate

### Da `doppia-sonnet55-A` (Milano, Perugia) — 12/10/2026

| # | Campo | Caso | Nota dell'orchestratore |
|---|---|---|---|
| A1 | `piano_presente` | **Milano.** Pagina viva che descrive il piano e un'agenzia in-house (AMAT) che attesta l'aggiornamento in corso, ma **nessuna fonte dà numero e data dell'atto**. Applicata la soglia §2.2 alla lettera → `nr`. Un codificatore che accettasse «l'agenzia attesta l'aggiornamento» arriverebbe a `si` + `attestato_non_pubblicato` | **Disaccordo con la prima codifica, ed è il più importante dei 12.** Da arbitrare col κ: v. §Disaccordi |
| A2 | `piano_tipo_documento` | **Perugia.** Presentazione di 17 pagine in stile slide, articolata in 4 volumi più allegati. Scelto `estratto_sintesi`; un altro codificatore potrebbe scegliere `piano_completo` | Il §2.2 non dà un criterio per distinguere un piano *presentato in forma sintetica* da un *estratto*. Serve una soglia |
| A3 | `coinvolgimento_evidenza_forza` | **Perugia.** Zero osservato, nessuna delibera reperita, e **il capitolo di redazione tace** su chi ha scritto il piano. Usato `piano_capitolo_redazione`, ma il capitolo non dichiara nulla | **Gap reale e con effetto sulla cifra principale dei risultati.** Se il capitolo non dichiara i soggetti, non documenta il processo: il valore corretto sembra `nessuna`. Da fissare, perché la quota di zeri documentati è il risultato di punta |
| A4 | `ostacoli_tecnici` | **Perugia.** WAF F5 che risponde 503 a circa metà delle richieste, anche su `robots.txt`. Non distinguibile un blocco sul nostro IP da uno che colpirebbe anche il cittadino | Tocca R11: la regola distingue ostacoli del comune e ostacoli nostri, ma non dice dove cade un blocco **intermittente e non attribuibile**. Serve un criterio operativo |
| A5 | `cartografie_stato` | `non_censibili` è stato usato per due situazioni opposte: **Perugia** (figure incorporate in un PDF unico, nessuna tavola separata) e **Milano** (nessun documento esistente) | È lo **stesso difetto** che la v1.0 aveva corretto sostituendo lo `0` ambiguo con `cartografie_stato`: il valore riaccorpa «esistono ma non isolabili» e «non esiste niente». Serve un valore nuovo |
| A6 | R1 | **Perugia.** Aperto il PDF per cercare il capitolo di redazione (consentito da R1 dopo la v1.9) e nello sfogliarlo viste le slide dei capitoli di rischio | **Non è un gap:** R1 lo prevede già — «se nel farlo si incontra materiale di contenuto, si annota in `note` come lead per la Fase 2 e non si codifica». L'agente ha fatto la cosa giusta. Al più va reso più visibile |

### Da `doppia-opus-A` (Venezia, Trieste, Pesaro) — 12/10/2026

| # | Campo | Caso | Nota dell'orchestratore |
|---|---|---|---|
| B1 | `coinvolgimento_evidenza_forza` | **Venezia.** Verbale di seduta e **trascrizione integrale (207 pagine) letti**, quindi formalmente `atto`, ma il documento **non dice nulla su chi ha partecipato alla redazione**. Usato `comunicato_comunale` | **È la stessa lacuna di A3, da lato opposto, e insieme fanno una regola sola.** A3: il capitolo di redazione tace. B1: l'atto è stato letto e tace. In entrambi i casi la fonte è solida ma **muta sul processo**, e il campo per la v1.10 misura la solidità della fonte *che documenta il processo*. Da fissare con priorità: è la cifra di punta dei risultati |
| B2 | §3 | **Momento della consultazione.** Usato `comunicato_comunale` a Venezia (consultazione a monte, nov. 2025) e `nessuna` a Trieste (incontro con le circoscrizioni oltre un anno **dopo** l'approvazione) | La distinzione è corretta e il §4 la implica («è informazione a valle, non partecipazione a monte»), ma l'agente ha dovuto dedurla. Da rendere esplicita |
| B3 | `materiali_livello` | **È a valore singolo e deve registrare due cose.** A Trieste convivono pieghevoli da template regionale e una pagina divulgativa comunale; a Pesaro tre materiali di altre istituzioni e le pagine redazionali che li presentano | Difetto di schema: l'enum costringe a scegliere e perde l'altro dato. Candidato a diventare multi-valore |
| B4 | `materiali_livello` | **Manca un livello per «materiale di un'altra istituzione ospitato dal comune».** La regola v1.7 chiede `no` + livello che registri il tipo, ma nessun valore esprime questo tipo | Usato `pagina_web_divulgativa`, che descrive il prodotto comunale e non l'artefatto trovato. Serve un valore nuovo: la regola v1.5 esclude questi materiali, quindi devono essere registrabili |
| B5 | `censimento_tipo` | **Non ha un valore per il caso vuoto.** Con `censimento_persone = nr` e nulla trovato è stato scritto `""` | È lo stesso buco che la v1.1 ha sanato per cinque altri enum, rimasto aperto su questo |
| B6 | `ostacoli_tecnici` | **Nessun valore per il documento in busta di firma digitale.** A Pesaro 6 allegati su 18, **compresa la Relazione Generale**, sono `.p7m`; gli altri 10 sono `.zip` da 40-50 MB | **Ostacolo del comune a tutti gli effetti**: un cittadino senza software di verifica della firma non apre quei file. L'agente ha rispettato il corollario di R11 (enum chiuso, non si inventano valori) e l'ha messo in `note`. Serve il valore |
| B7 | `piano_n_file` | **Quando il WAF impedisce di contare.** A Venezia scritto 1 dichiarandolo limite inferiore; `0` avrebbe significato `attestato_non_pubblicato`, che è falso | Serve una convenzione per il conteggio parziale |
| B8 | `cartografie_stato` | **Tavole dentro archivi.** A Pesaro le tavole sono pubblicate ma dentro `.zip` per rischio: contarle richiederebbe 400 MB e l'apertura del contenuto del piano, che R1 non consente. Usato `non_censibili` | **Terza occorrenza dello stesso difetto (v. A5).** `non_censibili` ormai accorpa: figure dentro un PDF unico, tavole dentro archivi, e nessun documento esistente. Tre situazioni diverse |
| B9 | `robots_blocco` | **Quando l'esclusione non tocca ciò che serve.** Il `robots.txt` di Trieste esclude `/media/`, dove il CMS serve i file di contenuto; nessun percorso `/media/` è stato richiesto, quindi **non** codificato | Scelta corretta e conservativa. Ma la clausola rende non indicizzabili gli allegati del CMS, ed è un dato di reperibilità che andrebbe registrato da qualche parte |

---

## ⚠️ Difetto del codebook accertato — la regola diagnostica del §5 dà un falso positivo

**Non è un'ambiguità, è una regola sbagliata, e va corretta prima di scalare ai 75.**

Il §5 fissa una regola diagnostica in tre passi per i siti che restituiscono un guscio SPA
costante, e il primo passo dice: *«`GET /build.js` → **200** significa MyPortal»*.

**Su Trieste è falso.** Il sito è un guscio Angular costante di 21.541 byte su qualunque
percorso, e `/build.js` risponde **200 perché il catch-all restituisce il guscio stesso**,
non perché sia MyPortal. Un codificatore che applicasse la regola alla lettera
concluderebbe «è MyPortal» e proverebbe la ricetta MyPortal, che non si applica.

La regola era già stata corretta una volta, in v1.6, dopo aver scoperto che l'avvertenza
MyPortal era sovrastimata e che Padova è «il falso amico perfetto». Questo è lo **stesso
errore a un livello più profondo**: il test `/build.js` non discrimina, perché un catch-all
risponde 200 a *qualunque* percorso, `/build.js` compreso.

**Correzione da adottare:** il passo 1 non può essere il codice di stato, deve essere il
**contenuto**. `/build.js` vale come indizio di MyPortal solo se restituisce
**JavaScript** — e non l'HTML del guscio. Verifica da aggiungere: `Content-Type`, oppure
che il corpo non inizi con `<!doctype` o `<html`, oppure che differisca dal corpo servito
su un percorso inesistente.

**Ricetta nuova, ricavata da Trieste e da aggiungere al §5** (piattaforma diversa da
MyPortal, con la stessa patologia del guscio costante):

- `GET /core/entity/it/` → configurazione d'ente, da cui il `code` (per Trieste `032006`,
  che è l'ISTAT);
- `GET /core/page/<code>/<id>/it/` → JSON completo della pagina, con `<id>` ricavato
  dall'ultimo segmento dello slug;
- `/sitemap.xml` è servito e dà il pattern degli URL.

---

## Avvertenza nuova sul §7.3 — attribuzione territoriale sbagliata

L'avvertenza del §7.3 riguarda il **riciclo temporale** dei testi dell'osservatorio di
settore. Caso nuovo, di natura diversa: il file
`abiliaproteggere.net/wp-content/uploads/2026/02/CONSULTA-LA-RELAZIONE-GENERALE-DEL-PIANO.pdf`,
che un motore attribuiva alla revisione del piano di **Venezia**, è in realtà la relazione
tecnica del piano del **Comune di Belluno** (novembre 2025, 187 pagine). Scaricato,
verificato sul frontespizio e scartato.

**Regola da aggiungere:** di ogni documento tratto da una fonte aggregante si verifica il
**frontespizio**, non solo la data. Il §7.3 chiede già di datare rispetto all'atto e di
controllare i tempi verbali; va aggiunto **di quale comune parla**.

Separatamente, un motore ha attribuito alla D.C. 41 di Trieste l'intestazione «Seduta dd.
18 novembre 2024», mentre l'estrazione diretta del PDF mostra «Seduta dd. 16 settembre
2024». **Non** è una discordanza fra fonti istituzionali ex R6-ter: è un errore del nostro
strumento, e per R11 non si registra come dato sul comune.

---

## Esposizione accidentale dichiarata — valutazione

`doppia-opus-A` ha dichiarato che, **dopo aver scritto e chiuso tutti e tre i suoi JSON**,
uno script di validazione con glob su `verifica/*.json` ha stampato una riga di sintesi per
quattro comuni non suoi (`015146`, `042002`, `054039`, `064008`), e che un `ls` iniziale
della radice gli ha mostrato i **nomi** dei file vietati.

**Valutazione: la cecità rispetto alla prima codifica è intatta, e il κ non è
compromesso.** I file visti sono **seconde** codifiche, non la prima; riguardano comuni
fuori dal suo incarico; i suoi tre codici erano già scritti e chiusi. Vedere i nomi dei
file in un `ls` non è leggerne il contenuto.

Provvedimento adottato: ai due agenti dell'ondata 2 è stato prescritto di **non fare glob
su `verifica/*.json`** e di toccare solo i propri file. Da recepire nel §1 del prompt.

La dichiarazione spontanea è il comportamento corretto e va detto nel paper: il protocollo
chiedeva di dichiarare le esposizioni, e l'agente lo ha fatto su un caso che nessuno
avrebbe scoperto.

---

## Disaccordi con la prima codifica

Da compilare con l'output di `scripts/affidabilita.py` dopo i 12 comuni. Annotazione
provvisoria sui casi già visibili:

**Milano `piano_presente`: prima codifica `si` (`attestato_non_pubblicato`), doppia `nr`.**

Il secondo codificatore potrebbe avere ragione, e questo riaprirebbe una normalizzazione
fatta il 12/10. La soglia del §2.2 richiede «l'attestazione **dell'atto specifico, con
numero e data**, da parte di una fonte istituzionale». Su Milano:

- la prima codifica riporta di aver cercato **16.897 atti** di Giunta e Consiglio
  nell'archivio ufficiale senza trovare «nessun atto di approvazione, adozione, indirizzo
  o incarico sul piano»;
- se l'atto non esiste — o non è attestato con numero e data — **la soglia non è
  raggiunta**, e `attestato_non_pubblicato` non si applica;
- Agrigento, Salerno e Pescara, gli altri tre della famiglia, hanno tutti **gli estremi
  dell'atto** attestati da una fonte istituzionale. Milano no.

Se l'arbitraggio conferma, Milano esce dalla famiglia «il piano esiste, non è pubblicato»
e diventa un caso diverso e più grave: **non risulta che il piano esista**. Il §2.2
andrebbe precisato sul punto, perché la v1.5 citava Milano fra i casi d'origine della
regola, e questo è ciò che ha portato alla normalizzazione del 12/10.

⚠️ Resta un'alternativa da verificare prima di decidere: `delibere.comune.milano.it` ha
resettato la connessione, quindi l'archivio delle deliberazioni **non è stato interrogato
in questa sessione**. Se l'atto è lì, il caso torna `si`. Va ritentato prima
dell'arbitraggio: è una verifica a valore alto, perché decide la classificazione del
comune più grande del campione.

---

## Limiti di ambiente di questa sessione, da dichiarare

- **`web.archive.org` fuori dall'allowlist:** il passo 2 del protocollo §5 (Wayback CDX)
  non è stato eseguibile. Gli agenti hanno applicato R11 — nessun `nr` attribuito per
  questo motivo — e hanno abbassato la `confidenza`. Incide soprattutto sull'anno del
  piano di Perugia e sullo stato del piano di Milano.
- **`*.fvg.it` fuori dall'allowlist:** riguarda **Trieste**, il cui piano è pubblicato sul
  repository regionale friulano, l'unica fonte che porterebbe `piano_anno_fonte` al rango
  `delibera`. Il secondo codificatore ha quindi avuto **meno fonti del primo**: un
  eventuale disaccordo su Trieste misura il nostro accesso, non l'ambiguità del codebook,
  e va escluso dal κ o ricodificato.
