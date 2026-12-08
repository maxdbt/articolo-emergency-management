# L'archivio della domanda 3, e che cosa vale come prova

**Stato all'08/12/2026.** Questa è la dichiarazione metodologica sulla conservazione delle
fonti dei **materiali comunicativi** (domanda 3: formati accessibili e materiali divulgativi).
Decisione dell'utente dell'08/12: dichiarare in metodologia che cosa è conservato e che cosa
no, invece di riacquisire tutto; più la riacquisizione dei soli comuni con piano **posteriore**
al decreto del 10/03/2025.

## Che cosa c'è qui

Una cartella per ciascuno dei 109 comuni capoluogo. Dentro:

- **`_index.csv` — versionato.** Una riga per ogni prelievo tentato:
  `data;url;url_finale;esito;http;bytes;sha256;file`. È la prova di che cosa è stato
  acquisito, da quale indirizzo e quando — e, quando il prelievo non è avvenuto, **perché**:
  `robots_blocco (regola: …)`, `robots_non_verificabile (…)`, `HTTP 404`, `troppo_grande`.
  Stessa logica di `snapshot/_stato.csv` e di `piani/_manifest.csv`.
- **Le copie dei documenti — NON versionate** (`.gitignore`: `pilota/archivio/*/*` con
  l'eccezione di `_index.csv`). Pesano come il corpus e si riacquisiscono con
  `scripts/pilota_acquisisci.py`. In una sessione cloud non ci sono.

## Dove sta la misura, e dove sta la prova

La misura della domanda 3 **non si calcola dai file di questa cartella**: si calcola dai
record di `pilota/materiali_v034/*.json`, dove ogni artefatto porta `url`, `provenienza`,
`data`, `titolo`, `tipo`, `raggiungibilita`, i campi `fmt_*` sui formati accessibili e
l'**evidenza alla lettera**, cioè la citazione su cui la codifica si regge. I risultati
(`pilota/RISULTATI_materiali_v034.md`, `pilota/RISULTATI_allerta.md`) sono generati da quei
JSON.

Quindi la catena della prova, per un revisore, è:

1. la **citazione verbatim** nel JSON del codificatore, con la data di accesso;
2. la riga nell'**`_index.csv`** di questa cartella, con l'esito del prelievo e, se c'è, lo
   `sha256` della copia;
3. la **copia locale**, dove esiste.

Il punto 3 è il più fragile ed è quello che qui si dichiara con precisione.

## Che cosa è conservato, in cifre

Sui **1093 artefatti** codificati nella v0.3.4, i 12.604 prelievi registrati negli
`_index.csv` dicono:

| | artefatti |
|---|---|
| copia locale con `sha256` nell'indice | **627** |
| mai prelevati | **427** |
| vietati da `robots.txt` (`robots_blocco`) | 11 |
| `robots.txt` irraggiungibile, quindi divieto | 11 |
| HTTP 404 | 5 |
| HTTP 403 | 4 |
| oltre il tetto di dimensione | 2 |
| errore di rete | 1 |

**I 427 «mai prelevati» non sono un dato mancante della ricerca**: sono artefatti codificati
leggendo la pagina o il documento online, con la citazione a verbale, di cui non abbiamo
chiesto una seconda volta i byte. Di questi, una parte consistente sono **video** (YouTube in
particolare): il protocollo non li scarica — non sono documenti, e il prelievo non è previsto —
e restano documentati dall'URL e dalla verifica umana registrata in
`pilota/VERIFICA_UMANA_v03.md`.

## La riacquisizione dei comuni post-decreto (08/12/2026)

Dei **207 artefatti** dei 20 comuni con piano posteriore al 10/03/2025, 114 avevano già una
copia con hash, 50 sono video YouTube che non si scaricano, 4 hanno un `url` inutilizzabile
(vedi sotto) e 3 erano già registrati come vietati da `robots.txt` e non si ritentano. I
**36 restanti** sono stati prelevati: **29 acquisiti** (199 MB), 5 **HTTP 404** (link morti:
una pagina del Dipartimento per Bergamo e una per Genova, `iononrischio.gov.it` per Forlì, un
opuscolo di Rieti del 2015, un PDF di Venezia), 1 **HTTP 403** (`smart.comune.genova.it`) e 1
**`robots_blocco`** (`regione.liguria.it`, per Imperia). Tutte e 36 le righe sono negli
`_index.csv` dei 9 comuni interessati.

I 5 link morti sono un reperto, non un incidente: erano raggiungibili alla data di accesso
registrata nel JSON, e oggi non lo sono più. È la ragione per cui la codifica cita alla
lettera.

## Due limiti dichiarati

1. **Un URL può morire.** Dove non c'è copia locale, la nostra prova è la citazione verbatim
   nel JSON più la riga dell'indice, non il documento. È la stessa condizione in cui si trova
   qualunque rilevazione su fonti web, ed è il motivo per cui la codifica registra l'evidenza
   alla lettera invece di rimandare all'indirizzo.
2. **Ciò che `robots.txt` vieta non è conservato, e non si aggira.** Per alcuni comuni
   l'esclusione è totale: l'indice di **Alessandria** ha 29 righe e sono 29 `robots_blocco`
   (regola `/`), **Macerata** ne ha 40 su 45. Questo **non** è un deficit di trasparenza del
   comune e non produce `nr`: è un limite del nostro accesso, e come tale è registrato (R11,
   quarta regola del progetto).

## Che cosa NON è questa cartella

Non è `materiali/`. `materiali/` è l'archivio della **Fase 1**: lo riempie lo script dello
Stadio 4 leggendo `raccolta/*.json` (`piano_file_elenco`, `materiali_elenco`), e il suo indice
versionato sono le **162 righe con `genere = materiale`** di `piani/_manifest.csv`. Gli
artefatti del pilota non sono mai stati nel suo input. Confrontare le cartelle di `materiali/`
con i 1093 artefatti del pilota è un errore di metro — ed è un errore che è stato fatto, il
07/12, e messo a verbale in `consegne/sessione_verifica_convergenza.md`.

## Come si riacquisisce

```
python -I scripts/pilota_acquisisci.py --gruppo post --dry-run   # che cosa farebbe
python -I scripts/pilota_acquisisci.py --gruppo post             # i comuni post-decreto
python -I scripts/pilota_acquisisci.py --comune Lucca
```

Lo script verifica `robots.txt` prima di ogni host, aspetta un secondo fra le richieste allo
stesso host, fa due tentativi e poi passa oltre, decide l'estensione dal `Content-Type` e non
dall'URL, scrive la riga nell'indice **subito dopo ogni prelievo** e non a fine lotto. Non
tocca i JSON dei codificatori.

Il protocollo prevede che ci si presenti con un indirizzo di contatto (`From:`). Lo script lo
invia **solo** se chi lo esegue lo mette nella variabile d'ambiente `EM_CONTATTO`; senza quella
variabile si presenta con il nome del client e nessun indirizzo.
