# OCR delle scansioni acquisite

Generato da `scripts/ocr_scansioni.py`. Nessuna richiesta di rete: lavora sui file gia' su disco.

> ⚠️ Il testo OCR serve a **leggere** il contenuto, non a citarlo: sbaglia su nomi propri, cifre e parti manoscritte. E **non** migliora l'accessibilita' del documento del comune, che per uno screen reader resta una scansione.

| Comune | documento | pagine | lette | caratteri | esito |
|---|---|---|---|---|---|
| Pesaro | `C2-Modello-Intervento-pdf.pdf` | 1 | 1 | 8149 | riuscito |
| Pesaro | `N3-Modello-Intervento-pdf.pdf` | 1 | 1 | 13214 | riuscito |
| Pesaro | `S3-Modello-Intervento-pdf.pdf` | 1 | 1 | 7734 | riuscito |

3 riusciti, 0 senza esito, 41 gia' presenti e non rifatti.

I testi stanno accanto ai documenti come `<documento>.ocr.txt` e `fase2_accessibilita.py` li usa da se' per la sonda dei termini, lasciando `testo_estraibile = no_scansione` perche' il documento del comune resta una scansione.
