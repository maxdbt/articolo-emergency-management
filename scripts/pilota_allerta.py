"""Sistemi di allertamento e di contatto: canali e casi di accessibilita' dichiarata.

Uso: python -I scripts/pilota_allerta.py [--fuori pilota/RISULTATI_allerta.md]

Legge pilota/materiali_v034/*.json (campo `sistemi_allerta`, piu' `canali.C4_allertamento`)
e scrive un file GENERATO: non si modifica a mano.

PERCHE' QUESTO FILE ESISTE. Il codebook §2.5 esclude i sistemi di allertamento dai
«materiali» — non sono contenuti divulgativi derivati dal piano — e li manda in un campo
separato. Sono stati raccolti per tutti i 109 comuni e mai aggregati: in
pilota/RISULTATI_materiali_v034.md compaiono in una sola riga di controllo. Il canale di
allerta e' pero' lo strato che decide se una persona sorda riceva l'avviso, e un canale
testuale e' leggibile da una persona cieca con un lettore di schermo: va riportato.

CHE COSA QUESTO SCRIPT NON FA, DI PROPOSITO. Non applica nessun criterio di attualita' e non
esclude i canali non digitali: sono decisioni dell'utente, non ancora prese (05-07/12/2026).
Percio' qui non si contano i casi di accessibilita' dichiarata: si elencano, con l'evidenza
alla lettera e l'indirizzo, perche' siano giudicabili uno per uno. Quando i criteri saranno
fissati andranno a registro come cambio di regola del protocollo dei materiali (quinta regola
del progetto), e allora questo script potra' derivarne un conteggio.

R11. L'assenza di sistemi registrati non e' sempre un dato sul comune: dove
`canali.C4_allertamento` dice «bloccato», «parziale» o «non accertato» e' un limite nostro, e
va dichiarato come tale invece di diventare uno zero.
"""
import argparse
import collections
import io
import json
import pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent / "pilota"
DIR = BASE / "materiali_v034"

# Enumerazione dei canali prevista dal brief v0.3 (pilota/BRIEF_v0.3.md).
ENUM = ["sms", "voce", "app", "email", "telegram", "sirena", "web"]
# Raggruppamento per quello che il canale richiede a chi lo riceve. Non e' un giudizio sul
# comune: e' una proprieta' del canale.
TESTUALI = {"sms", "email", "telegram", "app", "web", "whatsapp"}
VOCALI = {"voce"}
ACUSTICI = {"sirena"}

# Stati di C4_allertamento che rendono l'assenza un limite nostro e non un dato sul comune.
INCERTI = ("blocc", "parzial", "non accertato", "non_accertato")


def stato_esplorazione(testo):
    t = (testo or "").strip().lower()
    if not t:
        return "non dichiarato"
    for s in INCERTI:
        if s in t:
            return "incerto"
    return "esplorato"


def carica():
    comuni = []
    for p in sorted(DIR.glob("*.json")):
        d = json.load(io.open(str(p), encoding="utf-8"))
        sistemi = [s for s in (d.get("sistemi_allerta") or []) if isinstance(s, dict)]
        comuni.append({
            "comune": d.get("comune", p.stem),
            "c4": (d.get("canali") or {}).get("C4_allertamento", ""),
            "sistemi": sistemi,
        })
    return comuni


def canali_di(sistemi, solo_uscita=True):
    """Insieme dei canali del comune, e quanti sistemi non ne dichiarano nessuno."""
    ch, muti = set(), 0
    for s in sistemi:
        if solo_uscita and s.get("direzione") != "ente_cittadino":
            continue
        c = s.get("canali") or []
        if not c:
            muti += 1
        ch |= set(c)
    return ch, muti


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fuori", default=str(BASE / "RISULTATI_allerta.md"))
    arg = ap.parse_args()

    comuni = carica()
    righe = []
    w = righe.append

    tutti_sistemi = [s for c in comuni for s in c["sistemi"]]
    con_sistemi = [c for c in comuni if c["sistemi"]]
    senza = [c for c in comuni if not c["sistemi"]]
    senza_esplorato = [c for c in senza if stato_esplorazione(c["c4"]) == "esplorato"]
    senza_incerto = [c for c in senza if stato_esplorazione(c["c4"]) != "esplorato"]
    uscita = [s for s in tutti_sistemi if s.get("direzione") == "ente_cittadino"]
    entrata = [s for s in tutti_sistemi if s.get("direzione") == "bidirezionale"]
    com_uscita = [c for c in comuni if any(s.get("direzione") == "ente_cittadino" for s in c["sistemi"])]

    w("# Sistemi di allertamento: canali e accessibilita' dichiarata\n")
    w("**GENERATO** da `scripts/pilota_allerta.py`: non si modifica a mano.\n")
    w("Fonte: il campo `sistemi_allerta` dei 109 JSON in `pilota/materiali_v034/`. I sistemi di "
      "allertamento sono esclusi dai «materiali» per il codebook §2.5 e vivono solo in questo campo.\n")
    w("> ⚠️ **Nessun criterio di attualita' e' applicato, e i canali non digitali non sono esclusi:** "
      "sono decisioni dell'utente non ancora prese. Per questo i casi di accessibilita' dichiarata "
      "(§4) sono **elencati e non contati**. Vedi la testa dello script.\n")

    # ---------------------------------------------------------------- §1 perimetro
    w("## 1. Il perimetro, prima di ogni cifra\n")
    w("| | n |")
    w("|---|---|")
    w("| Comuni capoluogo | 109 |")
    w("| Comuni con almeno un sistema registrato | **%d** |" % len(con_sistemi))
    w("| Sistemi registrati | **%d** |" % len(tutti_sistemi))
    w("| di cui in uscita (`ente_cittadino`) | %d |" % len(uscita))
    w("| di cui in entrata o bidirezionali | %d |" % len(entrata))
    w("| Comuni con almeno un sistema **in uscita** | %d |" % len(com_uscita))
    w("")
    w("**I %d comuni senza sistemi registrati non sono tutti uno zero** (R11): l'assenza vale come "
      "dato sul comune solo dove la ricerca del canale di allertamento risulta conclusa.\n"
      % len(senza))
    w("- **ricerca conclusa, nessun sistema trovato — %d comuni:** %s."
      % (len(senza_esplorato), ", ".join(sorted(c["comune"] for c in senza_esplorato))))
    w("- **limite nostro, non un dato sul comune — %d comuni:** %s. Qui il valore e' «non "
      "rilevabile»."
      % (len(senza_incerto),
         ", ".join("%s (%s)" % (c["comune"], (c["c4"] or "non dichiarato").strip()[:40])
                   for c in sorted(senza_incerto, key=lambda x: x["comune"]))))
    w("")

    # ---------------------------------------------------------------- §2 canali
    w("## 2. I canali dell'allertamento in uscita, per comune\n")
    w("Un comune puo' avere piu' sistemi: i canali sono l'unione dei suoi sistemi **in uscita**. "
      "I canali in entrata (SOS verso la Polizia Locale) stanno in §4, non qui.\n")
    w("Legenda. **testuale** = sms, email, Telegram, app, web, WhatsApp: si legge, quindi lo usa una "
      "persona sorda, e lo usa una persona cieca con un lettore di schermo o la sintesi vocale del "
      "telefono. **vocale** = chiamata: lo usa chi non vede, non chi non sente. **acustico** = "
      "sirena. «non registrato» = il sistema esiste ma `canali` e' vuoto nel dato: non vuol dire "
      "che non abbia canali.\n")
    w("| comune | sistemi in uscita | canali | testuale | vocale | acustico | sistemi senza canali registrati |")
    w("|---|---|---|---|---|---|---|")
    conta = collections.Counter()
    elenco = collections.defaultdict(list)
    for c in sorted(comuni, key=lambda x: x["comune"]):
        su = [s for s in c["sistemi"] if s.get("direzione") == "ente_cittadino"]
        ch, muti = canali_di(c["sistemi"])
        if not c["sistemi"]:
            stato = "—" if stato_esplorazione(c["c4"]) == "esplorato" else "n.r."
            w("| %s | 0 | %s | %s | %s | %s | — |" % (c["comune"], stato, stato, stato, stato))
            cat = "nessun sistema, zero documentato" if stato == "—" else "nessun sistema, n.r."
            conta[cat] += 1
            elenco[cat].append(c["comune"])
            continue
        t = "sì" if ch & TESTUALI else ("—" if ch else "?")
        v = "sì" if ch & VOCALI else ("—" if ch else "?")
        a = "sì" if ch & ACUSTICI else ("—" if ch else "?")
        w("| %s | %d | %s | %s | %s | %s | %s |"
          % (c["comune"], len(su), ", ".join(sorted(ch)) or ("solo sistemi in entrata" if not su
                                                             else "non registrato"), t, v, a,
             muti or "—"))
        if not su:
            cat = "ha solo canali in entrata, nessun allertamento in uscita"
        elif ch & TESTUALI:
            cat = "con canale testuale"
        elif ch:
            cat = "solo vocale o acustico"
        else:
            cat = "in uscita, ma canali non registrati"
        conta[cat] += 1
        elenco[cat].append(c["comune"])
    w("")

    # ---------------------------------------------------------------- §3 aggregati
    w("## 3. Aggregati, con il denominatore accanto\n")
    w("Il denominatore della ricerca e' **il comune su 109**, non il sistema.\n")
    w("| misura | comuni | su | quali |")
    w("|---|---|---|---|")
    ORDINE = ["con canale testuale",
              "solo vocale o acustico",
              "in uscita, ma canali non registrati",
              "ha solo canali in entrata, nessun allertamento in uscita",
              "nessun sistema, zero documentato",
              "nessun sistema, n.r."]
    for et in ORDINE:
        quali = ", ".join(sorted(elenco[et]))
        w("| %s | **%d** | 109 | %s |"
          % (et, conta[et], quali if conta[et] <= 20 else "—"))
    w("")
    assert sum(conta[e] for e in ORDINE) == len(comuni), "le categorie non coprono i 109 comuni"
    occ = collections.Counter()
    for s in tutti_sistemi:
        for ch in (s.get("canali") or []):
            occ[ch] += 1
    w("Occorrenze di canale sui %d sistemi (un sistema puo' averne piu' di uno, quindi la somma "
      "supera il numero dei sistemi: %d occorrenze; %d sistemi non ne dichiarano nessuno):\n"
      % (len(tutti_sistemi), sum(occ.values()), sum(1 for s in tutti_sistemi if not s.get("canali"))))
    w("| canale | sistemi |")
    w("|---|---|")
    for ch, n in occ.most_common():
        fuori = "" if ch in ENUM else "  ⚠️ fuori dall'enumerazione del brief"
        w("| %s%s | %d |" % (ch, fuori, n))
    w("")

    # ---------------------------------------------------------------- §4 casi
    casi = []
    for c in comuni:
        for s in c["sistemi"]:
            if s.get("attenzione_sensoriale") == "si" or s.get("attenzione_mobilita") == "si":
                casi.append((c["comune"], s))
    w("## 4. I casi di accessibilita' dichiarata: %d sistemi in %d comuni\n"
      % (len(casi), len({c for c, _ in casi})))
    w("**Elenco, non conteggio.** Ogni riga porta l'evidenza alla lettera e l'indirizzo, perche' "
      "epoca e solidita' della fonte sono molto disuguali e i criteri non sono ancora fissati: "
      "alcune righe sono attestate solo dal fornitore del servizio, una e' di un servizio Covid, "
      "una non e' un canale digitale. Sono i fatti, non una misura.\n")
    w("| comune | servizio | direzione | canali | sensoriale | mobilita' |")
    w("|---|---|---|---|---|---|")
    for com, s in sorted(casi, key=lambda x: (x[0], str(x[1].get("nome")))):
        w("| %s | %s | %s | %s | %s | %s |"
          % (com, str(s.get("nome") or "").replace("|", "/")[:90], s.get("direzione"),
             ", ".join(s.get("canali") or []) or "non registrato",
             s.get("attenzione_sensoriale"), s.get("attenzione_mobilita")))
    w("")
    w("### L'evidenza di ciascun caso, alla lettera\n")
    for com, s in sorted(casi, key=lambda x: (x[0], str(x[1].get("nome")))):
        w("**%s — %s**  " % (com, str(s.get("nome") or "")))
        w("`%s`  " % (s.get("url") or "nessun indirizzo registrato"))
        w("%s\n" % (str(s.get("evidenza") or "").replace("\n", " ") or "nessuna evidenza registrata"))

    # ---------------------------------------------------------------- §5 limiti
    sens = collections.Counter(s.get("attenzione_sensoriale") for s in tutti_sistemi)
    mob = collections.Counter(s.get("attenzione_mobilita") for s in tutti_sistemi)
    w("## 5. Limiti dello strumento su questo campo\n")
    w("1. **`attenzione_sensoriale` registra cio' che il comune DICHIARA, non l'usabilita' di "
      "fatto.** Un SMS di allerta lo legge una persona sorda, e una persona cieca con un lettore "
      "di schermo, che il comune lo dica o no. Quindi un `no` non vuol dire «servizio "
      "inaccessibile»: vuol dire «nessuna previsione dichiarata». Distribuzione sui %d sistemi — "
      "sensoriale: %s; mobilita': %s. I `non_accertato` non sono dei `no`."
      % (len(tutti_sistemi), dict(sens), dict(mob)))
    w("2. **Nessun campo per la data, per «e' ancora attivo» o per il Covid.** Gli artefatti hanno "
      "`emergenza_sanitaria` (da cui le colonne «senza Covid» dei risultati dei materiali); i "
      "sistemi di allertamento no. L'epoca del servizio vive solo come prosa dentro `evidenza`, "
      "quindi nessuno script la puo' aggregare: e' la ragione per cui §4 e' un elenco.")
    w("3. **Due valori di canale fuori dall'enumerazione del brief**, e `scripts/pilota_valida_v034.py` "
      "non controlla i valori di `canali` (controlla i nomi dei campi e l'enumerazione di "
      "`direzione`), quindi passano senza difetto: `postazione con interprete LIS` (Roma, e non e' "
      "un canale digitale) e `whatsapp` (Rimini).")
    w("4. **Un'etichetta di canale e' un artefatto dell'enumerazione:** il servizio Covid di Livorno "
      "e' registrato come `sms` perche' «videochiamata» non era previsto, come annota il "
      "codificatore stesso.")
    w("5. **I sistemi con `canali` vuoto restano vuoti.** Il controllo v0.3.4.1 proponeva di "
      "portarli a `web`: e' un cambio di regola e non e' stato deciso, quindi qui non e' applicato.")
    w("")

    testo = "\n".join(righe) + "\n"
    io.open(arg.fuori, "w", encoding="utf-8", newline="\n").write(testo)
    print("Scritto: %s" % arg.fuori)
    print("%d comuni, %d sistemi, %d casi di accessibilita' dichiarata in %d comuni"
          % (len(comuni), len(tutti_sistemi), len(casi), len({c for c, _ in casi})))


if __name__ == "__main__":
    main()
