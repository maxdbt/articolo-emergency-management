"""Risultati dei materiali comunicativi alla v0.3.4 (domanda 3).

Uso: python -I scripts/pilota_risultati_v034.py [--fuori pilota/RISULTATI_materiali_v034.md]

Legge pilota/materiali_v034/*.json e scrive un file GENERATO: non si modifica a mano.
I conteggi si fanno sugli artefatti, non sui numeri scritti in motivazione_esito
(che in qualche file sono sbagliati: Parma, Pisa).

Contano solo gli artefatti sopra soglia. Le misure si danno per comune (quanti comuni hanno
almeno un artefatto con quella proprieta'), separando chi PRODUCE da chi METTE A DISPOSIZIONE:
- proprio: autore comune, intercomunale, coproduzione_ente, coproduzione_associazione, oppure
  associazione con delega 'si';
- altri enti: altro_ente, oppure associazione senza delega accertata.
I formati si contano in due versioni: solo 'visto' (si / impressi / traccia_comune) e
'visto o dichiarato'. E con e senza i materiali Covid (emergenza_sanitaria).

La campagna «Io non rischio» si riconosce dai campi che descrivono il materiale (RE_INR su
INR_CAMPI) piu' le eccezioni verificate a mano (INR_AGGIUNTI), e si separa fra chi la ADATTA
(artefatto proprio) e chi la LINKA (altri enti). La regola sta qui e non in tabella_comuni.py,
che la importa da qui: le quattro cifre erano scritte a mano nella sintesi e nessuno script le
produceva, cioe' nessuno poteva controllarle.
"""
import argparse
import collections
import copy
import json
import pathlib
import re
import unicodedata

BASE = pathlib.Path(__file__).resolve().parent.parent / "pilota"
DIR = BASE / "materiali_v034"
PROPRI = {"comune", "intercomunale", "coproduzione_ente", "coproduzione_associazione"}
ESITI = ["E1_sopra_soglia", "E2_solo_sotto_soglia", "E3_assenza_documentata", "E4_non_verificabile"]
FORMATI = [  # campo, etichetta, valori 'visto'
    ("fmt_lis", "LIS", {"si"}),
    ("fmt_sottotitoli", "sottotitoli (impressi o traccia del comune)", {"impressi", "traccia_comune"}),
    ("fmt_easy_to_read", "easy-to-read", {"si"}),
    ("fmt_caa", "CAA", {"si"}),
    ("fmt_braille_audio", "braille o audio", {"si"}),
    ("fmt_audiodescrizione", "audiodescrizione", {"si"}),
]
# «Io non rischio». La regola sta qui, e `tabella_comuni.py` la importa da qui, perche' due
# regole in due file generati darebbero due cifre diverse per la stessa campagna.
# Si cerca nei campi che descrivono il materiale e NON nelle motivazioni, dove la campagna
# compare anche come rinvio indiretto (il sito del DPC «che contiene» Io non rischio:
# Caltanissetta, Ragusa) o come ipotesi (Biella: «potrebbe essere materiale Io non rischio»).
RE_INR = re.compile(r"io\s*non\s*rischio|iononrischio", re.I)
INR_CAMPI = ("titolo", "url", "ente", "provenienza", "evidenza")
# Materiali propri che dichiarano la matrice Io non rischio solo nella motivazione, verificati
# a mano. Senza questi due il conteggio degli adattamenti scende da 8 a 6, perche' il loro
# titolo non nomina la campagna: sono il motivo per cui la regola non puo' essere il solo regex.
INR_AGGIUNTI = {
    "bari": "opuscolo «Bari non rischia», detto parte della campagna nazionale",
    "arezzo": "pagine di rischio che ricalcano in larga parte i testi di Io non rischio",
}


def norm_comune(s):
    s = unicodedata.normalize("NFKD", s or "")
    return "".join(c for c in s.lower() if c.isalnum())


def inr(a):
    """L'artefatto appartiene alla campagna «Io non rischio»."""
    return bool(RE_INR.search(" ".join(str(a.get(c) or "") for c in INR_CAMPI)))


def proprio(a):
    if a["autore"] in PROPRI:
        return True
    return a["autore"] == "associazione" and a.get("delega") == "si"


def nome(d):
    return d["comune"]


def elenco(xs):
    xs = sorted(xs)
    return ", ".join(xs) if xs else "nessuno"


def applica_verifiche(dati, ver):
    """Applica in memoria le verifiche a vista dell'utente. Restituisce (dati, registro)."""
    dati = copy.deepcopy(dati)
    per = {d["comune"]: d for d in dati}
    reg = []
    for c in ver["correzioni"]:
        d = per[c["comune"]]
        trovati = [a for a in d["artefatti"]
                   if ("url_contiene" in c and c["url_contiene"] in a["url"])
                   or ("titolo_contiene" in c and c["titolo_contiene"] in a["titolo"])]
        if not trovati:
            raise SystemExit(f"verifica senza artefatto: {c}")
        for a in trovati:
            for k, v in c["imposta"].items():
                if a.get(k) != v:
                    reg.append(f"{c['comune']}, «{a['titolo'][:50]}»: {k} {a.get(k)} → {v}. Fonte: {c['fonte']}")
                    a[k] = v
    for x in ver["artefatti_aggiunti"]:
        per[x["comune"]]["artefatti"].append(x["artefatto"])
        reg.append(f"{x['comune']}: aggiunto «{x['artefatto']['titolo']}». Fonte: {x['fonte']}")
    for x in ver["esiti"]:
        d = per[x["comune"]]
        if d["esito"] != x["esito"]:
            reg.append(f"{x['comune']}: esito {d['esito'][:2]} → {x['esito'][:2]}. Fonte: {x['fonte']}")
            d["esito"] = x["esito"]
    return dati, reg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fuori", default=str(BASE / "RISULTATI_materiali_v034.md"))
    args = ap.parse_args()

    ciechi = [json.load(open(f, encoding="utf-8")) for f in sorted(DIR.glob("*.json"))]
    ver = json.load(open(BASE / "verifiche_umane_v034.json", encoding="utf-8"))
    dati, registro = applica_verifiche(ciechi, ver)
    n = len(dati)
    out = []
    w = out.append
    w("# Materiali comunicativi alla v0.3.4: risultati\n")
    w("**GENERATO** da `scripts/pilota_risultati_v034.py`: non si modifica a mano.\n")
    w(f"Comuni con la codifica v0.3.4: **{n} su 109**.\n")
    if n < 109:
        w(f"> ⚠️ Mancano {109 - n} comuni: le cifre sono provvisorie.\n")

    # Esiti
    esiti = collections.Counter(d["esito"] for d in dati)
    w("## Esiti\n")
    w("| esito | comuni |\n|---|---|")
    for e in ESITI:
        w(f"| {e} | {esiti.get(e, 0)} |")
    cambiati = [(nome(d), d["esito_precedente"][:2], d["esito"][:2]) for d in dati
                if d["esito_precedente"] != d["esito"]]
    w(f"\n**Esiti cambiati rispetto alla v0.3.3: {len(cambiati)}.** "
      + (", ".join(f"{c} {a}→{b}" for c, a, b in sorted(cambiati)) or "nessuno") + "\n")
    for e in ESITI[1:]:
        w(f"- {e[:2]}: {elenco(nome(d) for d in dati if d['esito'] == e)}")
    w("")

    # Artefatti
    sopra = [(d, a) for d in dati for a in d["artefatti"] if a["sopra_soglia"] == "si"]
    w("## Artefatti sopra soglia\n")
    w(f"Totale **{len(sopra)}** (un artefatto può essere una serie: `n_elementi`).\n")
    w("| autore | artefatti |\n|---|---|")
    for k, v in collections.Counter(a["autore"] for _, a in sopra).most_common():
        w(f"| {k} | {v} |")
    produce = {nome(d) for d, a in sopra if proprio(a)}
    solo_altri = {nome(d) for d, a in sopra} - produce
    w(f"\n- Comuni con almeno un materiale **proprio** sopra soglia: **{len(produce)}**.")
    w(f"- Comuni con materiali sopra soglia **solo di altri enti**: **{len(solo_altri)}** "
      f"({elenco(solo_altri)}).")
    ordinanze = {nome(d) for d, a in sopra if "ordinanz" in str(a.get("motivo_soglia", "")).lower()}
    w(f"- Comuni con almeno un'ordinanza sopra soglia (v0.3.4-7): **{len(ordinanze)}**.")
    no_testo = {nome(d) for d, a in sopra if proprio(a) and a.get("testo_estraibile") == "no"}
    w(f"- Comuni con un materiale proprio senza testo estraibile: **{len(no_testo)}** ({elenco(no_testo)}).")
    disab = {nome(d) for d, a in sopra if proprio(a) and a.get("disabilita_nominata") == "si"}
    w(f"- Comuni con un materiale proprio che **nomina la disabilità**: **{len(disab)}**.")
    dest = {nome(d) for d, a in sopra if a.get("destinatario") == "persone_con_disabilita"}
    w(f"- Comuni con un materiale **rivolto alle persone con disabilità**: **{len(dest)}** ({elenco(dest)}).\n")

    # «Io non rischio»
    campagna = [(d, a) for d, a in sopra if inr(a)]
    linka = {nome(d) for d, a in campagna if not proprio(a)}
    adatta = {nome(d) for d, a in campagna if proprio(a)}
    a_mano = {nome(d) for d in dati if norm_comune(nome(d)) in INR_AGGIUNTI
              and any(proprio(a) for a in d["artefatti"] if a["sopra_soglia"] == "si")}
    adatta |= a_mano
    w("## La campagna «Io non rischio»\n")
    w("**Regola di appaiamento, dichiarata perché sia contestabile.** Un artefatto sopra soglia "
      "appartiene alla campagna se «io non rischio» o «iononrischio» compare in uno dei campi che "
      "*descrivono il materiale* — `titolo`, `url`, `ente`, `provenienza`, `evidenza` — e **non** "
      "nelle motivazioni, dove la campagna compare anche come rinvio indiretto (il sito del "
      "Dipartimento «che contiene» Io non rischio: Caltanissetta, Ragusa) o come ipotesi (Biella: "
      "«potrebbe essere materiale Io non rischio»). Chi la **adatta** ha un artefatto della campagna "
      "di autore proprio; chi la **linka** ce l'ha di altri enti.\n")
    w(f"A questi si aggiungono **{len(a_mano)}** comuni verificati a mano, il cui materiale proprio "
      "dichiara la matrice della campagna solo nella motivazione e che il regex non prende: "
      + "; ".join(f"**{nome(d)}**, {INR_AGGIUNTI[norm_comune(nome(d))]}"
                  for d in sorted(dati, key=nome) if nome(d) in a_mano) + ".\n")
    w(f"- Artefatti della campagna sopra soglia: **{len(campagna)}**.")
    w(f"- Comuni in cui la campagna è presente (linkata o adattata): **{len(adatta | linka)}**.")
    w(f"- Comuni che la **linkano**: **{len(linka)}**.")
    w(f"- Comuni che la **adattano** con un materiale proprio: **{len(adatta)}** ({elenco(adatta)}).")
    w(f"- Comuni che fanno **entrambe** le cose: **{len(adatta & linka)}** "
      f"({elenco(adatta & linka)}).\n")

    # Formati
    w("## Formati accessibili: numero di comuni\n")
    w("Per ogni cella: comuni con almeno un artefatto sopra soglia nel formato. "
      "«Visto» esclude i `dichiarato`; «senza Covid» esclude `emergenza_sanitaria: true`.\n")
    w("| formato | proprio, visto | proprio, visto o dichiarato | proprio, visto, senza Covid "
      "| solo altri enti, visto o dichiarato |")
    w("|---|---|---|---|---|")
    dettagli = []
    for campo, etich, visti in FORMATI:
        def comuni(filtro):
            return {nome(d) for d, a in sopra if filtro(a)}
        pv = comuni(lambda a: proprio(a) and a.get(campo) in visti)
        pvd = comuni(lambda a: proprio(a) and a.get(campo) in visti | {"dichiarato"})
        pvn = comuni(lambda a: proprio(a) and a.get(campo) in visti and not a.get("emergenza_sanitaria"))
        alt = comuni(lambda a: not proprio(a) and a.get(campo) in visti | {"dichiarato"}) - pvd
        w(f"| {etich} | {len(pv)} | {len(pvd)} | {len(pvn)} | {len(alt)} |")
        dettagli.append((etich, pv, pvd - pv, pvn, alt))
    w("")
    for etich, pv, solo_dich, pvn, alt in dettagli:
        if pv or solo_dich or alt:
            w(f"**{etich}**: proprio e visto: {elenco(pv)}; proprio solo dichiarato: {elenco(solo_dich)}; "
              f"proprio e visto senza Covid: {elenco(pvn)}; solo da altri enti: {elenco(alt)}.\n")

    # Crisi
    w("## E1 che poggiano solo su audiovisivi di crisi o Covid\n")
    fragili = []
    for d in dati:
        if d["esito"] != "E1_sopra_soglia":
            continue
        s = [a for a in d["artefatti"] if a["sopra_soglia"] == "si"]
        if s and all(a.get("comunicazione_di_crisi") or a.get("emergenza_sanitaria") for a in s):
            fragili.append(nome(d))
    w(f"{len(fragili)}: {elenco(fragili)}.\n")

    # Sistemi e verifiche
    vuoti = sum(1 for d in dati for s in d["sistemi_allerta"] if not s.get("canali"))
    w("## Controlli\n")
    w(f"- Sistemi di allerta con `canali: []`, da portare a `web` (v0.3.4.1): {vuoti}.")
    nv = sum(len(d["da_verificare_umano"]) for d in dati)
    w(f"- Voci da verificare a mano: **{nv}**, in {sum(1 for d in dati if d['da_verificare_umano'])} comuni.")
    nd = sum(len(d.get("dubbi", [])) for d in dati)
    w(f"- Dubbi dei revisori: {nd}.")
    w("- Limite noto: `raggiungibilita: verificata` è stata usata anche per link non aperti "
      "(lo schema non ha un valore «non provato»): il campo non prova che un link funzioni.")

    w("\n## Verifiche a vista applicate\n")
    w(f"{len(registro)} correzioni dai file VERIFICA_UMANA: prevalgono sulla codifica, "
      "mentre i JSON dei revisori restano invariati.\n")
    for r in registro:
        w(f"- {r}")
    w("\n**Non applicate, e perché:**\n")
    for x in ver["non_applicate"]:
        w(f"- {x['comune']}: {x['perche']}")
    ec = collections.Counter(d["esito"] for d in ciechi)
    w("\n**Esiti della sola codifica dei revisori, prima delle verifiche:** "
      + " · ".join(f"{e[:2]} {ec.get(e, 0)}" for e in ESITI) + "\n")

    pathlib.Path(args.fuori).write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"{n} comuni -> {args.fuori}")


if __name__ == "__main__":
    main()
