"""Haalt dagelijks de Google-score, het aantal reviews en nieuwe reviews op en zet ze in reviews.json.

Draait automatisch via GitHub Actions (.github/workflows/reviews.yml).
Nodig: geheime sleutel GOOGLE_PLACES_KEY (Google Places API) in GitHub > Settings > Secrets > Actions.
Optioneel: GOOGLE_PLACE_ID (anders zoekt het script het bedrijf zelf op).

- Score en totaal aantal reviews komen altijd rechtstreeks van Google.
- Nieuwe reviews (4 of 5 sterren, met tekst) komen bovenaan erbij; bestaande blijven staan.
- Teksten worden letterlijk overgenomen (originele taal, niet vertaald).
"""
import json, os, sys, urllib.parse, urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
FILE = HERE / "reviews.json"
KEY = os.environ.get("GOOGLE_PLACES_KEY", "").strip()
QUERY = "Casper Boekee Personal Training Amsterdam"
MAX_REVIEWS = 12


def get(url, params):
    with urllib.request.urlopen(url + "?" + urllib.parse.urlencode(params), timeout=30) as r:
        return json.load(r)


def short_name(full):
    parts = full.split()
    if len(parts) < 2:
        return full
    return parts[0] + " " + parts[-1][0].upper() + "."


def main():
    if not KEY:
        print("Geen GOOGLE_PLACES_KEY: niets gedaan.")
        return 0
    place_id = os.environ.get("GOOGLE_PLACE_ID", "").strip()
    if not place_id:
        res = get("https://maps.googleapis.com/maps/api/place/findplacefromtext/json",
                  {"input": QUERY, "inputtype": "textquery", "fields": "place_id,name", "key": KEY})
        cands = res.get("candidates") or []
        if not cands:
            print("Bedrijf niet gevonden:", res.get("status"), res.get("error_message", ""))
            return 1
        place_id = cands[0]["place_id"]
    det = get("https://maps.googleapis.com/maps/api/place/details/json",
              {"place_id": place_id, "fields": "rating,user_ratings_total,reviews,url",
               "reviews_sort": "newest", "reviews_no_translations": "true", "language": "nl", "key": KEY})
    if det.get("status") != "OK":
        print("Google gaf een fout:", det.get("status"), det.get("error_message", ""))
        return 1
    r = det["result"]
    data = json.loads(FILE.read_text()) if FILE.exists() else {"reviews": []}
    old = data.get("reviews", [])
    known = {(x.get("name"), (x.get("text") or "")[:40]) for x in old}
    new = []
    for g in r.get("reviews", []):
        text = (g.get("text") or "").strip()
        if g.get("rating", 0) < 4 or not text:
            continue
        item = {"name": short_name(g.get("author_name", "Google-gebruiker")), "text": text,
                "stars": int(g.get("rating", 5)), "source": "google", "time": g.get("time")}
        if (item["name"], text[:40]) in known:
            continue
        new.append(item)
    rating = r.get("rating")
    data["rating"] = f"{rating:.1f}" if isinstance(rating, (int, float)) else data.get("rating", "")
    data["count"] = r.get("user_ratings_total", data.get("count", 0))
    data["reviews"] = (sorted(new, key=lambda x: -(x.get("time") or 0)) + old)[:MAX_REVIEWS]
    data["updated"] = date.today().isoformat()
    FILE.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print(f"Score {data['rating']} · {data['count']} reviews · {len(new)} nieuw")
    return 0


if __name__ == "__main__":
    sys.exit(main())
