# Verifiche umane del pilota

Ciò che le API e lo strumento non possono accertare, guardato da una persona. Ogni riga dice chi, quando,
che cosa ha visto: è la prova che sostituisce `non_accertato`.

| data | verificatore | video | che cosa ha visto | esito per la codifica |
|---|---|---|---|---|
| 31/10/2026 | Massimiliano Dibitonto | **Trento**, 8 video LIS del Piano di protezione civile (es. `UgLnYqCISWk`) | **interprete LIS e sottotitoli impressi nel video all'origine**, non una traccia di YouTube | `fmt_lis = si`, `fmt_sottotitoli = si` (impressi); `sottotitoli_traccia = no` (API) |
| 31/10/2026 | Massimiliano Dibitonto | **Cagliari**, «LIS Tutorial. Come registrarsi al servizio SMS Allerta Meteo» (`5MnMYVnlbyE`, 2018) | **c'è l'interprete LIS**; sottotitoli «di YouTube» | `fmt_lis = si` **confermato**. Sottotitoli: l'API non registra alcuna traccia caricata, quindi sono quelli **automatici** → `fmt_sottotitoli = no` con nota (brief §C2) |
| 31/10/2026 | Massimiliano Dibitonto | **Cagliari**, «Come chiedere aiuto» (`IeaW19sON9M`, 2015), uno degli otto tutorial | nessun interprete; sottotitoli «di YouTube»; non si rivolge in modo specifico alle persone con disabilità; **i numeri di pubblica utilità compaiono solo come immagini** | `fmt_lis = no`, `fmt_sottotitoli = no` (automatici), `disabilita_nominata = no`. ⚠️ Un'informazione essenziale — i numeri da chiamare — data **solo per immagine**: chi non vede non la riceve |
| 31/10/2026 | Massimiliano Dibitonto | **Trento**, 7 video «La città e il fiume» (es. `igo2kVEXBRc`) | sottotitoli presenti; **video storici e divulgativi, non destinati alle emergenze** | `fmt_sottotitoli = si`. Soglia: la funzione dichiarata non è informare su comportamenti in emergenza → **sotto soglia** (gli agenti li avevano messi sopra) |

**Limiti.** Un tutorial su otto, a Cagliari, è stato guardato: gli altri sette vanno visti prima di
estendere l'esito. «Sottotitoli di YouTube» è stato interpretato come sottotitoli automatici perché
l'API non registra alcuna traccia caricata; se fossero una traccia caricata, l'API la vedrebbe.

## Elenco di riferimento degli 8 video LIS di Trento (fornito dall'utente, 31/10/2026)

Canale `comunediTrentoTn`, serie «Il Piano di protezione civile comunale in lingua LIS» (con ENS):

| # | titolo | id |
|---|---|---|
| 1 | Cos'è il Piano di protezione civile comunale? | `EGKoBEU98RQ` |
| 2 | Qual è l'organizzazione della protezione civile? | `j8zI_vkHYwk` |
| 3 | Cos'è un'emergenza? | `o_cI1jZ_Fjs` |
| 4 | Quali sono i compiti dei cittadini? | `UgLnYqCISWk` |
| 5 | Quali sono i rischi nel Comune di Trento? | `TPNHtb996Ws` |
| 6 | Cos'è un'alluvione? | `BUZds6WtctM` |
| 7 | Quali sono le possibilità di inondazione del fiume Adige? | `0VoJpPOe6Vk` |
| 8 | Come comportarsi in caso di esondazione del fiume Adige? | `kCXB0ADamU0` |

Controllo: tutti e otto sono nel dossier v0.2 di Trento e in `youtube/Trento.json`. I 7 video «La
città e il fiume» (es. `igo2kVEXBRc`) sono **un'altra serie**, sotto soglia: la verifica a vista
chiesta su di essi (riga 4 sopra) era un controllo di soglia, non dei video LIS. Il record degli
agenti (`materiali/Trento.json`) cita per ID solo 3 degli 8 video LIS: va bene per l'esito, ma il
dossier è l'elenco completo.
