#!/usr/bin/env python3
"""
build-legal-pages.py

Generates the four static legal pages from the content defined in this
script:
  - terms.html      (Slovak)
  - privacy.html    (Slovak)
  - en/terms.html   (English)
  - en/privacy.html (English)

Why a generator instead of hand-written HTML: it keeps the visual design
(fonts, colors, header/footer chrome) in exactly one place (TEMPLATE
below), shared with the rest of the site, so a brand/style tweak here
doesn't have to be repeated across four files by hand.

WARNING - LEGAL CONTENT NOTICE - read this before publishing the site:
The Slovak and English text baked in below (TERMS_SK/EN, PRIVACY_SK/EN)
is generic, neutral boilerplate - a reasonable starting point for an
informational, no-online-checkout jewelry atelier site, written to
already reflect what's actually on this site (Google Analytics, the
Calendly booking link, the language-preference cookie/localStorage, no
online payments). It is NOT a substitute for review by a Slovak lawyer
before this goes live - GDPR and Slovak consumer-protection specifics
(e.g. exact controller details, retention periods, supervisory authority
contact) should be confirmed or adjusted by counsel.

Run again any time the legal text or the shared page chrome changes:
    python3 build-legal-pages.py
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent

SITE_NAME = "Leroy Diamonds"

TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{canonical}">
<link rel="icon" type="image/svg+xml" href="{favicon_prefix}favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="{favicon_prefix}favicon-32.png">
<link rel="shortcut icon" href="{favicon_prefix}favicon.ico">
<meta name="theme-color" content="#0B0B0C">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;500;600&family=Josefin+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
  :root{{
    --black:#0B0B0C; --ivory:#F3EFE8; --champagne:#B79A6B; --champagne-light:#D8C6A1;
    --stone:#8C8C86; --bone:#C9C4B8; --line-dark:rgba(183,154,107,0.25); --line-light:rgba(11,11,12,0.12);
  }}
  *{{box-sizing:border-box; margin:0; padding:0;}}
  html{{min-width:320px;}}
  body{{
    background:var(--ivory); color:var(--black); font-family:'Josefin Sans', sans-serif;
    font-weight:300; -webkit-font-smoothing:antialiased; min-width:320px;
  }}
  a{{color:inherit; text-decoration:none;}}
  .serif{{font-family:'Cormorant Garamond', serif;}}
  .wrap{{max-width:820px; margin:0 auto; padding:0 24px;}}
  header{{background:var(--black); padding:26px 0;}}
  header .bar{{display:flex; align-items:center; justify-content:space-between; gap:10px; max-width:820px; margin:0 auto; padding:0 24px;}}
  @media(max-width:360px){{ header .bar{{padding:0 14px;}} }}
  .logo{{font-family:'Cormorant Garamond', serif; font-size:20px; letter-spacing:0.22em; color:var(--ivory); font-weight:500; white-space:nowrap;}}
  @media(max-width:480px){{ .logo{{font-size:14px; letter-spacing:0.08em;}} }}
  @media(max-width:360px){{ .logo{{font-size:12px; letter-spacing:0.04em;}} }}
  .logo span{{color:var(--champagne);}}
  .lang-switch{{display:flex; align-items:center; gap:8px; font-size:11px; letter-spacing:0.16em; flex-shrink:0;}}
  .lang-switch a{{color:var(--bone); transition:color .3s;}}
  .lang-switch a.active{{color:var(--champagne-light); border-bottom:1px solid var(--champagne-light); padding-bottom:2px;}}
  .lang-switch a:hover{{color:var(--champagne-light);}}
  .lang-switch .sep{{color:var(--line-dark); font-size:10px;}}
  main{{padding:70px 0 90px;}}
  .eyebrow{{font-size:11px; letter-spacing:0.28em; text-transform:uppercase; color:var(--champagne); display:block; margin-bottom:16px;}}
  h1{{font-family:'Cormorant Garamond', serif; font-weight:300; font-size:clamp(30px,5vw,44px); margin-bottom:14px;}}
  .updated{{color:var(--stone); font-size:13px; margin-bottom:48px;}}
  h2{{font-family:'Cormorant Garamond', serif; font-weight:500; font-size:22px; margin:42px 0 14px;}}
  p, li{{color:#3a3a38; font-size:15px; line-height:1.85; margin-bottom:14px;}}
  ul{{padding-left:22px; margin-bottom:14px;}}
  a.inline{{color:var(--champagne); border-bottom:1px solid var(--champagne); text-decoration:none;}}
  a.inline:hover{{color:#9c8055;}}
  .back{{display:inline-block; margin-top:50px; font-size:12px; letter-spacing:0.14em; text-transform:uppercase; color:var(--champagne); border-bottom:1px solid var(--champagne); padding-bottom:2px;}}
  footer{{background:var(--black); padding:34px 0; text-align:center;}}
  footer p{{color:var(--stone); font-size:12px; margin:0;}}
</style>
</head>
<body>
<header>
  <div class="bar">
    <a href="{home_href}" class="logo">LEROY<span> &#9670; </span>DIAMONDS</a>
    <div class="lang-switch">
      <a href="{lang_self_href}" class="active">{lang_self_label}</a>
      <span class="sep">/</span>
      <a href="{lang_other_href}">{lang_other_label}</a>
    </div>
  </div>
</header>
<main>
  <div class="wrap">
{body}
    <a class="back" href="{home_href}">{back_label}</a>
  </div>
</main>
<footer>
  <p>&copy; 2026 {site_name} s. r. o.</p>
</footer>
</body>
</html>
"""


def para(text):
    return f"    <p>{text}</p>\n"


def heading(text):
    return f"    <h2>{text}</h2>\n"


def ul(items):
    lis = "".join(f"      <li>{i}</li>\n" for i in items)
    return f"    <ul>\n{lis}    </ul>\n"


def terms_sk():
    body = ""
    body += '    <span class="eyebrow">Pravne informacie</span>\n'
    body += "    <h1 class=\"serif\">Obchodne podmienky</h1>\n"
    body += '    <p class="updated">Posledna aktualizacia: august 2026</p>\n'

    body += heading("1. Uvodne ustanovenia")
    body += para(
        "Tieto obchodne podmienky upravuju pouzivanie webovej stranky "
        "leroydiamonds.com (dalej len \u201ewebova stranka\u201c), ktoru prevadzkuje "
        "spolocnost Leroy Diamonds s. r. o. (dalej len \u201emy\u201c alebo "
        "\u201espolocnost\u201c). Pouzivanim webovej stranky vyjadrujete suhlas s "
        "tymito podmienkami."
    )

    body += heading("2. Charakter webovej stranky")
    body += para(
        "Webova stranka sluzi na prezentaciu tvorby a ateliera Leroy "
        "Diamonds. Nejde o e-shop \u2014 cez webovu stranku sa neuskutocnuju "
        "ziadne platby ani online nakupy a ziadny obsah na webovej "
        "stranke nepredstavuje zavaznu ponuku na uzavretie kupnej zmluvy."
    )

    body += heading("3. Sperky na mieru a konzultacie")
    body += para(
        "Kazdy sperk je vyrabany individualne, na zaklade osobnej "
        "konzultacie. Kontaktovanim nas prostrednictvom e-mailu, "
        "telefonu alebo rezervacneho formulara (Calendly) nevznika "
        "ziadna zavazna objednavka ani zmluva \u2014 podmienky konkretnej "
        "zakazky (cena, termin, specifikacia) sa dohodnu individualne a "
        "samostatne pri osobnej alebo pisomnej komunikacii."
    )

    body += heading("4. Dusevne vlastnictvo")
    body += para(
        "Obsah webovej stranky \u2014 vratane textov, fotografii sperkov, "
        "grafickeho dizajnu a loga \u2014 je vlastnictvom spolocnosti Leroy "
        "Diamonds s. r. o. alebo je pouzivany na zaklade prislusneho "
        "opravnenia. Bez predchadzajuceho pisomneho suhlasu nie je "
        "dovolene tento obsah kopirovat, sirit ani inak komercne "
        "vyuzivat."
    )

    body += heading("5. Odkazy na externe sluzby")
    body += para(
        "Webova stranka obsahuje odkazy na externe sluzby tretich stran "
        "(napriklad Instagram, TikTok, Facebook a rezervacny system "
        "Calendly). Za obsah, dostupnost a spracovanie udajov tymito "
        "sluzbami nenesieme zodpovednost \u2014 riadia sa vlastnymi "
        "podmienkami a zasadami ochrany osobnych udajov."
    )

    body += heading("6. Obmedzenie zodpovednosti")
    body += para(
        "Snazime sa, aby boli informacie na webovej stranke presne a "
        "aktualne, negarantujeme vsak ich uplnu bezchybnost. Fotografie "
        "sperkov sluzia na ilustraciu stylu a remeselneho spracovania \u2014 "
        "konkretne parametre kamenov a materialov sa vzdy potvrdzuju "
        "individualne pri priprave zakazky."
    )

    body += heading("7. Rozhodne pravo")
    body += para(
        "Tieto podmienky sa spravuju pravnym poriadkom Slovenskej "
        "republiky."
    )

    body += heading("8. Kontakt")
    body += para(
        'V pripade otazok nas mozete kontaktovat na '
        '<a class="inline" href="mailto:info@leroydiamonds.com">info@leroydiamonds.com</a>.'
    )

    return body


def terms_en():
    body = ""
    body += '    <span class="eyebrow">Legal</span>\n'
    body += "    <h1 class=\"serif\">Terms &amp; Conditions</h1>\n"
    body += '    <p class="updated">Last updated: August 2026</p>\n'

    body += heading("1. Introduction")
    body += para(
        "These Terms &amp; Conditions govern the use of the website "
        "leroydiamonds.com (the \"website\"), operated by Leroy Diamonds "
        "s. r. o. (\"we\", \"us\", or \"the company\"). By using this "
        "website, you agree to these terms."
    )

    body += heading("2. Nature of the website")
    body += para(
        "This website presents the work and atelier of Leroy Diamonds. "
        "It is not an online store &mdash; no payments or purchases are made "
        "through the website, and no content on it constitutes a "
        "binding offer to enter into a sales contract."
    )

    body += heading("3. Bespoke jewelry and consultations")
    body += para(
        "Every piece is made individually, following a personal "
        "consultation. Contacting us by email, phone, or the Calendly "
        "booking link does not create a binding order or contract &mdash; the "
        "terms of a specific commission (price, timeline, specification) "
        "are agreed separately and individually through direct "
        "communication."
    )

    body += heading("4. Intellectual property")
    body += para(
        "The content of this website &mdash; including text, jewelry "
        "photography, graphic design, and logo &mdash; is owned by Leroy "
        "Diamonds s. r. o. or used with appropriate authorization. It "
        "may not be copied, distributed, or otherwise used commercially "
        "without prior written consent."
    )

    body += heading("5. Links to third-party services")
    body += para(
        "This website links to third-party services (such as Instagram, "
        "TikTok, Facebook, and the Calendly booking system). We are not "
        "responsible for the content, availability, or data practices "
        "of these services &mdash; they are governed by their own terms and "
        "privacy policies."
    )

    body += heading("6. Limitation of liability")
    body += para(
        "We aim to keep the information on this website accurate and "
        "current but do not guarantee it is error-free. Jewelry "
        "photographs illustrate style and craftsmanship &mdash; the exact "
        "specifications of stones and materials are always confirmed "
        "individually when preparing a commission."
    )

    body += heading("7. Governing law")
    body += para("These terms are governed by the laws of the Slovak Republic.")

    body += heading("8. Contact")
    body += para(
        'If you have any questions, contact us at '
        '<a class="inline" href="mailto:info@leroydiamonds.com">info@leroydiamonds.com</a>.'
    )

    return body


def privacy_sk():
    body = ""
    body += '    <span class="eyebrow">Pravne informacie</span>\n'
    body += "    <h1 class=\"serif\">Ochrana osobnych udajov</h1>\n"
    body += '    <p class="updated">Posledna aktualizacia: august 2026</p>\n'

    body += heading("1. Prevadzkovatel")
    body += para(
        "Prevadzkovatelom webovej stranky leroydiamonds.com je Leroy "
        "Diamonds s. r. o. V pripade otazok tykajucich sa spracovania "
        'osobnych udajov nas kontaktujte na '
        '<a class="inline" href="mailto:info@leroydiamonds.com">info@leroydiamonds.com</a>.'
    )

    body += heading("2. Ake udaje spracuvame")
    body += para(
        "Webova stranka nie je e-shop a neuskutocnuju sa cez nu ziadne "
        "platby, takze nezbierame platobne udaje. Osobne udaje "
        "spracuvame v tychto pripadoch:"
    )
    body += ul([
        "Kedy nas kontaktujete e-mailom alebo telefonicky &mdash; spracuvame "
        "udaje, ktore nam sami poskytnete (napr. meno, e-mail, "
        "telefonne cislo, obsah spravy), za ucelom vybavenia vasej "
        "poziadavky.",
        "Kedy si rezervujete konzultaciu cez Calendly &mdash; tato rezervacia "
        "prebieha na platforme tretej strany (Calendly), ktora "
        "spracuva udaje podla vlastnych zasad ochrany osobnych udajov.",
    ])

    body += heading("3. Google Analytics")
    body += para(
        "Na tejto webovej stranke pouzivame Google Analytics na "
        "pochopenie navstevnosti a zlepsovanie obsahu. Tato sluzba "
        "vyuziva subory cookie a zbiera anonymizovane/agregovane udaje "
        "o pouzivani stranky (napr. navstivene sekcie, typ zariadenia, "
        "priblizna poloha). Viac informacii najdete v zasadach ochrany "
        "osobnych udajov spolocnosti Google."
    )

    body += heading("4. Jazykova predvolba")
    body += para(
        "Webova stranka si vo vasom prehliadaci (technologia "
        "localStorage) ulozi vasu poslednu zvolenu jazykovu verziu "
        "(slovencina/anglictina), aby sa vam nabuduce zobrazila "
        "rovnaka. Tento udaj zostava len vo vasom prehliadaci a "
        "neposiela sa nam."
    )

    body += heading("5. Vase prava")
    body += para(
        "V sulade so vseobecnym nariadenim o ochrane osobnych udajov "
        "(GDPR) mate pravo na pristup k svojim osobnym udajom, ich "
        "opravu, vymazanie, obmedzenie spracovania, ako aj pravo podat "
        "staznost na Urad na ochranu osobnych udajov Slovenskej "
        "republiky."
    )

    body += heading("6. Kontakt")
    body += para(
        'Otazky tykajuce sa tejto stranky alebo spracovania vasich '
        'udajov nam napiste na '
        '<a class="inline" href="mailto:info@leroydiamonds.com">info@leroydiamonds.com</a>.'
    )

    return body


def privacy_en():
    body = ""
    body += '    <span class="eyebrow">Legal</span>\n'
    body += "    <h1 class=\"serif\">Privacy Policy</h1>\n"
    body += '    <p class="updated">Last updated: August 2026</p>\n'

    body += heading("1. Data controller")
    body += para(
        "The website leroydiamonds.com is operated by Leroy Diamonds "
        's. r. o. For any questions about how your personal data is '
        'processed, contact us at '
        '<a class="inline" href="mailto:info@leroydiamonds.com">info@leroydiamonds.com</a>.'
    )

    body += heading("2. What data we process")
    body += para(
        "This website is not an online store and no payments are made "
        "through it, so we do not collect payment information. We "
        "process personal data in the following cases:"
    )
    body += ul([
        "When you contact us by email or phone &mdash; we process the "
        "information you provide us (e.g. name, email, phone number, "
        "message content) to respond to your inquiry.",
        "When you book a consultation via Calendly &mdash; this booking "
        "takes place on a third-party platform (Calendly), which "
        "processes data under its own privacy policy.",
    ])

    body += heading("3. Google Analytics")
    body += para(
        "This website uses Google Analytics to understand traffic and "
        "improve content. This service uses cookies and collects "
        "anonymized/aggregated data about site usage (e.g. sections "
        "visited, device type, approximate location). See Google's own "
        "privacy policy for more detail."
    )

    body += heading("4. Language preference")
    body += para(
        "The website stores your last chosen language (Slovak/English) "
        "in your browser (via localStorage) so it can show you the same "
        "version next time. This value stays in your browser only and "
        "is never sent to us."
    )

    body += heading("5. Your rights")
    body += para(
        "Under the General Data Protection Regulation (GDPR), you have "
        "the right to access, correct, or delete your personal data, "
        "restrict its processing, and to file a complaint with the "
        "Slovak Office for Personal Data Protection (Urad na ochranu "
        "osobnych udajov SR)."
    )

    body += heading("6. Contact")
    body += para(
        'Questions about this page or how your data is handled can be '
        'sent to '
        '<a class="inline" href="mailto:info@leroydiamonds.com">info@leroydiamonds.com</a>.'
    )

    return body


PAGES = [
    dict(
        filename="terms.html", lang="sk", home_href="./",
        lang_other_href="en/terms.html", lang_other_label="EN",
        lang_self_label="SK",
        favicon_prefix="",
        title="Obchodne podmienky - Leroy Diamonds",
        description="Obchodne podmienky pouzivania webovej stranky Leroy Diamonds.",
        canonical="https://leroydiamonds.com/terms.html",
        back_label="&larr; Spat na hlavnu stranku",
        body_fn=terms_sk,
    ),
    dict(
        filename="privacy.html", lang="sk", home_href="./",
        lang_other_href="en/privacy.html", lang_other_label="EN",
        lang_self_label="SK",
        favicon_prefix="",
        title="Ochrana osobnych udajov - Leroy Diamonds",
        description="Zasady ochrany osobnych udajov webovej stranky Leroy Diamonds.",
        canonical="https://leroydiamonds.com/privacy.html",
        back_label="&larr; Spat na hlavnu stranku",
        body_fn=privacy_sk,
    ),
    dict(
        filename="en/terms.html", lang="en", home_href="../",
        lang_other_href="../terms.html", lang_other_label="SK",
        lang_self_label="EN",
        favicon_prefix="../",
        title="Terms & Conditions - Leroy Diamonds",
        description="Terms and conditions for using the Leroy Diamonds website.",
        canonical="https://leroydiamonds.com/en/terms.html",
        back_label="&larr; Back to homepage",
        body_fn=terms_en,
    ),
    dict(
        filename="en/privacy.html", lang="en", home_href="../",
        lang_other_href="../privacy.html", lang_other_label="SK",
        lang_self_label="EN",
        favicon_prefix="../",
        title="Privacy Policy - Leroy Diamonds",
        description="Privacy policy for the Leroy Diamonds website.",
        canonical="https://leroydiamonds.com/en/privacy.html",
        back_label="&larr; Back to homepage",
        body_fn=privacy_en,
    ),
]


def main():
    for page in PAGES:
        out_path = ROOT / page["filename"]
        self_href = "./" + Path(page["filename"]).name
        html = TEMPLATE.format(
            lang=page["lang"],
            home_href=page["home_href"],
            lang_self_href=self_href,
            lang_self_label=page["lang_self_label"],
            lang_other_href=page["lang_other_href"],
            lang_other_label=page["lang_other_label"],
            favicon_prefix=page["favicon_prefix"],
            title=page["title"],
            description=page["description"],
            canonical=page["canonical"],
            body=page["body_fn"](),
            back_label=page["back_label"],
            site_name=SITE_NAME,
        )
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(html, encoding="utf-8")
        print(f"Generated {page['filename']} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
