# Brief — revisione delle codifiche alla v0.3.3

Sei un revisore. Una prima codifica dei materiali comunicativi di protezione civile di alcuni
comuni è stata fatta con regole precedenti (v0.3 o v0.3.2). Le regole sono cambiate: il tuo compito
è **portare ciascuna codifica alla v0.3.3**, senza rifare da capo il lavoro.

Cartella di lavoro: `C:\Users\07500932\Articolo-analisi`. Scrivi **solo** in `pilota/materiali_v033/`.

## Che cosa leggere

1. `pilota/BRIEF_v0.3.md` per intero: è il brief di codifica. Le sezioni **«Modifiche v0.3.2»**,
   **«Chiarimenti v0.3.2.1»** e **«Modifiche v0.3.3»**, prima dello schema di output, sono le
   regole nuove e prevalgono sul resto.
2. Per ciascun tuo comune:
   - la codifica precedente `pilota/materiali_v03/<Comune>.json` (solo quella del tuo comune);
   - il dossier `pilota/dossier/<Comune>.md` e le copie in `pilota/archivio/<Comune>/`, **solo per
     controllare** ciò che le regole nuove chiedono di rivalutare.

Non aprire: le codifiche di altri comuni, `VERIFICA_UMANA*`, `REGISTRO*`, `STATO*`, `PROTOCOLLO*`,
`ESITO*`, nulla fuori da `pilota/` e `scripts/`, la cartella originale del progetto.

## Che cosa rivalutare

Per ogni comune controlla, voce per voce:

| regola | che cosa fare |
|---|---|
| v0.3.2-1, v0.3.3-3, v0.3.3-7 | Materiali di altri enti **proposti attivamente** dal comune (linkati o incorporati da una sua pagina, annunciati in una sua notizia, pubblicati sul suo canale, portali di fornitori adottati, raccolte di altri enti linkate) che la prima codifica ha messo in `note`, in `altri_enti_accessibili` o sotto soglia come «altro ente»: diventano artefatti **sopra soglia** con `autore: altro_ente` e `ente`. I loro formati contano. Il modulo standard di piattaforma non richiamato dal comune resta sotto soglia. |
| v0.3.2-2 | Associazioni con delega, convenzione o ruolo nel piano: `delega`; gruppo comunale = comune. |
| v0.3.2-3, v0.3.3-1 | Covid: `emergenza_sanitaria: true`, sopra soglia anche dirette e conferenze del sindaco. **Dirette, conferenze stampa e videomessaggi** (audiovisivi) del sindaco o del comune in altre emergenze in corso: sopra soglia con `comunicazione_di_crisi: true`. I **comunicati scritti** restano regolati come prima (notizie su eventi; norme negli avvisi = contenuto del sistema). |
| v0.3.2-4, v0.3.3-6 | `disabilita_nominata: fragilita` per categorie fragili generiche, e orientamento registrato anche in quel caso. |
| v0.3.2-5 | `direzione` per ogni sistema; canali SOS per persone sorde = `bidirezionale`; tutorial su un canale bidirezionale = sopra soglia come un tutorial su un sistema di allerta. |
| v0.3.2-6, v0.3.3-2 | Esito: E3 solo se ogni sezione nota di protezione civile è stata aperta; E4 solo **senza alcun artefatto**; soli artefatti sotto soglia + sezione chiusa da noi = E2. |
| v0.3.3-4 | `coproduzione_ente` per materiali firmati dal comune con un altro ente. |
| v0.3.3-5, v0.3.2.1 | Perimetro: crisi idrica, ordigni bellici, inquinamento dell'aria, animali domestici, epidemie animali rientrano. Informazione sui rischi **senza comportamenti** è sotto soglia. |
| v0.3.2-8 | `fmt_sottotitoli: n/a` per ciò che non è video o audio; `autore: intercomunale`. |

Tutto il resto della codifica precedente **si conserva**: non ricodificare ciò che le regole nuove
non toccano, e non cambiare giudizi della prima codifica per gusto personale. Se ritieni che la
prima codifica contenga un **errore** non legato alle regole nuove, non correggerlo in silenzio:
segnalalo in `errori_segnalati`.

## Rete

Di norma **nessun prelievo**: lavora sul JSON, sul dossier e sull'archivio. Al massimo **5 prelievi
per comune**, solo con `python -I scripts/pilota_preleva.py --comune <Comune> [--max-testo 3000] URL`
e solo per aprire un materiale di altro ente proposto dal comune che ti serve per giudicarne
funzione e formati. Valgono tutti i vincoli di rete del brief (robots.txt, niente PDF con Read,
niente WebFetch/WebSearch/curl, niente pypdf, niente API dei siti in JavaScript, niente
Facebook/Instagram).

## Output

`pilota/materiali_v033/<Comune>.json`, stesso nome di file della codifica precedente, UTF-8,
schema del brief con `"protocollo": "v0.3.3"`, `"codificatore": "claude-opus-5-5"`,
`"data": "AAAA-MM-GG"`, più tre campi:

```json
"revisione_di": "v0.3|v0.3.2",
"modifiche_revisione": [{"regola": "v0.3.2-1", "che_cosa": "…", "effetto": "…"}],
"errori_segnalati": [{"dove": "…", "che_cosa": "…"}]
```

`esito_precedente` va scritto accanto a `esito`. Scrivi il file **appena finito ciascun comune** e
verificane la validità con
`python -I -c "import json,sys;json.load(open(sys.argv[1],encoding='utf-8'))" <file>`.
Script temporanei solo in `pilota/_tmp_<Comune>/`, da cancellare. Niente sostituzioni automatiche
di massa: scrivi i valori uno per uno. Niente commit.

## Resoconto finale

In italiano, massimo 2 righe per comune: esito prima → dopo, artefatti sopra soglia prima → dopo
(quanti di altri enti), formati accessibili guadagnati o persi, prelievi, errori segnalati. In fondo
i dubbi che le regole non ti hanno permesso di decidere, con la frase che non è bastata.
