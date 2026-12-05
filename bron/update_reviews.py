"""Haalt dagelijks de Google-score, het aantal reviews en nieuwe reviews op en zet ze in reviews.json.

Draait automatisch via GitHub Actions (.github/workflows/reviews.yml).
Nodig: geheime sleutel GOOGLE_PLACES_KEY (Google Places API (New)) in GitHub > Settings > Secrets > Actions.
Optioneel: GOOGLE_PLACE_ID (anders zoekt het script het bedrijf zelf op).

- Score en totaal aantal reviews komen altijd rechtstreeks van Google.
- Nieuwe reviews (4 of 5 sterren, met tekst) komen bovenaan erbij; bestaande blijven staan.
- Teksten worden letterlijk overgenomen (originele taal, niet vertaald).
"""
import json, os, sys, urllib.error, urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
FILE = HERE / "reviews.json"
KEY = os.environ.get("GOOGLE_PLACES_KEY", "").strip()
QUERY = "Casper Boekee Personal Training"
MAX_REVIEWS = 12


def call(method, url, key, mask, body=None):
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={"X-Goog-Api-Key": key, "X-Goog-FieldMask": mask,
                                          "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


MIN_CHARS = 45  # te korte reviews (één regel) slaan we over


def short_name(full):
    full = full.strip()
    full = full[:1].upper() + full[1:]
    parts = full.split()
    if len(parts) < 2:
        return full
    return parts[0] + " " + parts[-1][0].upper() + "."


def main():
    if not KEY:
        print("Geen GOOGLE_PLACES_KEY: niets gedaan.")
        return 0
    place_id = os.environ.get("GOOGLE_PLACE_ID", "").strip()
    try:
        if not place_id:
            res = call("POST", "https://places.googleapis.com/v1/places:searchText", KEY, "places.id,places.displayName",
                       {"textQuery": QUERY, "includePureServiceAreaBusinesses": True})
            # Alleen het bedrijf met precies deze naam, nooit "het eerste resultaat" (dat kan een andere gym zijn).
            hits = [p for p in res.get("places", [])
                    if "casper boekee" in ((p.get("displayName") or {}).get("text") or "").lower()]
            if not hits:
                print("Bedrijf 'Casper Boekee' niet gevonden; niets aangepast. Gevonden:",
                      [(p.get("displayName") or {}).get("text") for p in res.get("places", [])][:5])
                return 1
            place_id = hits[0]["id"]
            print("Gevonden:", hits[0]["displayName"]["text"])
        r = call("GET", f"https://places.googleapis.com/v1/places/{place_id}?languageCode=nl", KEY,
                 "rating,userRatingCount,reviews")
    except urllib.error.HTTPError as e:
        print("Google gaf een fout:", e.code, e.read().decode()[:300])
        return 1
    data = json.loads(FILE.read_text()) if FILE.exists() else {"reviews": []}
    old = data.get("reviews", [])
    known = {(x.get("text") or "")[:40].lower() for x in old}
    new = []
    for g in r.get("reviews", []):
        text = ((g.get("originalText") or g.get("text") or {}).get("text") or "").strip()
        if g.get("rating", 0) < 4 or len(text) < MIN_CHARS:
            continue
        name = short_name((g.get("authorAttribution") or {}).get("displayName", "Google-gebruiker"))
        if text[:40].lower() in known:
            continue
        new.append({"name": name, "text": text, "stars": int(g.get("rating", 5)), "source": "google",
                    "time": g.get("publishTime", "")})
    rating = r.get("rating")
    data["rating"] = f"{rating:.1f}" if isinstance(rating, (int, float)) else data.get("rating", "")
    data["count"] = r.get("userRatingCount", data.get("count", 0))
    # Vastgezette favorieten (pinned) blijven bovenaan, daarna de nieuwste.
    pinned = [x for x in old if x.get("pinned")]
    rest = sorted(new, key=lambda x: x.get("time") or "", reverse=True) + [x for x in old if not x.get("pinned")]
    data["reviews"] = (pinned + rest)[:MAX_REVIEWS]
    data["updated"] = date.today().isoformat()
    data["place_id"] = place_id  # voor de knop "Schrijf een review"
    FILE.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print(f"Score {data['rating']} · {data['count']} reviews · {len(new)} nieuw")
    return 0


if __name__ == "__main__":
    sys.exit(main())
