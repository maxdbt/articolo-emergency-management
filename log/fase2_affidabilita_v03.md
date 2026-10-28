# Affidabilita della Fase 2 — doppia codifica cieca

**GENERATO** da `scripts/fase2_affidabilita.py`: non si modifica a mano.

Secondo codificatore: `fase2/verifica_cieca_v03`.

Comuni confrontati: **12** (Alessandria, Ascoli Piceno, Avellino, Caserta, Enna, Fermo, Genova, Pescara, Rieti, Trento, Trieste, Venezia).

⚠️ Codificati da uno solo e quindi esclusi: primo codificatore ['Agrigento', 'Ancona', 'Caltanissetta', 'Campobasso', 'Chieti', 'Cremona', 'Firenze', 'La Spezia', 'Lecce', 'Lecco', 'Macerata', 'Napoli', 'Pesaro', 'Roma', 'Taranto', 'Torino', 'Vibo Valentia']; secondo ['_campione.json'].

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
| `ob_accessibilita_informazioni` | 12 | 0,870 | 0,333 | 0,282 | 0,842 | 0,827 |  | molto buono |
| `ob_applicabilita_misure` | 12 | 0,963 | 0,667 | 0,333 | 0,957 | 0,951 |  | molto buono |
| `ob_sistemazione_alloggiativa` | 12 | 0,833 | 0,250 | -0,038 | 0,792 | 0,778 |  | buono |
| `ob_continuita_terapeutica` | 12 | 0,935 | 0,417 | 0,300 | 0,920 | 0,914 |  | molto buono |
| **tutte insieme** | **48** | **0,900** | **0,417** | 0,398 | **0,872** | 0,867 |  | molto buono |

## Requisiti — scala 0-3, pesi quadratici

| Variabile | n | accordo | esatto | Cohen | Gwet AC1 | Brennan-Prediger | deg. | Lettura |
|---|---|---|---|---|---|---|---|---|
| `req_coordinamento` | 12 | 0,880 | 0,167 | 0,381 | 0,845 | 0,840 |  | molto buono |
| `req_reti_supporto` | 11 | 0,980 | 0,818 | 0,828 | 0,975 | 0,973 |  | molto buono |
| `req_dati` | 12 | 0,898 | 0,333 | 0,450 | 0,868 | 0,864 |  | molto buono |
| `req_censimento_risorse` | 12 | 0,907 | 0,417 | 0,118 | 0,886 | 0,877 |  | molto buono |
| `req_informazione_sul_piano` | 12 | 0,935 | 0,417 | 0,276 | 0,921 | 0,914 |  | molto buono |
| `req_piano_comunicazione` | 12 | 0,926 | 0,333 | 0,284 | 0,910 | 0,901 |  | molto buono |
| `req_formazione_esercitazioni` | 12 | 0,750 | 0,000 | 0,173 | 0,679 | 0,667 |  | discreto, SOTTO SOGLIA |
| `req_valutazione_necessita` | 12 | 0,889 | 0,250 | 0,415 | 0,857 | 0,852 |  | molto buono |
| **tutte insieme** | **95** | **0,895** | **0,337** | 0,423 | **0,863** | 0,860 |  | molto buono |

## Tipi_disabilita — scala 0-3, pesi quadratici

| Variabile | n | accordo | esatto | Cohen | Gwet AC1 | Brennan-Prediger | deg. | Lettura |
|---|---|---|---|---|---|---|---|---|
| `tipo_motoria` | 12 | 0,935 | 0,667 | 0,682 | 0,918 | 0,914 |  | molto buono |
| `tipo_uditiva` | 12 | 0,972 | 0,750 | 0,700 | 0,967 | 0,963 |  | molto buono |
| `tipo_visiva` | 12 | 0,972 | 0,750 | 0,591 | 0,968 | 0,963 |  | molto buono |
| `tipo_intellettiva` | 12 | 0,981 | 0,833 | 0,733 | 0,978 | 0,975 |  | molto buono |
| `tipo_sanitaria` | 12 | 0,917 | 0,500 | 0,325 | 0,895 | 0,889 |  | molto buono |
| **tutte insieme** | **60** | **0,956** | **0,700** | 0,626 | **0,946** | 0,941 |  | molto buono |

## Formati accessibili — nominale

| Variabile | n | accordo | Cohen | Gwet AC1 | Brennan-Prediger | deg. |
|---|---|---|---|---|---|---|
| `fmt_lis` | 12 | 0,917 | 0,478 | 0,910 | 0,875 |  |
| `fmt_sottotitoli` | 12 | 1,000 | - | 1,000 | 1,000 | entrambe |
| `fmt_caa` | 12 | 1,000 | - | 1,000 | 1,000 | entrambe |
| `fmt_easy_to_read` | 12 | 1,000 | - | 1,000 | 1,000 | entrambe |
| `fmt_braille` | 12 | 1,000 | - | 1,000 | 1,000 | entrambe |
| `fmt_lingua_straniera` | 12 | 0,500 | 0,100 | 0,000 | 0,000 |  |
| `fmt_pittogrammi` | 12 | 0,917 | 0,000 | 0,909 | 0,833 | seconda |
| `fmt_segnale_sonoro` | 12 | 1,000 | - | 1,000 | 1,000 | entrambe |
| **tutti insieme** | **96** | **0,917** | 0,433 | **0,912** | 0,889 |  |

## ⚠️ Il confine fra 1 e 2, isolato

*Il §6 del codebook dice che questo gradino «e il discriminante del paper»: separa il requisito nominato come principio da quello con un
*soggetto responsabile e una procedura. Un coefficiente su tutta la scala lo nasconde, perche gli zeri concordi lo diluiscono.*

Casi in cui **almeno un codificatore** ha assegnato 1 o 2: **157** su 204 codifiche ordinali confrontate.

- accordo esatto su questi casi: **0,306**
- AC1 di Gwet (pesi quadratici): **0,858** — molto buono

**Il caso stretto:** le codifiche in cui *entrambi* hanno detto 1 o 2 sono **93**, e l'accordo fra loro e **0,516**.

### Matrice, limitata alle righe/colonne 1 e 2

| primo \ secondo | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| **0** | 0 | 8 | 2 | 0 |
| **1** | 29 | 30 | 7 | 0 |
| **2** | 11 | 38 | 18 | 0 |
| **3** | 0 | 3 | 11 | 0 |

### I disaccordi che coinvolgono 1 o 2

| comune | variabile | primo | secondo |
|---|---|---|---|
| Alessandria | `ob_accessibilita_informazioni` | 1 | 0 |
| Alessandria | `ob_applicabilita_misure` | 2 | 1 |
| Alessandria | `ob_continuita_terapeutica` | 1 | 0 |
| Alessandria | `ob_sistemazione_alloggiativa` | 2 | 0 |
| Alessandria | `req_censimento_risorse` | 2 | 1 |
| Alessandria | `req_coordinamento` | 2 | 0 |
| Alessandria | `req_formazione_esercitazioni` | 2 | 0 |
| Alessandria | `req_informazione_sul_piano` | 2 | 1 |
| Alessandria | `req_piano_comunicazione` | 2 | 1 |
| Alessandria | `req_valutazione_necessita` | 1 | 0 |
| Ascoli Piceno | `ob_accessibilita_informazioni` | 3 | 1 |
| Ascoli Piceno | `ob_sistemazione_alloggiativa` | 2 | 1 |
| Ascoli Piceno | `req_coordinamento` | 2 | 1 |
| Ascoli Piceno | `req_dati` | 3 | 2 |
| Ascoli Piceno | `req_formazione_esercitazioni` | 3 | 2 |
| Ascoli Piceno | `req_informazione_sul_piano` | 2 | 1 |
| Ascoli Piceno | `req_piano_comunicazione` | 2 | 1 |
| Ascoli Piceno | `req_reti_supporto` | 0 | 1 |
| Ascoli Piceno | `req_valutazione_necessita` | 3 | 2 |
| Ascoli Piceno | `tipo_intellettiva` | 2 | 1 |
| Ascoli Piceno | `tipo_motoria` | 3 | 2 |
| Ascoli Piceno | `tipo_sanitaria` | 0 | 2 |
| Ascoli Piceno | `tipo_uditiva` | 2 | 1 |
| Ascoli Piceno | `tipo_visiva` | 2 | 1 |
| Avellino | `ob_accessibilita_informazioni` | 1 | 0 |
| Avellino | `ob_continuita_terapeutica` | 0 | 1 |
| Avellino | `ob_sistemazione_alloggiativa` | 2 | 1 |
| Avellino | `req_formazione_esercitazioni` | 2 | 0 |
| Avellino | `req_informazione_sul_piano` | 2 | 1 |
| Avellino | `req_piano_comunicazione` | 2 | 1 |
| Avellino | `tipo_motoria` | 0 | 1 |
| Avellino | `tipo_sanitaria` | 0 | 1 |
| Caserta | `ob_accessibilita_informazioni` | 1 | 0 |
| Caserta | `ob_continuita_terapeutica` | 0 | 1 |
| Caserta | `ob_sistemazione_alloggiativa` | 2 | 1 |
| Caserta | `req_coordinamento` | 1 | 0 |
| Caserta | `req_dati` | 0 | 1 |
| Caserta | `req_formazione_esercitazioni` | 1 | 0 |
| Caserta | `req_piano_comunicazione` | 2 | 1 |
| Caserta | `req_valutazione_necessita` | 1 | 0 |
| Caserta | `tipo_motoria` | 0 | 2 |
| Caserta | `tipo_sanitaria` | 0 | 1 |
| Enna | `ob_accessibilita_informazioni` | 1 | 0 |
| Enna | `ob_applicabilita_misure` | 2 | 1 |
| Enna | `ob_sistemazione_alloggiativa` | 2 | 0 |
| Enna | `req_censimento_risorse` | 1 | 0 |
| Enna | `req_coordinamento` | 2 | 1 |
| Enna | `req_dati` | 1 | 2 |
| Enna | `req_formazione_esercitazioni` | 1 | 0 |
| Enna | `req_informazione_sul_piano` | 2 | 1 |
| Enna | `req_piano_comunicazione` | 2 | 1 |
| Enna | `req_valutazione_necessita` | 1 | 0 |
| Enna | `tipo_sanitaria` | 0 | 1 |
| Enna | `tipo_visiva` | 1 | 0 |
| Fermo | `ob_accessibilita_informazioni` | 1 | 0 |
| Fermo | `ob_applicabilita_misure` | 2 | 1 |
| Fermo | `ob_continuita_terapeutica` | 2 | 1 |
| Fermo | `req_censimento_risorse` | 2 | 1 |
| Fermo | `req_coordinamento` | 2 | 1 |
| Fermo | `req_dati` | 2 | 1 |
| Fermo | `req_formazione_esercitazioni` | 1 | 0 |
| Fermo | `req_piano_comunicazione` | 2 | 1 |
| Fermo | `req_valutazione_necessita` | 1 | 0 |
| Fermo | `tipo_sanitaria` | 2 | 1 |
| Genova | `ob_accessibilita_informazioni` | 1 | 0 |
| Genova | `ob_continuita_terapeutica` | 1 | 0 |
| Genova | `ob_sistemazione_alloggiativa` | 2 | 1 |
| Genova | `req_censimento_risorse` | 2 | 1 |
| Genova | `req_coordinamento` | 2 | 1 |
| Genova | `req_dati` | 3 | 1 |
| Genova | `req_formazione_esercitazioni` | 2 | 0 |
| Genova | `req_informazione_sul_piano` | 2 | 1 |
| Genova | `req_piano_comunicazione` | 3 | 2 |
| Genova | `req_reti_supporto` | 1 | 2 |
| Genova | `tipo_intellettiva` | 1 | 0 |
| Pescara | `req_censimento_risorse` | 1 | 2 |
| Pescara | `req_coordinamento` | 3 | 2 |
| Pescara | `req_dati` | 1 | 2 |
| Pescara | `req_formazione_esercitazioni` | 2 | 0 |
| Pescara | `req_piano_comunicazione` | 3 | 2 |
| Pescara | `req_valutazione_necessita` | 1 | 2 |
| Pescara | `tipo_visiva` | 1 | 0 |
| Rieti | `ob_sistemazione_alloggiativa` | 2 | 1 |
| Rieti | `req_censimento_risorse` | 2 | 0 |
| Rieti | `req_coordinamento` | 2 | 1 |
| Rieti | `req_dati` | 1 | 2 |
| Rieti | `req_formazione_esercitazioni` | 1 | 0 |
| Rieti | `req_informazione_sul_piano` | 2 | 1 |
| Rieti | `req_valutazione_necessita` | 1 | 0 |
| Rieti | `tipo_uditiva` | 1 | 0 |
| Trento | `ob_accessibilita_informazioni` | 3 | 1 |
| Trento | `ob_applicabilita_misure` | 3 | 2 |
| Trento | `ob_continuita_terapeutica` | 2 | 1 |
| Trento | `ob_sistemazione_alloggiativa` | 2 | 1 |
| Trento | `req_censimento_risorse` | 2 | 1 |
| Trento | `req_coordinamento` | 3 | 2 |
| Trento | `req_formazione_esercitazioni` | 2 | 0 |
| Trento | `req_informazione_sul_piano` | 3 | 2 |
| Trento | `req_valutazione_necessita` | 2 | 0 |
| Trento | `tipo_motoria` | 3 | 2 |
| Trento | `tipo_uditiva` | 2 | 1 |
| Trieste | `ob_sistemazione_alloggiativa` | 2 | 0 |
| Trieste | `req_coordinamento` | 1 | 0 |
| Trieste | `req_formazione_esercitazioni` | 1 | 0 |
| Venezia | `ob_continuita_terapeutica` | 1 | 0 |
| Venezia | `req_dati` | 1 | 2 |
| Venezia | `req_formazione_esercitazioni` | 1 | 0 |
| Venezia | `req_valutazione_necessita` | 1 | 0 |
| Venezia | `tipo_sanitaria` | 1 | 0 |

## Tutti i disaccordi, da arbitrare

**117** su 300 confronti.

Per comune: Ascoli Piceno 15, Enna 12, Genova 12, Trento 12, Alessandria 11, Caserta 11, Fermo 11, Avellino 8, Rieti 8, Pescara 8, Venezia 6, Trieste 3.

Per variabile: `req_formazione_esercitazioni` 12, `req_coordinamento` 10, `ob_sistemazione_alloggiativa` 9, `req_valutazione_necessita` 9, `ob_accessibilita_informazioni` 8, `req_dati` 8, `req_piano_comunicazione` 8, `ob_continuita_terapeutica` 7, `req_censimento_risorse` 7, `req_informazione_sul_piano` 7, `tipo_sanitaria` 6, `fmt_lingua_straniera` 6, `ob_applicabilita_misure` 4, `tipo_motoria` 4, `tipo_uditiva` 3, `tipo_visiva` 3, `req_reti_supporto` 2, `tipo_intellettiva` 2, `fmt_lis` 1, `fmt_pittogrammi` 1.

| comune | gruppo | variabile | primo | secondo | distanza |
|---|---|---|---|---|---|
| Alessandria | formati | `fmt_lingua_straniera` | prescritto | assente | - |
| Alessandria | obiettivi | `ob_accessibilita_informazioni` | 1 | 0 | 1 |
| Alessandria | obiettivi | `ob_applicabilita_misure` | 2 | 1 | 1 |
| Alessandria | obiettivi | `ob_continuita_terapeutica` | 1 | 0 | 1 |
| Alessandria | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 0 | 2 |
| Alessandria | requisiti | `req_censimento_risorse` | 2 | 1 | 1 |
| Alessandria | requisiti | `req_coordinamento` | 2 | 0 | 2 |
| Alessandria | requisiti | `req_formazione_esercitazioni` | 2 | 0 | 2 |
| Alessandria | requisiti | `req_informazione_sul_piano` | 2 | 1 | 1 |
| Alessandria | requisiti | `req_piano_comunicazione` | 2 | 1 | 1 |
| Alessandria | requisiti | `req_valutazione_necessita` | 1 | 0 | 1 |
| Ascoli Piceno | formati | `fmt_pittogrammi` | prescritto | assente | - |
| Ascoli Piceno | obiettivi | `ob_accessibilita_informazioni` | 3 | 1 | 2 |
| Ascoli Piceno | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 1 | 1 |
| Ascoli Piceno | requisiti | `req_coordinamento` | 2 | 1 | 1 |
| Ascoli Piceno | requisiti | `req_dati` | 3 | 2 | 1 |
| Ascoli Piceno | requisiti | `req_formazione_esercitazioni` | 3 | 2 | 1 |
| Ascoli Piceno | requisiti | `req_informazione_sul_piano` | 2 | 1 | 1 |
| Ascoli Piceno | requisiti | `req_piano_comunicazione` | 2 | 1 | 1 |
| Ascoli Piceno | requisiti | `req_reti_supporto` | 0 | 1 | 1 |
| Ascoli Piceno | requisiti | `req_valutazione_necessita` | 3 | 2 | 1 |
| Ascoli Piceno | tipi_disabilita | `tipo_intellettiva` | 2 | 1 | 1 |
| Ascoli Piceno | tipi_disabilita | `tipo_motoria` | 3 | 2 | 1 |
| Ascoli Piceno | tipi_disabilita | `tipo_sanitaria` | 0 | 2 | 2 |
| Ascoli Piceno | tipi_disabilita | `tipo_uditiva` | 2 | 1 | 1 |
| Ascoli Piceno | tipi_disabilita | `tipo_visiva` | 2 | 1 | 1 |
| Avellino | obiettivi | `ob_accessibilita_informazioni` | 1 | 0 | 1 |
| Avellino | obiettivi | `ob_continuita_terapeutica` | 0 | 1 | 1 |
| Avellino | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 1 | 1 |
| Avellino | requisiti | `req_formazione_esercitazioni` | 2 | 0 | 2 |
| Avellino | requisiti | `req_informazione_sul_piano` | 2 | 1 | 1 |
| Avellino | requisiti | `req_piano_comunicazione` | 2 | 1 | 1 |
| Avellino | tipi_disabilita | `tipo_motoria` | 0 | 1 | 1 |
| Avellino | tipi_disabilita | `tipo_sanitaria` | 0 | 1 | 1 |
| Caserta | formati | `fmt_lingua_straniera` | assente | prescritto | - |
| Caserta | obiettivi | `ob_accessibilita_informazioni` | 1 | 0 | 1 |
| Caserta | obiettivi | `ob_continuita_terapeutica` | 0 | 1 | 1 |
| Caserta | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 1 | 1 |
| Caserta | requisiti | `req_coordinamento` | 1 | 0 | 1 |
| Caserta | requisiti | `req_dati` | 0 | 1 | 1 |
| Caserta | requisiti | `req_formazione_esercitazioni` | 1 | 0 | 1 |
| Caserta | requisiti | `req_piano_comunicazione` | 2 | 1 | 1 |
| Caserta | requisiti | `req_valutazione_necessita` | 1 | 0 | 1 |
| Caserta | tipi_disabilita | `tipo_motoria` | 0 | 2 | 2 |
| Caserta | tipi_disabilita | `tipo_sanitaria` | 0 | 1 | 1 |
| Enna | obiettivi | `ob_accessibilita_informazioni` | 1 | 0 | 1 |
| Enna | obiettivi | `ob_applicabilita_misure` | 2 | 1 | 1 |
| Enna | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 0 | 2 |
| Enna | requisiti | `req_censimento_risorse` | 1 | 0 | 1 |
| Enna | requisiti | `req_coordinamento` | 2 | 1 | 1 |
| Enna | requisiti | `req_dati` | 1 | 2 | 1 |
| Enna | requisiti | `req_formazione_esercitazioni` | 1 | 0 | 1 |
| Enna | requisiti | `req_informazione_sul_piano` | 2 | 1 | 1 |
| Enna | requisiti | `req_piano_comunicazione` | 2 | 1 | 1 |
| Enna | requisiti | `req_valutazione_necessita` | 1 | 0 | 1 |
| Enna | tipi_disabilita | `tipo_sanitaria` | 0 | 1 | 1 |
| Enna | tipi_disabilita | `tipo_visiva` | 1 | 0 | 1 |
| Fermo | formati | `fmt_lingua_straniera` | prescritto | assente | - |
| Fermo | obiettivi | `ob_accessibilita_informazioni` | 1 | 0 | 1 |
| Fermo | obiettivi | `ob_applicabilita_misure` | 2 | 1 | 1 |
| Fermo | obiettivi | `ob_continuita_terapeutica` | 2 | 1 | 1 |
| Fermo | requisiti | `req_censimento_risorse` | 2 | 1 | 1 |
| Fermo | requisiti | `req_coordinamento` | 2 | 1 | 1 |
| Fermo | requisiti | `req_dati` | 2 | 1 | 1 |
| Fermo | requisiti | `req_formazione_esercitazioni` | 1 | 0 | 1 |
| Fermo | requisiti | `req_piano_comunicazione` | 2 | 1 | 1 |
| Fermo | requisiti | `req_valutazione_necessita` | 1 | 0 | 1 |
| Fermo | tipi_disabilita | `tipo_sanitaria` | 2 | 1 | 1 |
| Genova | formati | `fmt_lingua_straniera` | prescritto | assente | - |
| Genova | obiettivi | `ob_accessibilita_informazioni` | 1 | 0 | 1 |
| Genova | obiettivi | `ob_continuita_terapeutica` | 1 | 0 | 1 |
| Genova | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 1 | 1 |
| Genova | requisiti | `req_censimento_risorse` | 2 | 1 | 1 |
| Genova | requisiti | `req_coordinamento` | 2 | 1 | 1 |
| Genova | requisiti | `req_dati` | 3 | 1 | 2 |
| Genova | requisiti | `req_formazione_esercitazioni` | 2 | 0 | 2 |
| Genova | requisiti | `req_informazione_sul_piano` | 2 | 1 | 1 |
| Genova | requisiti | `req_piano_comunicazione` | 3 | 2 | 1 |
| Genova | requisiti | `req_reti_supporto` | 1 | 2 | 1 |
| Genova | tipi_disabilita | `tipo_intellettiva` | 1 | 0 | 1 |
| Pescara | formati | `fmt_lingua_straniera` | prescritto | assente | - |
| Pescara | requisiti | `req_censimento_risorse` | 1 | 2 | 1 |
| Pescara | requisiti | `req_coordinamento` | 3 | 2 | 1 |
| Pescara | requisiti | `req_dati` | 1 | 2 | 1 |
| Pescara | requisiti | `req_formazione_esercitazioni` | 2 | 0 | 2 |
| Pescara | requisiti | `req_piano_comunicazione` | 3 | 2 | 1 |
| Pescara | requisiti | `req_valutazione_necessita` | 1 | 2 | 1 |
| Pescara | tipi_disabilita | `tipo_visiva` | 1 | 0 | 1 |
| Rieti | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 1 | 1 |
| Rieti | requisiti | `req_censimento_risorse` | 2 | 0 | 2 |
| Rieti | requisiti | `req_coordinamento` | 2 | 1 | 1 |
| Rieti | requisiti | `req_dati` | 1 | 2 | 1 |
| Rieti | requisiti | `req_formazione_esercitazioni` | 1 | 0 | 1 |
| Rieti | requisiti | `req_informazione_sul_piano` | 2 | 1 | 1 |
| Rieti | requisiti | `req_valutazione_necessita` | 1 | 0 | 1 |
| Rieti | tipi_disabilita | `tipo_uditiva` | 1 | 0 | 1 |
| Trento | formati | `fmt_lis` | prescritto_attuato | previsto_futuro | - |
| Trento | obiettivi | `ob_accessibilita_informazioni` | 3 | 1 | 2 |
| Trento | obiettivi | `ob_applicabilita_misure` | 3 | 2 | 1 |
| Trento | obiettivi | `ob_continuita_terapeutica` | 2 | 1 | 1 |
| Trento | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 1 | 1 |
| Trento | requisiti | `req_censimento_risorse` | 2 | 1 | 1 |
| Trento | requisiti | `req_coordinamento` | 3 | 2 | 1 |
| Trento | requisiti | `req_formazione_esercitazioni` | 2 | 0 | 2 |
| Trento | requisiti | `req_informazione_sul_piano` | 3 | 2 | 1 |
| Trento | requisiti | `req_valutazione_necessita` | 2 | 0 | 2 |
| Trento | tipi_disabilita | `tipo_motoria` | 3 | 2 | 1 |
| Trento | tipi_disabilita | `tipo_uditiva` | 2 | 1 | 1 |
| Trieste | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 0 | 2 |
| Trieste | requisiti | `req_coordinamento` | 1 | 0 | 1 |
| Trieste | requisiti | `req_formazione_esercitazioni` | 1 | 0 | 1 |
| Venezia | formati | `fmt_lingua_straniera` | prescritto | assente | - |
| Venezia | obiettivi | `ob_continuita_terapeutica` | 1 | 0 | 1 |
| Venezia | requisiti | `req_dati` | 1 | 2 | 1 |
| Venezia | requisiti | `req_formazione_esercitazioni` | 1 | 0 | 1 |
| Venezia | requisiti | `req_valutazione_necessita` | 1 | 0 | 1 |
| Venezia | tipi_disabilita | `tipo_sanitaria` | 1 | 0 | 1 |

