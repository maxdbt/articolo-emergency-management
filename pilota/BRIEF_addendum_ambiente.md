# Addendum al brief — limiti dell'ambiente (30/10/2026)

**Chiarimento additivo, non cambio di regola**: le definizioni di soglia ed esito restano quelle
del brief. Registra tre limiti dell'ambiente scoperti durante il pilota, che sono **nostri** e non
dei comuni (R11), e decide come scriverli.

1. **WebSearch non funziona in questa installazione** (errore «VPCSC»). C7 e C3 **non si eseguono**:
   non riprovare. Nei JSON: `"stato": "non_esplorabile_ambiente"` e lista `query` vuota.
2. **Il proxy aziendale** risponde `Tunnel connection failed: 502 notresolvable` a domini che non sa
   risolvere, e **rediretto YouTube** (`302 redirected`). Sono limiti nostri: registra
   `non_esplorabile_ambiente` con il messaggio, mai come ostacolo del sito. I video YouTube vanno in
   `da_verificare_umano`, con formati `non_accertato`.
3. **Non aprire i PDF con lo strumento Read**: si accumulano nella conversazione e l'hanno fatta
   terminare. Leggi il testo dall'output di `pilota_preleva.py`, con `--max-testo` non oltre 3000.

**Due dubbi del lotto precedente, chiusi:**
- **Esito senza C7.** `E3` richiede C7 esplorato, quindi senza motore di ricerca **non è mai
  assegnabile**. Se trovi artefatti, l'esito è `E1` o `E2` come da brief; se non ne trovi, `E4`. In
  `motivazione_esito` scrivi sempre che C7 non è stato esplorato.
- **Altri host dello stesso ente.** Un sottodominio dello stesso comune (per esempio
  `protezionecivile.comune.X.it`) è un host distinto con un proprio robots.txt e si può interrogare
  **solo** se non serve a raggiungere un contenuto che l'host principale ti ha negato. Se l'host
  principale è bloccato, non cercare lo stesso contenuto altrove.
