"""Controllo di schema delle codifiche v0.3.4 (pilota/materiali_v034/).

Uso: python -I scripts/pilota_valida_v034.py [Comune ...]
Senza argomenti controlla tutti i file. Stampa una riga per difetto; esce con 1 se ce ne sono.
Controlla solo la forma (campi e valori ammessi), non i giudizi.
"""
import json
import pathlib
import sys

BASE = pathlib.Path(__file__).resolve().parent.parent / "pilota" / "materiali_v034"

RADICE = {"comune", "protocollo", "codificatore", "data", "prelievi_aggiuntivi", "canali",
          "artefatti", "sistemi_allerta", "altri_enti_accessibili", "da_verificare_umano",
          "esito", "esito_precedente", "motivazione_esito", "dubbi", "note", "revisione_di",
          "modifiche_revisione", "errori_segnalati"}
OBBLIGATORI = RADICE - {"note"}

FMT = {"si", "dichiarato", "no", "non_accertato"}
ART = {
    "url": None, "provenienza": None, "canale": None, "titolo": None, "data": None,
    "tipo": {"opuscolo", "pagina_web", "video", "infografica", "audio", "altro"},
    "autore": {"comune", "intercomunale", "coproduzione_associazione", "coproduzione_ente",
               "associazione", "altro_ente"},
    "ente": None, "delega": {"si", "non_accertato", "n/a"},
    "emergenza_sanitaria": {True, False}, "comunicazione_di_crisi": {True, False},
    "destinatario": {"cittadinanza", "scuole", "persone_con_disabilita", "altro"},
    "sopra_soglia": {"si", "no"}, "motivo_soglia": None, "noto_da_resoconto": {True, False},
    "raggiungibilita": {"verificata", "bloccata_da_noi"}, "contesto_trasparenza": {True, False},
    "n_elementi": None, "dichiarazione_accessibilita": {"si", "no"},
    "fmt_lis": FMT,
    "fmt_sottotitoli": {"impressi", "traccia_comune", "dichiarato", "no", "non_accertato", "n/a"},
    "sottotitoli_traccia": {"si", "no", "n/a"},
    "fmt_easy_to_read": FMT, "fmt_caa": FMT, "fmt_braille_audio": FMT,
    "fmt_audiodescrizione": FMT | {"n/a"},
    "fmt_lingua_straniera": None,
    "testo_estraibile": {"si", "parziale", "no", "n/a"},
    "info_solo_visiva": {"si", "no", "non_accertato"},
    "disabilita_nominata": {"si", "fragilita", "no", "non_accertato"},
    "orientamento": None, "evidenza": None,
}
ORIENT = {"assistenziale", "autoprotettivo", "partecipativo"}
SIS = {"nome", "url", "canali", "direzione", "attenzione_mobilita", "attenzione_sensoriale",
       "evidenza"}
ESITI = {"E1_sopra_soglia", "E2_solo_sotto_soglia", "E3_assenza_documentata",
         "E4_non_verificabile"}


def controlla(p):
    err = []
    d = json.loads(p.read_text(encoding="utf-8"))
    n = p.stem
    for k in sorted(set(d) - RADICE):
        err.append(f"{n}: campo fuori schema alla radice: {k}")
    for k in sorted(OBBLIGATORI - set(d)):
        err.append(f"{n}: manca il campo {k}")
    if d.get("protocollo") != "v0.3.4":
        err.append(f"{n}: protocollo {d.get('protocollo')!r}")
    if d.get("esito") not in ESITI:
        err.append(f"{n}: esito {d.get('esito')!r}")
    sopra = 0
    for i, a in enumerate(d.get("artefatti", [])):
        for k in sorted(set(a) - set(ART)):
            err.append(f"{n}: artefatto {i}: campo fuori schema {k}")
        for k, ammessi in ART.items():
            if k not in a:
                err.append(f"{n}: artefatto {i}: manca {k}")
            elif ammessi is not None and a[k] not in ammessi:
                err.append(f"{n}: artefatto {i}: {k}={a[k]!r}")
        o = a.get("orientamento")
        if not isinstance(o, list) or set(o) - ORIENT:
            err.append(f"{n}: artefatto {i}: orientamento={o!r}")
        if a.get("tipo") not in ("video", "audio") and a.get("fmt_audiodescrizione") not in ("n/a", None):
            err.append(f"{n}: artefatto {i}: audiodescrizione su un {a.get('tipo')}")
        if a.get("sopra_soglia") == "si":
            sopra += 1
    for i, s in enumerate(d.get("sistemi_allerta", [])):
        for k in sorted(set(s) - SIS):
            err.append(f"{n}: sistema {i}: campo fuori schema {k}")
        if s.get("direzione") not in ("ente_cittadino", "bidirezionale"):
            err.append(f"{n}: sistema {i}: direzione={s.get('direzione')!r}")
    e = d.get("esito", "")
    if sopra and not e.startswith("E1"):
        err.append(f"{n}: {sopra} artefatti sopra soglia ma esito {e}")
    if not sopra and e.startswith("E1"):
        err.append(f"{n}: esito E1 senza artefatti sopra soglia")
    if d.get("artefatti") and e.startswith(("E3", "E4")):
        err.append(f"{n}: esito {e} con artefatti presenti")
    return err


def main():
    nomi = sys.argv[1:]
    files = [BASE / f"{x}.json" for x in nomi] if nomi else sorted(BASE.glob("*.json"))
    tutti = []
    for p in files:
        try:
            tutti += controlla(p)
        except (OSError, ValueError) as ex:
            tutti.append(f"{p.stem}: illeggibile: {ex}")
    for r in tutti:
        print(r)
    print(f"{len(files)} file, {len(tutti)} difetti")
    sys.exit(1 if tutti else 0)


if __name__ == "__main__":
    main()
