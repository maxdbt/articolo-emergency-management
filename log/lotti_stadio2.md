# Lotti dello Stadio 2

Generato da `scripts/lotti.py`. Comuni ancora da codificare: **99** su 109 (già fatti: 10).

Raggruppamento **per regione**: i comuni della stessa regione condividono CMS, linee guida regionali e portale, quindi l'agente riusa il pattern imparato sui comuni successivi del lotto.

Lotti: **23** (max 5 comuni ciascuno). Esecuzione consigliata: 4-6 agenti Sonnet 5.5 in parallelo per ondata.

## Lotto 01 — Abruzzo (3 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 066049 | L'Aquila | L-Aquila | L'Aquila | 70,425 | 50-100k | no |
| 067041 | Teramo | Teramo | Teramo | 51,600 | 50-100k | no |
| 069022 | Chieti | Chieti | Chieti | 48,403 | <50k | no |

- **Portale regionale (Abruzzo):** no (linee guida D.G.R. 521/2018)

## Lotto 02 — Calabria (4 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 080063 | Reggio di Calabria | Reggio-di-Calabria | Reggio Calabria | 168,779 | 100-250k | si |
| 078045 | Cosenza | Cosenza | Cosenza | 63,240 | 50-100k | no |
| 101010 | Crotone | Crotone | Crotone | 58,372 | 50-100k | no |
| 102047 | Vibo Valentia | Vibo-Valentia | Vibo Valentia | 30,906 | <50k | no |

- **Portale regionale (Calabria):** no (linee guida D.G.R. 160/2025)

## Lotto 03 — Campania (5 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 063049 | Napoli | Napoli | Napoli | 909,013 | >250k | si |
| 065116 | Salerno | Salerno | Salerno | 126,000 | 100-250k | no |
| 064008 | Avellino | Avellino | Avellino | 51,975 | 50-100k | no |
| 062008 | Benevento | Benevento | Benevento | 55,712 | 50-100k | no |
| 061022 | Caserta | Caserta | Caserta | 72,793 | 50-100k | no |

- **Portale regionale (Campania):** da verificare — non spendere più di 2 chiamate

## Lotto 04 — Emilia-Romagna (5 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 038008 | Ferrara | Ferrara | Ferrara | 129,081 | 100-250k | no |
| 040012 | Forlì | Forli | Forlì-Cesena | 117,535 | 100-250k | no |
| 036023 | Modena | Modena | Modena | 184,074 | 100-250k | no |
| 034027 | Parma | Parma | Parma | 198,693 | 100-250k | no |
| 033032 | Piacenza | Piacenza | Piacenza | 103,406 | 100-250k | no |

- **Portale regionale (Emilia-Romagna):** no (solo piani regionali e provinciali)

## Lotto 05 — Emilia-Romagna (3 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 039014 | Ravenna | Ravenna | Ravenna | 156,340 | 100-250k | no |
| 035033 | Reggio nell'Emilia | Reggio-nell-Emilia | Reggio nell'Emilia | 172,284 | 100-250k | no |
| 099014 | Rimini | Rimini | Rimini | 150,333 | 100-250k | no |

- **Portale regionale (Emilia-Romagna):** no (solo piani regionali e provinciali)

## Lotto 06 — Friuli-Venezia Giulia (4 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 032006 | Trieste | Trieste | Trieste | 198,388 | 100-250k | no |
| 093033 | Pordenone | Pordenone | Pordenone | 52,314 | 50-100k | no |
| 030129 | Udine | Udine | Udine | 98,279 | 50-100k | no |
| 031007 | Gorizia | Gorizia | Gorizia | 33,620 | <50k | no |

- **Portale regionale (Friuli-Venezia Giulia):** da verificare — non spendere più di 2 chiamate

## Lotto 07 — Lazio (4 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 059011 | Latina | Latina | Latina | 127,796 | 100-250k | no |
| 056059 | Viterbo | Viterbo | Viterbo | 66,393 | 50-100k | no |
| 060038 | Frosinone | Frosinone | Frosinone | 43,015 | <50k | no |
| 057059 | Rieti | Rieti | Rieti | 45,083 | <50k | no |

- **Portale regionale (Lazio):** da verificare — non spendere più di 2 chiamate

## Lotto 08 — Liguria (4 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 010025 | Genova | Genova | Genova | 564,080 | >250k | si |
| 011015 | La Spezia | La-Spezia | La Spezia | 92,706 | 50-100k | no |
| 009056 | Savona | Savona | Savona | 58,581 | 50-100k | no |
| 008031 | Imperia | Imperia | Imperia | 42,580 | <50k | no |

- **Portale regionale (Liguria):** da verificare — non spendere più di 2 chiamate

## Lotto 09 — Lombardia (5 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 016024 | Bergamo | Bergamo | Bergamo | 120,389 | 100-250k | no |
| 017029 | Brescia | Brescia | Brescia | 199,853 | 100-250k | no |
| 108033 | Monza | Monza | Monza e della Brianza | 123,032 | 100-250k | no |
| 013075 | Como | Como | Como | 83,135 | 50-100k | no |
| 019036 | Cremona | Cremona | Cremona | 70,922 | 50-100k | no |

- **Portale regionale (Lombardia):** no (PPC online e riservato agli uffici tecnici)

## Lotto 10 — Lombardia (5 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 018110 | Pavia | Pavia | Pavia | 71,610 | 50-100k | no |
| 012133 | Varese | Varese | Varese | 78,992 | 50-100k | no |
| 097042 | Lecco | Lecco | Lecco | 47,233 | <50k | no |
| 098031 | Lodi | Lodi | Lodi | 45,357 | <50k | no |
| 020030 | Mantova | Mantova | Mantova | 49,607 | <50k | no |

- **Portale regionale (Lombardia):** no (PPC online e riservato agli uffici tecnici)

## Lotto 11 — Marche (5 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 042002 | Ancona | Ancona | Ancona | 99,533 | 50-100k | no |
| 041044 | Pesaro | Pesaro | Pesaro e Urbino | 95,266 | 50-100k | no |
| 044007 | Ascoli Piceno | Ascoli-Piceno | Ascoli Piceno | 45,277 | <50k | no |
| 109006 | Fermo | Fermo | Fermo | 35,727 | <50k | no |
| 043023 | Macerata | Macerata | Macerata | 40,585 | <50k | no |

- **Portale regionale (Marche):** SI - repository reale + linee guida sulla disabilita
- ⚠️ **Marche:** Provare PRIMA il repository regionale: regione.marche.it/portals/0/Protezione_Civile/Piani-Comunali/

## Lotto 12 — Piemonte (5 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 001272 | Torino | Torino | Torino | 853,196 | >250k | si |
| 003106 | Novara | Novara | Novara | 102,231 | 100-250k | no |
| 006003 | Alessandria | Alessandria | Alessandria | 92,522 | 50-100k | no |
| 005005 | Asti | Asti | Asti | 73,440 | 50-100k | no |
| 004078 | Cuneo | Cuneo | Cuneo | 55,751 | 50-100k | no |

- **Portale regionale (Piemonte):** da verificare — non spendere più di 2 chiamate

## Lotto 13 — Piemonte (3 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 096004 | Biella | Biella | Biella | 43,181 | <50k | no |
| 103072 | Verbania | Verbania | Verbano-Cusio-Ossola | 29,953 | <50k | no |
| 002158 | Vercelli | Vercelli | Vercelli | 45,951 | <50k | no |

- **Portale regionale (Piemonte):** da verificare — non spendere più di 2 chiamate

## Lotto 14 — Puglia (5 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 072006 | Bari | Bari | Bari | 315,831 | >250k | si |
| 071024 | Foggia | Foggia | Foggia | 145,198 | 100-250k | no |
| 073027 | Taranto | Taranto | Taranto | 186,011 | 100-250k | no |
| 110001 | Andria | Andria | Barletta-Andria-Trani | 96,750 | 50-100k | no |
| 110002 | Barletta | Barletta | Barletta-Andria-Trani | 92,191 | 50-100k | no |

- **Portale regionale (Puglia):** da verificare — non spendere più di 2 chiamate

## Lotto 15 — Puglia (3 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 074001 | Brindisi | Brindisi | Brindisi | 81,723 | 50-100k | no |
| 075035 | Lecce | Lecce | Lecce | 94,187 | 50-100k | no |
| 110009 | Trani | Trani | Barletta-Andria-Trani | 54,803 | 50-100k | no |

- **Portale regionale (Puglia):** da verificare — non spendere più di 2 chiamate

## Lotto 16 — Sardegna (4 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 092009 | Cagliari | Cagliari | Cagliari | 146,692 | 100-250k | si |
| 090064 | Sassari | Sassari | Sassari | 120,510 | 100-250k | no |
| 111009 | Carbonia | Carbonia | Sud Sardegna | 25,623 | <50k | no |
| 091051 | Nuoro | Nuoro | Nuoro | 33,054 | <50k | no |

- **Portale regionale (Sardegna):** no (portale orientato ad allerte)
- ⚠️ **Sardegna:** Template regionale sardo / Comunweb: allegati in /.galleries/doc-<sezione>/; provare sempre il sottodominio download.<dominio>, che sopravvive al rifacimento del sito

## Lotto 17 — Sicilia (5 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 087015 | Catania | Catania | Catania | 298,054 | >250k | si |
| 082053 | Palermo | Palermo | Palermo | 628,693 | >250k | si |
| 083048 | Messina | Messina | Messina | 217,033 | 100-250k | si |
| 089017 | Siracusa | Siracusa | Siracusa | 115,776 | 100-250k | no |
| 084001 | Agrigento | Agrigento | Agrigento | 55,252 | 50-100k | no |

- **Portale regionale (Sicilia):** da verificare — non spendere più di 2 chiamate

## Lotto 18 — Sicilia (4 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 085004 | Caltanissetta | Caltanissetta | Caltanissetta | 58,182 | 50-100k | no |
| 088009 | Ragusa | Ragusa | Ragusa | 73,878 | 50-100k | no |
| 081021 | Trapani | Trapani | Trapani | 54,949 | 50-100k | no |
| 086009 | Enna | Enna | Enna | 25,102 | <50k | no |

- **Portale regionale (Sicilia):** da verificare — non spendere più di 2 chiamate

## Lotto 19 — Toscana (5 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 048017 | Firenze | Firenze | Firenze | 361,705 | >250k | si |
| 049009 | Livorno | Livorno | Livorno | 153,154 | 100-250k | no |
| 100005 | Prato | Prato | Prato | 197,057 | 100-250k | no |
| 051002 | Arezzo | Arezzo | Arezzo | 96,479 | 50-100k | no |
| 053011 | Grosseto | Grosseto | Grosseto | 81,264 | 50-100k | no |

- **Portale regionale (Toscana):** da verificare — non spendere più di 2 chiamate

## Lotto 20 — Toscana (5 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 046017 | Lucca | Lucca | Lucca | 89,002 | 50-100k | no |
| 045010 | Massa | Massa | Massa-Carrara | 65,814 | 50-100k | no |
| 050026 | Pisa | Pisa | Pisa | 89,422 | 50-100k | no |
| 047014 | Pistoia | Pistoia | Pistoia | 88,889 | 50-100k | no |
| 052032 | Siena | Siena | Siena | 52,990 | 50-100k | no |

- **Portale regionale (Toscana):** da verificare — non spendere più di 2 chiamate

## Lotto 21 — Veneto (5 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 023091 | Verona | Verona | Verona | 255,039 | >250k | no |
| 028060 | Padova | Padova | Padova | 207,412 | 100-250k | no |
| 027042 | Venezia | Venezia | Venezia | 249,490 | 100-250k | si |
| 024116 | Vicenza | Vicenza | Vicenza | 110,468 | 100-250k | no |
| 026086 | Treviso | Treviso | Treviso | 85,652 | 50-100k | no |

- **Portale regionale (Veneto):** no (solo bandi e linee guida di conformita)
- ⚠️ **Veneto:** MyPortal 3: ogni URL restituisce lo stesso guscio SPA da ~13 KB, invisibile a fetch, motori e Wayback. SENZA la ricetta API del codebook §5 questi comuni verrebbero codificati `nr` PER ERRORE. Usare /build.js -> /myportal/<IPA>/api/content/slug/<slug>?resolveAttachments=true

## Lotto 22 — Basilicata + Molise + Trentino-Alto Adige/Südtirol (5 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 077014 | Matera | Matera | Matera | 59,628 | 50-100k | no |
| 076063 | Potenza | Potenza | Potenza | 63,864 | 50-100k | no |
| 070006 | Campobasso | Campobasso | Campobasso | 47,547 | <50k | no |
| 021008 | Bolzano | Bolzano | Bolzano/Bozen | 106,568 | 100-250k | no |
| 022205 | Trento | Trento | Trento | 118,640 | 100-250k | no |

- **Portale regionale (Basilicata):** da verificare — non spendere più di 2 chiamate
- **Portale regionale (Molise):** no (nessuna sezione Pianificazione)
- **Portale regionale (Trentino-Alto Adige/Südtirol):** da verificare — non spendere più di 2 chiamate

## Lotto 23 — Umbria + Valle d'Aosta/Vallée d'Aoste + Veneto (3 comuni)

| id_comune | comune | slug | provincia | abitanti | classe | CM |
|---|---|---|---|---|---|---|
| 055032 | Terni | Terni | Terni | 106,310 | 100-250k | no |
| 007003 | Aosta | Aosta | Valle d'Aosta/Vallée d'Aoste | 33,096 | <50k | no |
| 029041 | Rovigo | Rovigo | Rovigo | 49,922 | <50k | no |

- **Portale regionale (Umbria):** no
- **Portale regionale (Valle d'Aosta/Vallée d'Aoste):** da verificare — non spendere più di 2 chiamate
- **Portale regionale (Veneto):** no (solo bandi e linee guida di conformita)
- ⚠️ **Veneto:** MyPortal 3: ogni URL restituisce lo stesso guscio SPA da ~13 KB, invisibile a fetch, motori e Wayback. SENZA la ricetta API del codebook §5 questi comuni verrebbero codificati `nr` PER ERRORE. Usare /build.js -> /myportal/<IPA>/api/content/slug/<slug>?resolveAttachments=true

