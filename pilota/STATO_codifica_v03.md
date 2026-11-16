# Stato della codifica v0.3 — aggiornato al 16/11/2026

**Codificati: 57 su 109** in `pilota/materiali_v03/`, da Agrigento a Messina in ordine alfabetico
dei dossier. **Prossimo: Milano**, poi Modena, Monza, …

Esiti finora: E1 42 · E2 8 · E3 3 · E4 4.

## Ritmo e costi
- Un lotto da 3 comuni costa 175.000-300.000 token (60-100.000 a comune), più di quanto stimato
  dalla prova v0.2.
- Il 15/11 il budget di 30 € si è esaurito dopo 19 comuni; tre lotti sono caduti con HTTP 402
  perdendo solo il comune in corso. Il 16/11: 18 comuni (12 + 6), su decisione dell'utente.

## Prompt per gli agenti (dal 16/11)
Brief v0.3 con chiarimenti v0.3.1, 3 comuni per agente, al massimo 20 prelievi per comune,
`--max-testo` ≤ 3000, JSON scritto appena finito ciascun comune, **niente estrazione del testo dei
PDF con pypdf o simili** (un agente l'aveva fatto il 15/11 a Ferrara/Fermo/Enna: le codifiche non
sarebbero omogenee), script temporanei solo in `pilota/_tmp_<Comune>/`.

## Disomogeneità fra codificatori, da sciogliere con una regola prima dell'analisi
1. **Video Covid con LIS dichiarata**: Latina li ha sopra soglia (E1, altrimenti E3), L'Aquila
   sotto soglia. Stesso tipo di serie («il punto del Sindaco», 27 video con interprete).
2. **API interne dei siti** (REST, `++api++`): La Spezia l'ha interrogata via `pilota_preleva`
   e così ha trovato l'opuscolo; a Campobasso un altro agente si è astenuto. Se la si ammette,
   Campobasso (E4) va rifatto.
3. **pypdf sui PDF archiviati**: usato solo per Enna, Fermo, Ferrara.
4. **Tetto di 100 richieste del raccoglitore**: Lodi è codificato E3 benché il raccoglitore abbia
   esaurito il tetto su avvisi e notizie. Il tetto è un limite nostro (R11): E3 o E4?

## Dubbi ricorrenti (si aggiungono ai 5 della consegna)
- **Materiale noto da una testata**, non da un comunicato del comune (Carbonia, Cremona, Forlì,
  Gorizia): decide fra E1 ed E4 a Gorizia.
- **Opuscoli sul caldo** dei servizi sociali o ministeriali (Cremona, Enna, Forlì, Gorizia, Imperia).
- **Modello Municipium «Sei preparato?»** con testi DPC (Caltanissetta, Forlì, Imperia): trattato
  sempre come altro ente.
- **Portali di fornitori** (LibraRisk a Como, infoalert365 a Lecce) con contenuti generici.
- **Norme di comportamento dentro il piano** senza allegato distinto (Enna, Lecco).
- **Pagina dei soli colori di allerta**: E2 o E3.
- **Valori mancanti nello schema**: `n/a` per i sottotitoli dei PDF; autore intercomunale o
  coproduzione con ente; canale fax.
- **PDF che si apre ma non ha testo**: conta come «visto»? (Cosenza)

## Da vedere a mano
- Video LIS: Lucca (3 video «in LIS con sottotitoli» linkati dalle pagine di rischio, autore non accertato), Latina (27 Covid), L'Aquila (27 Covid), Lecco («VideoLIS - Emergenza Sordi»,
  servizio Telegram della Polizia Locale), oltre ad Ascoli Piceno già segnalato.
- Cosenza: la «Guida Protezione Civile» senza testo, linkata anche come «Relazione».
- Livorno: canale YouTube «Protezione Civile Comune di Livorno» non letto dal dossier; fax/SMS
  dichiarati «per i cittadini non udenti» (prima attenzione sensoriale dichiarata).
