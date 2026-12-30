"""Lit le calendrier Airbnb (export iCal) et écrit site/dispo.json.

Le lien du calendrier est privé : il arrive par le secret GitHub AIRBNB_ICAL et n'est jamais affiché.
Seules les semaines et leur prix sont écrits : aucune information sur les voyageurs.
Si le calendrier est illisible, le script s'arrête et le site garde sa dernière version.
"""
import datetime as dt, json, os, pathlib, re, sys, time, urllib.request

RACINE = pathlib.Path(__file__).resolve().parent.parent
SORTIE = RACINE / "site" / "dispo.json"


def lire(lien):
    for essai in range(3):
        try:
            demande = urllib.request.Request(lien, headers={"User-Agent": "Mozilla/5.0 (peisey1650.com calendrier)"})
            with urllib.request.urlopen(demande, timeout=30) as reponse:
                return reponse.read().decode("utf-8", "replace")
        except Exception as erreur:
            print(f"Essai {essai + 1} : {type(erreur).__name__} {getattr(erreur, 'code', '')}")
            time.sleep(5 * (essai + 1))
    sys.exit("Calendrier Airbnb injoignable : le site garde les dates de la dernière mise à jour.")


def periodes(texte):
    """Périodes occupées : [premier jour, jour de départ[."""
    if "BEGIN:VCALENDAR" not in texte or "END:VCALENDAR" not in texte:
        sys.exit("La réponse d'Airbnb n'est pas un calendrier complet : rien n'est changé.")
    texte = re.sub(r"\r?\n[ \t]", "", texte)
    prises = []
    for bloc in re.findall(r"BEGIN:VEVENT(.*?)END:VEVENT", texte, re.S):
        debut = re.search(r"^DTSTART[^:\r\n]*:(\d{8})", bloc, re.M)
        fin = re.search(r"^DTEND[^:\r\n]*:(\d{8})", bloc, re.M)
        if not debut:
            sys.exit("Un événement du calendrier n'a pas de date : rien n'est changé.")
        d = dt.datetime.strptime(debut[1], "%Y%m%d").date()
        f = dt.datetime.strptime(fin[1], "%Y%m%d").date() if fin else d + dt.timedelta(1)
        prises.append((d, f))
    if not prises:
        sys.exit("Le calendrier Airbnb est vide, ce qui n'est pas normal : rien n'est changé.")
    return prises


def semaines(tarifs, prises):
    """0 : complet ; -1 : libre, prix à lire sur Airbnb ; sinon le prix de la nuit."""
    liste = []
    for samedi, prix in sorted(tarifs.items()):
        d = dt.date.fromisoformat(samedi)
        if d.weekday() != 5:
            sys.exit(f"prix.json : le {samedi} n'est pas un samedi.")
        f = d + dt.timedelta(7)
        libre = not any(a < f and b > d for a, b in prises)
        liste.append([samedi, (prix or -1) if libre else 0])
    return liste


def main():
    lien = os.environ.get("AIRBNB_ICAL", "").strip()
    if not lien:
        print("Pas encore de lien de calendrier (secret AIRBNB_ICAL) : le site renvoie vers Airbnb pour les dates.")
        SORTIE.write_text('{"maj": null}\n')
        return
    grille = json.loads((RACINE / "prix.json").read_text())
    prises = periodes(lire(lien))
    donnees = {"maj": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "menage": grille["menage"],
               "hiver": semaines(grille["hiver"], prises), "ete": semaines(grille["ete"], prises)}
    SORTIE.write_text(json.dumps(donnees) + "\n")
    print("Semaines libres :", sum(1 for s in ("hiver", "ete") for _, p in donnees[s] if p))


if __name__ == "__main__":
    main()
