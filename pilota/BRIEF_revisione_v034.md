# Brief: revisione delle codifiche alla v0.3.4

Sei un revisore. Le codifiche dei materiali comunicativi di protezione civile dei comuni sono già
alla v0.3.3. Le regole sono cambiate di nuovo, e il tuo compito è **portare ciascuna codifica alla
v0.3.4**, senza rifare da capo il lavoro.

Cartella di lavoro: `C:\Users\07500932\Articolo-analisi`. Scrivi **solo** in `pilota/materiali_v034/`.

## Che cosa leggere

1. `pilota/BRIEF_v0.3.md`, per intero: è il brief di codifica. Le sezioni «Modifiche v0.3.2»,
   «Chiarimenti v0.3.2.1», «Modifiche v0.3.3» e soprattutto **«Modifiche v0.3.4»**, prima dello
   schema di output, sono le regole nuove. La v0.3.4 prevale su tutte le altre.
2. Per ciascun tuo comune:
   - la codifica v0.3.3 in `pilota/materiali_v033/<Comune>.json`, solo quella del tuo comune;
   - il dossier `pilota/dossier/<Comune>.md` e le copie in `pilota/archivio/<Comune>/`.

Non aprire:
- le codifiche di altri comuni;
- i file `VERIFICA_UMANA*`, `REGISTRO*`, `STATO*`, `PROTOCOLLO*`, `ESITO*`;
- nulla fuori da `pilota/` e `scripts/`;
- la cartella originale del progetto.

## Che cosa rivalutare

| regola v0.3.4 | che cosa fare |
|---|---|
| 1, 2: crisi e Covid | **Riapri ogni audiovisivo** con `comunicazione_di_crisi: true` o `emergenza_sanitaria: true`, attraverso la descrizione nel dossier o nell'archivio. Lo tieni sopra soglia **solo se dà informazioni utili ad agire**; altrimenti lo porti sotto soglia, o a «contenuto non accertato», con la voce di verifica umana. Cerca nel dossier gli audiovisivi del comune durante emergenze in corso che la v0.3.3 aveva escluso per il formato (notiziari, interviste montate, punti stampa di dirigenti) e applica lo stesso criterio. |
| 3: ogni link conta | Cerca nel dossier **tutti** i link del comune verso siti o raccolte di altri enti con materiali per i cittadini: home di portali di allerta regionali, *Io non rischio*, Dipartimento, IT-alert, elenchi «Info utili», link nelle notizie. Registra un artefatto per ogni sito o raccolta, `autore: altro_ente`. Ciò che era in `note`, in `altri_enti_accessibili` (se linkato dal comune) o tra i sistemi solo come portale diventa artefatto. Un portale di allerta resta **anche** in `sistemi_allerta`. |
| 4: aria | Misure temporanee di episodio sopra soglia; buone pratiche generiche sotto. |
| 5: formati | `dichiarato` dove l'autore afferma un formato che non hai visto. Aggiungi `fmt_audiodescrizione` a **ogni** artefatto (`n/a` se non è audiovisivo). Togli l'audiodescrizione da `fmt_braille_audio`. |
| 6: coproduzione | `coproduzione_ente` dove c'è un'attribuzione anche a un altro ente. |
| 7: perimetro | Cerca nel dossier e nell'archivio le **ordinanze** con prescrizioni ai cittadini in un'emergenza (caldo, acqua potabile, incendi, aria, arbovirosi, animali, ordigni) e registrale come materiali. West Nile, Chikungunya e Dengue entrano. Persone scomparse e profughi escono, sotto soglia con `"motivo_soglia": "fuori perimetro"`. |
| 8: registro tecnico | Documenti tecnici e piani linkati restano sotto soglia. |
| 9: `emergenza_sanitaria` | `true` solo per le epidemie umane. |

Ricalcola poi l'**esito** con la tabella del brief: E1, E2, E3, E4, comprese le regole v0.3.2-6 e
v0.3.3-2.

**Tutto il resto della codifica si conserva.** Non ricodificare ciò che le regole nuove non toccano,
e non cambiare i giudizi precedenti per gusto personale. Se trovi un **errore** non legato alle
regole nuove, segnalalo in `errori_segnalati`; correggilo solo se è uno dei casi qui sotto.

### Correzioni già decise, da applicare
- **Taranto:** due artefatti Covid hanno `ente: "Comune di Sondrio"`; va corretto in
  `"Comune di Taranto"`.
- **Roma:** `sottotitoli_traccia: "non_accertato"` è fuori schema; il valore va riportato a quelli
  ammessi.
- **Rieti:** `delega: "non_accertato"` su un artefatto con autore `comune` va corretto in `n/a`.
- **Savona, Siena, Siracusa, Sondrio, Taranto:** il campo `prelievi_revisione` va tolto. La somma
  dei prelievi va in `prelievi_aggiuntivi`.
- **Perugia:** riapri l'allegato del piano calore (è un materiale del comune, ma qui il prelievo è
  ammesso) per decidere `disabilita_nominata`: `si` se nomina la disabilità, `fragilita` se nomina
  solo «non autosufficienti» o simili.
- **Ovunque:** nessun campo fuori schema e nessun valore fuori dalle liste dello schema. Se ne trovi
  uno della codifica precedente, correggilo e annotalo in `errori_segnalati`.

## Rete

Di norma **nessun prelievo**: lavora sul JSON, sul dossier e sull'archivio. Al massimo **5 prelievi
per comune**, solo con `python -I scripts/pilota_preleva.py --comune <Comune> [--max-testo 3000] URL`,
e solo per aprire un materiale che ti serve per giudicarne funzione, contenuto o formati. Valgono
tutti i vincoli di rete del brief:
- rispetta robots.txt;
- niente PDF letti con Read;
- niente WebFetch, WebSearch o curl;
- niente pypdf;
- niente API dei siti in JavaScript;
- niente Facebook o Instagram.

## Output

`pilota/materiali_v034/<Comune>.json`, con lo stesso nome di file della codifica v0.3.3, in UTF-8.
Usa lo schema del brief con `"protocollo": "v0.3.4"`, `"codificatore": "claude-opus-5-5"` e
`"data": "AAAA-MM-GG"`, più questi campi:

```json
"esito_precedente": "<esito della v0.3.3>",
"revisione_di": "v0.3.3",
"modifiche_revisione": [{"regola": "v0.3.4-1", "che_cosa": "…", "effetto": "…"}],
"errori_segnalati": [{"dove": "…", "che_cosa": "…"}]
```

Il campo `modifiche_revisione` contiene solo le modifiche di **questa** revisione; quelle della
v0.3.3 non si ricopiano.

Scrivi il file **appena finito ciascun comune** e verificane la validità con:

```
python -I -c "import json,sys;json.load(open(sys.argv[1],encoding='utf-8'))" <file>
```

- Script temporanei solo in `pilota/_tmp_<Comune>/`, da cancellare alla fine.
- Niente sostituzioni automatiche di massa: scrivi i valori uno per uno.
- Niente commit.

## Resoconto finale

In italiano, al massimo 2 righe per comune:
- esito prima → dopo;
- artefatti sopra soglia prima → dopo, e quanti di altri enti;
- audiovisivi di crisi o Covid tenuti e tolti;
- ordinanze aggiunte;
- formati accessibili guadagnati o persi, e i `dichiarato`;
- prelievi;
- errori segnalati o corretti.

In fondo, i dubbi che le regole non ti hanno permesso di decidere, ciascuno con la frase del brief
che non è bastata.
