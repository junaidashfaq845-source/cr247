# ============================================================
#  CR247 UAE - EDIT THIS FILE, then run: python3 build.py
# ============================================================
SITE_URL   = "https://www.cr247uae.com"   # must match the host Vercel serves (cr247uae.com redirects to www)
BRAND      = "CR247 UAE"
BRAND_AR   = "سي آر 247 الإمارات"

# --- Contact details (replace these placeholders when contact details are ready) ---
PHONE_E164    = ""
PHONE_DISPLAY = "[Phone number]"
WHATSAPP_NUM  = ""
EMAIL         = ""
CONTACT_CONFIRMED = False

# --- Analytics (leave empty until you have the IDs) ---
GTM_ID = ""          # e.g. "GTM-XXXXXXX"
GA4_ID = ""          # e.g. "G-XXXXXXXXXX" (only if you do not use GTM for GA4)

# --- Footer credit: "Designed & developed by ..." ---
CREDIT_NAME     = "Agency name placeholder"
CREDIT_URL      = ""
CREDIT_WHATSAPP = ""     # the agency WhatsApp number, digits only, e.g. "923001234567" (leave empty to hide)

# --- Liwa landing page: festival info (edit after each edition; dates from public announcements, check the official site) ---
LIWA_FESTIVAL_NAME      = "Liwa International Festival"
LIWA_FESTIVAL_SEASON    = "2026-2027"
LIWA_FESTIVAL_DATES     = "11 December 2026 to 2 January 2027"
LIWA_CHAMPIONSHIP_NAME  = "Tal Moreeb Car Championship finale"
LIWA_CHAMPIONSHIP_DATES = "30 December 2026 to 2 January 2027"
LIWA_FESTIVAL_URL       = "https://liwainternationalfestival.ae"


# ============================================================
#  site-config.json (edited by the /admin/ panel) overrides the values above.
#  Every value is validated here again, so a bad entry can never break the build.
# ============================================================
import json as _json, os as _os, re as _re

_SC = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "site-config.json")
_digits = lambda s: _re.sub(r"\D", "", s or "")
_phone_ok = lambda s: bool(_re.fullmatch(r"\+\d{1,3}[\d ]{6,16}", s or "")) and 9 <= len(_digits(s)) <= 15
_text_ok = lambda s, n=120: bool(s) and len(s) <= n and bool(_re.fullmatch(r"[\w &.,'()\u2019:/-]+", s))
_url_ok = lambda s: bool(_re.fullmatch(r"https://[A-Za-z0-9.-]+(/[A-Za-z0-9._~/?=&%#-]*)?", s or ""))

if _os.path.exists(_SC):
    try:
        _c = _json.load(open(_SC, encoding="utf-8"))
    except Exception:
        _c = {}
    if _phone_ok(_c.get("phone")):
        PHONE_DISPLAY = _c["phone"].strip()
        PHONE_E164 = "+" + _digits(PHONE_DISPLAY)
        WHATSAPP_NUM = _digits(PHONE_DISPLAY)
    if _phone_ok(_c.get("whatsapp")):
        WHATSAPP_NUM = _digits(_c["whatsapp"])
    if _re.fullmatch(r"[^\s@<>\"']+@[^\s@<>\"']+\.[^\s@<>\"']+", _c.get("email") or "") and len(_c["email"]) <= 100:
        EMAIL = _c["email"].strip()
    GTM_ID = _c["gtm_id"] if _re.fullmatch(r"GTM-[A-Z0-9]{4,12}", _c.get("gtm_id") or "") else ""
    GA4_ID = _c["ga4_id"] if _re.fullmatch(r"G-[A-Z0-9]{6,14}", _c.get("ga4_id") or "") else ""
    if _text_ok(_c.get("credit_name"), 60):
        CREDIT_NAME = _c["credit_name"].strip()
    CREDIT_URL = _c["credit_url"] if _url_ok(_c.get("credit_url")) else ""
    CREDIT_WHATSAPP = _digits(_c["credit_whatsapp"]) if _phone_ok(_c.get("credit_whatsapp")) else ""
    for _k, _v in (("festival_name", "LIWA_FESTIVAL_NAME"), ("festival_season", "LIWA_FESTIVAL_SEASON"), ("festival_dates", "LIWA_FESTIVAL_DATES"),
                   ("championship_name", "LIWA_CHAMPIONSHIP_NAME"), ("championship_dates", "LIWA_CHAMPIONSHIP_DATES")):
        if _text_ok(_c.get(_k)):
            globals()[_v] = _c[_k].strip()
    if _url_ok(_c.get("festival_url")):
        LIWA_FESTIVAL_URL = _c["festival_url"]

# IndexNow (Bing, Yandex and others): key file is written to the site root by build.py
INDEXNOW_KEY = "9d1426c65657498e9648cabf513bebed"

# Sharjah call number: used ONLY on the Sharjah pages (English and Arabic city, breakdown and roadside pages).
# Calls and WhatsApp on those pages use it. Every other page keeps the main number.
SHARJAH_PHONE_DISPLAY = ""
