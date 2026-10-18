# Comunicazione accessibile e accessibilità dei documenti

Rassegna del 18/10/2026. ⚠️ Stato di verifica dichiarato fonte per fonte, come nelle altre.

---

## Il reperto che lega i due temi, e che va sfruttato

**Le Indicazioni operative 2025 prescrivono sia i formati comunicativi accessibili sia
l'accessibilità del piano come documento.** Verificato sul testo ufficiale:

> «*impiego di interpreti in Lingua dei segni-LIS/LIS tattile; utilizzo della CAA […] e del
> linguaggio "Easy to read"*» · «*i sistemi di allerta o di allarme accessibili*» · «*il
> messaggio di allertamento o di allarme deve essere chiaro e intellegibile*»

e, sul piano come artefatto:

> «*deve tenere conto dell'accessibilità dei contenuti e della fruibilità delle informazioni
> secondo quanto indicato dalle Linee guida sull'accessibilità degli strumenti informatici
> del 10 gennaio 2020 e dalla legge n. 4 del 9 gennaio 2004 […] le immagini devono essere
> descritte con un'alternativa testuale, i video sottotitolati, gli allegati devono essere
> riportati in un formato accessibile. Il Piano deve essere facilmente rintracciabile e
> identificabile, possibilmente raggiungibile dall'home page del sito web istituzionale*»

**L'accessibilità del documento non è un tema che aggiungiamo noi: è un requisito della
stessa norma di cui misuriamo l'attuazione.** E le Indicazioni prevedono anche
«*l'identificazione delle figure di prossimità in grado di supportare le persone con
disabilità*», che corrisponde esattamente alla distinzione fra semplificazione del testo e
mediazione interpersonale documentata dalla letteratura.

## Gli obblighi che già gravano sui comuni

**Direttiva (UE) 2016/2102**, GU UE L 327/1 del 2.12.2016. *Verificata alla fonte* tramite
il servizio CELLAR dell'Ufficio delle pubblicazioni UE.

- **Art. 3 punto 1**: «ente pubblico» comprende «**le autorità regionali o locali**» → i
  comuni sono soggetti obbligati in modo diretto.
- **Considerando 19**: il contenuto dei siti comprende «**documenti e moduli scaricabili**»
  → i PDF pubblicati sono contenuto del sito ai fini della direttiva.
- **Art. 1 par. 4 lett. a)** — l'esclusione per i file anteriori al 23 settembre 2018 vale
  «**a meno che tali contenuti non siano necessari per i processi amministrativi attivi**».
  ⚠️ **Argomento forte:** un piano di emergenza vigente è per definizione necessario a un
  processo amministrativo attivo, quindi **l'esenzione per data non lo copre**, anche se il
  PDF è anteriore al 2018.
- **Art. 1 par. 4 lett. d)**: l'esclusione delle carte è **condizionata** («a condizione che
  le informazioni essenziali siano fornite in modalità digitale accessibile»), non assoluta
  → rilevante per le cartografie allegate ai piani.
- **Art. 5**: l'«onere sproporzionato» va **dichiarato** nella dichiarazione di
  accessibilità, con le alternative accessibili.

**Linee guida AgID sull'accessibilità degli strumenti informatici** (atto amministrativo
generale vincolante ex d.lgs. 106/2018). *Verificate alla fonte.* Per i documenti non web il
riferimento tecnico è il **capitolo 10 della EN 301 549**. E c'è un obbligo alternativo
decisivo:

> «*Se un documento non risponde ai criteri di accessibilità, ovvero è disponibile solo in
> formato non accessibile è necessario fornire in formato accessibile un contenuto testuale
> che ne riepiloghi il contenuto (sommario) e che sia fornita una modalità accessibile di
> contatto con l'amministrazione*»

⚠️ **Un piano in PDF non accessibile, senza sommario accessibile e senza canale di contatto,
è una doppia inadempienza, non una sola.**

**AgID** richiede inoltre la **dichiarazione di accessibilità** entro il 23 settembre di
ogni anno e gli **obiettivi di accessibilità** entro il 31 marzo, che riguardano
esplicitamente anche i «**documenti digitali**» e non solo i siti.

## Perché un PDF taggato non è un PDF accessibile

È il punto in cui l'articolo è più esposto a un revisore tecnico. Due fonti verificate
reggono l'argomento senza bisogno d'altro.

**W3C, Techniques for WCAG 2.2** — le 23 tecniche PDF (PDF1–PDF23) mostrano che la struttura
dei tag è **una** condizione fra molte, ciascuna indipendente e separatamente verificabile:
ordine di lettura (PDF3), titolo del documento (PDF18), lingua di default (PDF16) e dei
passaggi (PDF19), intestazioni marcate (PDF9), tabelle (PDF6), liste (PDF21), testo
alternativo (PDF1), immagini decorative come artefatto (PDF4), **OCR su PDF scansionato
(PDF7)**, campi modulo (PDF10, PDF12).

→ **Un documento può avere un albero dei tag completo e fallire su ordine di lettura,
titolo, lingua, tabelle e OCR.** Nessuna di queste condizioni è desumibile dalla presenza
dei tag.

**W3C, WCAG2ICT (Group Note, 11 dicembre 2025)** — due affermazioni utili:

> «*the equivalent unit of conformance for non-web documents is a single document*»

> «***conformance with WCAG 2 requires that only accessibility-supported ways of using
> technologies are relied upon*** *to satisfy the success criteria*»

→ La conformità richiede che le tecnologie assistive **funzionino effettivamente** con quel
contenuto: un tag presente ma malformato o non supportato non soddisfa nulla.

Nota utile al codebook: EN 301 549 e la Section 508 **escludono** per i documenti non web i
criteri 2.4.1, 2.4.5, 3.2.3 e 3.2.4 — da non applicare, per non penalizzare i comuni su
criteri non pertinenti.

⚠️ **Matterhorn Protocol** (PDF Association) sarebbe la citazione più efficiente — circa un
terzo delle condizioni di fallimento del PDF/UA **non è accertabile automaticamente** — ma
`pdfa.org` risponde 403 su tutto e **non è stato verificato**. Le due fonti W3C qui sopra
reggono comunque l'argomento.

## Comunicazione accessibile — le fonti principali

| | Fonte | Che cosa dà |
|---|---|---|
| **A1** | Neuhauser et al. (2013), *PLoS ONE*, 8(2), e55614, DOI 10.1371/journal.pone.0055614 | **Il precedente metodologico diretto**: misura disponibilità e leggibilità di materiali di emergenza reali per persone sorde. Legittima l'operazione «misurare invece di descrivere» |
| **A2** | Cooper et al. (2026), *IJDRR*, 137, 106095, DOI 10.1016/j.ijdrr.2026.106095 | Quattro aree di carenza negli allertamenti per persone sorde e sordocieche; riduce la fiducia nel sistema e la capacità di azione protettiva. *Verificato a livello di abstract* |
| **A3** | Buell et al. (2020), *JARID*, 33(2), 219-231, DOI 10.1111/jar.12666 | **RCT** sull'easy-read: distingue l'effetto del formato da quello della mediazione interpersonale |
| **A4** | Bennett et al. (2018), *IJMED*, 36(1), 71-87, DOI 10.1177/028072701803600104 | Per chi ha una lingua dei segni come prima lingua, sottotitoli e SMS **non** sono un canale equivalente. **È la fonte che giustifica LIS e sottotitoli come due variabili distinte nel codebook** |

**Lo scarto fra menzione e operatività**, che è lo stesso che misuriamo: **Gershon et al.
(2021)**, *Journal of Emergency Management*, 19(1), 7-20 — il 63% degli uffici locali
dichiara piani che trattano la disabilità, ma **solo il 41% ha procedure operative
dettagliate**. E **Mambetkadyrov et al. (2025)**, *IJDRR*, 130, 105808 — le pratiche di
inclusione risultano largamente non attuate, per vincoli finanziari e di personale.

⚠️ **Cautela sull'easy-read.** Iacono (2026) e Buell et al. (2024) mostrano che le linee
guida poggiano su una base empirica contestata e che la semplificazione può avere effetti
non voluti. **Il codebook misura la conformità a una prescrizione normativa, non l'efficacia
comunicativa**: va scritto esplicitamente, altrimenti un revisore userà la distinzione
contro l'articolo.

## Accessibilità dei documenti pubblici — le fonti principali

- **Iannuzzi, Manca, Paternò & Santoro (2025)**, «Combined accessibility validation and
  monitoring of web sites and PDF documents», *Universal Access in the Information Society*,
  24(3), 2315-2334, DOI 10.1007/s10209-025-01194-7 (CC-BY). — **Il precedente diretto,
  italiano, peer-reviewed**: l'accessibilità di un ente non si misura sul sito ma sul sito
  **e** sui PDF collegati. ⚠️ *Le cifre del corpo non vanno usate finché non recuperate per
  via consentita — vedi la nota sul protocollo.*
- **Iannuzzi et al. (2025)**, *ACM Journal on Responsible Computing*, 2(3), DOI
  10.1145/3762815 — panorama aggiornato dell'accessibilità delle PA italiane.
- **Valtolina & Fratus (2022)**, *Digital Government: Research and Practice*, 3(3), DOI
  10.1145/3528380 — **l'unico studio peer-reviewed sui comuni italiani** come unità di
  analisi dell'accessibilità digitale. Il termine di confronto naturale.
- **Gambino, Pirrone & Di Giorgio (2016)**, *UAIS*, 15(2), 305-312, DOI
  10.1007/s10209-014-0381-0 — profondità storica: la non conformità delle PA italiane è
  documentata da oltre un decennio.
- **Fischer, Lundell & Gamalielsson (2023)**, DOI 10.4018/ijsr.329605 — su PDF di PA: la
  conformità **dichiarata** e quella **verificata** divergono.

## La lacuna, che è la rivendicazione di novità

Quattro ricerche indipendenti non hanno trovato:

1. **nessuno studio peer-reviewed che misuri il contenuto di inclusione della disabilità nei
   piani di emergenza comunali.** La letteratura si ferma un passo prima e misura **i
   gestori, non i piani** — con esiti autodichiarati, che il dato 63%/41% di Gershon mostra
   essere sovrastimati;
2. **nessuno studio che misuri l'accessibilità tecnica dei piani come classe documentale.**
   Chi misura i PDF della PA italiana lo fa per dominio e in modo indifferenziato; chi
   misura i comuni italiani misura le **pagine**, non gli allegati;
3. **nessuno studio che congiunga le due dimensioni** — che cosa il piano *dice* sulla
   comunicazione accessibile, e se il piano *stesso* sia accessibile a chi di quella
   comunicazione è destinatario.

**La rivendicazione da scrivere è questa, stretta e verificabile** — non «primo studio
sull'inclusività dei piani»:

> primo studio che misura congiuntamente, sull'universo dei capoluoghi italiani, la
> prescrizione di formati comunicativi accessibili nei piani e l'accessibilità documentale
> del piano come artefatto, rispetto a una norma che impone entrambe le cose nello stesso
> atto.

## Tre limiti da dichiarare, non da aggirare

- **Il nesso con l'esito è fragile.** Non risulta uno studio rigoroso che leghi la mancata
  ricezione dell'allerta alla mortalità. L'articolo può affermare che l'informazione
  inaccessibile **ritarda e ostacola l'azione protettiva**; non che uccida in una
  proporzione quantificata.
- **L'evidenza sull'easy-read è contestata** (vedi sopra).
- **Non risultano valutazioni dell'accessibilità di IT-alert** per utenti sordociechi, né
  valutazioni nazionali sistematiche dell'accessibilità del sistema di allarme pubblico. Se
  l'articolo tocca l'allertamento, la lacuna va nominata.
