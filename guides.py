# ============================================================
#  Help guides (/guides/): answer-first articles for the questions drivers
#  ask Google and AI assistants. Each ends in a call / WhatsApp action.
#  Wording rule: no prices, arrival times, fines or claims we cannot prove.
# ============================================================
from html import escape as E
import config as C

UPDATED = "2026-12-19"

# each guide: slug, title (page), h1, meta description, quick answer, sections [(h2, [paragraphs or ("ul", [items])])], faqs, related links
GUIDES = [
    {
        "slug": "car-breakdown-uae-what-to-do",
        "title": "Car Broke Down in the UAE? What to Do, Step by Step",
        "h1": "Car broke down in the UAE? What to do, step by step",
        "desc": "Your car broke down on a UAE road? Follow these safety steps, know which number to call, and get a flatbed or roadside help 24/7 from CR247 UAE.",
        "img": "roadside-assistance-highway-breakdown",
        "alt": "Car stopped on a highway shoulder with hazard lights on",
        "answer": "If your car breaks down in the UAE, switch on your hazard lights, move to the hard shoulder or the far right edge if you can, get everyone out on the side away from traffic, place a warning triangle behind the car, and call for help with your exact location. For an accident with injuries call 999 (police) or 998 (ambulance). For a tow or roadside help, call or WhatsApp a recovery service with your location pin.",
        "sections": [
            ("1. Get yourself and the car out of danger", [
                ("ul", ["Switch on your hazard lights the moment you feel something is wrong.",
                        "If the car still rolls, steer to the hard shoulder, the far right edge, or the next exit or lay-by.",
                        "On a highway, get everyone out on the side away from traffic and wait behind the barrier, not in front of or beside the car.",
                        "Place a warning triangle well behind the car if you can do it safely.",
                        "At night, keep your lights on and wear something visible if you have it."])]),
            ("2. Call the right number", [
                "If anyone is hurt, the car is on fire, or it is blocking a live lane in a dangerous spot, call 999 for the police or 998 for an ambulance first.",
                "If no one is hurt and you only need the car moved or fixed, call a recovery service. Recovery is for the car; the emergency numbers are for people and danger.",
            ]),
            ("3. Tell the recovery service exactly where you are", [
                ("ul", ["Send a WhatsApp location pin. It is the fastest way for a driver to find you.",
                        "On a highway, add the nearest exit or landmark and your direction, for example 'Sheikh Zayed Road towards Abu Dhabi, after the Al Barsha exit'.",
                        "In a car park, give the building name, the level and any height limit.",
                        "Say the car make and model, what happened, and where you want the car taken."])]),
            ("4. Decide: quick fix or tow?", [
                "Many breakdowns do not need a tow. A flat battery can often be solved with a jump start, and a flat tyre with a spare. Describe the symptoms and a good recovery service will suggest the simplest fix first.",
                "Stop driving and arrange a flatbed if the car overheats, smokes, loses power, makes a loud noise, or the gearbox will not engage. Driving on can turn a small repair into a big one.",
            ]),
            ("5. Before the truck arrives", [
                ("ul", ["Ask for the price before you agree, and confirm what it includes.",
                        "Ask for a flatbed if your car is automatic, four-wheel drive, low or high value.",
                        "Take your valuables, documents and the key or key card out of the car before it is loaded.",
                        "Agree the drop-off: your garage, a dealership, home or the nearest workshop."])]),
        ],
        "faqs": [
            ("What number do I call if my car breaks down in Dubai?", "If anyone is in danger or hurt, call 999. If you only need the car towed or fixed, call a recovery service such as CR247 UAE on %s, or send your location pin on WhatsApp." % "{phone}"),
            ("Is it safe to wait inside the car on the highway?", "It is usually safer to get out on the side away from traffic and wait behind the barrier, because stopped cars on the hard shoulder can be hit."),
            ("Can I drive my car to the garage if it overheated?", "It is better not to. An overheating engine can be badly damaged by driving further. Let it cool and arrange a flatbed."),
        ],
        "related": [("Breakdown recovery Dubai", "breakdown-recovery-dubai/"), ("Breakdown recovery Abu Dhabi", "breakdown-recovery-abu-dhabi/"),
                    ("Breakdown recovery Sharjah", "breakdown-recovery-sharjah/"), ("Roadside assistance Dubai", "roadside-assistance-dubai/")],
        "msg": "Hello CR247 UAE, my car broke down and I need help.",
    },
    {
        "slug": "car-recovery-cost-uae",
        "title": "How Much Does Car Recovery Cost in the UAE? Price Factors",
        "h1": "How much does car recovery cost in the UAE?",
        "desc": "What decides the price of car recovery and towing in Dubai, Abu Dhabi and Sharjah, and how to get an exact quote on WhatsApp before you book.",
        "img": "sedan-flatbed-towing-sunset",
        "alt": "Flatbed recovery truck carrying a car at sunset",
        "answer": "The price of car recovery in the UAE depends mainly on the distance from pick-up to drop-off, the type and size of the vehicle, where the car is (highway, car park, sand), whether it needs winching or special handling, and the time of day. The quickest way to get an exact price is to send your location pin, destination and car model on WhatsApp and ask for the full price before you book.",
        "sections": [
            ("What changes the price", [
                ("ul", ["Distance: a move inside one area costs less than a trip between emirates.",
                        "Vehicle: a small car, a large 4x4, a supercar and a van need different trucks.",
                        "Location: a basement car park with a height limit, a highway shoulder or soft sand each need different equipment.",
                        "Condition: a car that rolls and steers is easier than one with locked wheels or accident damage.",
                        "Extra work: winching out of sand or a ditch adds time and equipment.",
                        "Timing: late-night or holiday jobs can be priced differently by some providers."])]),
            ("How to get an exact quote quickly", [
                "Send four things on WhatsApp: your location pin, where the car should go, the make and model, and a photo of the car or the problem. With that, a recovery service can give you a firm price instead of a guess.",
            ]),
            ("Fix on the spot can cost less than a tow", [
                "If the problem is a flat battery, a flat tyre or keys locked inside, roadside help is usually cheaper than towing. Describe the symptoms first and ask whether a quick fix is possible.",
            ]),
            ("Avoid surprises", [
                ("ul", ["Agree the full price before the truck is sent, and ask what it includes.",
                        "Ask for a flatbed for automatic, 4x4, low or luxury cars, so the wheels do not turn on the road.",
                        "Confirm the drop-off address in advance; changing it later can change the price."])]),
        ],
        "faqs": [
            ("Is towing between emirates more expensive?", "Usually yes, because the distance is longer. Give the exact pick-up and drop-off and ask for the full price in advance."),
            ("Why do I need to send the car model?", "Bigger, heavier, lower or more valuable cars may need a different truck or extra care, which affects the price."),
            ("How do I get a price from CR247 UAE?", "Call or WhatsApp {phone} with your location pin, destination and car model, and we reply with the price before anything is booked."),
        ],
        "related": [("Car recovery Dubai", "car-recovery-dubai/"), ("Car recovery Abu Dhabi", "car-recovery-abu-dhabi/"),
                    ("Car recovery Sharjah", "car-recovery-sharjah/"), ("Flatbed towing", "services/flatbed-towing/")],
        "msg": "Hello CR247 UAE, I would like a price for car recovery.",
    },
    {
        "slug": "car-battery-dead-uae",
        "title": "Car Battery Dead in the UAE Heat? Signs and Quick Fixes",
        "h1": "Car battery dead in the UAE heat? Signs and quick fixes",
        "desc": "Why car batteries fail in UAE summer, the warning signs, how a jump start works and when to replace. Need help now? Call or WhatsApp CR247 UAE 24/7.",
        "img": "battery-jump-start-service",
        "alt": "Jump leads connected to a car battery",
        "answer": "In the UAE, high temperatures shorten car battery life, so batteries often fail with little warning, especially in summer and after the car has been parked for days. Signs include a slow or clicking start, dim lights and a battery warning light. A jump start usually gets the car going; if the battery keeps going flat, it needs testing or replacing.",
        "sections": [
            ("Warning signs your battery is failing", [
                ("ul", ["The engine turns over slowly or only clicks.",
                        "Dashboard lights are dim or flicker when you start.",
                        "The battery warning light stays on while driving.",
                        "You need a jump start more than once in a short time.",
                        "The battery case looks swollen or there is white corrosion on the terminals."])]),
            ("Why heat matters", [
                "High temperatures speed up the chemical wear inside a battery and evaporate its fluid. That is why batteries in hot climates often need replacing sooner, and why a car left in a hot car park can fail to start.",
            ]),
            ("What to do when the car will not start", [
                ("ul", ["Turn off the AC, lights and accessories, then try once more.",
                        "If it only clicks, it is very likely the battery. Do not keep cranking.",
                        "Ask for a jump start, giving your location and, in a car park, the level and height limit.",
                        "After a jump start, drive for a while without stopping so the alternator can recharge the battery.",
                        "If it goes flat again, have the battery tested and replaced."])]),
            ("Jump start or new battery?", [
                "A jump start fixes a battery that was simply drained, for example by lights left on. If the battery is old, swollen or keeps losing charge, a jump start only buys time and replacement is the real fix.",
            ]),
        ],
        "faqs": [
            ("Can you jump start a car in a basement car park?", "Usually yes. Tell the service the building, the level and any height limit so they bring suitable equipment."),
            ("My car started after a jump start. Am I fine now?", "Drive for a while to recharge it. If it fails again soon, the battery or the charging system needs checking."),
            ("Who can help with a dead battery in Dubai at night?", "CR247 UAE takes calls and WhatsApp messages 24/7. Call or WhatsApp {phone} with your location."),
        ],
        "related": [("Battery jump start", "services/battery-jump-start/"), ("Battery replacement", "services/battery-replacement/"),
                    ("Roadside assistance Dubai", "roadside-assistance-dubai/"), ("Roadside assistance Sharjah", "roadside-assistance-sharjah/")],
        "msg": "Hello CR247 UAE, my car battery is dead and I need help.",
    },
]


def _body(items):
    out = []
    for x in items:
        if isinstance(x, tuple) and x[0] == "ul":
            out.append('<ul class="tick">%s</ul>' % "".join("<li>%s</li>" % E(i) for i in x[1]))
        else:
            out.append("<p>%s</p>" % E(x))
    return "".join(out)


def guide_page(B, g):
    B._D = 2
    phone = B.local_phone()
    path = "/guides/%s/" % g["slug"]
    faqs = [(q, a.replace("{phone}", phone)) for q, a in g["faqs"]]
    hero = ('<div class="hero lhero"><div class="hbg"><img class="hs on" src="../../images/%s.webp" alt="%s" width="1280" height="720" fetchpriority="high" decoding="async"><div class="ov"></div></div>'
            '<div class="w hbody"><nav class="crumb" aria-label="Breadcrumb"><a href="../../">Home</a> / <a href="../">Guides</a> / <span>%s</span></nav>'
            '<div class="htxt"><div class="ht on"><h1 class="hh">%s</h1><p class="hp">Need help right now? Call or WhatsApp %s, 24/7.</p></div></div>%s</div>'
            '<div class="hz" aria-hidden="true"></div></div>') % (g["img"], E(g["alt"]), E(g["h1"]), E(g["h1"]), phone, B.cta(g["msg"]))
    ans = ('<section class="soft"><div class="w about"><div><p class="qa"><strong>Quick answer:</strong> %s</p>'
           '<p class="fn">Updated %s by %s, a 24/7 car recovery and roadside assistance service in the UAE.</p></div></div></section>') % (E(g["answer"]), UPDATED, C.BRAND)
    secs = "".join('<section%s><div class="w guide"><h2>%s</h2>%s</div></section>' % (' class="soft"' if i % 2 else "", E(h), _body(b)) for i, (h, b) in enumerate(g["sections"]))
    mid = ('<section class="leadb"><div class="w"><h2>Stuck right now?</h2><p>Call <a href="tel:%s">%s</a> or send your location pin on WhatsApp. We tell you the next step and the price.</p>%s</div></section>') % (
        C.PHONE_E164, phone, B.cta(g["msg"]))
    rel = ('<section><div class="w cov1"><div class="head"><h2>Related help</h2></div><ul class="chips">%s%s</ul></div></section>') % (
        "".join('<li class="lnk"><a href="../../%s">%s</a></li>' % (h, E(t)) for t, h in g["related"]),
        "".join('<li><a href="../%s/">%s</a></li>' % (o["slug"], E(o["h1"])) for o in GUIDES if o is not g))
    faq = '<section class="soft" id="faq"><div class="w faq"><div class="head"><h2>Questions</h2></div>%s</div></section>' % B.faq_html([(E(q), E(a)) for q, a in faqs])
    article = {"@context": "https://schema.org", "@type": "Article", "headline": g["h1"], "description": g["desc"],
               "url": C.SITE_URL + path, "datePublished": UPDATED, "dateModified": UPDATED, "inLanguage": "en",
               "image": C.SITE_URL + "/images/%s.webp" % g["img"],
               "author": {"@id": C.SITE_URL + "/#business"}, "publisher": {"@id": C.SITE_URL + "/#business"},
               "mainEntityOfPage": C.SITE_URL + path}
    schema = [B.org_schema(), article, B.crumbs([("Home", "/"), ("Guides", "/guides/"), (g["h1"], path)]), B.faq_schema([(E(q), E(a)) for q, a in faqs])]
    body = (B.head(g["title"], g["desc"], path, 2, "og.jpg", schema) + B.header(2, "service") + '<main id="top">' + hero + ans + secs + mid + rel + faq +
            B.contact(g["msg"], "", "", "Need help with your car now?") + "</main>" + B.footer(2))
    return "guides/%s/index.html" % g["slug"], body


def hub(B):
    B._D = 1
    path = "/guides/"
    cards = "".join('<a class="sc loc" href="%s/"><img src="../images/%s.webp" alt="%s" width="1280" height="720" loading="lazy" decoding="async">'
                    '<div><h3>%s</h3><p>%s</p><span class="more">Read the guide &rarr;</span></div></a>' % (
                        g["slug"], g["img"], E(g["alt"]), E(g["h1"]), E(g["desc"]), ) for g in GUIDES)
    hero = ('<div class="hero lhero"><div class="hbg"><img class="hs on" src="../images/roadside-assistance-warning-triangle.webp" alt="Warning triangle behind a stopped car" width="1280" height="720" fetchpriority="high" decoding="async"><div class="ov"></div></div>'
            '<div class="w hbody"><nav class="crumb" aria-label="Breadcrumb"><a href="../">Home</a> / <span>Guides</span></nav>'
            '<div class="htxt"><div class="ht on"><h1 class="hh">Car breakdown and recovery guides for UAE drivers</h1>'
            '<p class="hp">Clear answers for when your car stops. Need help now? Call or WhatsApp %s.</p></div></div>%s</div><div class="hz" aria-hidden="true"></div></div>') % (
        B.local_phone(), B.cta("Hello CR247 UAE, I need help with my car."))
    sec = '<section id="services"><div class="w"><div class="grid g3">%s</div></div></section>' % cards
    title = "Car Breakdown & Recovery Guides for UAE Drivers | CR247"
    desc = "Answers for UAE drivers: what to do when your car breaks down, what car recovery costs, and how to deal with a dead battery in the heat."
    schema = [B.org_schema(), B.crumbs([("Home", "/"), ("Guides", path)])]
    body = (B.head(title, desc, path, 1, "og.jpg", schema) + B.header(1, "service") + '<main id="top">' + hero + sec +
            B.contact("Hello CR247 UAE, I need help with my car.") + "</main>" + B.footer(1))
    return "guides/index.html", body


def pages(B):
    return [hub(B)] + [guide_page(B, g) for g in GUIDES]
