# OCR delle scansioni acquisite

Generato da `scripts/ocr_scansioni.py`. Nessuna richiesta di rete: lavora sui file gia' su disco.

> ⚠️ Il testo OCR serve a **leggere** il contenuto, non a citarlo: sbaglia su nomi propri, cifre e parti manoscritte. E **non** migliora l'accessibilita' del documento del comune, che per uno screen reader resta una scansione.

| Comune | documento | pagine | lette | caratteri | esito |
|---|---|---|---|---|---|
| Caserta | `Caserta_2015_01_133631057141OOgraficoPianoEvacuazioneEmergenza.pdf` | 1 | 1 | 24 | senza esito: testo vuoto |
| Caserta | `Caserta_2015_03_PianoComunalePerLaGestioneDelleEmergenze1.pdf` | 130 | 130 | 142771 | riuscito |
| Firenze | `Firenze_2024_02_C24CartaOperativaAIB.pdf` | 1 | 1 | 130 | senza esito: testo vuoto |
| Firenze | `Firenze_2024_03_C26CartaAreeEmergenza.pdf` | 1 | 1 | 2835 | riuscito |
| Firenze | `Firenze_2024_05_C28AreeDiAttesaDallaPopolazione.pdf` | 1 | 1 | 836 | riuscito |
| Firenze | `Firenze_2024_06_C29AreaDiAmmassamentoSoccorritoriERisorse.pdf` | 1 | 1 | 354 | riuscito |
| Firenze | `Firenze_2024_07_C30CartaCentriDiAccoglienzaTemporanea.pdf` | 1 | 1 | 644 | riuscito |
| Firenze | `Firenze_2024_08_C32CartaSediDiAssocazioniDiVolontariatoDiProte.pdf` | 1 | 1 | 1366 | riuscito |
| Massa | `Massa_2024_13_SolvayChimicaItaliaMsALL12.pdf` | 2 | 2 | 2764 | riuscito |
| Massa | `Massa_2024_14_SolvayChimicaItaliaMsALL13.pdf` | 1 | 1 | 932 | riuscito |
| Massa | `Massa_2024_17_SolvayChimicaItaliaMsALL4.pdf` | 1 | 1 | 26 | senza esito: testo vuoto |
| Venezia | `Venezia_2026_05_Allegato4PEEPortoMarghera.pdf` | 122 | 122 | 183731 | riuscito |

9 riusciti, 3 senza esito, 44 gia' presenti e non rifatti.

I testi stanno accanto ai documenti come `<documento>.ocr.txt` e `fase2_accessibilita.py` li usa da se' per la sonda dei termini, lasciando `testo_estraibile = no_scansione` perche' il documento del comune resta una scansione.
