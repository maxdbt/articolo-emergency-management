# Istruzioni per Claude su questo progetto

Ricerca accademica: misurare l'inclusività dei piani di emergenza dei **109 comuni
capoluogo** italiani rispetto alle *Indicazioni operative del Capo Dipartimento della
Protezione Civile per la pianificazione degli interventi di protezione civile a favore di
persone con specifiche necessità* (10 marzo 2025, G.U. n. 68 del 22 marzo 2025).

**Stato al 04/12/2026:**
- **Fase 1 chiusa** (109 su 109, QA a 0 errori).
- **Materiali comunicativi (domanda 3) chiusi**: `pilota/`, fuso in `master` il 01/12.
- **Fase 2** (misure di inclusione nei piani): censimento CHIUSO il 04/12 (98 su 98, 92 eleggibili, con i recuperi manuali), risultati in `fase2/RISULTATI_fase2_v07.md`. Guida: `consegne/sessione_fase2_censimento.md`.
- **Scrittura avviata il 04/12**: **`SINTESI_esecutiva_completa.md`** (con il `.docx`) è il quadro d'insieme di tutte le analisi, con la tabella per comune `TABELLA_comuni.md`/`.csv`. Guida: `consegne/sessione_sintesi_esecutiva.md`.

**Da leggere per primi, in quest'ordine:**
1. **`consegne/PIANO_DI_LAVORO.md`**: che cosa manca per chiudere il paper, con le decisioni
   dell'utente;
2. i file in **`consegne/`**: una consegna per sessione, ciascuna con il proprio stato e la data.

`RUNBOOK.md` è fermo al 30/10.

**Chi lavora in parallelo** (per esempio il coautore con un altro Claude):
- scrive la propria consegna in `consegne/`, con «stato al GG/MM» in testa, e non tocca quelle degli
  altri;
- committa per percorso, mai con `git add -A`.

---

## Le cinque regole che non si violano mai

**1. `censimento_fase1.csv` è GENERATO. Non si modifica a mano, mai.**
La fonte di verità sono i 109 JSON in `raccolta/`, uno per comune. Si modifica il JSON e si
rigenera. Chi edita il CSV distrugge il dato alla prossima esecuzione di `consolida.py`,
senza che nessuno se ne accorga.

**2. `robots.txt` si verifica PRIMA di interrogare un host.**
Se il percorso è escluso — per esclusione nominale di un agente Claude o per una regola
generica che ci comprende — non si procede e si registra `robots_blocco`. **Non si cambia
user-agent, non si usano alias dell'host, non si risolvono CAPTCHA, non si aggirano i
blocchi WAF**: si registra in `ostacoli_tecnici` e si cerca l'atto altrove.
~1 richiesta al secondo per dominio, header `From: max.dbt@gmail.com`, timeout espliciti,
due tentativi poi si passa oltre.
*Questo vincolo è già costato due difetti trovati nel nostro stesso codice: `scarica.py` e
`snapshot.py` lo violavano entrambi. In un paper che misura la trasparenza altrui, un
protocollo rispettato solo finché nessuno controlla non è un protocollo.*

**3. Nessun elenco nominativo di persone con disabilità viene conservato.**
Mai scaricato, mai citato, mai aggregato. Vale anche per gli indirizzi delle aree di
evacuazione: non si riportano né si aggregano nei nostri output.

**4. Un ostacolo dei nostri strumenti non è un ostacolo del comune (R11).**
`nr` attribuisce al comune un deficit di trasparenza. Se non ci siamo arrivati noi — per un
limite di rete, un 429, un `robots.txt`, l'ambiente di esecuzione — **non si produce `nr`:
si sospende e si annota**. Questo errore si è presentato più volte e falsa la variabile che
la ricerca misura.

**5. Se cambia una regola del codebook, cambia la versione.**
Si alza il numero, si aggiunge una riga al registro del §8 con la motivazione e il caso
d'origine, e si ricodificano i comuni toccati. Il registro è materiale supplementare del
paper: è quello, non la tabella finale, che rende la misura contestabile da un revisore.
Distinguere sempre un **cambio di regola** (impone ricodifica) da un **chiarimento
additivo** (non la impone).

---

## Dopo ogni modifica ai dati

```
python -I scripts/coerenza.py      # 0 errori obbligatorio: e il cancello
python -I scripts/consolida.py     # rigenera censimento_fase1.csv
python -I scripts/statistiche.py   # rigenera log/statistiche.md
```

Tutti gli script si eseguono con `python -I`.

## Orientarsi

| File | Che cos'è |
|---|---|
| `codebook.md` | **lo strumento di misura.** §3 la scala del coinvolgimento, §4 i falsi positivi, §8 il registro delle versioni |
| `raccolta/*.json` | i dati, 109 file: **la fonte di verità** |
| `SINTESI_esecutiva_completa.md` | **il quadro d'insieme di tutte le analisi** (sinossi, metodologia, tabella per comune); il `.docx` è generato da `scripts/sintesi_docx.py` |
| `TABELLA_comuni.md` / `.csv` | i 109 comuni con i parametri dell'abstract, generati da `scripts/tabella_comuni.py` |
| `RISULTATI_fase1.md` | l'analisi distesa della Fase 1 · `SINTESI_esecutiva.md` la sintesi della sola Fase 1 |
| `log/arbitraggio.md` | i verbali delle decisioni: perché un caso è stato deciso così |
| `log/statistiche.md`, `log/coerenza.md`, `log/raggiungibilita.md` | **generati**, non si modificano a mano |
| `consegne/PIANO_DI_LAVORO.md` | **che cosa resta da fare**, aggiornato |
| `pilota/` | **domanda 3, materiali comunicativi e formati accessibili.** Dati in `pilota/materiali_v034/`, risultati in `pilota/RISULTATI_materiali_v034.md` (generato), guida in `consegne/sessione_analisi_clone.md` |
| `FASE2_codebook_bozza.md`, `fase2/` | Fase 2: lo strumento (codebook v0.7) e le codifiche dei piani |
| `RUNBOOK.md` | storico, fermo al 30/10 |

`piani/`, `materiali/` e `snapshot/` contengono i documenti scaricati e **non stanno su
GitHub** (si rigenerano con `scripts/scarica.py`). Ne sono versionati solo gli indici —
`_manifest.csv`, `_cartografie.csv`, `_stato.csv` — perché sono la prova di che cosa è
stato acquisito e quando.

## In sessione cloud

`piani/`, `materiali/` e `snapshot/` sono assenti, e `scripts/ocr.ps1` usa le API OCR di
Windows e non gira. Lo Stadio 4 e l'OCR si fanno in locale. Il container è effimero:
**ciò che non è committato e spinto è perduto.**

## Come si lavora qui

Commit frequenti e in italiano, spinti su `origin/master`. Il messaggio dice **perché**, non
solo cosa: questi commit sono il diario metodologico della ricerca.

Quando si delega a sottoagenti: lotti di raccolta su Sonnet, al massimo 2-3 in parallelo,
e **ogni agente persiste un JSON appena finito quel comune**, non a fine lotto — due lotti
sono già andati persi per questo.

**Segnalare gli errori invece di aggirarli.** Questo progetto è arrivato dov'è perché ogni
difetto trovato — nel codice, nei dati, nel codebook, in ciò che io stesso avevo scritto —
è stato dichiarato e messo a verbale. Un numero gonfiato nella direzione che fa comodo alla
tesi è il modo più facile di rovinare una ricerca.
