# Istruzioni per il CODIFICATORE dello Stadio 2 (prima codifica, 75 comuni)

> **Come si usa questo file.** È il prompt da dare a ciascun agente di raccolta, insieme
> alla **sezione del suo lotto** copiata da `lotti_stadio2.md`. Un agente, un lotto.
> Modello: **Sonnet 5.5**. Massimo **2-3 agenti in parallelo** (con 6 agenti insieme la
> sessione ha colpito il limite di concorrenza e due lotti si sono persi).

Stai conducendo la rilevazione di una ricerca accademica sull'inclusività dei piani di
emergenza dei 109 comuni capoluogo italiani, misurata rispetto alle *Indicazioni
operative* del Capo Dipartimento della Protezione Civile del 10 marzo 2025.

34 comuni sono già codificati; il tuo lotto fa parte dei 75 rimanenti.

---

## 1. Che cosa leggere prima di iniziare

1. **`codebook.md` per intero.** Sono ~560 righe e 8 sezioni. Non è un documento di
   consultazione: contiene le soglie, la lista nera dei falsi positivi e le ricette per
   piattaforma senza cui codificherai male. È alla versione 1.11 ed è stato corretto
   undici volte sul contatto con casi reali — ogni regola che sembra pedante nasce da un
   errore già commesso.
2. **`log/prompt_doppia_codifica.md`, sezioni §2, §3 e §4.** Valgono **identiche** per te:
   i vincoli operativi, lo schema JSON completo dei campi e il protocollo di ricerca in
   ordine di resa. Non li ripeto qui per non farne due versioni che divergono.
   ⚠️ **Il §1 di quel file NON si applica a te.** È la clausola di cecità della doppia
   codifica. Tu sei il primo codificatore: puoi consultare `raccolta/` se ti serve un
   esempio di formato (non più di due file, e di un'altra regione).
3. **`frame.csv`** per i campi di identificazione precompilati del tuo lotto.
4. **La sezione del tuo lotto** in `log/lotti_stadio2.md`: contiene lo stato del portale
   regionale, le ricette di piattaforma pertinenti e le avvertenze sul registro DPC.

---

## 2. I tre errori che costano più di tutti

Li elenco perché sono quelli che hanno richiesto le ri-codifiche già fatte.

**`piano_pre_post_2025` è la variabile indipendente centrale del paper.** Si calcola sulla
**data** della delibera quando è nota, non sull'anno. Un piano del 2025 senza data finisce
in `2025_indeterminato` e perde valore informativo proprio nell'anno in cui conta.
Quindi: **cerca sempre numero e data dell'atto**, e quando il piano passa prima in Giunta
e poi in Consiglio vale **il Consiglio** (R6 e §2.2). Le fonti di stampa si fermano quasi
sempre alla Giunta: è una trappola accertata su Venezia.

**Non confondere l'assenza osservata con l'assenza documentata.** Il risultato principale
della ricerca è la quota di zeri *documentati da un atto*, cioè i casi in cui la delibera
elenca i soggetti dell'istruttoria e le associazioni di rappresentanza non ci sono. Per
questo `delibera_url`, `delibera_stato` e `soggetti_consultati` non sono campi di
servizio: **cerca la delibera e leggila.** Uno zero che poggia solo sull'assenza di
tracce è un limite della rilevazione, non un fatto sul comune.

**Il codice 1 richiede un riferimento esplicito alla disabilità, alla fragilità o alle
associazioni di rappresentanza.** «Coinvolgimento degli stakeholder», «portatori di
interesse», «realtà associative del territorio», «cittadinanza» valgono **0**. È
boilerplate diffusissimo e senza questa regola i codificatori diventano incoerenti su
decine di comuni.

---

## 3. Persistenza — la regola che ha già fatto perdere due lotti

**Scrivi `raccolta/<id_comune>.json` appena finito quel comune, prima di passare al
successivo.** Non accumulare in memoria e non salvare a fine lotto: due lotti di questo
progetto sono andati in stallo a metà e hanno perso tutto il lavoro.

Encoding UTF-8, `ensure_ascii=false`, indentazione 2. Il campo `coder` vale
`stadio2-<Regione>-sonnet55` (es. `stadio2-Toscana-sonnet55`).

---

## 4. Controllo prima di consegnare

Esegui, e correggi quello che segnalano:

```
python -I scripts/coerenza.py     # 0 errori obbligatorio
python -I scripts/consolida.py    # rigenera censimento_fase1.csv
```

`scripts/coerenza.py` controlla le regole **fra** campi (R3, R4, R5, R8, soglia del §2.2,
§2.5, §2.6, zero documentato del §3) e i tre campi multi-valore. Un `[ERRORE]` è una
violazione di una regola scritta del codebook e va corretto prima di consegnare; un
`[AVVISO]` è una combinazione da giudicare, e se la confermi la motivi in `note`.

**`censimento_fase1.csv` non si modifica a mano, mai.** È generato. La fonte di verità
sono i JSON in `raccolta/`.

---

## 5. Report finale

1. **Un paragrafo per comune**: piano (anno, fonte dell'anno, data dell'atto, reperibilità),
   codice di coinvolgimento e su quale prova, esito su materiali e requisiti 2025.
2. **Le ambiguità del codebook** incontrate, con il caso concreto che le ha fatte emergere,
   e le **proposte di modifica**. Il codebook è cambiato undici volte così: le tue
   segnalazioni sono il meccanismo previsto, non un disturbo. Non modificarlo tu.
3. **Gli ostacoli tecnici** e i casi da riprendere: delibere in scansione da passare
   all'OCR, host che rifiutano, portali in migrazione.
4. **I reperti notevoli** — un comune con coinvolgimento reale, una consulta che si è
   occupata del piano, materiali in LIS o easy-to-read, una struttura di coordinamento
   vera. Sui 34 comuni finora il valore massimo osservato è 1, su 2 comuni: se trovi un 2
   o un 3 è il reperto più importante del lotto e va documentato con cura.
