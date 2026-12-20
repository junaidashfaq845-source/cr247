# ============================================================
#  Arabic pages (/ar/): Arabic homepage + one page per emirate.
#  Built by build.py. Each page is linked to its English twin with hreflang.
#  Wording rule: no prices, arrival times or claims we cannot prove.
# ============================================================
import json
from html import escape as E
import config as C
from data import LOCATIONS, SERVICES

AR_SLUGS = [l["slug"] for l in LOCATIONS]

# English path -> Arabic path (used for hreflang on both sides)
AR_MAP = {"/": "/ar/"}
AR_MAP.update({"/%s/" % s: "/ar/%s/" % s for s in AR_SLUGS})

# short Arabic description for each service card
AR_DESC = {
    "emergency-car-recovery": "تعطلت سيارتك ليلاً أو في ساعة متأخرة؟ اتصل أو أرسل موقعك على واتساب.",
    "vehicle-towing": "نسحب السيارة التي لا يمكن قيادتها من مكان توقفها إلى العنوان الذي تختاره.",
    "breakdown-recovery": "عطل في المحرك أو السيارة لا تشتغل؟ ننقلها بأمان حتى لا تبقى على جانب الطريق.",
    "accident-recovery": "نحمّل السيارة المتضررة بعناية وننقلها إلى ورشتك أو الورشة المعتمدة من التأمين.",
    "flatbed-towing": "العجلات الأربع فوق السطحة، مما يحمي ناقل الحركة والإطارات والهيكل.",
    "luxury-car-transport": "نقل السيارات الفاخرة مع تثبيت محكم من نقطة الاستلام حتى التسليم.",
    "sports-exotic-car-transport": "السيارات الرياضية والمنخفضة تُنقل على سطحة ولا تُسحب على عجلاتها.",
    "suv-4x4-recovery": "سيارات الدفع الرباعي الثقيلة تحتاج المعدات المناسبة. أخبرنا بالموديل ونجهز الشاحنة.",
    "recovery-to-garage": "السيارة تحتاج إصلاحاً ولا يمكن قيادتها؟ ننقلها مباشرة إلى الورشة التي تختارها.",
    "recovery-to-mechanic": "تفضّل الميكانيكي الخاص بك؟ نوصل السيارة إليه.",
    "recovery-to-dealership": "صيانة أو ضمان في الوكالة؟ ننقل سيارتك إليها بأمان.",
    "desert-off-road-recovery": "علقت في الرمل أو أرض رخوة؟ نخرج السيارة بالونش إلى أرض صلبة.",
    "winching-services": "ونش للسيارات التي لا يمكن قيادتها أو تحميلها بالطريقة العادية.",
    "commercial-vehicle-towing": "نقل الفانات والمركبات التجارية الخفيفة لتعود أعمالك إلى الطريق.",
    "motorcycle-recovery": "تُثبَّت الدراجة بأحزمة على السطحة وتُنقل إلى المكان المطلوب.",
    "battery-jump-start": "البطارية فارغة؟ نساعدك على تشغيل السيارة في موقعك.",
    "battery-replacement": "بطارية ضعيفة أو تالفة؟ فحص وتبديل في الورشة أو في موقعك.",
    "flat-tyre-assistance": "إطار مثقوب؟ نساعدك في تغييره أو ننقل السيارة إلى الورشة.",
    "tyre-replacement": "إطارات جديدة بالمقاس المناسب لسيارتك، في الورشة أو في موقعك.",
    "car-lockout-service": "المفتاح داخل السيارة؟ أخبرنا بموقعك وموديل السيارة ونساعدك.",
    "roadside-assistance": "مساعدة عملية على الطريق عند توقف سيارتك، من السلامة إلى الخطوة التالية.",
}
AR_CARDS = ["emergency-car-recovery", "vehicle-towing", "breakdown-recovery", "accident-recovery", "flatbed-towing",
            "luxury-car-transport", "suv-4x4-recovery", "desert-off-road-recovery", "recovery-to-garage",
            "motorcycle-recovery", "car-lockout-service", "roadside-assistance"]
BY = {s[0]: s for s in SERVICES}

PH = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1z"/></svg>'


def ltr(t):
    return '<bdi dir="ltr">%s</bdi>' % t


def faq_items(city=""):
    w = (" في " + city) if city else " في الإمارات"
    return [
        ("كم تكلفة الريكفري%s؟" % w,
         "السعر يعتمد على المسافة من نقطة الاستلام إلى التسليم، ونوع السيارة وحجمها، ومكانها (طريق أو موقف أو رمل)، وهل تحتاج إلى ونش. أرسل موقعك والوجهة ونوع السيارة على واتساب ونرد عليك بالسعر قبل أي حجز."),
        ("هل خدمة الريكفري%s متوفرة 24 ساعة؟" % w,
         "نعم، نستقبل الاتصالات ورسائل واتساب ليلاً ونهاراً طوال أيام الأسبوع، ونؤكد التوفر لموقعك عند التواصل."),
        ("ماذا أرسل لكم على واتساب؟",
         "أرسل موقعك (اللوكيشن)، ونوع السيارة وموديلها، والمكان الذي تريد نقلها إليه، وصورة للمشكلة إن أمكن."),
        ("هل تنقلون السيارات بين الإمارات؟",
         "نعم، أخبرنا بنقطة الاستلام والوجهة في أي إمارة ونرتب السطحة المناسبة."),
        ("ما أنواع المركبات التي تنقلونها؟",
         "السيارات الصغيرة، وسيارات الدفع الرباعي، والسيارات الفاخرة والرياضية، والفانات والمركبات التجارية الخفيفة، والدراجات النارية."),
    ]


def ar_head(B, title, desc, path, en_path, schema, phone):
    url = C.SITE_URL + path
    gtm = gtm_ns = ""
    if C.GTM_ID:
        gtm = ("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
               "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
               "j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})"
               "(window,document,'script','dataLayer','%s');</script>" % C.GTM_ID)
        gtm_ns = '<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=%s" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>' % C.GTM_ID
    webpage = {"@context": "https://schema.org", "@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title,
               "description": desc, "inLanguage": "ar", "isPartOf": {"@id": C.SITE_URL + "/#website"},
               "about": {"@id": C.SITE_URL + "/#business"}, "dateModified": B.TODAY}
    ld = "".join('<script type="application/ld+json">%s</script>' % json.dumps(s, ensure_ascii=False, separators=(",", ":")) for s in list(schema) + [webpage])
    p = "../" * path.strip("/").count("/") + "../"
    h = ['<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n<meta charset="utf-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">', gtm,
         "<title>%s</title>" % E(title),
         '<meta name="description" content="%s">' % E(desc),
         '<meta name="robots" content="index,follow,max-image-preview:large">',
         '<link rel="canonical" href="%s">' % url,
         '<link rel="alternate" hreflang="ar-AE" href="%s">' % url,
         '<link rel="alternate" hreflang="en-AE" href="%s%s">' % (C.SITE_URL, en_path),
         '<link rel="alternate" hreflang="x-default" href="%s%s">' % (C.SITE_URL, en_path),
         '<link rel="icon" type="image/png" href="%sfavicon.png">' % p,
         '<meta property="og:type" content="website"><meta property="og:site_name" content="%s">' % C.BRAND,
         '<meta property="og:title" content="%s"><meta property="og:description" content="%s">' % (E(title), E(desc)),
         '<meta property="og:url" content="%s"><meta property="og:locale" content="ar_AE"><meta property="og:locale:alternate" content="en_AE">' % url,
         '<meta property="og:image" content="%s/images/og.jpg">' % C.SITE_URL,
         '<meta name="theme-color" content="#050505">',
         '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
         '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Arabic:wght@400;600;700;800&display=swap" rel="stylesheet">',
         '<link rel="stylesheet" href="%sassets/style.css?v=%s">' % (p, B.CSS_VERSION), ld, "</head>\n<body>", gtm_ns]
    return "\n".join(x for x in h if x), p


def ar_header(p, en_path, phone):
    return ('<a class="skip" href="#top">انتقل إلى المحتوى</a><header><div class="w nav">'
            '<a href="%sar/" aria-label="%s الصفحة الرئيسية"><img src="%simages/logo-small.webp" alt="شعار %s، ريكفري وسحب سيارات في الإمارات" width="162" height="54"></a>'
            '<nav id="mainnav" aria-label="القائمة"><a href="%sar/">الرئيسية</a><a href="#services">الخدمات</a><a href="#areas">المناطق</a><a href="#contact">اتصل بنا</a>'
            '<a href="%s" hreflang="en" lang="en">English</a></nav>'
            '<a class="btn b1 tel" href="tel:%s">%s<span>اتصل</span> %s</a>'
            '<button class="menu" id="menu" type="button" aria-label="فتح القائمة" aria-expanded="false" aria-controls="mainnav"><i></i><i></i><i></i></button></div></header>') % (
        p, C.BRAND, p, C.BRAND, p, (p + en_path.lstrip("/")) or "./", C.PHONE_E164, PH, ltr(phone))


def ar_cta(B, msg):
    return ('<div class="cta"><a class="btn b1" href="tel:%s">%sاتصل الآن</a>'
            '<a class="btn b2" href="%s" target="_blank" rel="noopener">%sأرسل موقعك على واتساب</a></div>') % (
        C.PHONE_E164, PH, B.wa_link(msg), B.WA)


def ar_footer(B, p, msg, phone):
    locs = "".join('<li><a href="%sar/%s/">ريكفري %s</a></li>' % (p, l["slug"], l["ar"]) for l in LOCATIONS)
    credit = 'تصميم <a href="%s" target="_blank" rel="noopener">%s</a>' % (C.CREDIT_URL, C.CREDIT_NAME) if C.CREDIT_URL else ""
    return ('<footer><div class="w fg"><div class="f0"><img src="%simages/logo-small.webp" alt="شعار %s" width="234" height="78" loading="lazy">'
            '<p>ريكفري وسحب سيارات ومساعدة على الطريق في جميع الإمارات على مدار 24 ساعة.</p>'
            '<div class="fcta"><a class="btn b1" href="tel:%s">%sاتصل الآن</a><a class="btn b2" href="%s" target="_blank" rel="noopener">%sواتساب</a></div></div>'
            '<div><h3>ريكفري في</h3><ul>%s</ul></div>'
            '<div><h3>تواصل معنا</h3><ul class="ci"><li><a href="tel:%s">%s</a></li><li><a href="%s" target="_blank" rel="noopener">واتساب</a></li>'
            '<li><a href="mailto:%s">%s</a></li><li><a href="%s" hreflang="en" lang="en">English website</a></li></ul></div></div>'
            '<div class="w copy"><span>&copy; %s %s</span><span class="credit">%s</span></div></footer>'
            '<div class="fab"><a class="fb wa" href="%s" target="_blank" rel="noopener" aria-label="تواصل عبر واتساب" title="واتساب">%s</a>'
            '<a class="fb cl" href="tel:%s" aria-label="اتصل %s" title="اتصل">%s</a></div>'
            '<script src="%sassets/app.js?v=%s" defer></script></body></html>') % (
        p, C.BRAND, C.PHONE_E164, PH, B.wa_link(msg), B.WA, locs, C.PHONE_E164, ltr(phone), B.wa_link(msg), C.EMAIL, ltr(C.EMAIL), p or "./",
        B.datetime.date.today().year, C.BRAND, credit, B.wa_link(msg), B.WA, C.PHONE_E164, phone, PH, p, B.APPJS_VERSION)


def services_block(p, city=""):
    w = (" في " + city) if city else ""
    cards = "".join(
        '<article class="sc"><img src="%simages/%s.webp" alt="%s" width="1280" height="720" loading="lazy" decoding="async">'
        '<div><h3>%s%s</h3><p>%s</p><a class="more" href="%sservices/%s/" hreflang="en">التفاصيل (بالإنجليزية) &larr;</a></div></article>' % (
            p, BY[s][4], E(BY[s][2]), E(BY[s][2]), w, E(AR_DESC[s]), p, s) for s in AR_CARDS)
    return ('<section id="services"><div class="w"><div class="head"><h2>خدمات الريكفري والسحب%s</h2>'
            '<p>من الإنقاذ الطارئ إلى نقل السيارات الفاخرة، أخبرنا بما حدث ونرسل المعدات المناسبة.</p></div>'
            '<div class="grid g3">%s</div></div></section>') % (w or " في الإمارات", cards)


def steps_block():
    return ('<section id="process" class="soft"><div class="w"><div class="head"><h2>كيف تطلب الريكفري</h2><p>ثلاث خطوات من أول اتصال حتى تسليم السيارة.</p></div>'
            '<div class="grid g3 steps"><div class="step"><h3>اتصل أو أرسل واتساب</h3><p>أرسل موقعك ونوع السيارة والمكان الذي تريد نقلها إليه.</p></div>'
            '<div class="step"><h3>نرتب السطحة</h3><p>نؤكد التفاصيل والسعر ونرسل الشاحنة المناسبة لسيارتك.</p></div>'
            '<div class="step"><h3>تحميل وتسليم آمن</h3><p>تُثبَّت السيارة على السطحة وتُسلَّم إلى العنوان الذي تختاره.</p></div></div></div></section>')


def contact_block(B, msg, phone, city=""):
    return ('<section class="contact" id="contact"><div class="w"><div><h2>تحتاج ريكفري%s الآن؟</h2>'
            '<p>اتصل للحصول على أسرع رد، أو أرسل موقعك على واتساب ونرد عليك بالسعر.</p>'
            '<a class="big" href="tel:%s">%s</a><p>الهاتف وواتساب على مدار 24 ساعة</p>%s</div>'
            '<div class="cside"><h3>ماذا ترسل لنا</h3><ul class="tick"><li>موقعك (اللوكيشن) على واتساب</li><li>نوع السيارة وموديلها</li>'
            '<li>المكان الذي تريد نقلها إليه</li><li>صورة للمشكلة إن أمكن</li></ul></div></div></section>') % (
        (" في " + city) if city else "", C.PHONE_E164, ltr(phone), ar_cta(B, msg))


def faq_block(items, city=""):
    return '<section class="soft" id="faq"><div class="w faq"><div class="head"><h2>أسئلة شائعة عن الريكفري%s</h2></div>%s</div></section>' % (
        (" في " + city) if city else "", "".join("<details><summary>%s</summary><p>%s</p></details>" % (E(q), E(a)) for q, a in items))


def ar_home(B):
    phone = B.local_phone()
    msg = "مرحباً %s، أحتاج ريكفري في الإمارات. (من الموقع العربي)" % C.BRAND
    title = "ريكفري الإمارات 24 ساعة | %s | سطحة وسحب سيارات" % phone
    desc = "ريكفري وسحب سيارات في جميع الإمارات على مدار 24 ساعة: سطحة، ونش، حوادث وأعطال ونقل سيارات فاخرة. اتصل أو واتساب %s وأرسل موقعك." % phone
    faqs = faq_items()
    head, p = ar_head(B, title, desc, "/ar/", "/", [B.org_schema(), B.faq_schema(faqs)], phone)
    hero = ('<div class="hero lhero"><div class="hbg"><img class="hs on" src="%simages/sedan-flatbed-towing-sunset.webp" alt="سطحة تنقل سيارة عند الغروب" width="1280" height="720" fetchpriority="high" decoding="async"><div class="ov"></div></div>'
            '<div class="w hbody"><div class="htxt"><div class="ht on"><h1 class="hh">ريكفري وسحب سيارات في الإمارات 24 ساعة</h1>'
            '<p class="hp">سيارتك تعطلت أو علقت في أي مكان في الإمارات؟ اتصل أو أرسل موقعك على واتساب ونرتب لك السطحة.</p></div></div>%s'
            '<ul class="ticks"><li>%sجميع الإمارات</li><li>%sعلى مدار 24 ساعة، 7 أيام</li><li>%sسطحات بدون سحب على العجلات</li><li>%sالسعر قبل الحجز</li></ul></div>'
            '<div class="hz" aria-hidden="true"></div></div>') % (p, ar_cta(B, msg), B.TICK, B.TICK, B.TICK, B.TICK)
    about = ('<section class="soft" id="about"><div class="w about"><div><h2>عن %s</h2>'
             '<p class="qa"><strong>باختصار:</strong> %s خدمة ريكفري وسحب سيارات ومساعدة على الطريق في الإمارات. اتصل أو أرسل واتساب على %s مع موقعك والوجهة لتحصل على السعر.</p>'
             '<p>عندما تتعطل سيارتك أو تتعرض لحادث أو لا تشتغل، أرسل لنا موقعك والمكان الذي تريد نقلها إليه، ونرتب سطحة مناسبة لنوع سيارتك.</p>'
             '<p>نعمل في دبي وأبوظبي والشارقة وعجمان ورأس الخيمة والفجيرة وأم القيوين والعين، ونؤكد التوفر لموقعك بالتحديد عند التواصل.</p></div></div></section>') % (
        C.BRAND, C.BRAND, ltr(phone))
    areas = "".join('<a class="sc loc" href="%s/"><img src="%simages/%s.webp" alt="ريكفري %s" width="1280" height="720" loading="lazy" decoding="async">'
                    '<div><h3>ريكفري %s</h3><p>سطحة وسحب سيارات ومساعدة على الطريق في %s.</p><span class="more">مناطق %s &larr;</span></div></a>' % (
                        l["slug"], p, l["img"], l["ar"], l["ar"], l["ar"], l["ar"]) for l in LOCATIONS)
    cover = ('<section id="areas"><div class="w"><div class="head"><h2>ريكفري في جميع الإمارات</h2>'
             '<p>اختر إمارتك لترى المناطق التي نخدمها. تحتاج نقل سيارة بين إمارتين؟ أخبرنا بنقطة الاستلام والوجهة.</p></div>'
             '<div class="grid g3">%s</div></div></section>') % areas
    body = (head + ar_header(p, "/", phone) + '<main id="top">' + hero + about + services_block(p) + cover + steps_block() +
            faq_block(faqs) + contact_block(B, msg, phone) + "</main>" + ar_footer(B, p, msg, phone))
    return "ar/index.html", body


def ar_location(B, l):
    phone = B.local_phone()
    city = l["ar"]
    path = "/ar/%s/" % l["slug"]
    en_path = "/%s/" % l["slug"]
    msg = "مرحباً %s، أحتاج ريكفري في %s. (من الموقع العربي)" % (C.BRAND, city)
    title = "ريكفري %s 24 ساعة | %s | ونش وسطحة %s" % (city, phone, city)  # people search "ونش <city>"
    desc = "ريكفري %s وسحب سيارات على مدار 24 ساعة: سطحة، ونش، أعطال وحوادث. اتصل أو واتساب %s وأرسل موقعك في %s." % (city, phone, city)
    faqs = faq_items(city)
    crumbs = B.crumbs([("الرئيسية", "/ar/"), ("ريكفري " + city, path)])
    head, p = ar_head(B, title, desc, path, en_path, [B.org_schema(), crumbs, B.faq_schema(faqs)], phone)
    hero = ('<div class="hero lhero"><div class="hbg"><img class="hs on" src="%simages/%s.webp" alt="ريكفري وسطحة في %s" width="1280" height="720" fetchpriority="high" decoding="async"><div class="ov"></div></div>'
            '<div class="w hbody"><nav class="crumb" aria-label="مسار التنقل"><a href="../">الرئيسية</a> / <span>ريكفري %s</span></nav>'
            '<div class="htxt"><div class="ht on"><h1 class="hh">ريكفري %s 24 ساعة: ونش وسطحة وسحب سيارات</h1>'
            '<p class="hp">تعطلت سيارتك في %s؟ اتصل أو أرسل موقعك على واتساب ونرتب سطحة إلى المكان الذي تختاره.</p></div></div>%s'
            '<ul class="ticks"><li>%sريكفري في %s</li><li>%sعلى مدار 24 ساعة</li><li>%sسطحات بدون سحب على العجلات</li><li>%sالسعر قبل الحجز</li></ul></div>'
            '<div class="hz" aria-hidden="true"></div></div>') % (p, l["img"], city, city, city, city, ar_cta(B, msg), B.TICK, city, B.TICK, B.TICK, B.TICK)
    area_names = [a[1] for a in l["areas"] if a[1]]
    intro = ('<section class="soft"><div class="w about"><div><h2>ريكفري وسحب سيارات في %s</h2>'
             '<p class="qa"><strong>باختصار:</strong> %s يوفر ريكفري بالسطحة وسحب سيارات ومساعدة على الطريق في %s. اتصل أو أرسل واتساب على %s مع موقعك والوجهة لتحصل على السعر.</p>'
             '<p>سواء تعطلت سيارتك على الطريق السريع أو في موقف أو داخل منطقة سكنية في %s، أرسل لنا اللوكيشن ونوع السيارة والمكان الذي تريد نقلها إليه: ورشة، وكالة أو منزل.</p>'
             '<p>ننقل السيارات الصغيرة وسيارات الدفع الرباعي والسيارات الفاخرة والدراجات النارية، ونؤكد التوفر لموقعك بالتحديد عند التواصل.</p></div></div></section>') % (
        city, C.BRAND, city, ltr(phone), city)
    areas = ('<section id="areas"><div class="w cov1"><div class="head"><h2>مناطق الريكفري في %s</h2>'
             '<p>من المناطق التي نخدمها في %s. منطقتك غير موجودة؟ أرسل موقعك ونؤكد لك.</p></div><ul class="chips">%s</ul></div></section>') % (
        city, city, "".join("<li>%s</li>" % E(a) for a in area_names))
    others = "".join('<li><a href="../%s/">ريكفري %s</a></li>' % (o["slug"], o["ar"]) for o in LOCATIONS if o is not l)
    near = ('<section><div class="w cov1"><div class="head"><h2>إمارات أخرى نخدمها</h2></div><ul class="chips">%s'
            '<li><a href="../">ريكفري الإمارات</a></li></ul></div></section>') % others
    body = (head + ar_header(p, en_path, phone) + '<main id="top">' + hero + intro + services_block(p, city) + areas + steps_block() +
            faq_block(faqs, city) + near + contact_block(B, msg, phone, city) + "</main>" + ar_footer(B, p, msg, phone))
    return "ar/%s/index.html" % l["slug"], body


def pages(B):
    return [ar_home(B)] + [ar_location(B, l) for l in LOCATIONS]
