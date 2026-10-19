# Passata OCR sulle delibere

Generato da `scripts/ocr_delibere.py`. Soglia di estraibilita: 600 caratteri.

| Comune | esito | caratteri da pdftotext | dopo OCR | nota |
|---|---|---|---|---|
| Torino | non scaricato (protocollo) | — | — | escluso da robots.txt (regola: /) |
| Savona | non scaricato (protocollo) | — | — | robots.txt non verificabile (robots.txt non raggiungibile (URLError)) |
| Genova | nativo | 439583 | — | gia leggibile |
| La Spezia | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Varese | nativo | 16956 | — | gia leggibile |
| Como | nativo | 19686 | — | gia leggibile |
| Sondrio | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Milano | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Brescia | nativo | 14390 | — | gia leggibile |
| Verona | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Vicenza | nativo | 15144 | — | gia leggibile |
| Treviso | nativo | 17248 | — | gia leggibile |
| Venezia | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Padova | nativo | 17665 | — | gia leggibile |
| Udine | nativo | 12498 | — | gia leggibile |
| Gorizia | nativo | 27764 | — | gia leggibile |
| Trieste | **OCR riuscito** | 0 | **15990** | da leggere |
| Parma | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Reggio nell'Emilia | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Modena | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Bologna | nativo | 11844 | — | gia leggibile |
| Bologna | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Bologna | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Forlì | nativo | 14383 | — | gia leggibile |
| Pesaro | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Ascoli Piceno | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Lucca | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Pistoia | nativo | 23812 | — | gia leggibile |
| Firenze | non scaricato (protocollo) | — | — | escluso da robots.txt (regola: /) |
| Livorno | nativo | 45736 | — | gia leggibile |
| Grosseto | nativo | 18106 | — | gia leggibile |
| Roma | nativo | 2738 | — | gia leggibile |
| Latina | nativo | 9263 | — | gia leggibile |
| Frosinone | nativo | 12930 | — | gia leggibile |
| Caserta | non scaricabile | — | — | HTTPError |
| Napoli | **OCR riuscito** | 0 | **41650** | da leggere |
| Avellino | nativo | 89357 | — | gia leggibile |
| Salerno | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Pescara | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Foggia | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Brindisi | nativo | 5149 | — | gia leggibile |
| Lecce | non scaricato (protocollo) | — | — | robots.txt non verificabile (robots.txt non raggiungibile (URLError)) |
| Cosenza | nativo | 39816 | — | gia leggibile |
| Reggio di Calabria | nativo | 18435 | — | gia leggibile |
| Palermo | **OCR riuscito** | 0 | **17449** | da leggere |
| Agrigento | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Caltanissetta | nativo | 23472 | — | gia leggibile |
| Enna | nativo | 25257 | — | gia leggibile |
| Siracusa | nativo | 11975 | — | gia leggibile |
| Sassari | nativo | 14584 | — | gia leggibile |
| Nuoro | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Cagliari | nativo | 25466 | — | gia leggibile |
| Pordenone | nativo | 14953 | — | gia leggibile |
| Pordenone | nativo | 9795 | — | gia leggibile |
| Lecco | nativo | 15462 | — | gia leggibile |
| Prato | nativo | 8289 | — | gia leggibile |
| Crotone | nativo | 10503 | — | gia leggibile |
| Vibo Valentia | nativo | 22123 | — | gia leggibile |
| Verbania | nativo | 12498 | — | gia leggibile |
| Fermo | nativo | 91904 | — | gia leggibile |
| Barletta | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Carbonia | nativo | 16065 | — | gia leggibile |

## Testi OCR prodotti

- **Trieste** (032006): `C:\Users\07500932\AppData\Local\Temp\em_delibere\rgenza-protezionecivile-fvg-it-municipalities-32006-attachments-285612.ocr.txt` — 15990 caratteri
- **Napoli** (063049): `C:\Users\07500932\AppData\Local\Temp\em_delibere\tatic-www-comune-napoli-it-wp-content-uploads-2025-05-DELIBERA-566-pdf.ocr.txt` — 41650 caratteri
- **Palermo** (082053): `C:\Users\07500932\AppData\Local\Temp\em_delibere\y-comune-palermo-it-js-server-uploads-spc-documenti-08092017114802-pdf.ocr.txt` — 17449 caratteri

Vanno **letti** per estrarne l'istruttoria e i soggetti consultati. L'OCR sbaglia su nomi propri, cifre e parti manoscritte: le citazioni letterali richiedono un riscontro visivo prima di finire nel paper.
