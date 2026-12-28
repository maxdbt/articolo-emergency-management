# Screening dello Stadio 1 — dove non c'è nulla da giudicare

**GENERATO** da `scripts/fase2_screening.py`: non si modifica a mano.

⚠️ **Questo file non contiene codici.** Dice, per ogni comune e per ciascuno degli otto requisiti, se esista una pagina in cui un termine del requisito coesiste con un'etichetta che nomina il gruppo (§6.1-bis). Dove non esiste, il codice è **0** e non serve un lettore. Dove esiste, il codice è **da giudicare** fra 1 e 2, e lo decide una persona o un agente applicando i quattro test del §6.3.

⚠️ La coesistenza è cercata **sulla stessa pagina**, mentre il codebook chiede «lo stesso passo o la stessa tabella di funzione»: lo screening è quindi più largo della regola, e i suoi zeri sono **conservativi**. È l'unica ragione per cui possono entrare in tabella.

⚠️⚠️ **La colonna «ambigue» non è un dettaglio.** Raccoglie le coesistenze in cui l'unica etichetta presente è `fragil*` o `vulnerabil*`, che il §6.1-bis **non decide**: la prima non compare fra le espressioni che contano, della seconda si dice che conta «solo quando il contesto riguarda inequivocabilmente le persone». Due codificatori indipendenti le hanno segnalate come primo punto, e su cinque record su dieci di una tornata il codice poggiava sulla deduzione che «persone fragili» contasse. **Il numero in quella colonna è il valore della decisione che resta da prendere.**

- ⚠️ `Chieti`: nessuna pagina leggibile in cache, salto.
## Il conto, e che cosa resta da comprare

Comuni passati: **98**. Celle comune×requisito: **784**.

| esito | celle | % |
|---|---|---|
| **zero** — nessuna coesistenza, nessun lettore necessario | 133 | 17.0% |
| **da giudicare** — 1 o 2, serve un lettore | 617 | 78.7% |
| ⚠️ **ambiguo** — solo `fragil*` o `vulnerabil*`, il §6.1-bis non decide | 34 | 4.3% |

**Il 17% delle celle non richiede un lettore.** È la quota di lavoro che lo screening toglie dal conto, e non per approssimazione: sono celle in cui il requisito e il gruppo non si incontrano su nessuna pagina del piano.

## Per requisito

| requisito | zero | da giudicare | ambiguo |
|---|---|---|---|
| `req_coordinamento` | 8 | 89 | 1 |
| `req_reti_supporto` | 19 | 72 | 7 |
| `req_dati` | 22 | 68 | 8 |
| `req_censimento_risorse` | 32 | 62 | 4 |
| `req_informazione_sul_piano` | 11 | 85 | 2 |
| `req_piano_comunicazione` | 13 | 83 | 2 |
| `req_formazione_esercitazioni` | 15 | 77 | 6 |
| `req_valutazione_necessita` | 13 | 81 | 4 |

## Dove guardare, comune per comune

*Le pagine elencate sono quelle in cui la coesistenza c'è: sono il materiale da leggere, non un codice.*

### Agrigento — 95 pagine

- **`req_coordinamento`** — da giudicare, 13 pagine: 24, 28, 32, 43, 44, 47, 52, 56, 59, 60, 61, 65, 73
  - gruppo: `anzian*`, `handicap*`, `ausil*`, `vulnerabil*` · requisito: `c.o.c`, `assistenza sociale`, `centro operativo comunale`, `funzione di supporto`
- **`req_reti_supporto`** — da giudicare, 5 pagine: 17, 43, 46, 51, 52
  - gruppo: `anzian*`, `handicap*`, `psichic*`, `vulnerabil*` · requisito: `prossimita`, `reti di supporto`
- **`req_dati`** — da giudicare, 4 pagine: 32, 43, 44, 47
  - gruppo: `anzian*`, `handicap*` · requisito: `registro`, `elenco delle persone`, `banca dati`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 32
  - gruppo: `anzian*`, `handicap*` · requisito: `casa di riposo`, `strutture alberghiere`
- **`req_informazione_sul_piano`** — da giudicare, 4 pagine: 52, 56, 59, 71
  - gruppo: `ausil*`, `sensorial*`, `anzian*`, `autosufficien*` · requisito: `scuole`, `segnaletica`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 8 pagine: 16, 24, 28, 43, 44, 52, 60, 73
  - gruppo: `anzian*`, `handicap*`, `disabil*`, `vulnerabil*` · requisito: `informazione alla popolazione`, `allertamento`, `portavoce`, `comunicazione in emergenza`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 32, 56
  - gruppo: `anzian*`, `handicap*`, `ausil*` · requisito: `formazione`, `esercitazioni`, `esercitazione`
- **`req_valutazione_necessita`** — da giudicare, 2 pagine: 41, 51
  - gruppo: `anzian*`, `inabil*`, `invalid*`, `invalidi` · requisito: `aree di accoglienza`, `presidio`, `infermieri`

### Alessandria — 370 pagine

- **`req_coordinamento`** — da giudicare, 1 pagine: 42
  - gruppo: `disabil*` · requisito: `coc`, `c.o.c`, `assistenza sociale`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 3
  - gruppo: `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 2 pagine: 17, 85
  - gruppo: `disabil*`, `condizioni di fragilita`, `fragilita sociale` · requisito: `banca dati`, `forma aggregata`, `elenco delle persone`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 85
  - gruppo: `vulnerabil*`, `disabil*` · requisito: `case di riposo`, `strutture alberghiere`
- **`req_informazione_sul_piano`** — da giudicare, 3 pagine: 22, 42, 85
  - gruppo: `vulnerabil*`, `disabil*`, `anzian*`, `minor*` · requisito: `scuole`, `sito web`, `assemblee pubbliche`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 6 pagine: 2, 15, 16, 17, 42, 49
  - gruppo: `minor*`, `disabil*`, `vulnerabil*`, `condizioni di fragilita` · requisito: `allertamento`, `informazione alla popolazione`, `informazione preventiva`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 7, 19, 22
  - gruppo: `minor*`, `anzian*`, `vulnerabil*` · requisito: `formazione`, `addestramento`, `esercitazioni`, `sensibilizzazione`

### Ancona — 407 pagine

- **`req_coordinamento`** — da giudicare, 16 pagine: 98, 163, 172, 187, 188, 197, 238, 239, 242, 387, 388, 390, 396, 399
  - gruppo: `disabil*`, `autosufficien*`, `non autosufficien*`, `specifiche necessita` · requisito: `c.o.c`, `assistenza sociale`, `coc`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 9 pagine: 23, 150, 151, 180, 238, 239, 241, 242, 243
  - gruppo: `disabil*`, `rete di supporto`, `minor*`, `motori*` · requisito: `prossimita`, `rete di supporto`
- **`req_dati`** — da giudicare, 10 pagine: 172, 188, 238, 239, 240, 241, 388, 390, 399, 404
  - gruppo: `disabil*`, `vulnerabil*`, `autosufficien*`, `non autosufficien*` · requisito: `registro`, `censimento della popolazione`, `dati personali`, `banca dati`
- **`req_censimento_risorse`** — da giudicare, 6 pagine: 14, 143, 232, 233, 238, 243
  - gruppo: `disabil*`, `motori*`, `non vedent*`, `sensorial*` · requisito: `barriere architettoniche`, `campeggi`, `villaggi turistici`, `struttura alberghiera`
- **`req_informazione_sul_piano`** — da giudicare, 14 pagine: 42, 150, 151, 152, 154, 175, 197, 205, 238, 240, 241, 242, 243, 244
  - gruppo: `disabil*`, `minor*`, `anzian*`, `sensorial*` · requisito: `scuole`, `segnaletica`, `sito web`, `app`
- **`req_piano_comunicazione`** — da giudicare, 11 pagine: 3, 152, 175, 197, 205, 237, 238, 242, 244, 399, 404
  - gruppo: `disabil*`, `minor*`, `fragil*`, `vulnerabil*` · requisito: `allertamento`, `informazione alla popolazione`, `social`, `numero verde`
- **`req_formazione_esercitazioni`** — da giudicare, 10 pagine: 35, 175, 237, 238, 239, 241, 242, 243, 244, 388
  - gruppo: `disabil*`, `sensorial*`, `rete di supporto`, `motori*` · requisito: `formazione`, `esercitazioni`, `sensibilizzazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 12 pagine: 163, 164, 172, 180, 187, 197, 239, 244, 388, 390, 396, 407
  - gruppo: `disabil*`, `autosufficien*`, `non autosufficien*`, `specifiche necessita` · requisito: `aree di accoglienza`, `presidio`, `esigenze immediate`, `valutazione delle esigenze`

### Arezzo — 156 pagine

- **`req_coordinamento`** — da giudicare, 4 pagine: 28, 38, 50, 63
  - gruppo: `minor*`, `anzian*`, `handicap*`, `portatori di handicap` · requisito: `centro operativo comunale`, `c.o.c`, `coc`, `servizi sociali`
- **`req_reti_supporto`** — da giudicare, 3 pagine: 78, 106, 128
  - gruppo: `minor*`, `anzian*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 1 pagine: 38
  - gruppo: `minor*` · requisito: `registro`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 145
  - gruppo: `ossigenoterapia` · requisito: `case di riposo`, `rsa`
- **`req_informazione_sul_piano`** — da giudicare, 5 pagine: 38, 70, 80, 84, 145
  - gruppo: `minor*`, `vulnerabil*`, `ossigenoterapia` · requisito: `scuole`, `app`, `sito istituzionale`
- **`req_piano_comunicazione`** — da giudicare, 3 pagine: 11, 31, 50
  - gruppo: `disabil*`, `minor*`, `condizioni di fragilita`, `fragilita sociale` · requisito: `allertamento`, `informazione alla popolazione`, `informazione preventiva`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 11, 38
  - gruppo: `minor*`, `condizioni di fragilita`, `disabil*`, `fragilita sociale` · requisito: `esercitazioni`, `formazione`, `corsi di formazione`, `sensibilizzazione`
- **`req_valutazione_necessita`** — da giudicare, 2 pagine: 11, 66
  - gruppo: `minor*`, `condizioni di fragilita`, `disabil*`, `fragilita sociale` · requisito: `presidio`

### Ascoli-Piceno — 103 pagine

- **`req_coordinamento`** — da giudicare, 9 pagine: 4, 5, 9, 10, 12, 18, 21, 26, 29
  - gruppo: `disabil*`, `autosufficien*`, `non autosufficien*`, `fragil*` · requisito: `c.o.c`, `coc`, `assistenza sociale`, `centro operativo comunale`
- **`req_dati`** — da giudicare, 5 pagine: 2, 10, 12, 21, 26
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*`, `allettat*` · requisito: `censimento della popolazione`, `registro`, `banca dati`
- **`req_censimento_risorse`** — da giudicare, 3 pagine: 6, 18, 19
  - gruppo: `disabil*`, `carrozzina`, `cognitiv*`, `cane guida` · requisito: `barriere architettoniche`, `sollevatore`
- **`req_informazione_sul_piano`** — da giudicare, 2 pagine: 2, 4
  - gruppo: `disabil*`, `specifiche esigenze`, `fragil*`, `vulnerabil*` · requisito: `app`, `segnaletica`, `scuole`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 3 pagine: 3, 4, 21
  - gruppo: `fragil*`, `vulnerabil*`, `disabil*`, `specifiche esigenze` · requisito: `informazione alla popolazione`, `allertamento`, `social`, `addetto stampa`
- **`req_formazione_esercitazioni`** — da giudicare, 7 pagine: 2, 3, 4, 10
  - gruppo: `disabil*`, `fragil*`, `specifiche esigenze`, `specifiche necessita` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 5 pagine: 7, 10, 12, 18, 29
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*`, `fragil*` · requisito: `aree di accoglienza`, `presidio`, `assistenti sociali`, `esigenze immediate`

### Avellino — 418 pagine

- **`req_coordinamento`** — da giudicare, 26 pagine: 8, 9, 10, 11, 12, 13, 15, 16, 17, 19, 20, 22, 25, 26
  - gruppo: `anzian*`, `minor*`, `vulnerabil*`, `ausil*` · requisito: `coc`, `centro operativo comunale`, `funzione di supporto`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 5 pagine: 18, 63, 69, 82, 89
  - gruppo: `minor*`, `vulnerabil*`, `ausil*`, `motori*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 6 pagine: 16, 17, 19, 32, 38, 53
  - gruppo: `minor*`, `vulnerabil*`, `disabil*`, `anzian*` · requisito: `censimento della popolazione`, `banca dati`, `privacy`
- **`req_censimento_risorse`** — ambiguo, 1 pagine: 43
  - gruppo: `vulnerabil*` · requisito: `campeggi`, `case di riposo`, `albergo`, `casa di riposo`
- **`req_informazione_sul_piano`** — da giudicare, 10 pagine: 12, 25, 26, 32, 37, 45, 53, 64, 69
  - gruppo: `anzian*`, `vulnerabil*`, `minor*`, `disabil*` · requisito: `scuole`, `app`, `sito web`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 13 pagine: 6, 10, 11, 12, 13, 18, 24, 25, 26, 37, 50
  - gruppo: `vulnerabil*`, `anzian*`, `ausil*`, `autosufficien*` · requisito: `allertamento`, `informazione alla popolazione`, `addetto stampa`, `social`
- **`req_formazione_esercitazioni`** — da giudicare, 10 pagine: 3, 4, 6, 10, 11, 12, 19, 20, 22, 25
  - gruppo: `vulnerabil*`, `minor*`, `ausil*`, `anzian*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 22 pagine: 6, 7, 8, 9, 10, 11, 12, 13, 15, 17, 19, 22, 24, 37
  - gruppo: `vulnerabil*`, `minor*`, `anzian*`, `ausil*` · requisito: `presidio`, `aree di accoglienza`, `infermieri`, `triage`

### Bari — 1379 pagine

- **`req_coordinamento`** — da giudicare, 29 pagine: 601, 602, 987, 993, 1139, 1143, 1148, 1153, 1155, 1159, 1191, 1192, 1200, 1201
  - gruppo: `anzian*`, `disabil*`, `autosufficien*`, `non autosufficien*` · requisito: `assistenza sociale`, `coc`, `c.o.c`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 1288
  - gruppo: `cognitiv*`, `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 11 pagine: 1139, 1143, 1145, 1149, 1155, 1200, 1201, 1207, 1211, 1254, 1299
  - gruppo: `autosufficien*`, `non autosufficien*`, `anzian*`, `disabil*` · requisito: `censimento della popolazione`, `privacy`, `registro`
- **`req_censimento_risorse`** — da giudicare, 13 pagine: 48, 85, 86, 498, 645, 655, 670, 678, 684, 692, 716, 1148, 1221
  - gruppo: `anzian*`, `minor*`, `fragil*`, `disabil*` · requisito: `albergo`, `casa di riposo`, `rsa`, `case di riposo`
- **`req_informazione_sul_piano`** — da giudicare, 18 pagine: 46, 48, 49, 85, 86, 426, 435, 603, 656, 686, 718, 918, 949, 993
  - gruppo: `minor*`, `vulnerabil*`, `anzian*`, `invalid*` · requisito: `sito web`, `scuole`, `segnaletica`, `app`
- **`req_piano_comunicazione`** — da giudicare, 11 pagine: 447, 630, 632, 726, 993, 1137, 1192, 1244, 1245, 1262, 1271
  - gruppo: `minor*`, `vulnerabil*`, `ausil*`, `anzian*` · requisito: `allertamento`, `informazione alla popolazione`, `informazione preventiva`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 9 pagine: 716, 726, 798, 813, 987, 1250, 1271, 1289, 1331
  - gruppo: `minor*`, `vulnerabil*`, `anzian*`, `dializzat*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `corsi di formazione`
- **`req_valutazione_necessita`** — da giudicare, 17 pagine: 660, 987, 993, 1141, 1145, 1155, 1205, 1211, 1225, 1250, 1252, 1254, 1270, 1271
  - gruppo: `minor*`, `autosufficien*`, `non autosufficien*`, `disabil*` · requisito: `aree di accoglienza`, `presidio`, `triage`, `area di accoglienza`

### Barletta — 541 pagine

- **`req_coordinamento`** — da giudicare, 28 pagine: 209, 324, 328, 384, 388, 390, 393, 398, 400, 404, 417, 421, 422, 428
  - gruppo: `anzian*`, `autosufficien*`, `non autosufficien*`, `disabil*` · requisito: `assistenza sociale`, `coc`, `c.o.c`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 505
  - gruppo: `cognitiv*`, `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 10 pagine: 384, 388, 390, 394, 400, 421, 422, 428, 475, 516
  - gruppo: `anzian*`, `disabil*`, `autosufficien*`, `non autosufficien*` · requisito: `censimento della popolazione`, `anonim*`, `elenco delle persone`, `privacy`
- **`req_censimento_risorse`** — da giudicare, 3 pagine: 393, 442, 485
  - gruppo: `fragil*`, `anzian*`, `disabil*`, `ausil*` · requisito: `albergo`, `strutture alberghiere`, `case di riposo`, `rsa`
- **`req_informazione_sul_piano`** — da giudicare, 13 pagine: 171, 328, 463, 519, 520, 521, 523, 526, 531, 532, 538, 539, 540
  - gruppo: `minor*`, `vulnerabil*`, `disabil*`, `deambul*` · requisito: `sito web`, `scuole`, `segnaletica`, `app`
- **`req_piano_comunicazione`** — da giudicare, 5 pagine: 180, 218, 328, 485, 501
  - gruppo: `vulnerabil*`, `minor*`, `deambul*`, `ausil*` · requisito: `allertamento`, `informazione alla popolazione`, `informazione preventiva`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 5 pagine: 12, 324, 472, 501, 505
  - gruppo: `minor*`, `dializzat*`, `disabil*`, `anzian*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `corsi di formazione`
- **`req_valutazione_necessita`** — da giudicare, 19 pagine: 171, 235, 324, 328, 386, 390, 400, 426, 430, 432, 446, 464, 472, 475
  - gruppo: `minor*`, `autosufficien*`, `non autosufficien*`, `disabil*` · requisito: `aree di accoglienza`, `presidio`, `triage`, `area di accoglienza`

### Belluno — 203 pagine

- **`req_coordinamento`** — da giudicare, 3 pagine: 28, 128, 137
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `specifiche necessita` · requisito: `coc`, `centro operativo comunale`, `funzione di supporto`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 3 pagine: 53, 66, 74
  - gruppo: `minor*`, `fragil*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 1 pagine: 28
  - gruppo: `autosufficien*`, `disabil*`, `non autosufficien*`, `specifiche necessita` · requisito: `banca dati`, `registro`, `privacy`, `schedatura`
- **`req_censimento_risorse`** — da giudicare, 6 pagine: 7, 80, 91, 109, 137, 158
  - gruppo: `anzian*`, `disabil*`, `vulnerabil*`, `minor*` · requisito: `campeggi`, `case di riposo`, `rsa`, `casa di riposo`
- **`req_informazione_sul_piano`** — da giudicare, 4 pagine: 127, 155, 158, 159
  - gruppo: `anzian*`, `vulnerabil*`, `disabil*`, `ridotta autonomia` · requisito: `scuole`, `conoscenza del piano`, `diffusione del piano`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 5 pagine: 45, 82, 127, 155, 159
  - gruppo: `vulnerabil*`, `anzian*`, `minor*`, `autosufficien*` · requisito: `allertamento`, `informazione alla popolazione`, `numero verde`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 6 pagine: 15, 74, 80, 81, 155, 158
  - gruppo: `minor*`, `anzian*`, `disabil*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `sensibilizzazione`
- **`req_valutazione_necessita`** — da giudicare, 3 pagine: 29, 45, 167
  - gruppo: `minor*`, `psichic*` · requisito: `presidio`, `svei`, `assistenza domiciliare`

### Benevento — 295 pagine

- **`req_coordinamento`** — da giudicare, 14 pagine: 122, 127, 160, 179, 186, 191, 193, 194, 196, 199, 203, 220, 221, 237
  - gruppo: `disabil*`, `anzian*`, `autosufficien*`, `non autosufficien*` · requisito: `c.o.c`, `centro operativo comunale`, `assistenza sociale`, `coc`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 104
  - gruppo: `vulnerabil*`, `minor*` · requisito: `prossimita`
- **`req_dati`** — ambiguo, 1 pagine: 238
  - gruppo: `fragil*` · requisito: `registro`, `censimento della popolazione`, `anagrafe delle fragilita`
- **`req_censimento_risorse`** — ambiguo, 1 pagine: 113
  - gruppo: `vulnerabil*` · requisito: `case di riposo`, `campeggi`
- **`req_informazione_sul_piano`** — da giudicare, 3 pagine: 115, 165, 199
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*`, `anzian*` · requisito: `scuole`, `sito istituzionale`, `segnaletica`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 3 pagine: 104, 199, 244
  - gruppo: `fragil*`, `vulnerabil*`, `minor*`, `autosufficien*` · requisito: `allertamento`, `informazione alla popolazione`, `numero verde`, `ufficio stampa`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 101, 237
  - gruppo: `vulnerabil*`, `minor*`, `disabil*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `esercitazione`
- **`req_valutazione_necessita`** — da giudicare, 4 pagine: 122, 127, 191, 193
  - gruppo: `anzian*`, `disabil*`, `handicap*`, `portatori di handicap` · requisito: `presidio`, `aree di accoglienza`, `infermieri`

### Bergamo — 100 pagine

- **`req_coordinamento`** — da giudicare, 4 pagine: 54, 68, 74, 78
  - gruppo: `vulnerabil*`, `ausil*`, `specifiche necessita`, `cognitiv*` · requisito: `coc`, `centro operativo comunale`, `assistenza sociale`, `funzione di supporto`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 35, 42
  - gruppo: `vulnerabil*`, `motori*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 2 pagine: 42, 74
  - gruppo: `motori*`, `cognitiv*`, `disabil*`, `intellettiv*` · requisito: `garante`, `registro`, `forma aggregata`, `privacy`
- **`req_informazione_sul_piano`** — da giudicare, 2 pagine: 35, 68
  - gruppo: `motori*`, `specifiche necessita` · requisito: `scuole`, `sito web`, `app`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 3 pagine: 28, 68, 78
  - gruppo: `vulnerabil*`, `specifiche esigenze`, `specifiche necessita`, `minor*` · requisito: `allertamento`, `informazione alla popolazione`, `social`, `numero verde`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 29, 33
  - gruppo: `vulnerabil*`, `minor*` · requisito: `formazione`, `esercitazione`, `esercitazioni`, `addestramento`
- **`req_valutazione_necessita`** — ambiguo, 1 pagine: 52
  - gruppo: `vulnerabil*` · requisito: `presidio`, `aree di accoglienza`, `triage`

### Biella — 179 pagine

- **`req_coordinamento`** — da giudicare, 17 pagine: 26, 97, 99, 101, 103, 104, 105, 107, 109, 113, 115, 118, 121, 127
  - gruppo: `ausil*`, `disabil*`, `motori*`, `anzian*` · requisito: `coc`, `c.o.c`, `assistenza sociale`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 6 pagine: 103, 105, 107, 109, 127, 139
  - gruppo: `ausil*`, `disabil*`, `anzian*`, `motori*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 8 pagine: 26, 101, 110, 113, 115, 121, 122, 141
  - gruppo: `ausil*`, `motori*`, `vulnerabil*`, `anzian*` · requisito: `censimento della popolazione`, `registro`, `elenco delle persone`, `banca dati`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 32
  - gruppo: `anzian*` · requisito: `case di riposo`, `strutture alberghiere`
- **`req_informazione_sul_piano`** — da giudicare, 21 pagine: 26, 97, 98, 100, 102, 104, 105, 107, 108, 109, 110, 113, 115, 116
  - gruppo: `ausil*`, `anzian*`, `disabil*`, `motori*` · requisito: `scuole`, `segnaletica`, `sito web`, `app`
- **`req_piano_comunicazione`** — da giudicare, 13 pagine: 26, 98, 100, 101, 102, 104, 106, 108, 110, 113, 116, 167, 175
  - gruppo: `ausil*`, `anzian*`, `autosufficien*`, `non autosufficien*` · requisito: `informazione alla popolazione`, `allertamento`, `informazione preventiva`, `social`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 95
  - gruppo: `vulnerabil*`, `minor*` · requisito: `formazione`, `esercitazioni`
- **`req_valutazione_necessita`** — da giudicare, 19 pagine: 26, 98, 100, 101, 102, 104, 106, 107, 115, 116, 118, 119, 122, 128
  - gruppo: `ausil*`, `anzian*`, `motori*`, `disabil*` · requisito: `presidio`, `aree di accoglienza`, `area di accoglienza`, `assistenti sociali`

### Bologna — 308 pagine

- **`req_coordinamento`** — da giudicare, 10 pagine: 3, 31, 42, 45, 49, 54, 91, 92, 93, 132
  - gruppo: `fragil*`, `vulnerabil*`, `minor*`, `ausil*` · requisito: `c.o.c`, `coc`, `centro operativo comunale`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 3 pagine: 18, 26, 70
  - gruppo: `minor*`, `motori*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 1 pagine: 42
  - gruppo: `anzian*`, `diversamente abil*`, `minor*`, `psichic*` · requisito: `censimento della popolazione`, `banca dati`, `dati personali`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 54
  - gruppo: `vulnerabil*`, `anzian*`, `autosufficien*`, `diversamente abil*` · requisito: `case di riposo`, `campeggi`
- **`req_informazione_sul_piano`** — da giudicare, 6 pagine: 1, 14, 15, 67, 76, 92
  - gruppo: `fragil*`, `vulnerabil*`, `ausil*`, `minor*` · requisito: `scuole`, `sito web`, `segnaletica`, `app`
- **`req_piano_comunicazione`** — da giudicare, 7 pagine: 14, 15, 20, 31, 54, 74
  - gruppo: `minor*`, `fragil*`, `vulnerabil*`, `anzian*` · requisito: `ufficio stampa`, `informazione alla popolazione`, `allertamento`, `social`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 33
  - gruppo: `fragil*`, `vulnerabil*`, `minor*`, `motori*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `sensibilizzazione`
- **`req_valutazione_necessita`** — da giudicare, 2 pagine: 49, 132
  - gruppo: `fragil*`, `anzian*`, `autosufficien*`, `diversamente abil*` · requisito: `presidio`, `aree di accoglienza`, `presidio sanitario`

### Bolzano — 12 pagine

⚠️ **Nessun requisito ha una coesistenza**: zero su tutti e otto, senza bisogno di un lettore.

### Brescia — 236 pagine

- **`req_coordinamento`** — da giudicare, 1 pagine: 129
  - gruppo: `disabil*`, `salvavita` · requisito: `coc`, `centro operativo comunale`, `terzo settore`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 195, 196
  - gruppo: `vulnerabil*`, `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 1 pagine: 179
  - gruppo: `anzian*` · requisito: `censimento della popolazione`, `forma aggregata`, `registro`, `anagrafe della fragilita`
- **`req_censimento_risorse`** — da giudicare, 4 pagine: 77, 78, 178, 179
  - gruppo: `disabil*`, `anzian*`, `vulnerabil*`, `sord*` · requisito: `rsa`, `case di riposo`, `casa di riposo`, `r.s.a`
- **`req_informazione_sul_piano`** — da giudicare, 9 pagine: 67, 129, 132, 137, 139, 141, 147, 149, 163
  - gruppo: `disabil*`, `salvavita`, `vulnerabil*`, `anzian*` · requisito: `scuole`, `segnaletica`, `app`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 141, 163, 172
  - gruppo: `disabil*`, `vulnerabil*`, `salvavita` · requisito: `formazione`, `percorso formativo`, `esercitazioni`, `sensibilizzazione`
- **`req_valutazione_necessita`** — da giudicare, 3 pagine: 111, 115, 172
  - gruppo: `vulnerabil*`, `disabil*`, `anzian*`, `minor*` · requisito: `presidio`, `infermieri`, `triage`

### Brindisi — 164 pagine

- **`req_coordinamento`** — da giudicare, 6 pagine: 19, 33, 34, 46, 62, 76
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*`, `ausil*` · requisito: `coc`, `c.o.c`, `assistenza sociale`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 1
  - gruppo: `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 1 pagine: 76
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*` · requisito: `censimento della popolazione`
- **`req_censimento_risorse`** — ambiguo, 3 pagine: 17, 58
  - gruppo: `vulnerabil*` · requisito: `case di riposo`
- **`req_informazione_sul_piano`** — da giudicare, 1 pagine: 1
  - gruppo: `vulnerabil*`, `minor*` · requisito: `scuole`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 7 pagine: 2, 17, 30, 33, 34, 46, 76
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*`, `minor*` · requisito: `allertamento`, `addetto stampa`, `comunicazione in emergenza`, `informazione preventiva`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 2, 19
  - gruppo: `minor*` · requisito: `formazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 1 pagine: 46
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*` · requisito: `presidio`, `aree di accoglienza`

### Cagliari — 408 pagine

- **`req_coordinamento`** — da giudicare, 12 pagine: 8, 10, 11, 13, 14, 15, 18, 20, 24, 33, 34
  - gruppo: `autosufficien*`, `non autosufficien*`, `vulnerabil*`, `ausil*` · requisito: `coc`, `assistenza sociale`, `sanita e assistenza sociale`, `c.o.c`
- **`req_dati`** — da giudicare, 3 pagine: 8, 13, 14
  - gruppo: `autosufficien*`, `non autosufficien*`, `vulnerabil*`, `anzian*` · requisito: `censimento della popolazione`, `registro`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 7
  - gruppo: `allettat*`, `anzian*`, `disabil*` · requisito: `strutture alberghiere`, `pedana`, `casa di riposo`
- **`req_informazione_sul_piano`** — da giudicare, 6 pagine: 5, 10, 15, 23, 32, 34
  - gruppo: `autosufficien*`, `non autosufficien*`, `vulnerabil*`, `disabil*` · requisito: `scuole`, `segnaletica`, `sito istituzionale`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 5 pagine: 5, 10, 15, 23, 25
  - gruppo: `ausil*`, `vulnerabil*`, `disabil*` · requisito: `allertamento`, `sms`, `ufficio stampa`, `sportello`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 23
  - gruppo: `ausil*`, `vulnerabil*` · requisito: `formazione`, `esercitazioni`
- **`req_valutazione_necessita`** — da giudicare, 6 pagine: 8, 10, 13, 14, 26
  - gruppo: `vulnerabil*`, `ausil*`, `autosufficien*`, `non autosufficien*` · requisito: `aree di accoglienza`, `presidio`, `presidio medico`

### Caltanissetta — 24 pagine

- **`req_coordinamento`** — ambiguo, 1 pagine: 15
  - gruppo: `fragil*` · requisito: `centro operativo comunale`, `coc`, `terzo settore`, `assistenza sociale`
- **`req_dati`** — ambiguo, 1 pagine: 19
  - gruppo: `fragil*` · requisito: `dati personali`, `registro`
- **`req_valutazione_necessita`** — ambiguo, 2 pagine: 15, 16
  - gruppo: `fragil*` · requisito: `presidio`, `area di accoglienza`

### Campobasso — 210 pagine

- **`req_coordinamento`** — da giudicare, 6 pagine: 90, 148, 172, 175, 185, 201
  - gruppo: `vulnerabil*`, `anzian*`, `allettat*`, `disabil*` · requisito: `c.o.c`, `funzione di supporto`, `centro operativo comunale`, `assistenza sociale`
- **`req_dati`** — da giudicare, 1 pagine: 78
  - gruppo: `motori*` · requisito: `registro`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 78, 84
  - gruppo: `vulnerabil*`, `motori*` · requisito: `casa di riposo`, `campeggi`, `r.s.a`, `albergo`
- **`req_informazione_sul_piano`** — da giudicare, 4 pagine: 78, 117, 148, 185
  - gruppo: `anzian*`, `vulnerabil*`, `motori*`, `disabil*` · requisito: `scuole`, `segnaletica`, `app`
- **`req_piano_comunicazione`** — da giudicare, 1 pagine: 172
  - gruppo: `vulnerabil*`, `anzian*`, `disabil*`, `ridotta autonomia` · requisito: `allertamento`, `informazione alla popolazione`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 31, 201
  - gruppo: `vulnerabil*`, `ausil*`, `allettat*` · requisito: `esercitazioni`, `formazione`, `addestramento`, `corsi di formazione`
- **`req_valutazione_necessita`** — da giudicare, 2 pagine: 90, 172
  - gruppo: `vulnerabil*`, `anzian*`, `disabil*`, `ridotta autonomia` · requisito: `presidio`, `presidio sanitario`, `assistenti sociali`, `assistenza domiciliare`

### Carbonia — 195 pagine

- **`req_coordinamento`** — da giudicare, 15 pagine: 18, 43, 44, 45, 46, 48, 49, 52, 53, 84, 86, 89, 90, 93
  - gruppo: `autosufficien*`, `disabil*`, `non autosufficien*`, `anzian*` · requisito: `coc`, `assistenza sociale`, `c.o.c`, `centro operativo comunale`
- **`req_dati`** — da giudicare, 3 pagine: 27, 43, 45
  - gruppo: `disabil*`, `anzian*`, `ridotta autonomia` · requisito: `censimento della popolazione`, `dati personali`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 32
  - gruppo: `disabil*` · requisito: `albergo`, `pedana`
- **`req_informazione_sul_piano`** — da giudicare, 4 pagine: 18, 19, 30, 71
  - gruppo: `disabil*`, `ausil*` · requisito: `scuole`, `sito istituzionale`, `segnaletica`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 11 pagine: 3, 18, 19, 24, 30, 35, 37, 44, 46, 49, 90
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `ausil*` · requisito: `allertamento`, `informazione alla popolazione`, `sportello`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 4 pagine: 3, 18, 30, 44
  - gruppo: `ausil*`, `autosufficien*`, `non autosufficien*` · requisito: `formazione`, `esercitazione`, `esercitazioni`
- **`req_valutazione_necessita`** — da giudicare, 12 pagine: 35, 37, 44, 45, 46, 48, 49, 53, 84, 89, 90, 94
  - gruppo: `autosufficien*`, `disabil*`, `non autosufficien*`, `anzian*` · requisito: `presidio`, `aree di accoglienza`, `area di accoglienza`

### Caserta — 340 pagine

- **`req_coordinamento`** — da giudicare, 28 pagine: 7, 8, 11, 13, 14, 16, 18, 20, 21, 35, 36, 39, 41, 45
  - gruppo: `disabil*`, `ausil*`, `vulnerabil*`, `ridotta mobilita` · requisito: `c.o.c`, `coc`, `assistenza sociale`, `funzione di supporto`
- **`req_reti_supporto`** — da giudicare, 5 pagine: 39, 45, 46, 55, 58
  - gruppo: `autosufficien*`, `non autosufficien*`, `ausil*`, `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 5 pagine: 8, 44, 55, 71, 81
  - gruppo: `vulnerabil*`, `disabil*`, `autosufficien*`, `ridotta mobilita` · requisito: `censimento della popolazione`, `banca dati`, `dati personali`, `garante`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 16
  - gruppo: `vulnerabil*`, `anzian*` · requisito: `campeggi`, `case di riposo`, `albergo`, `villaggi turistici`
- **`req_informazione_sul_piano`** — da giudicare, 13 pagine: 5, 8, 14, 18, 20, 45, 48, 67, 71, 73, 81, 83, 85
  - gruppo: `disabil*`, `esigenze specifiche`, `ridotta mobilita`, `vulnerabil*` · requisito: `scuole`, `segnaletica`, `pubblicazione del piano`, `sito istituzionale`
- **`req_piano_comunicazione`** — da giudicare, 7 pagine: 7, 13, 30, 35, 39, 44, 56
  - gruppo: `vulnerabil*`, `ausil*`, `autosufficien*`, `disabil*` · requisito: `allertamento`, `informazione alla popolazione`, `sms`, `comunicazione in emergenza`
- **`req_formazione_esercitazioni`** — da giudicare, 5 pagine: 7, 16, 30, 48, 85
  - gruppo: `vulnerabil*`, `ausil*`, `disabil*` · requisito: `formazione`, `addestramento`, `esercitazioni`, `esercitazione`
- **`req_valutazione_necessita`** — da giudicare, 17 pagine: 21, 23, 35, 36, 39, 41, 44, 45, 46, 55, 57, 58, 59, 62
  - gruppo: `autosufficien*`, `ausil*`, `non autosufficien*`, `vulnerabil*` · requisito: `presidio`, `aree di accoglienza`, `infermieri`

### Catania — 712 pagine

- **`req_coordinamento`** — da giudicare, 47 pagine: 4, 5, 7, 8, 9, 10, 12, 14, 15, 16, 18, 19, 20, 21
  - gruppo: `vulnerabil*`, `anzian*`, `autosufficien*`, `non autosufficien*` · requisito: `c.o.c`, `assistenza sociale`, `centro operativo comunale`, `coc`
- **`req_reti_supporto`** — da giudicare, 13 pagine: 4, 12, 13, 17, 20, 21, 22, 23, 38, 39, 44, 55
  - gruppo: `minor*`, `autosufficien*`, `anzian*`, `vulnerabil*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 10 pagine: 9, 15, 22, 23, 43, 44, 46, 47, 89
  - gruppo: `vulnerabil*`, `anzian*`, `autosufficien*`, `non autosufficien*` · requisito: `censimento della popolazione`, `anagrafe della fragilita`, `registro`, `banca dati`
- **`req_censimento_risorse`** — da giudicare, 9 pagine: 8, 10, 12, 30, 31, 32, 52, 53
  - gruppo: `autosufficien*`, `non autosufficien*`, `anzian*`, `vulnerabil*` · requisito: `mezzi idonei al trasporto`, `case di riposo`, `albergo`, `strutture alberghiere`
- **`req_informazione_sul_piano`** — da giudicare, 11 pagine: 10, 12, 20, 23, 24, 30, 31, 32, 44, 48
  - gruppo: `vulnerabil*`, `anzian*`, `minor*`, `handicap*` · requisito: `scuole`, `segnaletica`, `sito web`, `app`
- **`req_piano_comunicazione`** — da giudicare, 23 pagine: 3, 4, 6, 7, 8, 12, 14, 15, 18, 19, 26, 29, 30, 39
  - gruppo: `vulnerabil*`, `anzian*`, `autosufficien*`, `ausil*` · requisito: `informazione alla popolazione`, `allertamento`, `informazione preventiva`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 12 pagine: 5, 10, 12, 17, 20, 25, 26, 70, 71, 76, 89, 94
  - gruppo: `vulnerabil*`, `anzian*`, `fragil*`, `minor*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 28 pagine: 5, 8, 9, 10, 16, 19, 21, 22, 23, 26, 27, 29, 30, 33
  - gruppo: `anzian*`, `autosufficien*`, `non autosufficien*`, `vulnerabil*` · requisito: `presidio`, `aree di accoglienza`, `assistenza domiciliare`, `triage`

### Catanzaro — 70 pagine

- **`req_coordinamento`** — da giudicare, 2 pagine: 68, 102
  - gruppo: `autosufficien*`, `non autosufficien*`, `vulnerabil*`, `disabil*` · requisito: `c.o.c`, `funzione di supporto`, `centro operativo comunale`, `assistenza sociale`
- **`req_informazione_sul_piano`** — da giudicare, 2 pagine: 15, 84
  - gruppo: `motori*`, `minor*` · requisito: `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 4 pagine: 68, 80, 82, 84
  - gruppo: `minor*`, `autosufficien*`, `non autosufficien*` · requisito: `allertamento`, `informazione alla popolazione`, `social`, `ufficio stampa`

### Como — 736 pagine

- **`req_coordinamento`** — da giudicare, 12 pagine: 1, 5, 6, 7, 10, 18, 26, 41, 186, 187
  - gruppo: `vulnerabil*`, `disabil*`, `anzian*`, `fragil*` · requisito: `coc`, `c.o.c`, `centro operativo comunale`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 6 pagine: 88, 133, 143, 296, 341, 351
  - gruppo: `disabil*`, `motori*`, `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 2 pagine: 6, 7
  - gruppo: `fragil*`, `vulnerabil*`, `disabil*`, `anzian*` · requisito: `registro`, `elenco delle persone`, `censimento della popolazione`, `banca dati`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 18, 92
  - gruppo: `minor*`, `anzian*`, `disabil*` · requisito: `casa di riposo`, `r.s.a`, `residenza sanitaria`, `strutture sociosanitarie`
- **`req_informazione_sul_piano`** — da giudicare, 5 pagine: 12, 87, 88, 295, 296
  - gruppo: `minor*`, `disabil*`, `vulnerabil*` · requisito: `segnaletica`, `scuole`, `app`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 8 pagine: 1, 5, 6, 10, 21, 55
  - gruppo: `disabil*`, `fragil*`, `vulnerabil*`, `ausil*` · requisito: `informazione alla popolazione`, `allertamento`, `informazione preventiva`, `social`
- **`req_formazione_esercitazioni`** — da giudicare, 4 pagine: 42, 91, 250, 299
  - gruppo: `disabil*`, `ausil*`, `vulnerabil*` · requisito: `esercitazioni`, `formazione`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 10 pagine: 5, 6, 10, 37, 133, 143, 171, 341, 351
  - gruppo: `vulnerabil*`, `fragil*`, `disabil*`, `minor*` · requisito: `presidio`, `triage`, `aree di accoglienza`, `area di accoglienza`

### Cremona — 239 pagine

- **`req_coordinamento`** — da giudicare, 2 pagine: 6, 123
  - gruppo: `fragil*`, `anzian*`, `minor*` · requisito: `coc`, `c.o.c`, `centro operativo comunale`, `servizi sociali`
- **`req_reti_supporto`** — da giudicare, 3 pagine: 6, 7, 75
  - gruppo: `minor*`, `anzian*`, `inabil*`, `fragil*` · requisito: `prossimita`, `reti di prossimita`
- **`req_dati`** — da giudicare, 1 pagine: 19
  - gruppo: `minor*` · requisito: `banca dati`, `forma aggregata`
- **`req_censimento_risorse`** — da giudicare, 4 pagine: 3, 8, 35, 122
  - gruppo: `minor*`, `ausil*`, `fragil*`, `elettromedical*` · requisito: `case di riposo`, `rsa`, `r.s.a`, `albergo`
- **`req_informazione_sul_piano`** — da giudicare, 3 pagine: 4, 123
  - gruppo: `anzian*`, `fragil*`, `minor*` · requisito: `scuole`, `segnaletica`, `app`
- **`req_piano_comunicazione`** — da giudicare, 2 pagine: 20, 80
  - gruppo: `fragil*`, `ausil*`, `anzian*` · requisito: `allertamento`, `informazione alla popolazione`, `social`, `portavoce`
- **`req_formazione_esercitazioni`** — da giudicare, 4 pagine: 20, 35, 75, 84
  - gruppo: `anzian*`, `ausil*`, `inabil*`, `minor*` · requisito: `formazione`, `esercitazioni`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 3 pagine: 14, 118, 122
  - gruppo: `minor*`, `disabil*`, `elettromedical*`, `salvavita` · requisito: `presidio`, `presidio medico`, `area di accoglienza`, `triage`

### Crotone — 163 pagine

- **`req_coordinamento`** — da giudicare, 5 pagine: 36, 80, 92, 106, 143
  - gruppo: `vulnerabil*`, `minor*`, `specifiche esigenze`, `motori*` · requisito: `c.o.c`, `centro operativo comunale`, `assistenza sociale`, `coc`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 131
  - gruppo: `vulnerabil*`, `anzian*`, `minor*` · requisito: `prossimita`
- **`req_informazione_sul_piano`** — da giudicare, 1 pagine: 106
  - gruppo: `ausil*`, `disabil*`, `vulnerabil*` · requisito: `scuole`, `segnaletica`, `sito web`, `app`
- **`req_piano_comunicazione`** — da giudicare, 1 pagine: 107
  - gruppo: `vulnerabil*`, `anzian*`, `disabil*` · requisito: `allertamento`, `informazione alla popolazione`, `informazione preventiva`, `numero verde`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 17
  - gruppo: `minor*` · requisito: `formazione`, `esercitazioni`, `sensibilizzazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 2 pagine: 87, 107
  - gruppo: `disabil*`, `anzian*` · requisito: `aree di accoglienza`, `presidio`

### Cuneo — 154 pagine

- **`req_coordinamento`** — da giudicare, 3 pagine: 3, 11, 25
  - gruppo: `disabil*`, `condizioni di fragilita`, `fragilita sociale`, `minor*` · requisito: `c.o.c`, `assistenza sociale`, `centro operativo comunale`, `sanita e assistenza sociale`
- **`req_reti_supporto`** — ambiguo, 1 pagine: 13
  - gruppo: `vulnerabil*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 1 pagine: 25
  - gruppo: `vulnerabil*`, `condizioni di fragilita`, `disabil*`, `fragilita sociale` · requisito: `registro`, `banca dati`, `privacy`
- **`req_censimento_risorse`** — ambiguo, 1 pagine: 45
  - gruppo: `vulnerabil*` · requisito: `case di riposo`, `campeggi`, `rsa`
- **`req_informazione_sul_piano`** — da giudicare, 2 pagine: 6, 61
  - gruppo: `vulnerabil*`, `elettromedical*`, `anzian*` · requisito: `scuole`, `segnaletica`, `app`
- **`req_piano_comunicazione`** — da giudicare, 1 pagine: 3
  - gruppo: `condizioni di fragilita`, `disabil*`, `fragilita sociale`, `minor*` · requisito: `allertamento`, `informazione alla popolazione`, `social`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 6
  - gruppo: `vulnerabil*`, `anzian*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 3 pagine: 3, 11, 25
  - gruppo: `disabil*`, `condizioni di fragilita`, `fragilita sociale`, `minor*` · requisito: `presidio`, `infermieri`, `esigenze immediate`, `svei`

### Enna — 141 pagine

- **`req_coordinamento`** — da giudicare, 6 pagine: 9, 28, 29, 30, 34, 123
  - gruppo: `disabil*`, `ausil*`, `autosufficien*`, `non autosufficien*` · requisito: `c.o.c`, `centro operativo comunale`, `funzione di supporto`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 82, 83
  - gruppo: `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 2 pagine: 9, 123
  - gruppo: `autosufficien*`, `disabil*`, `non autosufficien*`, `ausil*` · requisito: `censimento della popolazione`, `elenco delle persone`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 15, 60
  - gruppo: `ciech*`, `ipovedent*`, `minor*` · requisito: `albergo`, `casa di riposo`, `campeggi`
- **`req_informazione_sul_piano`** — da giudicare, 6 pagine: 60, 82, 83, 84, 123, 140
  - gruppo: `minor*`, `ausil*` · requisito: `scuole`, `segnaletica`, `app`, `pubblicato sul sito`
- **`req_piano_comunicazione`** — da giudicare, 1 pagine: 123
  - gruppo: `vulnerabil*`, `ausil*` · requisito: `allertamento`, `social`, `sms`, `informazione alla popolazione`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 16, 84, 140
  - gruppo: `minor*`, `motori*`, `ausil*` · requisito: `formazione`, `io non rischio`, `esercitazione`, `sensibilizzazione`

### Fermo — 268 pagine

- **`req_coordinamento`** — da giudicare, 3 pagine: 25, 26, 138
  - gruppo: `elettromedical*`, `minor*`, `vulnerabil*` · requisito: `centro operativo comunale`, `coc`, `c.o.c`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 35
  - gruppo: `ausil*`, `disabil*`, `rete di supporto` · requisito: `prossimita`, `rete di supporto`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 34, 57
  - gruppo: `autosufficien*`, `invalid*`, `invalidi`, `non autosufficien*` · requisito: `casa famiglia`, `barriere architettoniche`
- **`req_informazione_sul_piano`** — da giudicare, 2 pagine: 4, 149
  - gruppo: `anzian*`, `inabil*`, `vulnerabil*`, `disabil*` · requisito: `scuole`, `sito web`, `segnaletica`, `pubblicato sul sito`
- **`req_piano_comunicazione`** — da giudicare, 3 pagine: 4, 9, 99
  - gruppo: `vulnerabil*`, `diversamente abil*`, `anzian*`, `ridotta mobilita` · requisito: `informazione alla popolazione`, `allertamento`, `sms`, `numero verde`
- **`req_valutazione_necessita`** — da giudicare, 1 pagine: 57
  - gruppo: `autosufficien*`, `invalid*`, `invalidi`, `non autosufficien*` · requisito: `presidio`, `presidio sanitario`, `assistenza domiciliare`

### Ferrara — 247 pagine

- **`req_coordinamento`** — da giudicare, 18 pagine: 114, 115, 117, 118, 122, 123, 124, 125, 130, 131, 134, 135, 136, 137
  - gruppo: `autosufficien*`, `non autosufficien*`, `ausil*`, `vulnerabil*` · requisito: `c.o.c`, `centro operativo comunale`, `assistenza sociale`, `coc`
- **`req_reti_supporto`** — ambiguo, 2 pagine: 14, 75
  - gruppo: `vulnerabil*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 3 pagine: 118, 122, 137
  - gruppo: `ausil*`, `autosufficien*`, `non autosufficien*` · requisito: `censimento della popolazione`, `banca dati`, `anonim*`
- **`req_informazione_sul_piano`** — da giudicare, 8 pagine: 122, 124, 130, 131, 135, 137, 140, 157
  - gruppo: `ausil*`, `autosufficien*`, `non autosufficien*`, `minor*` · requisito: `scuole`, `sito web`, `segnaletica`, `app`
- **`req_piano_comunicazione`** — da giudicare, 7 pagine: 78, 122, 123, 124, 125, 149, 152
  - gruppo: `ausil*`, `autosufficien*`, `non autosufficien*`, `vulnerabil*` · requisito: `allertamento`, `informazione alla popolazione`, `sms`, `numero verde`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 75, 149
  - gruppo: `vulnerabil*`, `fragil*`, `ausil*`, `anzian*` · requisito: `formazione`, `esercitazioni`, `sensibilizzazione`, `esercitazione`
- **`req_valutazione_necessita`** — da giudicare, 7 pagine: 36, 115, 118, 123, 137, 140, 149
  - gruppo: `ausil*`, `autosufficien*`, `non autosufficien*`, `vulnerabil*` · requisito: `presidio`, `aree di accoglienza`, `area di accoglienza`, `infermieri`

### Firenze — 262 pagine

- **`req_coordinamento`** — da giudicare, 14 pagine: 1, 2, 3, 4, 5, 129, 140
  - gruppo: `disabil*`, `minor*`, `elettromedical*`, `anzian*` · requisito: `coc`, `servizi sociali`, `centro operativo comunale`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 34
  - gruppo: `minor*`, `vulnerabil*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 1 pagine: 51
  - gruppo: `fragil*`, `minor*`, `vulnerabil*` · requisito: `banca dati`, `censimento della popolazione`, `forma aggregata`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 104
  - gruppo: `minor*` · requisito: `rsa`, `campeggi`, `villaggi turistici`, `residenza sanitaria`
- **`req_informazione_sul_piano`** — da giudicare, 4 pagine: 2, 30, 98, 100
  - gruppo: `minor*`, `fragil*`, `anzian*`, `vulnerabil*` · requisito: `scuole`, `app`, `conoscenza del piano`
- **`req_piano_comunicazione`** — da giudicare, 8 pagine: 1, 2, 3, 4, 5, 6
  - gruppo: `minor*`, `anzian*`, `disabil*`, `autosufficien*` · requisito: `informazione alla popolazione`, `sms`, `ufficio stampa`, `social`
- **`req_valutazione_necessita`** — da giudicare, 13 pagine: 1, 2, 3, 4, 5, 6, 104, 129
  - gruppo: `minor*`, `elettromedical*`, `disabil*`, `autosufficien*` · requisito: `presidio`, `aree di accoglienza`, `infermieri`, `esigenze immediate`

### Foggia — 1383 pagine

- **`req_coordinamento`** — da giudicare, 23 pagine: 482, 501, 1055, 1267, 1269, 1277, 1285, 1287, 1291, 1293, 1295, 1300, 1303, 1306
  - gruppo: `anzian*`, `minor*`, `disabil*`, `autosufficien*` · requisito: `coc`, `assistenza sociale`, `funzione di supporto`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 1359
  - gruppo: `vulnerabil*`, `cognitiv*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 8 pagine: 1265, 1267, 1269, 1273, 1285, 1291, 1295, 1370
  - gruppo: `anzian*`, `disabil*`, `ridotta autonomia`, `minor*` · requisito: `censimento della popolazione`, `privacy`, `registro`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 1271, 1303
  - gruppo: `anzian*`, `handicap*`, `portatori di handicap`, `disabil*` · requisito: `albergo`, `rsa`, `case di riposo`, `strutture alberghiere`
- **`req_informazione_sul_piano`** — da giudicare, 9 pagine: 42, 273, 1039, 1055, 1277, 1300, 1325, 1338, 1373
  - gruppo: `vulnerabil*`, `anzian*`, `ausil*`, `minor*` · requisito: `sito web`, `scuole`, `segnaletica`, `sito istituzionale`
- **`req_piano_comunicazione`** — da giudicare, 7 pagine: 317, 555, 1261, 1325, 1328, 1332, 1350
  - gruppo: `minor*`, `vulnerabil*`, `condizioni di fragilita`, `anzian*` · requisito: `allertamento`, `informazione alla popolazione`, `informazione preventiva`, `ufficio stampa`
- **`req_formazione_esercitazioni`** — da giudicare, 5 pagine: 11, 555, 1335, 1350, 1360
  - gruppo: `minor*`, `vulnerabil*`, `anzian*`, `handicap*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `sensibilizzazione`
- **`req_valutazione_necessita`** — da giudicare, 15 pagine: 501, 1055, 1269, 1287, 1289, 1295, 1306, 1324, 1328, 1335, 1338, 1350, 1359, 1371
  - gruppo: `autosufficien*`, `non autosufficien*`, `minor*`, `anzian*` · requisito: `aree di accoglienza`, `presidio`, `area di accoglienza`, `triage`

### Forli — 338 pagine

- **`req_coordinamento`** — da giudicare, 13 pagine: 4, 5, 6, 10, 11, 12, 24, 53, 54, 55
  - gruppo: `vulnerabil*`, `disabil*`, `anzian*`, `ausil*` · requisito: `coc`, `centro operativo comunale`, `servizi sociali`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 4 pagine: 1, 5, 37, 38
  - gruppo: `vulnerabil*`, `minor*`, `autosufficien*`, `non autosufficien*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 1 pagine: 12
  - gruppo: `allettat*` · requisito: `censimento della popolazione`, `registro`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 8
  - gruppo: `disabil*`, `minor*`, `vulnerabil*` · requisito: `r.s.a`, `strutture alberghiere`, `casa famiglia`, `rsa`
- **`req_informazione_sul_piano`** — da giudicare, 6 pagine: 9, 10, 12, 43, 44, 51
  - gruppo: `vulnerabil*`, `minor*`, `ausil*`, `anzian*` · requisito: `scuole`, `segnaletica`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 11 pagine: 4, 5, 6, 10, 14, 23, 24, 28, 52
  - gruppo: `vulnerabil*`, `disabil*`, `autosufficien*`, `fragil*` · requisito: `allertamento`, `informazione alla popolazione`, `sms`, `informazione preventiva`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 1, 12, 18
  - gruppo: `vulnerabil*`, `minor*`, `allettat*`, `autosufficien*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `esercitazione`
- **`req_valutazione_necessita`** — da giudicare, 4 pagine: 6, 23, 24, 55
  - gruppo: `vulnerabil*`, `ausil*`, `anzian*`, `minor*` · requisito: `presidio`, `aree di accoglienza`, `assistenza domiciliare`, `servizi domiciliari`

### Frosinone — 185 pagine

- **`req_coordinamento`** — da giudicare, 2 pagine: 5, 11
  - gruppo: `minor*` · requisito: `coc`, `funzione di supporto`, `centro operativo comunale`, `servizi sociali`
- **`req_dati`** — ambiguo, 3 pagine: 15, 23, 27
  - gruppo: `vulnerabil*` · requisito: `censimento della popolazione`, `schedatura`, `banca dati`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 17
  - gruppo: `vulnerabil*`, `minor*` · requisito: `formazione`, `esercitazioni`, `corsi di formazione`, `corso di formazione`
- **`req_valutazione_necessita`** — da giudicare, 4 pagine: 5, 6, 10, 48
  - gruppo: `minor*`, `cognitiv*` · requisito: `area di accoglienza`, `presidio`, `aree di accoglienza`

### Genova — 639 pagine

- **`req_coordinamento`** — da giudicare, 14 pagine: 3, 5, 11, 14, 18, 27, 40, 48, 49, 81, 83, 87, 95, 98
  - gruppo: `vulnerabil*`, `specifiche necessita`, `minor*`, `disabil*` · requisito: `coc`, `funzione di supporto`, `centro operativo comunale`, `servizi sociali`
- **`req_reti_supporto`** — da giudicare, 6 pagine: 3, 15, 21, 34, 42, 79
  - gruppo: `motori*`, `minor*`, `fragil*` · requisito: `prossimita`, `vicinato`
- **`req_dati`** — ambiguo, 1 pagine: 20
  - gruppo: `vulnerabil*` · requisito: `censimento della popolazione`, `registro`, `dati personali`, `schedatura`
- **`req_informazione_sul_piano`** — da giudicare, 8 pagine: 5, 11, 15, 16, 18, 34, 83
  - gruppo: `minor*`, `vulnerabil*`, `ausil*`, `fragil*` · requisito: `scuole`, `sito istituzionale`, `sito web`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 16 pagine: 4, 6, 9, 10, 11, 13, 42, 49, 58, 87, 91, 98, 106, 123
  - gruppo: `minor*`, `vulnerabil*`, `specifiche necessita`, `ausil*` · requisito: `allertamento`, `sms`, `social`, `comunicazione in emergenza`
- **`req_formazione_esercitazioni`** — da giudicare, 9 pagine: 4, 11, 13, 15, 16, 18, 34, 60, 108
  - gruppo: `vulnerabil*`, `minor*`, `condizioni di fragilita`, `disabil*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `esercitazione`
- **`req_valutazione_necessita`** — da giudicare, 14 pagine: 4, 21, 27, 30, 40, 48, 58, 81, 87, 104, 106, 110, 123
  - gruppo: `vulnerabil*`, `specifiche necessita`, `minor*`, `ausil*` · requisito: `presidio`, `aree di accoglienza`, `esigenze immediate`, `infermieri`

### Gorizia — 47 pagine

- **`req_censimento_risorse`** — da giudicare, 2 pagine: 16, 49
  - gruppo: `sord*`, `sordomut*` · requisito: `albergo`
- **`req_informazione_sul_piano`** — da giudicare, 2 pagine: 16, 49
  - gruppo: `sord*`, `sordomut*` · requisito: `scuole`, `app`

### Grosseto — 260 pagine

- **`req_coordinamento`** — da giudicare, 15 pagine: 3, 9, 10, 11, 17, 29, 30, 61, 62, 63, 67, 83, 84
  - gruppo: `disabil*`, `autosufficien*`, `non autosufficien*`, `handicap*` · requisito: `coc`, `servizi sociali`, `assistenza sociale`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 6 pagine: 5, 7, 19, 27, 31, 64
  - gruppo: `handicap*`, `minor*`, `vulnerabil*`, `autosufficien*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 5 pagine: 5, 30, 63, 71, 84
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `handicap*` · requisito: `elenco delle persone`, `privacy`, `banca dati`, `dati sensibili`
- **`req_censimento_risorse`** — da giudicare, 5 pagine: 26, 31, 33, 46, 71
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `vulnerabil*` · requisito: `campeggi`, `albergo`, `rsa`, `residenza sanitaria`
- **`req_informazione_sul_piano`** — da giudicare, 2 pagine: 71, 72
  - gruppo: `handicap*`, `autosufficien*`, `ciech*`, `disabil*` · requisito: `scuole`, `sito web`, `app`, `pubblicato sul sito`
- **`req_piano_comunicazione`** — da giudicare, 10 pagine: 5, 26, 41, 64, 65, 69, 71, 73, 74, 75
  - gruppo: `handicap*`, `autosufficien*`, `non autosufficien*`, `disabil*` · requisito: `allertamento`, `sms`, `social`, `informazione alla popolazione`
- **`req_formazione_esercitazioni`** — da giudicare, 7 pagine: 8, 9, 11, 27, 64, 69, 71
  - gruppo: `handicap*`, `autosufficien*`, `minor*`, `non autosufficien*` · requisito: `formazione`, `esercitazioni`, `percorso formativo`, `corsi di formazione`
- **`req_valutazione_necessita`** — da giudicare, 4 pagine: 20, 34, 64, 65
  - gruppo: `vulnerabil*`, `minor*`, `autosufficien*`, `handicap*` · requisito: `presidio`, `valutazione delle necessita`, `aree di accoglienza`

### Imperia — 254 pagine

- **`req_coordinamento`** — da giudicare, 21 pagine: 2, 6, 8, 10, 13, 14, 15, 16, 19, 20, 23, 26, 27, 28
  - gruppo: `autosufficien*`, `non autosufficien*`, `ausil*`, `vulnerabil*` · requisito: `coc`, `coordinamento locale`, `assistenza sociale`, `c.o.c`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 14
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 6 pagine: 6, 16, 19, 45, 47, 103
  - gruppo: `autosufficien*`, `anzian*`, `disabil*`, `non autosufficien*` · requisito: `censimento della popolazione`, `registro`, `elenco delle persone`, `banca dati`
- **`req_informazione_sul_piano`** — da giudicare, 10 pagine: 2, 8, 16, 20, 42, 75, 79, 97, 102, 105
  - gruppo: `disabil*`, `minor*`, `autosufficien*`, `non autosufficien*` · requisito: `scuole`, `segnaletica`, `app`, `diffusione del piano`
- **`req_piano_comunicazione`** — da giudicare, 15 pagine: 2, 3, 8, 16, 19, 26, 27, 28, 34, 56, 66, 67, 75, 77
  - gruppo: `minor*`, `autosufficien*`, `non autosufficien*`, `vulnerabil*` · requisito: `allertamento`, `social`, `informazione alla popolazione`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 6 pagine: 8, 66, 75, 79, 82, 105
  - gruppo: `disabil*`, `motori*`, `handicap*`, `invalid*` · requisito: `esercitazioni`, `formazione`, `sensibilizzazione`, `esercitazione`
- **`req_valutazione_necessita`** — da giudicare, 11 pagine: 8, 24, 27, 28, 44, 45, 47, 75, 103
  - gruppo: `disabil*`, `ausil*`, `anzian*`, `vulnerabil*` · requisito: `aree di accoglienza`, `presidio`, `triage`

### Isernia — 192 pagine

- **`req_coordinamento`** — da giudicare, 1 pagine: 2
  - gruppo: `vulnerabil*`, `anzian*`, `disabil*`, `ridotta autonomia` · requisito: `coc`, `centro operativo comunale`, `c.o.c`, `funzione di supporto`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 6, 11
  - gruppo: `sord*`, `minor*` · requisito: `prossimita`
- **`req_informazione_sul_piano`** — ambiguo, 1 pagine: 49
  - gruppo: `vulnerabil*` · requisito: `scuole`, `conoscenza del piano`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 7, 25, 34
  - gruppo: `vulnerabil*`, `sord*`, `ausil*`, `anzian*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `corsi di formazione`
- **`req_valutazione_necessita`** — da giudicare, 1 pagine: 2
  - gruppo: `vulnerabil*`, `anzian*`, `disabil*`, `ridotta autonomia` · requisito: `presidio`, `presidio medico`, `triage`, `aree di accoglienza`

### L'Aquila — 171 pagine

- **`req_coordinamento`** — da giudicare, 13 pagine: 91, 93, 97, 98, 109, 114, 128, 136, 138, 145, 149, 155, 158
  - gruppo: `fragil*`, `vulnerabil*`, `salvavita`, `ausil*` · requisito: `c.o.c`, `coc`, `centro operativo comunale`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 54
  - gruppo: `motori*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 5 pagine: 91, 97, 136, 138, 155
  - gruppo: `fragil*`, `disabil*`, `dializzat*`, `elettromedical*` · requisito: `censimento della popolazione`, `banca dati`, `privacy`
- **`req_informazione_sul_piano`** — da giudicare, 4 pagine: 8, 91, 97, 158
  - gruppo: `fragil*`, `elettromedical*`, `salvavita`, `anzian*` · requisito: `scuole`, `segnaletica`, `app`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 4 pagine: 54, 91, 97, 138
  - gruppo: `disabil*`, `fragil*`, `vulnerabil*`, `dializzat*` · requisito: `allertamento`, `informazione alla popolazione`, `social`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 91, 97
  - gruppo: `dializzat*`, `disabil*`, `elettromedical*`, `salvavita` · requisito: `esercitazioni`, `formazione`
- **`req_valutazione_necessita`** — da giudicare, 4 pagine: 97, 109, 128, 149
  - gruppo: `fragil*`, `salvavita`, `dializzat*`, `disabil*` · requisito: `presidio`, `aree di accoglienza`, `triage`

### La-Spezia — 1894 pagine

- **`req_coordinamento`** — da giudicare, 63 pagine: 4, 20, 44, 46, 62, 70, 148, 198, 216, 218, 219, 221, 226, 252
  - gruppo: `disabil*`, `anzian*`, `minor*`, `fragil*` · requisito: `coc`, `centro operativo comunale`, `assistenza sociale`, `servizi sociali`
- **`req_reti_supporto`** — da giudicare, 9 pagine: 45, 126, 316, 573, 576, 591, 593, 605, 606
  - gruppo: `cognitiv*`, `anzian*`, `fragil*`, `caregiver*` · requisito: `prossimita`, `caregiver`, `reti di supporto`, `rete di prossimita`
- **`req_dati`** — da giudicare, 8 pagine: 44, 46, 334, 347, 358, 388, 471, 480
  - gruppo: `disabil*`, `anzian*`, `cognitiv*`, `motori*` · requisito: `censimento della popolazione`, `privacy`, `banca dati`, `registro`
- **`req_censimento_risorse`** — da giudicare, 37 pagine: 4, 5, 8, 11, 30, 35, 45, 46, 47, 48, 51, 52, 70, 83
  - gruppo: `anzian*`, `disabil*`, `cognitiv*`, `motori*` · requisito: `albergo`, `casa di riposo`, `rsa`, `residenza sanitaria`
- **`req_informazione_sul_piano`** — da giudicare, 30 pagine: 2, 43, 46, 105, 170, 218, 221, 248, 296, 355, 373, 374, 379, 429
  - gruppo: `ausil*`, `anzian*`, `disabil*`, `minor*` · requisito: `scuole`, `segnaletica`, `sito web`, `app`
- **`req_piano_comunicazione`** — da giudicare, 39 pagine: 8, 20, 45, 46, 47, 216, 219, 221, 226, 236, 258, 290, 312, 316
  - gruppo: `anzian*`, `vulnerabil*`, `disabil*`, `minor*` · requisito: `allertamento`, `piano di comunicazione`, `social`, `informazione alla popolazione`
- **`req_formazione_esercitazioni`** — da giudicare, 24 pagine: 2, 20, 45, 47, 48, 62, 309, 341, 354, 355, 373, 500, 572, 574
  - gruppo: `minor*`, `anzian*`, `disabil*`, `vulnerabil*` · requisito: `formazione`, `esercitazioni`, `sensibilizzazione`, `esercitazione`
- **`req_valutazione_necessita`** — da giudicare, 43 pagine: 4, 47, 51, 101, 148, 198, 218, 226, 290, 293, 333, 334, 340, 358
  - gruppo: `minor*`, `anzian*`, `disabil*`, `fragil*` · requisito: `presidio`, `aree di accoglienza`, `triage`, `presidio medico`

### Latina — 305 pagine

- **`req_coordinamento`** — da giudicare, 16 pagine: 8, 10, 13, 18, 20, 23, 28, 30, 42, 44, 47, 53, 56, 60
  - gruppo: `autosufficien*`, `non autosufficien*`, `anzian*`, `disabil*` · requisito: `funzione di supporto`, `c.o.c`, `coc`, `assistenza sociale`
- **`req_dati`** — da giudicare, 12 pagine: 8, 10, 18, 20, 28, 30, 40, 42, 44, 52, 60, 62
  - gruppo: `anzian*`, `disabil*`, `ridotta autonomia`, `autosufficien*` · requisito: `censimento della popolazione`
- **`req_informazione_sul_piano`** — da giudicare, 2 pagine: 53, 56
  - gruppo: `vulnerabil*`, `ausil*`, `anzian*` · requisito: `segnaletica`, `scuole`, `app`
- **`req_piano_comunicazione`** — da giudicare, 6 pagine: 6, 12, 13, 23, 65
  - gruppo: `autosufficien*`, `non autosufficien*`, `vulnerabil*`, `minor*` · requisito: `allertamento`, `numero verde`, `sms`, `comunicazione in emergenza`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 12, 51
  - gruppo: `ausil*`, `esigenze specifiche`, `vulnerabil*` · requisito: `formazione`, `esercitazioni`
- **`req_valutazione_necessita`** — da giudicare, 4 pagine: 13, 23, 47, 65
  - gruppo: `autosufficien*`, `non autosufficien*` · requisito: `aree di accoglienza`, `area di accoglienza`, `presidio`, `infermieri`

### Lecce — 1415 pagine

- **`req_coordinamento`** — da giudicare, 36 pagine: 11, 13, 154, 448, 465, 533, 540, 546, 557, 569, 576, 580, 582, 593
  - gruppo: `disabil*`, `vulnerabil*`, `autosufficien*`, `non autosufficien*` · requisito: `coc`, `centro operativo comunale`, `assistenza sociale`, `sanita e assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 6 pagine: 155, 508, 509, 557, 569, 620
  - gruppo: `vulnerabil*`, `minor*`, `disabil*`, `anzian*` · requisito: `prossimita`, `vicinato`
- **`req_dati`** — da giudicare, 7 pagine: 13, 154, 185, 582, 666, 681, 847
  - gruppo: `autosufficien*`, `non autosufficien*`, `vulnerabil*`, `anzian*` · requisito: `censimento della popolazione`, `privacy`, `banca dati`, `elenco delle persone`
- **`req_censimento_risorse`** — da giudicare, 22 pagine: 64, 74, 105, 107, 259, 261, 263, 265, 267, 269, 271, 273, 275, 277
  - gruppo: `disabil*`, `anzian*`, `diversamente abil*`, `dializzat*` · requisito: `campeggi`, `case di riposo`, `automezzi attrezzati`, `barriere architettoniche`
- **`req_informazione_sul_piano`** — da giudicare, 26 pagine: 14, 74, 139, 150, 152, 155, 259, 261, 263, 265, 267, 269, 271, 273
  - gruppo: `anzian*`, `disabil*`, `minor*`, `vulnerabil*` · requisito: `scuole`, `app`, `segnaletica`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 8 pagine: 34, 150, 161, 185, 500, 521, 605, 613
  - gruppo: `vulnerabil*`, `minor*`, `disabil*`, `anzian*` · requisito: `allertamento`, `informazione alla popolazione`, `social`, `ufficio stampa`
- **`req_formazione_esercitazioni`** — da giudicare, 4 pagine: 10, 34, 144, 582
  - gruppo: `vulnerabil*`, `disabil*`, `condizioni di fragilita`, `fragilita sociale` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 26 pagine: 91, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 121
  - gruppo: `disabil*`, `vulnerabil*`, `dializzat*`, `ausil*` · requisito: `presidio`, `presidio sanitario`, `aree di accoglienza`, `triage`

### Lecco — 11 pagine

⚠️ **Nessun requisito ha una coesistenza**: zero su tutti e otto, senza bisogno di un lettore.

### Livorno — 395 pagine

- **`req_coordinamento`** — da giudicare, 14 pagine: 7, 9, 12, 25, 56, 214, 216, 218, 219, 220, 221, 230, 293
  - gruppo: `minor*`, `ausil*`, `fragilita sociale`, `disabil*` · requisito: `c.o.c`, `centro operativo comunale`, `funzione di supporto`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 4 pagine: 91, 126, 128, 287
  - gruppo: `anzian*`, `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 2 pagine: 12, 222
  - gruppo: `anzian*`, `ausil*`, `disabil*` · requisito: `anonim*`, `banca dati`, `censimento della popolazione`, `registro`
- **`req_censimento_risorse`** — da giudicare, 8 pagine: 4, 5, 7, 25, 84, 143, 308, 309
  - gruppo: `disabil*`, `anzian*`, `minor*`, `vulnerabil*` · requisito: `rsa`, `campeggi`, `r.s.a`, `residenza sanitaria`
- **`req_informazione_sul_piano`** — da giudicare, 13 pagine: 7, 12, 14, 77, 81, 143, 208, 218, 219, 220, 221, 230, 295
  - gruppo: `anzian*`, `ausil*`, `minor*`, `vulnerabil*` · requisito: `app`, `scuole`, `sito web`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 14 pagine: 4, 9, 12, 27, 51, 57, 216, 218, 219, 220, 221, 230, 293, 315
  - gruppo: `minor*`, `ausil*`, `vulnerabil*`, `fragilita sociale` · requisito: `allertamento`, `informazione alla popolazione`, `social`, `sms`
- **`req_formazione_esercitazioni`** — ambiguo, 1 pagine: 172
  - gruppo: `vulnerabil*` · requisito: `formazione`, `io non rischio`, `esercitazioni`, `sensibilizzazione`
- **`req_valutazione_necessita`** — da giudicare, 26 pagine: 7, 22, 72, 75, 77, 80, 81, 82, 83, 85, 86, 102, 104, 128
  - gruppo: `anzian*`, `minor*`, `ausil*`, `disabil*` · requisito: `aree di accoglienza`, `presidio`, `infermieri`, `triage`

### Lodi — 240 pagine

- **`req_coordinamento`** — da giudicare, 5 pagine: 29, 35, 48, 51, 52
  - gruppo: `vulnerabil*`, `minor*`, `ausil*`, `ridotta autonomia` · requisito: `coc`, `c.o.c`, `centro operativo comunale`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 4 pagine: 36, 38, 46, 47
  - gruppo: `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 1 pagine: 35
  - gruppo: `anzian*`, `specifiche esigenze` · requisito: `banca dati`, `forma aggregata`, `dati personali`, `elenco delle persone`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 29, 35
  - gruppo: `minor*`, `vulnerabil*`, `anzian*`, `specifiche esigenze` · requisito: `case di riposo`, `villaggi turistici`
- **`req_informazione_sul_piano`** — da giudicare, 5 pagine: 16, 27, 29, 31, 35
  - gruppo: `anzian*`, `disabil*`, `minor*`, `vulnerabil*` · requisito: `scuole`, `app`, `segnaletica`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 4 pagine: 3, 15, 35, 51
  - gruppo: `vulnerabil*`, `anzian*`, `ausil*`, `minor*` · requisito: `allertamento`, `sms`, `informazione alla popolazione`, `informazione preventiva`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 27
  - gruppo: `vulnerabil*`, `anzian*`, `disabil*` · requisito: `formazione`, `percorso formativo`, `addestramento`, `corsi di formazione`
- **`req_valutazione_necessita`** — da giudicare, 2 pagine: 31, 35
  - gruppo: `anzian*`, `disabil*`, `specifiche esigenze` · requisito: `area di accoglienza`, `presidio`, `aree di accoglienza`, `triage`

### Lucca — 184 pagine

- **`req_coordinamento`** — da giudicare, 3 pagine: 5, 9, 19
  - gruppo: `vulnerabil*`, `fragil*`, `anzian*`, `disabil*` · requisito: `coc`, `centro operativo comunale`, `c.o.c`, `funzione di supporto`
- **`req_reti_supporto`** — ambiguo, 1 pagine: 23
  - gruppo: `vulnerabil*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 2 pagine: 9, 13
  - gruppo: `disabil*`, `fragil*`, `anzian*`, `specifiche necessita` · requisito: `censimento della popolazione`, `registro`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 23
  - gruppo: `anzian*` · requisito: `casa famiglia`, `rsa`
- **`req_informazione_sul_piano`** — da giudicare, 4 pagine: 9, 23, 24, 25
  - gruppo: `anzian*`, `disabil*`, `psichic*`, `autosufficien*` · requisito: `scuole`, `app`, `sito istituzionale`
- **`req_piano_comunicazione`** — da giudicare, 2 pagine: 3, 19
  - gruppo: `vulnerabil*`, `fragil*`, `minor*` · requisito: `allertamento`, `informazione alla popolazione`, `ufficio stampa`, `social`
- **`req_valutazione_necessita`** — da giudicare, 2 pagine: 9, 19
  - gruppo: `fragil*`, `vulnerabil*`, `anzian*`, `disabil*` · requisito: `presidio`, `aree di accoglienza`, `svei`, `presidio sanitario`

### Macerata — 453 pagine

- **`req_coordinamento`** — da giudicare, 12 pagine: 25, 31, 38, 57, 139, 161, 165, 170, 178, 186, 190, 195
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `anzian*` · requisito: `coc`, `assistenza sociale`, `centro operativo comunale`, `funzione di supporto`
- **`req_reti_supporto`** — da giudicare, 3 pagine: 118, 152, 153
  - gruppo: `minor*`, `anzian*`, `autosufficien*`, `non autosufficien*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 5 pagine: 25, 38, 161, 165, 186
  - gruppo: `anzian*`, `disabil*`, `autosufficien*`, `non autosufficien*` · requisito: `censimento della popolazione`, `registro`, `forma aggregata`, `banca dati`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 128
  - gruppo: `vulnerabil*`, `ossigenoterapia` · requisito: `alloggio provvisorio`, `case di riposo`, `campeggi`, `casa di riposo`
- **`req_informazione_sul_piano`** — da giudicare, 7 pagine: 5, 38, 58, 128, 152, 153, 154
  - gruppo: `anzian*`, `autosufficien*`, `disabil*`, `non autosufficien*` · requisito: `scuole`, `segnaletica`, `sito istituzionale`, `app`
- **`req_piano_comunicazione`** — da giudicare, 3 pagine: 38, 97, 139
  - gruppo: `minor*`, `vulnerabil*`, `anzian*`, `autosufficien*` · requisito: `allertamento`, `informazione alla popolazione`, `social`, `informazione preventiva`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 38, 50, 120
  - gruppo: `minor*`, `vulnerabil*`, `anzian*`, `autosufficien*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `esercitazione`
- **`req_valutazione_necessita`** — ambiguo, 1 pagine: 87
  - gruppo: `vulnerabil*` · requisito: `presidio`, `aree di accoglienza`, `infermieri`

### Mantova — 211 pagine

- **`req_coordinamento`** — da giudicare, 4 pagine: 100, 105, 108, 165
  - gruppo: `vulnerabil*`, `minor*`, `anzian*` · requisito: `coc`, `assistenza sociale`, `centro operativo comunale`, `sanita e assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 3 pagine: 100, 188, 189
  - gruppo: `minor*` · requisito: `prossimita`, `reti di prossimita`
- **`req_dati`** — da giudicare, 2 pagine: 129, 177
  - gruppo: `minor*`, `deambul*` · requisito: `forma aggregata`, `banca dati`, `non deambulant*`, `censimento della popolazione`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 66, 173
  - gruppo: `vulnerabil*`, `sord*`, `elettromedical*`, `salvavita` · requisito: `case di riposo`, `albergo`, `r.s.a`
- **`req_informazione_sul_piano`** — da giudicare, 1 pagine: 61
  - gruppo: `vulnerabil*`, `anzian*` · requisito: `scuole`, `segnaletica`, `app`
- **`req_piano_comunicazione`** — da giudicare, 4 pagine: 108, 165, 211, 212
  - gruppo: `vulnerabil*`, `sord*`, `minor*`, `anzian*` · requisito: `allertamento`, `informazione alla popolazione`, `sportello`, `numero verde`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 14, 169, 174
  - gruppo: `vulnerabil*`, `ausil*`, `disabil*`, `anzian*` · requisito: `formazione`, `percorso formativo`, `sensibilizzazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 3 pagine: 108, 169, 177
  - gruppo: `minor*`, `vulnerabil*`, `disabil*`, `deambul*` · requisito: `presidio`, `triage`, `assistenza domiciliare`

### Massa — 721 pagine

- **`req_coordinamento`** — da giudicare, 24 pagine: 5, 7, 8, 9, 10, 11, 12, 14, 15, 17, 90, 91, 92, 97
  - gruppo: `disabil*`, `vulnerabil*`, `minor*`, `autosufficien*` · requisito: `c.o.c`, `centro operativo comunale`, `assistenza sociale`, `sanita e assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 3 pagine: 15, 75, 248
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*`, `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 2 pagine: 245, 247
  - gruppo: `vulnerabil*`, `anzian*`, `autosufficien*`, `disabil*` · requisito: `banca dati`, `censimento della popolazione`, `registro`, `garante`
- **`req_censimento_risorse`** — da giudicare, 3 pagine: 90, 91, 92
  - gruppo: `disabil*`, `vulnerabil*` · requisito: `campeggi`, `albergo`, `casa di riposo`, `rsa`
- **`req_informazione_sul_piano`** — da giudicare, 10 pagine: 2, 3, 8, 13, 246
  - gruppo: `vulnerabil*`, `minor*`, `anzian*`, `ausil*` · requisito: `scuole`, `app`, `sito web`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 26 pagine: 1, 3, 5, 7, 8, 9, 11, 12, 14, 15, 17, 75, 81, 95
  - gruppo: `vulnerabil*`, `disabil*`, `minor*`, `anzian*` · requisito: `allertamento`, `informazione alla popolazione`, `social`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 5 pagine: 2, 35, 264, 266
  - gruppo: `vulnerabil*`, `minor*`, `ausil*`, `esigenze specifiche` · requisito: `formazione`, `esercitazioni`, `io non rischio`, `percorso formativo`
- **`req_valutazione_necessita`** — da giudicare, 16 pagine: 5, 11, 12, 14, 15, 17, 90, 91, 92, 99, 107, 247, 248
  - gruppo: `vulnerabil*`, `disabil*`, `minor*`, `specifiche necessita` · requisito: `presidio`, `aree di accoglienza`, `presidio sanitario`, `esigenze immediate`

### Matera — 918 pagine

- **`req_coordinamento`** — da giudicare, 8 pagine: 1, 3, 6, 7, 14, 101, 125, 126
  - gruppo: `vulnerabil*`, `handicap*`, `portatori di handicap`, `ausil*` · requisito: `c.o.c`, `coc`, `assistenza sociale`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 89, 97
  - gruppo: `vulnerabil*`, `sord*`, `minor*` · requisito: `prossimita`, `vicinato`
- **`req_dati`** — da giudicare, 1 pagine: 122
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*` · requisito: `registro`, `censimento della popolazione`, `banca dati`, `garante`
- **`req_censimento_risorse`** — da giudicare, 3 pagine: 1, 71, 74
  - gruppo: `disabil*`, `vulnerabil*`, `handicap*`, `portatori di handicap` · requisito: `struttura alberghiera`, `barriere architettoniche`, `strutture alberghiere`, `case di riposo`
- **`req_informazione_sul_piano`** — da giudicare, 6 pagine: 6, 11, 13, 65, 97, 125
  - gruppo: `vulnerabil*`, `minor*`, `ausil*`, `dializzat*` · requisito: `scuole`, `segnaletica`, `app`
- **`req_piano_comunicazione`** — da giudicare, 3 pagine: 3, 101, 126
  - gruppo: `vulnerabil*`, `ausil*`, `minor*` · requisito: `allertamento`, `informazione alla popolazione`, `social`, `comunicazione in emergenza`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 8
  - gruppo: `vulnerabil*`, `ausil*` · requisito: `formazione`, `corsi di formazione`, `sensibilizzazione`, `esercitazioni`
- **`req_valutazione_necessita`** — da giudicare, 7 pagine: 1, 3, 7, 65, 74, 101, 122
  - gruppo: `vulnerabil*`, `handicap*`, `portatori di handicap`, `minor*` · requisito: `presidio`, `aree di accoglienza`, `area di accoglienza`

### Messina — 594 pagine

- **`req_coordinamento`** — da giudicare, 16 pagine: 4, 5, 7, 9, 10, 11, 13, 17, 18, 25, 32, 33, 36, 54
  - gruppo: `anzian*`, `ausil*`, `disabil*`, `vulnerabil*` · requisito: `c.o.c`, `coc`, `centro operativo comunale`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 4 pagine: 15, 16, 35
  - gruppo: `minor*`, `ausil*`, `motori*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 6 pagine: 7, 16, 18, 36, 55, 62
  - gruppo: `anzian*`, `handicap*`, `portatori di handicap`, `disabil*` · requisito: `censimento della popolazione`, `banca dati`, `registro`, `dati personali`
- **`req_censimento_risorse`** — da giudicare, 3 pagine: 3, 6, 9
  - gruppo: `anzian*`, `disabil*`, `ausil*`, `invalid*` · requisito: `case di riposo`, `campeggi`, `strutture alberghiere`, `barriere architettoniche`
- **`req_informazione_sul_piano`** — da giudicare, 12 pagine: 10, 11, 15, 16, 17, 19, 25, 29, 37, 38, 59
  - gruppo: `minor*`, `ausil*`, `anzian*`, `disabil*` · requisito: `scuole`, `segnaletica`, `app`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 15 pagine: 4, 6, 10, 15, 16, 17, 18, 19, 25, 36, 54, 59, 62
  - gruppo: `fragil*`, `vulnerabil*`, `minor*`, `autosufficien*` · requisito: `allertamento`, `informazione alla popolazione`, `sms`, `social`
- **`req_formazione_esercitazioni`** — da giudicare, 12 pagine: 1, 4, 5, 7, 8, 11, 29, 36, 39, 91
  - gruppo: `disabil*`, `vulnerabil*`, `anzian*`, `minor*` · requisito: `esercitazioni`, `esercitazione`, `formazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 10 pagine: 7, 9, 10, 18, 24, 35, 54, 62, 63
  - gruppo: `ausil*`, `vulnerabil*`, `minor*`, `autosufficien*` · requisito: `presidio`, `aree di accoglienza`, `triage`, `valutazione delle esigenze`

### Modena — 116 pagine

- **`req_coordinamento`** — da giudicare, 1 pagine: 95
  - gruppo: `fragil*`, `vulnerabil*`, `disabil*` · requisito: `centro operativo comunale`, `coc`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 5 pagine: 20, 21, 24, 25, 57
  - gruppo: `minor*` · requisito: `prossimita`
- **`req_informazione_sul_piano`** — da giudicare, 2 pagine: 24, 25
  - gruppo: `fragil*`, `minor*`, `vulnerabil*` · requisito: `scuole`, `segnaletica`, `sito web`, `app`
- **`req_piano_comunicazione`** — da giudicare, 2 pagine: 36, 95
  - gruppo: `vulnerabil*`, `minor*`, `fragil*`, `disabil*` · requisito: `informazione alla popolazione`, `allertamento`, `sms`, `social`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 10
  - gruppo: `minor*`, `vulnerabil*` · requisito: `formazione`, `esercitazioni`
- **`req_valutazione_necessita`** — ambiguo, 1 pagine: 84
  - gruppo: `fragil*` · requisito: `presidio`, `aree di accoglienza`

### Napoli — 473 pagine

- **`req_coordinamento`** — da giudicare, 1 pagine: 199
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*` · requisito: `funzione di supporto`, `centro operativo comunale`, `coc`, `assistenza sociale`
- **`req_dati`** — da giudicare, 1 pagine: 51
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*` · requisito: `censimento della popolazione`, `registro`, `banca dati`, `elenco delle persone`
- **`req_informazione_sul_piano`** — da giudicare, 1 pagine: 51
  - gruppo: `autosufficien*`, `non autosufficien*` · requisito: `sito web`, `scuole`, `app`, `sito istituzionale`
- **`req_piano_comunicazione`** — da giudicare, 6 pagine: 6, 12, 48, 51, 54, 199
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*`, `ausil*` · requisito: `allertamento`, `informazione alla popolazione`, `sms`, `informazione preventiva`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 21
  - gruppo: `minor*` · requisito: `formazione`, `esercitazione`, `esercitazioni`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 4 pagine: 21, 48, 54, 199
  - gruppo: `vulnerabil*`, `ausil*`, `minor*`, `autosufficien*` · requisito: `presidio`, `aree di accoglienza`, `assistenti sociali`, `presidio sanitario`

### Novara — 153 pagine

- **`req_coordinamento`** — da giudicare, 1 pagine: 9
  - gruppo: `ausil*` · requisito: `c.o.c`, `coc`, `centro operativo comunale`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 26
  - gruppo: `ausil*`, `minor*` · requisito: `prossimita`
- **`req_piano_comunicazione`** — da giudicare, 1 pagine: 9
  - gruppo: `vulnerabil*`, `ausil*` · requisito: `informazione alla popolazione`, `allertamento`, `social`, `sportello`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 18, 20, 22
  - gruppo: `minor*` · requisito: `formazione`, `esercitazioni`, `corsi di formazione`, `sensibilizzazione`

### Nuoro — 260 pagine

- **`req_coordinamento`** — da giudicare, 79 pagine: 8, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24
  - gruppo: `minor*`, `autosufficien*`, `non autosufficien*`, `vulnerabil*` · requisito: `c.o.c`, `coc`, `assistenza sociale`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 56 pagine: 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25
  - gruppo: `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 78 pagine: 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25
  - gruppo: `minor*`, `autosufficien*`, `non autosufficien*` · requisito: `censimento della popolazione`
- **`req_informazione_sul_piano`** — da giudicare, 80 pagine: 8, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24
  - gruppo: `minor*`, `autosufficien*`, `non autosufficien*`, `anzian*` · requisito: `segnaletica`, `sito istituzionale`, `scuole`, `pubblicato sul sito`
- **`req_piano_comunicazione`** — da giudicare, 81 pagine: 3, 5, 8, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22
  - gruppo: `minor*`, `autosufficien*`, `non autosufficien*`, `vulnerabil*` · requisito: `informazione alla popolazione`, `sms`, `social`, `allertamento`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 8, 20
  - gruppo: `minor*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `esercitazione`
- **`req_valutazione_necessita`** — da giudicare, 80 pagine: 8, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24
  - gruppo: `minor*`, `autosufficien*`, `non autosufficien*`, `vulnerabil*` · requisito: `presidio`, `aree di accoglienza`

### Oristano — 122 pagine

- **`req_coordinamento`** — da giudicare, 12 pagine: 14, 15, 16, 17, 23, 30, 37, 41, 42, 47, 49, 54
  - gruppo: `disabil*`, `motori*`, `vulnerabil*`, `autosufficien*` · requisito: `c.o.c`, `centro operativo comunale`, `servizi sociali`, `coc`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 23, 46
  - gruppo: `vulnerabil*`, `minor*`, `motori*` · requisito: `prossimita`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 13, 15
  - gruppo: `vulnerabil*`, `minor*`, `disabil*` · requisito: `campeggi`, `villaggi turistici`, `casa di riposo`
- **`req_informazione_sul_piano`** — da giudicare, 3 pagine: 30, 46, 48
  - gruppo: `vulnerabil*`, `disabil*`, `minor*`, `anzian*` · requisito: `scuole`, `segnaletica`, `sito istituzionale`
- **`req_piano_comunicazione`** — ambiguo, 3 pagine: 2, 28, 43
  - gruppo: `vulnerabil*` · requisito: `allertamento`, `informazione alla popolazione`, `sms`, `ufficio stampa`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 30, 31, 41
  - gruppo: `disabil*`, `minor*`, `vulnerabil*` · requisito: `esercitazioni`, `formazione`, `sensibilizzazione`
- **`req_valutazione_necessita`** — da giudicare, 7 pagine: 23, 25, 37, 39, 53, 54, 58
  - gruppo: `disabil*`, `vulnerabil*`, `motori*`, `ausil*` · requisito: `presidio`, `aree di accoglienza`, `presidio medico`, `area di accoglienza`

### Padova — 334 pagine

- **`req_coordinamento`** — da giudicare, 25 pagine: 5, 8, 28, 30, 48, 49, 52, 62, 70, 71, 72, 73, 74, 75
  - gruppo: `autosufficien*`, `non autosufficien*`, `elettromedical*`, `disabil*` · requisito: `coc`, `servizi sociali`, `assistenza sociale`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 34
  - gruppo: `salvavita` · requisito: `prossimita`, `vicinato`
- **`req_dati`** — da giudicare, 6 pagine: 5, 8, 30, 33, 52, 97
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `anzian*` · requisito: `privacy`, `registro`, `dati sensibili`, `dati personali`
- **`req_censimento_risorse`** — da giudicare, 5 pagine: 33, 61, 62, 65, 66
  - gruppo: `anzian*`, `autosufficien*`, `non autosufficien*`, `disabil*` · requisito: `strutture alberghiere`, `casa di riposo`, `case di riposo`, `albergo`
- **`req_informazione_sul_piano`** — da giudicare, 24 pagine: 28, 33, 61, 65, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79
  - gruppo: `autosufficien*`, `non autosufficien*`, `elettromedical*`, `disabil*` · requisito: `scuole`, `sito web`, `app`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 19 pagine: 8, 28, 48, 49, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `elettromedical*` · requisito: `social`, `allertamento`, `sms`, `informazione alla popolazione`
- **`req_formazione_esercitazioni`** — da giudicare, 4 pagine: 8, 28, 52, 62
  - gruppo: `ausil*`, `disabil*`, `elettromedical*`, `inabil*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 17 pagine: 5, 8, 30, 32, 33, 52, 62, 70, 73, 76, 77, 79, 80, 81
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `elettromedical*` · requisito: `presidio`, `assistente sociale`, `assistenza domiciliare`, `infermieri`

### Palermo — 303 pagine

- **`req_coordinamento`** — da giudicare, 20 pagine: 13, 25, 29, 31, 32, 33, 37, 39, 41, 49, 59, 60, 63, 64
  - gruppo: `disabil*`, `ausil*`, `ridotta autonomia`, `anzian*` · requisito: `c.o.c`, `centro operativo comunale`, `coc`, `funzione di supporto`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 32
  - gruppo: `fragil*`, `disabil*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 4 pagine: 8, 23, 27, 88
  - gruppo: `handicap*`, `portatori di handicap`, `ausil*`, `anzian*` · requisito: `censimento della popolazione`, `banca dati`, `registro`, `dati sensibili`
- **`req_informazione_sul_piano`** — da giudicare, 5 pagine: 23, 28, 36, 63, 90
  - gruppo: `minor*`, `vulnerabil*`, `fragil*`, `ausil*` · requisito: `scuole`, `segnaletica`, `app`, `conoscenza del piano`
- **`req_piano_comunicazione`** — da giudicare, 9 pagine: 25, 29, 33, 49, 55, 75, 88, 91, 92
  - gruppo: `ridotta autonomia`, `disabil*`, `anzian*`, `ausil*` · requisito: `allertamento`, `informazione alla popolazione`, `informazione preventiva`, `addetto stampa`
- **`req_formazione_esercitazioni`** — da giudicare, 4 pagine: 5, 8, 90, 92
  - gruppo: `ausil*`, `vulnerabil*`, `ridotta autonomia`, `minor*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `percorsi formativi`
- **`req_valutazione_necessita`** — da giudicare, 5 pagine: 13, 25, 37, 39, 75
  - gruppo: `disabil*`, `vulnerabil*`, `anzian*`, `minor*` · requisito: `aree di accoglienza`, `presidio`

### Parma — 277 pagine

- **`req_coordinamento`** — da giudicare, 6 pagine: 2, 5, 6, 42, 43
  - gruppo: `anzian*`, `autosufficien*`, `non autosufficien*`, `diversamente abil*` · requisito: `coc`, `c.o.c`, `centro operativo comunale`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 4 pagine: 16, 17, 34, 35
  - gruppo: `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 1 pagine: 6
  - gruppo: `vulnerabil*`, `anzian*`, `autosufficien*`, `diversamente abil*` · requisito: `censimento della popolazione`, `registro`, `banca dati`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 5, 32
  - gruppo: `anzian*`, `autosufficien*`, `diversamente abil*`, `minor*` · requisito: `campeggi`
- **`req_informazione_sul_piano`** — da giudicare, 4 pagine: 19, 20, 33, 34
  - gruppo: `minor*`, `vulnerabil*`, `fragil*` · requisito: `segnaletica`, `scuole`, `sito web`, `app`
- **`req_piano_comunicazione`** — da giudicare, 3 pagine: 29, 32, 43
  - gruppo: `vulnerabil*`, `fragil*`, `minor*`, `anzian*` · requisito: `allertamento`, `sms`, `informazione alla popolazione`, `social`
- **`req_formazione_esercitazioni`** — ambiguo, 2 pagine: 8, 10
  - gruppo: `vulnerabil*` · requisito: `formazione`, `esercitazioni`, `io non rischio`, `sensibilizzazione`
- **`req_valutazione_necessita`** — da giudicare, 4 pagine: 2, 6, 32
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*`, `ausil*` · requisito: `presidio`, `aree di accoglienza`, `triage`

### Perugia — 17 pagine

- **`req_coordinamento`** — da giudicare, 1 pagine: 10
  - gruppo: `fragilita sociale` · requisito: `c.o.c`, `centro operativo comunale`, `assistenza sociale`
- **`req_valutazione_necessita`** — da giudicare, 1 pagine: 10
  - gruppo: `fragilita sociale` · requisito: `presidio`, `aree di accoglienza`

### Pesaro — 307 pagine

- **`req_coordinamento`** — da giudicare, 11 pagine: 1, 43, 46, 52, 83, 90, 124, 166
  - gruppo: `anzian*`, `autosufficien*`, `non autosufficien*`, `disabil*` · requisito: `centro operativo comunale`, `c.o.c`, `coc`, `funzione di supporto`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 40
  - gruppo: `minor*`, `vulnerabil*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 3 pagine: 1
  - gruppo: `autosufficien*`, `non autosufficien*`, `vulnerabil*` · requisito: `censimento della popolazione`, `banca dati`
- **`req_informazione_sul_piano`** — da giudicare, 3 pagine: 1, 46, 166
  - gruppo: `anzian*`, `disabil*`, `ridotta autonomia`, `vulnerabil*` · requisito: `scuole`, `segnaletica`, `conoscenza del piano`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 3 pagine: 43, 83, 127
  - gruppo: `vulnerabil*`, `anzian*`, `disabil*`, `ridotta autonomia` · requisito: `allertamento`, `informazione alla popolazione`, `informazione preventiva`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 4 pagine: 1, 23
  - gruppo: `autosufficien*`, `non autosufficien*`, `minor*`, `anzian*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `percorsi formativi`
- **`req_valutazione_necessita`** — da giudicare, 6 pagine: 1, 83, 86
  - gruppo: `autosufficien*`, `non autosufficien*`, `vulnerabil*`, `fragil*` · requisito: `aree di accoglienza`, `infermieri`, `presidio`, `presidio sanitario`

### Pescara — 510 pagine

- **`req_coordinamento`** — da giudicare, 21 pagine: 3, 6, 9, 15, 91, 92, 93, 112, 117, 134, 135, 160, 186, 204
  - gruppo: `autosufficien*`, `specifiche necessita`, `non autosufficien*`, `vulnerabil*` · requisito: `coc`, `c.o.c`, `centro operativo comunale`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 3 pagine: 93, 117, 146
  - gruppo: `motori*`, `caregiver*`, `livello di sostegno`, `minor*` · requisito: `prossimita`, `caregiver`, `rete di supporto`, `reti di supporto`
- **`req_dati`** — da giudicare, 7 pagine: 14, 91, 145, 172, 191, 265, 280
  - gruppo: `specifiche necessita`, `fragil*`, `disabil*`, `autosufficien*` · requisito: `censimento della popolazione`, `registro`, `elenco delle persone`
- **`req_censimento_risorse`** — da giudicare, 5 pagine: 14, 15, 17, 92, 196
  - gruppo: `disabil*`, `cognitiv*`, `autosufficien*`, `non autosufficien*` · requisito: `casa di riposo`, `campeggi`, `case di riposo`, `barriere architettoniche`
- **`req_informazione_sul_piano`** — da giudicare, 5 pagine: 14, 289, 290, 292, 349
  - gruppo: `fragil*`, `vulnerabil*`, `autosufficien*`, `non autosufficien*` · requisito: `segnaletica`, `scuole`, `app`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 15 pagine: 3, 9, 14, 92, 94, 112, 117, 146, 196, 214, 289, 290, 292, 344
  - gruppo: `autosufficien*`, `non autosufficien*`, `fragil*`, `diversamente abil*` · requisito: `allertamento`, `informazione alla popolazione`, `piano di comunicazione`, `informazione preventiva`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 91, 94, 344
  - gruppo: `autosufficien*`, `non autosufficien*`, `specifiche necessita`, `disabil*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 17 pagine: 86, 91, 92, 112, 135, 145, 160, 172, 186, 191, 205, 262, 265, 280
  - gruppo: `specifiche necessita`, `fragil*`, `minor*`, `vulnerabil*` · requisito: `presidio`, `aree di accoglienza`

### Piacenza — 237 pagine

- **`req_coordinamento`** — da giudicare, 2 pagine: 9, 158
  - gruppo: `fragil*`, `esigenze specifiche`, `anzian*` · requisito: `centro operativo comunale`, `c.o.c`, `coc`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 27, 28
  - gruppo: `minor*`, `vulnerabil*` · requisito: `prossimita`, `vicinato`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 158, 224
  - gruppo: `fragil*`, `anzian*`, `elettromedical*`, `salvavita` · requisito: `case di riposo`, `casa di riposo`, `casa famiglia`, `albergo`
- **`req_informazione_sul_piano`** — da giudicare, 2 pagine: 30, 31
  - gruppo: `minor*` · requisito: `sito web`, `segnaletica`, `scuole`, `pubblicazione del piano`
- **`req_piano_comunicazione`** — da giudicare, 3 pagine: 9, 15, 40
  - gruppo: `minor*`, `esigenze specifiche`, `vulnerabil*` · requisito: `allertamento`, `informazione alla popolazione`, `sms`, `social`
- **`req_formazione_esercitazioni`** — ambiguo, 1 pagine: 36
  - gruppo: `vulnerabil*` · requisito: `formazione`, `sensibilizzazione`, `esercitazioni`, `esercitazione`
- **`req_valutazione_necessita`** — da giudicare, 1 pagine: 129
  - gruppo: `handicap*`, `fragil*` · requisito: `presidio`, `aree di accoglienza`, `area di accoglienza`

### Pisa — 342 pagine

- **`req_coordinamento`** — da giudicare, 14 pagine: 3, 4, 9, 10, 11, 14, 15, 16, 19, 23, 34, 35
  - gruppo: `minor*`, `disabil*`, `autosufficien*`, `non autosufficien*` · requisito: `c.o.c`, `assistenza sociale`, `sanita e assistenza sociale`, `centro operativo comunale`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 4
  - gruppo: `minor*` · requisito: `campeggi`, `strutture alberghiere`, `albergo`
- **`req_informazione_sul_piano`** — da giudicare, 4 pagine: 4, 7, 9, 14
  - gruppo: `minor*` · requisito: `scuole`, `app`, `sito istituzionale`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 12 pagine: 2, 3, 8, 9, 11, 14, 15, 23, 34, 62
  - gruppo: `minor*`, `disabil*`, `autosufficien*`, `non autosufficien*` · requisito: `allertamento`, `ufficio stampa`, `sms`, `informazione alla popolazione`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 3, 5, 34
  - gruppo: `minor*`, `condizioni di fragilita`, `disabil*`, `fragilita sociale` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `io non rischio`
- **`req_valutazione_necessita`** — da giudicare, 8 pagine: 2, 3, 6, 7, 9, 15, 34, 35
  - gruppo: `minor*`, `disabil*`, `condizioni di fragilita`, `fragilita sociale` · requisito: `presidio`, `infermieri`, `presidio sanitario`, `triage`

### Pistoia — 31 pagine

- **`req_reti_supporto`** — ambiguo, 1 pagine: 15
  - gruppo: `vulnerabil*` · requisito: `prossimita`
- **`req_informazione_sul_piano`** — ambiguo, 1 pagine: 15
  - gruppo: `vulnerabil*` · requisito: `scuole`, `app`, `sito web`

### Pordenone — 42 pagine

⚠️ **Nessun requisito ha una coesistenza**: zero su tutti e otto, senza bisogno di un lettore.

### Potenza — 13 pagine

⚠️ **Nessun requisito ha una coesistenza**: zero su tutti e otto, senza bisogno di un lettore.

### Prato — 591 pagine

- **`req_coordinamento`** — da giudicare, 18 pagine: 4, 5, 6, 7, 8, 9, 12, 16, 22, 24, 26, 29, 34, 46
  - gruppo: `minor*`, `disabil*`, `deambul*`, `diversamente abil*` · requisito: `c.o.c`, `centro operativo comunale`, `funzione di supporto`, `coc`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 19, 20
  - gruppo: `minor*`, `vulnerabil*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 2 pagine: 44, 46
  - gruppo: `deambul*`, `diversamente abil*` · requisito: `non deambulant*`, `elenco delle persone`, `dati personali`, `schedatura`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 22, 28
  - gruppo: `disabil*` · requisito: `rsa`, `albergo`
- **`req_informazione_sul_piano`** — da giudicare, 9 pagine: 6, 7, 8, 9, 10, 22, 28, 47, 59
  - gruppo: `minor*`, `disabil*`, `vulnerabil*`, `anzian*` · requisito: `scuole`, `sito istituzionale`, `sito web`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 16 pagine: 4, 6, 7, 9, 10, 12, 23, 24, 26, 29, 34, 59
  - gruppo: `minor*`, `disabil*`, `vulnerabil*`, `specifiche necessita` · requisito: `informazione alla popolazione`, `allertamento`, `informazione preventiva`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 5 pagine: 6, 7, 9, 10
  - gruppo: `minor*`, `vulnerabil*`, `anzian*`, `specifiche necessita` · requisito: `formazione`, `esercitazioni`, `sensibilizzazione`, `percorsi formativi`
- **`req_valutazione_necessita`** — da giudicare, 6 pagine: 4, 23, 24, 29, 34, 44
  - gruppo: `disabil*`, `minor*`, `deambul*`, `diversamente abil*` · requisito: `presidio`, `triage`, `aree di accoglienza`

### Ragusa — 803 pagine

- **`req_coordinamento`** — da giudicare, 9 pagine: 12, 13, 15, 17, 27, 39, 45, 53, 54
  - gruppo: `anzian*`, `disabil*`, `ausil*`, `condizioni di fragilita` · requisito: `c.o.c`, `coc`, `assistenza sociale`, `sanita e assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 5 pagine: 1, 6, 28, 38
  - gruppo: `vulnerabil*`, `minor*`, `motori*`, `autosufficien*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 2 pagine: 7, 17
  - gruppo: `condizioni di fragilita`, `disabil*`, `fragilita sociale`, `vulnerabil*` · requisito: `registro`, `forma aggregata`, `schedatura`, `garante`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 1, 45
  - gruppo: `vulnerabil*`, `anzian*`, `allettat*`, `disabil*` · requisito: `r.s.a`, `campeggi`, `case di riposo`, `casa di riposo`
- **`req_informazione_sul_piano`** — da giudicare, 4 pagine: 13, 15, 18, 39
  - gruppo: `vulnerabil*`, `anzian*`, `ausil*`, `diversamente abil*` · requisito: `scuole`, `sito web`, `segnaletica`, `app`
- **`req_piano_comunicazione`** — da giudicare, 29 pagine: 3, 4, 5, 6, 7, 8, 10, 11, 12, 14, 15, 21, 24, 26
  - gruppo: `disabil*`, `ausil*`, `anzian*`, `vulnerabil*` · requisito: `informazione alla popolazione`, `allertamento`, `social`, `informazione preventiva`
- **`req_formazione_esercitazioni`** — da giudicare, 8 pagine: 7, 8, 10, 16, 64, 66, 76
  - gruppo: `vulnerabil*`, `ausil*`, `disabil*`, `condizioni di fragilita` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 11 pagine: 8, 12, 17, 22, 24, 26, 28, 53, 54, 64, 76
  - gruppo: `ausil*`, `anzian*`, `disabil*`, `vulnerabil*` · requisito: `presidio`, `triage`, `area di accoglienza`, `aree di accoglienza`

### Ravenna — 525 pagine

- **`req_coordinamento`** — da giudicare, 8 pagine: 273, 284, 286, 290, 320, 355, 368, 523
  - gruppo: `vulnerabil*`, `fragil*`, `disabil*`, `autosufficien*` · requisito: `c.o.c`, `centro operativo comunale`, `coc`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 5 pagine: 41, 42, 90, 100, 331
  - gruppo: `minor*`, `anzian*`, `vulnerabil*`, `autosufficien*` · requisito: `prossimita`
- **`req_dati`** — ambiguo, 1 pagine: 359
  - gruppo: `fragil*` · requisito: `registro`, `anagrafe delle fragilita`, `privacy`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 286
  - gruppo: `fragil*`, `ausil*` · requisito: `campeggi`, `albergo`, `rsa`, `casa di riposo`
- **`req_informazione_sul_piano`** — da giudicare, 6 pagine: 41, 42, 282, 290, 320, 362
  - gruppo: `vulnerabil*`, `minor*`, `autosufficien*`, `non autosufficien*` · requisito: `sito web`, `scuole`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 6 pagine: 34, 55, 284, 286, 355, 368
  - gruppo: `vulnerabil*`, `ausil*`, `minor*`, `autosufficien*` · requisito: `allertamento`, `informazione alla popolazione`, `sms`, `social`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 69, 237
  - gruppo: `anzian*`, `ausil*`, `fragil*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `esercitazione`
- **`req_valutazione_necessita`** — da giudicare, 5 pagine: 251, 284, 286, 290, 320
  - gruppo: `disabil*`, `vulnerabil*`, `autosufficien*`, `non autosufficien*` · requisito: `presidio`, `aree di accoglienza`, `assistenza domiciliare`, `area di accoglienza`

### Reggio-di-Calabria — 693 pagine

- **`req_coordinamento`** — da giudicare, 17 pagine: 94, 95, 101, 111, 130, 134, 156, 160, 165, 185, 186, 190, 194, 201
  - gruppo: `vulnerabil*`, `ausil*`, `diversamente abil*`, `autosufficien*` · requisito: `funzione di supporto`, `coc`, `assistenza sociale`, `c.o.c`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 49, 217
  - gruppo: `vulnerabil*`, `minor*`, `ausil*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 4 pagine: 52, 59, 94, 150
  - gruppo: `cognitiv*`, `ausil*`, `anzian*`, `handicap*` · requisito: `banca dati`, `registro`, `garante`, `censimento della popolazione`
- **`req_informazione_sul_piano`** — da giudicare, 5 pagine: 90, 185, 190, 211, 217
  - gruppo: `ausil*`, `vulnerabil*` · requisito: `scuole`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 1 pagine: 134
  - gruppo: `vulnerabil*`, `minor*` · requisito: `addetto stampa`, `informazione alla popolazione`, `allertamento`, `informazione preventiva`
- **`req_formazione_esercitazioni`** — da giudicare, 4 pagine: 13, 52, 91, 95
  - gruppo: `ausil*`, `vulnerabil*`, `cognitiv*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `corsi di formazione`
- **`req_valutazione_necessita`** — da giudicare, 5 pagine: 156, 160, 165, 194, 211
  - gruppo: `diversamente abil*`, `ausil*`, `autosufficien*`, `non autosufficien*` · requisito: `presidio`, `aree di accoglienza`

### Reggio-nell-Emilia — 285 pagine

- **`req_coordinamento`** — da giudicare, 12 pagine: 7, 18, 22, 23, 39, 44, 45, 47, 50, 56, 66, 71
  - gruppo: `ausil*`, `anzian*`, `disabil*`, `vulnerabil*` · requisito: `c.o.c`, `centro operativo comunale`, `assistenza sociale`, `servizi sociali`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 30, 50
  - gruppo: `ausil*`, `autosufficien*`, `diversamente abil*`, `non autosufficien*` · requisito: `prossimita`
- **`req_informazione_sul_piano`** — da giudicare, 4 pagine: 14, 34, 35, 66
  - gruppo: `minor*`, `autosufficien*`, `inabil*`, `non autosufficien*` · requisito: `scuole`, `segnaletica`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 9 pagine: 7, 18, 22, 35, 38, 39, 44, 45, 66
  - gruppo: `ausil*`, `anzian*`, `disabil*`, `vulnerabil*` · requisito: `informazione alla popolazione`, `allertamento`, `sms`, `informazione preventiva`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 54, 56
  - gruppo: `vulnerabil*`, `ausil*`, `anzian*`, `handicap*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `corsi di formazione`
- **`req_valutazione_necessita`** — da giudicare, 5 pagine: 18, 44, 45, 47, 66
  - gruppo: `anzian*`, `disabil*`, `ausil*`, `vulnerabil*` · requisito: `presidio`, `aree di accoglienza`

### Rieti — 330 pagine

- **`req_coordinamento`** — da giudicare, 19 pagine: 1, 6, 9, 12, 16, 19, 23, 26, 29, 33, 36, 39, 42, 44
  - gruppo: `autosufficien*`, `non autosufficien*`, `anzian*`, `disabil*` · requisito: `coc`, `assistenza sociale`, `c.o.c`, `servizi sociali`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 1, 190
  - gruppo: `minor*`, `anzian*`, `disabil*`, `motori*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 13 pagine: 1, 6, 9, 12, 16, 19, 29, 33, 36, 39, 42, 44, 51
  - gruppo: `autosufficien*`, `non autosufficien*`, `anzian*`, `disabil*` · requisito: `censimento della popolazione`, `banca dati`
- **`req_censimento_risorse`** — da giudicare, 4 pagine: 1, 54, 55, 86
  - gruppo: `anzian*`, `motori*`, `disabil*`, `minor*` · requisito: `albergo`, `casa di riposo`, `rsa`, `campeggi`
- **`req_informazione_sul_piano`** — da giudicare, 3 pagine: 1, 49
  - gruppo: `anzian*`, `disabil*`, `diversamente abil*`, `minor*` · requisito: `segnaletica`, `sito web`, `scuole`, `app`
- **`req_piano_comunicazione`** — da giudicare, 5 pagine: 1, 4, 99, 157
  - gruppo: `minor*`, `anzian*`, `disabil*`, `ausil*` · requisito: `allertamento`, `informazione alla popolazione`, `informazione preventiva`, `numero verde`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 1
  - gruppo: `anzian*`, `disabil*`, `minor*`, `motori*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `sensibilizzazione`
- **`req_valutazione_necessita`** — da giudicare, 13 pagine: 1, 12, 16, 19, 23, 29, 33, 42, 44, 51, 157, 190
  - gruppo: `autosufficien*`, `non autosufficien*`, `minor*`, `anzian*` · requisito: `aree di accoglienza`, `presidio`, `area di accoglienza`

### Rimini — 179 pagine

- **`req_coordinamento`** — da giudicare, 4 pagine: 3, 13, 62, 78
  - gruppo: `fragil*`, `disabil*`, `condizioni di fragilita`, `fragilita sociale` · requisito: `coc`, `centro operativo comunale`, `assistenza sociale`, `sanita e assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 22
  - gruppo: `minor*` · requisito: `prossimita`
- **`req_dati`** — ambiguo, 1 pagine: 53
  - gruppo: `vulnerabil*` · requisito: `censimento della popolazione`, `registro`, `banca dati`, `dati personali`
- **`req_censimento_risorse`** — da giudicare, 3 pagine: 10, 11, 12
  - gruppo: `anzian*`, `disabil*`, `fragil*` · requisito: `case di riposo`, `albergo`, `casa famiglia`, `campeggi`
- **`req_informazione_sul_piano`** — da giudicare, 5 pagine: 2, 6, 11, 23, 78
  - gruppo: `autosufficien*`, `non autosufficien*`, `vulnerabil*`, `fragil*` · requisito: `scuole`, `segnaletica`, `sito web`, `app`
- **`req_piano_comunicazione`** — da giudicare, 2 pagine: 3, 23
  - gruppo: `fragil*`, `minor*`, `condizioni di fragilita`, `disabil*` · requisito: `allertamento`, `informazione alla popolazione`, `sms`, `social`
- **`req_formazione_esercitazioni`** — ambiguo, 2 pagine: 26, 52
  - gruppo: `vulnerabil*`, `fragil*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 2 pagine: 3, 62
  - gruppo: `fragil*`, `condizioni di fragilita`, `disabil*`, `fragilita sociale` · requisito: `presidio`, `esigenze immediate`, `svei`, `valutazione delle esigenze`

### Roma — 2128 pagine

- **`req_coordinamento`** — da giudicare, 30 pagine: 27, 36, 41, 44, 52, 57, 65, 76, 86, 88, 90, 99, 107, 120
  - gruppo: `vulnerabil*`, `fragil*`, `ausil*`, `minor*` · requisito: `c.o.c`, `coc`, `centro operativo comunale`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 5 pagine: 34, 84, 90, 96, 160
  - gruppo: `ausil*`, `minor*`, `vulnerabil*`, `anzian*` · requisito: `prossimita`, `reti di supporto`, `vicinato`
- **`req_dati`** — da giudicare, 16 pagine: 40, 44, 52, 56, 65, 99, 107, 120, 169, 177, 190, 281, 289, 299
  - gruppo: `ausil*`, `minor*`, `vulnerabil*`, `elettromedical*` · requisito: `banca dati`, `censimento della popolazione`, `registro`, `privacy`
- **`req_censimento_risorse`** — da giudicare, 6 pagine: 37, 44, 56, 65, 120, 190
  - gruppo: `fragil*`, `minor*`, `ciech*`, `ausil*` · requisito: `strutture alberghiere`, `rsa`, `sollevatore`, `case di riposo`
- **`req_informazione_sul_piano`** — da giudicare, 10 pagine: 43, 70, 90, 106, 114, 134, 139, 154, 160, 192
  - gruppo: `vulnerabil*`, `disabil*`, `anzian*`, `ausil*` · requisito: `scuole`, `segnaletica`, `sito istituzionale`, `pubblicato sul sito`
- **`req_piano_comunicazione`** — da giudicare, 7 pagine: 22, 34, 86, 156, 226, 231, 270
  - gruppo: `minor*`, `vulnerabil*`, `ausil*`, `salvavita` · requisito: `allertamento`, `informazione alla popolazione`, `ufficio stampa`, `social`
- **`req_formazione_esercitazioni`** — da giudicare, 8 pagine: 19, 51, 52, 96, 107, 174, 177, 322
  - gruppo: `minor*`, `ausil*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `sensibilizzazione`
- **`req_valutazione_necessita`** — da giudicare, 12 pagine: 34, 37, 56, 65, 89, 100, 109, 120, 123, 190, 197, 250
  - gruppo: `minor*`, `ausil*`, `vulnerabil*`, `anzian*` · requisito: `presidio`, `aree di accoglienza`, `triage`, `area di accoglienza`

### Rovigo — 129 pagine

- **`req_coordinamento`** — da giudicare, 11 pagine: 31, 75, 98, 100, 101, 105, 108, 116, 119, 120, 121
  - gruppo: `anzian*`, `vulnerabil*`, `autosufficien*`, `non autosufficien*` · requisito: `coc`, `medici di medicina generale`, `servizi sociali`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 60
  - gruppo: `ausil*`, `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 1 pagine: 75
  - gruppo: `autosufficien*`, `non autosufficien*`, `vulnerabil*` · requisito: `banca dati`, `gdpr`, `privacy`, `registro`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 60, 73
  - gruppo: `ausil*`, `minor*`, `anzian*`, `autosufficien*` · requisito: `rsa`, `casa di riposo`, `case di riposo`
- **`req_informazione_sul_piano`** — da giudicare, 4 pagine: 31, 74, 98, 121
  - gruppo: `anzian*`, `autosufficien*`, `non autosufficien*`, `vulnerabil*` · requisito: `scuole`, `conoscenza del piano`, `incontri con la popolazione`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 7 pagine: 35, 62, 98, 100, 108, 120, 121
  - gruppo: `vulnerabil*`, `anzian*`, `minor*`, `autosufficien*` · requisito: `social`, `allertamento`, `numero verde`, `informazione alla popolazione`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 28
  - gruppo: `minor*`, `vulnerabil*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 1 pagine: 108
  - gruppo: `fragil*`, `anzian*`, `disabil*` · requisito: `presidio`, `assistenza domiciliare`, `assistenti sociali`

### Sassari — 163 pagine

- **`req_coordinamento`** — da giudicare, 14 pagine: 5, 10, 11, 13, 15, 18, 20, 22, 24, 25, 26, 27, 29, 36
  - gruppo: `ausil*`, `handicap*`, `vulnerabil*`, `motori*` · requisito: `c.o.c`, `coc`, `centro operativo comunale`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 5, 6
  - gruppo: `minor*` · requisito: `prossimita`, `vicinato`
- **`req_dati`** — da giudicare, 3 pagine: 10, 26, 40
  - gruppo: `ausil*`, `diversamente abil*`, `autosufficien*`, `non autosufficien*` · requisito: `censimento della popolazione`, `banca dati`, `elenco delle persone`, `dati sensibili`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 7, 16
  - gruppo: `handicap*`, `handicappat*`, `motori*`, `anzian*` · requisito: `pedana`, `sollevatore`, `campeggi`, `casa di riposo`
- **`req_informazione_sul_piano`** — da giudicare, 8 pagine: 4, 5, 6, 7, 8, 14
  - gruppo: `minor*`, `disabil*`, `vulnerabil*`, `anzian*` · requisito: `scuole`, `sito istituzionale`, `sito web`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 6 pagine: 5, 7, 8, 13, 14, 29
  - gruppo: `ausil*`, `disabil*`, `vulnerabil*`, `fragil*` · requisito: `allertamento`, `informazione alla popolazione`, `social`, `ufficio stampa`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 7
  - gruppo: `vulnerabil*`, `fragil*`, `anzian*`, `disabil*` · requisito: `formazione`, `esercitazioni`, `io non rischio`, `sensibilizzazione`
- **`req_valutazione_necessita`** — da giudicare, 12 pagine: 5, 7, 8, 10, 11, 15, 18, 20, 22, 25, 26, 27
  - gruppo: `ausil*`, `handicap*`, `motori*`, `vulnerabil*` · requisito: `presidio`, `aree di accoglienza`, `assistenza domiciliare`

### Savona — 301 pagine

- **`req_coordinamento`** — da giudicare, 15 pagine: 6, 62, 63, 89, 90, 109, 111, 113
  - gruppo: `ausil*`, `vulnerabil*`, `minor*`, `anzian*` · requisito: `c.o.c`, `servizi sociali`, `funzione di supporto`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 62
  - gruppo: `fragil*`, `anzian*`, `autosufficien*`, `non autosufficien*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 2 pagine: 62
  - gruppo: `anzian*`, `autosufficien*`, `non autosufficien*` · requisito: `privacy`, `elenco delle persone`, `dati personali`
- **`req_informazione_sul_piano`** — da giudicare, 8 pagine: 39, 60, 61, 63
  - gruppo: `ausil*`, `fragil*`, `minor*` · requisito: `segnaletica`, `scuole`, `sito web`, `sito istituzionale`
- **`req_piano_comunicazione`** — da giudicare, 6 pagine: 33, 34, 39
  - gruppo: `minor*`, `vulnerabil*` · requisito: `allertamento`, `informazione alla popolazione`, `addetto stampa`, `ufficio stampa`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 61
  - gruppo: `ausil*` · requisito: `formazione`, `esercitazioni`, `io non rischio`
- **`req_valutazione_necessita`** — da giudicare, 4 pagine: 112, 113
  - gruppo: `autosufficien*`, `disabil*`, `non autosufficien*`, `ausil*` · requisito: `presidio`, `assistenti sociali`

### Siena — 107 pagine

- **`req_coordinamento`** — da giudicare, 1 pagine: 2
  - gruppo: `vulnerabil*`, `minor*` · requisito: `c.o.c`, `centro operativo comunale`, `funzione di supporto`, `coc`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 5, 6
  - gruppo: `minor*` · requisito: `prossimita`
- **`req_dati`** — ambiguo, 1 pagine: 11
  - gruppo: `vulnerabil*` · requisito: `banca dati`, `schedatura`
- **`req_informazione_sul_piano`** — da giudicare, 10 pagine: 5, 6, 7, 8, 9, 27, 35, 41, 49
  - gruppo: `minor*`, `disabil*`, `motori*`, `vulnerabil*` · requisito: `scuole`, `app`, `sito web`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 1 pagine: 7
  - gruppo: `minor*`, `vulnerabil*` · requisito: `allertamento`, `informazione alla popolazione`, `sms`, `social`
- **`req_valutazione_necessita`** — da giudicare, 1 pagine: 8
  - gruppo: `minor*`, `vulnerabil*` · requisito: `presidio`, `aree di accoglienza`

### Siracusa — 713 pagine

- **`req_coordinamento`** — da giudicare, 21 pagine: 6, 7, 8, 9, 12, 35, 39, 40, 44, 46, 49, 54, 59, 62
  - gruppo: `autosufficien*`, `non autosufficien*`, `anzian*`, `vulnerabil*` · requisito: `c.o.c`, `coc`, `centro operativo comunale`, `assistenza sociale`
- **`req_reti_supporto`** — ambiguo, 3 pagine: 6, 7
  - gruppo: `vulnerabil*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 8 pagine: 8, 9, 37, 40, 54, 70, 76
  - gruppo: `ausil*`, `fragil*`, `anzian*`, `disabil*` · requisito: `registro`, `censimento della popolazione`, `elenco delle persone`, `privacy`
- **`req_censimento_risorse`** — da giudicare, 6 pagine: 35, 37, 39, 62, 64, 67
  - gruppo: `autosufficien*`, `non autosufficien*`, `handicap*`, `portatori di handicap` · requisito: `strutture alberghiere`, `mezzi idonei al trasporto`, `campeggi`, `villaggi turistici`
- **`req_informazione_sul_piano`** — da giudicare, 5 pagine: 6, 7, 9, 24, 54
  - gruppo: `vulnerabil*`, `anzian*`, `elettromedical*`, `minor*` · requisito: `scuole`, `segnaletica`, `sito web`, `sito istituzionale`
- **`req_piano_comunicazione`** — da giudicare, 13 pagine: 5, 6, 9, 11, 17, 20, 31, 39, 40, 46, 62, 72, 121
  - gruppo: `vulnerabil*`, `minor*`, `autosufficien*`, `non autosufficien*` · requisito: `allertamento`, `informazione alla popolazione`, `informazione preventiva`, `numero verde`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 11
  - gruppo: `vulnerabil*`, `ausil*`, `fragil*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 16 pagine: 6, 8, 26, 35, 37, 39, 44, 48, 49, 54, 62, 64, 72
  - gruppo: `autosufficien*`, `non autosufficien*`, `vulnerabil*`, `anzian*` · requisito: `presidio`, `aree di accoglienza`, `triage`, `assistenza domiciliare`

### Sondrio — 111 pagine

- **`req_coordinamento`** — da giudicare, 1 pagine: 27
  - gruppo: `ausil*` · requisito: `c.o.c`, `centro operativo comunale`, `assistenza sociale`, `coc`
- **`req_reti_supporto`** — da giudicare, 5 pagine: 14, 29, 31, 51, 55
  - gruppo: `minor*`, `disabil*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 2 pagine: 11, 104
  - gruppo: `dialisi`, `disabil*`, `vulnerabil*`, `ausil*` · requisito: `banca dati`, `privacy`, `censimento della popolazione`, `non deambulant*`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 12, 108
  - gruppo: `anzian*`, `autosufficien*`, `non autosufficien*` · requisito: `albergo`, `rsa`, `casa di riposo`, `r.s.a`
- **`req_informazione_sul_piano`** — da giudicare, 7 pagine: 10, 11, 29, 32, 85, 104, 108
  - gruppo: `disabil*`, `minor*`, `anzian*`, `dialisi` · requisito: `scuole`, `app`, `segnaletica`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 7 pagine: 2, 27, 29, 32, 50, 51, 104
  - gruppo: `vulnerabil*`, `minor*`, `ausil*`, `disabil*` · requisito: `allertamento`, `informazione alla popolazione`, `sms`, `ufficio stampa`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 29, 86, 104
  - gruppo: `minor*`, `vulnerabil*`, `ausil*`, `deambul*` · requisito: `formazione`

### Taranto — 918 pagine

- **`req_coordinamento`** — da giudicare, 20 pagine: 452, 463, 472, 551, 552, 559, 565, 577, 589, 595, 608, 611, 618, 622
  - gruppo: `disabil*`, `vulnerabil*`, `dializzat*`, `anzian*` · requisito: `coc`, `centro operativo comunale`, `assistenza sociale`, `sanita e assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 4 pagine: 153, 520, 521, 657
  - gruppo: `vulnerabil*`, `minor*`, `anzian*`, `dializzat*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 3 pagine: 184, 595, 846
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*`, `anzian*` · requisito: `censimento della popolazione`, `privacy`, `banca dati`, `dati personali`
- **`req_censimento_risorse`** — da giudicare, 6 pagine: 89, 162, 551, 611, 900, 901
  - gruppo: `disabil*`, `anzian*`, `diversamente abil*`, `minor*` · requisito: `campeggi`, `case di riposo`, `albergo`, `barriere architettoniche`
- **`req_informazione_sul_piano`** — da giudicare, 9 pagine: 89, 152, 153, 472, 521, 522, 592, 613, 735
  - gruppo: `minor*`, `vulnerabil*`, `anzian*`, `disabil*` · requisito: `scuole`, `app`, `sito web`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 9 pagine: 36, 151, 160, 227, 512, 536, 608, 613, 808
  - gruppo: `vulnerabil*`, `anzian*`, `minor*`, `disabil*` · requisito: `informazione alla popolazione`, `allertamento`, `numero verde`, `social`
- **`req_formazione_esercitazioni`** — da giudicare, 4 pagine: 36, 145, 152, 592
  - gruppo: `minor*`, `vulnerabil*`, `condizioni di fragilita`, `disabil*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 11 pagine: 184, 472, 551, 559, 560, 577, 589, 611, 630, 657, 808
  - gruppo: `vulnerabil*`, `disabil*`, `autosufficien*`, `non autosufficien*` · requisito: `presidio`, `aree di accoglienza`, `triage`, `presidio sanitario`

### Terni — 281 pagine

- **`req_coordinamento`** — da giudicare, 7 pagine: 2, 22, 36, 186, 192, 238, 247
  - gruppo: `disabil*`, `vulnerabil*`, `ausil*`, `anzian*` · requisito: `c.o.c`, `centro operativo comunale`, `funzione di supporto`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 6 pagine: 56, 75, 127, 203, 204, 218
  - gruppo: `disabil*`, `rete di supporto`, `esigenze specifiche`, `cognitiv*` · requisito: `prossimita`, `rete di supporto`
- **`req_dati`** — ambiguo, 1 pagine: 180
  - gruppo: `vulnerabil*` · requisito: `banca dati`, `privacy`, `garante`, `censimento della popolazione`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 204, 205
  - gruppo: `disabil*`, `cognitiv*`, `rete di supporto`, `specifiche necessita` · requisito: `albergo`, `campeggi`, `barriere architettoniche`
- **`req_informazione_sul_piano`** — da giudicare, 5 pagine: 31, 252, 255, 257, 258
  - gruppo: `disabil*`, `anzian*`, `minor*` · requisito: `scuole`, `sito web`, `sito istituzionale`, `app`
- **`req_piano_comunicazione`** — da giudicare, 10 pagine: 2, 127, 132, 133, 135, 191, 192, 203, 204, 248
  - gruppo: `anzian*`, `disabil*`, `autosufficien*`, `ausil*` · requisito: `informazione alla popolazione`, `allertamento`, `sms`, `social`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 203, 204
  - gruppo: `disabil*`, `rete di supporto`, `esigenze specifiche`, `cognitiv*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `corsi di formazione`
- **`req_valutazione_necessita`** — da giudicare, 22 pagine: 2, 46, 50, 52, 54, 56, 58, 60, 62, 64, 70, 73, 78, 127
  - gruppo: `disabil*`, `anzian*`, `vulnerabil*`, `autosufficien*` · requisito: `presidio`, `aree di accoglienza`, `area di accoglienza`, `esigenze immediate`

### Torino — 572 pagine

- **`req_coordinamento`** — da giudicare, 15 pagine: 15, 31, 42, 45, 55, 56, 60, 67, 69, 73, 78, 101, 172, 179
  - gruppo: `disabil*`, `anzian*`, `vulnerabil*`, `minor*` · requisito: `c.o.c`, `centro operativo comunale`, `assistenza sociale`, `coc`
- **`req_reti_supporto`** — da giudicare, 16 pagine: 12, 13, 19, 25, 28, 29, 30, 31, 32, 37, 40, 48, 78, 89
  - gruppo: `minor*`, `anzian*`, `autosufficien*`, `non autosufficien*` · requisito: `prossimita`, `vicinato`
- **`req_dati`** — da giudicare, 5 pagine: 5, 15, 42, 74, 82
  - gruppo: `disabil*`, `minor*`, `autosufficien*`, `non autosufficien*` · requisito: `registro`, `censimento della popolazione`, `schedatura`, `dati personali`
- **`req_censimento_risorse`** — da giudicare, 4 pagine: 30, 45, 55, 59
  - gruppo: `allettat*`, `elettromedical*`, `disabil*`, `minor*` · requisito: `case di riposo`, `campeggi`, `rsa`
- **`req_informazione_sul_piano`** — da giudicare, 8 pagine: 28, 29, 45, 55, 56, 59, 60, 78
  - gruppo: `vulnerabil*`, `anzian*`, `allettat*`, `elettromedical*` · requisito: `scuole`, `app`, `sito web`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 7 pagine: 12, 45, 56, 60, 101, 209
  - gruppo: `vulnerabil*`, `anzian*`, `minor*`, `fragil*` · requisito: `allertamento`, `informazione alla popolazione`, `sms`, `numero verde`
- **`req_formazione_esercitazioni`** — ambiguo, 3 pagine: 106, 246, 263
  - gruppo: `vulnerabil*`, `fragil*` · requisito: `formazione`, `esercitazioni`, `sensibilizzazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 7 pagine: 30, 31, 58, 62, 67, 69, 78
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `minor*` · requisito: `presidio`, `aree di accoglienza`, `valutazione delle esigenze`, `presidio sanitario`

### Trani — 704 pagine

- **`req_coordinamento`** — da giudicare, 29 pagine: 261, 475, 479, 534, 538, 540, 543, 548, 550, 554, 573, 574, 582, 584
  - gruppo: `autosufficien*`, `anzian*`, `non autosufficien*`, `disabil*` · requisito: `assistenza sociale`, `coc`, `c.o.c`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 655
  - gruppo: `cognitiv*`, `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 9 pagine: 538, 544, 550, 573, 582, 587, 589, 592, 666
  - gruppo: `disabil*`, `anzian*`, `ridotta autonomia`, `autosufficien*` · requisito: `censimento della popolazione`, `elenco delle persone`, `privacy`, `registro`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 543, 603
  - gruppo: `fragil*`, `anzian*`, `disabil*` · requisito: `albergo`, `strutture alberghiere`, `case di riposo`, `rsa`
- **`req_informazione_sul_piano`** — da giudicare, 7 pagine: 44, 225, 226, 479, 623, 669, 672
  - gruppo: `vulnerabil*`, `anzian*`, `minor*`, `disabil*` · requisito: `sito web`, `scuole`, `segnaletica`, `app`
- **`req_piano_comunicazione`** — da giudicare, 8 pagine: 242, 273, 275, 319, 475, 479, 573, 651
  - gruppo: `minor*`, `vulnerabil*`, `disabil*`, `anzian*` · requisito: `allertamento`, `informazione alla popolazione`, `informazione preventiva`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 7 pagine: 11, 20, 319, 475, 632, 651, 655
  - gruppo: `minor*`, `anzian*`, `vulnerabil*`, `motori*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `corsi di formazione`
- **`req_valutazione_necessita`** — da giudicare, 17 pagine: 289, 475, 479, 534, 540, 550, 584, 590, 592, 607, 624, 632, 635, 650
  - gruppo: `autosufficien*`, `non autosufficien*`, `minor*`, `disabil*` · requisito: `aree di accoglienza`, `presidio`, `area di accoglienza`, `triage`

### Trapani — 164 pagine

- **`req_coordinamento`** — da giudicare, 4 pagine: 40, 70, 114, 122
  - gruppo: `anzian*`, `disabil*`, `vulnerabil*`, `handicap*` · requisito: `c.o.c`, `centro operativo comunale`, `funzione di supporto`, `coc`
- **`req_reti_supporto`** — ambiguo, 1 pagine: 31
  - gruppo: `vulnerabil*` · requisito: `prossimita`
- **`req_informazione_sul_piano`** — da giudicare, 1 pagine: 122
  - gruppo: `vulnerabil*`, `disabil*` · requisito: `scuole`
- **`req_piano_comunicazione`** — da giudicare, 1 pagine: 3
  - gruppo: `anzian*`, `handicap*`, `portatori di handicap`, `vulnerabil*` · requisito: `informazione alla popolazione`, `ufficio stampa`, `addetto stampa`, `informazione preventiva`
- **`req_formazione_esercitazioni`** — da giudicare, 4 pagine: 3, 70, 147, 152
  - gruppo: `anzian*`, `handicap*`, `portatori di handicap`, `motori*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `corsi di formazione`
- **`req_valutazione_necessita`** — da giudicare, 1 pagine: 70
  - gruppo: `anzian*`, `handicap*`, `portatori di handicap`, `vulnerabil*` · requisito: `presidio`, `infermieri`

### Trento — 197 pagine

- **`req_coordinamento`** — da giudicare, 3 pagine: 4, 40, 63
  - gruppo: `autosufficien*`, `non autosufficien*`, `fragil*`, `ausil*` · requisito: `coc`, `centro operativo comunale`, `assistenza sociale`, `terzo settore`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 152
  - gruppo: `vulnerabil*`, `disabil*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 6 pagine: 19, 34, 47, 63, 66, 70
  - gruppo: `deambul*`, `allettat*`, `autosufficien*`, `concentratore di ossigeno` · requisito: `non deambulant*`, `privacy`, `censimento della popolazione`, `autosegnalazione`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 18, 135
  - gruppo: `anzian*`, `diversamente abil*`, `minor*`, `elettromedical*` · requisito: `case di riposo`, `rsa`, `albergo`, `r.s.a`
- **`req_informazione_sul_piano`** — da giudicare, 8 pagine: 26, 33, 34, 40, 48, 151, 152, 155
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `allettat*` · requisito: `scuole`, `sito web`, `sito istituzionale`, `accessibilita dei contenuti`
- **`req_piano_comunicazione`** — da giudicare, 7 pagine: 4, 40, 48, 86, 93, 99, 155
  - gruppo: `minor*`, `autosufficien*`, `non autosufficien*`, `fragil*` · requisito: `allertamento`, `social`, `ufficio stampa`, `informazione alla popolazione`
- **`req_formazione_esercitazioni`** — ambiguo, 1 pagine: 149
  - gruppo: `fragil*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 4 pagine: 63, 69, 70, 93
  - gruppo: `deambul*`, `ipovedent*`, `disabil*`, `anzian*` · requisito: `presidio`, `aree di accoglienza`, `triage`

### Treviso — 157 pagine

- **`req_coordinamento`** — da giudicare, 7 pagine: 13, 23, 24, 25, 65, 68, 115
  - gruppo: `disabil*`, `minor*`, `anzian*`, `elettromedical*` · requisito: `c.o.c`, `centro operativo comunale`, `assistenza sociale`, `servizi sociali`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 48, 53
  - gruppo: `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 6 pagine: 2, 23, 24, 69, 76, 93
  - gruppo: `disabil*`, `vulnerabil*`, `autosufficien*`, `fragilita sociale` · requisito: `banca dati`, `elenco delle persone`, `privacy`, `garante`
- **`req_censimento_risorse`** — da giudicare, 5 pagine: 13, 65, 67, 68, 69
  - gruppo: `minor*`, `elettromedical*`, `vulnerabil*`, `anzian*` · requisito: `case di riposo`, `casa di riposo`, `barriere architettoniche`, `strutture alberghiere`
- **`req_informazione_sul_piano`** — da giudicare, 7 pagine: 13, 24, 48, 65, 68, 69, 77
  - gruppo: `vulnerabil*`, `minor*`, `anzian*`, `disabil*` · requisito: `scuole`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 5 pagine: 13, 65, 73, 75, 91
  - gruppo: `vulnerabil*`, `minor*`, `disabil*`, `elettromedical*` · requisito: `allertamento`, `informazione alla popolazione`, `addetto stampa`, `informazione preventiva`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 16, 92
  - gruppo: `minor*`, `vulnerabil*` · requisito: `formazione`, `esercitazioni`
- **`req_valutazione_necessita`** — da giudicare, 1 pagine: 23
  - gruppo: `autosufficien*`, `disabil*`, `elettromedical*`, `fragilita sociale` · requisito: `assistenza domiciliare`, `presidio`

### Trieste — 59 pagine

⚠️ **Nessun requisito ha una coesistenza**: zero su tutti e otto, senza bisogno di un lettore.

### Udine — 45 pagine

⚠️ **Nessun requisito ha una coesistenza**: zero su tutti e otto, senza bisogno di un lettore.

### Varese — 676 pagine

- **`req_coordinamento`** — da giudicare, 25 pagine: 70, 85, 92, 93, 123, 136, 139, 142, 145, 167, 181, 259, 349, 350
  - gruppo: `anzian*`, `disabil*`, `handicap*`, `portatori di handicap` · requisito: `coc`, `c.o.c`, `centro operativo comunale`, `assistenza sociale`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 159, 370
  - gruppo: `elettromedical*`, `minor*` · requisito: `prossimita`, `vicinato`
- **`req_censimento_risorse`** — da giudicare, 2 pagine: 182, 234
  - gruppo: `disabil*`, `anzian*`, `elettromedical*`, `handicap*` · requisito: `struttura alberghiera`, `albergo`, `barriere architettoniche`
- **`req_informazione_sul_piano`** — da giudicare, 4 pagine: 139, 145, 159, 165
  - gruppo: `autosufficien*`, `non autosufficien*`, `vulnerabil*`, `minor*` · requisito: `scuole`, `sito web`, `segnaletica`, `app`
- **`req_piano_comunicazione`** — da giudicare, 6 pagine: 24, 228, 259, 271, 370, 438
  - gruppo: `elettromedical*`, `vulnerabil*`, `anzian*`, `disabil*` · requisito: `ufficio stampa`, `allertamento`, `social`, `informazione alla popolazione`
- **`req_formazione_esercitazioni`** — da giudicare, 7 pagine: 24, 129, 135, 147, 161, 180, 220
  - gruppo: `disabil*`, `elettromedical*`, `anzian*`, `handicap*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `sensibilizzazione`
- **`req_valutazione_necessita`** — da giudicare, 6 pagine: 177, 301, 307, 319, 325, 467
  - gruppo: `disabil*`, `anzian*`, `elettromedical*`, `handicap*` · requisito: `presidio`, `triage`, `infermieri`, `svei`

### Venezia — 549 pagine

- **`req_coordinamento`** — da giudicare, 9 pagine: 13, 19, 57, 83, 121, 123, 153, 154, 155
  - gruppo: `minor*`, `fragil*`, `vulnerabil*`, `anzian*` · requisito: `coc`, `centro operativo comunale`, `assistenza sociale`, `servizi sociali`
- **`req_reti_supporto`** — da giudicare, 2 pagine: 80, 142
  - gruppo: `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 1 pagine: 30
  - gruppo: `anzian*`, `disabil*` · requisito: `dati personali`, `censimento della popolazione`, `gdpr`, `privacy`
- **`req_censimento_risorse`** — da giudicare, 1 pagine: 74
  - gruppo: `anzian*`, `vulnerabil*` · requisito: `albergo`, `pedana`
- **`req_informazione_sul_piano`** — da giudicare, 2 pagine: 61, 74
  - gruppo: `vulnerabil*`, `ausil*`, `anzian*` · requisito: `scuole`, `sito web`, `sito istituzionale`, `pubblicato sul sito`
- **`req_piano_comunicazione`** — da giudicare, 11 pagine: 4, 13, 28, 40, 47, 52, 55, 60, 61, 154, 155
  - gruppo: `minor*`, `vulnerabil*`, `ausil*`, `anzian*` · requisito: `informazione alla popolazione`, `allertamento`, `ufficio stampa`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 12, 82, 83
  - gruppo: `vulnerabil*`, `ausil*`, `minor*`, `specifiche esigenze` · requisito: `formazione`, `esercitazioni`, `sensibilizzazione`, `corsi di formazione`
- **`req_valutazione_necessita`** — da giudicare, 11 pagine: 4, 13, 25, 26, 27, 28, 78, 82, 120, 121, 155
  - gruppo: `minor*`, `ausil*` · requisito: `presidio`, `presidio sanitario`, `triage`

### Verbania — 84 pagine

- **`req_coordinamento`** — da giudicare, 5 pagine: 28, 30, 31, 33, 34
  - gruppo: `disabil*`, `elettromedical*`, `ossigenoterapia`, `minor*` · requisito: `c.o.c`, `centro operativo comunale`, `assistenza sociale`, `coc`
- **`req_dati`** — da giudicare, 1 pagine: 35
  - gruppo: `minor*` · requisito: `elenco delle persone`
- **`req_censimento_risorse`** — da giudicare, 8 pagine: 11, 13, 20, 22, 27, 31, 34, 36
  - gruppo: `disabil*`, `anzian*`, `dialisi`, `dializzat*` · requisito: `campeggi`, `case di riposo`, `strutture alberghiere`
- **`req_informazione_sul_piano`** — da giudicare, 3 pagine: 27, 31, 38
  - gruppo: `disabil*`, `elettromedical*` · requisito: `scuole`, `segnaletica`, `app`
- **`req_piano_comunicazione`** — da giudicare, 7 pagine: 14, 24, 32, 34, 36
  - gruppo: `minor*`, `vulnerabil*`, `disabil*` · requisito: `allertamento`, `informazione preventiva`, `informazione alla popolazione`, `sms`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 16, 17, 18
  - gruppo: `minor*` · requisito: `esercitazioni`, `formazione`, `addestramento`, `esercitazione`
- **`req_valutazione_necessita`** — da giudicare, 6 pagine: 11, 27, 28, 32, 36, 38
  - gruppo: `disabil*`, `minor*`, `elettromedical*` · requisito: `presidio`, `aree di accoglienza`, `valutazione delle esigenze`

### Verona — 296 pagine

- **`req_coordinamento`** — da giudicare, 47 pagine: 5, 9, 11, 24, 25, 30, 32, 42, 44, 48, 58, 64, 66, 67
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `anzian*` · requisito: `coc`, `servizi sociali`, `assistenza sociale`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 66
  - gruppo: `minor*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 6 pagine: 5, 9, 24, 47, 48, 98
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `minor*` · requisito: `privacy`, `dati sensibili`, `registro`, `banca dati`
- **`req_censimento_risorse`** — da giudicare, 5 pagine: 26, 27, 57, 58, 136
  - gruppo: `anzian*`, `vulnerabil*`, `autosufficien*`, `disabil*` · requisito: `albergo`, `case di riposo`, `rsa`, `strutture alberghiere`
- **`req_informazione_sul_piano`** — da giudicare, 21 pagine: 30, 32, 57, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `elettromedical*` · requisito: `scuole`, `sito web`, `app`, `segnaletica`
- **`req_piano_comunicazione`** — da giudicare, 28 pagine: 9, 33, 42, 44, 61, 67, 68, 69, 70, 71, 72, 73, 74, 75
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `elettromedical*` · requisito: `social`, `allertamento`, `numero verde`, `informazione alla popolazione`
- **`req_formazione_esercitazioni`** — da giudicare, 4 pagine: 9, 11, 48, 58
  - gruppo: `vulnerabil*`, `minor*`, `disabil*`, `elettromedical*` · requisito: `formazione`, `esercitazioni`, `addestramento`, `esercitazione`
- **`req_valutazione_necessita`** — da giudicare, 17 pagine: 24, 25, 32, 48, 58, 67, 70, 73, 74, 76, 77, 78, 79, 80
  - gruppo: `disabil*`, `autosufficien*`, `non autosufficien*`, `elettromedical*` · requisito: `presidio`, `assistente sociale`, `assistenti sociali`, `esigenze immediate`

### Vibo-Valentia — 61 pagine

- **`req_coordinamento`** — da giudicare, 1 pagine: 53
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*` · requisito: `coc`, `centro operativo comunale`, `assistenza sociale`, `funzione di supporto`
- **`req_reti_supporto`** — ambiguo, 1 pagine: 40
  - gruppo: `vulnerabil*` · requisito: `prossimita`
- **`req_piano_comunicazione`** — ambiguo, 3 pagine: 40, 43, 51
  - gruppo: `vulnerabil*` · requisito: `allertamento`, `comunicazione in emergenza`, `informazione alla popolazione`
- **`req_formazione_esercitazioni`** — da giudicare, 1 pagine: 5
  - gruppo: `minor*` · requisito: `formazione`, `esercitazioni`
- **`req_valutazione_necessita`** — da giudicare, 1 pagine: 53
  - gruppo: `vulnerabil*`, `autosufficien*`, `non autosufficien*` · requisito: `presidio`, `aree di accoglienza`

### Vicenza — 131 pagine

- **`req_coordinamento`** — da giudicare, 11 pagine: 4, 9, 26, 27, 35, 42, 45, 47, 50, 60, 70
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `anzian*` · requisito: `coc`, `centro operativo comunale`, `servizi sociali`, `medici di medicina generale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 42
  - gruppo: `autosufficien*`, `non autosufficien*` · requisito: `prossimita`, `vicinato`
- **`req_dati`** — da giudicare, 4 pagine: 4, 9, 27, 50
  - gruppo: `autosufficien*`, `non autosufficien*`, `disabil*`, `elettromedical*` · requisito: `registro`, `dati personali`, `dati sensibili`, `privacy`
- **`req_censimento_risorse`** — da giudicare, 3 pagine: 59, 60, 63
  - gruppo: `anzian*`, `autosufficien*`, `disabil*`, `non autosufficien*` · requisito: `strutture alberghiere`, `case di riposo`, `automezzi attrezzati`, `strutture sociosanitarie`
- **`req_informazione_sul_piano`** — da giudicare, 6 pagine: 9, 35, 42, 47, 59, 63
  - gruppo: `disabil*`, `anzian*`, `elettromedical*`, `autosufficien*` · requisito: `scuole`, `sito web`, `segnaletica`, `app`
- **`req_piano_comunicazione`** — da giudicare, 4 pagine: 9, 42, 45, 47
  - gruppo: `autosufficien*`, `non autosufficien*`, `vulnerabil*`, `disabil*` · requisito: `allertamento`, `sms`, `numero verde`, `social`
- **`req_formazione_esercitazioni`** — da giudicare, 2 pagine: 50, 60
  - gruppo: `anzian*`, `ausil*` · requisito: `formazione`, `esercitazioni`, `esercitazione`, `addestramento`
- **`req_valutazione_necessita`** — da giudicare, 4 pagine: 27, 35, 50, 60
  - gruppo: `disabil*`, `anzian*`, `vulnerabil*`, `autosufficien*` · requisito: `presidio`, `presidio sanitario`, `assistenza domiciliare`, `esigenze immediate`

### Viterbo — 181 pagine

- **`req_coordinamento`** — da giudicare, 8 pagine: 4, 5, 6, 20, 50, 54, 59, 70
  - gruppo: `minor*`, `autosufficien*`, `non autosufficien*`, `anzian*` · requisito: `assistenza sociale`, `coc`, `funzione di supporto`, `centro operativo comunale`
- **`req_reti_supporto`** — da giudicare, 1 pagine: 15
  - gruppo: `minor*`, `fragil*` · requisito: `prossimita`
- **`req_dati`** — da giudicare, 3 pagine: 20, 50, 54
  - gruppo: `autosufficien*`, `non autosufficien*`, `anzian*`, `disabil*` · requisito: `censimento della popolazione`
- **`req_informazione_sul_piano`** — da giudicare, 4 pagine: 4, 15, 32, 66
  - gruppo: `minor*`, `anzian*`, `diversamente abil*`, `handicap*` · requisito: `segnaletica`, `scuole`, `sito web`
- **`req_piano_comunicazione`** — da giudicare, 4 pagine: 4, 15, 32, 66
  - gruppo: `minor*`, `anzian*`, `diversamente abil*`, `handicap*` · requisito: `allertamento`, `informazione alla popolazione`, `informazione preventiva`, `numero verde`
- **`req_formazione_esercitazioni`** — da giudicare, 3 pagine: 4, 5, 24
  - gruppo: `minor*`, `vulnerabil*`, `sord*` · requisito: `formazione`, `corsi di formazione`, `esercitazioni`, `corso di formazione`
- **`req_valutazione_necessita`** — da giudicare, 2 pagine: 5, 59
  - gruppo: `minor*`, `autosufficien*`, `non autosufficien*` · requisito: `aree di accoglienza`, `presidio`, `valutazione delle esigenze`, `valutazione delle necessita`

---

## Le liste usate, perché sono lo strumento di misura

| etichetta | provenienza | motivo |
|---|---|---|
| `specifiche necessita` | decreto | 43 occorrenze della radice, 15 come formula piena «persone con specifiche necessità»: è il nome che l'atto dà al gruppo |
| `esigenze specifiche` | decreto | «esigenze» 11 volte |
| `specifiche esigenze` | decreto | variante della precedente |
| `disabil*` | decreto | 44 occorrenze; «persone con disabilità» 8 volte, che è la formula CRPD |
| `handicap*` | decreto | 2 occorrenze, fra cui «persone handicappate»: il §6.1-bis lo ammette come menzione e lo fa annotare come lessico |
| `invalid*` | decreto | 2 occorrenze |
| `fragilita sociale` | decreto | ⚠️ la clausola dell'art. 12 D.Lgs 1/2018 che il decreto cita in apertura e su cui poggia la misura. Risolve il punto che due codificatori indipendenti avevano segnalato come primo: `fragil*` nudo resta ambiguo, «fragilità sociale» no |
| `condizioni di fragilita` | decreto | stessa clausola, altra forma |
| `non autosufficien*` | decreto | 1 occorrenza, e la tassonomia dei bisogni elenca «autosufficienza / non autosufficienza» |
| `autosufficien*` | decreto | come sopra |
| `probabilita di autonomia` | decreto | §2.1.3: «persone esposte a condizioni di maggiore vulnerabilità, con minori probabilità di autonomia» |
| `ridotta autonomia` | pratica | forma corrente nei piani per la stessa condizione |
| `ridotta mobilita` | pratica | idem |
| `deambul*` | decreto | 1 occorrenza; «soggetti non deambulanti» è anche l'esempio che il §2.2 dà di «formula generica» |
| `intensita di sostegno` | decreto | §2.3: «capacità di accoglienza di persone con elevata e molto elevata intensità di sostegno». È il criterio con cui l'atto gradua il bisogno |
| `livello di sostegno` | decreto | §2.1.3: «con indicazione del livello di sostegno necessario» |
| `caregiver*` | decreto | ⚠️ 6 occorrenze in quattro disposizioni distinte. Il requisito `req_caregiver` è quindi fondato sull'atto, non sulla domanda di ricerca |
| `persona di supporto` | decreto | la tassonomia dei bisogni del §4 |
| `supporto familiare` | decreto | §2.1.3 |
| `rete di supporto` | decreto | 2 occorrenze; §2.1.3 |
| `sensorial*` | decreto | 7 occorrenze |
| `intellettiv*` | decreto | 6 occorrenze |
| `cognitiv*` | decreto | 3 occorrenze |
| `psichic*` | decreto | 2 occorrenze; la tassonomia elenca «intellettiva e psichica» |
| `motori*` | decreto | 4 occorrenze |
| `sord*` | decreto | 2 occorrenze |
| `ciech*` | decreto | 1 occorrenza |
| `elettromedical*` | decreto | 2 occorrenze; §4, fra le necessità della sistemazione alloggiativa |
| `minor*` | decreto | 1 occorrenza, più la decisione del §6.1-bis |
| `anzian*` | progetto | ⚠️ **ASSENTE DAL DECRETO.** Entra per decisione esplicita del §6.1-bis, che si appoggia al §5.3-bis: la tassonomia dell'atto è dichiarata aperta. È la voce più esposta a contestazione e va difesa nel paper, non nascosta |
| `ipovedent*` | pratica | standard; nei piani del corpus |
| `non vedent*` | pratica | standard |
| `ipoacus*` | pratica | standard |
| `non udent*` | pratica | standard |
| `allettat*` | pratica | attestato nel corpus: elenco degli allettati e dipendenti da dispositivi elettromedicali |
| `dializzat*` | pratica | attestato nel corpus in almeno due piani |
| `dialisi` | pratica | idem |
| `ossigenoterapia` | pratica | attestato nel corpus |
| `concentratore di ossigeno` | pratica | attestato nel corpus |
| `ventilatore invasivo` | pratica | attestato nel corpus |
| `salvavita` | pratica | apparecchiature salvavita |
| `autism*` | pratica | CRPD e pratica; assente dal decreto |
| `carrozzina` | pratica | pratica |
| `cane guida` | pratica | pratica; assente dal decreto |
| `ausil*` | pratica | pratica; assente dal decreto |

Più il lessico datato del §5.6, che il §6.1-bis ammette come menzione: `handicappat*`, `sordomut*`, `minorat*`, `invalidi`, `invalido`, `portatori di handicap`, `portatore di handicap`, `diversamente abil*`, `subnormal*`, `inabil*`.

Provenienza: **27 dal decreto**, 17 dalla pratica, 1 per decisione del progetto.

⚠️ **Ambigue, il codebook non decide:** `fragil*`, `vulnerabil*`.

**Escluse** (§6.1-bis, «sono tutti, quindi non sono nessuno») e quindi non cercate: `popolazione`, `cittadini`, `utenza`, `soggetti interessati`.

