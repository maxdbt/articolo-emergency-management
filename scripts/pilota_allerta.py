"""Sistemi di allertamento e di contatto: canali, titolarita' e accessibilita' dichiarata.

Uso: python -I scripts/pilota_allerta.py [--fuori pilota/RISULTATI_allerta.md]

Legge pilota/materiali_v034/*.json (campo `sistemi_allerta`, piu' `canali.C4_allertamento`) e
pilota/allerta_titolarita.json (le decisioni dell'utente, rivedibili) e scrive un file
GENERATO: non si modifica a mano. I JSON dei codificatori non si toccano: le decisioni si
applicano in memoria, come per le verifiche umane dei materiali.

PERCHE' QUESTO FILE ESISTE. Il codebook §2.5 esclude i sistemi di allertamento dai
«materiali» — non sono contenuti divulgativi derivati dal piano — e li manda in un campo
separato. Sono stati raccolti per tutti i 109 comuni e mai aggregati: in
pilota/RISULTATI_materiali_v034.md comparivano in una sola riga di controllo. Il canale di
allerta e' pero' lo strato che decide se una persona sorda riceva l'avviso, e un canale
testuale e' leggibile da una persona cieca con un lettore di schermo.

DECISIONI DELL'UTENTE, 07/12/2026 (protocollo materiali v0.3.5, registro in
pilota/REGISTRO_brief.md):
- v0.3.5-1 I canali vanno riportati, e si classificano per cio' che chiedono a chi riceve.
- v0.3.5-2 Attualita': un servizio vale se nessuna fonte ne dichiara la chiusura. I servizi
  nati come misura Covid si classificano a parte, per il controllo a vista dell'utente.
- v0.3.5-3 Un canale non digitale conta se e' dedicato all'emergenza.
- v0.3.5-4 Non conta chi scrive l'allerta ma che arrivi al cittadino: `canale_di` e
  `contenuto_di` sono due informazioni distinte, e il contenuto di altri enti si conserva.
  Un rinvio al portale di un altro ente (IT-alert compreso) non e' canale del comune, ma si
  censisce e si annota.
- v0.3.5-5 Il denominatore e' il comune su 109, con gli n.r. dichiarati a parte (R11).
- v0.3.5-7 Lo scopo di un sistema si codifica con quattro valori chiusi: allerta alla
  popolazione, richiesta di soccorso, assistenza e interpretariato, informazione di servizio.
  Esteso il 07/12 a TUTTI i sistemi («a me interessa sapere di tutti i canali, solo su 14 e'
  un'inferenza»): la codifica sta in pilota/allerta_scopo.json, una riga per sistema.
- v0.3.5-8 Dove l'evidenza non dice a che cosa serva il sistema, lo scopo vale
  `non determinabile`. Non si assegna «allerta alla popolazione» per difetto: sarebbe un dato
  nostro attribuito al comune (regola 4 del progetto, R11).
"""
import argparse
import collections
import io
import json
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent.parent / "pilota"
DIR = BASE / "materiali_v034"
DECISIONI = BASE / "allerta_titolarita.json"
SCOPI = BASE / "allerta_scopo.json"

ENUM = ["sms", "voce", "app", "email", "telegram", "sirena", "web"]
# Raggruppamento per quello che il canale chiede a chi lo riceve. E' una proprieta' del
# canale, non un giudizio sul comune.
TESTUALI = {"sms", "email", "telegram", "app", "web", "whatsapp"}
VOCALI = {"voce"}
ACUSTICI = {"sirena"}
# Altri enti nominati come fonte dell'allerta (per contenuto_di).
FONTE_ALTRUI = re.compile(
    r"region|arpa\b|arpae|arpat|centro funzional|lamma|minister|dipartiment|prefettur|"
    r"provincia|it[- ]?alert|cfd|cfr\b|anci", re.I)
INCERTI = ("blocc", "parzial", "non accertato", "non_accertato")

CAT = ["con canale testuale proprio",
       "solo vocale o acustico",
       "solo rinvii a canali di altri enti",
       "canali propri non registrati",
       "solo canali in entrata",
       "nessun sistema: zero documentato",
       "nessun sistema: n.r. (limite nostro)"]


def taglia(nome, n=64):
    """Nome accorciato all'ultima parola intera, perche' un elenco resti leggibile."""
    t = str(nome or "")
    if len(t) <= n:
        return t
    return t[:n].rsplit(" ", 1)[0] + "\u2026"


def dominio(url):
    m = re.match(r"https?://(?:www\.)?([^/]+)", str(url or ""))
    return m.group(1).lower() if m else ""


def stato_esplorazione(testo):
    t = (testo or "").strip().lower()
    if not t:
        return "non dichiarato"
    return "incerto" if any(s in t for s in INCERTI) else "esplorato"


def trova(regole, comune, nome):
    for r in regole:
        if r.get("comune") == comune and r.get("nome_contiene", "") in (nome or ""):
            return r
    return None


def classifica(comune, s, dec):
    """canale_di, contenuto_di, e le marche decise dall'utente."""
    nome = str(s.get("nome") or "")
    ov = trova(dec.get("override", []), comune, nome)
    if ov:
        canale, contenuto = ov["canale_di"], ov["contenuto_di"]
    else:
        altrui = dominio(s.get("url")) in set(dec.get("domini_altro_ente", []))
        canale = "altro_ente" if altrui else "comune"
        contenuto = "altro_ente" if (altrui or FONTE_ALTRUI.search(nome)) else "comune"
    fuori = trova(dec.get("fuori_perimetro", []), comune, nome)
    cov = trova(dec.get("covid", []), comune, nome)
    return {
        "canale_di": canale,
        "contenuto_di": contenuto,
        "fuori_perimetro": fuori is not None,
        "fuori_motivo": (fuori or {}).get("motivo"),
        "covid": cov.get("tipo") if cov else None,
        "scopo": None,  # riempito da allerta_scopo.json, per indice
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fuori", default=str(BASE / "RISULTATI_allerta.md"))
    arg = ap.parse_args()
    dec = json.load(io.open(str(DECISIONI), encoding="utf-8"))
    # v0.3.5-7/8: lo scopo di ciascuno dei 218 sistemi, una riga per sistema, con il nome
    # ripetuto perche' lo script si fermi se i dati cambiano sotto la codifica.
    sco = json.load(io.open(str(SCOPI), encoding="utf-8"))
    SC = {(r["comune"], r["indice"]): r for r in sco["codifica"]}

    comuni = []
    for p in sorted(DIR.glob("*.json")):
        d = json.load(io.open(str(p), encoding="utf-8"))
        nome_comune = d.get("comune", p.stem)
        sistemi = []
        for s in (d.get("sistemi_allerta") or []):
            if not isinstance(s, dict):
                continue
            s = dict(s)
            s["_c"] = classifica(nome_comune, s, dec)
            r = SC.get((nome_comune, len(sistemi)))
            if r is None:
                raise SystemExit("scopo non codificato: %s #%d (%s)"
                                 % (nome_comune, len(sistemi), s.get("nome")))
            if (r.get("nome") or "") != (s.get("nome") or ""):
                raise SystemExit("allerta_scopo.json non combacia piu' con i dati: %s #%d"
                                 % (nome_comune, len(sistemi)))
            s["_c"]["scopo"] = r["scopo"]
            s["_c"]["scopo_motivo"] = r.get("motivo")
            # v0.3.5-1: `canali` vuoto su un sistema del comune vale `web`, perche' sono
            # avvisi pubblicati su una pagina. Sui sistemi di altri enti non si inferisce.
            s["_web_inferito"] = False
            if not (s.get("canali") or []) and s["_c"]["canale_di"] == "comune":
                s["canali"] = ["web"]
                s["_web_inferito"] = True
            sistemi.append(s)
        comuni.append({"comune": nome_comune,
                       "c4": (d.get("canali") or {}).get("C4_allertamento", ""),
                       "sistemi": sistemi})

    righe = []
    w = righe.append
    tutti = [s for c in comuni for s in c["sistemi"]]
    uscita = [s for s in tutti if s.get("direzione") == "ente_cittadino"]
    entrata = [s for s in tutti if s.get("direzione") == "bidirezionale"]
    senza = [c for c in comuni if not c["sistemi"]]
    senza_zero = [c for c in senza if stato_esplorazione(c["c4"]) == "esplorato"]
    senza_nr = [c for c in senza if stato_esplorazione(c["c4"]) != "esplorato"]
    # Un record fuori perimetro non e' un sistema di allertamento: non si conta neppure fra i
    # `web` inferiti, altrimenti l'aggregato direbbe una cosa e la tabella per comune un'altra.
    inferiti = [s for s in tutti if s["_web_inferito"] and not s["_c"]["fuori_perimetro"]]
    fuori = [(c["comune"], s) for c in comuni for s in c["sistemi"] if s["_c"]["fuori_perimetro"]]

    w("# Sistemi di allertamento: canali, titolarita' e accessibilita' dichiarata\n")
    w("**GENERATO** da `scripts/pilota_allerta.py`: non si modifica a mano. Le decisioni "
      "dell'utente stanno in `pilota/allerta_titolarita.json`, rivedibile riga per riga; i JSON "
      "dei codificatori non sono toccati.\n")
    w("Protocollo materiali **v0.3.5** (decisioni del 07/12/2026, registro in "
      "`pilota/REGISTRO_brief.md`). Fonte: il campo `sistemi_allerta` dei 109 JSON in "
      "`pilota/materiali_v034/`.\n")
    w("**Le due informazioni che questo file tiene distinte.** `canale_di` dice **attraverso "
      "che cosa** l'allerta raggiunge il cittadino; `contenuto_di` dice **chi la scrive**. Un "
      "bollettino regionale ripubblicato su una pagina del comune e' canale del comune con "
      "contenuto di altro ente, e conta: quello che importa e' che l'allerta arrivi. Un rinvio "
      "al portale di un altro ente, IT-alert compreso, **non e' canale del comune**: si "
      "censisce e si annota, senza accreditarlo.\n")

    # ------------------------------------------------------------------ §1
    w("## 1. Il perimetro, prima di ogni cifra\n")
    w("| | n |")
    w("|---|---|")
    w("| Comuni capoluogo | 109 |")
    w("| Comuni con almeno un sistema registrato | **%d** |" % len([c for c in comuni if c["sistemi"]]))
    w("| Sistemi registrati | **%d** |" % len(tutti))
    w("| di cui in uscita (`ente_cittadino`) | %d |" % len(uscita))
    w("| di cui in entrata o bidirezionali | %d |" % len(entrata))
    w("| Sistemi in uscita che sono **canale del comune** | %d |"
      % len([s for s in uscita if s["_c"]["canale_di"] == "comune"]))
    w("| Sistemi in uscita che sono **rinvii a canali di altri enti** | %d |"
      % len([s for s in uscita if s["_c"]["canale_di"] == "altro_ente"]))
    w("| di cui con contenuto scritto da un altro ente | %d |"
      % len([s for s in uscita if s["_c"]["contenuto_di"] == "altro_ente"]))
    w("")
    w("**I %d comuni senza sistemi registrati non sono tutti uno zero** (R11): l'assenza vale "
      "come dato sul comune solo dove la ricerca del canale risulta conclusa.\n" % len(senza))
    w("- **ricerca conclusa, nessun sistema trovato — %d comuni:** %s."
      % (len(senza_zero), ", ".join(sorted(c["comune"] for c in senza_zero))))
    w("- **limite nostro, non un dato sul comune — %d comuni:** %s. Valgono «non rilevabile» e "
      "non entrano negli zeri."
      % (len(senza_nr), ", ".join("%s (%s)" % (c["comune"], (c["c4"] or "non dichiarato").strip()[:30])
                                  for c in sorted(senza_nr, key=lambda x: x["comune"]))))
    w("")
    w("`web` **inferito** su %d sistemi del comune che avevano `canali` vuoto (regola v0.3.5-1): "
      "sono avvisi pubblicati su una pagina. Sui sistemi di altri enti non si inferisce nulla.\n"
      % len(inferiti))

    # ------------------------------------------------------------------ §2
    w("## 2. I canali propri dell'allertamento in uscita, per comune\n")
    w("I canali sono l'unione dei sistemi **in uscita** che sono **canale del comune**. I rinvii "
      "ai portali di altri enti stanno nella colonna a parte, censiti e non accreditati. I canali "
      "in entrata (SOS verso la Polizia Locale) stanno in §4.\n")
    w("Legenda. **testuale** = sms, email, Telegram, app, web, WhatsApp: si legge, quindi lo usa "
      "una persona sorda, e lo usa una persona cieca con un lettore di schermo o la sintesi vocale "
      "del telefono. **vocale** = chiamata: lo usa chi non vede, non chi non sente. **acustico** = "
      "sirena. `(web)` = inferito. «—» su un comune senza sistemi vuol dire zero documentato, "
      "«n.r.» un limite nostro.\n")
    w("| comune | canali propri | testuale | vocale | acustico | rinvii ad altri enti | contenuto di altri enti |")
    w("|---|---|---|---|---|---|---|")
    conta = collections.Counter()
    elenco = collections.defaultdict(list)
    for c in sorted(comuni, key=lambda x: x["comune"]):
        su = [s for s in c["sistemi"] if s.get("direzione") == "ente_cittadino"]
        propri = [s for s in su if s["_c"]["canale_di"] == "comune" and not s["_c"]["fuori_perimetro"]]
        altrui = [s for s in su if s["_c"]["canale_di"] == "altro_ente"]
        ch = set()
        inf = False
        for s in propri:
            ch |= set(s.get("canali") or [])
            inf = inf or s["_web_inferito"]
        cont_altrui = sum(1 for s in propri if s["_c"]["contenuto_di"] == "altro_ente")
        if not c["sistemi"]:
            cat = ("nessun sistema: zero documentato" if stato_esplorazione(c["c4"]) == "esplorato"
                   else "nessun sistema: n.r. (limite nostro)")
            seg = "—" if cat.endswith("documentato") else "n.r."
            w("| %s | %s | %s | %s | %s | — | — |" % (c["comune"], seg, seg, seg, seg))
        else:
            if not su:
                cat = "solo canali in entrata"
            elif not propri:
                cat = "solo rinvii a canali di altri enti"
            elif ch & TESTUALI:
                cat = "con canale testuale proprio"
            elif ch:
                cat = "solo vocale o acustico"
            else:
                cat = "canali propri non registrati"
            etich = ", ".join(sorted(ch)) or ("solo sistemi in entrata" if not su else
                                              "rinvii ad altri enti" if not propri else "non registrato")
            if inf:
                etich = etich.replace("web", "(web)")
            w("| %s | %s | %s | %s | %s | %s | %s |"
              % (c["comune"], etich,
                 "sì" if ch & TESTUALI else ("—" if ch else "?"),
                 "sì" if ch & VOCALI else ("—" if ch else "?"),
                 "sì" if ch & ACUSTICI else ("—" if ch else "?"),
                 len(altrui) or "—", cont_altrui or "—"))
        conta[cat] += 1
        elenco[cat].append(c["comune"])
    w("")
    if fuori:
        w("**%d record sono fuori perimetro**, cioe' restano censiti con il loro reperto ma non "
          "contano fra i canali, perche' non sono sistemi di allertamento. Non e' un «no» e non e' "
          "un n.r.: e' dire che l'oggetto non e' della specie che si sta misurando. Ogni esclusione "
          "e' una decisione dell'utente, motivata in `pilota/allerta_titolarita.json`.\n"
          % len(fuori))
        for com, s in sorted(fuori, key=lambda x: x[0]):
            w("- **%s** — %s: %s" % (com, taglia(s.get("nome"), 70),
                                     (s["_c"].get("fuori_motivo") or "motivo nel file"
                                      ).split("Nota sul peso")[0].strip()))
        w("")

    # ------------------------------------------------------------------ §3
    w("## 3. Aggregati, con il denominatore accanto\n")
    w("Il denominatore e' **il comune su 109** (regola v0.3.5-5): e' l'unita' della ricerca, ed e' "
      "quello usato nel resto del paper. Gli n.r. sono una riga a parte e **non** sono contati come "
      "«no», altrimenti un limite nostro diventerebbe un deficit del comune (R11).\n")
    w("| misura | comuni | su | quali |")
    w("|---|---|---|---|")
    for et in CAT:
        quali = ", ".join(sorted(elenco[et]))
        w("| %s | **%d** | 109 | %s |" % (et, conta[et], quali if 0 < conta[et] <= 20 else "—"))
    w("")
    assert sum(conta[e] for e in CAT) == len(comuni), "le categorie non coprono i 109 comuni"
    occ = collections.Counter()
    for s in tutti:
        for ch in (s.get("canali") or []):
            occ[ch] += 1
    w("Occorrenze di canale sui %d sistemi: un sistema puo' averne piu' di uno, quindi la somma "
      "(%d) supera il numero dei sistemi.\n" % (len(tutti), sum(occ.values())))
    w("| canale | sistemi |")
    w("|---|---|")
    for ch, n in occ.most_common():
        w("| %s%s | %d |" % (ch, "" if ch in ENUM else "  ⚠️ fuori dall'enumerazione del brief", n))
    w("")

    # ------------------------------------------------------------------ §4
    casi = [(c["comune"], s) for c in comuni for s in c["sistemi"]
            if s.get("attenzione_sensoriale") == "si" or s.get("attenzione_mobilita") == "si"]
    w("## 4. I casi di accessibilita' dichiarata: %d sistemi in %d comuni\n"
      % (len(casi), len({c for c, _ in casi})))
    w("**Elenco, non conteggio.** Epoca e solidita' delle fonti sono molto disuguali: alcune righe "
      "sono attestate solo dal fornitore del servizio, una e' un servizio nato nel Covid, una non "
      "e' dedicata all'emergenza. Con la regola v0.3.5-2 nessuna risulta chiusa, quindi il filtro "
      "e' il controllo a vista dell'utente.\n")
    w("| comune | servizio | scopo | direzione | canali | canale di | sensoriale | mobilita' | note |")
    w("|---|---|---|---|---|---|---|---|---|")
    for com, s in sorted(casi, key=lambda x: (x[0], str(x[1].get("nome")))):
        cc = s["_c"]
        note = []
        if cc["fuori_perimetro"]:
            note.append("fuori perimetro: non dedicata all'emergenza")
        if cc["covid"] == "solo_covid":
            note.append("servizio Covid, da verificare a mano")
        if cc["covid"] == "attestato_in_epoca_covid":
            note.append("attestato in epoca Covid, servizio ordinario")
        w("| %s | %s | %s | %s | %s | %s | %s | %s | %s |"
          % (com, str(s.get("nome") or "").replace("|", "/")[:80], cc["scopo"] or "—",
             s.get("direzione"), ", ".join(s.get("canali") or []) or "non registrato",
             cc["canale_di"], s.get("attenzione_sensoriale"), s.get("attenzione_mobilita"),
             "; ".join(note) or "—"))
    w("")
    w("### L'evidenza di ciascun caso, alla lettera\n")
    for com, s in sorted(casi, key=lambda x: (x[0], str(x[1].get("nome")))):
        w("**%s — %s**  " % (com, str(s.get("nome") or "")))
        w("`%s`  " % (s.get("url") or "nessun indirizzo registrato"))
        w("%s\n" % (str(s.get("evidenza") or "").replace("\n", " ") or "nessuna evidenza registrata"))

    # ------------------------------------------------------------------ §5 Covid
    cov = [(c["comune"], s) for c in comuni for s in c["sistemi"] if s["_c"]["covid"]]
    w("## 5. Da verificare a mano: i servizi legati al Covid\n")
    w("Regola v0.3.5-2: nessuna fonte dichiara chiuso alcun servizio, quindi tutti risultano in "
      "essere. Qui sono separati i servizi **nati come misura pandemica** da quelli ordinari solo "
      "**attestati** in quell'epoca. Il verdetto dell'utente andra' registrato come per le "
      "verifiche umane dei materiali.\n")
    w("| comune | servizio | tipo | fonte |")
    w("|---|---|---|---|")
    for com, s in sorted(cov, key=lambda x: (x[1]["_c"]["covid"], x[0])):
        w("| %s | %s | %s | %s |"
          % (com, str(s.get("nome") or "")[:70], s["_c"]["covid"],
             str(s.get("evidenza") or "")[:120].replace("|", "/")))
    w("")

    # ------------------------------------------------------------------ §6 scopi
    # Controllo incrociato: i 14 casi decisi in allerta_titolarita.json devono coincidere con
    # la codifica estesa. Se divergono e' un difetto, non una sfumatura: ci si ferma.
    for v in dec.get("scopo", []):
        tro = [x for c in comuni for x in c["sistemi"]
               if c["comune"] == v["comune"] and v["nome_contiene"] in str(x.get("nome") or "")]
        if len(tro) == 1 and tro[0]["_c"]["scopo"] != v["scopo"]:
            raise SystemExit("scopo discordante su %s: %s vs %s"
                             % (v["comune"], tro[0]["_c"]["scopo"], v["scopo"]))

    ORD = ["allerta alla popolazione", "richiesta di soccorso",
           "assistenza e interpretariato", "informazione di servizio", "non determinabile"]
    cs = collections.Counter(x["_c"]["scopo"] for x in tutti)
    acc = {id(x) for _, x in casi}

    def quanti(k, solo_acc=False):
        return len([x for x in tutti if x["_c"]["scopo"] == k
                    and (not solo_acc or id(x) in acc)])

    w("## 6. A che cosa serve ciascun sistema (v0.3.5-7, tutti i %d)\n" % len(tutti))
    w("Lo scopo e' letto da nome ed evidenza di ogni record: la codifica sta in "
      "`pilota/allerta_scopo.json`, una riga per sistema, rivedibile. **`direzione` non basta**: "
      "dice chi parla a chi, non se il canale serva ad avvisare la popolazione o a chiedere "
      "soccorso. L'ultima colonna incrocia lo scopo con i %d casi di accessibilita' dichiarata "
      "di §4.\n" % len(casi))
    w("| scopo | sistemi | su %d | di cui con accessibilita' dichiarata |" % len(tutti))
    w("|---|---|---|---|")
    for k in ORD:
        w("| %s | %d | %.0f%% | %d |"
          % (k, cs.get(k, 0), 100.0 * cs.get(k, 0) / len(tutti), quanti(k, True)))
    w("")
    w("**Il reperto.** I sistemi che avvisano la popolazione sono %d, quelli con cui il cittadino "
      "chiede soccorso %d. Ma fra i primi solo %d dichiarano un'attenzione sensoriale o motoria, "
      "fra i secondi %d. Il canale accessibile, dove c'e', e' quasi sempre quello per **chiedere "
      "aiuto**, non quello per **essere avvisati**: l'accessibilita' e' arrivata al centralino "
      "della Polizia Locale, non al sistema di allerta.\n"
      % (cs.get(ORD[0], 0), cs.get(ORD[1], 0), quanti(ORD[0], True), quanti(ORD[1], True)))
    for k in ORD[1:]:
        el = [(c["comune"], x) for c in comuni for x in c["sistemi"]
              if x["_c"]["scopo"] == k]
        w("**%s (%d)**  " % (k, len(el)))
        w("%s\n" % "; ".join("%s — %s" % (c, taglia(x.get("nome")))
                             for c, x in sorted(el, key=lambda y: y[0])))
    w("**I %d `non determinabile` che restano sono un limite della nostra evidenza, non "
      "un'assenza di scopo del comune.** L'08/12 l'utente ha rifiutato sia il valore piu' "
      "probabile sia lo zero («entrambe le scelte portano a dare un dato inesatto, vanno "
      "verificate», regola v0.3.5-10). Dei 17 iniziali, **10 risolti l'08/12** guardando la fonte "
      "dove `robots.txt` lo permette (7 anteprime pubbliche di canali Telegram, la guida del "
      "fornitore per Benevento, la pagina comunale per Bergamo, l'archivio delle notifiche push "
      "per Enna) e **5 risolti l'11/12 dalla verifica umana** dell'utente sui canali che "
      "escludono per nome `ClaudeBot` e che quindi una persona deve guardare al nostro posto. "
      "Ogni riga risolta porta in `pilota/allerta_scopo.json` la fonte, la data e la citazione. "
      "I due che restano non si risolvono guardando, e uno dei due non e' piu' nel perimetro: il "
      "canale di **Taranto** non mostra lo "
      "storico degli aggiornamenti, e l'indirizzo registrato di **Alessandria** risponde 404 "
      "perche' il sito e' stato rifatto. La verifica umana trova il sito nuovo, con il piano e "
      "delle schede informative, e nessun servizio di avviso: il 404 e' dunque ruggine di "
      "collegamento nostra e non un'assenza del comune (R11), e cio' che la pagina porta e' "
      "documentazione, non un canale: **il 17/12 l'utente lo ha portato fuori perimetro** (§2), "
      "e il canale che perde era comunque un `web` inferito da noi, non osservato. "
      "Quindi fra i sistemi che restano nel perimetro l'unico scopo ignoto e' quello di Taranto.\n"
      % cs.get("non determinabile", 0))

    # ------------------------------------------------------------------ §7 limiti
    sens = collections.Counter(s.get("attenzione_sensoriale") for s in tutti)
    mob = collections.Counter(s.get("attenzione_mobilita") for s in tutti)
    w("## 7. Limiti dello strumento su questo campo\n")
    w("1. **`attenzione_sensoriale` registra cio' che il comune DICHIARA, non l'usabilita' di "
      "fatto.** Un SMS di allerta lo legge una persona sorda, e una persona cieca con un lettore "
      "di schermo, che il comune lo dica o no. Un `no` vuol dire «nessuna previsione dichiarata», "
      "non «servizio inaccessibile». Sui %d sistemi — sensoriale: %s; mobilita': %s. I "
      "`non_accertato` non sono dei `no`." % (len(tutti), dict(sens), dict(mob)))
    w("2. **Nessun campo per la data o per «e' ancora attivo».** Gli artefatti hanno "
      "`emergenza_sanitaria`; i sistemi di allertamento no. L'epoca vive solo come prosa dentro "
      "`evidenza`: per questo il Covid e' stato classificato a mano (§5) e i casi di §4 sono un "
      "elenco. Aggiungere i campi allo schema e' il passo successivo.")
    w("3. **`canale_di` si decide dal dominio dell'indirizzo**, che e' un fatto; le eccezioni che "
      "il dominio non cattura sono negli `override` del file delle decisioni, con il motivo. Per "
      "quattro sistemi l'indirizzo registrato e' un articolo di stampa, cioe' la fonte "
      "dell'evidenza e non il canale (Brindisi, Livorno, Palermo, Sassari): il canale resta del "
      "comune perche' il servizio e' suo.")
    w("4. **`contenuto_di` e' una lettura del testo del record** (i nomi degli enti citati come "
      "fonte dell'allerta), non un campo raccolto: va riletto se diventa una cifra del paper.")
    w("5. **Due valori di canale fuori dall'enumerazione del brief**, e "
      "`scripts/pilota_valida_v034.py` non controlla i valori di `canali`: passano senza difetto "
      "`postazione con interprete LIS` (Roma) e `whatsapp` (Rimini).")
    w("6. **Un'etichetta di canale e' un artefatto dell'enumerazione:** il servizio Covid di "
      "Livorno e' registrato `sms` perche' «videochiamata» non era previsto, come annota il "
      "codificatore stesso.")
    w("7. **Lo scopo (§6) e' una lettura del nome e dell'evidenza di ogni record, non un campo "
      "raccolto.** Copre tutti i %d sistemi, ma %d restano `non determinabile` perche' la fonte "
      "non dice a che cosa servano. Nei sistemi con due funzioni e' codificata la prevalente, con "
      "il motivo nel file delle decisioni: AllertaMi di Sassari riceve gli avvisi e ha un SOS, "
      "COapp di Vicenza notifica e raccoglie segnalazioni. I sistemi della qualita' dell'aria "
      "valgono «informazione di servizio» perche' comunicano misure e restrizioni, non un rischio "
      "per l'incolumita' (regola v0.3.4-4): e' una scelta di confine, e va riletta se diventa una "
      "cifra del paper." % (len(tutti), cs.get("non determinabile", 0)))
    w("")

    io.open(arg.fuori, "w", encoding="utf-8", newline="\n").write("\n".join(righe) + "\n")
    print("Scritto: %s" % arg.fuori)
    print("109 comuni, %d sistemi (%d in uscita di cui %d canale del comune), %d casi in %d comuni, "
          "%d `web` inferiti"
          % (len(tutti), len(uscita),
             len([s for s in uscita if s["_c"]["canale_di"] == "comune"]),
             len(casi), len({c for c, _ in casi}), len(inferiti)))


if __name__ == "__main__":
    main()
