# -*- coding: utf-8 -*-
"""CR247 UAE - static site generator.
Usage:  python3 build.py   ->  writes the finished site into ./dist
"""
import os, re, shutil, json, datetime
from html import escape as E
import config as C
from data import SERVICES, LOCATIONS, HERO, LOCAL
from services_content import SVC, MORE, DEEP
from ar_pages import AR_MAP
import ar_pages
import intent_pages as IP
import guides as GD

# Tyre and battery pages are reachable from the footer only (not in the menu, cards or strips).
TB_SLUGS = ("tyre-replacement", "flat-tyre-assistance", "battery-replacement", "battery-jump-start")
MAIN = [x for x in SERVICES if x[0] not in TB_SLUGS]
TB = [x for x in SERVICES if x[0] in TB_SLUGS]
HOME_CARDS = [x for x in SERVICES if x[0] not in TB_SLUGS or x[0] in ("tyre-replacement", "battery-replacement")]
# The homepage also shows the tyre replacement and battery replacement cards (the other tyre/battery pages stay footer-only).
HOME_SERVICES = MAIN + [x for x in TB if x[0] in ("tyre-replacement", "battery-replacement")]
# breakdown recovery and roadside assistance are the lead priority: show them first
_PRIO = ("breakdown-recovery", "roadside-assistance")
HOME_SERVICES = [x for x in HOME_SERVICES if x[0] in _PRIO] + [x for x in HOME_SERVICES if x[0] not in _PRIO]
TYRE_SLUGS = ("tyre-replacement", "flat-tyre-assistance")

HERE = os.path.dirname(os.path.abspath(__file__))
DIST_FINAL = os.path.join(HERE, "dist")
DIST = os.path.join(HERE, "dist.tmp")
CSS_VERSION = "20261230-1"
APPJS_VERSION = "20261230-1"
TODAY = datetime.date.today().isoformat()

PH = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1z"/></svg>'
WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>'
MAIL = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20 4H4a2 2 0 00-2 2v12a2 2 0 002 2h16a2 2 0 002-2V6a2 2 0 00-2-2zm0 4.2l-8 5-8-5V6l8 5 8-5v2.2z"/></svg>'
TICK = '<svg viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M8 14.4L3.6 10l1.4-1.4L8 11.6l7-7L16.4 6z"/></svg>'

def ar(t):  # inline Arabic span (same approach as the reference site)
    return '<span class="ar" lang="ar" dir="rtl">(%s)</span>' % t

SHARJAH_PAGES = ("car-recovery-sharjah/", "breakdown-recovery-sharjah/", "roadside-assistance-sharjah/")

def city_phone(rel, html):
    """Sharjah pages use the Sharjah number for calls and WhatsApp. The business schema keeps the main number."""
    sp = getattr(C, "SHARJAH_PHONE_DISPLAY", "")
    if not sp or not rel.replace("ar/", "", 1).startswith(SHARJAH_PAGES):
        return html
    d_main = re.sub(r"\D", "", C.PHONE_DISPLAY); d_new = re.sub(r"\D", "", sp)
    loc = lambda d: "0%s %s %s" % (d[3:5], d[5:8], d[8:]) if d.startswith("971") and len(d) == 12 else d
    html = html.replace("tel:+" + d_main, "tel:+" + d_new)
    html = html.replace(C.PHONE_DISPLAY, sp)
    html = html.replace(loc(d_main), loc(d_new))
    html = html.replace("wa.me/" + d_main, "wa.me/" + d_new).replace('data-wa="%s"' % d_main, 'data-wa="%s"' % d_new)
    return html

def disable_empty_contact_links(html):
    def replace(match):
        attrs, content = match.group(1), match.group(2)
        href = re.search(r'\bhref="([^"]*)"', attrs)
        if not href or href.group(1) not in ("tel:", "mailto:", ""):
            return match.group(0)
        kind = {"tel:": "Phone", "mailto:": "Email", "": "WhatsApp"}[href.group(1)]
        attrs = re.sub(r'\s+(?:href|target|rel)="[^"]*"', "", attrs)
        if kind == "Phone" and "[Phone number]" in content:
            placeholder = ""
        else:
            placeholder = " [%s]" % {"Phone": "Phone number", "Email": "Email address", "WhatsApp": "WhatsApp number"}[kind]
        return '<span%s aria-disabled="true">%s%s</span>' % (attrs, content, placeholder)

    return re.sub(r'<a\b([^>]*)>(.*?)</a>', replace, html)

def local_phone():
    d = re.sub(r"\D", "", C.PHONE_DISPLAY)
    if d.startswith("971") and len(d) == 12:
        d = "0" + d[3:]
        return "%s %s %s" % (d[:3], d[3:6], d[6:])
    return C.PHONE_DISPLAY

def wa_link(msg):
    from urllib.parse import quote
    if not C.WHATSAPP_NUM:
        return ""
    return "https://wa.me/%s?text=%s" % (C.WHATSAPP_NUM, quote(msg))

def phone_action(label, cls=""):
    if C.PHONE_E164:
        return '<a%s href="tel:%s">%s%s</a>' % (
            (' class="%s"' % cls) if cls else "", C.PHONE_E164, PH, label + " " + C.PHONE_DISPLAY)
    return '<span%s aria-disabled="true">%s: %s</span>' % (
        (' class="%s"' % cls) if cls else "", label, E(C.PHONE_DISPLAY))

def whatsapp_action(label, msg, cls=""):
    if C.WHATSAPP_NUM:
        return '<a%s href="%s" target="_blank" rel="noopener">%s%s</a>' % (
            (' class="%s"' % cls) if cls else "", wa_link(msg), WA, label)
    return '<span%s aria-disabled="true">%s: [WhatsApp number]</span>' % (
        (' class="%s"' % cls) if cls else "", label)

def email_action():
    if C.EMAIL:
        return '<a href="mailto:%s">%s%s</a>' % (E(C.EMAIL), MAIL, E(C.EMAIL))
    return '<span aria-disabled="true">[Email address]</span>'

# ---------------------------------------------------------------- assets
def build_css():
    src = open(os.path.join(HERE, "ref_style.css"), encoding="utf-8").read()
    rep = [("#14181f", "#050505"), ("#1d232d", "#111111"), ("#f7931e", "#FCC203"), ("#d97a08", "#8A6500"),
           ("#ffa73d", "#FFD43B"), ("rgba(20,24,31,", "rgba(5,5,5,"), ("#0b0e13", "#050505"),
           ("#e53935", "#E01B1B"), ("#333c49", "#2b2b2b"), ("#2a313c", "#262626")]
    for a, b in rep:
        src = src.replace(a, b)
    # in dark colour scheme the dark-yellow text colour is too dim: use the brand yellow
    src = src.replace("--card:#1a2029}", "--card:#1a1a1a;--orgd:#FCC203}")
    extra = open(os.path.join(HERE, "extra.css"), encoding="utf-8").read()
    return src + "\n" + extra

def fit_title(core):
    for brand in (C.BRAND, "CR247"):
        if len(core) + 3 + len(brand) <= 62:
            return core + " | " + brand
    return core

def fit_desc(parts, limit=158):
    out = ""
    for x in parts:
        if len(out) + len(x) + (1 if out else 0) <= limit:
            out = (out + " " + x).strip()
    return out

_D = 0   # depth of the page being built (used by shared blocks)

# ---------------------------------------------------------------- shared parts
def head(title, desc, path, depth, og_img, schema):
    p = "../" * depth
    url = C.SITE_URL + path
    gtm = ""
    gtm_ns = ""
    if C.GTM_ID:
        gtm = ("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
               "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
               "j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})"
               "(window,document,'script','dataLayer','%s');</script>" % C.GTM_ID)
        gtm_ns = '<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=%s" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>' % C.GTM_ID
    ga = ""
    if C.GA4_ID and not C.GTM_ID:
        ga = ('<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script><script>window.dataLayer=window.dataLayer||[];'
              "function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','%s');</script>" % (C.GA4_ID, C.GA4_ID))
    webpage = {"@context": "https://schema.org", "@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
               "inLanguage": ["en", "ar"], "isPartOf": {"@id": C.SITE_URL + "/#website"}, "about": {"@id": C.SITE_URL + "/#business"},
               "dateModified": TODAY, "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".qa"]}}
    ld = "".join('<script type="application/ld+json">%s</script>' % json.dumps(s, ensure_ascii=False, separators=(",", ":")) for s in list(schema) + [webpage])
    h = ['<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">', gtm, ga,
         "<title>%s</title>" % E(title),
         '<meta name="description" content="%s">' % E(desc),
         '<meta name="robots" content="index,follow,max-image-preview:large">',
         '<link rel="canonical" href="%s">' % url,
         ('<link rel="alternate" hreflang="en-AE" href="%s"><link rel="alternate" hreflang="ar-AE" href="%s%s"><link rel="alternate" hreflang="x-default" href="%s">' % (
             url, C.SITE_URL, AR_MAP[path], url)) if path in AR_MAP else "",
         '<link rel="icon" type="image/png" href="%sfavicon.png">' % p,
         '<link rel="apple-touch-icon" href="%sapple-touch-icon.png">' % p,
         '<meta property="og:type" content="website"><meta property="og:site_name" content="%s">' % C.BRAND,
         '<meta property="og:title" content="%s"><meta property="og:description" content="%s">' % (E(title), E(desc)),
         '<meta property="og:url" content="%s"><meta property="og:locale" content="en_AE"><meta property="og:locale:alternate" content="ar_AE">' % url,
         '<meta property="og:image" content="%s/images/%s">' % (C.SITE_URL, og_img),
         '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s">' % E(title),
         '<meta name="twitter:image" content="%s/images/%s">' % (C.SITE_URL, og_img),
         '<meta name="theme-color" content="#050505">',
         '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
         '<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;800;900&family=Source+Sans+3:wght@400;600;700&family=Noto+Sans+Arabic:wght@600;700&display=swap" rel="stylesheet">',
         '<link rel="stylesheet" href="%sassets/style.css?v=%s">' % (p, CSS_VERSION), ld, "</head>\n<body>", gtm_ns]
    return "\n".join(x for x in h if x)

def header(depth, kind=None, plain=False):
    p = "../" * depth
    home = p if depth else ""
    # Home | About Us | Services | Service Areas | Contact Us  (FAQs lives in the footer)
    # On location pages the last four jump to that page's own sections.
    loc = depth > 0 and kind != "service"
    nav = [("Home", home or "./"), ("About Us", home + "#about"),
           ("Services", "#services" if (loc or depth == 0) else home + "#services"),
           ("Service Areas", "#service-areas" if loc else (home + "#coverage" if depth else "#coverage")),
           ("Contact Us", "#contact")]
    n = "".join('<a href="%s">%s</a>' % (h, t) for t, h in nav)
    return ('<a class="skip" href="#top">Skip to content</a><header><div class="w nav">'
            '<a href="%s" aria-label="%s home"><img src="%simages/logo-small.webp" alt="%s" width="162" height="54"></a>'
            '<nav id="mainnav" aria-label="Main">%s</nav>'
            '%s'
            '<button class="menu" id="menu" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mainnav"><i></i><i></i><i></i></button>'
            '</div></header>') % (home or "./", C.BRAND, p, C.BRAND + (" logo" if plain else " logo, 24/7 car recovery and towing across the UAE"), n,
                                   phone_action("Call", "btn b1 tel") if C.PHONE_E164 else phone_action("Phone", "btn b1 tel"))

def footer(depth, plain=False):
    p = "../" * depth
    # Short link texts and two balanced columns, so the footer stays compact on phones.
    loc = "".join('<li><a href="%s%s/" title="Car recovery %s" aria-label="Car recovery %s">%s</a></li>' % (p, l["slug"], l["en"], l["en"], l["en"]) for l in LOCATIONS)
    loc += '<li><a href="%sliwa-desert-car-recovery/" title="Liwa desert car recovery">Liwa</a></li>' % p
    pick = [("emergency-car-recovery", "Emergency recovery"), ("flatbed-towing", "Flatbed towing"), ("accident-recovery", "Accident recovery"),
            ("luxury-car-transport", "Luxury car transport"), ("commercial-vehicle-towing", "Commercial towing"),
            ("desert-off-road-recovery", "Desert recovery"), ("roadside-assistance", "Roadside assistance")]
    svc = "".join('<li><a href="%sservices/%s/">%s</a></li>' % (p, a, b) for a, b in pick)
    tb = "".join('<li><a href="%sservices/%s/">%s</a></li>' % (p, x[0], x[1]) for x in TB)
    msg = "Hello %s, I need car recovery." % C.BRAND
    credit = "Designed &amp; developed by "
    if C.CREDIT_URL:
        credit += '<a href="%s" target="_blank" rel="noopener nofollow">%s</a>' % (E(C.CREDIT_URL), E(C.CREDIT_NAME))
    else:
        credit += E(C.CREDIT_NAME)
    if C.CREDIT_WHATSAPP:
        credit += ' &middot; <a href="https://wa.me/%s" target="_blank" rel="noopener nofollow">WhatsApp</a>' % C.CREDIT_WHATSAPP
    fcta = '<div class="fcta">%s%s</div>' % (
        phone_action("Call now", "btn b1"), whatsapp_action("WhatsApp", msg, "btn b2"))
    contact_links = '<li>%s</li><li>%s</li><li>%s</li>' % (
        phone_action("Phone"), whatsapp_action("WhatsApp", msg), email_action())
    fab_items = []
    if C.WHATSAPP_NUM:
        fab_items.append(whatsapp_action("WhatsApp", msg, "fb wa"))
    if C.PHONE_E164:
        fab_items.append(phone_action("Call", "fb cl"))
    fab = '<div class="fab">%s</div>' % "".join(fab_items) if fab_items else ""
    return ('<footer><div class="w fg"><div class="f0"><img src="%simages/logo-small.webp" alt="%s logo" width="234" height="78" loading="lazy">'
            '<p>%s</p>%s'
            '<p class="fnote">%s</p><ul class="ftick">%s</ul></div>'
            '<div><h3>Services</h3><ul>%s</ul></div>'
            '<div><h3>Car recovery in</h3><ul>%s</ul></div>'
            '<div><h3>Tyres &amp; battery</h3><ul>%s</ul></div>'
            '<div><h3>Contact</h3><ul class="ci">%s<li><a href="' + "../" * _D + 'ar/" hreflang="ar" lang="ar">الموقع بالعربية</a></li><li><a href="' + "../" * _D + 'guides/">Driver guides</a></li></ul></div></div>'
            '<div class="w copy"><span>&copy; %s %s</span><span class="credit">%s</span></div></footer>'
            '%s'
            '<script src="%sassets/app.js?v=%s" defer></script></body></html>') % (
        p, C.BRAND, ("Car recovery, towing and roadside assistance." if plain else "24/7 car recovery, towing and roadside assistance across the UAE."), fcta,
        ("Send your location pin on WhatsApp for a quote." if plain else "Send your location pin and destination on WhatsApp and we reply with a quote."),
        "".join("<li>%s%s</li>" % (TICK, t) for t in (("4x4 desert recovery", "Flatbed towing", "Motorcycle recovery") if plain else ("Flatbed towing, no wheel drag", "Cars, SUVs, 4x4s and motorcycles", "Call or WhatsApp for a quote"))), svc, loc, tb, contact_links,
        datetime.date.today().year, C.BRAND, credit, fab, p, APPJS_VERSION)

def lead_block(p, loc_slug=None):
    """Prominent links to the breakdown and roadside pages (one emirate, or all of them)."""
    if loc_slug:
        links = IP.links_for(loc_slug)
        if not links:
            return ""
        n = [l["en"] for l in LOCATIONS if l["slug"] == loc_slug][0]
        return ('<section class="leadb"><div class="w"><h2>Broken down in %s?</h2><ul class="chips">%s</ul></div></section>') % (
            n, "".join('<li class="lnk"><a href="%s%s/">%s</a></li>' % (p, h, t) for t, h in links))
    bd = "".join('<li><a href="%s%s/">%s</a></li>' % (p, h, n) for n, h in IP.all_links("breakdown-recovery"))
    ra = "".join('<li><a href="%s%s/">%s</a></li>' % (p, h, n) for n, h in IP.all_links("roadside-assistance"))
    return ('<section class="leadb"><div class="w"><h2>Broken down or stuck at the roadside?</h2>'
            '<p><strong><a href="%sservices/breakdown-recovery/">Breakdown recovery</a> in</strong></p><ul class="chips">%s</ul>'
            '<p><strong><a href="%sservices/roadside-assistance/">Roadside assistance</a> in</strong></p><ul class="chips">%s</ul></div></section>') % (p, bd, p, ra)

def cta(msg):
    return '<div class="cta">%s%s</div>' % (
        phone_action("Call", "btn b1") if C.PHONE_E164 else phone_action("Phone", "btn b1"),
        whatsapp_action("WhatsApp", msg, "btn b2"))

def hero_meta():
    return '<p class="hero-meta"><span>ETA 15–30 min (traffic dependent)</span><span>Trusted Local Drivers</span></p>'

def form(loc_en="", sel="", tyre=False, options=None):
    if not C.WHATSAPP_NUM:
        return '<div class="form-placeholder"><h3>Request a quote</h3><p>WhatsApp: [WhatsApp number]</p></div>'
    pool = SERVICES if (tyre or sel in [x[1] for x in TB]) else MAIN
    opts = "".join("<option%s>%s</option>" % (" selected" if x[1] == sel else "", E(x[1])) for x in pool)
    if options:
        opts = "".join("<option>%s</option>" % E(o) for o in options)
    if tyre:
        brands = ["Toyota", "Nissan", "Honda", "Hyundai", "Kia", "Mitsubishi", "Mazda", "Suzuki", "Ford", "Chevrolet", "GMC", "Jeep", "Land Rover",
                  "Mercedes-Benz", "BMW", "Audi", "Volkswagen", "Lexus", "Infiniti", "Porsche", "MG", "Geely", "Chery", "Haval", "Other"]
        o = lambda vals, fmt="%s": "".join("<option value=\"%s\">%s</option>" % (v, fmt % v) for v in vals)
        widths = list(range(155, 355, 10)); profiles = list(range(25, 85, 5)); rims = list(range(13, 25))
        return ('<form id="f" class="tform" data-wa="%s" data-brand="%s" data-loc="" data-tyre="1" data-svc="%s" novalidate>'
                '<h3>Quick tyre enquiry</h3>'
                '<div class="tg"><label>Vehicle / car brand<select name="b"><option value="">Select your vehicle</option>%s</select></label>'
                '<fieldset><legend>Tyre size (width / profile / rim)</legend><div class="t3">'
                '<select name="w" aria-label="Width"><option value="">Width</option><option value="Not sure">Not sure</option>%s</select>'
                '<select name="r" aria-label="Profile"><option value="">Profile</option>%s</select>'
                '<select name="d" aria-label="Rim"><option value="">Rim</option>%s</select></div></fieldset>'
                '<label>Customer name<input name="n" required maxlength="80" autocomplete="name" placeholder="Your name"></label>'
                '<label>Your area in the UAE<input name="p" required maxlength="160" placeholder="e.g. Al Quoz, Sharjah, Al Ain"></label>'
                '<label>Number of tyres<select name="q"><option value="">Select quantity</option><option>1 tyre</option><option>2 tyres</option><option>3 tyres</option><option>4 tyres</option><option>Not sure</option></select></label></div>'
                '<p class="fn">Tyre size example: 255/50 R19. Check the numbers printed on the tyre sidewall.</p>'
                '<p class="err" id="ferr" role="alert" hidden></p>'
                '<button class="btn b2" type="submit">%sGet my tyre quote on WhatsApp</button>'
                '<p class="fn">You review and send the enquiry in WhatsApp. We confirm availability and price with you.</p></form>') % (
            C.WHATSAPP_NUM, C.BRAND, E(sel or "Tyre replacement"), o(brands), o(widths), o(profiles), o(rims, "R%s"), WA)
    pick = ' placeholder="%s"' % ("e.g. a place in " + loc_en if loc_en else "Area or address")
    return ('<form id="f" data-wa="%s" data-brand="%s" data-loc="%s" novalidate><h3>Request a quote on WhatsApp</h3>'
            '<label>Your name (optional)<input name="n" maxlength="80" autocomplete="name"></label>'
            '<label>Service needed<select name="s"><option value="">Choose a service</option>%s</select></label>'
            '<label>Pick-up location<input name="p" required maxlength="160"%s></label>'
            '<label>Drop-off location<input name="d" maxlength="160" placeholder="Garage, home or area (optional)"></label>'
            '<label>Vehicle make and model<input name="v" maxlength="80" placeholder="e.g. Toyota Land Cruiser"></label>'
            '<label>Additional information<textarea name="m" maxlength="400" placeholder="Anything we should know"></textarea></label>'
            '<p class="err" id="ferr" role="alert" hidden></p>'
            '<button class="btn b2" type="submit">%sSend on WhatsApp</button>'
            '<p class="fn">This opens WhatsApp with your details filled in, ready to send.</p></form>') % (
        C.WHATSAPP_NUM, C.BRAND, E(loc_en), opts, pick, WA)

def contact_side(places=True):
    p = "../" * _D
    h = ('<div class="cside"><h3>What to send us</h3><ul class="tick"><li>Your location pin on WhatsApp</li><li>Vehicle make and model</li>'
         '<li>Where it needs to go</li><li>A photo of the problem, if it helps</li></ul>')
    if places:
        links = "".join('<a href="%s%s/">%s</a>' % (p, l["slug"], l["en"]) for l in LOCATIONS) + '<a href="%sliwa-desert-car-recovery/">Liwa</a>' % p
        h += '<h3>Car recovery in</h3><p class="chipline">%s</p>' % links
    return h + "</div>"

def contact(msg, loc_en="", sel="", heading="", tyre=False, note="Phone and WhatsApp, open 24/7", options=None, places=True):
    return ('<section class="contact" id="contact"><div class="w"><div><h2>%s</h2>'
            '<p>Use the contact details below to request a quote.</p>'
            '<p>%s</p><p>%s</p><p>%s</p>%s%s</div>%s</div></section>') % (
        heading or (("Need a tow in %s right now?" % loc_en) if loc_en else "Need a tow right now?"),
        phone_action("Phone"), note, email_action(), cta(msg), contact_side(places), form(loc_en, sel, tyre, options))

def faq_html(items):
    return "".join("<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in items)

def org_schema(hours=True):
    d = {"@context": "https://schema.org", "@type": "AutoTowing", "@id": C.SITE_URL + "/#business",
         "name": C.BRAND, "alternateName": [C.BRAND_AR], "url": C.SITE_URL + "/",
         "image": C.SITE_URL + "/images/logo-car-recovery-247-uae.webp", "logo": C.SITE_URL + "/images/logo-car-recovery-247-uae.webp",
         "description": "24/7 car recovery, towing and roadside assistance across the UAE.",
         "areaServed": [{"@type": "AdministrativeArea", "name": n} for n in
                        ["Dubai", "Abu Dhabi", "Sharjah", "Ajman", "Ras Al Khaimah", "Fujairah", "Umm Al Quwain", "Al Ain", "Liwa Oasis"]],
         }
    if C.EMAIL:
        d["email"] = C.EMAIL
    d["knowsAbout"] = ["Car recovery", "Vehicle towing", "Flatbed towing", "Roadside assistance", "Desert and off-road recovery", "Motorcycle recovery", "Accident recovery"]
    d["availableLanguage"] = ["English", "Arabic"]
    d["slogan"] = "24/7 car recovery, towing and roadside assistance across the UAE"
    d["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": "Car recovery and roadside services", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": x[1], "url": "%s/services/%s/" % (C.SITE_URL, x[0])}} for x in SERVICES]}
    if hours:
        d["openingHours"] = "Mo-Su 00:00-23:59"
        d["openingHoursSpecification"] = [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                                           "opens": "00:00", "closes": "23:59"}]
    if C.CONTACT_CONFIRMED:
        d["telephone"] = C.PHONE_E164
        d["contactPoint"] = [{"@type": "ContactPoint", "telephone": C.PHONE_E164, "email": C.EMAIL, "contactType": "customer service",
                              "areaServed": "AE", "availableLanguage": ["English", "Arabic"]}]
    return d

def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": C.SITE_URL + u} for i, (n, u) in enumerate(items)]}

def faq_schema(items):
    import html as _h
    strip = lambda s: _h.unescape(re.sub(r"<[^>]+>", "", s))
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in items]}

def marquee(items, cls, d, rev=""):
    items = list(items) * (-(-14 // len(items)))   # repeat short lists (>= 14 entries)
    return '<div class="mq %s"><div class="track%s" style="--d:%ss"><ul>%s</ul></div></div>' % (cls, rev, d, "".join("<li>%s</li>" % E(i) for i in items))

# ---------------------------------------------------------------- homepage
def home():
    global _D
    _D = 0
    depth = 0
    msg = "Hello %s, I need car recovery in the UAE." % C.BRAND
    slides = "".join('<img class="hs%s" src="images/%s.webp" alt="%s" width="1280" height="720"%s decoding="async">' % (
        " on" if i == 0 else "", h[0], E(h[4]), ' fetchpriority="high"' if i == 0 else ' loading="lazy"') for i, h in enumerate(HERO))
    # one fixed headline: rotating text slows down a driver who needs help now (the photos still rotate)
    htxt = '<div class="ht on"><h1 class="hh">%s %s</h1><p class="hp">%s</p></div>' % (E(HERO[0][1]), ar(HERO[0][2]), E(HERO[0][3]))
    dots = "".join('<button class="dot%s" type="button" aria-label="Show slide %d"></button>' % (" on" if i == 0 else "", i + 1) for i in range(len(HERO)))
    ticks = "".join("<li>%s%s</li>" % (TICK, t) for t in
                    ["Car recovery across all emirates", "Open 24 hours, 7 days", "Flatbed trucks, no wheel drag", "Call or WhatsApp for a quote"])
    hero = ('<div class="hero"><div class="hbg"><div class="hblur"></div>%s<div class="ov"></div><div class="dots">%s</div></div>'
            '<div class="w hbody"><div class="htxt">%s</div>%s%s<ul class="ticks">%s</ul></div><div class="hz" aria-hidden="true"></div></div>') % (
        slides, dots, htxt, cta(msg), hero_meta(), ticks)
    mq = '<div class="mqs" aria-label="Services and service areas">%s%s</div>' % (
        marquee([s[1] for s in HOME_SERVICES], "mq1", 80),
        marquee(["UAE - United Arab Emirates"] + [n for n in ["Dubai", "Sharjah", "Ajman", "Abu Dhabi", "Al Ain"]] +
                [l["en"] for l in LOCATIONS if l["en"] not in ("Dubai", "Sharjah", "Ajman", "Abu Dhabi", "Al Ain")], "mq2", 60, " rev"))
    about = ('<section class="soft" id="about"><div class="w about"><div><h2>About %s</h2><p class="qa"><strong>Quick answer:</strong> %s is a car recovery, towing and roadside assistance service for the UAE. Contact us using the details below with your location and destination for a quote.</p>'
             '<p>%s is a vehicle recovery and roadside assistance service for the United Arab Emirates. When a car breaks down, has an accident or will not start, call or WhatsApp us with your location and destination and we arrange a flatbed.</p>'
             '<p>We work across Dubai, Abu Dhabi, Sharjah, Ajman, Ras Al Khaimah, Fujairah, Umm Al Quwain and Al Ain. Availability is confirmed for your exact location when you contact us.</p>'
             '<p class="arp" lang="ar" dir="rtl">خدمة ريكفري وسحب سيارات في جميع إمارات الدولة على مدار الساعة.</p></div>'
             '<ul class="facts"><li><strong>Across the UAE</strong><span>Seven emirates, Al Ain and Liwa, each with its own page.</span></li>'
             '<li><strong>Open 24 hours, 7 days</strong><span>Day, night, weekends and public holidays.</span></li>'
             '<li><strong>Call or WhatsApp</strong><span>Share your pin, vehicle and destination for a quote.</span></li></ul></div></section>') % (C.BRAND, C.BRAND, C.BRAND)
    cards = "".join(
        '<article class="sc"><img src="images/%s.webp" alt="%s" title="%s | %s" width="1280" height="720" loading="lazy" decoding="async">'
        '<div><h3>%s %s</h3><p>%s</p><a class="more" href="services/%s/">Learn more &rarr;</a></div></article>' % (s[4], E(s[5]), E(s[1]), C.BRAND, E(s[1]), ar(s[2]), E(s[3]), s[0]) for s in HOME_SERVICES)
    span = {1: " s2", 0: " s3"}.get(len(HOME_CARDS) % 3, "")   # fill the last row of the 3-column grid
    ctac = ('<article class="sc ctac%s"><div><h3>Not sure which service you need?</h3><p>Describe what happened and we will tell you the right truck and the next step.</p>%s</div></article>') % (span, cta(msg))
    services = ('<section id="services"><div class="w"><div class="head"><h2>Towing and roadside services across the UAE</h2>'
                '<p>From emergency recovery to specialist transport, tell us what happened and we send the right equipment.</p></div>'
                '<div class="grid g3 home-svc">%s%s</div></div></section>') % (cards, ctac)
    lcards = "".join(
        '<a class="sc loc" href="%s/"><img src="images/%s.webp" alt="%s" width="1280" height="720" loading="lazy" decoding="async">'
        '<div><h3>Car recovery %s %s</h3><p>%s</p><span class="more">View %s service areas &rarr;</span></div></a>' % (
            l["slug"], l["img"], E(l["alt"]), l["en"], ar(l["ar"]), E(l["tag"]), l["en"]) for l in LOCATIONS)
    lcards += ('<a class="sc loc" href="liwa-desert-car-recovery/"><img src="images/liwa-4x4-winch-recovery.webp" alt="Recovery technician securing a tow rope to a white 4x4 stuck in desert sand at sunset" width="1280" height="720" loading="lazy" decoding="async">'
               '<div><h3>Liwa desert car recovery %s</h3><p>4x4 desert recovery, towing, roadside assistance and motorcycle recovery in Liwa.</p><span class="more">View Liwa recovery &rarr;</span></div></a>') % ar("ريكفري ليوا")
    coverage = ('<section class="soft" id="coverage"><div class="w"><div class="head"><h2>Car recovery in all seven emirates, Al Ain and Liwa</h2>'
                '<p>Choose your emirate to see the areas we list and the local details. Need a vehicle moved between emirates? Tell us the pick-up point and destination.</p>'
                '<p class="arp k" lang="ar" dir="rtl"><a href="ar/">ريكفري الإمارات</a> | <a href="ar/car-recovery-dubai/">ريكفري دبي</a> | <a href="ar/car-recovery-abu-dhabi/">ريكفري أبوظبي</a> | <a href="ar/car-recovery-sharjah/">ريكفري الشارقة</a> | <a href="ar/car-recovery-ajman/">ريكفري عجمان</a> | <a href="ar/car-recovery-al-ain/">ريكفري العين</a></p></div>'
                '<div class="grid g3">%s</div></div></section>') % lcards
    steps = ('<section id="process"><div class="w"><div class="head"><h2>How recovery works</h2><p>Three steps from your first call to a safe drop-off.</p></div>'
             '<div class="grid g3 steps"><div class="step"><h3>Call or WhatsApp</h3><p>Share your location pin, vehicle type and where it needs to go.</p></div>'
             '<div class="step"><h3>We dispatch a flatbed</h3><p>We confirm the details and arrange the right truck for your vehicle.</p></div>'
             '<div class="step"><h3>Secure loading and drop-off</h3><p>Your vehicle is strapped on the flatbed and delivered to the address you choose.</p></div></div></div></section>')
    why = ('<section class="why"><div class="w"><div class="head"><h2>Why drivers call %s</h2><p>Simple service, clear communication and careful handling.</p></div>'
           '<div class="grid g4"><div class="it"><h3>Available around the clock</h3><p>Breakdowns do not follow office hours, so neither do we.</p></div>'
           '<div class="it"><h3>Flatbed recovery</h3><p>All four wheels stay off the road, protecting gearbox and tyres.</p></div>'
           '<div class="it"><h3>UAE-wide reach</h3><p>One number for every emirate. Tell us your pick-up and drop-off.</p></div>'
           '<div class="it"><h3>Straightforward booking</h3><p>One phone number, one WhatsApp chat and a quote for your job.</p></div></div></div></section>') % C.BRAND
    faqs = [("Do you offer car recovery, <span lang=\"ar\" dir=\"rtl\">سحب السيارات</span> and <span lang=\"ar\" dir=\"rtl\">ريكفري</span> across the UAE?",
             "Yes. Whether you search for car recovery, <span lang=\"ar\" dir=\"rtl\">ريكفري دبي</span>, <span lang=\"ar\" dir=\"rtl\">سحب سيارات أبوظبي</span> or <span lang=\"ar\" dir=\"rtl\">سطحة الشارقة</span>, call or WhatsApp us and we arrange a flatbed."),
            ("What should I do if my car breaks down in the UAE?", "Switch on your hazard lights, move to the hard shoulder if you can, get everyone out on the side away from traffic and place a warning triangle behind the car. If anyone is hurt call 999. For a tow or roadside help, call or WhatsApp us with your location pin. <a href=\"guides/car-breakdown-uae-what-to-do/\">Full step-by-step guide</a>."),
            ("Do you offer car recovery and towing in Abu Dhabi?", "Yes. We cover Abu Dhabi city, Mussafah, Khalifa City, Mohammed Bin Zayed City, Al Reem, Yas and the roads to Al Ain and Liwa, 24 hours a day. Call or WhatsApp your location pin for a quote. <a href=\"car-recovery-abu-dhabi/\">Car recovery in Abu Dhabi</a>."),
            ("Do you offer towing 24 hours a day?", "Yes. We take calls and WhatsApp messages day and night, every day of the week."),
            ("Which emirates do you cover?", "Dubai, Abu Dhabi, Sharjah, Ajman, Ras Al Khaimah, Fujairah, Umm Al Quwain and Al Ain. We confirm availability for your exact location when you contact us."),
            ("What vehicles can you tow?", "Cars, SUVs and 4x4s, luxury and sports cars, vans, commercial vehicles and motorcycles. Tell us the make and model so we send the right truck."),
            ("How much does car recovery cost?", "The price depends on the distance from pick-up to drop-off, the vehicle type and size, where the car is (road, car park, sand or off-road) and whether it needs winching. Send your location pin, destination and vehicle on WhatsApp and we reply with an exact quote before anything is booked."),
            ("Can you help if my keys are locked inside the car?", "Yes. Our lockout service helps you regain access. Call us with your location and car model.")]
    faq = '<section class="soft" id="faq"><div class="w faq"><div class="head"><h2>Questions drivers ask</h2></div>%s</div></section>' % faq_html(faqs)
    title = "Car Recovery & Towing Service UAE 24/7 | %s" % local_phone()
    desc = "24/7 car recovery and towing across the UAE (ريكفري الإمارات، سحب سيارات): flatbed, accident, breakdown, luxury and 4x4. Call or WhatsApp %s." % C.PHONE_DISPLAY
    website = {"@context": "https://schema.org", "@type": "WebSite", "@id": C.SITE_URL + "/#website", "url": C.SITE_URL + "/", "name": C.BRAND, "inLanguage": ["en", "ar"],
               "publisher": {"@id": C.SITE_URL + "/#business"}}
    body = head(title, desc, "/", depth, "og.jpg", [org_schema(), website, faq_schema(faqs)]) + header(depth) + \
        '<main id="top">' + hero + mq + lead_block("") + about + services + coverage + steps + why + faq + contact(msg) + "</main>" + footer(depth)
    return "index.html", body

# ---------------------------------------------------------------- location pages
def location(l):
    global _D
    _D = 1
    depth = 1
    path = "/%s/" % l["slug"]
    msg = "Hello %s, I need car recovery in %s." % (C.BRAND, l["en"])
    others = [x for x in LOCATIONS if x is not l]
    hero = ('<div class="hero lhero"><div class="hbg"><img class="hs on" src="../images/%s.webp" alt="%s" width="1280" height="720" fetchpriority="high" decoding="async"><div class="ov"></div></div>'
            '<div class="w hbody"><nav class="crumb" aria-label="Breadcrumb"><a href="../">Home</a> / <span>Car recovery %s</span></nav>'
            '<div class="htxt"><div class="ht on"><h1 class="hh">24/7 car recovery and towing service in %s %s</h1><p class="hp">%s</p></div></div>%s%s'
            '<ul class="ticks"><li>%sCar recovery in %s</li><li>%sOpen 24 hours, 7 days</li><li>%sFlatbed trucks, no wheel drag</li><li>%sCall or WhatsApp for a quote</li></ul></div>'
            '<div class="hz" aria-hidden="true"></div></div>') % (
        l["img"], E(l["alt"]), l["en"], l["en"], ar(l["ar"]), E(l["tag"]), cta(msg), hero_meta(), TICK, l["en"], TICK, TICK, TICK)
    strips = '<div class="mqs" aria-label="Services and service areas in %s">%s%s</div>' % (
        l["en"], marquee([sv[1] for sv in MAIN], "mq1", 80),
        marquee([a[0] for a in l["areas"]] + [k for k in l.get("link_areas", {})], "mq2", 60, " rev"))
    intro = ('<section class="soft"><div class="w about"><div><h2>Car recovery and towing in %s</h2><p class="qa"><strong>Quick answer:</strong> ' + C.BRAND + ' provides flatbed car recovery, towing and roadside assistance in %s. Call or WhatsApp ' + C.PHONE_DISPLAY + ' with your location and destination and we reply with a quote.</p>%s'
             '<p>Need a tow truck or a car recovery service near you in %s? Send your location pin on WhatsApp, or call, and we tell you the price before anything is booked.</p>'
             '<p class="arp k" lang="ar" dir="rtl">%s · <a href="../ar/%s/">الصفحة بالعربية</a></p></div>'
             '<ul class="facts">%s</ul></div></section>') % (
        l["en"], l["en"], "".join("<p>%s</p>" % E(p) for p in l["intro"]), l["en"], l["kw"], l["slug"],
        "".join("<li><strong>%s</strong><span>%s</span></li>" % (E(a), E(b)) for a, b in l["sits"]))
    # service cards for this page: same cards as the homepage, location name added to every service
    cards = "".join(
        '<article class="sc"><img src="../images/%s.webp" alt="%s" title="%s in %s | %s" width="1280" height="720" loading="lazy" decoding="async">'
        '<div><h3>%s in %s %s</h3><p>%s</p><a class="more" href="../services/%s/">Learn more &rarr;</a></div></article>' % (
            sv[4], E(sv[5]), E(sv[1]), l["en"], C.BRAND, E(sv[1]), l["en"], ar(sv[2] + " في " + l["ar"]), E(sv[3]), sv[0]) for sv in MAIN)
    ctac = ('<article class="sc ctac"><div><h3>Not sure which service you need in %s?</h3><p>Describe what happened and we will tell you the right truck and the next step.</p>%s</div></article>') % (l["en"], cta(msg))
    svc = ('<section id="services"><div class="w"><div class="head"><h2>Towing and roadside services in %s</h2>'
           '<p>From emergency recovery to specialist transport, tell us what happened in %s and we send the right equipment.</p></div>'
           '<div class="grid g3">%s%s</div></div></section>') % (l["en"], l["en"], cards, ctac)
    ac = []
    link_areas = l.get("link_areas", {})
    for en, a in l["areas"]:
        ac.append('<li>%s <span class="ar" lang="ar" dir="rtl">%s</span></li>' % (E(en), a))
    for en, (a, slug) in link_areas.items():
        ac.append('<li class="lnk"><a href="../%s/">%s <span class="ar" lang="ar" dir="rtl">%s</span></a></li>' % (slug, E(en), a))
    arabic_list = "، ".join([a for _, a in l["areas"]] + [v[0] for v in link_areas.values()])
    areas = ('<section class="soft" id="service-areas"><div class="w cov1"><div class="head"><h2>%s service areas</h2>'
             '<p>These are the main areas we list in %s. Your area is not shown? Send your pin on WhatsApp and we confirm whether we can reach you.</p></div>'
             '<ul class="chips">%s</ul><p class="arp" lang="ar" dir="rtl">مناطق الخدمة في %s: %s.</p></div></section>') % (
        l["en"], l["en"], "".join(ac), l["ar"], arabic_list)
    lc = LOCAL[l["slug"]]
    notes = ('<section><div class="w"><div class="head"><h2>Local notes for drivers in %s</h2><p>A few details that help us find you quickly.</p></div><ul class="tick two">%s</ul></div></section>') % (
        l["en"], "".join("<li>%s</li>" % E(t) for t in lc["tips"]))
    faqs = list(l["faqs"]) + [lc["faq"]] + [("Do you offer car recovery in %s 24 hours a day?" % l["en"], "Yes. Call or WhatsApp any time, day or night, and tell us where the car is and where it needs to go.")]
    faq = '<section id="faq"><div class="w faq"><div class="head"><h2>Questions about car recovery in %s</h2></div>%s</div></section>' % (l["en"], faq_html([(E(q), E(a)) for q, a in faqs]))
    near = ('<section class="soft"><div class="w cov1"><div class="head"><h2>Other places we serve</h2></div><ul class="chips">%s'
            '<li><a href="../liwa-desert-car-recovery/">Car recovery Liwa</a></li><li><a href="../">All UAE car recovery</a></li></ul></div></section>') % "".join(
        '<li><a href="../%s/">Car recovery %s</a></li>' % (o["slug"], o["en"]) for o in others)
    # Search Console: people search "<city> car towing" and "rak recovery", so titles carry "Towing" and the RAK short name
    _n = "Ras Al Khaimah (RAK)" if l["slug"] == "car-recovery-ras-al-khaimah" else l["en"]
    title = "Car Recovery & Towing %s 24/7 | %s | ريكفري %s" % (_n, local_phone(), l["ar"])
    if l["slug"] == "car-recovery-abu-dhabi":  # owner-run area: match "car recovery service in abu dhabi"
        title = "Car Recovery & Towing Service Abu Dhabi 24/7 | %s" % local_phone()
    if len(title) > 72:
        title = "Car Recovery & Towing %s 24/7 | %s" % (_n, local_phone())
    if len(title) > 72:
        title = "Car Recovery %s 24/7 | %s" % (_n, local_phone())
    desc = fit_desc(["Car recovery and towing in %s (%s)." % (l["en"], l["kw"].split(" | ")[0]), "Flatbed, breakdown, accident and roadside help.", "Call or WhatsApp %s." % C.PHONE_DISPLAY])
    schema = [org_schema(), crumbs([("Home", "/"), ("Car recovery " + l["en"], path)]), faq_schema([(E(q), E(a)) for q, a in faqs])]
    body = head(title, desc, path, depth, l["img"] + ".webp" if False else "og.jpg", schema) + header(depth) + \
        '<main id="top">' + hero + strips + lead_block("../", l["slug"]) + intro + notes + svc + areas + faq + near + contact(msg, l["en"]) + "</main>" + footer(depth)
    return l["slug"] + "/index.html", body


# ---------------------------------------------------------------- brands
TYRE_BRANDS = [("Toyo", "Performance tyres"), ("Falken", "Performance tyres"), ("Kumho", "Premium tyres"), ("Nexen", "Comfort and SUV")]
BATTERY_BRANDS = [("ACDelco", "Replacement batteries"), ("Exide", "Automotive batteries"), ("Eastman", "Car batteries"), ("Total Power", "Automotive batteries")]

def brand_strip(title, intro, brands, speed=45):
    items = list(brands) * (-(-10 // len(brands)))
    li = "".join('<li><span class="bi">%s</span><span class="bt"><strong>%s</strong><small>%s</small></span></li>' % (
        E(n[:2].upper()), E(n), E(t)) for n, t in items)
    return ('<section class="soft brands"><div class="w"><div class="head"><h2>%s</h2><p>%s</p></div></div>'
            '<div class="mq bq" aria-label="%s"><div class="track" style="--d:%ss"><ul>%s</ul></div></div></section>') % (E(title), E(intro), E(title), speed, li)

TB_TICKS = {
    "tyre-replacement": ("Fitted at the garage or at your location", "Recovery to the garage if needed", "Send your details on WhatsApp"),
    "flat-tyre-assistance": ("Roadside help or garage repair", "Recovery to the garage if needed", "Send your details on WhatsApp"),
    "battery-replacement": ("Replaced at the garage or on site", "Recovery to the garage if needed", "Send your details on WhatsApp"),
    "battery-jump-start": ("Jump start on the spot", "Replacement at the garage or on site", "Send your details on WhatsApp"),
}
TWOWAY = {
    "tyre-replacement": (("tyre-shop-consultation", "At the garage", "The car is lifted, the tyres are fitted and everything is checked in a proper workshop. Best for a full set or when you want a full inspection."),
                         ("roadside-assistance-warning-triangle", "At your location", "For one or two damaged tyres we can come to you, where the spot is safe and level. Tell us where you are and we confirm.")),
    "flat-tyre-assistance": (("roadside-assistance-warning-triangle", "At the roadside", "Where the spot is safe, we fit your spare or help arrange a replacement. If it is not safe, we recover the car to the garage."),
                             ("tyre-fitting-workshop", "At the garage", "The tyre is inspected with the car on a lift, repaired when it can be and replaced when it cannot.")),
    "battery-replacement": (("suv-towing-to-mechanic-garage", "At the garage", "The battery is tested and the new one fitted in a proper workshop. If the car will not start, we tow it there."),
                            ("roadside-assistance-highway-breakdown", "At your location", "Where it is practical, we replace the battery where the car is parked. Tell us your location and car model.")),
    "battery-jump-start": (("roadside-assistance-highway-breakdown", "On the spot", "A jump start is done where the car is, if the spot is safe and the battery responds."),
                           ("suv-towing-to-mechanic-garage", "At the garage", "If the battery will not hold charge, we replace it at the garage or recover the car there.")),
}

# ---------------------------------------------------------------- service pages
def service(sv):
    global _D
    _D = 2
    depth = 2
    slug, en, ar_name, desc, img, alt = sv[:6]
    c = SVC[slug]
    garage = slug in TB_SLUGS
    ticks = (TB_TICKS[slug] if garage else ("Across all emirates", "Open 24 hours, 7 days", "Tell us your pick-up and drop-off"))
    path = "/services/%s/" % slug
    msg = "Hello %s, I need: %s." % (C.BRAND, en)
    hero = ('<div class="hero lhero"><div class="hbg"><img class="hs on" src="../../images/%s.webp" alt="%s" width="1280" height="720" fetchpriority="high" decoding="async"><div class="ov"></div></div>'
            '<div class="w hbody"><nav class="crumb" aria-label="Breadcrumb"><a href="../../">Home</a> / <a href="../../#services">Services</a> / <span>%s</span></nav>'
            '<div class="htxt"><div class="ht on"><h1 class="hh">%s in the UAE %s</h1><p class="hp">%s</p></div></div>%s%s'
            '<ul class="ticks"><li>%s%s</li><li>%s%s</li><li>%sCall or WhatsApp for a quote</li><li>%s%s</li></ul></div>'
            '<div class="hz" aria-hidden="true"></div></div>') % (img, E(alt), E(en), E(en), ar(ar_name), E(desc), cta(msg), hero_meta(), TICK, ticks[0], TICK, ticks[1], TICK, TICK, ticks[2])
    mo = MORE[slug]
    alts = {x[4]: x[5] for x in SERVICES}
    alts.update({"liwa-desert-strap-recovery": "Technician attaching a recovery strap to a white SUV in soft desert sand with recovery plates on the ground",
                 "tyre-change-service": "Technician in hi-vis vest changing a car tyre at the roadside",
                 "liwa-4x4-winch-recovery": "Recovery technician securing a tow rope to a white 4x4 stuck in soft desert sand at sunset",
                 "commercial-van-flatbed-closeup": "White commercial box truck secured on a flatbed recovery truck, close-up",
                 "motorcycle-strapped-closeup": "Black motorcycle secured with yellow straps on a flatbed recovery truck, close-up",
                 "car-lockout-closeup": "Technician in hi-vis vest opening the door of a locked white SUV with a toolkit while the owner waits",
                 "roadside-assistance-warning-triangle": "Technician in hi-vis vest placing a red warning triangle behind a stopped car on a city road"})
    intro = ('<section class="soft"><div class="w split"><div><h2>%s across the UAE</h2><p class="qa"><strong>Quick answer:</strong> %s</p><p>%s</p>'
             '<h3>What to tell us</h3><ul class="tick">%s</ul><p class="arp k" lang="ar" dir="rtl">%s</p></div>'
             '<img src="../../images/%s.webp" alt="%s" width="1280" height="720" loading="lazy" decoding="async"></div></section>') % (
        E(en), E(c["lead"]), E(mo["detail"]), "".join("<li>%s</li>" % E(t) for t in mo["tell"]), c["kw"], mo["img"], E(alts[mo["img"]]))
    good = ('<section><div class="w"><div class="head"><h2>Good to know about %s</h2></div><div class="grid g3">%s</div></div></section>') % (
        E(en.lower()), "".join('<div class="it"><h3>%s</h3><p>%s</p></div>' % (E(a), E(t)) for a, t in c["points"]))
    by = {x[0]: x for x in SERVICES}
    roadside_cards = ""
    if slug == "roadside-assistance":
        labels = {
            "battery-jump-start": "Jumpstart",
            "battery-replacement": "Battery Replacement",
            "tyre-replacement": "Tyre Replacement",
            "car-lockout-service": "Car Lockout",
        }
        cards = "".join(
            '<article class="sc"><img src="../../images/%s.webp" alt="%s" title="%s | %s" width="1280" height="720" loading="lazy" decoding="async">'
            '<div><h3>%s</h3><p>%s</p><a class="more" href="../%s/">Learn more &rarr;</a></div></article>' % (
                by[r][4], E(by[r][5]), E(by[r][1]), C.BRAND, labels[r], E(by[r][3]), r)
            for r in labels)
        roadside_cards = ('<section class="soft"><div class="w"><div class="head"><h2>Roadside assistance services</h2></div>'
                          '<div class="grid g4">%s</div></div></section>') % cards
    dp = DEEP[slug]
    low = en.lower()
    when_sec = ('<section class="soft"><div class="w"><div class="head"><h2>When to call us for %s</h2></div><ul class="tick two">%s</ul></div></section>') % (
        E(low), "".join("<li>%s</li>" % E(t) for t in dp["when"]))
    steps_sec = ('<section><div class="w"><div class="head"><h2>How %s works</h2><p>Four simple steps from your first call to the drop-off.</p></div><div class="grid g4 steps">%s</div></div></section>') % (
        E(low), "".join('<div class="step"><h3>%s</h3></div>' % E(t) for t in dp["steps"]))
    tq_sec = ('<section class="soft"><div class="w"><div class="grid g2"><div class="it"><h3>Tips while you wait</h3><ul class="tick">%s</ul></div>'
              '<div class="it"><h3>What affects your quote</h3><ul class="tick">%s</ul><p class="small">Send your details on WhatsApp and we reply with a quote for your situation.</p></div></div></div></section>') % (
        "".join("<li>%s</li>" % E(t) for t in dp["tips"]), "".join("<li>%s</li>" % E(t) for t in dp["quote"]))
    deep = when_sec + steps_sec
    if garage:
        def _card(x):
            im, t, tx = x
            return ('<article class="sc"><img src="../../images/%s.webp" alt="%s" width="1280" height="720" loading="lazy" decoding="async"><div><h3>%s</h3><p>%s</p></div></article>') % (im, E(alts[im]), E(t), E(tx))
        a_, b_ = TWOWAY[slug]
        deep = ('<section class="soft"><div class="w"><div class="head"><h2>Garage or roadside</h2><p>Our main focus is the garage, and we also help where your car is.</p></div>'
                '<div class="grid g2">%s%s</div></div></section>') % (_card(a_), _card(b_)) + deep
    locs = "".join('<li><a href="../../%s/">%s in %s</a></li>' % (l["slug"], E(en), l["en"]) for l in LOCATIONS)
    where = ('<section><div class="w cov1"><div class="head"><h2>Where we offer %s</h2>'
             '<p>Choose your emirate. We confirm availability for your exact location when you contact us.</p></div><ul class="chips">%s</ul></div></section>') % (E(en.lower()), locs)
    if garage:
        brands = (brand_strip("Tyre brands", "Ask us about these tyre brands. Availability and prices are confirmed on enquiry.", TYRE_BRANDS) if slug in TYRE_SLUGS else
                  brand_strip("Car battery brands", "Ask us about these battery brands. Availability and prices are confirmed on enquiry.", BATTERY_BRANDS, 40))
        extra_mid = brands
    else:
        extra_mid = where
    if slug in TB_SLUGS:
        related_slugs = [r for r in TB_SLUGS if r != slug]
    else:
        related_slugs = [r for r in c["related"] if r not in TB_SLUGS]
        for fb in ("roadside-assistance", "breakdown-recovery", "vehicle-towing", "emergency-car-recovery", "flatbed-towing"):
            if len(related_slugs) < 3 and fb != slug and fb not in related_slugs:
                related_slugs.append(fb)
    rel = "".join('<a class="sc loc" href="../%s/"><img src="../../images/%s.webp" alt="%s" width="1280" height="720" loading="lazy" decoding="async">'
                  '<div><h3>%s %s</h3><p>%s</p><span class="more">Learn more &rarr;</span></div></a>' % (
        r, by[r][4], E(by[r][5]), E(by[r][1]), ar(by[r][2]), E(by[r][3])) for r in related_slugs)
    related = '<section class="soft"><div class="w"><div class="head"><h2>%s</h2></div><div class="grid g3">%s</div></div></section>' % ("Related services", rel)
    faqs = list(c["faqs"]) + list(dp["faq"]) + [("Can I request %s on WhatsApp?" % en.lower(), "Yes. Send your location pin, your vehicle and where it needs to go, and we reply with a quote.")]
    faq = '<section id="faq"><div class="w faq"><div class="head"><h2>Questions about %s</h2></div>%s</div></section>' % (E(en.lower()), faq_html([(E(q), E(a)) for q, a in faqs]))
    title = fit_title("%s UAE | %s" % (en, ar_name))
    if len(title) > 65:
        title = fit_title("%s UAE" % en)
    _base = "%s UAE%s | %s" % ((lambda t: t[:1].upper() + t[1:])(en.replace("24/7 ", "")), "" if slug in TB_SLUGS and slug != "battery-jump-start" else " 24/7", local_phone())
    title = _base + (" | " + ar_name if len(_base) + 3 + len(ar_name) <= 72 or slug in _PRIO else "")
    desc_m = fit_desc(["%s across the UAE (%s)." % (en, ar_name), desc, "Call or WhatsApp %s." % C.PHONE_DISPLAY])
    svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": en, "serviceType": en, "url": C.SITE_URL + path,
                  "provider": {"@id": C.SITE_URL + "/#business"}, "areaServed": {"@type": "Country", "name": "United Arab Emirates"}, "description": desc}
    schema = [org_schema(), svc_schema, crumbs([("Home", "/"), ("Services", "/#services"), (en, path)]), faq_schema([(E(q), E(a)) for q, a in faqs])]
    body = head(title, desc_m, path, depth, "og.jpg", schema) + header(depth, "service") + \
        '<main id="top">' + hero + (lead_block("../../") if slug in _PRIO else "") + intro + roadside_cards + good + deep + extra_mid + tq_sec + related + faq + contact(msg, "", en, "Need %s right now?" % en.lower(), slug in TYRE_SLUGS) + "</main>" + footer(depth)
    return "services/%s/index.html" % slug, body


# ---------------------------------------------------------------- Liwa landing page
LIWA_SERVICES = ["4x4 desert recovery", "Car towing", "Roadside assistance", "Motorcycle recovery"]

def liwa():
    global _D
    _D = 1
    depth = 1
    path = "/liwa-desert-car-recovery/"
    msg = "Hello %s, I need car recovery in Liwa." % C.BRAND
    kw_ar = "ريكفري ليوا | ريكفري في ليوا | اقرب كرين من موقعي | ريكفري قلص الكرفان | سحب سيارات ليوا | ونش ليوا | ريكفري صحراء ليوا"
    hero = ('<div class="hero lhero"><div class="hbg"><img class="hs on" src="../images/liwa-4x4-winch-recovery.webp" alt="Recovery technician securing a tow rope to a white 4x4 stuck in soft desert sand at sunset" width="1280" height="720" fetchpriority="high" decoding="async"><div class="ov"></div></div>'
            '<div class="w hbody"><nav class="crumb" aria-label="Breadcrumb"><a href="../">Home</a> / <a href="../car-recovery-abu-dhabi/">Abu Dhabi</a> / <span>Liwa desert car recovery</span></nav>'
            '<div class="htxt"><div class="ht on"><h1 class="hh">Car recovery in Liwa: 4x4 desert recovery and towing %s</h1>'
            '<p class="hp">Stuck in sand, broken down on a Liwa road or need a vehicle moved? Call or WhatsApp with your location pin and we arrange the recovery.</p></div></div>%s%s'
            '<ul class="ticks"><li>%s4x4 desert recovery</li><li>%sCar towing and roadside help</li><li>%sMotorcycle recovery</li><li>%sSend your location pin</li></ul></div>'
            '<div class="hz" aria-hidden="true"></div></div>') % (ar("ريكفري ليوا"), cta(msg), hero_meta(), TICK, TICK, TICK, TICK)
    cards_data = [
        ("4x4 desert recovery in Liwa", "ريكفري سيارات الدفع الرباعي في ليوا", "Stuck in soft sand or on a dune slope? We plan the pull and bring your vehicle back to firm ground.", "liwa-desert-tow-truck", "Recovery truck pulling a white SUV out of desert sand with a tow strap", "services/desert-off-road-recovery/"),
        ("Car towing in Liwa", "سحب سيارات في ليوا", "A vehicle that cannot be driven is loaded on a flatbed. Tell us where it is and where it needs to go.", "suv-flatbed-recovery", "White SUV secured on a flatbed recovery truck", "services/vehicle-towing/"),
        ("Roadside assistance in Liwa", "المساعدة على الطريق في ليوا", "Flat battery, flat tyre or a stopped car on the road? Tell us what happened and we advise the next step.", "roadside-assistance-highway-breakdown", "Recovery technician helping a driver beside a broken-down white SUV on a desert road", "services/roadside-assistance/"),
        ("Motorcycle recovery in Liwa", "سحب الدراجات النارية في ليوا", "Bikes are strapped upright on a flatbed. Tell us the bike and where it is.", "motorcycle-recovery-dubai", "Black motorcycle strapped on a flatbed recovery truck", "services/motorcycle-recovery/"),
    ]
    cards = "".join('<article class="sc"><img src="../images/%s.webp" alt="%s" width="1280" height="720" loading="lazy" decoding="async"><div><h3>%s %s</h3><p>%s</p>'
                    '<a class="more" href="../%s">Learn more &rarr;</a></div></article>' % (im, E(alt), E(t), ar(a), E(d), u) for t, a, d, im, alt, u in cards_data)
    services = ('<section id="services"><div class="w"><div class="head"><h2>Recovery services in Liwa</h2>'
                '<p>Four services for drivers in Liwa. Tell us what happened and we send the right equipment.</p></div><div class="grid g4">%s</div></div></section>') % cards
    desert = ('<section class="soft" id="desert-recovery"><div class="w split"><div><h2>4x4 desert recovery in Liwa</h2>'
              '<p class="qa"><strong>Quick answer:</strong> ' + C.BRAND + ' provides 4x4 desert recovery, car towing, roadside assistance and motorcycle recovery in Liwa. Call or WhatsApp ' + C.PHONE_DISPLAY + ' with your location pin and we confirm the plan.</p><p>Liwa sits on the edge of the Empty Quarter, where soft sand, steep dune faces and long gaps between roads make recovery very different from a city breakdown. A vehicle that digs in on a dune slope can be hard to move without the right equipment.</p>'
              '<p>Call or WhatsApp us with a location pin, the make and model and how deep the wheels are in the sand. A photo helps. We confirm the recovery plan with you, which may be a winch or strap pull back to firm ground and, if the vehicle cannot be driven, loading it on a truck.</p>'
              '<h3>While you wait</h3><ul class="tick">'
              '<li>Stop spinning the wheels. It digs the vehicle in deeper.</li><li>Stay with the vehicle and keep out of the sun where you can.</li>'
              '<li>Keep drinking water and a charged phone with you.</li><li>Send a location pin and a nearby landmark on WhatsApp.</li></ul>'
              '<h3>What we will ask</h3><p>Vehicle make and model, where you are, how stuck it is, how many people are with you and whether there is any damage.</p></div>'
              '<img src="../images/liwa-desert-strap-recovery.webp" alt="Technician attaching a recovery strap to a white SUV in soft desert sand with recovery plates on the ground" width="1280" height="720" loading="lazy" decoding="async"></div></section>')
    fest = ('<section id="festival"><div class="w split"><div><h2>%s %s and Tal Moreeb recovery</h2>'
            '<p>Each winter, Liwa fills with visitors for the %s, centred on Tal Moreeb, one of the tallest dunes in the UAE. Busy roads, long evenings and soft sand around the dunes can leave vehicles stuck or stalled, so it helps to save a recovery number before you head out.</p>'
            '<dl class="dates"><div><dt>%s</dt><dd>%s</dd></div><div><dt>%s</dt><dd>%s</dd></div></dl>'
            '<p class="small">Dates come from public announcements and can change. Check the <a href="%s" target="_blank" rel="noopener nofollow">official festival website</a> before you travel. We are an independent recovery service and are not an official partner or organiser of the festival.</p>'
            '<h3>Tips for festival visitors</h3><ul class="tick"><li>Park in the marked areas and avoid driving onto soft sand if you are not experienced.</li>'
            '<li>Carry water, a charged phone and a power bank.</li><li>Share your location with your group and save our number.</li></ul></div>'
            '<img src="../images/desert-winch-recovery-suv.webp" alt="Winch-equipped recovery pickup pulling a white SUV out of desert sand" width="1280" height="720" loading="lazy" decoding="async"></div></section>') % (
        E(C.LIWA_FESTIVAL_NAME), E(C.LIWA_FESTIVAL_SEASON), E(C.LIWA_FESTIVAL_NAME), E(C.LIWA_FESTIVAL_NAME), E(C.LIWA_FESTIVAL_DATES),
        E(C.LIWA_CHAMPIONSHIP_NAME), E(C.LIWA_CHAMPIONSHIP_DATES), E(C.LIWA_FESTIVAL_URL))
    veh = [("SUVs and 4x4s", "Land Cruiser, Patrol and similar vehicles, in sand or on the road."), ("Pickup trucks", "Work and leisure pickups that cannot be driven out."),
           ("Saloon cars and hatchbacks", "Cars that have broken down or are stuck at the road edge."), ("Motorcycles", "Strapped upright on a flatbed. Tell us the bike.")]
    vehicles = ('<section class="soft"><div class="w"><div class="head"><h2>Vehicles we recover in Liwa</h2><p>Have a different type of vehicle? Ask us before you travel and we confirm what we can do.</p></div>'
                '<div class="grid g4">%s</div></div></section>') % "".join('<div class="it"><h3>%s</h3><p>%s</p></div>' % (E(a), E(c)) for a, c in veh)
    cov = [("Liwa Oasis", "واحة ليوا"), ("Mezairaa", "المزيرعة"), ("Tal Moreeb", "تل مرعب"), ("Surrounding Liwa areas", "مناطق ليوا المجاورة")]
    coverage = ('<section id="service-areas"><div class="w cov1"><div class="head"><h2>Liwa service coverage %s</h2>'
                '<p>This page covers Liwa and the areas around it. Not sure whether your spot is covered? Send a location pin on WhatsApp and we confirm.</p></div>'
                '<ul class="chips">%s</ul><p class="arp k" lang="ar" dir="rtl">%s</p></div></section>') % (
        ar("ريكفري في ليوا"), "".join('<li>%s <span class="ar" lang="ar" dir="rtl">%s</span></li>' % (E(a), c) for a, c in cov), kw_ar)
    steps_t = [("Call or WhatsApp", "Send your location pin, vehicle and what happened."), ("We confirm the plan", "We tell you what is needed and how we will recover it."),
               ("Recovery on site", "We winch, pull or load the vehicle with the right equipment."), ("Safe drop-off", "Your vehicle goes where you want it.")]
    steps = ('<section class="soft" id="process"><div class="w"><div class="head"><h2>How our recovery process works</h2></div><div class="grid g4 steps">%s</div></div></section>') % "".join(
        '<div class="step"><h3>%s</h3><p>%s</p></div>' % (E(a), E(c)) for a, c in steps_t)
    why_t = [("Desert recovery focus", "4x4 recovery in sand and dunes comes first on this page."), ("Clear information", "We ask for your pin and photos so the plan fits your situation."),
             ("Flatbed when needed", "Vehicles that cannot be driven are loaded and carried."), ("Simple enquiry", "One phone number, one WhatsApp chat.")]
    why = ('<section class="why"><div class="w"><div class="head"><h2>Why choose our service in Liwa</h2></div><div class="grid g4">%s</div></div></section>') % "".join(
        '<div class="it"><h3>%s</h3><p>%s</p></div>' % (E(a), E(c)) for a, c in why_t)
    faqs = [("Can you help if my car is stuck in sand near Tal Moreeb?", "Send your location pin, the vehicle and a photo on WhatsApp. We confirm whether and how we can recover it."),
            ("What should I send when I ask for help?", "Your location pin, vehicle make and model, how deep the wheels are in the sand and any damage. A photo helps a lot."),
            ("Can I find the nearest recovery truck to my location? <span lang=\"ar\" dir=\"rtl\">اقرب كرين من موقعي</span>", "Share your location pin on WhatsApp or call us. We confirm availability for your exact spot in Liwa."),
            ("Do you recover motorcycles in Liwa?", "Yes. Motorcycle recovery is one of our Liwa services. Tell us the bike and where it is."),
            ("Are you an official partner of the Liwa International Festival?", "No. We are an independent recovery service. You can contact us like any other customer."),
            ("How do I get a price?", "Call or send your details on WhatsApp and we reply with a quote for your situation."),
            ("Is a recovery truck available right now?", "Availability depends on where you are and the time. Call or WhatsApp us and we confirm straight away.")]
    faq = '<section class="soft" id="faq"><div class="w faq"><div class="head"><h2>Questions about car recovery in Liwa</h2></div>%s</div></section>' % faq_html(faqs)
    title = "Liwa Car Recovery | 4x4 Desert Recovery | %s" % local_phone()
    desc = "Need car recovery in Liwa? Get 4x4 desert recovery, vehicle towing, motorcycle recovery and roadside assistance. Call for help."
    plain = lambda s: re.sub(r"<[^>]+>", "", s)
    svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": "4x4 desert recovery in Liwa", "serviceType": "Vehicle recovery",
                  "url": C.SITE_URL + path, "provider": {"@id": C.SITE_URL + "/#business"},
                  "areaServed": {"@type": "Place", "name": "Liwa Oasis, Al Dhafra Region, Abu Dhabi, United Arab Emirates"},
                  "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Recovery services in Liwa", "itemListElement": [
                      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in LIWA_SERVICES]}}
    schema = [org_schema(hours=False), svc_schema, crumbs([("Home", "/"), ("Car recovery Abu Dhabi", "/car-recovery-abu-dhabi/"), ("Liwa desert car recovery", path)]),
              faq_schema([(plain(q), a) for q, a in faqs])]
    body = head(title, desc, path, depth, "og.jpg", schema) + header(depth, None, True) + '<main id="top">' + hero + services + desert + fest + vehicles + coverage + steps + why + faq + \
        contact(msg, "Liwa", "", "Need car recovery in Liwa?", False, "Phone and WhatsApp", LIWA_SERVICES, False) + "</main>" + footer(depth, True)
    sbar = ""
    if C.PHONE_E164 or C.WHATSAPP_NUM:
        sbar = '<div class="sbar">%s%s</div>' % (
            phone_action("Call now", "b1"), whatsapp_action("WhatsApp", msg, "b2"))
    body = body.replace("<body>", '<body class="has-sbar">', 1).replace("</body></html>", sbar + "</body></html>")
    return "liwa-desert-car-recovery/index.html", body


# ---------------------------------------------------------------- performance pass
def optimize_html(html):
    """Responsive srcset on photos, preload the first (LCP) image, nothing else changes."""
    def add_srcset(m):
        tag = m.group(0)
        mm = re.search(r'src="((?:\.\./)*)images/([a-z0-9-]+)\.webp"', tag)
        if not mm or mm.group(2).startswith("logo") or "srcset" in tag:
            return tag
        pre, name = mm.group(1), mm.group(2)
        sizes = "100vw" if 'class="hs' in tag else "(max-width:700px) 100vw, (max-width:1100px) 50vw, 400px"
        return tag.replace(mm.group(0), '%s srcset="%simages/%s-640.webp 640w, %simages/%s.webp 1280w" sizes="%s"' % (mm.group(0), pre, name, pre, name, sizes), 1)
    html = re.sub(r"<img [^>]+>", add_srcset, html)
    m = re.search(r'<img class="hs on" src="((?:\.\./)*)images/([a-z0-9-]+)\.webp"', html)
    if m:
        pre, name = m.group(1), m.group(2)
        link = '<link rel="preload" as="image" href="%simages/%s-640.webp" imagesrcset="%simages/%s-640.webp 640w, %simages/%s.webp 1280w" imagesizes="100vw" fetchpriority="high">' % (pre, name, pre, name, pre, name)
        html = html.replace('<link rel="stylesheet" href="%sassets/style.css?v=%s">' % (pre, CSS_VERSION),
                            link + '<link rel="stylesheet" href="%sassets/style.css?v=%s">' % (pre, CSS_VERSION), 1)
    return html

def minify_css(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,>])\s*", r"\1", css)
    return css.replace(";}", "}").strip()

HTACCESS = """# CR247 UAE - speed and safety settings for Apache / cPanel hosting
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript application/json image/svg+xml application/xml
</IfModule>
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType image/webp "access plus 1 year"
  ExpiresByType image/jpeg "access plus 1 year"
  ExpiresByType image/png "access plus 1 year"
  ExpiresByType text/css "access plus 1 month"
  ExpiresByType application/javascript "access plus 1 month"
  ExpiresByType text/html "access plus 10 minutes"
</IfModule>
<IfModule mod_headers.c>
  Header set X-Content-Type-Options "nosniff"
  Header set Referrer-Policy "strict-origin-when-cross-origin"
</IfModule>
DirectoryIndex index.html
"""
NETLIFY_HEADERS = """/images/*
  Cache-Control: public, max-age=31536000, immutable
/assets/*
  Cache-Control: public, max-age=2592000
/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
"""

# ---------------------------------------------------------------- run
def main():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, "assets"))
    os.makedirs(os.path.join(DIST, "images"))
    for f in ("favicon.png", "apple-touch-icon.png"):
        shutil.copy(os.path.join(HERE, f), DIST)
    open(os.path.join(DIST, "assets", "style.css"), "w", encoding="utf-8").write(minify_css(build_css()))
    shutil.copy(os.path.join(HERE, "app.js"), os.path.join(DIST, "assets", "app.js"))
    pages = [home()] + [location(l) for l in LOCATIONS] + [liwa()] + [service(sv) for sv in SERVICES]
    import sys
    pages += ar_pages.pages(sys.modules[__name__])
    pages += IP.pages(sys.modules[__name__])
    pages += GD.pages(sys.modules[__name__])
    urls = []
    used = {"og.jpg", "logo-small.webp", "logo-car-recovery-247-uae.webp"}
    for rel, html in pages:
        html = city_phone(rel, html)
        html = disable_empty_contact_links(html)
        html = optimize_html(html)
        used |= {os.path.basename(x) for x in re.findall(r'images/([a-z0-9-]+\.(?:webp|jpg))', html)}
        out = os.path.join(DIST, rel)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(html)
        urls.append("/" if rel == "index.html" else "/" + rel.replace("index.html", ""))
    for f in sorted(used):
        shutil.copy(os.path.join(HERE, "images", f), os.path.join(DIST, "images", f))
    if os.path.isdir(os.path.join(HERE, "admin")):
        shutil.copytree(os.path.join(HERE, "admin"), os.path.join(DIST, "admin"))
    open(os.path.join(DIST, ".htaccess"), "w").write(HTACCESS)
    open(os.path.join(DIST, "_headers"), "w").write(NETLIFY_HEADERS)
    sm = ['<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append("  <url><loc>%s%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>%s</priority></url>" % (
            C.SITE_URL, u, TODAY, "1.0" if u == "/" else ("0.7" if "/services/" in u else "0.8")))
    sm.append("</urlset>")
    open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm))
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "Applebot-Extended", "CCBot"]
    open(os.path.join(DIST, "robots.txt"), "w").write("User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /api/\n\n" + "".join("User-agent: %s\nAllow: /\n\n" % x for x in bots) + "Sitemap: %s/sitemap.xml\n" % C.SITE_URL)
    U = C.SITE_URL
    llms = ["# %s" % C.BRAND, "",
            "> %s is a 24/7 car recovery, towing and roadside assistance service covering all seven emirates of the UAE (Dubai, Abu Dhabi, Sharjah, Ajman, Ras Al Khaimah, Fujairah, Umm Al Quwain) plus Al Ain and Liwa. Customers can request a quote with their location pin, car model and destination." % C.BRAND, "",
            "## Key facts",
            "- Phone: %s" % C.PHONE_DISPLAY, "- WhatsApp: [WhatsApp number]", "- Email: [Email address]",
            "- Website: %s/ (English) and %s/ar/ (Arabic)" % (U, U),
            "- Main services: breakdown recovery, roadside assistance (jump start, flat tyre help, car lockout), flatbed towing, accident recovery, 4x4 and desert recovery, luxury and sports car transport, motorcycle recovery",
            "- How to request help: send a WhatsApp location pin, the car make and model, what happened, and where the car should go",
            "- Pricing: depends on distance, vehicle type, location and whether winching is needed; the exact price is given before booking. No fixed prices are published.",
            "- Languages: English and Arabic", "",
            "## Breakdown recovery and roadside assistance by emirate"]
    llms += ["- [%s %s](%s/%s/)" % (lbl, cn, U, h) for kind, lbl in (("breakdown-recovery", "Breakdown recovery"), ("roadside-assistance", "Roadside assistance")) for cn, h in IP.all_links(kind)]
    llms += ["", "## Car recovery by emirate"]
    llms += ["- [Car recovery %s](%s/%s/) - Arabic: [ريكفري %s](%s/ar/%s/)" % (l["en"], U, l["slug"], l["ar"], U, l["slug"]) for l in LOCATIONS]
    llms += ["- [Liwa desert car recovery](%s/liwa-desert-car-recovery/)" % U, "", "## Services"]
    llms += ["- [%s](%s/services/%s/): %s" % (x[1], U, x[0], x[3]) for x in SERVICES]
    llms += ["", "## Guides for drivers"] + ["- [%s](%s/guides/%s/): %s" % (g["h1"], U, g["slug"], g["answer"]) for g in GD.GUIDES]
    llms += ["", "## Notes", "- Availability is confirmed for the exact location when a customer contacts us.", "- Tyre and battery replacement is done at the garage or at the customer's location where practical; cars that cannot be driven are recovered to the garage."]
    if getattr(C, "INDEXNOW_KEY", ""):
        with open(os.path.join(DIST, C.INDEXNOW_KEY + ".txt"), "w", encoding="utf-8") as f:
            f.write(C.INDEXNOW_KEY)
    open(os.path.join(DIST, "llms.txt"), "w", encoding="utf-8").write("\n".join(llms) + "\n")
    open(os.path.join(DIST, "404.html"), "w", encoding="utf-8").write(
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">'
        '<title>Page not found | %s</title><link rel="stylesheet" href="/assets/style.css"></head><body><main class="w" style="padding:80px 20px;text-align:center">'
        '<h1>Page not found</h1><p>The page you are looking for does not exist. Phone: %s or <a href="/">go to the homepage</a>.</p></main></body></html>' % (C.BRAND, E(C.PHONE_DISPLAY)))
    if os.path.isdir(DIST_FINAL):
        shutil.rmtree(DIST_FINAL)
    os.rename(DIST, DIST_FINAL)
    print("Built %d pages into %s" % (len(pages), DIST_FINAL))

if __name__ == "__main__":
    main()
