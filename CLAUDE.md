# casperboekee.com — werkinstructies voor Claude

Website van Casper Boekee Personal Training (personal trainer in Amsterdam; Muay Thai, strength & conditioning, functional training; traint bij Patrick's Gym). Casper is geen programmeur: leg alles kort en in gewoon Nederlands uit.

## Hoe het werkt
- Statische site, gebouwd met Python + Jinja2. Gehost op GitHub Pages vanuit de hoofdmap van deze repo (branch `main`).
- **Bron staat in `bron/`, de live site in de hoofdmap.** Bewerk nooit de HTML in de hoofdmap met de hand; pas de bron aan en bouw opnieuw.
  - `bron/content.py`: alle teksten (EN + NL), prijzen, contactgegevens, instellingen (`SITE`).
  - `bron/templates/`: Jinja-sjablonen (`base.html`, `macros.html`, pagina's).
  - `bron/static/`: CSS, JS, afbeeldingen (webp, korte namen), video.
  - `bron/build.py`: bouwt naar `bron/out/dist/`. Afbeeldingen krijgen bij het bouwen het voorvoegsel `casper-boekee-personal-trainer-` (voor Google Afbeeldingen). Maakt ook sitemap (met afbeeldingen), robots.txt, JSON-LD en redirects van oude Wix-URL's.
  - `bron/qa.py`: Playwright-check (screenshots desktop/mobiel).
- Publiceren: `sh publish.sh` → `git add -A && git commit && git push`. GitHub Pages is binnen ~1 minuut bijgewerkt.
- Vereist: `pip install jinja2` (en `pillow` voor make_images.py, `playwright` voor qa.py).

## Vaste afspraken
- Tweetalig: Engels op `/`, Nederlands op `/nl/`. Elke tekstwijziging in beide talen.
- Prijzen (één plek in `SITE`): €95 per losse sessie, €850 voor 10 (= €85 per sessie, €100 voordeel; dit voordeel staat bij het pakket), Performance Scan €250. Benadruk dat intake/assessments inbegrepen zijn.
- Btw: `vat_mode` in `SITE` is `"btw"` (btw-plichtig: "incl. 21% btw" bij de prijzen, btw-id in de footer zodra `vat_id` is ingevuld). Zet op `"kor"` zodra Casper met de kleineondernemersregeling start (dan verdwijnt de btw-tekst). Facturen maakt Casper in zijn PT Business App; daar moet de btw-instelling hetzelfde staan.
- Algemene voorwaarden: pagina `/terms/` en `/nl/terms/` (tekst in `EN["terms"]`/`NL["terms"]`). Vaste regels: betaaltermijn 14 dagen, pakket vooraf betalen, afzeggen tot 24 uur kosteloos, 10-rittenkaart 6 maanden geldig (verlenging bij blessure/ziekte/zwangerschap, persoonlijk, niet overdraagbaar), geen geld terug behalve bij blijvende medische reden, 14 dagen bedenktijd bij boeken op afstand, onder 16 toestemming van ouder/voogd, foto's alleen met toestemming. Wijzig je een regel, pas dan ook de FAQ (`pay`, `valid`, `cancel`, `refund`, `minors`) en de prijzentekst aan.
- Geen beloftes over resultaat of pijn ("je wordt sterker" → "we werken eraan dat je sterker wordt").
- Lettertypes (Anton, Barlow, Barlow Condensed) staan in `bron/static/fonts/` (OFL-licentie) en worden via `@font-face` in `site.css` geladen. Niet (opnieuw) via Google Fonts laden: dat stuurt bezoekers-IP's naar Google en staat zo niet in de privacyverklaring.
- Performance Scan staat op "binnenkort" (`scan_soon: True`). Pas op `False` zetten als Casper dat zegt.
- Casper is PT, geen arts: geen medische claims of diagnoses; de scan is screening, geen medisch onderzoek. Disclaimer-pagina bestaat (`/disclaimer/`).
- Huisstijl: zwart + oranje.
- Klantroute: gratis kennismakingsgesprek (10 min bellen) → gratis proeftraining (30 min, gym) → pakket. Formulier heeft keuze "Hoe wil je beginnen?" (gesprek = telefoon verplicht + beste belmoment; direct proeftraining = telefoon optioneel). Bedrijvenformulier zonder die keuze.
- Contactformulier: Web3Forms (`form_key` in `SITE`). Statistieken: GoatCounter (`casperboekee`), cookieloos.
- Reviews: staan in `bron/reviews.json` (score, aantal, reviews). `bron/update_reviews.py` werkt dit dagelijks bij via GitHub Actions (`.github/workflows/reviews.yml`, geheim `GOOGLE_PLACES_KEY`). Op de homepage 3 zichtbaar, rest via knop.
- Performance Scan staat verborgen (`show_scan: False`); alle teksten blijven in content.py.
- PT-locaties (sinds 9 dec 2026, Caspers keuze: met gymnaam): Patrick's Gym (Marius Bauerstraat 28), The Body Studio Zuid (Heemstedestraat 12), The Body Studio West (adres nog invullen). Staan in `SITE["locations"]` (contactblok) en in FAQ `where`. Footer toont alleen "Amsterdam". NASM alleen als "NASM" tot Casper geslaagd is.
- `credit_url` in `SITE`: Spotify-link van Mory (trainingsmaatje op de foto's, producer/DJ). Leeg = geen vermelding onder de foto's.
- Bedrijven: eigen pagina `/business/` (`biz_page`, pakketten in `prices.biz.packs`); op andere pagina's alleen een kaart onder "Andere opties". wekelijkse teambuilding-bootcamp €150 per les excl. btw (tot 12 p., min. 3 maanden). Eenmalig teambuilding-evenement (Muay Thai Team Challenge) is van de site gehaald tot Casper het uitwerkt.
- PT aan huis: landingspagina `/personal-training-at-home/` (in `lp`), zelfde prijzen, reistijd binnen Amsterdam inbegrepen; blok bij de prijzen.
- Trainingsschema €35 (`/training-plan/`): visuele vragenlijst (8 stappen incl. optionele focusgebieden max 2 + toelichting, stap 8 korte gezondheidscheck (4 PAR-Q-punten, bij ja: huisarts-vinkje), JS in site.js), betaling via Mollie (live sinds 9 dec 2026): `plan_pay_url` in `SITE` = herbruikbare Mollie-betaallink (€35, na betaling terug naar /nl/training-plan/) → klant gaat na versturen direct naar iDEAL. Casper koppelt betaling en vragenlijst zelf op naam/e-mail. Leeg maken = terug naar Moneybird-factuur. De formuliermail bevat veld `pt_app_code` (CBPLAN1:base64-JSON:END); de PT Business App leest die mails via Gmail en maakt er een schema-klant van. Veldnamen of volgorde van opties in de vragenlijst wijzigen? Dan ook de app (SQ_WEB) aanpassen.
- Niet aankomen: `CNAME` (www.casperboekee.com), DNS (staat bij Wix; MX-records zijn Google Workspace-mail).

## Gerelateerd
- `CaapiiCB/muaythaiamsterdam`: stuurt muaythaiamsterdam.com door naar /muay-thai/.
- Google Search Console: domeineigendom `casperboekee.com`.
- Prijzen PT: alleen/duo-schakelaar bij de prijzen. Alleen: €95 / €850 (10) / €350 per maand (4 sessies, min. 3 mnd, met extra's: vaste tijd, maandelijkse check-in + voortgangsrapport, WhatsApp-coaching, 1 sessie meenemen, welkomstpakket met 3 CB-items bij de start, pauzeren wanneer nodig). Duo: €120 / €1.100 / €480. Voorwaarden art. 7 (maandabonnement) en 8 (duotraining).
