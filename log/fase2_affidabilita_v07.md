# Affidabilita della Fase 2 — doppia codifica cieca

**GENERATO** da `scripts/fase2_affidabilita.py`: non si modifica a mano.

Secondo codificatore: `fase2/verifica_cieca_v07`.

Comuni confrontati: **6** (Ascoli Piceno, Avellino, Caserta, Fermo, Pescara, Trento).

⚠️ Codificati da uno solo e quindi esclusi: primo codificatore ['Agrigento', 'Alessandria', 'Ancona', 'Caltanissetta', 'Campobasso', 'Chieti', 'Cremona', 'Enna', 'Firenze', 'Genova', 'Imperia', 'La Spezia', 'Lecce', 'Lecco', 'Macerata', 'Napoli', 'Novara', 'Pesaro', 'Rieti', 'Roma', 'Taranto', 'Torino', 'Trieste', 'Venezia', 'Vibo Valentia', 'Viterbo']; secondo nessuno.

> ⚠️ **Perche tre coefficienti e non il solo kappa.** Il kappa di Cohen stima la concordanza attesa dai marginali dei due codificatori: quando
> un codificatore usa una sola categoria su tutti i casi, la concordanza attesa coincide con quella osservata e il kappa collassa a 0
> **qualunque sia l'accordo reale**. Su questi dati non e' un'ipotesi: nel pilota `ob_applicabilita_misure` vale 2 in nove casi su nove
> per il primo codificatore. Si riportano quindi anche **AC1 di Gwet** e **Brennan-Prediger**, costruiti per resistere alla prevalenza
> estrema, e la colonna `deg.` segnala i marginali degeneri, dove il kappa **non va letto**.

> ⚠️⚠️ **E un avvertimento sui pesi quadratici, che su QUESTO strumento rendono i coefficienti ingannevoli.** Con quattro categorie il peso di
> un disaccordo di un passo e 1 - 1/9 = **0,889**: un codificatore che dice 1 dove l'altro dice 2 conta quasi come un accordo. Ma il §6 del
> codebook dice che **proprio quel passo** separa l'adempimento formale dalla pianificazione ed e «il discriminante del paper». I pesi
> quadratici attenuano quindi esattamente l'errore che qui conta piu di tutti, e un AC1 «molto buono» puo convivere con un accordo esatto
> del 40%. **La colonna da leggere su questo strumento e `esatto`**, e il §3 di questo rapporto; il coefficiente pesato va riportato ma non
> puo essere il numero di testa. Questo e il rovescio del paradosso di Cohen: la dove il caso faceva sembrare cattivo un accordo buono, qui il peso fa sembrare buono un accordo cattivo.

## Obiettivi — scala 0-3, pesi quadratici

| Variabile | n | accordo | esatto | Cohen | Gwet AC1 | Brennan-Prediger | deg. | Lettura |
|---|---|---|---|---|---|---|---|---|
| `ob_accessibilita_informazioni` | 6 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 |  | molto buono |
| `ob_applicabilita_misure` | 6 | 0,981 | 0,833 | 0,571 | 0,979 | 0,975 |  | molto buono |
| `ob_sistemazione_alloggiativa` | 6 | 0,981 | 0,833 | 0,000 | 0,980 | 0,975 | seconda | molto buono |
| `ob_continuita_terapeutica` | 6 | 0,963 | 0,667 | 0,143 | 0,959 | 0,951 |  | molto buono |
| **tutte insieme** | **24** | **0,981** | **0,833** | 0,692 | **0,978** | 0,975 |  | molto buono |

## Requisiti — scala 0-3, pesi quadratici

| Variabile | n | accordo | esatto | Cohen | Gwet AC1 | Brennan-Prediger | deg. | Lettura |
|---|---|---|---|---|---|---|---|---|
| `req_coordinamento` | 6 | 1,000 | 1,000 | - | 1,000 | 1,000 | entrambe | molto buono |
| `req_reti_supporto` | 6 | 0,926 | 0,333 | 0,368 | 0,906 | 0,901 |  | molto buono |
| `req_dati` | 6 | 0,963 | 0,667 | 0,250 | 0,957 | 0,951 |  | molto buono |
| `req_censimento_risorse` | 6 | 1,000 | 1,000 | - | 1,000 | 1,000 | entrambe | molto buono |
| `req_informazione_sul_piano` | 6 | 0,963 | 0,667 | 0,400 | 0,956 | 0,951 |  | molto buono |
| `req_piano_comunicazione` | 6 | 0,963 | 0,667 | 0,500 | 0,956 | 0,951 |  | molto buono |
| `req_formazione_esercitazioni` | 6 | 0,981 | 0,833 | 0,571 | 0,979 | 0,975 |  | molto buono |
| `req_valutazione_necessita` | 6 | 0,963 | 0,667 | 0,400 | 0,956 | 0,951 |  | molto buono |
| `req_caregiver` | 6 | 0,981 | 0,833 | 0,667 | 0,978 | 0,975 |  | molto buono |
| **tutte insieme** | **54** | **0,971** | **0,741** | 0,607 | **0,965** | 0,962 |  | molto buono |

## Tipi_disabilita — scala 0-3, pesi quadratici

| Variabile | n | accordo | esatto | Cohen | Gwet AC1 | Brennan-Prediger | deg. | Lettura |
|---|---|---|---|---|---|---|---|---|
| `tipo_motoria` | 0 | - | - | - | - | - |  | non definito |
| `tipo_uditiva` | 0 | - | - | - | - | - |  | non definito |
| `tipo_visiva` | 0 | - | - | - | - | - |  | non definito |
| `tipo_intellettiva` | 0 | - | - | - | - | - |  | non definito |
| `tipo_sanitaria` | 0 | - | - | - | - | - |  | non definito |
| **tutte insieme** | **0** | **-** | **-** | - | **-** | - |  | non definito |

## Formati accessibili — nominale

| Variabile | n | accordo | Cohen | Gwet AC1 | Brennan-Prediger | deg. |
|---|---|---|---|---|---|---|
| `fmt_lis` | 0 | - | - | - | - |  |
| `fmt_sottotitoli` | 0 | - | - | - | - |  |
| `fmt_caa` | 0 | - | - | - | - |  |
| `fmt_easy_to_read` | 0 | - | - | - | - |  |
| `fmt_braille` | 0 | - | - | - | - |  |
| `fmt_lingua_straniera` | 0 | - | - | - | - |  |
| `fmt_pittogrammi` | 0 | - | - | - | - |  |
| `fmt_segnale_sonoro` | 0 | - | - | - | - |  |
| **tutti insieme** | **0** | **-** | - | **-** | - |  |

## ⚠️ Il confine fra 1 e 2, isolato

*Il §6 del codebook dice che questo gradino «e il discriminante del paper»: separa il requisito nominato come principio da quello con un
*soggetto responsabile e una procedura. Un coefficiente su tutta la scala lo nasconde, perche gli zeri concordi lo diluiscono.*

Casi in cui **almeno un codificatore** ha assegnato 1 o 2: **67** su 108 codifiche ordinali confrontate.

- accordo esatto su questi casi: **0,731**
- AC1 di Gwet (pesi quadratici): **0,966** — molto buono

**Il caso stretto:** le codifiche in cui *entrambi* hanno detto 1 o 2 sono **55**, e l'accordo fra loro e **0,891**.

### Matrice, limitata alle righe/colonne 1 e 2

| primo \ secondo | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| **0** | 0 | 3 | 0 | 0 |
| **1** | 9 | 42 | 2 | 0 |
| **2** | 0 | 4 | 7 | 0 |
| **3** | 0 | 0 | 0 | 0 |

### I disaccordi che coinvolgono 1 o 2

| comune | variabile | primo | secondo |
|---|---|---|---|
| Ascoli Piceno | `req_reti_supporto` | 1 | 0 |
| Avellino | `ob_applicabilita_misure` | 2 | 1 |
| Avellino | `ob_continuita_terapeutica` | 1 | 0 |
| Avellino | `req_informazione_sul_piano` | 1 | 0 |
| Avellino | `req_reti_supporto` | 1 | 0 |
| Avellino | `req_valutazione_necessita` | 1 | 0 |
| Caserta | `req_piano_comunicazione` | 1 | 0 |
| Caserta | `req_reti_supporto` | 1 | 0 |
| Caserta | `req_valutazione_necessita` | 1 | 0 |
| Fermo | `req_dati` | 2 | 1 |
| Fermo | `req_informazione_sul_piano` | 1 | 0 |
| Fermo | `req_piano_comunicazione` | 0 | 1 |
| Pescara | `ob_continuita_terapeutica` | 2 | 1 |
| Pescara | `ob_sistemazione_alloggiativa` | 2 | 1 |
| Pescara | `req_caregiver` | 0 | 1 |
| Pescara | `req_dati` | 1 | 2 |
| Pescara | `req_formazione_esercitazioni` | 0 | 1 |
| Trento | `req_reti_supporto` | 1 | 2 |

## Tutti i disaccordi, da arbitrare

**18** su 156 confronti.

Per comune: Avellino 5, Pescara 5, Caserta 3, Fermo 3, Ascoli Piceno 1, Trento 1.

Per variabile: `req_reti_supporto` 4, `ob_continuita_terapeutica` 2, `req_dati` 2, `req_informazione_sul_piano` 2, `req_piano_comunicazione` 2, `req_valutazione_necessita` 2, `ob_applicabilita_misure` 1, `ob_sistemazione_alloggiativa` 1, `req_formazione_esercitazioni` 1, `req_caregiver` 1.

| comune | gruppo | variabile | primo | secondo | distanza |
|---|---|---|---|---|---|
| Ascoli Piceno | requisiti | `req_reti_supporto` | 1 | 0 | 1 |
| Avellino | obiettivi | `ob_applicabilita_misure` | 2 | 1 | 1 |
| Avellino | obiettivi | `ob_continuita_terapeutica` | 1 | 0 | 1 |
| Avellino | requisiti | `req_informazione_sul_piano` | 1 | 0 | 1 |
| Avellino | requisiti | `req_reti_supporto` | 1 | 0 | 1 |
| Avellino | requisiti | `req_valutazione_necessita` | 1 | 0 | 1 |
| Caserta | requisiti | `req_piano_comunicazione` | 1 | 0 | 1 |
| Caserta | requisiti | `req_reti_supporto` | 1 | 0 | 1 |
| Caserta | requisiti | `req_valutazione_necessita` | 1 | 0 | 1 |
| Fermo | requisiti | `req_dati` | 2 | 1 | 1 |
| Fermo | requisiti | `req_informazione_sul_piano` | 1 | 0 | 1 |
| Fermo | requisiti | `req_piano_comunicazione` | 0 | 1 | 1 |
| Pescara | obiettivi | `ob_continuita_terapeutica` | 2 | 1 | 1 |
| Pescara | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 1 | 1 |
| Pescara | requisiti | `req_caregiver` | 0 | 1 | 1 |
| Pescara | requisiti | `req_dati` | 1 | 2 | 1 |
| Pescara | requisiti | `req_formazione_esercitazioni` | 0 | 1 | 1 |
| Trento | requisiti | `req_reti_supporto` | 1 | 2 | 1 |

