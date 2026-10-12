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
