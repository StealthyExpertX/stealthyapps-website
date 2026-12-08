"""Shared layout for the Stealthy Apps public pages.
Run: python3 scripts/site-build/build.py  (from the repo root)
Rules (see AGENTS.md): no invented metrics, AFFILIATE_PLACEHOLDER comments on
offer links, analytics hook stays empty, tools never send answers to a server."""
import json, html, os, re

SITE = "https://stealthyapps.com"
CSS_V = "20261208v6"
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

def offer_link(key, placement, text, cls="btn btn-primary", arrow=False):
    name, url = OFFERS[key]
    if text == "See plans":  # same visible label in a table: give each link a unique accessible name
        text = f'See plans<span class="visually-hidden"> for {name}</span>'
    a = ""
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

# ---------------------------------------------------------------- v6 shared pieces
NEXT_BAND = ""  # v6: the repeated CTA band is gone (codified-section-order tell)

# Icon sprite, included once per page. Simple strokes, drawn for this site.
SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<symbol id="i-yes" viewBox="0 0 24 24"><rect x="1.5" y="1.5" width="21" height="21" fill="none" stroke="currentColor" stroke-width="3"/><path d="M6.5 12.5l3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="3"/></symbol>
<symbol id="i-no" viewBox="0 0 24 24"><rect x="1.5" y="1.5" width="21" height="21" fill="none" stroke="currentColor" stroke-width="3"/><path d="M7.5 7.5l9 9M16.5 7.5l-9 9" fill="none" stroke="currentColor" stroke-width="3"/></symbol>
<symbol id="i-part" viewBox="0 0 24 24"><rect x="1.5" y="1.5" width="21" height="21" fill="none" stroke="currentColor" stroke-width="3"/><path d="M3 21L21 3V21Z" fill="currentColor"/></symbol>
<symbol id="i-q" viewBox="0 0 24 24"><rect x="1.5" y="1.5" width="21" height="21" fill="none" stroke="currentColor" stroke-width="3" stroke-dasharray="4 3"/><path d="M8 12h8" stroke="currentColor" stroke-width="3"/></symbol>
<symbol id="i-loop" viewBox="0 0 24 24"><path d="M20 12a8 8 0 1 1-2.3-5.6" fill="none" stroke="currentColor" stroke-width="2.5"/><path d="M18.5 2.5v4.5H14" fill="none" stroke="currentColor" stroke-width="2.5"/></symbol>
<symbol id="i-link" viewBox="0 0 24 24"><path d="M10 14l4-4M8.5 11.5l-2 2a3.5 3.5 0 0 0 5 5l2-2M15.5 12.5l2-2a3.5 3.5 0 0 0-5-5l-2 2" fill="none" stroke="currentColor" stroke-width="2.4"/></symbol>
<symbol id="i-mail" viewBox="0 0 24 24"><rect x="2.5" y="5" width="19" height="14" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M3 6l9 7 9-7" fill="none" stroke="currentColor" stroke-width="2.4"/></symbol>
<symbol id="i-form" viewBox="0 0 24 24"><rect x="4" y="2.5" width="16" height="19" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M8 8h8M8 12h8M8 16h5" stroke="currentColor" stroke-width="2.4"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24"><rect x="6.5" y="2" width="11" height="20" rx="1.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M10.5 18.5h3" stroke="currentColor" stroke-width="2.4"/></symbol>
<symbol id="i-id" viewBox="0 0 24 24"><rect x="2" y="5" width="20" height="14" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="8" cy="11" r="2.2" fill="currentColor"/><path d="M5 16h6M13.5 10h5M13.5 14h5" stroke="currentColor" stroke-width="2.2"/></symbol>
<symbol id="i-free" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M8.5 12.5l2.5 2.5 4.5-5" fill="none" stroke="currentColor" stroke-width="2.4"/></symbol>
<symbol id="i-tag" viewBox="0 0 24 24"><path d="M3 3h8.5L21 12.5 12.5 21 3 11.5Z" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="7.5" cy="7.5" r="1.6" fill="currentColor"/></symbol>
<symbol id="i-globe" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M2.5 12h19M12 2.5c3 3 3 16 0 19M12 2.5c-3 3-3 16 0 19" fill="none" stroke="currentColor" stroke-width="2"/></symbol>
<symbol id="i-person" viewBox="0 0 24 24"><circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M4 21c1-4.5 4-6.5 8-6.5s7 2 8 6.5" fill="none" stroke="currentColor" stroke-width="2.4"/></symbol>
<symbol id="i-house" viewBox="0 0 24 24"><path d="M3 11l9-7.5 9 7.5M5.5 9.5V21h13V9.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M10 21v-6h4v6" fill="none" stroke="currentColor" stroke-width="2.2"/></symbol>
<symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 2.5l8 3v6c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10v-6Z" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M8.5 12l2.5 2.5 4.5-5" fill="none" stroke="currentColor" stroke-width="2.2"/></symbol>
<symbol id="i-refund" viewBox="0 0 24 24"><path d="M4 12a8 8 0 1 0 2.3-5.6" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M5.5 2.5v4.5H10" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M12 8v8M9.5 10h3.5a1.5 1.5 0 0 1 0 3h-2a1.5 1.5 0 0 0 0 3H14" fill="none" stroke="currentColor" stroke-width="1.8"/></symbol>
<symbol id="i-list" viewBox="0 0 24 24"><path d="M8 6h13M8 12h13M8 18h13" stroke="currentColor" stroke-width="2.4"/><rect x="2.5" y="4.5" width="3" height="3" fill="currentColor"/><rect x="2.5" y="10.5" width="3" height="3" fill="currentColor"/><rect x="2.5" y="16.5" width="3" height="3" fill="currentColor"/></symbol>
<symbol id="i-warn" viewBox="0 0 24 24"><path d="M12 2.5L22 21H2Z" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M12 9v5.5M12 16.5v2" stroke="currentColor" stroke-width="2.4"/></symbol>
</defs></svg>'''

def ico(name, cls="", label=None):
    lab = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true" focusable="false"'
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c}{lab}><use href="#i-{name}"/></svg>'

STATE = {"yes": ("yes", "i-yes", "Yes"), "no": ("no", "i-no", "No"), "part": ("part", "i-part", "Partly"), "q": ("q", "i-q", "Not stated")}
def cell(state, text):
    n, c, lab = STATE[state]
    return f'<span class="cell">{ico(n, c, lab)}<span>{text}</span></span>'

LEGEND = (f'<ul class="legend" aria-label="Key"><li>{ico("yes", "i-yes")}Yes</li><li>{ico("part", "i-part")}Partly or with conditions</li>'
          f'<li>{ico("no", "i-no")}No</li><li>{ico("q", "i-q")}Not stated on the page we read</li></ul>')

def matrix(cols, rows, caption, links=None):
    """cols: [(key, label)], rows: [(row label, {key: (state, text)})]. A check/cross table, every cell from published terms."""
    head = "".join(f'<th scope="col">{f"<a href=\"{links[k]}\">{l}</a>" if links else l}</th>' for k, l in cols)
    body = "".join(f'<tr><th scope="row">{r}</th>' + "".join(f'<td>{cell(*v[k])}</td>' for k, _ in cols) + '</tr>' for r, v in rows)
    return (f'<div class="table-scroll"><table class="matrix"><caption class="visually-hidden">{caption}</caption>'
            f'<thead><tr><td></td>{head}</tr></thead><tbody>{body}</tbody></table></div>{LEGEND}')

def price_bars(items, placement=None, max_v=None):
    """items: [(name_html, sub, value or None, value_label, value_note, offer_key)]. Bars only for published totals."""
    mx = max_v or max(v for _, _, v, *_ in items if v is not None)
    out = []
    for name, sub, v, lab, note, key in items:
        track = (f'<span class="pb-track" aria-hidden="true"><span class="pb-fill" style="--w:{max(v / mx * 100, 0.6 if v else 0):.1f}%"></span></span>' if v is not None
                 else '<span class="pb-track na" aria-hidden="true"></span>')
        go = f'<span class="go">{offer_link(key, placement, "See plans", "btn btn-line btn-sm")}</span>' if placement and key else ""
        out.append(f'<li><span class="pb-name">{name}{f"<small>{sub}</small>" if sub else ""}</span>{track}<span class="pb-val">{lab}{f"<small>{note}</small>" if note else ""}</span>{go}</li>')
    return f'<ul class="pbars{" has-go" if placement else ""}">' + "".join(out) + '</ul>'

def more(summary, inner, open_=False, id_=None):
    i = f' id="{id_}"' if id_ else ""
    return f'<details class="more"{i}{" open" if open_ else ""}><summary>{summary}</summary><div>{inner}</div></details>'

def qa_list(faqs):
    return '<dl>' + "".join(f'<dt>{q}</dt><dd>{a}</dd>' for q, a in faqs) + '</dl>'

FLOW = ('''<ol class="flow">
<li><b>Sources</b><span>Property, voter and court records, marketing lists</span></li>
<li><b>Data broker</b><span>Matches them into one profile</span></li>
<li><b>People-search site</b><span>Publishes it, sells fuller reports</span></li>
<li><b>Resale</b><span>Shared with other companies</span></li>
</ol>''')
CYCLE = ('''<ol class="loop">
<li><b>Find</b><span>Your listing on the site</span></li>
<li><b>Submit</b><span>Its free opt-out form</span></li>
<li><b>Confirm</b><span>The email link, if sent</span></li>
<li><b>Re-check</b><span>Every few months</span></li>
</ol><p class="loop-back">''' + '<svg aria-hidden="true" focusable="false"><use href="#i-loop"/></svg>' + '''New records can rebuild a listing, so the loop repeats.</p>''')

def tested_box(have=None, havent=None, id_="tested"):
    """v6: one line instead of a box. Full method on /about/#method."""
    return (f'<p class="honest" id="{id_}"><span><b>Not tested yet.</b> We compare what each company publishes; prices read {PRICES}.</span>'
            f'<a href="/about/#method">How we research</a></p>')

TESTED_STD_HAVE = []
TESTED_STD_NOT = []

def header(path):
    links = "".join(f'<a href="{h}"{nav_current(h, path)}>{t}</a>' for h, t in NAV)
    return f'''<a class="skip-link" href="#content">Skip to content</a>
<aside class="topline" aria-label="Affiliate disclosure"><div class="wrap"><p>Some links may earn us a commission. You pay the same.</p><p class="hide-sm"><a href="/about/#money">How we make money</a></p></div></aside>
<header class="masthead"><div class="wrap">
<a class="brand" href="/">{MARK}Stealthy Apps</a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav class="nav" id="site-nav" aria-label="Primary">{links}<a class="btn btn-ink btn-sm" href="/tools/data-broker-exposure-checklist/">Run the checklist</a></nav>
</div></header>'''

FOOTER = f'''<footer class="site-footer"><div class="wrap">
<div class="foot-top">
<div><p class="footer-brand">{MARK}Stealthy Apps</p>
<p>Free privacy tools and plain comparisons of data-removal services. <a href="mailto:support@stealthyapps.com">support@stealthyapps.com</a></p></div>
<nav aria-label="Footer"><ul class="foot-links">
<li><a href="/tools/data-broker-exposure-checklist/">Checklist</a></li>
<li><a href="/opt-out/">Opt-out guides</a></li>
<li><a href="/data-removal/">Data removal, explained</a></li>
<li><a href="/best-data-removal-services/">Services compared</a></li>
<li><a href="/services/optery/">Optery</a></li>
<li><a href="/services/incogni/">Incogni</a></li>
<li><a href="/services/deleteme/">DeleteMe</a></li>
<li><a href="/services/aura/">Aura</a></li>
<li><a href="/compare/incogni-vs-deleteme/">Incogni vs DeleteMe</a></li>
<li><a href="/compare/optery-vs-incogni/">Optery vs Incogni</a></li>
<li><a href="/compare/deleteme-vs-optery/">DeleteMe vs Optery</a></li>
<li><a href="/compare/aura-vs-incogni/">Aura vs Incogni</a></li>
<li><a href="/about/">How we work</a></li>
<li><a href="/about/#money">How we make money</a></li>
<li><a href="/privacy/">Privacy</a></li>
<li><a href="/support/">Support</a></li>
<li><a href="/contact/">Contact and corrections</a></li>
<li><a href="/sitemap.html">All pages</a></li>
<li><a href="/feed.xml">Updates feed</a></li>
</ul></nav>
</div>
<div class="colophon"><p class="mb-0">&copy; <span data-year>2026</span> Stealthy Apps. Illustrations made for this site.</p><p class="mb-0">Set in Archivo and Atkinson Hyperlegible Next.</p></div>
</div></footer>'''

def page(path, title, desc, main, og="default", robots="index, follow, max-image-preview:large, max-snippet:-1",
         ld=None, preload_img=None, scripts=(), og_type="website", sticky="", preload_media=""):
    # keep hyphenated compounds whole in headings (no "people-" / "search" split at 320px)
    import re as _re
    def _nw(m):
        h = m.group(0)
        return _re.sub(r'(?<!class="nw">)\b(people-search|opt-out|identity-theft)\b(?!</span>)', r'<span class="nw">\1</span>', h)
    main = _re.sub(r'<h[1-3][^>]*>.*?</h[1-3]>', _nw, main, flags=_re.S)
    main = main.replace(' &middot; ', '; ')  # v6: no middle-dot meta strings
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
<meta name="theme-color" content="#000000">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/assets/brand/mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/archivo-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/atkinson-var.woff2" as="font" type="font/woff2" crossorigin>{pre}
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
{SPRITE}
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
