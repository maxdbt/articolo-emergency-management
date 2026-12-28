# Materiali comunicativi alla v0.3.4: risultati

**GENERATO** da `scripts/pilota_risultati_v034.py`: non si modifica a mano.

Comuni con la codifica v0.3.4: **109 su 109**.

## Esiti

| esito | comuni |
|---|---|
| E1_sopra_soglia | 104 |
| E2_solo_sotto_soglia | 2 |
| E3_assenza_documentata | 2 |
| E4_non_verificabile | 1 |

**Esiti cambiati rispetto alla v0.3.3: 8.** Agrigento E3→E1, Andria E2→E1, Benevento E2→E1, Campobasso E4→E3, Frosinone E2→E1, Novara E4→E1, Pavia E4→E3, Vibo Valentia E4→E1

- E2: Isernia, Treviso
- E3: Campobasso, Pavia
- E4: Potenza

## Artefatti sopra soglia

Totale **809** (un artefatto può essere una serie: `n_elementi`).

| autore | artefatti |
|---|---|
| comune | 398 |
| altro_ente | 330 |
| coproduzione_ente | 61 |
| intercomunale | 8 |
| associazione | 7 |
| coproduzione_associazione | 5 |

- Comuni con almeno un materiale **proprio** sopra soglia: **101**.
- Comuni con materiali sopra soglia **solo di altri enti**: **3** (Barletta, Novara, Verbania).
- Comuni con almeno un'ordinanza sopra soglia (v0.3.4-7): **67**.
- Comuni con un materiale proprio senza testo estraibile: **22** (Agrigento, Arezzo, Avellino, Cosenza, Forlì, Genova, Imperia, Lucca, Matera, Oristano, Padova, Perugia, Pesaro, Ragusa, Ravenna, Reggio di Calabria, Rieti, Salerno, Sassari, Savona, Terni, Viterbo).
- Comuni con un materiale proprio che **nomina la disabilità**: **24**.
- Comuni con un materiale **rivolto alle persone con disabilità**: **11** (Ascoli Piceno, Bologna, Cagliari, Fermo, Lecco, Lucca, Monza, Padova, Ragusa, Trento, Viterbo).

## La campagna «Io non rischio»

**Regola di appaiamento, dichiarata perché sia contestabile.** Un artefatto sopra soglia appartiene alla campagna se «io non rischio» o «iononrischio» compare in uno dei campi che *descrivono il materiale* — `titolo`, `url`, `ente`, `provenienza`, `evidenza` — e **non** nelle motivazioni, dove la campagna compare anche come rinvio indiretto (il sito del Dipartimento «che contiene» Io non rischio: Caltanissetta, Ragusa) o come ipotesi (Biella: «potrebbe essere materiale Io non rischio»). Chi la **adatta** ha un artefatto della campagna di autore proprio; chi la **linka** ce l'ha di altri enti.

A questi si aggiungono **2** comuni verificati a mano, il cui materiale proprio dichiara la matrice della campagna solo nella motivazione e che il regex non prende: **Arezzo**, pagine di rischio che ricalcano in larga parte i testi di Io non rischio; **Bari**, opuscolo «Bari non rischia», detto parte della campagna nazionale.

- Artefatti della campagna sopra soglia: **67**.
- Comuni in cui la campagna è presente (linkata o adattata): **39**.
- Comuni che la **linkano**: **37**.
- Comuni che la **adattano** con un materiale proprio: **8** (Arezzo, Bari, Lecco, Livorno, Monza, Napoli, Pordenone, Ragusa).
- Comuni che fanno **entrambe** le cose: **6** (Arezzo, Bari, Livorno, Monza, Napoli, Pordenone).

## Formati accessibili: numero di comuni

Per ogni cella: comuni con almeno un artefatto sopra soglia nel formato. «Visto» esclude i `dichiarato`; «senza Covid» esclude `emergenza_sanitaria: true`.

| formato | proprio, visto | proprio, visto o dichiarato | proprio, visto, senza Covid | solo altri enti, visto o dichiarato |
|---|---|---|---|---|
| LIS | 8 | 12 | 4 | 12 |
| sottotitoli (impressi o traccia del comune) | 2 | 3 | 2 | 3 |
| easy-to-read | 0 | 0 | 0 | 0 |
| CAA | 0 | 0 | 0 | 6 |
| braille o audio | 0 | 0 | 0 | 0 |
| audiodescrizione | 0 | 1 | 0 | 1 |

**LIS**: proprio e visto: Ancona, Bologna, Cagliari, Latina, Lecco, Padova, Trento, Viterbo; proprio solo dichiarato: Ascoli Piceno, Genova, Oristano, Ragusa; proprio e visto senza Covid: Cagliari, Lecco, Trento, Viterbo; solo da altri enti: Brescia, Carbonia, Enna, Fermo, Lucca, Massa, Modena, Reggio nell'Emilia, Sassari, Siracusa, Taranto, Terni.

**sottotitoli (impressi o traccia del comune)**: proprio e visto: Lecco, Trento; proprio solo dichiarato: Viterbo; proprio e visto senza Covid: Lecco, Trento; solo da altri enti: Lucca, Massa, Reggio nell'Emilia.

**CAA**: proprio e visto: nessuno; proprio solo dichiarato: nessuno; proprio e visto senza Covid: nessuno; solo da altri enti: Avellino, Pescara, Piacenza, Pisa, Rimini, Verona.

**audiodescrizione**: proprio e visto: nessuno; proprio solo dichiarato: Genova; proprio e visto senza Covid: nessuno; solo da altri enti: Reggio nell'Emilia.

## E1 che poggiano solo su audiovisivi di crisi o Covid

4: Belluno, Rovigo, Varese, Vercelli.

## Controlli

- Sistemi di allerta con `canali: []`, da portare a `web` (v0.3.4.1): 27.
- Voci da verificare a mano: **539**, in 109 comuni.
- Dubbi dei revisori: 583.
- Limite noto: `raggiungibilita: verificata` è stata usata anche per link non aperti (lo schema non ha un valore «non provato»): il campo non prova che un link funzioni.

## Verifiche a vista applicate

16 correzioni dai file VERIFICA_UMANA: prevalgono sulla codifica, mentre i JSON dei revisori restano invariati.

- Trento, «Il Piano di protezione civile comunale in Lingua d»: fmt_sottotitoli non_accertato → impressi. Fonte: VERIFICA_UMANA.md, 31/10: interprete LIS e sottotitoli impressi nel video all'origine
- Cagliari, «LIS Tutorial. Come registrarsi al servizio SMS All»: fmt_sottotitoli non_accertato → no. Fonte: VERIFICA_UMANA.md, 31/10: LIS confermata; sottotitoli automatici di YouTube, non del comune
- Lecco, «VideoLIS - Emergenza Sordi»: fmt_sottotitoli non_accertato → impressi. Fonte: VERIFICA_UMANA_v03.md §C, 19/11: LIS e sottotitoli impressi
- Latina, «Emergenza Covid-19, il punto del Sindaco (serie, i»: fmt_sottotitoli non_accertato → no. Fonte: VERIFICA_UMANA_v03.md §C, 19/11: LIS confermata, nessun sottotitolo impresso
- Latina, «Emergenza Covid-19, il punto del Sindaco (serie, i»: fmt_sottotitoli non_accertato → no. Fonte: VERIFICA_UMANA_v03.md §C, 19/11: LIS confermata, nessun sottotitolo impresso
- L'Aquila, «Emergenza Coronavirus: conferenze stampa del Sinda»: fmt_sottotitoli non_accertato → no. Fonte: VERIFICA_UMANA_v03.md §C, 19/11: LIS confermata, nessun sottotitolo
- Padova, «Comportamenti da seguire contro il Coronavirus nel»: fmt_sottotitoli non_accertato → no. Fonte: VERIFICA_UMANA_v03.md §C, 19/11: LIS confermata, nessun sottotitolo, video senza audio
- Lucca, «Video sui rischi alluvione, terremoto, incendio bo»: fmt_lis dichiarato → si. Fonte: VERIFICA_UMANA_v03.md §C, 19/11: i 3 video Io non rischio (alluvione, terremoto, incendio) sono in LIS, senza sottotitoli impressi
- Lucca, «Video sui rischi alluvione, terremoto, incendio bo»: fmt_sottotitoli dichiarato → no. Fonte: VERIFICA_UMANA_v03.md §C, 19/11: i 3 video Io non rischio (alluvione, terremoto, incendio) sono in LIS, senza sottotitoli impressi
- Massa, «IT-alert: che cos'è e come funziona (Versione LIS)»: fmt_sottotitoli non_accertato → no. Fonte: VERIFICA_UMANA_v03.md §C, 19/11: LIS confermata, nessun sottotitolo impresso
- L'Aquila: aggiunto «Cosa fare in caso di emergenza - Informazioni sulle attività con pericolo di incidente rilevante (INFN-LNGS), in italiano e in inglese». Fonte: recupero dell'utente del 04/12/2026: la pagina comunale «Rischio di Incidente Rilevante - INFN (L'Aquila)» (Ufficio Protezione Civile) mette a disposizione l'informativa Seveso dei Laboratori del Gran Sasso, in italiano (DEPLIA_4) e in inglese (DEPLIA_1). La v0.3.4 non l'aveva
- Novara: aggiunto «Protezione civile in famiglia (vademecum del Dipartimento della Protezione Civile)». Fonte: recupero dell'utente del 04/12/2026 dal sito del Comune di Novara, che e' escluso da robots.txt per il nostro strumento (per questo la v0.3.4 dava E4, limite nostro). I file sono in recupero_manuale/Novara/
- Novara: aggiunto «Campagna anti-incendi boschivi 2026: DD Regione Piemonte 1300/A1821A/2026, stato di massima pericolosita' dall'08/07/2026». Fonte: recupero dell'utente del 04/12/2026 dal sito del Comune di Novara, che e' escluso da robots.txt per il nostro strumento (per questo la v0.3.4 dava E4, limite nostro). I file sono in recupero_manuale/Novara/
- Pavia: esito E4 → E3. Fonte: decisione dell'utente del 28/12/2026: sul sito del comune c'è il piano e il suo allegato, nessun prodotto rivolto ai cittadini. Non E4: l'esclusione nominale in robots.txt è stata superata dalla verifica a mano dell'utente (19/11), quindi lo zero è constatato e non è un limite nostro (R11). Stesso caso di Campobasso.
- Campobasso: esito E4 → E3. Fonte: VERIFICA_UMANA_v03.md §B e §D, 19/11: sezione di protezione civile vista dall'utente, contiene solo il piano, non rivolto ai cittadini
- Novara: esito E4 → E1. Fonte: conseguenza dei due artefatti aggiunti sopra: entrambi di altri enti, messi a disposizione dal Comune (v0.3.4.2)

**Non applicate, e perché:**

- Livorno: Il video «io non rischio 2020 in LIS» e' in LIS (19/11) ma nessuna pagina del comune lo linka: per la regola resta in altri_enti_accessibili e non conta. La v0.3.4 e' gia' cosi'.
- Cagliari: «Come chiedere aiuto» (numeri solo per immagine, senza LIS) e' uno degli otto tutorial: la verifica riguarda un solo video e non si estende alla serie.
- Ascoli Piceno: Link Vimeo rotto (19/11): la LIS resta non confermata, e la v0.3.4 la registra gia' come dichiarato.
- Nuoro: Il 19/11 la sezione attuale conteneva solo il piano (E3), ma le revisioni v0.3.3 e v0.3.4 hanno trovato altri materiali con regole nuove (link ad altri enti, ordinanze). La verifica non li smentisce: resta l'esito della v0.3.4.
- Belluno: Il PPT visto il 19/11 e' sotto soglia, ma l'E1 della v0.3.4 poggia su altri artefatti (audiovisivi di crisi): nessun contrasto.
- Roma, Torino, Potenza, Treviso, Vercelli, Vibo Valentia, Varese, Siena, Viterbo, Ragusa: Parte 2 della verifica (VERIFICA_UMANA_v03_parte2.md) non ancora compilata.
- Pavia: L'«Elaborato 4 - Norme di comportamento per la popolazione» (feb. 2025, media/3743) NON è un materiale comunicativo: è un pezzo del piano che il comune reputa di pubblicare. Decisione dell'utente del 28/12/2026, che conferma il §4 del codebook (falso positivo: l'allegato «informazione alla popolazione» interno al piano). La v0.3.4.2 lo aveva aggiunto il 19/11 leggendolo come documento a sé proposto ai cittadini: era la lettura sbagliata, e l'artefatto esce dal censimento.

**Esiti della sola codifica dei revisori, prima delle verifiche:** E1 103 · E2 2 · E3 0 · E4 4

