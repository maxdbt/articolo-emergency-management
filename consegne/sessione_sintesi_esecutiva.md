# Sintesi esecutiva e tabella per comune (inizio della scrittura, D)

**Stato al 04/12/2026, sera.** Tutte le analisi sono chiuse (Fase 1, Fase 2, materiali). Questa
sessione ha prodotto il quadro d'insieme richiesto dall'utente: la sinossi dei risultati, la tabella
per comune con i parametri dell'abstract e la metodologia in sintesi, in Markdown e in Word. È il
punto di partenza per scrivere il paper (sezione D di `PIANO_DI_LAVORO.md`).

## I file

| file | che cos'è | come si rigenera |
|---|---|---|
| `SINTESI_esecutiva_completa.md` | **il documento d'insieme**. §1 oggetto, §2 sinossi (6 punti), §3 tabella dei parametri, §4 metodologia in sintesi, §5 file e come si rigenerano, allegato con la tabella per comune | scritto a mano; la tabella dell'allegato è una copia di `TABELLA_comuni.md` |
| `SINTESI_esecutiva_completa.docx` | versione Word: testo verticale, tabella per comune in una sezione orizzontale (9 pagine) | `python -I scripts/sintesi_docx.py` (GENERATO: si cambia il Markdown o i dati, non il Word) |
| `TABELLA_comuni.md` / `.csv` | i 109 comuni per regione, con 15 parametri (il CSV ha in più gli abitanti e lo stato del piano in Fase 1) | `python -I scripts/tabella_comuni.py` (GENERATO) |
| `SINTESI_esecutiva.md` | la vecchia sintesi, solo Fase 1 | storica, non aggiornata |

Ordine di rigenerazione dopo una modifica ai dati: `fase2_risultati_v07.py` →
`pilota_risultati_v034.py` → `tabella_comuni.py`. Poi si ricopia la tabella nell'allegato della
sintesi, si aggiornano a mano le cifre di §2 e §3 se sono cambiate, e si esegue `sintesi_docx.py`.

## Decisioni dell'utente prese in questa sessione (04/12)

- **La tabella mostra lo stato ATTUALE del piano**, compresi i piani recuperati a mano dopo la
  Fase 1. Il segno **†** marca una differenza rispetto alla Fase 1 (ottobre 2026). Era stata proposta la sola
  Fase 1, e l'utente non era d'accordo.
  - Diventati «pubblicato †»: Agrigento, Campobasso, Enna, Pescara.
  - Diventati «pubblicato solo in parte †»: Bolzano (estratto), Lecco (estratto), Perugia (sintesi),
    Caltanissetta (una parte), Potenza (solo il regolamento). L'elenco è nel dizionario `SOLO_IN_PARTE`
    di `scripts/tabella_comuni.py`.
  - Regola: chi ha una codifica di Fase 2 eleggibile è «pubblicato»; gli altri tengono lo stato della
    Fase 1.
- **Parametri della tabella**, quelli dell'abstract più quelli che ho integrato io:
  - stato del piano, anno, prima o dopo il decreto;
  - PDF con testo leggibile e PDF taggati;
  - coinvolgimento (0-3) e impegno inclusivo;
  - indice di inclusione (media dei 9 requisiti, con il numero di requisiti codificati);
  - obiettivi con una procedura;
  - formati prescritti dal piano;
  - materiali sopra soglia, materiali propri e formati visti nei materiali propri.

## Le cifre (fonte unica: i file generati)

- **Piano:**
  - 93 su 109 comuni pubblicano il piano completo;
  - 5 lo pubblicano solo in parte;
  - 2 non lo pubblicano, pur attestandone l'esistenza (Cosenza, Salerno);
  - di 9 non c'è nessuna traccia.

  Su 99 piani datati, 78 sono anteriori al decreto e 20 successivi.
- **Accessibilità dei file del piano:** su 97 comuni con file, 76 hanno tutti i file leggibili,
  23 tutti i file taggati e 43 nessun file taggato.
- **Coinvolgimento:** in 102 comuni su 109 non c'è nessuna evidenza. È documentato (≥2) in 4
  comuni: Genova, Grosseto, Reggio di Calabria e Trento. L'impegno inclusivo deliberato c'è in 5.
- **Inclusione:** 92 piani valutabili, con una mediana di 0,33 su 3 e un massimo di 1,33 (Ancona).
  61 piani hanno almeno un obiettivo con una procedura. Formazione ed esercitazioni non hanno nessun
  codice ≥2. Prima/dopo il decreto: 0,33 contro 0,44, p = 0,074. La LIS è prescritta in 3 piani.
- **Materiali:** 105 comuni sopra soglia, 102 con materiali propri. Un formato accessibile verificato
  nei materiali propri c'è in 8 comuni (LIS in 8, sottotitoli in 2). Nessun comune ha materiali facili
  da leggere, in CAA o in braille.

## Lavoro tecnico di questa sessione, da sapere

- **Recuperi manuali dell'utente** in `recupero_manuale/<Comune>/`, integrati con
  `scripts/integra_manuale.py` (prima propone, poi esegue con `--esegui`; `--escludi=Comune,...`).
  Restano nelle cartelle alcuni file **esclusi di proposito**, che lo script riproporrà:
  - il piano speditivo provinciale di Campobasso;
  - il volantino incendi di Carbonia;
  - le carte `CM_*`, i `DEPLIA_*` e la pagina RIR di L'Aquila.

  Non vanno integrati come piano.
- **OCR:** i file con caratteri corrotti (`no_mojibake`) ora passano dall'OCR come le scansioni
  (`fase2_accessibilita.py`, `fase2_dossier.py`). Così si sono letti Venezia e Siena.
- **Verifiche umane aggiunte ai materiali** (`pilota/verifiche_umane_v034.json`):
  - il depliant INFN-LNGS di L'Aquila (italiano e inglese);
  - il vademecum DPC e la campagna incendi regionale per Novara, che passa a E1.
- **Codifiche superate:** stanno in `fase2/codifica_v07_superate/` e non si usano.

## Che cosa resta (per chi scrive)

1. Scrivere il paper partendo da `SINTESI_esecutiva_completa.md` (sezione D del piano di lavoro).
2. Nell'abstract: «over 30%» → **29,7%**.
3. Facoltativi, proposti all'utente e non ancora decisi:
   - analisi per regione;
   - figure;
   - controllo di validità convergente fra Fase 1 e materiali;
   - rimozione del remote git `analisi`, che non serve più.
4. Per l'utente: revocare le chiavi API Brave e YouTube; aggiungere il coautore come collaboratore su
   GitHub.
