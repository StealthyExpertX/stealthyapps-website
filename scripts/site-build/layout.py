"""Shared layout for the Stealthy Apps public pages.
Run: python3 scripts/site-build/build.py  (from the repo root)
Rules (see AGENTS.md): no invented metrics, AFFILIATE_PLACEHOLDER comments on
offer links, analytics hook stays empty, tools never send answers to a server."""
import json, html, os, re

SITE = "https://stealthyapps.com"
CSS_V = "20261208e"
CHECKED = "December 7, 2026"     # plan terms, countries, features
PRICES = "December 8, 2026"      # all four pricing pages re-read (DeleteMe from its plans page)
MODIFIED = "2026-12-08"

IMG = {  # name: (intrinsic w, h, widths)
 'hero-home': (1280, 720, [640, 960, 1280]), 'compare-incogni-deleteme': (1280, 720, [640, 960, 1280]),
 'compare-optery-incogni': (1280, 720, [640, 960, 1280]), 'section-regrowth': (1280, 720, [640, 960, 1280]),
 'hero-tool': (1152, 864, [576, 864, 1152]), 'about-method': (1152, 864, [576, 864, 1152]),
 'spot-people-search': (480, 480, [160, 320, 480]), 'spot-property': (480, 480, [160, 320, 480]),
 'spot-public-records': (480, 480, [160, 320, 480]), 'spot-marketing': (480, 480, [160, 320, 480]),
 'spot-professional': (480, 480, [160, 320, 480]), 'spot-on-device': (480, 480, [160, 320, 480]),
 'svc-optery': (1280, 720, [640, 960, 1280]), 'svc-incogni': (1280, 720, [640, 960, 1280]), 'svc-deleteme': (1280, 720, [640, 960, 1280]), 'svc-aura': (1280, 720, [640, 960, 1280]),
 'compare-deleteme-optery': (1280, 720, [640, 960, 1280]), 'compare-aura-incogni': (1280, 720, [640, 960, 1280]),
 'hub-removal': (1280, 720, [640, 960, 1280]), 'optout-guide': (1280, 720, [640, 960, 1280]), 'roundup-shelf': (1280, 720, [640, 960, 1280]),
}

BLANK = "data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=="

def css_inline():
    p = os.path.join(os.path.dirname(__file__), "..", "..", "css", "site.css")
    c = open(p).read()
    c = re.sub(r"/\*.*?\*/", "", c, flags=re.S)
    c = re.sub(r"\s+", " ", c)
    c = re.sub(r"\s*([{};:,>])\s*", r"\1", c)
    c = c.replace(";}", "}")
    # keep spaces that matter inside values like "1px solid"
    return c.strip()

def pic(name, alt, sizes, eager=False, cls="", display_w=None, hide_sm=False):
    w, h, widths = IMG[name]
    base = f"/assets/img/{name}"
    ss = lambda ext: ", ".join(f"{base}-{x}.{ext} {x}w" for x in widths)
    mid = widths[1]
    if display_w:
        h = round(h * display_w / w); w = display_w
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    hs = f'<source media="(max-width: 40rem)" srcset="{BLANK}">' if hide_sm else ""
    return (f'<picture>{hs}<source type="image/avif" srcset="{ss("avif")}" sizes="{sizes}">'
            f''
            f'<img{c} src="{base}-{mid}.webp" srcset="{ss("webp")}" sizes="{sizes}" width="{w}" height="{h}" alt="{html.escape(alt, quote=True)}" {load}></picture>')

MARK = ('<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><rect width="32" height="32" rx="5" fill="#17191E"/>'
        '<rect x="7" y="8.5" width="18" height="3" fill="#F4F0E6"/><rect x="7" y="14.25" width="12.5" height="3.5" fill="#D23A17"/>'
        '<rect x="7" y="20.5" width="15" height="3" fill="#F4F0E6"/></svg>')

OFFERS = {
  'optery':   ("Optery", "https://www.optery.com/pricing/"),
  'incogni':  ("Incogni", "https://incogni.com/pricing"),
  'deleteme': ("DeleteMe", "https://joindeleteme.com/privacy-protection-plans/"),
  'aura':     ("Aura", "https://www.aura.com/pricing"),
}

def offer_link(key, placement, text, cls="btn btn-primary", arrow=True):
    name, url = OFFERS[key]
    if text == "See plans":  # same visible label in a table: give each link a unique accessible name
        text = f'See plans<span class="visually-hidden"> for {name}</span>'
    a = ' <span class="arrow" aria-hidden="true">&rarr;</span>' if arrow and "btn" in cls else ""
    return (f'<!-- AFFILIATE_PLACEHOLDER: {name} -->'
            f'<a class="{cls}" href="{url}" target="_blank" rel="nofollow noopener noreferrer" '
            f'data-offer="{key}" data-placement="{placement}" data-affiliate-placeholder="{name}">{text}{a}<span class="visually-hidden"> (opens {name}’s site in a new tab)</span></a>')

NAV = [("/tools/data-broker-exposure-checklist/", "Checklist"),
       ("/data-removal/", "Removal services"),
       ("/best-data-removal-services/", "Compare"),
       ("/opt-out/", "Opt-out guides"),
       ("/about/", "How we work")]
NAV_SECTIONS = {"/data-removal/": ("/services/", "/data-removal/"), "/best-data-removal-services/": ("/compare/", "/best-data-removal-services/"),
                "/opt-out/": ("/opt-out/",), "/tools/data-broker-exposure-checklist/": ("/tools/",), "/about/": ("/about/",)}

def nav_current(h, path):
    if h == path: return ' aria-current="page"'
    return ' aria-current="true"' if any(path.startswith(p) for p in NAV_SECTIONS.get(h, ())) else ""

NEXT_BAND = ('''<section class="band"><div class="wrap"><div><h2>Where to next</h2><p>Check where you are likely listed, then opt out for free or compare services.</p></div>'''
             '''<div class="band-actions"><a class="btn btn-primary" href="/tools/data-broker-exposure-checklist/">Run the checklist <span class="arrow" aria-hidden="true">&rarr;</span></a>'''
             '''<a class="textlink" href="/opt-out/">Opt-out guides</a><a class="textlink" href="/best-data-removal-services/">Compare services</a></div></div></section>''')

FLOW = ('''<figure class="diagram" aria-labelledby="flow-cap"><figcaption id="flow-cap"><strong>How a people-search listing gets made</strong></figcaption>
<ol class="flow">
<li><b>Sources</b><span>Public records (property, voter, court), marketing lists and other brokers</span></li>
<li><b>Data broker</b><span>Matches those records into one profile per person</span></li>
<li><b>People-search site</b><span>Publishes the profile and sells fuller reports</span></li>
<li><b>Resale</b><span>Profiles can be sold or shared with other companies, which is what “Do Not Sell” forms let you refuse</span></li>
</ol></figure>''')
CYCLE = ('''<figure class="diagram" aria-labelledby="cycle-cap"><figcaption id="cycle-cap"><strong>The removal cycle</strong> Opting out hides one profile on one site. New records can rebuild it, so the loop repeats.</figcaption>
<ol class="cycle">
<li><b>Find</b><span>Search your name on the site and open the listing that is you</span></li>
<li><b>Submit</b><span>Use the site’s own opt-out form; it is free</span></li>
<li><b>Confirm</b><span>Click the email link if the site sends one; its page says how long removal takes</span></li>
<li><b>Re-check</b><span>Search again every few months; a reminder helps</span></li>
</ol><p class="cycle-back" aria-hidden="true">&#8634; back to Find when a listing returns</p></figure>''')

def tested_box(have, havent, id_="tested"):
    """One place for the testing disclosure, instead of repeating it in every block."""
    h = "".join(f"<li>{x}</li>" for x in have); n = "".join(f"<li>{x}</li>" for x in havent)
    return (f'<section class="tested" id="{id_}" aria-labelledby="{id_}-h"><h2 id="{id_}-h">What we have and haven’t tested</h2>'
            f'<div class="tested-cols"><div><h3>Done</h3><ul class="tick">{h}</ul></div><div><h3>Not done yet</h3><ul class="dash">{n}</ul></div></div>'
            f'<p class="tested-foot">Until a hands-on test is published, “closer fit” means fit by published terms, not by removal results. <a href="/about/#method">How we research</a></p></section>')

TESTED_STD_HAVE = [f"Read each company’s pricing page on {PRICES} and linked it", "Labeled broker counts and similar figures as the company’s own claims", "Checked country limits and refund terms where the company publishes them"]
TESTED_STD_NOT = ["Signed up and paid for a plan", "Measured how many listings were removed, or how fast", "Contacted support or tested cancellation"]

def header(path):
    links = "".join(f'<a href="{h}"{nav_current(h, path)}>{t}</a>' for h, t in NAV)
    return f'''<a class="skip-link" href="#content">Skip to content</a>
<aside class="topline" aria-label="Affiliate disclosure"><div class="wrap"><p>Reader-supported. Some links may earn us a commission; you never pay more.</p><p class="hide-sm"><a href="/about/#money">How we make money</a></p></div></aside>
<header class="masthead"><div class="wrap">
<a class="brand" href="/">{MARK}<span class="brand-name">Stealthy Apps<span>Privacy tools &amp; plain comparisons</span></span></a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav class="nav" id="site-nav" aria-label="Primary">{links}<a class="btn btn-ink btn-sm" href="/tools/data-broker-exposure-checklist/">Run the checklist</a></nav>
</div></header>'''

FOOTER = f'''<footer class="site-footer"><div class="wrap">
<div class="footer-grid">
<div><p class="footer-brand">{MARK}Stealthy Apps</p>
<p>Free privacy tools that run in your browser, and comparisons of data-removal services built from what each company publishes. We date every fact and say when we have not tested something.</p>
<p><a href="mailto:support@stealthyapps.com">support@stealthyapps.com</a></p></div>
<div><h2>Start here</h2><ul>
<li><a href="/tools/data-broker-exposure-checklist/">Exposure checklist</a></li>
<li><a href="/data-removal/">Data removal, explained</a></li>
<li><a href="/best-data-removal-services/">Removal services compared</a></li>
<li><a href="/opt-out/">Opt-out guides</a></li></ul></div>
<div><h2>Services</h2><ul>
<li><a href="/services/optery/">Optery</a></li>
<li><a href="/services/incogni/">Incogni</a></li>
<li><a href="/services/deleteme/">DeleteMe</a></li>
<li><a href="/services/aura/">Aura</a></li></ul></div>
<div><h2>Head to head</h2><ul>
<li><a href="/compare/incogni-vs-deleteme/">Incogni vs DeleteMe</a></li>
<li><a href="/compare/optery-vs-incogni/">Optery vs Incogni</a></li>
<li><a href="/compare/deleteme-vs-optery/">DeleteMe vs Optery</a></li>
<li><a href="/compare/aura-vs-incogni/">Aura vs Incogni</a></li></ul></div>
<div><h2>About</h2><ul>
<li><a href="/about/">How we work</a></li>
<li><a href="/about/#money">How we make money</a></li>
<li><a href="/privacy/">Privacy policy</a></li>
<li><a href="/support/">Support</a></li>
<li><a href="/contact/">Contact and corrections</a></li>
<li><a href="/sitemap.html">All pages</a></li>
<li><a href="/feed.xml">Updates feed (Atom)</a></li></ul></div>
</div>
<div class="colophon"><p class="mb-0">&copy; <span data-year>2026</span> Stealthy Apps. Illustrations made for this site.</p><p class="mb-0">Set in Newsreader, Libre Franklin and IBM Plex Mono.</p></div>
</div></footer>'''

def page(path, title, desc, main, og="default", robots="index, follow, max-image-preview:large, max-snippet:-1",
         ld=None, preload_img=None, scripts=(), og_type="website", sticky="", preload_media=""):
    # keep hyphenated compounds whole in headings (no "people-" / "search" split at 320px)
    import re as _re
    def _nw(m):
        h = m.group(0)
        return _re.sub(r'(?<!class="nw">)\b(people-search|opt-out|identity-theft)\b(?!</span>)', r'<span class="nw">\1</span>', h)
    main = _re.sub(r'<h[1-3][^>]*>.*?</h[1-3]>', _nw, main, flags=_re.S)
    # scrollable tables must be reachable by keyboard (axe: scrollable-region-focusable)
    main = main.replace('<div class="table-scroll">', '<div class="table-scroll" tabindex="0" role="region" aria-label="Table (scrolls sideways on small screens)">')
    canon = SITE + path
    og_url = f"{SITE}/assets/og/{og}.jpg"
    pre = ""
    if preload_img:
        name, sizes = preload_img
        w, h, widths = IMG[name]
        ss = ", ".join(f"/assets/img/{name}-{x}.avif {x}w" for x in widths)
        pre = f'\n<link rel="preload" as="image" type="image/avif" imagesrcset="{ss}" imagesizes="{sizes}" fetchpriority="high"{f' media="{preload_media}"' if preload_media else ''}>'
    ldj = ""
    if ld:
        ldj = '\n<script type="application/ld+json">\n' + json.dumps({"@context": "https://schema.org", "@graph": ld}, indent=1, ensure_ascii=False) + '\n</script>'
    sc = "".join(f'\n<script src="{s}" defer></script>' for s in scripts)
    t = html.escape(title, quote=True); d = html.escape(desc, quote=True)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{canon}">
<link rel="alternate" type="application/atom+xml" title="Stealthy Apps updates" href="/feed.xml">
<meta name="robots" content="{robots}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="#F4F0E6">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/assets/brand/mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/newsreader-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/librefranklin-var.woff2" as="font" type="font/woff2" crossorigin>{pre}
<style>{CSS}</style>
<link rel="sitemap" type="application/xml" href="/sitemap.xml">
<link rel="alternate" type="text/plain" title="Plain-text index for language models" href="/llms.txt">
<meta property="og:site_name" content="Stealthy Apps">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_url}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{t}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{og_url}">
<!--
  Analytics hook: empty on purpose. Do not invent a measurement ID.
  After Karl connects GA4 or Plausible, paste the official snippet here on every page.
  Offer links carry data-offer and data-placement attributes for click tracking.
-->{ldj}
</head>
<body>
{header(path)}
<main id="content" tabindex="-1">
{main}
</main>
{sticky}
{FOOTER}
<script src="/js/site.js?v={CSS_V}" defer></script>{sc}
</body>
</html>
'''

CSS = css_inline()

ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "Stealthy Apps", "url": SITE + "/",
       "logo": SITE + "/assets/brand/mark-512.png", "email": "support@stealthyapps.com"}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Stealthy Apps",
           "publisher": {"@id": SITE + "/#org"}}

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}
