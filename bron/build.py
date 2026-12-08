#!/usr/bin/env python3
"""Bouwt casperboekee.com.

    python3 build.py            -> out/dist     (voor GitHub Pages)
    python3 build.py preview    -> out/preview  (voor de Claude-preview)

Teksten, prijzen en contactgegevens staan in content.py.
"""
import json
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

from jinja2 import Environment, FileSystemLoader, StrictUndefined

from content import LANGS, SITE

HERE = Path(__file__).parent
PREVIEW = len(sys.argv) > 1 and sys.argv[1] == "preview"
OUT = HERE / "out" / ("preview" if PREVIEW else "dist")

PAGES = {  # pagina -> sjabloon
    "home": "home.html",
    "personal-training": "pt.html",
    "muay-thai": "mt.html",
    "performance-scan": "scan.html",
    "contact": "contact.html",
    "privacy": "privacy.html",
    "disclaimer": "disclaimer.html",
    "terms": "terms.html",
    "about": "about.html",
    "method": "method.html",
    "faq": "faq.html",
    "muay-thai-beginners": "lp.html",
    "personal-training-amsterdam-west": "lp.html",
    "pain-free-strength": "lp.html",
    "personal-training-at-home": "lp.html",
    "training-plan": "plan.html",
    "business": "business.html",
    "personal-trainer-cost-amsterdam": "cost.html",
}

# Oude Wix-adressen -> nieuwe pagina (alleen in de echte site)
REDIRECTS = {
    "book-online": ("home", "prices"),
    "blank": ("muay-thai", ""),
    "service-page/muay-thai-technique": ("muay-thai", ""),
    "service-page/personal-training-functional-strength": ("personal-training", ""),
    "service-page/performance-scan": ("performance-scan", ""),
    "service-page/training-schedule": ("home", "prices"),
}

env = Environment(loader=FileSystemLoader(HERE / "templates"), undefined=StrictUndefined, autoescape=True,
                  trim_blocks=False, lstrip_blocks=False)
# Versie van CSS/JS in de link (?v=...), zodat bezoekers na een wijziging meteen de nieuwe versie krijgen.
import hashlib as _hl
env.globals["asset_v"] = _hl.md5(b"".join((HERE / "static" / f).read_bytes() for f in ("css/site.css", "js/site.js"))).hexdigest()[:8]
# Performance Scan verborgen: pagina niet bouwen, oude adressen doorsturen naar Personal Training.
if not SITE["show_scan"]:
    PAGES.pop("performance-scan")
    REDIRECTS["performance-scan"] = ("personal-training", "")
    REDIRECTS["service-page/performance-scan"] = ("personal-training", "")
IMAGES = json.loads((HERE / "static/img/meta.json").read_text())
# Bestandsnamen met naam en vak erin, zodat Google Afbeeldingen ze aan "Casper Boekee" koppelt.
IMG_PREFIX = "casper-boekee-personal-trainer-"


def parts(lang, page):
    return ([] if lang == "en" else ["nl"]) + ([] if page == "home" else [page])


def abs_url(lang, page):
    p = "/".join(parts(lang, page))
    return SITE["base_url"] + (p + "/" if p else "")


def make_href(cur_lang, cur_page, depth):
    root = "../" * depth

    def href(page, anchor="", lang=None):
        lang = lang or cur_lang
        frag = "#" + anchor if anchor else ""
        if page == cur_page and lang == cur_lang and anchor:
            return frag
        p = "/".join(parts(lang, page))
        path = root + (p + "/" if p else "")
        if PREVIEW:
            path += "index.html"
        elif not path:
            path = "./"
        return path + frag

    return href, root


def jsonld(lang, page, t):
    biz = {
        "@context": "https://schema.org",
        "@type": ["LocalBusiness", "SportsActivityLocation"],
        "@id": SITE["base_url"] + "#business",
        "name": SITE["name"],
        "url": abs_url(lang, "home"),
        "image": SITE["base_url"] + "assets/img/" + IMG_PREFIX + "og.jpg",
        "telephone": SITE["phone_tel"],
        "email": SITE["email"],
        "priceRange": "€€",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": SITE["city"],
            "addressCountry": "NL",
        },
        "areaServed": "Amsterdam",
        "founder": {"@type": "Person", "name": SITE["person"], "jobTitle": "Personal Trainer",
                    "image": SITE["base_url"] + "assets/img/" + IMG_PREFIX + "about-1000.webp",
                    "knowsAbout": ["Muay Thai", "Personal training", "Strength and conditioning", "Functional training"],
                    "worksFor": {"@id": SITE["base_url"] + "#business"},
                    "sameAs": [SITE["instagram"]]},
        "sameAs": [SITE["instagram"], SITE["maps"]],
    }
    if SITE["street"]:
        biz["address"]["streetAddress"] = SITE["street"]
    if SITE["postcode"]:
        biz["address"]["postalCode"] = SITE["postcode"]
    if SITE["google_rating"] and SITE["google_count"]:
        # Echte Google-reviews (bron/reviews.json), die ook zichtbaar op de site staan.
        biz["aggregateRating"] = {"@type": "AggregateRating", "ratingValue": str(SITE["google_rating"]),
                                  "reviewCount": int(SITE["google_count"]), "bestRating": "5"}
    graph = [biz]
    faq_keys = {
        "home": ["coaching", "beginners", "where", "book", "pay"],
        "personal-training": t["pt"]["faq"],
        "muay-thai": t["mt"]["faq"],
        "faq": [k for _, ks in t["faq_page"]["groups"] for k in ks if SITE["show_scan"] or k != "scan_what"],
        **{k: v["faq"] for k, v in t["lp"].items()},
        "personal-trainer-cost-amsterdam": t["cost"]["faq"],
    }.get(page)
    if page == "personal-trainer-cost-amsterdam":
        graph.append({
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": t["cost"]["h1"],
            "description": t["cost"]["meta_desc"],
            "inLanguage": lang,
            "url": abs_url(lang, page),
            "image": SITE["base_url"] + "assets/img/" + IMG_PREFIX + "og.jpg",
            "author": {"@type": "Person", "name": SITE["person"], "url": abs_url(lang, "about")},
            "publisher": {"@id": SITE["base_url"] + "#business"},
            "datePublished": "2026-12-04",
            "dateModified": "2026-12-04",
        })
    if faq_keys:
        graph.append({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": t["faq"]["items"][k][0],
                            "acceptedAnswer": {"@type": "Answer", "text": t["faq"]["items"][k][1]}} for k in faq_keys],
        })
    return json.dumps(graph, ensure_ascii=False)


def render(lang, page, template, out_rel, depth, extra=None):
    t = LANGS[lang]
    href, root = make_href(lang, page, depth)
    is_main_preview = PREVIEW and lang == "en" and page == "home"
    meta = t["meta"].get(page, {"title": t.get("notfound", {}).get("h1", ""), "desc": ""})
    ctx = {
        "t": t, "site": SITE, "page": page, "root": root, "href": href, "images": IMAGES,
        "preview": PREVIEW, "fragment": is_main_preview,
        "page_title": "Casper Boekee Website" if is_main_preview else meta["title"],
        "page_desc": meta["desc"],
        "abs_url": abs_url(lang, page) if page in PAGES else SITE["base_url"],
        "alternates": [("en", abs_url("en", page)), ("nl", abs_url("nl", page)), ("x-default", abs_url("en", page))] if page in PAGES else [],
        "lang_href": (lambda l: href(page if page in PAGES else "home", lang=l)),
        "cta_href": href("home", "contact") if page == "home" else ("#contact" if page == "business" else href("contact", "contact")),
        "wa_href": SITE["whatsapp"] + "?text=" + quote(t["whatsapp_text"]),
        "jsonld": jsonld(lang, page, t) if page in PAGES else "",
        "noindex": False,
    }
    ctx.update(extra or {})
    html = env.get_template(template).render(**ctx)
    dest = OUT / out_rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")


def redirect_page(out_rel, target_abs):
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Casper Boekee</title>
<link rel="canonical" href="{target_abs}">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={target_abs}">
<script>location.replace({json.dumps(target_abs)});</script>
</head><body><p><a href="{target_abs}">{target_abs}</a></p></body></html>
"""
    dest = OUT / out_rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    # assets
    for sub in ("css", "js", "fonts"):
        shutil.copytree(HERE / "static" / sub, OUT / "assets" / sub)
    if (HERE / "static/video").exists():
        shutil.copytree(HERE / "static/video", OUT / "assets/video")
    (OUT / "assets/img").mkdir(parents=True)
    for f in (HERE / "static/img").iterdir():
        if f.suffix in (".webp", ".jpg", ".png"):
            shutil.copy(f, OUT / "assets/img" / (IMG_PREFIX + f.name))
        elif f.suffix == ".svg":
            shutil.copy(f, OUT / "assets/img" / f.name)

    urls = []
    for lang in LANGS:
        for page, template in PAGES.items():
            p = parts(lang, page)
            render(lang, page, template, "/".join(p + ["index.html"]), len(p))
            urls.append(abs_url(lang, page))

    if not PREVIEW:
        render("en", "404", "notfound.html", "404.html", 0,
               {"noindex": True, "root": "/", "href": lambda page, anchor="", lang=None: "/" + "/".join(parts(lang or "en", page)) + ("/" if parts(lang or "en", page) else "") + ("#" + anchor if anchor else ""),
                "lang_href": lambda l: "/" if l == "en" else "/nl/",
                "cta_href": "/contact/#contact"})
        for old, (page, anchor) in REDIRECTS.items():
            for lang in LANGS:
                prefix = "" if lang == "en" else "nl/"
                target = abs_url(lang, page) + ("#" + anchor if anchor else "")
                redirect_page(f"{prefix}{old}/index.html", target)
        (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE['base_url']}sitemap.xml\n")
        sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
        import re as _re
        for u in urls:
            rel = u[len(SITE["base_url"]):]
            html = (OUT / (rel + "index.html")).read_text()
            imgs = sorted(set(_re.findall(r'assets/img/(' + _re.escape(IMG_PREFIX) + r'[\w-]+\.(?:webp|jpg))', html)))
            # alleen de grootste variant per foto
            best = {}
            for i in imgs:
                m = _re.search(r'-(\d+)\.(webp|jpg)$', i)
                key = _re.sub(r'-\d+\.(webp|jpg)$', '', i)
                w = int(m.group(1)) if m else 0
                if key not in best or w > best[key][0]:
                    best[key] = (w, i)
            best = {k: v[1] for k, v in best.items()}
            entries = "".join(f"<image:image><image:loc>{SITE['base_url']}assets/img/{i}</image:loc></image:image>" for i in best.values())
            sm.append(f"  <url><loc>{u}</loc>{entries}</url>")
        sm.append("</urlset>")
        (OUT / "sitemap.xml").write_text("\n".join(sm) + "\n")
        (OUT / ".nojekyll").write_text("")
    n = sum(1 for _ in OUT.rglob("*") if _.is_file())
    print(f"{'preview' if PREVIEW else 'dist'}: {n} bestanden in {OUT}")


if __name__ == "__main__":
    main()
