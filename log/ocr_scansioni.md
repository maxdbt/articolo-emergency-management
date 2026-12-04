# OCR delle scansioni acquisite

Generato da `scripts/ocr_scansioni.py`. Nessuna richiesta di rete: lavora sui file gia' su disco.

> ⚠️ Il testo OCR serve a **leggere** il contenuto, non a citarlo: sbaglia su nomi propri, cifre e parti manoscritte. E **non** migliora l'accessibilita' del documento del comune, che per uno screen reader resta una scansione.

| Comune | documento | pagine | lette | caratteri | esito |
|---|---|---|---|---|---|
| Caserta | `T06.pdf` | 1 | 1 | 609 | riuscito |
| Caserta | `T07.pdf` | 1 | 1 | 891 | riuscito |
| Caserta | `T12.pdf` | 1 | 1 | 1032 | riuscito |
| Ferrara | `Ferrara_2023_07_A42MIRischioChimicoIndustrialeAnALLBVe.pdf` | 1 | 1 | 1885 | riuscito |
| Ferrara | `Ferrara_2023_08_A43MIRischioChimicoIndustrialeYara.pdf` | 1 | 1 | 1449 | riuscito |
| Novara | `Novara_2025_08_2025VerbConvComm02072025.pdf` | 11 | 11 | 27910 | riuscito |
| Siena | `Siena_2018_03_ALL01ProcedurePerGestioneRischi.pdf` | 53 | 53 | 91030 | riuscito |
| Siena | `Siena_2018_04_ALL05Normative.pdf` | 5 | 5 | 11690 | riuscito |
| Siena | `Siena_2018_05_ALL06ElencoComponentiEStruttureOperative.pdf` | 2 | 2 | 838 | riuscito |
| Siena | `Siena_2018_06_ALL12AttivitaAddestrative.pdf` | 6 | 6 | 8566 | riuscito |
| Siena | `Siena_2018_07_ALL13ProgrammiInformazionePopolazione.pdf` | 8 | 8 | 18200 | riuscito |
| Siena | `Siena_2018_08_ALL15SchedeSegnalazioneDelComune.pdf` | 5 | 5 | 5512 | riuscito |
| Venezia | `Venezia_2026_01_362026Piano2025.pdf` | 94 | 94 | 226550 | riuscito |

13 riusciti, 0 senza esito, 70 gia' presenti e non rifatti.

I testi stanno accanto ai documenti come `<documento>.ocr.txt` e `fase2_accessibilita.py` li usa da se' per la sonda dei termini, lasciando `testo_estraibile = no_scansione` perche' il documento del comune resta una scansione.
