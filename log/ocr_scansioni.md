# OCR delle scansioni acquisite

Generato da `scripts/ocr_scansioni.py`. Nessuna richiesta di rete: lavora sui file gia' su disco.

> ⚠️ Il testo OCR serve a **leggere** il contenuto, non a citarlo: sbaglia su nomi propri, cifre e parti manoscritte. E **non** migliora l'accessibilita' del documento del comune, che per uno screen reader resta una scansione.

| Comune | documento | pagine | lette | caratteri | esito |
|---|---|---|---|---|---|
| Alessandria | `P001000669-003000-C1.pdf` | 1 | 1 | 1166 | riuscito |
| Alessandria | `P001000669-004000-C2.pdf` | 1 | 1 | 1165 | riuscito |
| Alessandria | `P001000669-005000-TavA.pdf` | 1 | 1 | 164 | senza esito: testo vuoto |
| Alessandria | `P001000669-006000-TavA1.pdf` | 1 | 1 | 353 | riuscito |
| Alessandria | `P001000669-007000-TavA2-2.pdf` | 1 | 1 | 286 | riuscito |
| Alessandria | `P001000669-008000-TavA3.pdf` | 1 | 1 | 409 | riuscito |
| Alessandria | `P001000669-009000-TavA4.pdf` | 1 | 1 | 340 | riuscito |
| Alessandria | `P001000669-010000-TavB.pdf` | 1 | 1 | 729 | riuscito |
| Alessandria | `P001000669-017000-TavD1.pdf` | 1 | 1 | 596 | riuscito |
| Alessandria | `P001000669-018000-TavD2-Tanaro.pdf` | 1 | 1 | 604 | riuscito |
| Alessandria | `P001000669-019000-TavD3-Bormida.pdf` | 1 | 1 | 613 | riuscito |
| Alessandria | `P001000669-020000-TavD4-RioLovassina.pdf` | 1 | 1 | 412 | riuscito |
| Alessandria | `P001000669-021000-TavD5-RioLoreto.pdf` | 1 | 1 | 375 | riuscito |
| Alessandria | `P001000669-022000-TavolaD.pdf` | 1 | 1 | 578 | riuscito |
| Novara | `Novara_2025_01_TestoPianoProtezioneCivile.pdf` | 133 | 133 | 8114 | riuscito |

14 riusciti, 1 senza esito, 56 gia' presenti e non rifatti.

I testi stanno accanto ai documenti come `<documento>.ocr.txt` e `fase2_accessibilita.py` li usa da se' per la sonda dei termini, lasciando `testo_estraibile = no_scansione` perche' il documento del comune resta una scansione.
