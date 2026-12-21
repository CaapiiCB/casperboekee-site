"""Alle teksten en vaste gegevens van casperboekee.com op één plek.

Prijzen, contactgegevens en het formulier pas je hier aan; daarna `python3 build.py` draaien.
"""

SITE = {
    "base_url": "https://www.casperboekee.com/",
    "name": "Casper Boekee Personal Training",
    "person": "Casper Boekee",
    "email": "info@casperboekee.com",
    "phone_display": "+31 6 1552 4981",
    "phone_tel": "+31615524981",
    "whatsapp": "https://wa.me/31615524981",
    "instagram": "https://www.instagram.com/casperboekee/",
    # Locatie: footer toont alleen de stad. PT-locaties (sinds 9 dec 2026 met gymnaam, Caspers keuze) staan in "locations".
    "gym": "",
    # PT-locaties: naam, adres (leeg = alleen stadsdeel), stadsdeel, Google Maps-link.
    "locations": [
        {"name": "Patrick's Gym", "address": "Marius Bauerstraat 28, 1062 AR", "area": "Amsterdam West", "maps": "https://www.google.com/maps/search/?api=1&query=Patrick%27s+Gym+Marius+Bauerstraat+28+Amsterdam"},
        {"name": "The Body Studio Zuid", "address": "Heemstedestraat 12, 1058 NM", "area": "Amsterdam Zuid", "maps": "https://www.google.com/maps/search/?api=1&query=The+Body+Studio+Zuid+Heemstedestraat+12+Amsterdam"},
        {"name": "The Body Studio West", "address": "", "area": "Amsterdam West", "maps": "https://www.google.com/maps/search/?api=1&query=The+Body+Studio+West+Amsterdam"},
    ],
    # Credit voor Mory (trainingsmaatje op de foto's). Leeg = geen vermelding.
    "credit_name": "Morry",
    "credit_url": "https://open.spotify.com/artist/1CXa8YMTen75u0n1rvtk0u",
    "credit_instagram": "",
    "photo_name": "Elisabeth Melchior",
    "photo_url": "https://www.elisabethmelchior.com/",
    "street": "",
    "postcode": "",
    "city": "Amsterdam",
    "kvk": "89761286",
    # Google Bedrijfsprofiel "Casper Boekee Personal Training" (Maps + reviews)
    "maps": "https://www.google.com/maps?cid=5846212850580504025",
    # Online agenda voor de gratis kennismaking (bv. Google Agenda-afsprakenplanning of Cal.com).
    # Leeg = knop "Kies direct een tijd" wordt niet getoond.
    "booking_url": "",
    # Link "Schrijf een review". Leeg = automatisch (Google-reviewformulier via de place_id uit reviews.json,
    # anders het Google-profiel). Plak hier de link uit je Bedrijfsprofiel ("Vraag om reviews") om die te gebruiken.
    "review_url": "",
    "google_rating": "",
    "google_count": 0,
    "year": "2026",
    # Contactformulier (Web3Forms). Leeg = formulier staat in testmodus en verstuurt niets.
    "form_key": "a7fcf73f-2766-4a95-b37b-6831a1db2fb0",
    "form_endpoint": "https://api.web3forms.com/submit",
    # Bestaande koppelingen met Google Search Console en Bing, overgenomen van de Wix-site.
    "google_verification": "QxGgNyW0cyuzLlevlwItlIXFiYEFLnjOev5lOdkM6eo",
    "bing_verification": "2EDCC83D59D72E75CD29E96C48892E0F",
    # Prijzen (één plek)
    "price_single": "€95",
    "price_ten": "€850",
    "price_scan": "€250",
    "price_plan": "€35",
    # Mollie-betaallink voor het trainingsschema (€35). Leeg = oude route (factuur via Moneybird binnen 1 werkdag).
    # Ingevuld = na de vragenlijst gaat de klant direct naar deze link om met iDEAL te betalen.
    "plan_pay_url": "https://payment-links.mollie.com/payment/E8bSaqSLzoz5RcxNhDxh4",
    # Btw: "btw" = btw-plichtig (prijzen incl. 21% btw, btw-id in de footer); "kor" = kleineondernemersregeling (geen btw).
    "vat_mode": "btw",
    "vat_rate": "21",
    # Btw-identificatienummer (NL123456789B01). Leeg = niet getoond. Invullen zodra bekend!
    "vat_id": "NL004754865B69",
    # Voorwaarden (ook gebruikt in teksten): rittenkaart geldig in maanden, betaaltermijn in dagen, minimumleeftijd zonder ouder.
    "pack_months": 6,
    "pay_days": 14,
    "min_age": 16,
    # Performance Scan nog niet te boeken: True = label "Binnenkort" + wachtlijst. Zet op False zodra je hem aanbiedt.
    "scan_soon": True,
    # Performance Scan op de site tonen? False = verborgen (pagina, menu, prijzen); alle teksten blijven hieronder bewaard.
    "show_scan": False,
    # Later: link naar de klantomgeving van het PT-systeem. Leeg = knop wordt niet getoond.
    "client_portal_url": "",
    # GoatCounter (cookievrije bezoekersteller): alleen de accountnaam, bv. "casperboekee". Leeg = uit.
    "goatcounter": "casperboekee",
    # Reviews en clips: leeg = blok wordt niet getoond.
    # Google-reviews: staan in reviews.json (wordt dagelijks automatisch bijgewerkt door update_reviews.py).
    "reviews": [],
    "clips": [{"src": "assets/video/padwork.mp4", "poster": "assets/img/casper-boekee-personal-trainer-padwork-poster.jpg", "w": 720, "h": 1280}],
}

# Reviews uit reviews.json laden (score, aantal en de reviews zelf).
import json as _json, pathlib as _pl
try:
    _rv = _json.loads((_pl.Path(__file__).parent / "reviews.json").read_text())
    SITE["reviews"] = _rv.get("reviews", [])
    SITE["google_rating"] = _rv.get("rating", "")
    SITE["google_count"] = _rv.get("count", 0)
    if not SITE["review_url"] and _rv.get("place_id"):
        SITE["review_url"] = "https://search.google.com/local/writereview?placeid=" + _rv["place_id"]
except FileNotFoundError:
    pass
SITE["review_url"] = SITE["review_url"] or SITE["maps"]

# Zin over de bezoekersteller in de privacyverklaring (alleen als GoatCounter aanstaat).
_GC_EN = " To see how the website is used, I count visits with GoatCounter. It uses no cookies and stores no personal data or full IP addresses, so you can't be identified." if SITE["goatcounter"] else ""
_GC_NL = " Om te zien hoe de website gebruikt wordt, tel ik bezoeken met GoatCounter. Dat gebruikt geen cookies en bewaart geen persoonsgegevens of volledige IP-adressen, dus je bent niet herkenbaar." if SITE["goatcounter"] else ""

EN = {
    "lang": "en",
    "html_lang": "en",
    "other_label": "Nederlands",
    "skip": "Skip to content",
    "menu": "Menu",
    "close": "Close",
    "nav": {
        "personal-training": "Personal Training",
        "muay-thai": "Muay Thai",
        "performance-scan": "Performance Scan",
        "prices": "Prices",
        "contact": "Contact",
    },
    "cta_short": "Free intro call",
    "cta": "Free intro call",
    "cta_wa": "WhatsApp me",
    "cta_note": "Free · 10-minute call · No obligation",
    "logo_sub": ["Personal", "Trainer"],
    "whatsapp_text": "Hi Casper, I'm interested in personal training",
    "more": "More",
    "chips": ["Certified (Fitvak A&B)", "NASM-trained", "100% 1-on-1"],
    "meta": {
        "home": {
            "title": "Personal Trainer Amsterdam | Muay Thai & Strength | Casper Boekee",
            "desc": "1-on-1 personal training in Amsterdam: Muay Thai, strength & conditioning and functional training. Certified personal trainer in Amsterdam. Book a free intro call.",
        },
        "personal-training": {
            "title": "Personal Training Amsterdam | Functional Strength | Casper Boekee",
            "desc": "1-on-1 personal training in Amsterdam. Work towards getting stronger, fitter and moving with less pain, with a clear plan and measurable progress. Free intro call.",
        },
        "muay-thai": {
            "title": "Muay Thai Training Amsterdam | 1-on-1 | Casper Boekee",
            "desc": "1-on-1 Muay Thai training in Amsterdam: technique, padwork and conditioning, from complete beginner to advanced. Free intro call.",
        },
        "performance-scan": {
            "title": "Performance Scan Amsterdam (coming soon) | Casper Boekee",
            "desc": "Coming soon: a 90-minute performance assessment in Amsterdam with 20+ measurements of body composition, posture, mobility, strength and conditioning, with heart rate monitoring. Personal report and training plan. €250.",
        },
        "contact": {
            "title": "Contact & Free Intro Call | Casper Boekee",
            "desc": "Book a free 10-minute intro call with personal trainer Casper Boekee in Amsterdam. Use the form, WhatsApp or email.",
        },
        "privacy": {
            "title": "Privacy | Casper Boekee",
            "desc": "How Casper Boekee Personal Training handles the details you send through the contact form.",
        },
        "disclaimer": {
            "title": "Disclaimer | Casper Boekee",
            "desc": "Disclaimer of Casper Boekee Personal Training: information on this website, no medical advice, training responsibility and liability.",
        },
        "terms": {
            "title": "Terms and Conditions | Casper Boekee",
            "desc": "Terms and conditions of Casper Boekee Personal Training: booking, cancelling, payment, validity of packages, refunds, right of withdrawal, health and liability.",
        },
    },
    "home": {
        "eyebrow": "Personal trainer · Amsterdam",
        "lockup": ["Muay Thai", "& Functional Strength", "Personal Training"],
        "lead": "1-on-1 personal training in Amsterdam. We work towards getting you stronger, fitter and moving with less pain, with a clear plan and measurable progress.",
        "hero_alt": "Casper Boekee holding Thai pads for a client in the ring",
        "services_eyebrow": "Training",
        "services_h": "Two disciplines, one plan for you",
        "band": "Muay Thai, muscle, fat loss or strength: we work towards your goal.",
        "band_alt": "Clinch work during a Muay Thai session",
        "gallery_eyebrow": "In the ring",
        "gallery_h": "Muay Thai, up close",
        "strength_eyebrow": "Functional Strength",
        "strength_h": "Coaching on every rep",
        "credit": ("In the photos: ", ", DJ/artist.", "Listen on Spotify"),
        "reviews_eyebrow": "Reviews",
        "reviews_h": "What clients say",
        "reviews_line": "Google reviews",
        "review_via": "Google review",
        "reviews_all": "Read all reviews on Google",
        "reviews_write": "Write a review",
        "reviews_more": "Show more reviews",
        "reviews_less": "Show fewer reviews",
        "reviews_note": "Reviews shown in their original language.",
        "mosaic_alt": "Personal training and Muay Thai with Casper Boekee",
    },
    "services": {
        "pt": {
            "title": "Functional Strength",
            "sub": "Personal training · strength & stability",
            "text": "Increase your strength, balance and endurance with functional strength training, built around your goal.",
            "meta": "60 min · 1-on-1",
            "link": "More about Functional Strength",
            "alt": "Portrait of Casper Boekee holding Thai pads",
        },
        "mt": {
            "title": "Muay Thai",
            "sub": "Personal training · technique & padwork",
            "text": "Learn traditional, authentic Muay Thai and refine your technique. From your first jab to advanced technique.",
            "meta": "60 min · 1-on-1",
            "link": "More about Muay Thai",
            "alt": "Kick drill on the pads during a Muay Thai session",
        },
        "scan": {
            "title": "Performance Scan",
            "text": "20+ measurements of your body composition, posture, mobility, strength and conditioning. With a personal report and training plan.",
            "meta": "90 min · €250",
            "link": "More about the scan",
        },
    },
    "how": {
        "eyebrow": "How it works",
        "h": "From first meeting to measurable progress",
        "steps": [
            ("Intro call & trial session", "A free 10-minute phone call about your goals, your background and what has or hasn't worked before. If it clicks, you try a free 30-minute session at the gym."),
            ("Screening", "With a 10-session package I measure your starting point: movement, strength, mobility and posture. For a single session we do a short check."),
            ("Your plan", "You get a clear training plan built around your goal, schedule and body."),
            ("Train & track", "We train 1-on-1 and re-test regularly, so you see your progress in numbers."),
        ],
    },
    "prices": {
        "eyebrow": "Prices",
        "plan": {"title": "Training plan without PT", "meta": "Personal plan as a PDF · you train on your own", "text": "Prefer to train on your own? Fill in a short questionnaire and I put together a personal training plan for you. Not generated, but checked and adjusted by me.", "cta": "Request a plan"},
        "biz": {"eyebrow": "For companies", "h": "Corporate training & bootcamps", "text": "Muay Thai or functional bootcamps for your team, at your location or outdoors.", "cta": "Request a quote", "excl": "excl. VAT",
            "packs": [
                {"tag": "Team outing", "name": "Team-building bootcamp", "amt": "€495", "per": "one-off", "meta": "60 min · up to 12 people · +€35 per extra person (max. 20)",
                 "plus": ["Muay Thai or functional", "Team challenges with scores", "All equipment included"]},
                {"tag": "Every week", "name": "Weekly company bootcamp", "amt": "€175", "per": "per session", "meta": "60 min · up to 12 people · minimum 3 months",
                 "plus": ["A different theme every week", "At your location or outdoors", "Invoiced per quarter"]},
            ],
            "note": "Business prices are excl. 21% VAT. Venue hire and travel outside Amsterdam by arrangement."},
        "h": "Clear prices",
        "single": {"qty": "1", "unit": ["PT", "session"], "meta": "60 minutes · 1-on-1 · Muay Thai or Functional Strength"},
        "ten": {
            "qty": "10", "unit": ["PT", "sessions"], "tag": "Most chosen",
            "meta": "€85 per session · save €100 · 60 minutes · 1-on-1 · including:",
            "plus": ["Movement screening at the start (squat analysis and targeted tests)", "NASM performance tests when they fit your goal: push-ups, jumps, sprint, agility or a strength test", "Personal training plan built around your goal and your OPT phase", "3D anatomy based on your screening: see which muscles we strengthen and stretch", "Re-tests along the way, so you see your progress in numbers"],
        },
        "scan": "Performance Scan · 90 min · €250. Fully deducted when you start a 10-session package or coaching programme within 14 days.",
        "pay": "You'll receive an invoice by email, payable within 14 days by iDEAL or bank transfer. A package is paid before the first session.",
        "valid": "A 10-session package is valid for 6 months. Cancel or reschedule free of charge up to 24 hours in advance.",
        "terms_link": "Terms and conditions",
        "start": "Not sure yet? Start with a free 10-minute intro call.",
    },
    "about": {
        "eyebrow": "About me",
        "h": "I'm Casper.",
        "p": [
            "I'm a certified personal trainer and fitness instructor from Amsterdam (Fitvak A&B certified, NASM-trained). I combine Muay Thai, strength & conditioning and functional performance training to help you build real power, endurance and conditioning.",
            "My goal is for you to become stronger, fitter, more confident and more disciplined, physically and mentally. I coach complete beginners as well as advanced athletes, and everyone gets a plan with progress you can measure.",
            "I've been coaching personal training, strength & conditioning and Muay Thai in Amsterdam for over three years.",
        ],
        "alt": "Casper Boekee with Thai pads and belly pad",
        "chips": ["3+ years coaching", "Beginners to advanced", "NASM-trained"],
    },
    "app": {
        "eyebrow": "Included with the 10-session package",
        "h": "My own coaching app",
        "p": "Included with the 10-session package: my own coaching app, so you see what we work on and why.",
        "items": [
            ("Movement screening", "A squat analysis shows what we strengthen and stretch."),
            ("Your training phase", "Your phase in the NASM OPT model, from stability to power."),
            ("3D anatomy, built on your screening", "Your own screening in 3D: orange = stretch, blue = strengthen."),
            ("Plan & re-tests", "Your plan as a PDF, goals and re-tests along the way."),
        ],
        "shots": [("app-opt", "The five OPT phases in the app", "OPT phases"), ("app-anatomy", "3D anatomy in the app: overactive muscles in orange, underactive muscles in blue", "Orange = stretch · Blue = strengthen")],
        "note": "Single sessions: personal coaching without the app.",
        "credit": "3D anatomy: BodyParts3D © DBCLS (CC BY 4.0), Z-Anatomy (CC BY-SA 4.0).",
    },
    "gallery_alts": {
        "g-elbowside": "Elbow strike on the pads, seen from the side",
        "g-gloveclose": "Close-up of a glove landing on a Thai pad",
        "g-intense": "Casper Boekee looking through raised Thai pads",
        "g-elbowcorner": "Elbow drill in the corner of the ring",
        "g-clinch": "Clinch drill in the ring",
        "g-smile": "Casper Boekee smiling behind the Thai pads while a client punches",
        "g-face": "Close-up of Casper Boekee between the Thai pads",
        "card-pt2": "Casper Boekee and a client during a mobility exercise in the gym",
        "n-carry": "Casper Boekee explaining technique during a kettlebell carry",
        "n-ohpress": "Casper Boekee guiding a client's arms during a dumbbell overhead press",
        "n-lunge": "Coaching a split squat with a Bulgarian bag",
        "n-cable": "Casper Boekee adjusting a cable exercise for a client",
        "n-lungecue": "Casper Boekee giving a cue during a lunge with a Bulgarian bag",
                "n-spot": "Spotting a client during a dumbbell bench press",
        "n-cablesmile": "Casper Boekee coaching a kneeling cable row",
        "n-cue": "Casper Boekee correcting arm position during a dumbbell press",
        "n-spotwide": "Casper Boekee spotting a dumbbell bench press",
        "n-stretch": "Casper Boekee guiding a hamstring stretch",
        "n-guard": "Casper Boekee smiling with his guard up",
        "n-back": "Casper Boekee carrying kettlebells, Muay Thai print on his hoodie",
        "n-product": "CB Personal Trainer water bottle on the gym floor",
        "n-observe": "Casper Boekee watching a client's technique on the lat pulldown",
        "n-reps": "Casper Boekee counting the last reps during a leg press",
        "n-overhead": "Checking overhead position during a dumbbell press",
        "n-portrait": "Portrait of personal trainer Casper Boekee",
        "n-smile": "Casper Boekee smiling during a cable exercise",
        "n-profile": "Casper Boekee with his CB water bottle",
    },
    "faq": {
        "eyebrow": "FAQ",
        "h": "Frequently asked questions",
        "items": {
            "results": ("What results can I expect?", "We work towards getting you stronger, fitter and moving with less pain, with progress you can measure. We test at the start and re-test regularly, so you see what has changed in numbers. How fast you progress depends on your starting point, how often you train and what you do outside the gym, so I can't promise a specific result."),
            "one": ("Is the training 1-on-1?", "Yes. Every session is 1-on-1, tailored to your goal and level."),
            "coaching": ("What does the coaching look like?", "You get a clear plan instead of random workouts. We start with an intro and an assessment, then train 1-on-1 and re-test regularly, so your progress stays visible."),
            "mt": ("Do you offer Muay Thai sessions?", "Yes. You can book Muay Thai on its own or combine it with strength training, depending on your goal."),
            "mt_expect": ("What can I expect from a Muay Thai session?", "Technique, padwork and conditioning, built up step by step. You learn to punch, kick, knee and elbow properly, and you get fitter while doing it."),
            "beginners": ("Is Muay Thai suitable for beginners?", "Absolutely. I coach complete beginners to advanced athletes, step by step."),
            "where": ("Where do the sessions take place?", "At one of three fully equipped gyms in Amsterdam: Patrick's Gym (West), The Body Studio Zuid or The Body Studio West. We pick the location that suits you best during your intro call. Prefer to train at home? That's possible too."),
            "book": ("How do I book a session?", "Request a free intro call through the form or send a WhatsApp. I'll get back to you personally within 24 hours, and after the call we plan your free trial session."),
            "pay": ("How do I pay?", "You'll receive an invoice by email, payable within 14 days by iDEAL or bank transfer. A 10-session package is paid before the first session; single sessions are invoiced afterwards. Prices include 21% VAT."),
        },
    },
    "contact": {
        "eyebrow": "Free intro call",
        "h": "Let's talk.",
        "lead": "Start with a free 10-minute phone call. We talk about your goal and see if we're a match. If it clicks, we plan a free 30-minute trial session at the gym. No strings attached.",
        "points": ["Free 10-minute phone call", "Then a free trial session in Amsterdam", "Personal reply within 24 hours"],
        "direct": "Prefer to get in touch directly?",
        "book_q": "Rather pick a time yourself?",
        "book_btn": "Choose a time in my calendar",
        "alt": "Casper Boekee with Thai pads",
        "form": {
            "name": "Name",
            "email": "Email",
            "phone": "Phone",
            "phone_opt": "Phone (optional)",
            "start": "How would you like to start?",
            "start_opts": [("call", "Free intro call", "10 min by phone · recommended"), ("trial", "Straight to a free trial session", "30 min at the gym")],
            "when": "Best time to call",
            "when_opts": ["No preference", "Morning", "Afternoon", "Evening"],
            "interest": "What would you like to train? (all 1-on-1)",
            "options": ["Functional Strength", "Muay Thai", "Both: Muay Thai & Functional Strength", "Personal training at home", "Training plan without PT (€35)", "Corporate training", "Performance Scan", "Something else / not sure yet"],
            "message": "Your goal",
            "placeholder": "Tell me briefly what you want to achieve",
            "submit": "Send request",
            "sending": "Sending…",
            "privacy": "I only use your details to reply to your request. Under 16? Ask a parent or guardian to send the request.",
            "privacy_link": "Privacy statement",
            "terms_link": "Terms and conditions",
            "invalid": "Please check the highlighted fields.",
            "success": "Thanks! Your request is in. I'll get back to you personally.",
            "error": "Something went wrong. Please send a WhatsApp or email info@casperboekee.com.",
            "demo": "Test mode: the form isn't connected yet, so nothing was sent.",
            "subject": "New intro call request via casperboekee.com",
        },
        "labels": {"whatsapp": "WhatsApp", "email": "Email", "phone": "Phone", "location": "Location", "route": "Open in Google Maps", "instagram": "Instagram"},
    },
    "footer": {
        "kvk": "Chamber of Commerce",
        "rights": "All rights reserved.",
        "privacy": "Privacy",
        "terms": "Terms",
        "vat": "VAT ID",
        "portal": "Client login",
        "photo": "Photography",
    },
    "soon": "Coming soon",
    "scan_soon": {
        "note": "The Performance Scan launches soon. Join the waitlist and you'll be the first to know when you can book it.",
        "prices": "Performance Scan · 90 min · €250 · coming soon. Fully deducted when you start a 10-session package or coaching programme within 14 days.",
        "cta": "Join the waitlist",
        "cta_p": "Send me a message through the form or WhatsApp and I'll let you know as soon as the scan is available.",
        "option": "Performance Scan (waitlist)",
    },
    "cta_band": {"h": "Book your free intro call today", "p": "10 minutes on the phone, free and without obligation. We talk about your goal and see if we're a match."},
    "pt": {
        "eyebrow": "Personal training · Amsterdam",
        "h1": "Personal Training",
        "sub": "Functional Strength",
        "lead": "Working towards stronger, fitter and moving with less pain. You train 1-on-1 with a plan built around your goal, your schedule and your body.",
        "hero_alt": "Casper Boekee guiding a client during a dumbbell overhead press",
        "feat_eyebrow": "What we work on",
        "feat_h": "Strength you can use.",
        "features": [
            ("Strength", "Build muscle and get stronger with free weights and gym equipment, at a level that fits you."),
            ("Movement", "Better mobility, posture and balance, so you move more easily and with less pain."),
            ("Conditioning", "More endurance and energy, in the gym and in daily life."),
            ("Body composition", "Lose weight or build muscle with a plan you can stick to."),
        ],
        "who_eyebrow": "Who it's for",
        "who_h": "For every level",
        "who": [
            "You're new to the gym and want to start the right way.",
            "You've trained before but miss structure and progress.",
            "You want to move with less pain and feel stronger in daily life.",
            "You're a runner or recreational athlete and want to perform better.",
            "You want to stay strong and fit as you get older.",
        ],
        "session_eyebrow": "In the gym",
        "session_h": "What a session looks like",
        "session_p": "Every session takes 60 minutes and is fully 1-on-1. We follow your plan, I coach your technique on every exercise and we keep track of your progress, so each session builds on the last.",
        "mid_alt": "Casper Boekee checking a client's knee position during a weighted lunge",
        "faq": ["results", "one", "coaching", "where", "book", "pay"],
    },
    "mt": {
        "eyebrow": "Muay Thai · Amsterdam",
        "h1": "Muay Thai",
        "sub": "Technique, Padwork & Conditioning",
        "lead": "Learn traditional, authentic Muay Thai and refine your technique in 1-on-1 sessions. From complete beginner to advanced.",
        "hero_alt": "Kick drill on the Thai pads in the ring",
        "feat_eyebrow": "The training",
        "feat_h": "What you train",
        "features": [
            ("Technique", "Stance, footwork, punches, kicks, knees, elbows and clinch. Step by step, with attention to detail."),
            ("Padwork", "Rounds on the pads with direct feedback, so technique becomes timing and power."),
            ("Conditioning", "Muay Thai conditioning that makes you fitter and sharper."),
            ("Strength for Muay Thai", "Strength & conditioning that supports your Muay Thai: more power, better balance, fewer weak spots."),
        ],
        "who_eyebrow": "Who it's for",
        "who_h": "For every level",
        "levels": [
            ("Beginner", "Never trained before? We start with the basics and build from there."),
            ("Getting fit", "Want to get fit with a sport that stays interesting? Muay Thai trains your whole body."),
            ("Advanced", "Already training Muay Thai? We sharpen your technique and work on your weak points."),
        ],
        "combine": "You can book Muay Thai on its own or combine it with strength training, depending on your goal.",
        "clips_eyebrow": "Clips",
        "clips_h": "Padwork in the ring",
        "clips_p": "Sharp technique, real power and feedback on every round. This is what a 1-on-1 Muay Thai session with me looks like.",
        "clips_placeholder": "Your padwork video goes here.",
        "faq": ["mt", "mt_expect", "beginners", "where", "book"],
    },
    "scan": {
        "eyebrow": "Performance Scan · Amsterdam",
        "h1": "Performance Scan",
        "sub": "Your complete baseline",
        "lead": "More than 20 measurements of your body, movement, strength and fitness. Know exactly where you stand, and what to do next.",
        "intro": "Not a quick weigh-in, but a full 90-minute assessment. I measure your starting values, body composition, posture, mobility, strength and conditioning with professional equipment, then turn the results into a clear report and a personal training plan.",
        "disclaimer": "The Performance Scan is a fitness and performance assessment, not a medical examination, and it doesn't give a diagnosis. If a measurement stands out, I'll advise you to check with your GP before we start training.",
        "facts": [("Duration", "90 min"), ("Measurements", "20+"), ("Investment", "€250")],
        "hero_alt": "Casper Boekee holding Thai pads in the ring, in black and white",
        "feat_eyebrow": "The assessment",
        "feat_h": "What we test",
        "tests": [
            ("Pre-training screening", "A standard check before we start training, just like in any professional gym.", ["Resting heart rate", "Blood pressure", "Height and body weight"]),
            ("Body composition", "Measured with a skinfold caliper and tape, not estimated by a scale.", ["Body fat percentage (skinfold measurement)", "Circumferences: waist, hips, chest, arms and thighs", "Waist-to-hip ratio"]),
            ("Posture", "A static posture analysis of five key areas.", ["Head position", "Shoulders", "Upper back", "Pelvic position", "Alignment of legs and feet"]),
            ("Movement & mobility", "How well you move, measured in degrees with a goniometer.", ["Overhead squat assessment", "Shoulder mobility", "Hip mobility", "Hamstring flexibility", "Ankle mobility"]),
            ("Strength & stability", "Tested at your level, left and right.", ["Grip strength with a hand dynamometer", "Single-leg balance", "Core stability", "NASM performance tests: push-ups, jumps, sprint, agility and strength at your level"]),
            ("Conditioning", "A cardio test with live heart rate monitoring (Polar H10).", ["Cardio test with heart rate zones", "Heart rate recovery", "Estimated VO2max"]),
        ],
        "get_eyebrow": "What you get",
        "get_h": "Results you can act on",
        "deliverables": [
            ("Personal report", "All your results in one clear report, compared with fitness norms for your age and sex."),
            ("Top 3 priorities", "What matters most for your goal right now, and why."),
            ("Training plan", "Concrete training recommendations you can start with straight away."),
            ("Review call", "20 to 30 minutes to go through your report and options together."),
        ],
        "how_eyebrow": "How it works",
        "how_h": "From intake to action plan",
        "steps": [
            ("Intake form", "Fill in the intake form, so I know your goals, history and any injuries."),
            ("The scan", "75 to 90 minutes, adjusted to your level."),
            ("Your report", "Your personal report within 48 hours: results, your top 3 priorities and an action plan."),
            ("Review call", "A 20 to 30 minute call to go through your report and options."),
        ],
        "invest_eyebrow": "Investment",
        "invest_h": "€250",
        "invest_p": "Start a 10-session package or a coaching programme within 14 days and the full €250 is deducted.",
        "cta": "Plan your scan",
        "cta_btn": "Send a message",
        "cta_p": "Send me a message through the contact form or WhatsApp to plan your scan.",
    },
    "contact_page": {
        "eyebrow": "Contact",
        "h1": "Get in touch",
        "lead": "Questions about Muay Thai, strength training or personal coaching? Send me a message and let's talk about your goal.",
    },
    "privacy": {
        "eyebrow": "Privacy",
        "h1": "Privacy statement",
        "updated": "Last updated: 4 December 2026",
        "sections": [
            ("Who I am", ["Casper Boekee Personal Training, Marius Bauerstraat 28, 1062 AR Amsterdam. Chamber of Commerce number 89761286. I'm responsible for how your data is handled. Questions about your data: info@casperboekee.com."]),
            ("When you send the contact form", ["I receive your name, email address, phone number (if you fill it in), what you're interested in and your message. I use these only to reply to your request to call you and to plan your trial session or training. Legal basis: the steps you ask me to take before we enter into an agreement (article 6(1)(b) GDPR).", "Please don't share medical details in the form. We discuss those in person during the intake.", "I don't use your details for newsletters or advertising."]),
            ("When you request a training plan", ["Through the questionnaire I receive your name, email, phone number (if you fill it in), age, goal, training experience and schedule, any injuries or complaints, and your answers to the short health check. I only use health information with your explicit consent and only to make your plan. Legal basis: the agreement and your consent. I keep the data until 1 year after delivering the plan, or shorter if you ask."]),
            ("When you become a client", ["I keep your contact details, your intake, your training plan, what we trained and your test results, so I can coach you and send invoices. Legal basis: the agreement we have. I'm legally required to keep invoices for 7 years.", "Details about your health, such as injuries, complaints or medication, are special-category data. I record them only with your explicit consent and only to make your training safe and suitable. You can withdraw that consent at any time; I'll then delete them."]),
            ("How long", ["A request through the form: until it has been handled. If you don't become a client, I delete it within 12 months.", "Client details: up to 2 years after your last session, so we can pick up where we left off if you return. Invoices: 7 years, as required by tax law."]),
            ("Who else processes your data", ["Web3Forms delivers the contact form to my mailbox. My email and calendar are hosted by Google. This website is hosted by GitHub Pages, which logs visitors' IP addresses for security." + _GC_EN, "Web3Forms and Google may process data outside the EU, for example in the United States. That only happens with the safeguards the GDPR requires, such as the EU-US Data Privacy Framework or the European Commission's standard contractual clauses.", "The fonts of this website are hosted on my own site, so no data is sent to Google Fonts. This website doesn't use tracking cookies."]),
            ("Under 16", ["If you're under 16, I only process your details with permission from a parent or guardian. Ask them to send the request."]),
            ("Photos and videos", ["I only publish photos or videos in which you're recognisable, for example on Instagram or this website, with your prior permission. You can withdraw it at any time, and I'll remove the images as soon as possible."]),
            ("Your rights", ["You can ask me to see, correct, delete or transfer your data, to limit its use or to object, and you can withdraw your consent at any time: email info@casperboekee.com. You can also file a complaint with the Dutch Data Protection Authority (Autoriteit Persoonsgegevens)."]),
            ("Security", ["Your data is stored in secured accounts that only I have access to."]),
        ],
    },
    "disclaimer": {
        "eyebrow": "Disclaimer",
        "h1": "Disclaimer",
        "updated": "Last updated: 2 October 2026",
        "sections": [
            ("Information on this website", ["The information on casperboekee.com is general and meant as information only. It is not personal advice and not medical advice. I do my best to keep everything correct and up to date, but I can't guarantee that it is always complete or free of errors.", "Prices and offers on this website may change. The price that applies is the one we agree on before you start."]),
            ("Not medical advice", ["I am a personal trainer, not a doctor or physiotherapist. My training, assessments and advice are not a medical examination and don't give a diagnosis.", "Do you have a medical condition, an injury, high blood pressure, heart problems, are you pregnant or taking medication? Check with your GP or specialist before you start training. Let me know about anything that may affect your training, so I can adjust it."]),
            ("Training and your own responsibility", ["Training always carries some risk of injury. I coach carefully and adjust every session to your level, but you are responsible for telling me how you feel and for stopping when something doesn't feel right.", "Follow my instructions during sessions and tell me straight away if you feel pain, dizziness or anything unusual."]),
            ("Liability", ["I am not liable for damage or injury resulting from the use of information on this website, or from training outside my supervision.", "This doesn't limit liability that by law cannot be limited, such as damage caused by intent or gross negligence.", "For sessions, packages and the Performance Scan, the terms and conditions on this website apply."]),
            ("Links to other websites", ["This website links to other websites, such as Instagram, WhatsApp and Google Maps. I am not responsible for the content or privacy practices of those websites."]),
            ("Copyright", ["All texts, photos and videos on this website belong to Casper Boekee Personal Training, unless stated otherwise. You may not copy or use them without my written permission."]),
            ("Questions", ["Questions about this disclaimer? Email info@casperboekee.com."]),
        ],
    },
    "notfound": {"h1": "Page not found", "p": "This page doesn't exist (any more).", "link": "Back to home"},
}

NL = {
    "lang": "nl",
    "html_lang": "nl",
    "other_label": "English",
    "skip": "Naar de inhoud",
    "menu": "Menu",
    "close": "Sluiten",
    "nav": {
        "personal-training": "Personal Training",
        "muay-thai": "Muay Thai",
        "performance-scan": "Performance Scan",
        "prices": "Prijzen",
        "contact": "Contact",
    },
    "cta_short": "Gratis belafspraak",
    "cta": "Gratis kennismakingsgesprek",
    "cta_wa": "Stuur een WhatsApp",
    "cta_note": "Gratis · 15 min bellen · Vrijblijvend",
    "logo_sub": ["Personal", "Trainer"],
    "whatsapp_text": "Hoi Casper, ik heb interesse in personal training",
    "more": "Meer",
    "chips": ["Gecertificeerd (Fitvak A&B)", "NASM-opgeleid", "100% 1-op-1"],
    "meta": {
        "home": {
            "title": "Personal Trainer Amsterdam | Muay Thai & Kracht | Casper Boekee",
            "desc": "1-op-1 personal training in Amsterdam: Muay Thai, strength & conditioning en functionele training. Gecertificeerd personal trainer in Amsterdam. Plan een gratis kennismakingsgesprek.",
        },
        "personal-training": {
            "title": "Personal Training Amsterdam | Functional Strength | Casper Boekee",
            "desc": "1-op-1 personal training in Amsterdam. Werk aan sterker en fitter worden en bewegen met minder pijn, met een duidelijk plan en meetbare progressie. Gratis kennismaking.",
        },
        "muay-thai": {
            "title": "Muay Thai Training Amsterdam | 1-op-1 | Casper Boekee",
            "desc": "1-op-1 Muay Thai-training in Amsterdam: techniek, padwork en conditie, van complete beginner tot gevorderd. Gratis kennismakingsgesprek.",
        },
        "performance-scan": {
            "title": "Performance Scan Amsterdam (binnenkort) | Casper Boekee",
            "desc": "Binnenkort: een performance assessment van 90 minuten in Amsterdam met 20+ metingen van lichaamssamenstelling, houding, mobiliteit, kracht en conditie, met hartslagmeting. Persoonlijk rapport en trainingsplan. €250.",
        },
        "contact": {
            "title": "Contact & gratis kennismakingsgesprek | Casper Boekee",
            "desc": "Plan een gratis kennismakingsgesprek van 10 minuten met personal trainer Casper Boekee in Amsterdam. Via het formulier, WhatsApp of e-mail.",
        },
        "privacy": {
            "title": "Privacy | Casper Boekee",
            "desc": "Hoe Casper Boekee Personal Training omgaat met de gegevens die je via het contactformulier stuurt.",
        },
        "disclaimer": {
            "title": "Disclaimer | Casper Boekee",
            "desc": "Disclaimer van Casper Boekee Personal Training: informatie op deze website, geen medisch advies, eigen verantwoordelijkheid en aansprakelijkheid.",
        },
        "terms": {
            "title": "Algemene voorwaarden | Casper Boekee",
            "desc": "Algemene voorwaarden van Casper Boekee Personal Training: boeken, afzeggen, betalen, geldigheid van de rittenkaart, geld terug, herroepingsrecht, gezondheid en aansprakelijkheid.",
        },
    },
    "home": {
        "eyebrow": "Personal trainer · Amsterdam",
        "lockup": ["Muay Thai", "& Functional Strength", "Personal Training"],
        "lead": "1-op-1 personal training in Amsterdam. Samen werken we eraan dat je sterker en fitter wordt en met minder pijn beweegt, met een duidelijk plan en meetbare progressie.",
        "hero_alt": "Casper Boekee houdt Thai pads vast voor een klant in de ring",
        "services_eyebrow": "Training",
        "services_h": "Twee disciplines, één plan voor jou",
        "band": "Muay Thai, spieren, afvallen of sterker worden: samen werken we aan jouw doel.",
        "band_alt": "Clinchwerk tijdens een Muay Thai-training",
        "gallery_eyebrow": "In de ring",
        "gallery_h": "Muay Thai van dichtbij",
        "strength_eyebrow": "Functional Strength",
        "strength_h": "Coaching bij elke herhaling",
        "credit": ("Op de foto's: ", ", DJ/artiest.", "Luister op Spotify"),
        "reviews_eyebrow": "Reviews",
        "reviews_h": "Wat klanten zeggen",
        "reviews_line": "Google-reviews",
        "review_via": "Google-review",
        "reviews_all": "Lees alle reviews op Google",
        "reviews_write": "Schrijf een review",
        "reviews_more": "Meer reviews tonen",
        "reviews_less": "Minder reviews tonen",
        "reviews_note": "Reviews in de taal waarin ze geschreven zijn.",
        "mosaic_alt": "Personal training en Muay Thai met Casper Boekee",
    },
    "services": {
        "pt": {
            "title": "Functional Strength",
            "sub": "Personal training · kracht & stabiliteit",
            "text": "Word sterker en verbeter je balans en uithoudingsvermogen met functionele krachttraining, afgestemd op jouw doel.",
            "meta": "60 min · 1-op-1",
            "link": "Meer over Functional Strength",
            "alt": "Portret van Casper Boekee met Thai pads",
        },
        "mt": {
            "title": "Muay Thai",
            "sub": "Personal training · techniek & padwork",
            "text": "Leer authentiek, traditioneel Muay Thai en verfijn je techniek. Van je eerste jab tot gevorderde techniek.",
            "meta": "60 min · 1-op-1",
            "link": "Meer over Muay Thai",
            "alt": "Trap-oefening op de pads tijdens een Muay Thai-training",
        },
        "scan": {
            "title": "Performance Scan",
            "text": "20+ metingen van je lichaamssamenstelling, houding, mobiliteit, kracht en conditie. Met een persoonlijk rapport en trainingsplan.",
            "meta": "90 min · €250",
            "link": "Meer over de scan",
        },
    },
    "how": {
        "eyebrow": "Zo werkt het",
        "h": "Van eerste kennismaking tot meetbare progressie",
        "steps": [
            ("Kennismaking & proeftraining", "Een gratis telefoongesprek van 10 minuten over je doelen, je achtergrond en wat eerder wel of niet werkte. Klikt het, dan probeer je een gratis proeftraining van 30 minuten in de gym."),
            ("Screening", "Bij de 10-rittenkaart meet ik je startpunt: beweging, kracht, mobiliteit en houding. Bij een losse sessie doen we een korte check."),
            ("Jouw plan", "Je krijgt een duidelijk trainingsplan, afgestemd op je doel, je agenda en je lichaam."),
            ("Trainen & meten", "We trainen 1-op-1 en testen regelmatig opnieuw, zodat je je vooruitgang in cijfers ziet."),
        ],
    },
    "prices": {
        "eyebrow": "Prijzen",
        "plan": {"title": "Trainingsschema zonder PT", "meta": "Persoonlijk schema als pdf · je traint zelfstandig", "text": "Liever zelf trainen? Vul een korte vragenlijst in en ik stel een persoonlijk trainingsschema voor je op. Niet zomaar gegenereerd, maar door mij nagekeken en aangepast.", "cta": "Vraag een schema aan"},
        "biz": {"eyebrow": "Voor bedrijven", "h": "Bedrijfstrainingen & bootcamps", "text": "Muay Thai of functionele bootcamps voor je team, op jullie locatie of buiten.", "cta": "Vraag een offerte aan", "excl": "excl. btw",
            "packs": [
                {"tag": "Teamuitje", "name": "Teambuilding-bootcamp", "amt": "€495", "per": "eenmalig", "meta": "60 min · tot 12 personen · +€35 per extra persoon (max. 20)",
                 "plus": ["Muay Thai of functional", "Teamchallenges met punten", "Alle materiaal inbegrepen"]},
                {"tag": "Elke week", "name": "Vaste bedrijfsbootcamp", "amt": "€175", "per": "per les", "meta": "60 min · tot 12 personen · minimaal 3 maanden",
                 "plus": ["Elke week een ander thema", "Op jullie locatie of buiten", "Facturatie per kwartaal"]},
            ],
            "note": "Prijzen voor bedrijven zijn excl. 21% btw. Locatiehuur en reistijd buiten Amsterdam in overleg."},
        "h": "Duidelijke prijzen",
        "single": {"qty": "1", "unit": ["PT-", "sessie"], "meta": "60 minuten · 1-op-1 · Muay Thai of Functional Strength"},
        "ten": {
            "qty": "10", "unit": ["PT-", "sessies"], "tag": "Meest gekozen",
            "meta": "€85 per sessie · bespaar €100 · 60 minuten · 1-op-1 · inclusief:",
            "plus": ["Bewegingsscreening bij de start (squatanalyse en gerichte tests)", "NASM-performancetests als ze bij je doel passen: push-ups, sprongen, sprint, wendbaarheid of een krachttest", "Persoonlijk trainingsplan, afgestemd op je doel en je OPT-fase", "3D-anatomie op basis van je screening: zie welke spieren we versterken en rekken", "Hertests onderweg, zodat je je progressie in cijfers ziet"],
        },
        "scan": "Performance Scan · 90 min · €250. Wordt volledig verrekend als je binnen 14 dagen start met een 10-sessiepakket of coachingtraject.",
        "pay": "Je ontvangt een factuur per e-mail, te betalen binnen 14 dagen met iDEAL of bankoverschrijving. Een pakket betaal je vóór de eerste sessie.",
        "valid": "Een 10-rittenkaart is 6 maanden geldig. Tot 24 uur van tevoren kun je kosteloos afzeggen of verzetten.",
        "terms_link": "Algemene voorwaarden",
        "start": "Nog niet zeker? Begin met een gratis kennismakingsgesprek van 10 minuten.",
    },
    "about": {
        "eyebrow": "Over mij",
        "h": "Ik ben Casper.",
        "p": [
            "Ik ben gecertificeerd personal trainer en fitnessinstructeur uit Amsterdam (gecertificeerd via Fitvak A&B, opgeleid via NASM). Ik combineer Muay Thai, strength & conditioning en functionele performancetraining, zodat jij echte kracht, uithoudingsvermogen en conditie opbouwt.",
            "Mijn doel is dat je sterker, fitter, zelfverzekerder en gedisciplineerder wordt, fysiek én mentaal. Ik coach complete beginners en gevorderden, en iedereen krijgt een plan met progressie die je kunt meten.",
            "Ik geef al ruim drie jaar personal training, strength & conditioning en Muay Thai in Amsterdam.",
        ],
        "alt": "Casper Boekee met Thai pads en buikpad",
        "chips": ["3+ jaar ervaring", "Van beginner tot gevorderd", "NASM-opgeleid"],
    },
    "app": {
        "eyebrow": "Inbegrepen bij de 10-rittenkaart",
        "h": "Mijn eigen coaching-app",
        "p": "Inbegrepen bij de 10-rittenkaart: mijn eigen coaching-app, zodat je ziet waar we aan werken en waarom.",
        "items": [
            ("Bewegingsscreening", "Een squatanalyse laat zien wat we versterken en rekken."),
            ("Jouw trainingsfase", "Jouw fase in het NASM OPT-model, van stabiliteit tot power."),
            ("3D-anatomie, op basis van jouw screening", "Jouw eigen screening in 3D: oranje = rekken, blauw = versterken."),
            ("Plan & hertests", "Je plan als pdf, doelen en hertests onderweg."),
        ],
        "shots": [("app-opt", "De vijf OPT-fases in de app", "OPT-fases"), ("app-anatomy", "3D-anatomie in de app: overactieve spieren in oranje, onderactieve spieren in blauw", "Oranje = rekken · Blauw = versterken")],
        "note": "Losse sessies: persoonlijke coaching zonder de app.",
        "credit": "3D-anatomie: BodyParts3D © DBCLS (CC BY 4.0), Z-Anatomy (CC BY-SA 4.0).",
    },
    "gallery_alts": {
        "g-elbowside": "Elleboogstoot op de pads, van opzij gezien",
        "g-gloveclose": "Close-up van een handschoen op een Thai pad",
        "g-intense": "Casper Boekee kijkt tussen opgeheven Thai pads door",
        "g-elbowcorner": "Elleboog-oefening in de hoek van de ring",
        "g-clinch": "Clinch-oefening in de ring",
        "g-smile": "Casper Boekee lacht achter de Thai pads terwijl een klant stoot",
        "g-face": "Close-up van Casper Boekee tussen de Thai pads",
        "card-pt2": "Casper Boekee en een klant tijdens een mobiliteitsoefening in de gym",
        "n-carry": "Casper Boekee legt techniek uit tijdens een kettlebell carry",
        "n-ohpress": "Casper Boekee begeleidt de armen van een klant bij een dumbbell overhead press",
        "n-lunge": "Coaching bij een split squat met een Bulgarian bag",
        "n-cable": "Casper Boekee stelt een kabeloefening af voor een klant",
        "n-lungecue": "Casper Boekee geeft een aanwijzing tijdens een lunge met een Bulgarian bag",
                "n-spot": "Spotten van een klant bij een dumbbell bench press",
        "n-cablesmile": "Casper Boekee coacht een geknielde kabelrow",
        "n-cue": "Casper Boekee corrigeert de armhouding bij een dumbbell press",
        "n-spotwide": "Casper Boekee spot een dumbbell bench press",
        "n-stretch": "Casper Boekee begeleidt een hamstringstretch",
        "n-guard": "Casper Boekee lacht met zijn guard omhoog",
        "n-back": "Casper Boekee met kettlebells, Muay Thai-print op zijn hoodie",
        "n-product": "CB Personal Trainer-bidon op de gymvloer",
        "n-observe": "Casper Boekee bekijkt de techniek van een klant bij de lat pulldown",
        "n-reps": "Casper Boekee telt de laatste herhalingen bij een leg press",
        "n-overhead": "Controle van de overhead-positie bij een dumbbell press",
        "n-portrait": "Portret van personal trainer Casper Boekee",
        "n-smile": "Casper Boekee lacht tijdens een kabeloefening",
        "n-profile": "Casper Boekee met zijn CB-bidon",
    },
    "faq": {
        "eyebrow": "FAQ",
        "h": "Veelgestelde vragen",
        "items": {
            "results": ("Welke resultaten kan ik verwachten?", "We werken eraan dat je sterker en fitter wordt en met minder pijn beweegt, met progressie die je kunt meten. We testen bij de start en daarna regelmatig opnieuw, zodat je in cijfers ziet wat er veranderd is. Hoe snel je vooruitgaat, hangt af van je startpunt, hoe vaak je traint en wat je buiten de gym doet, dus een specifiek resultaat kan ik niet beloven."),
            "one": ("Is de training 1-op-1?", "Ja. Elke sessie is 1-op-1 en afgestemd op jouw doel en niveau."),
            "coaching": ("Hoe ziet de coaching eruit?", "Je krijgt een duidelijk plan in plaats van losse workouts. We beginnen met een kennismaking en een assessment, trainen daarna 1-op-1 en testen regelmatig opnieuw, zodat je vooruitgang zichtbaar blijft."),
            "mt": ("Geef je ook Muay Thai-trainingen?", "Ja. Je kunt Muay Thai los boeken of combineren met krachttraining, afhankelijk van je doel."),
            "mt_expect": ("Wat kan ik verwachten van een Muay Thai-training?", "Techniek, padwork en conditie, stap voor stap opgebouwd. Je leert goed stoten, trappen, knieën en ellebogen, en je wordt er fitter van."),
            "beginners": ("Is Muay Thai geschikt voor beginners?", "Zeker. Ik coach complete beginners tot gevorderden, stap voor stap."),
            "where": ("Waar vinden de trainingen plaats?", "In een van drie volledig uitgeruste gyms in Amsterdam: Patrick's Gym (West), The Body Studio Zuid of The Body Studio West. Tijdens het kennismakingsgesprek kiezen we samen de locatie die het beste bij je past. Liever thuis trainen? Dat kan ook."),
            "book": ("Hoe boek ik een training?", "Vraag een gratis kennismakingsgesprek aan via het formulier of stuur een WhatsApp. Ik neem binnen 24 uur persoonlijk contact op, en na het gesprek plannen we je gratis proeftraining."),
            "pay": ("Hoe betaal ik?", "Je ontvangt een factuur per e-mail, te betalen binnen 14 dagen met iDEAL of bankoverschrijving. Een 10-rittenkaart betaal je vóór de eerste sessie; losse sessies factureer ik achteraf. Prijzen zijn inclusief 21% btw."),
        },
    },
    "contact": {
        "eyebrow": "Gratis kennismakingsgesprek",
        "h": "Even bellen?",
        "lead": "Begin met een gratis telefoongesprek van 10 minuten. We bespreken je doel en kijken of het klikt. Zo ja, dan plannen we een gratis proeftraining van 30 minuten in de gym. Je zit nergens aan vast.",
        "points": ["Gratis telefoongesprek van 10 minuten", "Daarna een gratis proeftraining in Amsterdam", "Persoonlijk antwoord binnen 24 uur"],
        "direct": "Liever direct contact?",
        "book_q": "Liever zelf direct een tijd kiezen?",
        "book_btn": "Kies een tijd in mijn agenda",
        "alt": "Casper Boekee met Thai pads",
        "form": {
            "name": "Naam",
            "email": "E-mail",
            "phone": "Telefoon",
            "phone_opt": "Telefoon (optioneel)",
            "start": "Hoe wil je beginnen?",
            "start_opts": [("call", "Gratis kennismakingsgesprek", "10 min bellen · aanbevolen"), ("trial", "Direct een gratis proeftraining", "30 min in de gym")],
            "when": "Beste moment om te bellen",
            "when_opts": ["Maakt niet uit", "Ochtend", "Middag", "Avond"],
            "interest": "Wat wil je trainen? (alles 1-op-1)",
            "options": ["Functional Strength", "Muay Thai", "Allebei: Muay Thai & Functional Strength", "Personal training aan huis", "Trainingsschema zonder PT (€35)", "Bedrijfstraining", "Performance Scan", "Iets anders / weet ik nog niet"],
            "message": "Je doel",
            "placeholder": "Vertel kort wat je wilt bereiken",
            "submit": "Verstuur aanvraag",
            "sending": "Versturen…",
            "privacy": "Ik gebruik je gegevens alleen om op je aanvraag te reageren. Jonger dan 16? Vraag je ouder of voogd om de aanvraag te versturen.",
            "privacy_link": "Privacyverklaring",
            "terms_link": "Algemene voorwaarden",
            "invalid": "Controleer de gemarkeerde velden.",
            "success": "Bedankt! Je aanvraag is binnen. Ik neem persoonlijk contact met je op.",
            "error": "Er ging iets mis. Stuur een WhatsApp of mail naar info@casperboekee.com.",
            "demo": "Testmodus: het formulier is nog niet gekoppeld, dus er is niets verstuurd.",
            "subject": "Nieuwe aanvraag kennismakingsgesprek via casperboekee.com",
        },
        "labels": {"whatsapp": "WhatsApp", "email": "E-mail", "phone": "Telefoon", "location": "Locatie", "route": "Open in Google Maps", "instagram": "Instagram"},
    },
    "footer": {
        "kvk": "KvK",
        "rights": "Alle rechten voorbehouden.",
        "privacy": "Privacy",
        "terms": "Voorwaarden",
        "vat": "Btw-id",
        "portal": "Klantomgeving",
        "photo": "Fotografie",
    },
    "soon": "Binnenkort",
    "scan_soon": {
        "note": "De Performance Scan start binnenkort. Zet je op de wachtlijst, dan hoor je als eerste wanneer je hem kunt boeken.",
        "prices": "Performance Scan · 90 min · €250 · binnenkort. Wordt volledig verrekend als je binnen 14 dagen start met een 10-sessiepakket of coachingtraject.",
        "cta": "Zet je op de wachtlijst",
        "cta_p": "Stuur me een bericht via het formulier of WhatsApp, dan laat ik het je weten zodra de scan beschikbaar is.",
        "option": "Performance Scan (wachtlijst)",
    },
    "cta_band": {"h": "Plan vandaag je gratis kennismakingsgesprek", "p": "10 minuten bellen, gratis en vrijblijvend. We bespreken je doel en kijken of het klikt."},
    "pt": {
        "eyebrow": "Personal training · Amsterdam",
        "h1": "Personal Training",
        "sub": "Functional Strength",
        "lead": "Werken aan sterker, fitter en bewegen met minder pijn. Je traint 1-op-1 met een plan dat past bij je doel, je agenda en je lichaam.",
        "hero_alt": "Casper Boekee begeleidt een klant bij een dumbbell overhead press",
        "feat_eyebrow": "Waar we aan werken",
        "feat_h": "Kracht waar je iets aan hebt.",
        "features": [
            ("Kracht", "Bouw spiermassa op en word sterker met vrije gewichten en apparatuur, op een niveau dat bij je past."),
            ("Beweging", "Betere mobiliteit, houding en balans, zodat je makkelijker en met minder pijn beweegt."),
            ("Conditie", "Meer uithoudingsvermogen en energie, in de gym en in het dagelijks leven."),
            ("Lichaamssamenstelling", "Afvallen of spiermassa opbouwen met een plan dat je volhoudt."),
        ],
        "who_eyebrow": "Voor wie",
        "who_h": "Voor elk niveau",
        "who": [
            "Je bent nieuw in de gym en wilt meteen goed beginnen.",
            "Je traint al langer, maar mist structuur en vooruitgang.",
            "Je wilt met minder pijn bewegen en je sterker voelen in het dagelijks leven.",
            "Je bent hardloper of recreatief sporter en wilt beter presteren.",
            "Je wilt sterk en fit blijven nu je ouder wordt.",
        ],
        "session_eyebrow": "In de gym",
        "session_h": "Zo ziet een sessie eruit",
        "session_p": "Elke sessie duurt 60 minuten en is volledig 1-op-1. We volgen jouw plan, ik coach je techniek bij elke oefening en we houden je progressie bij, zodat elke sessie voortbouwt op de vorige.",
        "mid_alt": "Casper Boekee let op de kniestand van een klant tijdens een lunge met gewicht",
        "faq": ["results", "one", "coaching", "where", "book", "pay"],
    },
    "mt": {
        "eyebrow": "Muay Thai · Amsterdam",
        "h1": "Muay Thai",
        "sub": "Techniek, Padwork & Conditie",
        "lead": "Leer authentiek, traditioneel Muay Thai en verfijn je techniek in 1-op-1 sessies. Van complete beginner tot gevorderd.",
        "hero_alt": "Trap-oefening op de Thai pads in de ring",
        "feat_eyebrow": "De training",
        "feat_h": "Wat je traint",
        "features": [
            ("Techniek", "Stand, voetenwerk, stoten, trappen, knieën, ellebogen en clinch. Stap voor stap, met oog voor detail."),
            ("Padwork", "Rondes op de pads met directe feedback, zodat techniek timing en kracht wordt."),
            ("Conditie", "Muay Thai-conditie waar je fitter en scherper van wordt."),
            ("Kracht voor Muay Thai", "Strength & conditioning die je Muay Thai ondersteunt: meer power, betere balans, minder zwakke plekken."),
        ],
        "who_eyebrow": "Voor wie",
        "who_h": "Voor elk niveau",
        "levels": [
            ("Beginner", "Nog nooit getraind? We beginnen bij de basis en bouwen van daaruit op."),
            ("Fitter worden", "Wil je fit worden met een sport die leuk blijft? Muay Thai traint je hele lichaam."),
            ("Gevorderd", "Train je al Muay Thai? We scherpen je techniek aan en werken aan je zwakke punten."),
        ],
        "combine": "Je kunt Muay Thai los boeken of combineren met krachttraining, afhankelijk van je doel.",
        "clips_eyebrow": "Clips",
        "clips_h": "Padwork in de ring",
        "clips_p": "Scherpe techniek, echte power en feedback op elke ronde. Zo ziet een 1-op-1 Muay Thai-training met mij eruit.",
        "clips_placeholder": "Hier komt je padwork-video.",
        "faq": ["mt", "mt_expect", "beginners", "where", "book"],
    },
    "scan": {
        "eyebrow": "Performance Scan · Amsterdam",
        "h1": "Performance Scan",
        "sub": "Je complete nulmeting",
        "lead": "Meer dan 20 metingen van je lichaam, beweging, kracht en conditie. Weet precies waar je staat en wat je volgende stap is.",
        "intro": "Geen snelle weegsessie, maar een volledig assessment van 90 minuten. Ik meet je startwaarden, lichaamssamenstelling, houding, mobiliteit, kracht en conditie met professionele apparatuur, en vertaal de resultaten naar een helder rapport en een persoonlijk trainingsplan.",
        "disclaimer": "De Performance Scan is een fitheids- en prestatiemeting, geen medisch onderzoek, en geeft geen diagnose. Valt een meting op, dan adviseer ik je om eerst even langs je huisarts te gaan voordat we gaan trainen.",
        "facts": [("Duur", "90 min"), ("Metingen", "20+"), ("Investering", "€250")],
        "hero_alt": "Casper Boekee met Thai pads in de ring, in zwart-wit",
        "feat_eyebrow": "Het assessment",
        "feat_h": "Wat we testen",
        "tests": [
            ("Screening vooraf", "Een standaard check voordat we gaan trainen, zoals bij elke professionele trainer.", ["Rusthartslag", "Bloeddruk", "Lengte en lichaamsgewicht"]),
            ("Lichaamssamenstelling", "Gemeten met huidplooimeter en meetlint, niet geschat door een weegschaal.", ["Vetpercentage (huidplooimeting)", "Omtrekmaten: taille, heupen, borst, armen en bovenbenen", "Taille-heupverhouding"]),
            ("Houding", "Een statische houdinganalyse van vijf belangrijke gebieden.", ["Stand van het hoofd", "Schouders", "Bovenrug", "Bekkenstand", "Uitlijning van benen en voeten"]),
            ("Beweging & mobiliteit", "Hoe goed je beweegt, gemeten in graden met een goniometer.", ["Overhead squat assessment", "Schoudermobiliteit", "Heupmobiliteit", "Flexibiliteit hamstrings", "Enkelmobiliteit"]),
            ("Kracht & stabiliteit", "Getest op jouw niveau, links en rechts.", ["Knijpkracht met handdynamometer", "Balans op één been", "Core-stabiliteit", "NASM-performancetests: push-ups, sprongen, sprint, wendbaarheid en kracht op jouw niveau"]),
            ("Conditie", "Een cardiotest met live hartslagmeting (Polar H10).", ["Cardiotest met hartslagzones", "Hartslagherstel", "Geschatte VO2max"]),
        ],
        "get_eyebrow": "Wat je krijgt",
        "get_h": "Resultaten waar je iets mee kunt",
        "deliverables": [
            ("Persoonlijk rapport", "Al je resultaten in één helder rapport, vergeleken met fitheidsnormen voor jouw leeftijd en geslacht."),
            ("Top 3 prioriteiten", "Wat nu het belangrijkst is voor jouw doel, en waarom."),
            ("Trainingsplan", "Concrete trainingsadviezen waar je direct mee aan de slag kunt."),
            ("Nabespreking", "20 tot 30 minuten om samen je rapport en de opties door te nemen."),
        ],
        "how_eyebrow": "Zo werkt het",
        "how_h": "Van intake tot actieplan",
        "steps": [
            ("Intakeformulier", "Je vult het intakeformulier in, zodat ik je doelen, achtergrond en eventuele blessures ken."),
            ("De scan", "75 tot 90 minuten, aangepast aan jouw niveau."),
            ("Je rapport", "Binnen 48 uur je persoonlijke rapport: resultaten, je top 3 prioriteiten en een actieplan."),
            ("Nabespreking", "Een gesprek van 20 tot 30 minuten waarin we je rapport en de opties doornemen."),
        ],
        "invest_eyebrow": "Investering",
        "invest_h": "€250",
        "invest_p": "Start je binnen 14 dagen met een 10-sessiepakket of coachingtraject, dan wordt de volledige €250 verrekend.",
        "cta": "Plan je scan",
        "cta_btn": "Stuur een bericht",
        "cta_p": "Stuur me een bericht via het contactformulier of WhatsApp om je scan te plannen.",
    },
    "contact_page": {
        "eyebrow": "Contact",
        "h1": "Neem contact op",
        "lead": "Vragen over Muay Thai, krachttraining of persoonlijke coaching? Stuur me een bericht, dan bespreken we je doel.",
    },
    "privacy": {
        "eyebrow": "Privacy",
        "h1": "Privacyverklaring",
        "updated": "Laatst bijgewerkt: 4 december 2026",
        "sections": [
            ("Wie ik ben", ["Casper Boekee Personal Training, Marius Bauerstraat 28, 1062 AR Amsterdam. KvK-nummer 89761286. Ik ben verantwoordelijk voor de verwerking van je gegevens. Vragen over je gegevens: info@casperboekee.com."]),
            ("Als je het contactformulier verstuurt", ["Ik ontvang je naam, e-mailadres, telefoonnummer (als je dat invult), waar je interesse in hebt en je bericht. Die gebruik ik alleen om op je aanvraag te reageren en je te bellen en je proeftraining of training te plannen. Grondslag: de stappen die je mij vraagt te zetten voordat we een overeenkomst sluiten (artikel 6 lid 1 onder b AVG).", "Deel in het formulier liever geen medische gegevens. Die bespreken we persoonlijk tijdens de intake.", "Ik gebruik je gegevens niet voor nieuwsbrieven of advertenties."]),
            ("Als je een trainingsschema aanvraagt", ["Via de vragenlijst ontvang ik je naam, e-mail, telefoonnummer (als je dat invult), leeftijd, doel, trainingservaring en planning, eventuele blessures of klachten, en je antwoorden op de korte gezondheidscheck. Gezondheidsinformatie gebruik ik alleen met je uitdrukkelijke toestemming en alleen om je schema te maken. Grondslag: de overeenkomst en je toestemming. Ik bewaar de gegevens tot 1 jaar na levering van het schema, of korter als je dat vraagt."]),
            ("Als je klant wordt", ["Ik bewaar je contactgegevens, je intake, je trainingsplan, wat we getraind hebben en je testresultaten, zodat ik je kan coachen en facturen kan sturen. Grondslag: de overeenkomst die we hebben. Facturen moet ik volgens de wet 7 jaar bewaren.", "Gegevens over je gezondheid, zoals blessures, klachten of medicijngebruik, zijn bijzondere persoonsgegevens. Die leg ik alleen vast met jouw uitdrukkelijke toestemming en alleen om je training veilig en passend te maken. Je kunt die toestemming altijd intrekken; dan verwijder ik ze."]),
            ("Hoe lang", ["Een aanvraag via het formulier: tot hij is afgehandeld. Word je geen klant, dan verwijder ik hem binnen 12 maanden.", "Klantgegevens: tot 2 jaar na je laatste training, zodat we verder kunnen waar we gebleven waren als je terugkomt. Facturen: 7 jaar, zoals de belastingwet voorschrijft."]),
            ("Wie verwerkt je gegevens nog meer", ["Web3Forms levert het contactformulier af in mijn mailbox. Mijn e-mail en agenda staan bij Google. Deze website staat bij GitHub Pages, dat voor de beveiliging IP-adressen van bezoekers vastlegt." + _GC_NL, "Web3Forms en Google kunnen gegevens buiten de EU verwerken, bijvoorbeeld in de Verenigde Staten. Dat gebeurt alleen met de waarborgen die de AVG eist, zoals het EU-VS Data Privacy Framework of de standaardcontractbepalingen van de Europese Commissie.", "De lettertypes van deze website staan op mijn eigen site, dus er gaan geen gegevens naar Google Fonts. Deze website gebruikt geen tracking-cookies."]),
            ("Jonger dan 16", ["Ben je jonger dan 16? Dan verwerk ik je gegevens alleen met toestemming van je ouder of voogd. Vraag hen om de aanvraag te versturen."]),
            ("Foto's en video's", ["Foto's of video's waarop je herkenbaar bent, bijvoorbeeld op Instagram of deze website, plaats ik alleen met jouw toestemming vooraf. Je kunt die altijd intrekken; dan haal ik de beelden zo snel mogelijk weg."]),
            ("Jouw rechten", ["Je kunt me vragen je gegevens in te zien, te corrigeren, te verwijderen of over te dragen, het gebruik te beperken of bezwaar te maken, en je kunt je toestemming altijd intrekken: mail naar info@casperboekee.com. Je kunt ook een klacht indienen bij de Autoriteit Persoonsgegevens."]),
            ("Beveiliging", ["Je gegevens staan in beveiligde accounts waar alleen ik toegang toe heb."]),
        ],
    },
    "disclaimer": {
        "eyebrow": "Disclaimer",
        "h1": "Disclaimer",
        "updated": "Laatst bijgewerkt: 2 oktober 2026",
        "sections": [
            ("Informatie op deze website", ["De informatie op casperboekee.com is algemeen en alleen bedoeld als informatie. Het is geen persoonlijk advies en geen medisch advies. Ik doe mijn best om alles juist en actueel te houden, maar kan niet garanderen dat het altijd volledig en foutloos is.", "Prijzen en aanbiedingen op deze website kunnen veranderen. De prijs die geldt, is de prijs die we samen afspreken voordat je start."]),
            ("Geen medisch advies", ["Ik ben personal trainer, geen arts of fysiotherapeut. Mijn trainingen, metingen en adviezen zijn geen medisch onderzoek en geven geen diagnose.", "Heb je een medische aandoening, een blessure, hoge bloeddruk of hartklachten, ben je zwanger of gebruik je medicijnen? Overleg dan eerst met je huisarts of specialist voordat je gaat trainen. Vertel mij alles wat invloed kan hebben op je training, zodat ik die kan aanpassen."]),
            ("Trainen en je eigen verantwoordelijkheid", ["Trainen brengt altijd een zeker risico op blessures met zich mee. Ik coach zorgvuldig en stem elke training af op jouw niveau, maar jij bent er zelf verantwoordelijk voor om aan te geven hoe je je voelt en te stoppen als iets niet goed voelt.", "Volg tijdens de training mijn aanwijzingen op en meld het direct als je pijn hebt, duizelig wordt of iets anders vreemds merkt."]),
            ("Aansprakelijkheid", ["Ik ben niet aansprakelijk voor schade of letsel door het gebruik van informatie op deze website, of door trainen zonder mijn begeleiding.", "Dit beperkt geen aansprakelijkheid die volgens de wet niet beperkt mag worden, zoals bij schade door opzet of grove nalatigheid.", "Voor trainingen, pakketten en de Performance Scan gelden de algemene voorwaarden op deze website."]),
            ("Links naar andere websites", ["Deze website linkt naar andere websites, zoals Instagram, WhatsApp en Google Maps. Ik ben niet verantwoordelijk voor de inhoud of het privacybeleid van die websites."]),
            ("Auteursrecht", ["Alle teksten, foto's en video's op deze website zijn van Casper Boekee Personal Training, tenzij anders vermeld. Je mag ze niet kopiëren of gebruiken zonder mijn schriftelijke toestemming."]),
            ("Vragen", ["Vragen over deze disclaimer? Mail naar info@casperboekee.com."]),
        ],
    },
    "notfound": {"h1": "Pagina niet gevonden", "p": "Deze pagina bestaat niet (meer).", "link": "Terug naar home"},
}



# ---------------------------------------------------------------------------
# Extra pagina's: Over mij, Werkwijze, FAQ en doelgroeppagina's (okt 2026)
# ---------------------------------------------------------------------------

EN["nav"]["about"] = "About"
NL["nav"]["about"] = "Over mij"
EN["nav"]["method"] = "How I work"
NL["nav"]["method"] = "Werkwijze"
EN["nav"]["faq"] = "FAQ"
NL["nav"]["faq"] = "FAQ"
EN["footer"]["more_h"] = "Training in Amsterdam"
NL["footer"]["more_h"] = "Trainen in Amsterdam"
EN["faq_all"] = "All questions"
EN["car_pause"] = "Pause photos"
EN["car_play"] = "Play photos"
NL["car_pause"] = "Foto's pauzeren"
NL["car_play"] = "Foto's afspelen"
NL["faq_all"] = "Alle vragen"
EN["how_more"] = "Read how I work"
NL["how_more"] = "Lees hoe ik werk"
EN["about_more"] = "More about me"
NL["about_more"] = "Meer over mij"

# Nieuwe FAQ-vragen
EN["faq"]["items"].update({
    "intro_what": ("What happens during the free intro call?", "We talk on the phone for about 10 minutes about your goal, your training background and any injuries, and I explain how I would approach it. If it clicks, we plan a free 30-minute trial session at the gym. There's no obligation to continue."),
    "level": ("Do I need to be fit to start?", "No. We start at your current level and build up from there. The plan is made for where you are now, not where you think you should be."),
    "bring": ("What should I bring?", "Comfortable sports clothes, training shoes, a water bottle and a towel."),
    "english": ("Do you coach in English?", "Yes. I coach in both Dutch and English."),
    "how_often": ("How often should I train?", "Most clients train with me one to three times a week, sometimes combined with sessions on their own. During the intro we decide what fits your goal and your schedule."),
    "injury": ("I have pain or an injury. Can I still train?", "Often, yes. I adjust the exercises to what's pain-free for you and build up step by step. I'm a personal trainer, not a doctor or physiotherapist, so with a medical condition or a recent injury, check with your GP or physiotherapist first. Tell me about it during the intro, so I can take it into account."),
    "price": ("What does personal training cost?", "A single 60-minute session is €95. A package of 10 sessions is €850 (€85 per session, so you save €100), including an assessment at the start, a personal training plan and re-tests along the way. Prices include VAT."),
    "scan_what": ("What is the Performance Scan?", "A 90-minute assessment with more than 20 measurements of your body composition, posture, mobility, strength and conditioning. You get a personal report and training plan. It's a fitness assessment, not a medical examination."),
    "cancel": ("Can I cancel or reschedule a session?", "Yes. You can cancel or reschedule free of charge up to 24 hours in advance. If you cancel later or don't show up, the session is charged or deducted from your package."),
    "member": ("Do I need a gym membership?", "No. You don't need a gym membership to train with me. You only pay for your personal training sessions. Want to train on your own at the gym as well? For that you need a membership there."),
    "own": ("Do I get a plan for training on my own?", "Yes. You get your training plan on your phone, with sets, reps and weights, so you know exactly what to do when you train without me."),
})
NL["faq"]["items"].update({
    "intro_what": ("Wat gebeurt er tijdens het gratis kennismakingsgesprek?", "We bellen ongeveer 10 minuten. We bespreken je doel, je trainingsachtergrond en eventuele blessures, en ik leg uit hoe ik het zou aanpakken. Klikt het, dan plannen we een gratis proeftraining van 30 minuten in de gym. Je zit nergens aan vast."),
    "level": ("Moet ik al fit zijn om te beginnen?", "Nee. We beginnen op jouw niveau en bouwen van daaruit op. Het plan is gemaakt voor waar je nu staat, niet voor waar je denkt dat je zou moeten staan."),
    "bring": ("Wat neem ik mee?", "Comfortabele sportkleding, sportschoenen, een waterfles en een handdoek."),
    "english": ("Train je ook in het Engels?", "Ja. Ik coach in het Nederlands en in het Engels."),
    "how_often": ("Hoe vaak moet ik trainen?", "De meeste klanten trainen één tot drie keer per week met mij, soms aangevuld met trainingen op eigen houtje. Tijdens de kennismaking bepalen we wat past bij je doel en je agenda."),
    "injury": ("Ik heb pijn of een blessure. Kan ik toch trainen?", "Vaak wel. Ik pas de oefeningen aan op wat voor jou pijnvrij is en bouw stap voor stap op. Ik ben personal trainer, geen arts of fysiotherapeut, dus overleg bij een medische aandoening of een recente blessure eerst met je huisarts of fysiotherapeut. Vertel het me tijdens de kennismaking, dan houd ik er rekening mee."),
    "price": ("Wat kost personal training?", "Een losse sessie van 60 minuten kost €95. Een pakket van 10 sessies kost €850 (€85 per sessie, je bespaart €100), inclusief een assessment bij de start, een persoonlijk trainingsplan en hertests onderweg. Prijzen zijn inclusief btw."),
    "scan_what": ("Wat is de Performance Scan?", "Een assessment van 90 minuten met meer dan 20 metingen van je lichaamssamenstelling, houding, mobiliteit, kracht en conditie. Je krijgt een persoonlijk rapport en trainingsplan. Het is een fitheidsmeting, geen medisch onderzoek."),
    "cancel": ("Kan ik een sessie afzeggen of verzetten?", "Ja. Tot 24 uur van tevoren kun je kosteloos afzeggen of verzetten. Zeg je later af of kom je niet, dan wordt de sessie gerekend of afgeboekt van je rittenkaart."),
    "member": ("Moet ik lid zijn van een gym?", "Nee. Je hoeft geen lid te zijn van de gym om met mij te trainen. Je betaalt alleen voor je personal trainingen. Wil je daarnaast ook zelf trainen in de gym? Daarvoor heb je wel een abonnement bij de gym nodig."),
    "own": ("Krijg ik een schema voor als ik zelf train?", "Ja. Je krijgt je trainingsschema op je telefoon, met sets, herhalingen en gewichten, zodat je precies weet wat je doet als je zonder mij traint."),
})

EN["faq_page"] = {
    "eyebrow": "FAQ",
    "h1": "Frequently asked questions",
    "lead": "Everything you want to know before your first session. Can't find your question? Send me a message.",
    "groups": [
        ("Getting started", ["intro_what", "level", "bring", "english", "book", "minors"]),
        ("The training", ["one", "coaching", "how_often", "own", "results", "injury"]),
        ("Muay Thai", ["mt", "mt_expect", "beginners"]),
        ("Prices and payment", ["price", "pay", "valid", "cancel", "refund"]),
        ("Location", ["where", "member", "scan_what"]),
    ],
}
NL["faq_page"] = {
    "eyebrow": "FAQ",
    "h1": "Veelgestelde vragen",
    "lead": "Alles wat je wilt weten voor je eerste training. Staat je vraag er niet bij? Stuur me een bericht.",
    "groups": [
        ("Beginnen", ["intro_what", "level", "bring", "english", "book", "minors"]),
        ("De training", ["one", "coaching", "how_often", "own", "results", "injury"]),
        ("Muay Thai", ["mt", "mt_expect", "beginners"]),
        ("Prijzen en betalen", ["price", "pay", "valid", "cancel", "refund"]),
        ("Locatie", ["where", "member", "scan_what"]),
    ],
}

EN["about_page"] = {
    "eyebrow": "About me",
    "h1": "Casper Boekee",
    "sub": "Personal trainer · Amsterdam",
    "lead": "I help people get stronger, fitter and move with less pain, through 1-on-1 coaching, measurable progress and a clear training plan.",
    "hero_alt": "Casper Boekee with Thai pads in the ring",
    "story_h": "Who I am",
    "story": [
        "My love for Muay Thai started in Thailand. There I saw and felt how the sport is practised in its home country: traditional, technical, and with a lot of respect and discipline. That's where I really got hooked on authentic Muay Thai, and that feeling has never gone away.",
        "I turned that passion into my work. For over three years I've been coaching personal training, strength & conditioning and Muay Thai in Amsterdam, from people who have never set foot in a gym to experienced athletes.",
        "I'm a certified fitness instructor and personal trainer (Fitvak A&B), completed my training at the Dutch HDA and am trained in the NASM Certified Personal Trainer programme.",
        "In my sessions I pass on that authentic Muay Thai, combined with strength training that makes your body strong and resilient. That's how you become fitter, stronger and more confident, in the gym and outside it.",
    ],
    "creds_h": "Background",
    "creds": [
        "Certified fitness instructor and personal trainer (Fitvak A&B)",
        "Dutch HDA training (completed)",
        "NASM Certified Personal Trainer programme",
        "3+ years coaching in Amsterdam",
        "Muay Thai, strength & conditioning and functional training",
        "Coaching in Dutch and English",
    ],
    "phil_eyebrow": "How I coach",
    "phil_h": "What you can count on",
    "philosophy": [
        ("A plan, not random workouts", "Every client gets a plan built around their goal, body and schedule. You always know what you're doing and why."),
        ("Progress you can measure", "We test at the start and re-test along the way. Strength, mobility and conditioning: you see your progress in numbers, not just in the mirror."),
        ("Coaching, not commanding", "I explain the reason behind every exercise and pay attention to how your body responds. You don't just follow along, you learn to train."),
        ("Discipline over motivation", "Motivation comes and goes. We build structure and habits that keep you going on the days you don't feel like it."),
        ("Technique first", "Good technique before heavy weights. That's how you get stronger without getting injured."),
    ],
}
NL["about_page"] = {
    "eyebrow": "Over mij",
    "h1": "Casper Boekee",
    "sub": "Personal trainer · Amsterdam",
    "lead": "Ik help mensen sterker en fitter te worden en met minder pijn te bewegen, met 1-op-1 coaching, meetbare progressie en een duidelijk trainingsplan.",
    "hero_alt": "Casper Boekee met Thai pads in de ring",
    "story_h": "Wie ik ben",
    "story": [
        "Mijn liefde voor Muay Thai begon in Thailand. Daar zag en voelde ik hoe de sport in zijn thuisland wordt beoefend: traditioneel, technisch en met veel respect en discipline. Daar kreeg ik de smaak van authentiek Muay Thai echt te pakken, en dat gevoel is nooit meer weggegaan.",
        "Van die passie heb ik mijn werk gemaakt. Al ruim drie jaar geef ik in Amsterdam personal training, strength & conditioning en Muay Thai, aan mensen die nog nooit in een sportschool zijn geweest tot gevorderde sporters.",
        "Ik ben gecertificeerd fitnessinstructeur en personal trainer (Fitvak A&B), heb mijn opleiding bij de Dutch HDA afgerond en ben opgeleid via de NASM Certified Personal Trainer-opleiding.",
        "In mijn trainingen geef ik dat authentieke Muay Thai door, gecombineerd met krachttraining die je lichaam sterk en belastbaar maakt. Zo word je fitter, sterker en zelfverzekerder, in de gym en daarbuiten.",
    ],
    "creds_h": "Achtergrond",
    "creds": [
        "Gecertificeerd fitnessinstructeur en personal trainer (Fitvak A&B)",
        "Opleiding Dutch HDA (afgerond)",
        "NASM Certified Personal Trainer-opleiding",
        "Ruim 3 jaar personal trainer in Amsterdam",
        "Muay Thai, strength & conditioning en functionele training",
        "Coaching in het Nederlands en Engels",
    ],
    "phil_eyebrow": "Hoe ik coach",
    "phil_h": "Waar je op kunt rekenen",
    "philosophy": [
        ("Een plan, geen losse workouts", "Iedere klant krijgt een plan dat past bij zijn doel, lichaam en agenda. Je weet altijd wat je doet en waarom."),
        ("Progressie die je kunt meten", "We testen bij de start en tussendoor opnieuw. Kracht, mobiliteit en conditie: je ziet je vooruitgang in cijfers, niet alleen in de spiegel."),
        ("Begeleiden, niet commanderen", "Ik leg uit waarom we een oefening doen en let op hoe je lichaam reageert. Je volgt niet alleen, je leert trainen."),
        ("Discipline boven motivatie", "Motivatie komt en gaat. We bouwen structuur en gewoontes op die je ook verder helpen op dagen dat je er geen zin in hebt."),
        ("Techniek eerst", "Eerst goede techniek, daarna zwaarder. Zo word je sterker zonder geblesseerd te raken."),
    ],
}

EN["method"] = {
    "eyebrow": "How I work",
    "h1": "How I work",
    "sub": "From intro to measurable progress",
    "lead": "You know what to expect before you start: how the first weeks go, what a session looks like and how we keep track of your progress.",
    "hero_alt": "Casper Boekee coaching a client on the pads",
    "route_eyebrow": "Your trajectory",
    "route_h": "Step by step",
    "route": [
        ("Free intro call", "10 minutes on the phone, free. We talk about your goal, your background and any injuries. Then a free 30-minute trial session at the gym to see if we're a match."),
        ("Intake and assessment", "You fill in a short intake form. In the first session I test your starting point: posture, movement and mobility. If it fits your goal, we add NASM performance tests, such as push-ups, jumps, a sprint or a strength test."),
        ("Your training plan", "Based on your goal and the assessment you get a personal training plan, on your phone, with sets, reps and weights."),
        ("Train and track", "We train 1-on-1. I record what you lift and how it felt, so every session builds on the last one."),
        ("Re-test and adjust", "Every 6 to 8 weeks we re-test. You see what has improved and we adjust the plan for the next block."),
    ],
    "pt_eyebrow": "Personal training",
    "pt_h": "A personal training session",
    "pt_lead": "60 minutes, fully 1-on-1. Every session follows the same structure, adjusted to you.",
    "pt_blocks": [
        ("Check-in", "5 min", "How did you sleep, how is your energy and do you feel any pain? If needed, I adjust the session on the spot."),
        ("Warm-up and activation", "10 min", "Mobility and activation exercises that fit your body and your assessment."),
        ("Strength", "30 min", "The main part of the session. I coach your technique on every set and keep track of your weights."),
        ("Core and conditioning", "10 min", "Core stability, carries and conditioning, so you get stronger as a whole."),
        ("Wrap-up", "5 min", "What went well, what's next, and what to do if you train on your own."),
    ],
    "mt_eyebrow": "Muay Thai",
    "mt_h": "A Muay Thai session",
    "mt_lead": "60 minutes, fully 1-on-1. Technique first, then we put it to work on the pads.",
    "mt_blocks": [
        ("Warm-up", "10 min", "Skipping or shadowboxing and mobility for hips and shoulders."),
        ("Technique", "15 min", "One theme per session: stance and footwork, combinations, kicks, knees, elbows or clinch."),
        ("Padwork", "20 min", "Rounds of 2 to 3 minutes on the pads with direct feedback, so technique turns into timing and power."),
        ("Conditioning", "10 min", "Bag work or fight-specific conditioning, adjusted to your level."),
        ("Cool-down", "5 min", "Calm down, mobility, and a short review of the session."),
    ],
    "note": "Times are a guide. Every session is adjusted to your level, your goal and how you feel that day.",
}
NL["method"] = {
    "eyebrow": "Werkwijze",
    "h1": "Zo werk ik",
    "sub": "Van kennismaking tot meetbare progressie",
    "lead": "Je weet wat je kunt verwachten voordat je begint: hoe de eerste weken verlopen, hoe een training eruitziet en hoe we je progressie bijhouden.",
    "hero_alt": "Casper Boekee coacht een klant op de pads",
    "route_eyebrow": "Je traject",
    "route_h": "Stap voor stap",
    "route": [
        ("Gratis kennismakingsgesprek", "10 minuten bellen, gratis. We bespreken je doel, je achtergrond en eventuele blessures. Daarna een gratis proeftraining van 30 minuten in de gym om te kijken of het klikt."),
        ("Intake en assessment", "Je vult een kort intakeformulier in. In de eerste sessie test ik je startpunt: houding, beweging en mobiliteit. Past het bij je doel, dan doen we ook NASM-performancetests, zoals push-ups, sprongen, een sprint of een krachttest."),
        ("Je trainingsplan", "Op basis van je doel en het assessment krijg je een persoonlijk trainingsplan, op je telefoon, met sets, herhalingen en gewichten."),
        ("Trainen en bijhouden", "We trainen 1-op-1. Ik houd bij wat je tilt en hoe het voelde, zodat elke training voortbouwt op de vorige."),
        ("Hertesten en bijsturen", "Elke 6 tot 8 weken testen we opnieuw. Je ziet wat er beter is geworden en we passen het plan aan voor het volgende blok."),
    ],
    "pt_eyebrow": "Personal training",
    "pt_h": "Een personal training",
    "pt_lead": "60 minuten, volledig 1-op-1. Elke training heeft dezelfde opbouw, afgestemd op jou.",
    "pt_blocks": [
        ("Check-in", "5 min", "Hoe heb je geslapen, hoeveel energie heb je en heb je ergens pijn? Als het nodig is, pas ik de training direct aan."),
        ("Warming-up en activatie", "10 min", "Mobiliteits- en activatieoefeningen die passen bij jouw lichaam en je assessment."),
        ("Kracht", "30 min", "Het hoofdonderdeel van de training. Ik coach je techniek bij elke set en houd je gewichten bij."),
        ("Core en conditie", "10 min", "Core-stabiliteit, carries en conditie, zodat je als geheel sterker wordt."),
        ("Afronden", "5 min", "Wat ging goed, wat is de volgende stap en wat doe je als je zelf traint."),
    ],
    "mt_eyebrow": "Muay Thai",
    "mt_h": "Een Muay Thai-training",
    "mt_lead": "60 minuten, volledig 1-op-1. Eerst techniek, daarna zetten we het om op de pads.",
    "mt_blocks": [
        ("Warming-up", "10 min", "Touwtjespringen of shadowboxen en mobiliteit voor heupen en schouders."),
        ("Techniek", "15 min", "Eén thema per training: stand en voetenwerk, combinaties, trappen, knieën, ellebogen of clinch."),
        ("Padwork", "20 min", "Rondes van 2 tot 3 minuten op de pads met directe feedback, zodat techniek timing en kracht wordt."),
        ("Conditie", "10 min", "Zakwerk of fight-specifieke conditie, afgestemd op jouw niveau."),
        ("Cooling-down", "5 min", "Rustig afbouwen, mobiliteit en een korte terugblik op de training."),
    ],
    "note": "De tijden zijn een richtlijn. Elke training wordt afgestemd op je niveau, je doel en hoe je je die dag voelt.",
}

# Doelgroeppagina's (voor Google): elke pagina zijn eigen zoekterm.
EN["lp"] = {
    "muay-thai-beginners": {
        "eyebrow": "Muay Thai · Amsterdam",
        "h1": "Muay Thai for beginners",
        "sub": "1-on-1 in Amsterdam",
        "lead": "Never done Muay Thai before? In 1-on-1 sessions you learn the basics step by step, at your own pace, without having to keep up with a group.",
        "hero_alt": "Kick drill on the Thai pads in the ring",
        "img": "hero-mt",
        "why_eyebrow": "Why 1-on-1",
        "why_h": "The best way to start",
        "why": [
            ("Your own pace", "No group to keep up with. We take the time you need for every technique."),
            ("Good technique from day one", "Direct feedback on every punch and kick, so you don't learn bad habits."),
            ("No experience needed", "We start with stance and footwork and build up from there."),
            ("Get fit along the way", "Muay Thai trains your whole body: conditioning, strength and coordination."),
        ],
        "who_eyebrow": "Who it's for",
        "who_h": "This is for you if",
        "who": [
            "you've always wanted to try Muay Thai but find a group class intimidating",
            "you want a sport that keeps challenging you, not just a gym routine",
            "you want to get fitter and more confident",
            "you'd rather learn it properly from the start",
        ],
        "steps_h": "Your first sessions",
        "steps": [
            ("Intro call & trial session", "A short phone call about your goal, then a free trial session at the gym to get a feel for the training."),
            ("The basics", "Stance, footwork, jab, cross and teep. Slowly, with attention to detail."),
            ("On the pads", "Once the basics are in place, we put them together in combinations on the pads."),
        ],
        "faq": ["beginners", "level", "mt_expect", "bring", "price"],
        "meta_title": "Muay Thai for Beginners Amsterdam | 1-on-1 | Casper Boekee",
        "meta_desc": "Learn Muay Thai as a complete beginner in 1-on-1 sessions in Amsterdam. Step by step, at your own pace. Book a free intro call.",
    },
    "personal-training-amsterdam-west": {
        "eyebrow": "Personal trainer · Amsterdam West & Zuid",
        "h1": "Personal trainer in Amsterdam",
        "sub": "West and Zuid",
        "lead": "1-on-1 personal training at three gyms in Amsterdam West and Zuid. Easy to reach from Oud-West, De Baarsjes, Bos en Lommer, Nieuw-West and Zuid.",
        "hero_alt": "Casper Boekee guiding a client's arms during a dumbbell overhead press",
        "img": "n-ohpress",
        "why_eyebrow": "What you get",
        "why_h": "Personal training with a plan",
        "why": [
            ("1-on-1 coaching", "Every session is fully personal, at a time that suits you."),
            ("A clear plan", "A training plan built around your goal, schedule and body."),
            ("Measurable progress", "We test at the start and re-test along the way."),
            ("Close to home", "Three gyms in Amsterdam West and Zuid, easy to reach by bike or public transport."),
        ],
        "who_eyebrow": "Goals",
        "who_h": "What we can work on",
        "who": [
            "getting stronger and building muscle",
            "losing weight with a plan you can stick to",
            "moving with less pain and better posture",
            "learning Muay Thai or improving your technique",
            "better conditioning for running or other sports",
        ],
        "steps_h": "How to start",
        "steps": [
            ("Free intro call", "10 minutes on the phone to talk about your goal."),
            ("Screening", "With a 10-session package I measure your starting point: movement, strength and mobility. For a single session we do a short check."),
            ("Training", "We train 1-on-1 and track your progress."),
        ],
        "faq": ["where", "intro_what", "how_often", "price", "english"],
        "meta_title": "Personal Trainer Amsterdam West & Zuid | Casper Boekee",
        "meta_desc": "Personal trainer in Amsterdam: 1-on-1 training at three gyms in West and Zuid. Strength, weight loss, Muay Thai and moving without pain. Free intro call.",
    },
    "pain-free-strength": {
        "eyebrow": "Personal training · Amsterdam",
        "h1": "Stronger with less pain",
        "sub": "Strength training at your level",
        "lead": "Back, knees or shoulders not cooperating? With the right exercises and a careful build-up, you can often get stronger with less pain.",
        "hero_alt": "Casper Boekee guiding a hamstring stretch",
        "img": "n-stretch",
        "why_eyebrow": "The approach",
        "why_h": "Careful and step by step",
        "why": [
            ("Screening first", "I test how you move and where it gets stuck, before we start loading."),
            ("Pain-free range", "We train within what feels good and expand that step by step."),
            ("Build up gradually", "Weight goes up when your technique and your body are ready, not sooner."),
            ("Measure and adjust", "We keep track of how you feel and adjust the plan when needed."),
        ],
        "who_eyebrow": "Who it's for",
        "who_h": "This is for you if",
        "who": [
            "you have back, knee or shoulder complaints from sitting, sport or an old injury",
            "you've finished physiotherapy and want to keep building",
            "you want to get stronger but are afraid of making things worse",
            "you want to stay strong and mobile as you get older",
        ],
        "steps_h": "How it works",
        "steps": [
            ("Free intro call", "On the phone we talk about your complaints, your history and your goal."),
            ("Screening", "Movement and mobility tests show where we need to start."),
            ("Training plan", "A plan with exercises that fit your body, built up step by step."),
        ],
        "note": "I'm a personal trainer, not a doctor or physiotherapist. I don't diagnose or treat injuries. With a recent injury or a medical condition, check with your GP or physiotherapist first.",
        "faq": ["injury", "level", "results", "how_often", "price"],
        "meta_title": "Strength Training with Less Pain Amsterdam | Casper Boekee",
        "meta_desc": "Get stronger with less back, knee or shoulder pain. 1-on-1 strength training in Amsterdam with screening and a careful build-up. Free intro call.",
    },
}
NL["lp"] = {
    "muay-thai-beginners": {
        "eyebrow": "Muay Thai · Amsterdam",
        "h1": "Muay Thai voor beginners",
        "sub": "1-op-1 in Amsterdam",
        "lead": "Nog nooit Muay Thai gedaan? In 1-op-1 trainingen leer je de basis stap voor stap, in je eigen tempo, zonder dat je een groep hoeft bij te houden.",
        "hero_alt": "Trap-oefening op de Thai pads in de ring",
        "img": "hero-mt",
        "why_eyebrow": "Waarom 1-op-1",
        "why_h": "De beste manier om te beginnen",
        "why": [
            ("Je eigen tempo", "Geen groep om bij te houden. We nemen de tijd die je nodig hebt voor elke techniek."),
            ("Vanaf dag één goede techniek", "Directe feedback op elke stoot en trap, zodat je geen verkeerde gewoontes aanleert."),
            ("Geen ervaring nodig", "We beginnen met stand en voetenwerk en bouwen van daaruit op."),
            ("Fitter onderweg", "Muay Thai traint je hele lichaam: conditie, kracht en coördinatie."),
        ],
        "who_eyebrow": "Voor wie",
        "who_h": "Dit is voor jou als",
        "who": [
            "je altijd al Muay Thai wilde proberen, maar een groepsles spannend vindt",
            "je een sport zoekt die uitdagend blijft, in plaats van alleen een gymroutine",
            "je fitter en zelfverzekerder wilt worden",
            "je het liever meteen goed leert",
        ],
        "steps_h": "Je eerste trainingen",
        "steps": [
            ("Kennismaking & proeftraining", "Een kort telefoongesprek over je doel, daarna een gratis proeftraining in de gym voor een eerste indruk van de training."),
            ("De basis", "Stand, voetenwerk, jab, cross en teep. Rustig, met oog voor detail."),
            ("Op de pads", "Zodra de basis staat, zetten we het samen in combinaties op de pads."),
        ],
        "faq": ["beginners", "level", "mt_expect", "bring", "price"],
        "meta_title": "Muay Thai voor beginners Amsterdam | 1-op-1 | Casper Boekee",
        "meta_desc": "Leer Muay Thai als complete beginner in 1-op-1 trainingen in Amsterdam. Stap voor stap, in je eigen tempo. Plan een gratis kennismakingsgesprek.",
    },
    "personal-training-amsterdam-west": {
        "eyebrow": "Personal trainer · Amsterdam West & Zuid",
        "h1": "Personal trainer in Amsterdam",
        "sub": "West en Zuid",
        "lead": "1-op-1 personal training in drie gyms in Amsterdam West en Zuid. Goed bereikbaar vanuit Oud-West, De Baarsjes, Bos en Lommer, Nieuw-West en Zuid.",
        "hero_alt": "Casper Boekee begeleidt de armen van een klant bij een dumbbell overhead press",
        "img": "n-ohpress",
        "why_eyebrow": "Wat je krijgt",
        "why_h": "Personal training met een plan",
        "why": [
            ("1-op-1 coaching", "Elke training is volledig persoonlijk, op een tijd die jou uitkomt."),
            ("Een duidelijk plan", "Een trainingsplan dat past bij je doel, je agenda en je lichaam."),
            ("Meetbare progressie", "We testen bij de start en tussendoor opnieuw."),
            ("Dichtbij", "Drie gyms in Amsterdam West en Zuid, goed bereikbaar met de fiets of het OV."),
        ],
        "who_eyebrow": "Doelen",
        "who_h": "Waar we aan kunnen werken",
        "who": [
            "sterker worden en spiermassa opbouwen",
            "afvallen met een plan dat je volhoudt",
            "met minder pijn bewegen en een betere houding",
            "Muay Thai leren of je techniek verbeteren",
            "een betere conditie voor hardlopen of een andere sport",
        ],
        "steps_h": "Zo begin je",
        "steps": [
            ("Gratis kennismakingsgesprek", "10 minuten bellen om je doel te bespreken."),
            ("Screening", "Bij de 10-rittenkaart meet ik je startpunt: beweging, kracht en mobiliteit. Bij een losse sessie doen we een korte check."),
            ("Trainen", "We trainen 1-op-1 en houden je progressie bij."),
        ],
        "faq": ["where", "intro_what", "how_often", "price", "english"],
        "meta_title": "Personal Trainer Amsterdam West & Zuid | Casper Boekee",
        "meta_desc": "Personal trainer in Amsterdam: 1-op-1 training in drie gyms in West en Zuid. Kracht, afvallen, Muay Thai en pijnvrij bewegen. Gratis kennismakingsgesprek.",
    },
    "pain-free-strength": {
        "eyebrow": "Personal training · Amsterdam",
        "h1": "Sterker met minder pijn",
        "sub": "Krachttraining op jouw niveau",
        "lead": "Werken je rug, knieën of schouders niet mee? Met de juiste oefeningen en een zorgvuldige opbouw kun je vaak sterker worden met minder pijn.",
        "hero_alt": "Casper Boekee begeleidt een hamstringstretch",
        "img": "n-stretch",
        "why_eyebrow": "De aanpak",
        "why_h": "Zorgvuldig en stap voor stap",
        "why": [
            ("Eerst een screening", "Ik test hoe je beweegt en waar het vastloopt, voordat we gaan belasten."),
            ("Pijnvrij bereik", "We trainen binnen wat goed voelt en breiden dat stap voor stap uit."),
            ("Rustig opbouwen", "Het gewicht gaat omhoog als je techniek en je lichaam er klaar voor zijn, niet eerder."),
            ("Meten en bijsturen", "We houden bij hoe je je voelt en passen het plan aan als dat nodig is."),
        ],
        "who_eyebrow": "Voor wie",
        "who_h": "Dit is voor jou als",
        "who": [
            "je last hebt van je rug, knieën of schouders door zitten, sport of een oude blessure",
            "je klaar bent bij de fysiotherapeut en verder wilt bouwen",
            "je sterker wilt worden, maar bang bent om het erger te maken",
            "je sterk en soepel wilt blijven nu je ouder wordt",
        ],
        "steps_h": "Zo werkt het",
        "steps": [
            ("Gratis kennismakingsgesprek", "Aan de telefoon bespreken we je klachten, je voorgeschiedenis en je doel."),
            ("Screening", "Bewegings- en mobiliteitstests laten zien waar we moeten beginnen."),
            ("Trainingsplan", "Een plan met oefeningen die bij je lichaam passen, stap voor stap opgebouwd."),
        ],
        "note": "Ik ben personal trainer, geen arts of fysiotherapeut. Ik stel geen diagnoses en behandel geen blessures. Overleg bij een recente blessure of een medische aandoening eerst met je huisarts of fysiotherapeut.",
        "faq": ["injury", "level", "results", "how_often", "price"],
        "meta_title": "Krachttraining met minder pijn Amsterdam | Casper Boekee",
        "meta_desc": "Word sterker met minder rug-, knie- of schouderklachten. 1-op-1 krachttraining in Amsterdam met screening en een zorgvuldige opbouw. Gratis kennismaking.",
    },
}

EN["meta"].update({
    "about": {"title": "About Casper Boekee | Personal Trainer Amsterdam", "desc": "Casper Boekee is a certified personal trainer in Amsterdam, coaching Muay Thai, strength & conditioning and functional training 1-on-1."},
    "method": {"title": "How I Work | Personal Training & Muay Thai | Casper Boekee", "desc": "What to expect: from free intro call and assessment to your training plan, a typical personal training or Muay Thai session, and regular re-tests."},
    "faq": {"title": "FAQ | Personal Training & Muay Thai Amsterdam | Casper Boekee", "desc": "Answers to common questions about personal training and Muay Thai with Casper Boekee in Amsterdam: getting started, prices, injuries, location and more."},
})
NL["meta"].update({
    "about": {"title": "Over Casper Boekee | Personal Trainer Amsterdam", "desc": "Casper Boekee is gecertificeerd personal trainer in Amsterdam en geeft 1-op-1 Muay Thai, strength & conditioning en functionele training."},
    "method": {"title": "Werkwijze | Personal Training & Muay Thai | Casper Boekee", "desc": "Wat je kunt verwachten: van gratis kennismaking en assessment tot je trainingsplan, een personal training of Muay Thai-training en vaste hertests."},
    "faq": {"title": "FAQ | Personal Training & Muay Thai Amsterdam | Casper Boekee", "desc": "Antwoorden op veelgestelde vragen over personal training en Muay Thai bij Casper Boekee in Amsterdam: beginnen, prijzen, blessures, locatie en meer."},
})

# ---------------------------------------------------------------------------
# Algemene voorwaarden, btw en extra FAQ (okt 2026)
# ---------------------------------------------------------------------------

EN["faq"]["items"].update({
    "valid": ("How long is a 10-session package valid?", "Six months from the date of purchase. Can't train for a while because of an injury, illness or pregnancy? Let me know and I'll extend the package by the time you couldn't train. The package is personal and can't be transferred to someone else."),
    "refund": ("Do I get my money back if I stop early?", "Not for sessions you simply don't use: you can still use them within the six months. If you permanently can't train for a medical reason, I refund the unused sessions; the sessions you did have are then charged at the single-session price. If you booked remotely, you also have a 14-day cooling-off period. The details are in the terms and conditions."),
    "minors": ("Can I train with you if I'm under 16?", "Yes, with permission from a parent or guardian. They send the request or get in touch with me, and they're my contact for the training and the invoices."),
})
NL["faq"]["items"].update({
    "valid": ("Hoe lang is een 10-rittenkaart geldig?", "Zes maanden vanaf de aankoopdatum. Kun je door een blessure, ziekte of zwangerschap een tijd niet trainen? Laat het me weten, dan verleng ik de kaart met de periode dat je niet kon trainen. De kaart is persoonlijk en niet overdraagbaar."),
    "refund": ("Krijg ik geld terug als ik tussentijds stop?", "Niet voor sessies die je gewoon niet gebruikt: die kun je binnen de zes maanden nog opmaken. Kun je door een medische reden blijvend niet meer trainen, dan betaal ik de niet-gebruikte sessies terug; de sessies die je wel hebt gehad, reken ik dan tegen de losse prijs. Heb je op afstand geboekt, dan heb je ook 14 dagen bedenktijd. De details staan in de algemene voorwaarden."),
    "minors": ("Kan ik bij jou trainen als ik jonger ben dan 16?", "Ja, met toestemming van je ouder of voogd. Die verstuurt de aanvraag of neemt contact met me op, en is mijn aanspreekpunt voor de training en de facturen."),
})

EN["terms"] = {
    "eyebrow": "Terms",
    "h1": "Terms and conditions",
    "updated": "Last updated: 3 October 2026",
    "lead": "In plain language: what you can expect from me, and what I expect from you.",
    "sections": [
        ("1. Who and what", ["These terms apply to all personal training, Muay Thai sessions, training plans, the Performance Scan and coaching by Casper Boekee Personal Training (Chamber of Commerce 89761286), Marius Bauerstraat 28, 1062 AR Amsterdam. By booking a session, package or scan you agree to these terms. The latest version is always on casperboekee.com."]),
        ("2. Free intro call and trial session", ["The 10-minute intro call and the 30-minute trial session are free and without obligation."]),
        ("3. Booking sessions", ["We plan sessions together, through WhatsApp, email or the contact form. A session is booked once I've confirmed it. If you arrive late, the session still ends at the agreed time."]),
        ("4. Cancelling or rescheduling", ["You can cancel or reschedule a session free of charge up to 24 hours in advance. If you cancel later or don't show up, the session is charged or deducted from your package.", "Ill? Let me know as early as you can. With sudden illness or circumstances beyond your control I'll look for a fair solution, but that's at my discretion.", "If I have to cancel, we reschedule the session at no extra cost."]),
        ("5. Prices and payment", ["Prices are listed on casperboekee.com and include 21% VAT. You'll receive an invoice by email; pay by iDEAL or bank transfer within 14 days.", "A package of 10 sessions and the Performance Scan are paid before the first session. Single sessions are invoiced afterwards. A price change never applies to a package you've already bought.", "If you don't pay on time, I'll send a reminder first. If payment still doesn't arrive, I can pause sessions until you've paid and charge the statutory collection costs and interest.", "For a coaching programme with a monthly fee, we agree the duration, fee and notice period in writing beforehand, for example by email or WhatsApp."]),
        ("6. The 10-session package", ["A package of 10 sessions is valid for 6 months from the date of purchase. After that, any remaining sessions expire.", "Can't train for a while because of an injury, illness or pregnancy? Let me know and I'll extend the package by the period you couldn't train.", "The package is personal and can't be transferred to someone else: the assessment and the training plan are built around you. The assessment at the start and the re-tests are included in the package.", "Bought a training plan without PT (€35)? If you buy a 10-session package within 3 months of that purchase, I deduct the €35 from the price. This applies once per training plan."]),
        ("7. Stopping early and refunds", ["If you stop early, I don't refund the remaining sessions; you can still use them within the validity period.", "The exception: if you permanently can't train for a medical reason, for example on a doctor's advice, I refund the sessions you haven't used. The sessions you did have are then charged at the single-session price (€95) and deducted from what you paid."]),
        ("8. Right of withdrawal when booking remotely", ["If you book as a consumer from a distance, for example through the contact form, WhatsApp or email, you have a 14-day cooling-off period from the day you book. In that period you can cancel without giving a reason, and I'll refund your payment within 14 days.", "Want to start within those 14 days? Then you expressly ask me to begin right away. If you still cancel within the cooling-off period, you pay for the sessions you've already had, at the single-session price, and I refund the rest. Once a package has been fully used within the cooling-off period, the right of withdrawal no longer applies."]),
        ("9. Health and safety", ["Training always carries some risk of injury. Before your first session, tell me about injuries, complaints, medication, pregnancy and anything else that affects your training, and tell me straight away if something changes.", "With a medical condition or a recent injury, check with your GP or physiotherapist first. I may ask you for a doctor's approval before we start.", "I'm a personal trainer, not a doctor or physiotherapist. My sessions, measurements and advice are not a medical examination, diagnosis or treatment.", "Follow my instructions during sessions, stop when something doesn't feel right and tell me immediately. You don't train under the influence of alcohol or drugs."]),
        ("10. Liability", ["I coach carefully. I'm not liable for injury or damage caused by health information you didn't share or didn't share fully, by not following my instructions, or by training without my supervision.", "If I am liable, my liability is limited to the amount you paid for the package or session concerned, as far as the law allows. This doesn't limit liability that by law cannot be limited, such as for intent or gross negligence.", "You're responsible for your own belongings at the gym. The house rules of the gym apply to its facilities."]),
        ("11. Under 16", ["If you're under 16, I need permission from a parent or guardian before the contact form, the intro and the training. The parent or guardian enters into the agreement and is my contact for payments."]),
        ("12. Photos and videos", ["I sometimes take photos or videos during sessions, for example for your training plan or your progress, or for Instagram and this website. I only publish images in which you're recognisable with your prior permission, and you can withdraw it at any time. I'll then remove them as soon as possible."]),
        ("13. Your data", ["How I handle your data is explained in the privacy statement on this website."]),
        ("14. Changes, complaints and applicable law", ["I may update these terms. The version on casperboekee.com at the time of your booking applies to you.", "Have a complaint? Email info@casperboekee.com and we'll sort it out together. Dutch law applies to our agreement."]),
    ],
}
NL["terms"] = {
    "eyebrow": "Voorwaarden",
    "h1": "Algemene voorwaarden",
    "updated": "Laatst bijgewerkt: 3 oktober 2026",
    "lead": "In gewone taal: wat je van mij kunt verwachten, en wat ik van jou verwacht.",
    "sections": [
        ("1. Voor wie en waarvoor", ["Deze voorwaarden gelden voor alle personal training, Muay Thai-trainingen, trainingsschema's, de Performance Scan en coaching van Casper Boekee Personal Training (KvK 89761286), Marius Bauerstraat 28, 1062 AR Amsterdam. Door een sessie, pakket of scan te boeken, ga je akkoord met deze voorwaarden. De actuele versie staat altijd op casperboekee.com."]),
        ("2. Gratis kennismakingsgesprek en proeftraining", ["Het kennismakingsgesprek van 10 minuten en de proeftraining van 30 minuten zijn gratis en vrijblijvend."]),
        ("3. Sessies boeken", ["We plannen sessies samen, via WhatsApp, e-mail of het contactformulier. Een sessie staat vast zodra ik hem heb bevestigd. Kom je te laat, dan eindigt de sessie toch op de afgesproken tijd."]),
        ("4. Afzeggen of verzetten", ["Tot 24 uur van tevoren kun je een sessie kosteloos afzeggen of verzetten. Zeg je later af of kom je niet, dan wordt de sessie in rekening gebracht of van je rittenkaart afgeboekt.", "Ziek? Laat het zo vroeg mogelijk weten. Bij plotselinge ziekte of overmacht zoek ik een redelijke oplossing, maar dat is geen recht.", "Moet ik zelf afzeggen, dan verzetten we de sessie zonder extra kosten."]),
        ("5. Prijzen en betalen", ["De prijzen staan op casperboekee.com en zijn inclusief 21% btw. Je ontvangt een factuur per e-mail; betalen kan met iDEAL of bankoverschrijving binnen 14 dagen.", "Een pakket van 10 sessies en de Performance Scan betaal je vóór de eerste sessie. Losse sessies factureer ik achteraf. Een prijswijziging geldt nooit voor een pakket dat je al hebt gekocht.", "Betaal je niet op tijd, dan stuur ik eerst een herinnering. Blijft betaling uit, dan kan ik sessies pauzeren tot je hebt betaald en de wettelijke incassokosten en rente in rekening brengen.", "Spreken we een coachingtraject met een maandbedrag af, dan leggen we de looptijd, het bedrag en de opzegtermijn vooraf schriftelijk vast, bijvoorbeeld per e-mail of WhatsApp."]),
        ("6. De 10-rittenkaart", ["Een rittenkaart van 10 sessies is 6 maanden geldig vanaf de aankoopdatum. Daarna vervallen de resterende sessies.", "Kun je door een blessure, ziekte of zwangerschap een tijd niet trainen? Laat het me weten, dan verleng ik de kaart met de periode dat je niet kon trainen.", "De kaart is persoonlijk en niet overdraagbaar: het assessment en het trainingsplan zijn op jou afgestemd. Het assessment bij de start en de hertests zijn bij de kaart inbegrepen.", "Heb je een trainingsschema zonder PT (€35) gekocht? Koop je binnen 3 maanden na die aankoop een 10-rittenkaart, dan trek ik de €35 af van de prijs. Dit geldt eenmalig per trainingsschema."]),
        ("7. Tussentijds stoppen en geld terug", ["Stop je tussentijds, dan betaal ik de resterende sessies niet terug; je kunt ze binnen de geldigheid nog gebruiken.", "De uitzondering: kun je door een medische reden blijvend niet meer trainen, bijvoorbeeld op advies van een arts, dan betaal ik de sessies terug die je niet hebt gebruikt. De sessies die je wel hebt gehad, reken ik dan tegen de losse prijs (€95) en trek ik af van wat je hebt betaald."]),
        ("8. Bedenktijd bij boeken op afstand", ["Boek je als consument op afstand, bijvoorbeeld via het contactformulier, WhatsApp of e-mail, dan heb je 14 dagen bedenktijd vanaf de dag van je boeking. In die tijd kun je zonder opgaaf van reden annuleren; je krijgt je betaling dan binnen 14 dagen terug.", "Wil je binnen die 14 dagen al starten? Dan vraag je mij uitdrukkelijk om direct te beginnen. Annuleer je daarna alsnog binnen de bedenktijd, dan betaal je voor de sessies die je al hebt gehad, tegen de losse prijs, en krijg je de rest terug. Is een pakket binnen de bedenktijd helemaal gebruikt, dan vervalt het herroepingsrecht."]),
        ("9. Gezondheid en veiligheid", ["Trainen brengt altijd een risico op blessures met zich mee. Vertel me voor je eerste sessie over blessures, klachten, medicijngebruik, zwangerschap en andere dingen die invloed hebben op je training, en meld het meteen als er iets verandert.", "Bij een medische aandoening of een recente blessure overleg je eerst met je huisarts of fysiotherapeut. Ik kan je om een akkoord van een arts vragen voordat we starten.", "Ik ben personal trainer, geen arts of fysiotherapeut. Mijn trainingen, metingen en adviezen zijn geen medisch onderzoek, diagnose of behandeling.", "Volg tijdens de training mijn aanwijzingen op, stop als iets niet goed voelt en zeg het meteen. Je traint niet onder invloed van alcohol of drugs."]),
        ("10. Aansprakelijkheid", ["Ik coach zorgvuldig. Ik ben niet aansprakelijk voor blessures of schade die ontstaan doordat je informatie over je gezondheid niet of niet volledig hebt gedeeld, doordat je mijn aanwijzingen niet hebt opgevolgd, of door trainen zonder mijn begeleiding.", "Ben ik wel aansprakelijk, dan is mijn aansprakelijkheid beperkt tot het bedrag dat je voor het betreffende pakket of de betreffende sessie hebt betaald, voor zover de wet dat toestaat. Dit beperkt geen aansprakelijkheid die volgens de wet niet beperkt mag worden, zoals bij opzet of grove nalatigheid.", "Voor je eigen spullen in de gym ben je zelf verantwoordelijk. Voor de faciliteiten van de gym gelden de huisregels van de gym."]),
        ("11. Jonger dan 16", ["Ben je jonger dan 16? Dan heb ik vooraf toestemming van je ouder of voogd nodig voor het contactformulier, de kennismaking en de training. De ouder of voogd sluit de overeenkomst en is mijn aanspreekpunt voor betalingen."]),
        ("12. Foto's en video's", ["Ik maak soms foto's of video's tijdens trainingen, bijvoorbeeld voor je trainingsschema of je voortgang, of voor Instagram en deze website. Beelden waarop je herkenbaar bent, plaats ik alleen met jouw toestemming vooraf, en je kunt die altijd intrekken. Dan haal ik ze zo snel mogelijk weg."]),
        ("13. Jouw gegevens", ["Hoe ik met je gegevens omga, lees je in de privacyverklaring op deze website."]),
        ("14. Wijzigingen, klachten en toepasselijk recht", ["Ik kan deze voorwaarden aanpassen. Voor jou geldt de versie die op casperboekee.com stond op het moment van je boeking.", "Heb je een klacht? Mail naar info@casperboekee.com, dan lossen we het samen op. Op onze overeenkomst is Nederlands recht van toepassing."]),
    ],
}

# Btw-regel bij de prijzen (afhankelijk van vat_mode in SITE)
if SITE["vat_mode"] == "kor":
    EN["prices"]["vat"] = "No VAT is charged (small businesses scheme, KOR)."
    NL["prices"]["vat"] = "Er wordt geen btw gerekend (kleineondernemersregeling)."
else:
    EN["prices"]["vat"] = f"All prices include {SITE['vat_rate']}% VAT."
    NL["prices"]["vat"] = f"Alle prijzen zijn inclusief {SITE['vat_rate']}% btw."


# ---------- Los trainingsschema (zonder PT) ----------
EN["meta"]["training-plan"] = {"title": "Personal Training Plan without PT (€35) | Casper Boekee", "desc": "A personal training plan from personal trainer Casper Boekee for €35. Fill in the questionnaire and get a 6-week plan as a PDF, checked and adjusted by hand."}
NL["meta"]["training-plan"] = {"title": "Persoonlijk trainingsschema zonder PT (€35) | Casper Boekee", "desc": "Een persoonlijk trainingsschema van personal trainer Casper Boekee voor €35. Vul de vragenlijst in en ontvang een schema van 6 weken als pdf, door mij nagekeken en aangepast."}
EN["plan_page"] = {
    "eyebrow": "Training plan · €35",
    "h1": "Your personal training plan",
    "lead": "Want to train on your own, but with a plan that actually fits you? Fill in the questionnaire and I put together a 6-week training plan for you. Not a template: I check and adjust every plan myself.",
    "steps": [("Questionnaire", "Tell me about your goal, experience, schedule and where you train. Takes about 5 minutes."),
              ("Payment", "Within 1 working day you receive an invoice with an iDEAL payment link (€35 incl. VAT)."),
              ("Your plan", "Within 3 working days after payment you get your plan as a PDF, with 1 free adjustment after your feedback.")],
    "includes": ["6-week plan, built around your goal and level", "Warm-up, sets, reps and rest per exercise", "Progression: how to make it harder week by week", "1 free adjustment after your feedback", "Start personal training within 3 months? You get the €35 back as a discount on a 10-session pass"],
    "form_h": "Questionnaire",
    "f": {
        "name": "Name", "email": "Email", "phone": "Phone (optional)", "age": "Age",
        "goal": "Main goal", "goals": ["Get stronger", "Build muscle", "Lose fat", "Improve fitness / conditioning", "Move better, with less discomfort", "Support my Muay Thai / combat sport"],
        "level": "Training experience", "levels": ["Beginner (less than 6 months)", "Some experience (6 months – 2 years)", "Experienced (more than 2 years)"],
        "days": "How many days per week can you train?", "minutes": "How long per session?", "minutes_opts": ["30–45 minutes", "45–60 minutes", "60–90 minutes"],
        "where": "Where do you train?", "where_opts": ["At the gym", "At home with some equipment", "At home without equipment", "Outdoors / in the park"],
        "equipment": "What equipment do you have? (if at home)",
        "health": "Injuries, complaints or medical conditions I should know about?", "health_ph": "For example: knee pain when squatting, old shoulder injury. Leave empty if none.",
        "notes": "Anything else? Exercises you love or hate, sports you do", 
        "consent_health": "I agree that Casper uses the health information I share only to make my training plan.",
        "consent_terms": "I agree to the terms and conditions. I want my plan to be made right after payment, so the 14-day cooling-off period ends once I receive it.",
        "submit": "Send questionnaire", "subject": "Training plan request (€35)",
    },
    "disclaimer": "A training plan is not medical advice. Do you have complaints or a medical condition? Check with your doctor or physio first.",
}
NL["plan_page"] = {
    "eyebrow": "Trainingsschema · €35",
    "h1": "Jouw persoonlijk trainingsschema",
    "lead": "Wil je zelfstandig trainen, maar met een plan dat echt bij jou past? Vul de vragenlijst in en ik stel een trainingsschema van 6 weken voor je op. Geen standaardschema: elk schema kijk ik zelf na en pas ik aan.",
    "steps": [("Vragenlijst", "Vertel over je doel, ervaring, planning en waar je traint. Duurt ongeveer 5 minuten."),
              ("Betalen", "Binnen 1 werkdag ontvang je een factuur met een iDEAL-betaallink (€35 incl. btw)."),
              ("Jouw schema", "Binnen 3 werkdagen na betaling krijg je je schema als pdf, met 1 gratis aanpassing na je feedback.")],
    "includes": ["Schema van 6 weken, afgestemd op je doel en niveau", "Warming-up, sets, herhalingen en rust per oefening", "Progressie: hoe je het week na week zwaarder maakt", "1 gratis aanpassing na je feedback", "Start je binnen 3 maanden met personal training? Dan krijg je de €35 terug als korting op een 10-rittenkaart"],
    "form_h": "Vragenlijst",
    "f": {
        "name": "Naam", "email": "E-mail", "phone": "Telefoon (optioneel)", "age": "Leeftijd",
        "goal": "Belangrijkste doel", "goals": ["Sterker worden", "Spiermassa opbouwen", "Vet verliezen", "Conditie verbeteren", "Beter bewegen, met minder klachten", "Mijn Muay Thai / vechtsport ondersteunen"],
        "level": "Trainingservaring", "levels": ["Beginner (korter dan 6 maanden)", "Enige ervaring (6 maanden – 2 jaar)", "Ervaren (langer dan 2 jaar)"],
        "days": "Hoeveel dagen per week kun je trainen?", "minutes": "Hoe lang per training?", "minutes_opts": ["30–45 minuten", "45–60 minuten", "60–90 minuten"],
        "where": "Waar train je?", "where_opts": ["In de sportschool", "Thuis met wat materiaal", "Thuis zonder materiaal", "Buiten / in het park"],
        "equipment": "Welk materiaal heb je? (als je thuis traint)",
        "health": "Blessures, klachten of medische aandoeningen die ik moet weten?", "health_ph": "Bijvoorbeeld: kniepijn bij squatten, oude schouderblessure. Laat leeg als er niets is.",
        "notes": "Nog iets? Oefeningen die je leuk of niet leuk vindt, sporten die je doet",
        "consent_health": "Ik geef toestemming dat Casper de gezondheidsinformatie die ik deel alleen gebruikt om mijn schema te maken.",
        "consent_terms": "Ik ga akkoord met de algemene voorwaarden. Ik wil dat mijn schema direct na betaling wordt gemaakt, waardoor de bedenktijd van 14 dagen vervalt zodra ik het ontvang.",
        "submit": "Vragenlijst versturen", "subject": "Aanvraag trainingsschema (€35)",
    },
    "disclaimer": "Een trainingsschema is geen medisch advies. Heb je klachten of een medische aandoening? Overleg eerst met je huisarts of fysiotherapeut.",
}

EN["plan_page"]["quiz"] = {
    "intro": "8 short questions · about 2 minutes. At the end you see the outline of your plan.",
    "start": "Start the questionnaire", "of": "of", "back": "Back", "next": "Next",
    "q_goal": "What is your main goal?",
    "q_areas": "Any focus areas?",
    "areas": ["Core and stability", "Upper body", "Lower body", "Posture", "Power and speed", "Mobility"],
    "areas_max": "You can choose up to 2 focus areas.",
    "goal_more": "Anything else specific you want to focus on? (optional)", "goal_more_ph": "For example: a stronger core for Muay Thai, my first pull-up, better balance",
    "q_level": "How much training experience do you have?",
    "q_days": "How many days per week can you train?", "q_minutes": "How long per session?",
    "q_where": "Where do you train?", "eq_ph": "For example: dumbbells up to 12 kg, resistance bands, pull-up bar",
    "q_med": "Short health check: does any of this apply to you?",
    "med": ["A doctor has told you that you have a heart condition or high blood pressure", "You get chest pain, or feel dizzy or faint during exercise", "You are pregnant or gave birth less than 6 months ago", "A doctor has advised you not to exercise"],
    "med_none": "No, none of these",
    "med_note": "Please check with your GP before you start the plan. You can still order it; I'll take this into account.",
    "med_ok": "I'll check with my GP before I start.",
    "med_row": "checks with GP before starting",
    "q_health": "Do you have injuries or complaints?", "health_no": "No, nothing", "health_yes": "Yes, I'll explain",
    "days_unit": "days", "days_unit_one": "day", "stat_days": "sessions per week", "stat_weeks": "weeks", "stat_min": "minutes per session",
    "result_eyebrow": "Your plan outline", "result_h": "This is what I'll build for you",
    "rows": {"goal": "Goal", "focus": "Focus", "areas": "Extra focus", "more": "Specific focus", "schedule": "Schedule", "phases": "Structure", "level": "Level", "where": "Where", "health": "Complaints", "med": "Health check"},
    "focus": [
        "Strength: compound lifts like squat, deadlift and press, with low reps and plenty of rest.",
        "Muscle: enough sets per muscle group, mostly in the 8–12 rep range.",
        "Fat loss: strength training to keep your muscle, plus circuits for extra energy use.",
        "Fitness: intervals and circuits, built up from easy to tough.",
        "Moving better: mobility, stability and controlled strength, built up gradually.",
        "Combat sport: explosive strength, core stability and conditioning that fits next to your training.",
    ],
    "split": {"1": "1× full body per week, covering the whole body", "2": "2× full body per week", "3": "3× full body per week, each day a different emphasis", "4": "4× per week: 2× upper body, 2× lower body", "5": "5× per week: upper/lower split plus 1 conditioning session"},
    "phases": "Week 1–2: foundation and technique · Week 3–4: build up · Week 5–6: make it harder",
    "level_notes": ["With explanation and simple variations for every exercise", "With clear progression each week", "With harder variations and more volume"],
    "health_note": "I'll take your complaints into account (see your note).",
    "price": "€35", "price_note": "incl. VAT · one-off",
    "order_h": "Order your plan",
    "pay_note": "You don't pay anything yet. Within 1 working day you receive an invoice with an iDEAL payment link. After payment you get your plan within 3 working days.",
    "submit": "Order my plan · €35",
    "success": "Done! Within 1 working day you receive the invoice with an iDEAL payment link by email.",
}
NL["plan_page"]["quiz"] = {
    "intro": "8 korte vragen · ongeveer 2 minuten. Aan het eind zie je de opzet van jouw schema.",
    "start": "Start de vragenlijst", "of": "van", "back": "Vorige", "next": "Volgende",
    "q_goal": "Wat is je belangrijkste doel?",
    "q_areas": "Wil je ergens extra op focussen?",
    "areas": ["Core en stabiliteit", "Bovenlichaam", "Onderlichaam", "Houding", "Explosiviteit en snelheid", "Mobiliteit"],
    "areas_max": "Je kunt maximaal 2 focusgebieden kiezen.",
    "goal_more": "Andere specifieke dingen waar je op wilt focussen? (optioneel)", "goal_more_ph": "Bijvoorbeeld: een sterkere core voor Muay Thai, mijn eerste pull-up, betere balans",
    "q_level": "Hoeveel trainingservaring heb je?",
    "q_days": "Hoeveel dagen per week kun je trainen?", "q_minutes": "Hoe lang per training?",
    "q_where": "Waar train je?", "eq_ph": "Bijvoorbeeld: dumbbells tot 12 kg, weerstandsbanden, optrekstang",
    "q_med": "Korte gezondheidscheck: geldt een van deze voor jou?",
    "med": ["Een arts heeft gezegd dat je een hartprobleem of hoge bloeddruk hebt", "Je krijgt pijn op de borst, of wordt duizelig of flauw bij inspanning", "Je bent zwanger of korter dan 6 maanden geleden bevallen", "Een arts heeft je afgeraden om te sporten"],
    "med_none": "Nee, geen van deze",
    "med_note": "Overleg dan eerst met je huisarts voordat je met het schema start. Bestellen kan gewoon; ik houd er rekening mee.",
    "med_ok": "Ik overleg met mijn huisarts voordat ik start.",
    "med_row": "overlegt eerst met huisarts",
    "q_health": "Heb je blessures of klachten?", "health_no": "Nee, niets", "health_yes": "Ja, ik licht het toe",
    "days_unit": "dagen", "days_unit_one": "dag", "stat_days": "trainingen per week", "stat_weeks": "weken", "stat_min": "minuten per training",
    "result_eyebrow": "Jouw schema-opzet", "result_h": "Dit ga ik voor je maken",
    "rows": {"goal": "Doel", "focus": "Focus", "areas": "Extra focus", "more": "Specifieke focus", "schedule": "Planning", "phases": "Opbouw", "level": "Niveau", "where": "Waar", "health": "Klachten", "med": "Gezondheidscheck"},
    "focus": [
        "Kracht: basisoefeningen zoals squat, deadlift en press, met lage herhalingen en ruime rust.",
        "Spieropbouw: genoeg sets per spiergroep, vooral in het bereik van 8–12 herhalingen.",
        "Vetverlies: krachttraining om je spieren te behouden, plus circuits voor extra energieverbruik.",
        "Conditie: intervaltraining en circuits, opgebouwd van rustig naar pittig.",
        "Beter bewegen: mobiliteit, stabiliteit en gecontroleerde kracht, rustig opgebouwd.",
        "Vechtsport: explosieve kracht, core-stabiliteit en conditie die past naast je trainingen.",
    ],
    "split": {"1": "1× full body per week, het hele lichaam in één training", "2": "2× full body per week", "3": "3× full body per week, elke dag een andere nadruk", "4": "4× per week: 2× bovenlichaam, 2× onderlichaam", "5": "5× per week: boven/onder-split plus 1 conditietraining"},
    "phases": "Week 1–2: basis en techniek · Week 3–4: opbouwen · Week 5–6: zwaarder maken",
    "level_notes": ["Met uitleg en eenvoudige varianten bij elke oefening", "Met duidelijke progressie per week", "Met zwaardere varianten en meer volume"],
    "health_note": "Ik houd rekening met je klachten (zie je toelichting).",
    "price": "€35", "price_note": "incl. btw · eenmalig",
    "order_h": "Bestel je schema",
    "pay_note": "Je betaalt nu nog niets. Binnen 1 werkdag krijg je een factuur met een iDEAL-betaallink. Na betaling heb je je schema binnen 3 werkdagen.",
    "submit": "Bestel mijn schema · €35",
    "success": "Gelukt! Binnen 1 werkdag krijg je de factuur met een iDEAL-betaallink in je mail.",
}

# Direct betalen met iDEAL via Mollie (alleen als SITE["plan_pay_url"] is ingevuld)
if SITE.get("plan_pay_url"):
    EN["plan_page"]["steps"][1] = ("Payment", "Right after the questionnaire you pay €35 (incl. VAT) with iDEAL.")
    NL["plan_page"]["steps"][1] = ("Betalen", "Direct na de vragenlijst betaal je €35 (incl. btw) met iDEAL.")
    EN["plan_page"]["quiz"].update({
        "pay_note": "After sending, you go straight to the secure payment page (Mollie) to pay with iDEAL. After payment you get your plan within 3 working days.",
        "submit": "Order and pay · €35",
        "success": "Done! You're being sent to the payment page…",
    })
    NL["plan_page"]["quiz"].update({
        "pay_note": "Na het versturen ga je direct naar de beveiligde betaalpagina (Mollie) om met iDEAL te betalen. Na betaling heb je je schema binnen 3 werkdagen.",
        "submit": "Bestel en betaal · €35",
        "success": "Gelukt! Je gaat nu naar de betaalpagina…",
    })
    for _lang, _txt in ((EN, "Payments for the training plan are handled by Mollie B.V. (payment service provider), which receives the details needed for the payment."), (NL, "Betalingen voor het trainingsschema lopen via Mollie B.V. (betaaldienstverlener), die de gegevens ontvangt die nodig zijn voor de betaling.")):
        for _i, _sec in enumerate(_lang["privacy"]["sections"]):
            if _sec[0] in ("When you request a training plan", "Als je een trainingsschema aanvraagt"):
                _lang["privacy"]["sections"][_i] = (_sec[0], list(_sec[1]) + [_txt])

EN["faq"]["items"]["home_need"] = ("What do I need at home?", "A free space of about 2 by 2 metres is enough. I bring the equipment: resistance bands, light weights and a mat. You only need comfortable clothes and shoes.")
NL["faq"]["items"]["home_need"] = ("Wat heb ik thuis nodig?", "Een vrije plek van ongeveer 2 bij 2 meter is genoeg. Ik neem het materiaal mee: weerstandsbanden, lichte gewichten en een mat. Jij hebt alleen makkelijke kleding en schoenen nodig.")
EN["lp"]["personal-training-at-home"] = {
    "eyebrow": "Personal training · at home", "h1": "Personal training at home", "sub": "For seniors and anyone who prefers not to go to a gym",
    "lead": "Stay strong, mobile and independent, without travelling to a gym. I come to your home in Amsterdam with everything we need.",
    "hero_alt": "Casper Boekee smiling during a coaching session", "img": "n-smile", "badge": "€95 per session · €850 for 10 · travel included",
    "why_eyebrow": "Why at home", "why_h": "Training that fits your daily life",
    "why": [["No travel, no crowds", "We train in your own living room, at a time that suits you."], ["Built up calmly", "We start at your level and build up step by step, with attention to safety."], ["I bring the equipment", "Bands, light weights and a mat. You don't need to buy anything."], ["Aimed at daily life", "We work on getting up from a chair, climbing stairs, lifting and balance."]],
    "who_eyebrow": "Who it's for", "who_h": "This is for you if",
    "who": ["you're 60+ and want to stay strong and independent", "you'd rather not go to a gym", "you want to start moving again after a period of inactivity", "you want to work on your balance and stability", "you're arranging this for your father or mother: feel free to get in touch"],
    "note": "I come to your home within Amsterdam; travel is included in the price. Outside Amsterdam by arrangement. I'm a personal trainer, not a doctor or physiotherapist. With a medical condition, check with your GP first.",
    "steps_h": "How it works",
    "steps": [["Free intro call", "A short phone call about your goal and your health. Then a free 30-minute visit at your home to see what you'd like to be able to do."], ["Screening", "Simple tests of strength, balance and mobility show where we start."], ["Training at home", "1 or 2 times a week, at your pace, with a plan that grows with you."]],
    "faq": ["home_need", "injury", "how_often", "level", "price"],
    "meta_title": "Personal Trainer at Home Amsterdam | Seniors | Casper Boekee", "meta_desc": "Personal training at home in Amsterdam, for seniors and anyone who prefers not to go to a gym. Strength, balance and mobility, built up calmly. Free intro.",
}
NL["lp"]["personal-training-at-home"] = {
    "eyebrow": "Personal training · aan huis", "h1": "Personal training aan huis", "sub": "Voor ouderen en iedereen die liever niet naar de sportschool gaat",
    "lead": "Sterk, soepel en zelfstandig blijven, zonder naar een sportschool te hoeven. Ik kom bij je thuis in Amsterdam, met al het materiaal dat we nodig hebben.",
    "hero_alt": "Casper Boekee lacht tijdens een coachingsessie", "img": "n-smile", "badge": "€95 per sessie · €850 voor 10 · reistijd inbegrepen",
    "why_eyebrow": "Waarom aan huis", "why_h": "Trainen dat past bij je dagelijks leven",
    "why": [["Geen reistijd, geen drukte", "We trainen gewoon in je eigen woonkamer, op een moment dat jou uitkomt."], ["Rustig opgebouwd", "We beginnen op jouw niveau en bouwen stap voor stap op, met aandacht voor veiligheid."], ["Ik neem het materiaal mee", "Banden, lichte gewichten en een mat. Je hoeft niets te kopen."], ["Gericht op het dagelijks leven", "We werken aan opstaan uit een stoel, traplopen, tillen en balans."]],
    "who_eyebrow": "Voor wie", "who_h": "Dit is voor jou als",
    "who": ["je 60+ bent en sterk en zelfstandig wilt blijven", "je liever niet naar een sportschool gaat", "je na een periode van weinig bewegen weer wilt beginnen", "je wilt werken aan je balans en stabiliteit", "je dit regelt voor je vader of moeder: neem gerust contact op"],
    "note": "Ik kom bij je thuis binnen Amsterdam; reistijd zit in de prijs. Daarbuiten in overleg. Ik ben personal trainer, geen arts of fysiotherapeut. Heb je een medische aandoening? Overleg dan eerst met je huisarts.",
    "steps_h": "Zo werkt het",
    "steps": [["Gratis kennismakingsgesprek", "Een kort telefoongesprek over je doel en je gezondheid. Daarna een gratis bezoek van 30 minuten bij je thuis om te kijken wat je weer (beter) wilt kunnen."], ["Screening", "Eenvoudige testjes voor kracht, balans en mobiliteit laten zien waar we beginnen."], ["Training aan huis", "1 of 2 keer per week, in jouw tempo, met een plan dat met je meegroeit."]],
    "faq": ["home_need", "injury", "how_often", "level", "price"],
    "meta_title": "Personal trainer aan huis Amsterdam | Ouderen | Casper Boekee", "meta_desc": "Personal training aan huis in Amsterdam, voor ouderen en iedereen die liever niet naar de sportschool gaat. Kracht, balans en mobiliteit, rustig opgebouwd. Gratis kennismaking.",
}

EN["prices"]["home"] = {"title": "Personal training at home", "text": "For seniors and anyone who prefers not to go to a gym. I come to your home in Amsterdam with all the equipment.", "meta": "Same prices · travel within Amsterdam included", "cta": "More about training at home"}
NL["prices"]["home"] = {"title": "Personal training aan huis", "text": "Voor ouderen en iedereen die liever niet naar de sportschool gaat. Ik kom bij je thuis in Amsterdam, met al het materiaal.", "meta": "Zelfde prijzen · reistijd binnen Amsterdam inbegrepen", "cta": "Meer over training aan huis"}

# Meta (titel/omschrijving) van alle landingspagina's; staat onderaan zodat later toegevoegde pagina's ook meedoen.
for _L in (EN, NL):
    for _k, _v in _L["lp"].items():
        _L["meta"][_k] = {"title": _v["meta_title"], "desc": _v["meta_desc"]}

EN["prices"]["other_h"] = "Other options"
NL["prices"]["other_h"] = "Andere opties"
EN["prices"]["plan"].update({"short": "Prefer to train on your own? Answer a few questions and I'll build your plan. Move on to PT later? The €35 comes off your 10-session pass.", "short_meta": "PDF · 6 weeks · €35"})
NL["prices"]["plan"].update({"short": "Liever zelf trainen? Beantwoord een paar vragen en ik stel je schema op. Later toch met PT starten? Dan gaat de €35 van je 10-rittenkaart af.", "short_meta": "Pdf · 6 weken · €35"})
EN["prices"]["home"].update({"short": "For seniors and anyone who prefers not to go to a gym. I come to your home.", "short_meta": "Same prices · within Amsterdam"})
NL["prices"]["home"].update({"short": "Voor ouderen en wie liever niet naar de sportschool gaat. Ik kom bij je thuis.", "short_meta": "Zelfde prijzen · binnen Amsterdam"})
EN["prices"]["biz"].update({"title_short": "For companies", "short": "Team-building and weekly bootcamps for your team.", "short_meta": "Muay Thai or functional", "cta_short": "View packages"})
NL["prices"]["biz"].update({"title_short": "Voor bedrijven", "short": "Teambuilding en vaste bootcamps voor je team.", "short_meta": "Muay Thai of functional", "cta_short": "Bekijk de pakketten"})
EN["biz_page"] = {
    "eyebrow": "For companies", "h1": "Corporate training", "sub": "Team-building & bootcamps", "badge": "Team-building from €495 · weekly from €175 · excl. VAT",
    "lead": "Muay Thai or functional bootcamps for your team: at your location or outdoors, with all equipment included.", "hero_alt": "Muay Thai padwork during a training session", "cta": "Request a quote",
    "packs_eyebrow": "Packages", "packs_h": "Choose what fits your team",
    "session_eyebrow": "A session", "session_h": "What 60 minutes look like",
    "session": [["Warm-up in pairs", "Mobility and short partner games, so colleagues work together straight away."], ["Muay Thai technique", "Jab, cross, knee and kick on the pads, taking turns in pairs. No sparring."], ["Team circuit", "Teams of 3–4 rotate past stations: pads, strength, sprint and core, with points per team."], ["Team challenge and cool-down", "A shared goal for the whole group, then stretching and one practical tip for the office."]],
    "why_eyebrow": "Practical", "why_h": "Easy to organise",
    "why": [["At your location or outdoors", "In a meeting room, the car park or a park nearby. No venue? We'll find one together."], ["All equipment included", "I bring gloves, pads, bands and everything else we need."], ["For every level", "Everyone joins at their own pace, from first-timers to sporty colleagues."], ["Safe", "Participants fill in a short health check beforehand, so I can take complaints into account."]],
    "contact_eyebrow": "Quote", "contact_h": "Request a quote", "contact_points": ["Proposal within 1 working day", "Amsterdam and surroundings", "Prices excl. VAT"], "interest_label": "What are you interested in?", "contact_lead": "Tell me how many people, which package and where you'd like to train. You'll receive a proposal within 1 working day.",
}
NL["biz_page"] = {
    "eyebrow": "Voor bedrijven", "h1": "Bedrijfs\u00adtrainingen", "sub": "Teambuilding & bootcamps", "badge": "Teambuilding vanaf €495 · wekelijks vanaf €175 · excl. btw",
    "lead": "Muay Thai of functionele bootcamps voor je team: op jullie locatie of buiten, met al het materiaal inbegrepen.", "hero_alt": "Muay Thai-padwork tijdens een training", "cta": "Vraag een offerte aan",
    "packs_eyebrow": "Pakketten", "packs_h": "Kies wat bij je team past",
    "session_eyebrow": "Een training", "session_h": "Zo zien 60 minuten eruit",
    "session": [["Warming-up in duo's", "Mobiliteit en korte partnerspelletjes, zodat collega's meteen samenwerken."], ["Muay Thai-techniek", "Jab, cross, knie en trap op de pads, om de beurt in duo's. Geen sparring."], ["Teamcircuit", "Teams van 3–4 rouleren langs stations: pads, kracht, sprint en core, met punten per team."], ["Teamchallenge en cooling-down", "Een gezamenlijk doel voor de hele groep, daarna stretchen en één praktische tip voor op kantoor."]],
    "why_eyebrow": "Praktisch", "why_h": "Makkelijk te regelen",
    "why": [["Op jullie locatie of buiten", "In een vergaderzaal, op het parkeerterrein of in een park in de buurt. Geen ruimte? Dan zoeken we samen iets."], ["Alle materiaal inbegrepen", "Ik neem handschoenen, pads, banden en de rest mee."], ["Voor elk niveau", "Iedereen doet mee in zijn eigen tempo, van beginners tot sportieve collega's."], ["Veilig", "Deelnemers vullen vooraf een korte gezondheidscheck in, zodat ik rekening kan houden met klachten."]],
    "contact_eyebrow": "Offerte", "contact_h": "Vraag een offerte aan", "contact_points": ["Voorstel binnen 1 werkdag", "Amsterdam en omgeving", "Prijzen excl. btw"], "interest_label": "Waar heb je interesse in?", "contact_lead": "Laat weten met hoeveel mensen, welk pakket en waar jullie willen trainen. Binnen 1 werkdag krijg je een voorstel.",
}
EN["meta"]["business"] = {"title": "Corporate Training & Team-building Bootcamps Amsterdam | Casper Boekee", "desc": "Muay Thai and functional bootcamps for companies in Amsterdam. Team-building from €495, weekly bootcamps from €175 per session (excl. VAT). Equipment included."}
NL["meta"]["business"] = {"title": "Bedrijfstrainingen & teambuilding-bootcamps Amsterdam | Casper Boekee", "desc": "Muay Thai en functionele bootcamps voor bedrijven in Amsterdam. Teambuilding vanaf €495, vaste bootcamp vanaf €175 per les (excl. btw). Materiaal inbegrepen."}

LANGS = {"en": EN, "nl": NL}

# ---------------------------------------------------------------------------
# Artikel: wat kost een personal trainer in Amsterdam? (SEO-pagina)
EN["cost"] = {
    "eyebrow": "Prices · Amsterdam",
    "h1": "What does a personal trainer cost in Amsterdam?",
    "lead": "Short answer: a 60-minute 1-on-1 session with an independent personal trainer in Amsterdam usually costs somewhere between €40 and €120. With me it's €95 for a single session, or €850 for 10 sessions (€85 per session). Below I explain where the differences come from and what you get for that price.",
    "sections": [
        ("Why prices differ so much", [
            "Experience and education. A trainer who has just started often charges less than someone with years of experience and extra certifications.",
            "Specialisation. Training for a specific goal, such as Muay Thai, strength training with complaints or training for seniors, asks more knowledge than a standard gym session.",
            "What's included. Some trainers only charge for the hour on the floor. Others include an intake, assessments, a training plan and progress tests. Always check what you actually get.",
            "Session length and format. 30 or 45 minutes is cheaper per session than a full hour. Duo or small-group training is cheaper per person, but less personal.",
            "Location. Training in a gym, at a studio or at your home makes a difference in costs, for example because of rent or travel time.",
        ]),
        ("What you pay with me", [
            "Single session: €95 for 60 minutes, 1-on-1.",
            "10-session pass: €850, so €85 per session and €100 cheaper than 10 single sessions. The pass is valid for 6 months.",
            "Training at home in Amsterdam: same prices, travel time within Amsterdam included.",
            "Training plan without PT: €35 one-off, if you prefer to train on your own. Buy a 10-session pass within 3 months and the €35 comes off the price.",
            "All prices include 21% VAT. The 10-minute intro call and the 30-minute trial session are free and without obligation.",
        ]),
        ("What's included", [
            "With the 10-session pass you get an assessment at the start, a personal training plan and re-tests along the way, so you can see your progress in numbers. You also get access to my coaching app, where your plan and progress are kept.",
            "Every session is 1-on-1. You choose Muay Thai, Functional Strength or a mix of both. I adjust the training to your level and to any complaints you have.",
        ]),
        ("Is a personal trainer worth the money?", [
            "That depends on what you want. If you train regularly but don't make progress, want to learn a technique properly, or want to start again safely after a period of complaints or inactivity, a trainer helps you avoid mistakes and keep going.",
            "Tip: start with a free intro call and a few sessions. Then decide whether a package suits you. A package is cheaper per session, but only if you actually use it.",
        ]),
        ("How to choose a personal trainer", [
            "Ask what's included in the price: intake, plan, tests, contact between sessions.",
            "Check qualifications and read reviews from other clients.",
            "Ask about the cancellation policy and how long a package is valid.",
            "Book an intro call and see whether it clicks. A good trainer asks about your goal before talking about prices.",
        ]),
    ],
    "links_h": "Read more",
    "faq": ["price", "pay", "valid", "cancel", "how_often"],
    "meta_title": "What Does a Personal Trainer Cost in Amsterdam? | Casper Boekee",
    "meta_desc": "What a personal trainer costs in Amsterdam, why prices differ and what's included. Single session €95, 10 sessions €850 (incl. VAT). Free intro call.",
    "nav": "What does a personal trainer cost?",
}
NL["cost"] = {
    "eyebrow": "Prijzen · Amsterdam",
    "h1": "Wat kost een personal trainer in Amsterdam?",
    "lead": "Kort antwoord: een 1-op-1 sessie van 60 minuten bij een zelfstandige personal trainer in Amsterdam kost meestal ergens tussen de €40 en €120. Bij mij is dat €95 voor een losse sessie, of €850 voor 10 sessies (€85 per sessie). Hieronder leg ik uit waar de verschillen vandaan komen en wat je voor dat geld krijgt.",
    "sections": [
        ("Waarom de prijzen zo verschillen", [
            "Ervaring en opleiding. Een trainer die net begint, vraagt vaak minder dan iemand met jaren ervaring en extra certificaten.",
            "Specialisatie. Trainen voor een specifiek doel, zoals Muay Thai, krachttraining met klachten of training voor ouderen, vraagt meer kennis dan een standaard sportschoolsessie.",
            "Wat er inbegrepen is. Sommige trainers rekenen alleen het uur op de vloer. Anderen rekenen ook een intake, metingen, een trainingsplan en voortgangstests mee. Kijk dus altijd wat je echt krijgt.",
            "Duur en vorm van de sessie. 30 of 45 minuten is per sessie goedkoper dan een vol uur. Duo- of groepstraining is per persoon goedkoper, maar minder persoonlijk.",
            "Locatie. Trainen in een sportschool, in een studio of bij je thuis maakt verschil in kosten, bijvoorbeeld door huur of reistijd.",
        ]),
        ("Wat je bij mij betaalt", [
            "Losse sessie: €95 voor 60 minuten, 1-op-1.",
            "10-rittenkaart: €850, dus €85 per sessie en €100 goedkoper dan 10 losse sessies. De kaart is 6 maanden geldig.",
            "Training aan huis in Amsterdam: zelfde prijzen, reistijd binnen Amsterdam inbegrepen.",
            "Trainingsschema zonder PT: eenmalig €35, als je liever zelf traint. Koop je binnen 3 maanden een 10-rittenkaart, dan gaat de €35 van de prijs af.",
            "Alle prijzen zijn inclusief 21% btw. Het kennismakingsgesprek van 10 minuten en de proeftraining van 30 minuten zijn gratis en vrijblijvend.",
        ]),
        ("Wat er inbegrepen is", [
            "Bij de 10-rittenkaart krijg je een assessment bij de start, een persoonlijk trainingsplan en hertests onderweg, zodat je je vooruitgang in cijfers ziet. Je krijgt ook toegang tot mijn coaching-app, waarin je plan en je progressie bijgehouden worden.",
            "Elke sessie is 1-op-1. Je kiest Muay Thai, Functional Strength of een mix van allebei. Ik stem de training af op jouw niveau en op eventuele klachten.",
        ]),
        ("Is een personal trainer het geld waard?", [
            "Dat hangt af van wat je wilt. Train je wel, maar kom je niet vooruit, wil je een techniek goed leren, of wil je na een periode met klachten of weinig bewegen veilig opnieuw beginnen? Dan helpt een trainer je fouten te voorkomen en vol te houden.",
            "Tip: begin met een gratis kennismakingsgesprek en een paar sessies. Kies daarna of een pakket bij je past. Een pakket is per sessie goedkoper, maar alleen als je het ook echt gebruikt.",
        ]),
        ("Zo kies je een personal trainer", [
            "Vraag wat er in de prijs zit: intake, plan, tests, contact tussen de sessies.",
            "Check de opleiding en lees reviews van andere klanten.",
            "Vraag naar de afzegregels en hoe lang een pakket geldig is.",
            "Plan een kennismakingsgesprek en kijk of het klikt. Een goede trainer vraagt eerst naar je doel en praat pas daarna over prijzen.",
        ]),
    ],
    "links_h": "Lees verder",
    "faq": ["price", "pay", "valid", "cancel", "how_often"],
    "meta_title": "Wat kost een personal trainer in Amsterdam? | Casper Boekee",
    "meta_desc": "Wat kost een personal trainer in Amsterdam, waarom verschillen prijzen en wat zit erbij? Losse sessie €95, 10 sessies €850 (incl. btw). Gratis kennismaking.",
    "nav": "Wat kost een personal trainer?",
}
for _L in (EN, NL):
    _L["meta"]["personal-trainer-cost-amsterdam"] = {"title": _L["cost"]["meta_title"], "desc": _L["cost"]["meta_desc"]}

EN["lp"]["personal-training-amsterdam-west"]["mid"] = "n-cue"
EN["lp"]["pain-free-strength"]["mid"] = "n-observe"
EN["lp"]["personal-training-at-home"]["mid"] = "n-cablesmile"
NL["lp"]["personal-training-amsterdam-west"]["mid"] = "n-cue"
NL["lp"]["pain-free-strength"]["mid"] = "n-observe"
NL["lp"]["personal-training-at-home"]["mid"] = "n-cablesmile"

EN["gallery_alts"]["n-mobility"] = 'Casper Boekee coaching a laughing client during a mobility exercise with a stick'
EN["gallery_alts"]["n-latpull"] = "Casper Boekee guiding a client's arms during a lat pulldown"
EN["gallery_alts"]["n-overheadsmile"] = 'A client laughing during an overhead exercise with Casper Boekee'
EN["gallery_alts"]["n-squatfront"] = 'Casper Boekee demonstrating a barbell squat to a client'
EN["gallery_alts"]["n-squatlow"] = 'Casper Boekee demonstrating the bottom of a barbell squat'
EN["gallery_alts"]["n-backpress"] = 'Casper Boekee supporting a client during a seated dumbbell press'
NL["gallery_alts"]["n-mobility"] = 'Casper Boekee coacht een lachende klant bij een mobiliteitsoefening met een stok'
NL["gallery_alts"]["n-latpull"] = 'Casper Boekee begeleidt de armen van een klant bij de lat pulldown'
NL["gallery_alts"]["n-overheadsmile"] = 'Een klant lacht tijdens een overhead-oefening met Casper Boekee'
NL["gallery_alts"]["n-squatfront"] = 'Casper Boekee doet een barbell squat voor aan een klant'
NL["gallery_alts"]["n-squatlow"] = 'Casper Boekee laat het diepste punt van een barbell squat zien'
NL["gallery_alts"]["n-backpress"] = 'Casper Boekee ondersteunt een klant bij een zittende dumbbell press'

EN["nav"]["business"] = "For companies"
NL["nav"]["business"] = "Bedrijven"

EN["pt"]["home_link"] = "Prefer to train at home? I come to you"
NL["pt"]["home_link"] = "Liever thuis trainen? Ik kom ook bij je thuis"

# Menu en paginakoppen: beide disciplines zijn personal training
for _L in (EN, NL):
    _L["nav"]["personal-training"] = "Functional Strength"
    _L["pt"]["h1"] = "Functional Strength"
    _L["mt"]["eyebrow"] = "Personal training · Amsterdam"
EN["pt"]["sub"] = "Strength and stability. First a solid base, then we build strength."
NL["pt"]["sub"] = "Kracht en stabiliteit. Eerst een stevige basis, dan bouwen we kracht op."
EN["mt"]["sub"] = "Personal training: technique, padwork & conditioning"
NL["mt"]["sub"] = "Personal training: techniek, padwork & conditie"

# Bedrijvenpagina: zoekwoorden bedrijfsfitness & teambuilding
EN["biz_page"]["h1"] = "Corporate fitness"
NL["biz_page"]["h1"] = "Bedrijfs­fitness"
EN["meta"]["business"]["title"] = "Corporate Fitness & Team-building Amsterdam | Casper Boekee"
NL["meta"]["business"]["title"] = "Bedrijfsfitness & teambuilding Amsterdam | Casper Boekee"

# Duotraining en maandabonnement
SITE.update({"price_month": "€350", "price_single_duo": "€120", "price_ten_duo": "€1.100", "price_month_duo": "€480"})
EN["prices"]["mode"] = {"label": "Who's training?", "solo": "Just me", "duo": "Duo (2 people)"}
NL["prices"]["mode"] = {"label": "Wie traint er?", "solo": "Alleen ik", "duo": "Duo (met z'n tweeën)"}
EN["prices"]["single"]["meta_duo"] = "60 minutes · together with 2 people · €60 per person"
NL["prices"]["single"]["meta_duo"] = "60 minuten · met z'n tweeën · €60 per persoon"
EN["prices"]["ten"]["meta_duo"] = "€110 per session · €55 per person · 60 minutes · includes:"
NL["prices"]["ten"]["meta_duo"] = "€110 per sessie · €55 per persoon · 60 minuten · inclusief:"
EN["prices"]["month"] = {"qty": "4", "unit": ["per", "month"], "tag": "Best results", "meta": "€87.50 per session · 60 minutes · 1-on-1 · minimum 3 months",
    "meta_duo": "€120 per session · €60 per person · minimum 3 months",
    "plus": ["Your own fixed training slot every week, guaranteed", "Monthly check-in and progress report", "WhatsApp coaching between sessions", "Take 1 unused session to the next month", "Pause your membership whenever you need to", "Welcome pack with 3 CB items when you start", "Everything from the 10-session pass: screening, app, plan and re-tests", "After 3 months: cancel monthly"]}
NL["prices"]["month"] = {"qty": "4", "unit": ["per", "maand"], "tag": "Beste resultaat", "meta": "€87,50 per sessie · 60 minuten · 1-op-1 · minimaal 3 maanden",
    "meta_duo": "€120 per sessie · €60 per persoon · minimaal 3 maanden",
    "plus": ["Elke week je eigen vaste trainingstijd, gegarandeerd", "Maandelijkse check-in en voortgangsrapport", "WhatsApp-coaching tussen de trainingen", "1 ongebruikte sessie mag mee naar de volgende maand", "Je abonnement pauzeren wanneer dat nodig is", "Welkomstpakket met 3 CB-items bij de start", "Alles van de 10-rittenkaart: screening, app, plan en hertests", "Na 3 maanden maandelijks opzegbaar"]}

def _add_terms(L, month, duo):
    secs = L["terms"]["sections"]
    out = []
    for h, body in secs:
        out.append([h.split(". ", 1)[1], body])
        if h.startswith("6. "):
            out.append(month); out.append(duo)
    L["terms"]["sections"] = [[f"{i}. {h}", b] for i, (h, b) in enumerate(out, 1)]
_add_terms(NL, ["Maandabonnement", ["Het maandabonnement bestaat uit 4 sessies per maand. Je betaalt per maand vooraf. Het abonnement loopt minimaal 3 maanden; daarna kun je het elke maand opzeggen met een opzegtermijn van 1 maand.", "Je vaste trainingstijd is voor jou gereserveerd. Zeg je op tijd af (meer dan 24 uur van tevoren), dan plannen we de sessie in dezelfde of de volgende maand in. Van de sessies die je niet gebruikt, mag je er 1 meenemen naar de volgende maand; de rest vervalt aan het einde van de maand.", "Bij het abonnement horen een maandelijkse check-in met voortgangsrapport en WhatsApp-coaching tussen de trainingen (antwoord binnen 24 uur op werkdagen). Bij de start van je abonnement krijg je een welkomstpakket met 3 CB-items cadeau.", "Je kunt je abonnement pauzeren wanneer dat nodig is, bijvoorbeeld bij vakantie, drukte, ziekte of een blessure. Laat het zo snel mogelijk weten, bij een vakantie minstens 1 week van tevoren. Tijdens de pauze betaal je niets. De pauze telt niet mee voor de minimale looptijd van 3 maanden."]],
                ["Duotraining", ["Bij duotraining trainen 2 personen samen in één sessie. De prijs geldt voor de sessie, niet per persoon. Kan één van jullie niet, dan gaat de sessie gewoon door met de ander of verzetten we hem samen, volgens de regels voor afzeggen."]])
_add_terms(EN, ["Monthly membership", ["The monthly membership includes 4 sessions per month, paid monthly in advance. It runs for at least 3 months; after that you can cancel each month with 1 month's notice.", "Your fixed training slot is reserved for you. If you cancel in time (more than 24 hours ahead), we reschedule the session in the same or the following month. You may carry 1 unused session over to the next month; any other unused sessions expire at the end of the month.", "The membership includes a monthly check-in with a progress report and WhatsApp coaching between sessions (reply within 24 hours on working days). When your membership starts, you get a welcome pack with 3 CB items as a gift.", "You can pause your membership whenever you need to, for example for a holiday, a busy period, illness or an injury. Let me know as soon as possible, and at least 1 week ahead for a holiday. You don't pay during the pause. The pause doesn't count towards the 3-month minimum term."]],
               ["Duo training", ["In duo training, 2 people train together in one session. The price is per session, not per person. If one of you can't make it, the session goes ahead with the other person or we reschedule it together, under the cancellation rules."]])
NL["terms"]["updated"] = "10 december 2026"
EN["terms"]["updated"] = "10 December 2026"

# Bedrijven: alleen de wekelijkse teambuilding-bootcamp (eenmalig evenement komt later)
EN["prices"]["biz"]["packs"] = [{"tag": "Every week", "name": "Team-building bootcamp", "amt": "€175", "per": "per session", "meta": "60 min · up to 12 people · minimum 3 months",
    "plus": ["Work out together as a team, with team challenges", "A different theme every week: Muay Thai, strength or fitness", "At your location or outdoors · all equipment included", "Invoiced per quarter"]}]
NL["prices"]["biz"]["packs"] = [{"tag": "Elke week", "name": "Teambuilding-bootcamp", "amt": "€175", "per": "per les", "meta": "60 min · tot 12 personen · minimaal 3 maanden",
    "plus": ["Samen trainen als team, met teamchallenges", "Elke week een ander thema: Muay Thai, kracht of conditie", "Op jullie locatie of buiten · materiaal inbegrepen", "Facturatie per kwartaal"]}]
EN["biz_page"].update({"badge": "Weekly from €175 per session · excl. VAT", "packs_h": "The weekly team-building bootcamp",
    "lead": "A weekly Muay Thai or functional bootcamp for your team: train together, with team challenges, at your location or outdoors."})
NL["biz_page"].update({"badge": "Wekelijks vanaf €175 per les · excl. btw", "packs_h": "De wekelijkse teambuilding-bootcamp",
    "lead": "Een wekelijkse Muay Thai- of functionele bootcamp voor je team: samen trainen, met teamchallenges, op jullie locatie of buiten."})
EN["prices"]["biz"]["short"] = "A weekly team-building bootcamp for your team."
NL["prices"]["biz"]["short"] = "Een wekelijkse teambuilding-bootcamp voor je team."
EN["prices"]["biz"]["note"] = "Business prices are excl. 21% VAT. Venue hire and travel outside Amsterdam by arrangement."
NL["prices"]["biz"]["note"] = "Prijzen voor bedrijven zijn excl. 21% btw. Locatiehuur en reistijd buiten Amsterdam in overleg."
EN["meta"]["business"]["desc"] = "Weekly team-building bootcamps for companies in Amsterdam: Muay Thai or functional, at your location or outdoors. From €175 per session (excl. VAT)."
NL["meta"]["business"]["desc"] = "Wekelijkse teambuilding-bootcamps voor bedrijven in Amsterdam: Muay Thai of functional, op jullie locatie of buiten. Vanaf €175 per les (excl. btw)."
NL["biz_page"]["contact_lead"] = "Laat weten met hoeveel mensen, hoe vaak en waar jullie willen trainen. Binnen 1 werkdag krijg je een voorstel."
EN["biz_page"]["contact_lead"] = "Tell me how many people, how often and where you'd like to train. You'll receive a proposal within 1 working day."

# Wekelijkse teambuilding-bootcamp: €150 per les
for _L in (EN, NL):
    _L["prices"]["biz"]["packs"][0]["amt"] = "€150"
EN["biz_page"]["badge"] = "Weekly from €150 per session · excl. VAT"
NL["biz_page"]["badge"] = "Wekelijks vanaf €150 per les · excl. btw"
EN["meta"]["business"]["desc"] = EN["meta"]["business"]["desc"].replace("€175", "€150")
NL["meta"]["business"]["desc"] = NL["meta"]["business"]["desc"].replace("€175", "€150")

EN["prices"]["more_label"] = "Payment & terms"
NL["prices"]["more_label"] = "Betaling & voorwaarden"
EN["prices"]["more_label"] = "Incl. 21% VAT · payment & terms"
NL["prices"]["more_label"] = "Incl. 21% btw · betaling & voorwaarden"

EN["nav_group"] = "Personal training"
NL["nav_group"] = "Personal training"

EN["footer"]["menu_h"] = "Menu"
NL["footer"]["menu_h"] = "Menu"

EN["gallery_alts"]["n-portraitgym"] = "Portrait of personal trainer Casper Boekee in the gym"
NL["gallery_alts"]["n-portraitgym"] = "Portret van personal trainer Casper Boekee in de gym"
EN["gallery_alts"]["n-squatlaugh"] = "A client laughing during a barbell squat while Casper Boekee coaches"
NL["gallery_alts"]["n-squatlaugh"] = "Een klant lacht tijdens een barbell squat terwijl Casper Boekee coacht"
