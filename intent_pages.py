# ============================================================
#  Lead pages for the two priority services in the busiest emirates:
#    /breakdown-recovery-<city>/   and   /roadside-assistance-<city>/
#  Built by build.py. Each page has local roads, areas and safety steps,
#  so it is useful on its own, not a copy with the city name swapped.
#  Wording rule: no prices, arrival times or claims we cannot prove.
# ============================================================
from html import escape as E
import config as C
from data import LOCATIONS

CITIES = {
    "dubai": {"loc": "car-recovery-dubai",
              "roads": ["Sheikh Zayed Road (E11)", "Al Khail Road (E44)", "Emirates Road (E611)",
                        "Sheikh Mohammed Bin Zayed Road (E311)", "Al Ittihad Road", "Al Qudra Road"],
              "spots": "basement car parks in Downtown, the Marina and JLT, and the busy streets of Deira and Al Quoz",
              "to": "towards Abu Dhabi or towards Sharjah"},
    "abu-dhabi": {"loc": "car-recovery-abu-dhabi",
                  "roads": ["Abu Dhabi–Dubai Highway (E11)", "Abu Dhabi–Al Ain Road (E22)", "Sheikh Zayed Bin Sultan Street",
                            "Al Khaleej Al Arabi Street", "Mussafah Road (E30)", "Sheikh Mohammed Bin Rashid Street"],
                  "spots": "Mussafah's industrial roads, the island car parks of Al Reem, Yas and Saadiyat, and the city grid",
                  "to": "towards Dubai or towards Al Ain"},
    "sharjah": {"loc": "car-recovery-sharjah",
                "roads": ["Al Ittihad Road (E11)", "Emirates Road (E611)", "Sheikh Mohammed Bin Zayed Road (E311)",
                          "Al Wahda Street", "King Faisal Street", "Al Khan Road"],
                "spots": "Sharjah's industrial areas, the Al Nahda and Al Taawun towers, and rush-hour queues towards Dubai",
                "to": "towards Dubai or towards Ajman"},
    "ajman": {"loc": "car-recovery-ajman",
              "roads": ["Sheikh Mohammed Bin Zayed Road (E311)", "Emirates Road (E611)", "Sheikh Khalifa Bin Zayed Street",
                        "Al Ittihad Street", "Ajman Corniche Road", "Sheikh Ammar Bin Humaid Street"],
              "spots": "Ajman Industrial Area, Al Nuaimiya and Al Rashidiya, and the roads into Sharjah",
              "to": "towards Sharjah or towards Umm Al Quwain"},
}
LOC = {l["slug"]: l for l in LOCATIONS}
KINDS = ("breakdown-recovery", "roadside-assistance")


def slug(kind, city):
    return "%s-%s" % (kind, city)


def links_for(loc_slug):
    """(label, href-from-site-root) for the lead pages of one emirate page, or []"""
    for c, d in CITIES.items():
        if d["loc"] == loc_slug:
            n = LOC[loc_slug]["en"]
            return [("Breakdown recovery " + n, slug("breakdown-recovery", c)), ("Roadside assistance " + n, slug("roadside-assistance", c))]
    return []


def all_links(kind):
    return [(LOC[d["loc"]]["en"], slug(kind, c)) for c, d in CITIES.items()]


def page(B, kind, city):
    B._D = 1
    d = CITIES[city]
    l = LOC[d["loc"]]
    n = l["en"]
    phone = B.local_phone()
    path = "/%s/" % slug(kind, city)
    bd = kind == "breakdown-recovery"
    label = "Breakdown recovery" if bd else "Roadside assistance"
    msg = "Hello %s, I need %s in %s." % (C.BRAND, label.lower(), n)
    img = "roadside-assistance-highway-breakdown" if bd else "roadside-assistance-warning-triangle"
    alt = ("Broken-down car on a highway shoulder with hazard lights on" if bd else "Warning triangle placed behind a stopped car at the roadside")

    if bd:
        h1 = "Car broken down in %s? 24/7 breakdown recovery" % n
        sub = "Engine stopped, overheating or will not start? Call or WhatsApp your location in %s. We fix it on the spot where we can, or recover it on a flatbed to your garage." % n
        title = "Breakdown Recovery %s 24/7 | %s" % (n, phone)
        desc = "Car broken down in %s? 24/7 breakdown recovery by flatbed, or a quick fix on the spot. Call or WhatsApp %s with your location pin." % (n, phone)
        ar_kw = "سيارة معطلة في %s | ريكفري %s | سطحة %s" % (l["ar"], l["ar"], l["ar"])
    else:
        h1 = "Roadside assistance in %s, 24/7" % n
        sub = "Flat battery, flat tyre, keys locked inside or a car that will not start in %s? Call or WhatsApp your location and we help on the spot, or recover the car if needed." % n
        title = "Roadside Assistance %s 24/7 | %s" % (n, phone)
        desc = "24/7 roadside assistance in %s: jump start, flat tyre help, car lockout and recovery when needed. Call or WhatsApp %s with your location." % (n, phone)
        ar_kw = "المساعدة على الطريق في %s | شحن بطارية | تبديل إطار" % l["ar"]

    hero = ('<div class="hero lhero"><div class="hbg"><img class="hs on" src="../images/%s.webp" alt="%s" width="1280" height="720" fetchpriority="high" decoding="async"><div class="ov"></div></div>'
            '<div class="w hbody"><nav class="crumb" aria-label="Breadcrumb"><a href="../">Home</a> / <a href="../%s/">Car recovery %s</a> / <span>%s</span></nav>'
            '<div class="htxt"><div class="ht on"><h1 class="hh">%s</h1><p class="hp">%s</p></div></div>%s'
            '<ul class="ticks"><li>%sAnywhere in %s</li><li>%sOpen 24 hours, 7 days</li><li>%sQuick fix first, tow if needed</li><li>%sPrice before anything is booked</li></ul></div>'
            '<div class="hz" aria-hidden="true"></div></div>') % (
        img, alt, l["slug"], n, label, E(h1), E(sub), B.cta(msg), B.TICK, n, B.TICK, B.TICK, B.TICK)

    now = ('<section class="soft"><div class="w about"><div><h2>Stopped right now? Do this first</h2>'
           '<p class="qa"><strong>Quick answer:</strong> %s offers %s in %s, 24 hours a day. Call or WhatsApp %s with your location pin, your car and what happened, and we tell you the next step and the price.</p>'
           '<ul class="tick"><li>Switch on your hazard lights and, if you can, roll to the hard shoulder or the far right edge.</li>'
           '<li>On a highway, get everyone out on the side away from traffic and stand behind the barrier, not in front of the car.</li>'
           '<li>Place a warning triangle well behind the car if it is safe to do so.</li>'
           '<li>Send us a WhatsApp location pin. On a highway, add the nearest exit and your direction, for example %s.</li>'
           '<li>If there is steam or smoke, do not open the bonnet.</li></ul>'
           '<p class="arp k" lang="ar" dir="rtl">%s · <a href="../ar/%s/">الصفحة بالعربية</a></p></div>'
           '<ul class="facts"><li><strong>Call</strong><span><a href="tel:%s">%s</a>, the fastest way to reach us.</span></li>'
           '<li><strong>WhatsApp</strong><span>Send your pin, car model and a photo of the problem.</span></li>'
           '<li><strong>Where it goes</strong><span>Your garage, a dealership, home or the nearest workshop.</span></li></ul></div></section>') % (
        C.BRAND, label.lower(), n, phone, d["to"], ar_kw, slug(kind, city), C.PHONE_E164, phone)

    if bd:
        what = ('<section id="services"><div class="w"><div class="head"><h2>Breakdown recovery in %s: fix or tow?</h2>'
                '<p>Tell us what the car did before it stopped. If a quick fix gets you moving, that is usually the cheaper option. If not, we recover it on a flatbed.</p></div>'
                '<div class="grid g3 lcards">'
                '<div class="step"><h3>Battery problems</h3><p>Heat is hard on car batteries. A clicking sound or no dashboard lights often means a flat battery, which a <a href="../services/battery-jump-start/">jump start</a> or <a href="../services/battery-replacement/">new battery</a> can solve.</p></div>'
                '<div class="step"><h3>Overheating</h3><p>A rising temperature gauge, steam or a coolant smell means stop. Driving on can damage the engine, so this is usually a flatbed job to your garage.</p></div>'
                '<div class="step"><h3>Tyre blowout</h3><p>Hot roads and high speeds are tough on tyres. We help with a <a href="../services/flat-tyre-assistance/">flat tyre</a> at the roadside, or recover the car if the wheel is damaged.</p></div>'
                '<div class="step"><h3>Engine or gearbox failure</h3><p>Loss of power, warning lights, a gearbox that will not engage or a car that starts but will not move: we recover it to your mechanic or dealership.</p></div>'
                '<div class="step"><h3>Electrical faults</h3><p>A car that dies while driving or will not crank may be electrical. Describe what happened and we advise the right step.</p></div>'
                '<div class="step"><h3>Keys or fuel</h3><p>Keys locked inside? See our <a href="../services/car-lockout-service/">car lockout service</a>. Not sure what is wrong? Call and we work it out with you.</p></div>'
                '</div></div></section>') % n
    else:
        what = ('<section id="services"><div class="w"><div class="head"><h2>Roadside help we offer in %s</h2>'
                '<p>Most roadside stops are small problems. We try the simple fix first and only recover the car when it cannot be fixed on the spot.</p></div>'
                '<div class="grid g3 lcards">'
                '<div class="step"><h3><a href="../services/battery-jump-start/">Battery jump start</a></h3><p>Car will not start in a car park or at home? A jump start often gets you going in minutes once we arrive.</p></div>'
                '<div class="step"><h3><a href="../services/flat-tyre-assistance/">Flat tyre help</a></h3><p>We help change to your spare or recover the car to a tyre shop if the spare is missing or damaged.</p></div>'
                '<div class="step"><h3><a href="../services/car-lockout-service/">Car lockout</a></h3><p>Keys locked in the car? Tell us your location and car model and we help you get back in.</p></div>'
                '<div class="step"><h3><a href="../services/battery-replacement/">Battery replacement</a></h3><p>If the battery is finished, we can replace it at your location where practical, or at the garage.</p></div>'
                '<div class="step"><h3><a href="../services/breakdown-recovery/">Breakdown recovery</a></h3><p>When the problem cannot be fixed at the roadside, we load the car on a flatbed and take it to your garage.</p></div>'
                '<div class="step"><h3>Not sure what is wrong?</h3><p>Describe what the car is doing, or send a short video on WhatsApp, and we tell you the right next step.</p></div>'
                '</div></div></section>') % n

    roads = ('<section class="soft" id="service-areas"><div class="w cov1"><div class="head"><h2>Where we help in %s</h2>'
             '<p>Highways and main roads, plus %s. We confirm availability for your exact spot when you contact us.</p></div>'
             '<h3>Main roads</h3><ul class="chips">%s</ul><h3 style="margin-top:22px">Areas</h3><ul class="chips">%s</ul>'
             '<p style="margin-top:18px"><a href="../%s/">See all car recovery services in %s &rarr;</a></p></div></section>') % (
        n, d["spots"], "".join("<li>%s</li>" % E(r) for r in d["roads"]),
        "".join("<li>%s</li>" % E(a[0]) for a in l["areas"][:14]), l["slug"], n)

    other = "roadside-assistance" if bd else "breakdown-recovery"
    other_label = "Roadside assistance" if bd else "Breakdown recovery"
    near = ('<section><div class="w cov1"><div class="head"><h2>%s in other emirates</h2></div><ul class="chips">%s'
            '<li class="lnk"><a href="../%s/">%s in %s</a></li><li><a href="../services/%s/">%s across the UAE</a></li></ul></div></section>') % (
        label, "".join('<li><a href="../%s/">%s %s</a></li>' % (s, label, cn) for cn, s in all_links(kind) if cn != n),
        slug(other, city), other_label, n, kind, label)

    if bd:
        faqs = [("How much does breakdown recovery cost in %s?" % n,
                 "It depends on the distance to your garage, the vehicle type, where the car is (highway, car park or side street) and whether it can be loaded normally. Send your location, destination and car on WhatsApp and we give you the price before anything is booked."),
                ("Should I keep driving to a garage?", "If the car overheats, loses power, smokes or makes a loud noise, stop. Driving further often turns a small repair into a big one."),
                ("Can you take my car to my own mechanic or dealership?", "Yes. Send us the workshop or dealership name or location and we deliver the car there."),
                ("My car broke down on %s. How do I tell you where I am?" % d["roads"][0], "Send a WhatsApp location pin and add the nearest exit and the direction you were driving. That is enough for the driver to find you."),
                ("Do you work at night and on weekends in %s?" % n, "Yes. We take calls and WhatsApp messages 24 hours a day, 7 days a week, including public holidays.")]
    else:
        faqs = [("How much does roadside assistance cost in %s?" % n,
                 "It depends on the problem (jump start, tyre, lockout), where you are and the time. Tell us on WhatsApp and we give you the price before we come."),
                ("Can you jump start my car in a basement car park?", "Usually yes. Tell us the building, the parking level and any height limit so we bring the right equipment."),
                ("I have a flat tyre but no spare. What can you do?", "We can recover the car on a flatbed to a tyre shop or your garage. Tell us your location and tyre size if you know it."),
                ("What if you cannot fix the car at the roadside?", "Then we recover it on a flatbed to the garage, dealership or address you choose."),
                ("Is roadside assistance available 24/7 in %s?" % n, "Yes. Call or WhatsApp any time, day or night, every day of the week.")]
    faq = '<section class="soft" id="faq"><div class="w faq"><div class="head"><h2>%s in %s: questions</h2></div>%s</div></section>' % (
        label, n, B.faq_html([(E(q), E(a)) for q, a in faqs]))

    svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": "%s %s" % (label, n), "serviceType": label,
                  "url": C.SITE_URL + path, "provider": {"@id": C.SITE_URL + "/#business"},
                  "areaServed": {"@type": "City", "name": n}, "description": desc}
    schema = [B.org_schema(), svc_schema, B.crumbs([("Home", "/"), ("Car recovery " + n, "/%s/" % l["slug"]), (label + " " + n, path)]),
              B.faq_schema([(E(q), E(a)) for q, a in faqs])]
    body = (B.head(title, desc, path, 1, "og.jpg", schema) + B.header(1) + '<main id="top">' + hero + now + what + roads + faq + near +
            B.contact(msg, n, label, "%s in %s right now?" % ("Broken down" if bd else "Need roadside help", n)) + "</main>" + B.footer(1))
    return "%s/index.html" % slug(kind, city), body


def pages(B):
    return [page(B, k, c) for c in CITIES for k in KINDS]
