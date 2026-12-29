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
    title = "ريكفري الإمارات ودبي 24 ساعة | رقم الريكفري %s" % phone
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
    body = (head + ar_header(p, "/", phone) + '<main id="top">' + hero + ar_lead_links(p) + about + services_block(p) + cover + steps_block() +
            faq_block(faqs) + contact_block(B, msg, phone) + "</main>" + ar_footer(B, p, msg, phone))
    return "ar/index.html", body


def ar_location(B, l):
    phone = B.local_phone()
    city = l["ar"]
    path = "/ar/%s/" % l["slug"]
    en_path = "/%s/" % l["slug"]
    msg = "مرحباً %s، أحتاج ريكفري في %s. (من الموقع العربي)" % (C.BRAND, city)
    title = "ونش %s 24 ساعة | ريكفري %s | %s" % (city, city, phone)  # Search Console: "ونش دبي 24 ساعة", "ونش الشارقة"
    desc = "ريكفري %s وسحب سيارات على مدار 24 ساعة: سطحة، ونش، أعطال وحوادث. اتصل أو واتساب %s وأرسل موقعك في %s." % (city, phone, city)
    faqs = faq_items(city)
    crumbs = B.crumbs([("الرئيسية", "/ar/"), ("ريكفري " + city, path)])
    head, p = ar_head(B, title, desc, path, en_path, [B.org_schema(), crumbs, B.faq_schema(faqs)], phone)
    hero = ('<div class="hero lhero"><div class="hbg"><img class="hs on" src="%simages/%s.webp" alt="ريكفري وسطحة في %s" width="1280" height="720" fetchpriority="high" decoding="async"><div class="ov"></div></div>'
            '<div class="w hbody"><nav class="crumb" aria-label="مسار التنقل"><a href="../">الرئيسية</a> / <span>ريكفري %s</span></nav>'
            '<div class="htxt"><div class="ht on"><h1 class="hh">ونش وريكفري %s 24 ساعة: سطحة وسحب سيارات</h1>'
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
            '<li><a href="../liwa-desert-car-recovery/">ريكفري ليوا</a></li><li><a href="../">ريكفري الإمارات</a></li></ul></div></section>') % others
    body = (head + ar_header(p, en_path, phone) + '<main id="top">' + hero + ar_lead_links(p, l["slug"]) + intro + services_block(p, city) + areas + steps_block() +
            faq_block(faqs, city) + near + contact_block(B, msg, phone, city) + "</main>" + ar_footer(B, p, msg, phone))
    return "ar/%s/index.html" % l["slug"], body


def pages(B):
    return [ar_home(B)] + [ar_location(B, l) for l in LOCATIONS]


# ============================================================
#  Arabic lead pages: breakdown recovery and roadside assistance in the 4
#  busiest emirates, plus Liwa. Twins of the English pages (hreflang).
# ============================================================
import intent_pages as IP

AR_ROADS = {
    "dubai": ["شارع الشيخ زايد (E11)", "شارع الخيل (E44)", "شارع الإمارات (E611)",
              "شارع الشيخ محمد بن زايد (E311)", "شارع الاتحاد", "شارع القدرة"],
    "abu-dhabi": ["طريق أبوظبي – دبي (E11)", "طريق أبوظبي – العين (E22)", "شارع الشيخ زايد بن سلطان",
                  "شارع الخليج العربي", "طريق مصفح (E30)", "شارع الشيخ محمد بن راشد"],
    "sharjah": ["شارع الاتحاد (E11)", "شارع الإمارات (E611)", "شارع الشيخ محمد بن زايد (E311)",
                "شارع الوحدة", "شارع الملك فيصل", "طريق الخان"],
    "ajman": ["شارع الشيخ محمد بن زايد (E311)", "شارع الإمارات (E611)", "شارع الشيخ خليفة بن زايد",
              "شارع الاتحاد", "كورنيش عجمان", "شارع الشيخ عمار بن حميد"],
}
AR_TO = {"dubai": "باتجاه أبوظبي أو باتجاه الشارقة", "abu-dhabi": "باتجاه دبي أو باتجاه العين",
         "sharjah": "باتجاه دبي أو باتجاه عجمان", "ajman": "باتجاه الشارقة أو باتجاه أم القيوين"}
LOCS = {l["slug"]: l for l in LOCATIONS}

# hreflang pairs for the lead pages and Liwa (English path -> Arabic path)
for _c in IP.CITIES:
    for _k in IP.KINDS:
        AR_MAP["/%s/" % IP.slug(_k, _c)] = "/ar/%s/" % IP.slug(_k, _c)
AR_MAP["/liwa-desert-car-recovery/"] = "/ar/liwa-desert-car-recovery/"


def ar_lead_links(p, loc_slug=None):
    """Arabic block of links to the Arabic breakdown / roadside pages."""
    if loc_slug:
        c = [c for c, d in IP.CITIES.items() if d["loc"] == loc_slug]
        if not c:
            return ""
        c = c[0]; n = LOCS[loc_slug]["ar"]
        return ('<section class="leadb"><div class="w"><h2>سيارتك معطلة في %s؟</h2><ul class="chips">'
                '<li class="lnk"><a href="%sar/%s/">ريكفري سيارات معطلة في %s</a></li>'
                '<li class="lnk"><a href="%sar/%s/">المساعدة على الطريق في %s</a></li></ul></div></section>') % (
            n, p, IP.slug("breakdown-recovery", c), n, p, IP.slug("roadside-assistance", c), n)
    bd = "".join('<li><a href="%sar/%s/">%s</a></li>' % (p, IP.slug("breakdown-recovery", c), LOCS[d["loc"]]["ar"]) for c, d in IP.CITIES.items())
    ra = "".join('<li><a href="%sar/%s/">%s</a></li>' % (p, IP.slug("roadside-assistance", c), LOCS[d["loc"]]["ar"]) for c, d in IP.CITIES.items())
    return ('<section class="leadb"><div class="w"><h2>سيارتك معطلة أو تحتاج مساعدة على الطريق؟</h2>'
            '<p><strong>ريكفري السيارات المعطلة في</strong></p><ul class="chips">%s</ul>'
            '<p><strong>المساعدة على الطريق في</strong></p><ul class="chips">%s</ul></div></section>') % (bd, ra)


def ar_lead_page(B, kind, city):
    d = IP.CITIES[city]; l = LOCS[d["loc"]]; n = l["ar"]
    phone = B.local_phone()
    sl = IP.slug(kind, city)
    path = "/ar/%s/" % sl
    en_path = "/%s/" % sl
    bd = kind == "breakdown-recovery"
    label = "ريكفري السيارات المعطلة" if bd else "المساعدة على الطريق"
    msg = ("مرحباً %s، سيارتي معطلة في %s وأحتاج ريكفري. (من الموقع العربي)" if bd else
           "مرحباً %s، أحتاج مساعدة على الطريق في %s. (من الموقع العربي)") % (C.BRAND, n)
    img = "roadside-assistance-highway-breakdown" if bd else "roadside-assistance-warning-triangle"
    if bd:
        title = "سيارة معطلة في %s؟ ريكفري 24 ساعة | %s" % (n, phone)
        desc = "سيارتك تعطلت في %s؟ ريكفري سيارات معطلة على مدار 24 ساعة بالسطحة، أو حل سريع في الموقع. اتصل أو واتساب %s وأرسل اللوكيشن." % (n, phone)
        h1 = "سيارتك معطلة في %s؟ ريكفري 24 ساعة" % n
        sub = "المحرك توقف، الحرارة ارتفعت أو السيارة لا تشتغل؟ اتصل أو أرسل موقعك على واتساب. نحل المشكلة في الموقع إن أمكن، أو ننقل السيارة بالسطحة إلى ورشتك."
    else:
        title = "المساعدة على الطريق %s 24 ساعة | %s | بطارية وإطار" % (n, phone)
        desc = "مساعدة على الطريق في %s على مدار 24 ساعة: شحن بطارية، تبديل إطار، فتح السيارة، وريكفري عند الحاجة. اتصل أو واتساب %s." % (n, phone)
        h1 = "المساعدة على الطريق في %s، 24 ساعة" % n
        sub = "بطارية فارغة، إطار مثقوب، المفتاح داخل السيارة أو السيارة لا تشتغل؟ اتصل أو أرسل موقعك على واتساب ونساعدك في مكانك، أو ننقل السيارة إذا لزم."
    faqs = ([("كم تكلفة ريكفري السيارة المعطلة في %s؟" % n,
              "السعر يعتمد على المسافة إلى الورشة، ونوع السيارة، ومكانها (طريق سريع أو موقف أو شارع جانبي)، وهل يمكن تحميلها بشكل عادي. أرسل موقعك والوجهة ونوع السيارة على واتساب ونعطيك السعر قبل أي حجز."),
             ("هل أكمل القيادة إلى الورشة؟", "إذا ارتفعت الحرارة أو فقدت السيارة قوتها أو خرج دخان أو صوت قوي، توقف. القيادة أكثر قد تحوّل إصلاحاً بسيطاً إلى إصلاح كبير."),
             ("هل تنقلون السيارة إلى الميكانيكي أو الوكالة التي أختارها؟", "نعم، أرسل لنا اسم الورشة أو الوكالة أو موقعها ونوصل السيارة إليها."),
             ("تعطلت سيارتي على %s، كيف أخبركم بمكاني؟" % AR_ROADS[city][0], "أرسل اللوكيشن على واتساب وأضف أقرب مخرج والاتجاه الذي كنت تسير فيه، وهذا يكفي ليجدك السائق."),
             ("هل تعملون ليلاً وفي العطل في %s؟" % n, "نعم، نستقبل الاتصالات ورسائل واتساب 24 ساعة طوال أيام الأسبوع، بما في ذلك العطل الرسمية.")] if bd else
            [("كم تكلفة المساعدة على الطريق في %s؟" % n, "تعتمد على المشكلة (بطارية، إطار، فتح السيارة) ومكانك والوقت. أخبرنا على واتساب ونعطيك السعر قبل أن نأتي."),
             ("هل يمكن شحن البطارية في موقف تحت الأرض؟", "غالباً نعم. أخبرنا باسم المبنى ورقم الطابق وأي حد للارتفاع لنحضر المعدات المناسبة."),
             ("عندي إطار مثقوب ولا يوجد إطار احتياطي، ماذا تفعلون؟", "نستطيع نقل السيارة بالسطحة إلى محل الإطارات أو ورشتك. أخبرنا بموقعك ومقاس الإطار إن كنت تعرفه."),
             ("ماذا لو لم يمكن إصلاح السيارة على الطريق؟", "عندها ننقلها بالسطحة إلى الورشة أو الوكالة أو العنوان الذي تختاره."),
             ("هل المساعدة على الطريق متوفرة 24 ساعة في %s؟" % n, "نعم، اتصل أو أرسل واتساب في أي وقت، ليلاً أو نهاراً، طوال أيام الأسبوع.")])
    crumbs = B.crumbs([("الرئيسية", "/ar/"), ("ريكفري " + n, "/ar/%s/" % l["slug"]), (label + " " + n, path)])
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "%s %s" % (label, n), "serviceType": label,
           "url": C.SITE_URL + path, "provider": {"@id": C.SITE_URL + "/#business"}, "areaServed": {"@type": "City", "name": n}, "description": desc}
    head, p = ar_head(B, title, desc, path, en_path, [B.org_schema(), svc, crumbs, B.faq_schema(faqs)], phone)
    hero = ('<div class="hero lhero"><div class="hbg"><img class="hs on" src="%simages/%s.webp" alt="سيارة متوقفة على كتف الطريق مع إشارات التحذير" width="1280" height="720" fetchpriority="high" decoding="async"><div class="ov"></div></div>'
            '<div class="w hbody"><nav class="crumb" aria-label="مسار التنقل"><a href="../">الرئيسية</a> / <a href="../%s/">ريكفري %s</a> / <span>%s</span></nav>'
            '<div class="htxt"><div class="ht on"><h1 class="hh">%s</h1><p class="hp">%s</p></div></div>%s'
            '<ul class="ticks"><li>%sفي أي مكان في %s</li><li>%sعلى مدار 24 ساعة</li><li>%sحل سريع أولاً، والسحب عند الحاجة</li><li>%sالسعر قبل الحجز</li></ul></div>'
            '<div class="hz" aria-hidden="true"></div></div>') % (p, img, l["slug"], n, label, E(h1), E(sub), ar_cta(B, msg), B.TICK, n, B.TICK, B.TICK, B.TICK)
    now = ('<section class="soft"><div class="w about"><div><h2>متوقف الآن؟ افعل هذا أولاً</h2>'
           '<p class="qa"><strong>باختصار:</strong> %s يقدم %s في %s على مدار 24 ساعة. اتصل أو أرسل واتساب على %s مع اللوكيشن ونوع السيارة وما حدث، ونخبرك بالخطوة التالية والسعر.</p>'
           '<ul class="tick"><li>شغّل إشارات التحذير فوراً، وإن أمكن انتقل إلى كتف الطريق أو أقصى اليمين.</li>'
           '<li>على الطريق السريع، أخرج الجميع من الجهة البعيدة عن السيارات وقفوا خلف الحاجز، لا أمام السيارة.</li>'
           '<li>ضع مثلث التحذير خلف السيارة بمسافة كافية إذا كان ذلك آمناً.</li>'
           '<li>أرسل لنا اللوكيشن على واتساب. على الطريق السريع أضف أقرب مخرج والاتجاه، مثلاً %s.</li>'
           '<li>إذا خرج بخار أو دخان، لا تفتح غطاء المحرك.</li></ul></div></div></section>') % (C.BRAND, label, n, ltr(phone), AR_TO[city])
    if bd:
        cards = [("مشاكل البطارية", "الحرارة تُتعب البطارية. صوت طقطقة أو عدم إضاءة الطبلون يعني غالباً بطارية فارغة، ويحلها شحن البطارية أو تبديلها."),
                 ("ارتفاع الحرارة", "ارتفاع مؤشر الحرارة أو خروج بخار يعني توقف فوراً. القيادة قد تتلف المحرك، لذلك ننقل السيارة بالسطحة إلى ورشتك."),
                 ("انفجار الإطار", "الطرق الحارة والسرعة العالية تُتعب الإطارات. نساعدك في تغيير الإطار، أو ننقل السيارة إذا تضررت العجلة."),
                 ("عطل في المحرك أو القير", "فقدان القوة أو أضواء تحذير أو قير لا يتعشق: ننقل السيارة إلى الميكانيكي أو الوكالة."),
                 ("أعطال كهربائية", "سيارة تنطفئ أثناء القيادة أو لا تدور؟ صف لنا ما حدث ونخبرك بالخطوة الصحيحة."),
                 ("المفتاح أو غير ذلك", "المفتاح داخل السيارة؟ نساعدك في فتحها. لست متأكداً من المشكلة؟ اتصل ونعرف السبب معاً.")]
        what_h = "ريكفري السيارات المعطلة في %s: إصلاح أم سحب؟" % n
        what_p = "أخبرنا ماذا فعلت السيارة قبل أن تتوقف. إذا كان الحل السريع ممكناً فهو غالباً الأوفر، وإلا ننقلها بالسطحة."
    else:
        cards = [("شحن البطارية", "السيارة لا تشتغل في الموقف أو أمام البيت؟ شحن البطارية غالباً يحل المشكلة خلال دقائق من وصولنا."),
                 ("الإطار المثقوب", "نساعدك في تركيب الإطار الاحتياطي، أو ننقل السيارة إلى محل الإطارات إذا لم يوجد احتياطي."),
                 ("فتح السيارة", "المفتاح داخل السيارة؟ أخبرنا بموقعك وموديل السيارة ونساعدك في الدخول إليها."),
                 ("تبديل البطارية", "إذا انتهت البطارية نستبدلها في موقعك عندما يكون ذلك ممكناً، أو في الورشة."),
                 ("ريكفري عند الحاجة", "إذا لم يمكن إصلاح المشكلة على الطريق، ننقل السيارة بالسطحة إلى ورشتك."),
                 ("لست متأكداً من المشكلة؟", "صف لنا ما تفعله السيارة أو أرسل فيديو قصير على واتساب ونخبرك بالخطوة التالية.")]
        what_h = "خدمات المساعدة على الطريق في %s" % n
        what_p = "أغلب التوقفات على الطريق مشاكل بسيطة. نجرب الحل السريع أولاً، ولا ننقل السيارة إلا إذا لم يمكن إصلاحها في مكانها."
    what = ('<section id="services"><div class="w"><div class="head"><h2>%s</h2><p>%s</p></div><div class="grid g3 lcards">%s</div></div></section>') % (
        E(what_h), E(what_p), "".join('<div class="step"><h3>%s</h3><p>%s</p></div>' % (E(t), E(x)) for t, x in cards))
    roads = ('<section class="soft" id="areas"><div class="w cov1"><div class="head"><h2>أين نساعد في %s</h2>'
             '<p>الطرق السريعة والرئيسية والمناطق السكنية والمواقف. نؤكد التوفر لموقعك بالتحديد عند التواصل.</p></div>'
             '<h3>الطرق الرئيسية</h3><ul class="chips">%s</ul><h3 style="margin-top:22px">المناطق</h3><ul class="chips">%s</ul>'
             '<p style="margin-top:18px"><a href="../%s/">كل خدمات الريكفري في %s &larr;</a></p></div></section>') % (
        n, "".join("<li>%s</li>" % E(r) for r in AR_ROADS[city]), "".join("<li>%s</li>" % E(a[1]) for a in l["areas"][:14] if a[1]), l["slug"], n)
    other = "roadside-assistance" if bd else "breakdown-recovery"
    olabel = "المساعدة على الطريق" if bd else "ريكفري السيارات المعطلة"
    near = ('<section><div class="w cov1"><div class="head"><h2>%s في إمارات أخرى</h2></div><ul class="chips">%s'
            '<li class="lnk"><a href="../%s/">%s في %s</a></li><li><a href="%s%s/" hreflang="en" lang="en">English page</a></li></ul></div></section>') % (
        label, "".join('<li><a href="../%s/">%s %s</a></li>' % (IP.slug(kind, c), label, LOCS[dd["loc"]]["ar"]) for c, dd in IP.CITIES.items() if c != city),
        IP.slug(other, city), olabel, n, p, sl)
    body = (head + ar_header(p, en_path, phone) + '<main id="top">' + hero + now + what + roads + faq_block(faqs, n) +
            near + contact_block(B, msg, phone, n) + "</main>" + ar_footer(B, p, msg, phone))
    return "ar/%s/index.html" % sl, body


def ar_liwa(B):
    phone = B.local_phone()
    path = "/ar/liwa-desert-car-recovery/"
    en_path = "/liwa-desert-car-recovery/"
    msg = "مرحباً %s، أحتاج ريكفري في ليوا. (من الموقع العربي)" % C.BRAND
    title = "ريكفري ليوا 24 ساعة | %s | سحب سيارات من الرمال" % phone
    desc = "ريكفري ليوا وسحب سيارات الدفع الرباعي من الرمال، سحب السيارات المعطلة والمساعدة على الطريق في ليوا. اتصل أو واتساب %s وأرسل اللوكيشن." % phone
    faqs = [("هل تقدمون ريكفري في صحراء ليوا وقرب تل مرعب؟", "نعم، أرسل اللوكيشن وأقرب معلم ونؤكد خطة الإنقاذ ووقت الوصول المتوقع عند التواصل."),
            ("سيارتي غرزت في الرمل، ماذا أفعل؟", "لا تستمر في الضغط على البنزين لأن العجلات تغرز أكثر. ابقَ مع السيارة، احتفظ بالماء وهاتف مشحون، وأرسل لنا اللوكيشن."),
            ("كم تكلفة ريكفري ليوا؟", "السعر يعتمد على مكان السيارة ومدى غرزها في الرمل ونوعها والوجهة. أرسل التفاصيل على واتساب ونعطيك السعر قبل البدء."),
            ("هل تنقلون السيارة من ليوا إلى أبوظبي أو دبي؟", "نعم، إذا لم يمكن قيادة السيارة ننقلها بالسطحة إلى الورشة أو العنوان الذي تختاره.")]
    crumbs = B.crumbs([("الرئيسية", "/ar/"), ("ريكفري أبوظبي", "/ar/car-recovery-abu-dhabi/"), ("ريكفري ليوا", path)])
    head, p = ar_head(B, title, desc, path, en_path, [B.org_schema(), crumbs, B.faq_schema(faqs)], phone)
    hero = ('<div class="hero lhero"><div class="hbg"><img class="hs on" src="%simages/liwa-4x4-winch-recovery.webp" alt="فني ريكفري يربط حبل السحب بسيارة دفع رباعي غارزة في الرمل" width="1280" height="720" fetchpriority="high" decoding="async"><div class="ov"></div></div>'
            '<div class="w hbody"><nav class="crumb" aria-label="مسار التنقل"><a href="../">الرئيسية</a> / <a href="../car-recovery-abu-dhabi/">ريكفري أبوظبي</a> / <span>ريكفري ليوا</span></nav>'
            '<div class="htxt"><div class="ht on"><h1 class="hh">ريكفري ليوا: سحب سيارات الدفع الرباعي من الرمال 24 ساعة</h1>'
            '<p class="hp">سيارتك غرزت في الرمل أو تعطلت على طريق في ليوا؟ اتصل أو أرسل اللوكيشن على واتساب ونرتب الإنقاذ.</p></div></div>%s'
            '<ul class="ticks"><li>%sإنقاذ سيارات الدفع الرباعي</li><li>%sسحب السيارات المعطلة</li><li>%sسحب الدراجات النارية</li><li>%sالسعر قبل البدء</li></ul></div>'
            '<div class="hz" aria-hidden="true"></div></div>') % (p, ar_cta(B, msg), B.TICK, B.TICK, B.TICK, B.TICK)
    intro = ('<section class="soft"><div class="w about"><div><h2>ريكفري في صحراء ليوا</h2>'
             '<p class="qa"><strong>باختصار:</strong> %s يقدم ريكفري سيارات الدفع الرباعي في الصحراء، وسحب السيارات المعطلة، والمساعدة على الطريق، وسحب الدراجات النارية في ليوا. اتصل أو أرسل واتساب على %s مع اللوكيشن ونؤكد لك الخطة.</p>'
             '<p>ليوا على حافة الربع الخالي، حيث الرمال الناعمة والكثبان العالية والمسافات الطويلة بين الطرق تجعل الإنقاذ مختلفاً عن أعطال المدينة. السيارة التي تغرز على منحدر كثيب تحتاج المعدات المناسبة لإخراجها.</p>'
             '<p>أرسل لنا اللوكيشن ونوع السيارة وموديلها ومدى غرز العجلات في الرمل، والصورة تساعد. نؤكد معك خطة الإنقاذ: سحب بالونش أو الحبل إلى أرض صلبة، وإذا لم يمكن قيادة السيارة ننقلها على الشاحنة.</p>'
             '<h3>إذا علقت في الرمل</h3><ul class="tick"><li>لا تستمر في الضغط على البنزين، فالعجلات تغرز أكثر.</li><li>ابقَ مع السيارة ولا تمشِ بعيداً في الحر.</li>'
             '<li>احتفظ بمياه الشرب وهاتف مشحون.</li><li>أرسل اللوكيشن وأقرب معلم على واتساب.</li></ul></div></div></section>') % (C.BRAND, ltr(phone))
    body = (head + ar_header(p, en_path, phone) + '<main id="top">' + hero + intro + steps_block() + faq_block(faqs, "ليوا") +
            contact_block(B, msg, phone, "ليوا") + "</main>" + ar_footer(B, p, msg, phone))
    return "ar/liwa-desert-car-recovery/index.html", body


_orig_pages = pages


def pages(B):
    return _orig_pages(B) + [ar_lead_page(B, k, c) for c in IP.CITIES for k in IP.KINDS] + [ar_liwa(B)]
