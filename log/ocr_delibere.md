# Passata OCR sulle delibere

Generato da `scripts/ocr_delibere.py`. Soglia di estraibilita: 600 caratteri.

| Comune | esito | caratteri da pdftotext | dopo OCR | nota |
|---|---|---|---|---|
| Sondrio | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Verona | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Vicenza | nativo | 15144 | — | gia leggibile |
| Treviso | nativo | 17248 | — | gia leggibile |
| Padova | nativo | 17665 | — | gia leggibile |
| Udine | nativo | 12498 | — | gia leggibile |
| Gorizia | nativo | 27764 | — | gia leggibile |
| Trieste | **OCR riuscito** | 0 | **15990** | da leggere |
| Bologna | nativo | 11844 | — | gia leggibile |
| Bologna | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Bologna | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Pesaro | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Ascoli Piceno | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Roma | nativo | 2738 | — | gia leggibile |
| Caserta | non scaricabile | — | — | HTTPError |
| Napoli | **OCR riuscito** | 0 | **41650** | da leggere |
| Avellino | nativo | 89357 | — | gia leggibile |
| Salerno | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Pescara | nativo | 10816 | — | gia leggibile |
| Palermo | **OCR riuscito** | 0 | **17449** | da leggere |
| Agrigento | non e un PDF | — | — | pagina HTML: l'atto va raggiunto da li |
| Siracusa | nativo | 11975 | — | gia leggibile |
| Pordenone | nativo | 14953 | — | gia leggibile |
| Pordenone | nativo | 9795 | — | gia leggibile |
| Fermo | nativo | 91904 | — | gia leggibile |

## Testi OCR prodotti

- **Trieste** (032006): `C:\Users\07500932\AppData\Local\Temp\em_delibere\rgenza-protezionecivile-fvg-it-municipalities-32006-attachments-285612.ocr.txt` — 15990 caratteri
- **Napoli** (063049): `C:\Users\07500932\AppData\Local\Temp\em_delibere\tatic-www-comune-napoli-it-wp-content-uploads-2025-05-DELIBERA-566-pdf.ocr.txt` — 41650 caratteri
- **Palermo** (082053): `C:\Users\07500932\AppData\Local\Temp\em_delibere\y-comune-palermo-it-js-server-uploads-spc-documenti-08092017114802-pdf.ocr.txt` — 17449 caratteri

Vanno **letti** per estrarne l'istruttoria e i soggetti consultati. L'OCR sbaglia su nomi propri, cifre e parti manoscritte: le citazioni letterali richiedono un riscontro visivo prima di finire nel paper.
