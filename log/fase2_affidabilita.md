# Affidabilita della Fase 2 — doppia codifica cieca

**GENERATO** da `scripts/fase2_affidabilita.py`: non si modifica a mano.

Secondo codificatore: `fase2/verifica_cieca`.

> ⚠️⚠️ **QUESTA TORNATA NON MISURA LA RIPRODUCIBILITA' DELLA SCALA.** Lo strumento cieco con cui e' stata prodotta era redatto da uno script che
> cancellava gli **enunciati di regola** insieme ai verdetti sui casi (difetto 44 in `log/difetti_strumenti.md`): il §7.1 — che dice che un testo
> di indirizzo privo di soggetto e procedura vale 1 e non 2, cioe **la regola del gradino 1/2** — e il §6.1 per intero erano in bianco, come
> «il CODICE-OMESSO e' come 2, piu'...». L'accordo qui sotto e' quindi fra un codificatore che aveva la regola e uno che non l'aveva, e **non va
> citato come affidabilita' dello strumento**. La tornata valida e' quella fatta con la copia redatta da `scripts/fase2_redigi_strumento.py`.

Comuni confrontati: **10** (Ancona, Ascoli Piceno, Avellino, Fermo, Genova, La Spezia, Lecco, Napoli, Pesaro, Trieste).

⚠️ Codificati da uno solo e quindi esclusi: primo codificatore ['Agrigento', 'Alessandria', 'Caltanissetta', 'Campobasso', 'Caserta', 'Chieti', 'Cremona', 'Enna', 'Firenze', 'Lecce', 'Macerata', 'Pescara', 'Rieti', 'Roma', 'Taranto', 'Torino', 'Trento', 'Venezia', 'Vibo Valentia']; secondo nessuno.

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
| `ob_accessibilita_informazioni` | 9 | 0,889 | 0,667 | 0,270 | 0,870 | 0,852 |  | molto buono |
| `ob_applicabilita_misure` | 9 | 0,988 | 0,889 | 0,609 | 0,986 | 0,984 |  | molto buono |
| `ob_sistemazione_alloggiativa` | 9 | 0,852 | 0,333 | -0,038 | 0,815 | 0,802 |  | molto buono |
| `ob_continuita_terapeutica` | 9 | 0,926 | 0,667 | 0,413 | 0,906 | 0,901 |  | molto buono |
| **tutte insieme** | **36** | **0,914** | **0,639** | 0,322 | **0,891** | 0,885 |  | molto buono |

## Requisiti — scala 0-3, pesi quadratici

| Variabile | n | accordo | esatto | Cohen | Gwet AC1 | Brennan-Prediger | deg. | Lettura |
|---|---|---|---|---|---|---|---|---|
| `req_coordinamento` | 9 | 0,914 | 0,222 | 0,222 | 0,894 | 0,885 |  | molto buono |
| `req_reti_supporto` | 9 | 0,901 | 0,444 | 0,217 | 0,876 | 0,868 |  | molto buono |
| `req_dati` | 9 | 0,877 | 0,222 | 0,196 | 0,841 | 0,835 |  | molto buono |
| `req_censimento_risorse` | 9 | 0,963 | 0,667 | 0,667 | 0,953 | 0,951 |  | molto buono |
| `req_informazione_sul_piano` | 9 | 0,951 | 0,556 | 0,143 | 0,941 | 0,934 |  | molto buono |
| `req_piano_comunicazione` | 9 | 0,926 | 0,333 | 0,341 | 0,909 | 0,901 |  | molto buono |
| `req_formazione_esercitazioni` | 9 | 0,852 | 0,333 | 0,437 | 0,805 | 0,802 |  | molto buono |
| `req_valutazione_necessita` | 9 | 0,901 | 0,444 | 0,566 | 0,870 | 0,868 |  | molto buono |
| **tutte insieme** | **72** | **0,910** | **0,403** | 0,438 | **0,885** | 0,881 |  | molto buono |

## Tipi_disabilita — scala 0-3, pesi quadratici

| Variabile | n | accordo | esatto | Cohen | Gwet AC1 | Brennan-Prediger | deg. | Lettura |
|---|---|---|---|---|---|---|---|---|
| `tipo_motoria` | 9 | 0,938 | 0,778 | 0,698 | 0,921 | 0,918 |  | molto buono |
| `tipo_uditiva` | 9 | 0,975 | 0,778 | 0,864 | 0,970 | 0,967 |  | molto buono |
| `tipo_visiva` | 9 | 0,975 | 0,778 | 0,864 | 0,970 | 0,967 |  | molto buono |
| `tipo_intellettiva` | 9 | 0,975 | 0,778 | 0,804 | 0,969 | 0,967 |  | molto buono |
| `tipo_sanitaria` | 9 | 0,802 | 0,556 | 0,182 | 0,754 | 0,737 |  | buono |
| **tutte insieme** | **45** | **0,933** | **0,733** | 0,636 | **0,916** | 0,911 |  | molto buono |

## Formati accessibili — nominale

| Variabile | n | accordo | Cohen | Gwet AC1 | Brennan-Prediger | deg. |
|---|---|---|---|---|---|---|
| `fmt_lis` | 10 | 0,900 | 0,792 | 0,881 | 0,867 |  |
| `fmt_sottotitoli` | 10 | 0,900 | 0,792 | 0,881 | 0,867 |  |
| `fmt_caa` | 10 | 0,900 | 0,714 | 0,887 | 0,867 |  |
| `fmt_easy_to_read` | 10 | 0,900 | 0,762 | 0,884 | 0,867 |  |
| `fmt_braille` | 10 | 0,900 | 0,714 | 0,887 | 0,867 |  |
| `fmt_lingua_straniera` | 10 | 0,400 | 0,250 | 0,280 | 0,250 |  |
| `fmt_pittogrammi` | 10 | 0,900 | 0,756 | 0,875 | 0,850 |  |
| `fmt_segnale_sonoro` | 10 | 1,000 | 1,000 | 1,000 | 1,000 |  |
| **tutti insieme** | **80** | **0,850** | 0,679 | **0,830** | 0,812 |  |

## ⚠️ Il confine fra 1 e 2, isolato

*Il §6 del codebook dice che questo gradino «e il discriminante del paper»: separa il requisito nominato come principio da quello con un
*soggetto responsabile e una procedura. Un coefficiente su tutta la scala lo nasconde, perche gli zeri concordi lo diluiscono.*

Casi in cui **almeno un codificatore** ha assegnato 1 o 2: **121** su 170 codifiche ordinali confrontate.

- accordo esatto su questi casi: **0,438**
- AC1 di Gwet (pesi quadratici): **0,869** — molto buono

**Il caso stretto:** le codifiche in cui *entrambi* hanno detto 1 o 2 sono **86**, e l'accordo fra loro e **0,616**.

### Matrice, limitata alle righe/colonne 1 e 2

| primo \ secondo | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| **0** | 0 | 2 | 7 | 0 |
| **1** | 10 | 31 | 7 | 0 |
| **2** | 4 | 26 | 22 | 0 |
| **3** | 0 | 4 | 8 | 0 |

### I disaccordi che coinvolgono 1 o 2

| comune | variabile | primo | secondo |
|---|---|---|---|
| Ancona | `ob_applicabilita_misure` | 2 | 1 |
| Ancona | `req_coordinamento` | 2 | 1 |
| Ancona | `req_piano_comunicazione` | 2 | 1 |
| Ancona | `req_valutazione_necessita` | 3 | 2 |
| Ascoli Piceno | `ob_accessibilita_informazioni` | 3 | 1 |
| Ascoli Piceno | `req_coordinamento` | 2 | 1 |
| Ascoli Piceno | `req_dati` | 3 | 2 |
| Ascoli Piceno | `req_informazione_sul_piano` | 2 | 1 |
| Ascoli Piceno | `req_reti_supporto` | 0 | 1 |
| Ascoli Piceno | `req_valutazione_necessita` | 3 | 2 |
| Ascoli Piceno | `tipo_intellettiva` | 2 | 1 |
| Ascoli Piceno | `tipo_motoria` | 3 | 2 |
| Ascoli Piceno | `tipo_sanitaria` | 0 | 2 |
| Ascoli Piceno | `tipo_uditiva` | 2 | 1 |
| Ascoli Piceno | `tipo_visiva` | 2 | 1 |
| Avellino | `ob_continuita_terapeutica` | 0 | 2 |
| Avellino | `ob_sistemazione_alloggiativa` | 2 | 1 |
| Avellino | `req_censimento_risorse` | 1 | 2 |
| Avellino | `req_dati` | 1 | 2 |
| Avellino | `req_formazione_esercitazioni` | 2 | 0 |
| Avellino | `req_informazione_sul_piano` | 2 | 1 |
| Avellino | `req_piano_comunicazione` | 2 | 1 |
| Avellino | `req_reti_supporto` | 0 | 1 |
| Avellino | `tipo_motoria` | 0 | 2 |
| Avellino | `tipo_sanitaria` | 0 | 2 |
| Fermo | `ob_continuita_terapeutica` | 2 | 1 |
| Fermo | `req_censimento_risorse` | 2 | 1 |
| Fermo | `req_coordinamento` | 2 | 1 |
| Fermo | `req_dati` | 2 | 1 |
| Fermo | `req_formazione_esercitazioni` | 1 | 0 |
| Fermo | `req_piano_comunicazione` | 2 | 1 |
| Fermo | `req_reti_supporto` | 1 | 0 |
| Fermo | `req_valutazione_necessita` | 1 | 0 |
| Genova | `ob_sistemazione_alloggiativa` | 2 | 1 |
| Genova | `req_coordinamento` | 2 | 1 |
| Genova | `req_dati` | 3 | 1 |
| Genova | `req_formazione_esercitazioni` | 2 | 0 |
| Genova | `req_piano_comunicazione` | 3 | 2 |
| Genova | `req_reti_supporto` | 1 | 0 |
| Genova | `tipo_intellettiva` | 1 | 0 |
| La Spezia | `ob_accessibilita_informazioni` | 3 | 1 |
| La Spezia | `ob_sistemazione_alloggiativa` | 2 | 1 |
| La Spezia | `req_censimento_risorse` | 2 | 1 |
| La Spezia | `req_coordinamento` | 2 | 1 |
| La Spezia | `req_dati` | 1 | 2 |
| La Spezia | `req_informazione_sul_piano` | 2 | 1 |
| La Spezia | `req_piano_comunicazione` | 3 | 2 |
| La Spezia | `req_valutazione_necessita` | 3 | 1 |
| La Spezia | `tipo_uditiva` | 3 | 2 |
| La Spezia | `tipo_visiva` | 3 | 2 |
| Napoli | `ob_accessibilita_informazioni` | 1 | 0 |
| Napoli | `ob_sistemazione_alloggiativa` | 2 | 0 |
| Napoli | `req_dati` | 1 | 2 |
| Napoli | `req_formazione_esercitazioni` | 1 | 0 |
| Napoli | `req_informazione_sul_piano` | 1 | 2 |
| Napoli | `req_reti_supporto` | 0 | 2 |
| Napoli | `tipo_sanitaria` | 0 | 2 |
| Pesaro | `ob_continuita_terapeutica` | 1 | 2 |
| Pesaro | `ob_sistemazione_alloggiativa` | 2 | 1 |
| Pesaro | `req_coordinamento` | 2 | 1 |
| Pesaro | `req_dati` | 1 | 2 |
| Pesaro | `req_formazione_esercitazioni` | 1 | 0 |
| Pesaro | `req_piano_comunicazione` | 2 | 1 |
| Pesaro | `req_valutazione_necessita` | 2 | 1 |
| Pesaro | `tipo_sanitaria` | 0 | 2 |
| Trieste | `ob_sistemazione_alloggiativa` | 2 | 0 |
| Trieste | `req_coordinamento` | 1 | 0 |
| Trieste | `req_formazione_esercitazioni` | 1 | 0 |

## Tutti i disaccordi, da arbitrare

**80** su 250 confronti.

Per comune: Ascoli Piceno 13, La Spezia 11, Avellino 11, Ancona 10, Fermo 9, Genova 8, Pesaro 8, Napoli 7, Trieste 3.

Per variabile: `req_coordinamento` 7, `req_dati` 7, `ob_sistemazione_alloggiativa` 6, `req_piano_comunicazione` 6, `req_formazione_esercitazioni` 6, `fmt_lingua_straniera` 6, `req_reti_supporto` 5, `req_valutazione_necessita` 5, `req_informazione_sul_piano` 4, `tipo_sanitaria` 4, `ob_accessibilita_informazioni` 3, `ob_continuita_terapeutica` 3, `req_censimento_risorse` 3, `tipo_motoria` 2, `tipo_uditiva` 2, `tipo_visiva` 2, `tipo_intellettiva` 2, `ob_applicabilita_misure` 1, `fmt_lis` 1, `fmt_sottotitoli` 1, `fmt_caa` 1, `fmt_easy_to_read` 1, `fmt_braille` 1, `fmt_pittogrammi` 1.

| comune | gruppo | variabile | primo | secondo | distanza |
|---|---|---|---|---|---|
| Ancona | formati | `fmt_braille` | prescritto | previsto_futuro | - |
| Ancona | formati | `fmt_caa` | prescritto | previsto_futuro | - |
| Ancona | formati | `fmt_easy_to_read` | assente | previsto_futuro | - |
| Ancona | formati | `fmt_lingua_straniera` | prescritto | previsto_futuro | - |
| Ancona | formati | `fmt_lis` | prescritto | previsto_futuro | - |
| Ancona | formati | `fmt_sottotitoli` | prescritto | previsto_futuro | - |
| Ancona | obiettivi | `ob_applicabilita_misure` | 2 | 1 | 1 |
| Ancona | requisiti | `req_coordinamento` | 2 | 1 | 1 |
| Ancona | requisiti | `req_piano_comunicazione` | 2 | 1 | 1 |
| Ancona | requisiti | `req_valutazione_necessita` | 3 | 2 | 1 |
| Ascoli Piceno | formati | `fmt_lingua_straniera` | prescritto | assente | - |
| Ascoli Piceno | formati | `fmt_pittogrammi` | prescritto | assente | - |
| Ascoli Piceno | obiettivi | `ob_accessibilita_informazioni` | 3 | 1 | 2 |
| Ascoli Piceno | requisiti | `req_coordinamento` | 2 | 1 | 1 |
| Ascoli Piceno | requisiti | `req_dati` | 3 | 2 | 1 |
| Ascoli Piceno | requisiti | `req_informazione_sul_piano` | 2 | 1 | 1 |
| Ascoli Piceno | requisiti | `req_reti_supporto` | 0 | 1 | 1 |
| Ascoli Piceno | requisiti | `req_valutazione_necessita` | 3 | 2 | 1 |
| Ascoli Piceno | tipi_disabilita | `tipo_intellettiva` | 2 | 1 | 1 |
| Ascoli Piceno | tipi_disabilita | `tipo_motoria` | 3 | 2 | 1 |
| Ascoli Piceno | tipi_disabilita | `tipo_sanitaria` | 0 | 2 | 2 |
| Ascoli Piceno | tipi_disabilita | `tipo_uditiva` | 2 | 1 | 1 |
| Ascoli Piceno | tipi_disabilita | `tipo_visiva` | 2 | 1 | 1 |
| Avellino | formati | `fmt_lingua_straniera` | prescritto | assente | - |
| Avellino | obiettivi | `ob_continuita_terapeutica` | 0 | 2 | 2 |
| Avellino | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 1 | 1 |
| Avellino | requisiti | `req_censimento_risorse` | 1 | 2 | 1 |
| Avellino | requisiti | `req_dati` | 1 | 2 | 1 |
| Avellino | requisiti | `req_formazione_esercitazioni` | 2 | 0 | 2 |
| Avellino | requisiti | `req_informazione_sul_piano` | 2 | 1 | 1 |
| Avellino | requisiti | `req_piano_comunicazione` | 2 | 1 | 1 |
| Avellino | requisiti | `req_reti_supporto` | 0 | 1 | 1 |
| Avellino | tipi_disabilita | `tipo_motoria` | 0 | 2 | 2 |
| Avellino | tipi_disabilita | `tipo_sanitaria` | 0 | 2 | 2 |
| Fermo | formati | `fmt_lingua_straniera` | prescritto | assente | - |
| Fermo | obiettivi | `ob_continuita_terapeutica` | 2 | 1 | 1 |
| Fermo | requisiti | `req_censimento_risorse` | 2 | 1 | 1 |
| Fermo | requisiti | `req_coordinamento` | 2 | 1 | 1 |
| Fermo | requisiti | `req_dati` | 2 | 1 | 1 |
| Fermo | requisiti | `req_formazione_esercitazioni` | 1 | 0 | 1 |
| Fermo | requisiti | `req_piano_comunicazione` | 2 | 1 | 1 |
| Fermo | requisiti | `req_reti_supporto` | 1 | 0 | 1 |
| Fermo | requisiti | `req_valutazione_necessita` | 1 | 0 | 1 |
| Genova | formati | `fmt_lingua_straniera` | prescritto | assente | - |
| Genova | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 1 | 1 |
| Genova | requisiti | `req_coordinamento` | 2 | 1 | 1 |
| Genova | requisiti | `req_dati` | 3 | 1 | 2 |
| Genova | requisiti | `req_formazione_esercitazioni` | 2 | 0 | 2 |
| Genova | requisiti | `req_piano_comunicazione` | 3 | 2 | 1 |
| Genova | requisiti | `req_reti_supporto` | 1 | 0 | 1 |
| Genova | tipi_disabilita | `tipo_intellettiva` | 1 | 0 | 1 |
| La Spezia | formati | `fmt_lingua_straniera` | prescritto | prescritto_attuato | - |
| La Spezia | obiettivi | `ob_accessibilita_informazioni` | 3 | 1 | 2 |
| La Spezia | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 1 | 1 |
| La Spezia | requisiti | `req_censimento_risorse` | 2 | 1 | 1 |
| La Spezia | requisiti | `req_coordinamento` | 2 | 1 | 1 |
| La Spezia | requisiti | `req_dati` | 1 | 2 | 1 |
| La Spezia | requisiti | `req_informazione_sul_piano` | 2 | 1 | 1 |
| La Spezia | requisiti | `req_piano_comunicazione` | 3 | 2 | 1 |
| La Spezia | requisiti | `req_valutazione_necessita` | 3 | 1 | 2 |
| La Spezia | tipi_disabilita | `tipo_uditiva` | 3 | 2 | 1 |
| La Spezia | tipi_disabilita | `tipo_visiva` | 3 | 2 | 1 |
| Napoli | obiettivi | `ob_accessibilita_informazioni` | 1 | 0 | 1 |
| Napoli | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 0 | 2 |
| Napoli | requisiti | `req_dati` | 1 | 2 | 1 |
| Napoli | requisiti | `req_formazione_esercitazioni` | 1 | 0 | 1 |
| Napoli | requisiti | `req_informazione_sul_piano` | 1 | 2 | 1 |
| Napoli | requisiti | `req_reti_supporto` | 0 | 2 | 2 |
| Napoli | tipi_disabilita | `tipo_sanitaria` | 0 | 2 | 2 |
| Pesaro | obiettivi | `ob_continuita_terapeutica` | 1 | 2 | 1 |
| Pesaro | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 1 | 1 |
| Pesaro | requisiti | `req_coordinamento` | 2 | 1 | 1 |
| Pesaro | requisiti | `req_dati` | 1 | 2 | 1 |
| Pesaro | requisiti | `req_formazione_esercitazioni` | 1 | 0 | 1 |
| Pesaro | requisiti | `req_piano_comunicazione` | 2 | 1 | 1 |
| Pesaro | requisiti | `req_valutazione_necessita` | 2 | 1 | 1 |
| Pesaro | tipi_disabilita | `tipo_sanitaria` | 0 | 2 | 2 |
| Trieste | obiettivi | `ob_sistemazione_alloggiativa` | 2 | 0 | 2 |
| Trieste | requisiti | `req_coordinamento` | 1 | 0 | 1 |
| Trieste | requisiti | `req_formazione_esercitazioni` | 1 | 0 | 1 |

