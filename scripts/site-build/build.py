"""Build the public Stealthy Apps pages. Run from the repo root:
    python3 scripts/site-build/build.py
Writes index.html, tools/, compare/, about/, privacy/, support/, contact/, 404.html, sitemap.html."""
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from layout import *
from pages_home import home
from pages_compare import compare, IVD, OVI
from pages_tool import tool
from pages_misc import about, rewrap, contact
import pages_v3 as v3

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(os.path.dirname(__file__), "content")

def w(rel, s):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(s); print("wrote", rel, len(s))

w("index.html", home())
w("compare/incogni-vs-deleteme/index.html", compare(IVD))
w("compare/optery-vs-incogni/index.html", compare(OVI))
w("tools/data-broker-exposure-checklist/index.html", tool())
w("about/index.html", about())
w("compare/deleteme-vs-optery/index.html", compare(v3.DVO))
w("compare/aura-vs-incogni/index.html", compare(v3.AVI))
w("data-removal/index.html", v3.hub())
w("best-data-removal-services/index.html", v3.roundup())
for k in v3.ORDER: w(f"services/{k}/index.html", v3.service(k))
w("opt-out/index.html", v3.optout_index())
for g in v3.GUIDES: w(f"opt-out/{g}/index.html", v3.guide(g))

def src(name): return open(os.path.join(SRC, name)).read()
w("privacy/index.html", page("/privacy/", "Privacy policy | Stealthy Apps",
  "How stealthyapps.com handles data: the checklist runs in your browser, no analytics tag is live, and what GitHub Pages and the contact form may process.",
  rewrap("/privacy/", src("privacy.html"), "", "", "Privacy policy"), og="default",
  ld=[ORG, crumbs_ld([("Home", "/"), ("Privacy policy", "/privacy/")])]))
w("support/index.html", page("/support/", "Support | Stealthy Apps",
  "Help with the Data Broker Exposure Checklist and comparison pages, plus links for the legacy Skip Retyping extension.",
  rewrap("/support/", src("support.html"), "", "", "Support"), og="default",
  ld=[ORG, crumbs_ld([("Home", "/"), ("Support", "/support/")])]))
w("contact/index.html", page("/contact/", "Contact and corrections | Stealthy Apps",
  "Contact Stealthy Apps about the data-broker checklist, comparison pages, privacy, price corrections, or the older Skip Retyping extension.",
  contact(), og="default", ld=[ORG, crumbs_ld([("Home", "/"), ("Contact", "/contact/")])]))
# ---- one list drives sitemap.html and sitemap.xml
PAGES = [  # path, label, kind, priority, image, lastmod
 ("/", "Home", "Start here", "1.0", "hero-home-1280.webp", MODIFIED),
 ("/tools/data-broker-exposure-checklist/", "Data Broker Exposure Checklist", "Free tool, runs in your browser", "0.9", "hero-tool-1152.webp", MODIFIED),
 ("/data-removal/", "Data removal, explained", "Hub", "0.9", "hub-removal-1280.webp", MODIFIED),
 ("/best-data-removal-services/", "Data removal services compared", "Picks by situation", "0.9", "roundup-shelf-1280.webp", MODIFIED),
 ("/compare/incogni-vs-deleteme/", "Incogni vs DeleteMe", "Comparison", "0.85", "compare-incogni-deleteme-1280.webp", MODIFIED),
 ("/compare/optery-vs-incogni/", "Optery vs Incogni", "Comparison", "0.85", "compare-optery-incogni-1280.webp", MODIFIED),
 ("/compare/deleteme-vs-optery/", "DeleteMe vs Optery", "Comparison", "0.8", "compare-deleteme-optery-1280.webp", MODIFIED),
 ("/compare/aura-vs-incogni/", "Aura vs Incogni", "Comparison", "0.8", "compare-aura-incogni-1280.webp", MODIFIED),
] + [(f"/services/{k}/", f"{v3.S[k]['name']}: plans, prices and fine print", "Service page", "0.8", v3.S[k]['img'] + "-1280.webp", MODIFIED) for k in v3.ORDER] + [
 ("/opt-out/", "Opt-out guides", "Guides and 20 official links", "0.85", "optout-guide-1280.webp", MODIFIED),
] + [(f"/opt-out/{g}/", f"How to opt out of {v3.GUIDES[g]['name']}", "Opt-out guide", "0.7", None, MODIFIED) for g in v3.GUIDES] + [
 ("/about/", "How we work", "Methodology and disclosures", "0.6", None, MODIFIED),
 ("/privacy/", "Privacy policy", "Policy", "0.3", None, "2026-12-07"),
 ("/support/", "Support", "Help", "0.3", None, "2026-12-07"),
 ("/contact/", "Contact and corrections", "Help", "0.4", None, "2026-12-07"),
]

w("404.html", page("/404.html", "Page not found | Stealthy Apps", "That page is not here. Start with the data-broker checklist, the opt-out guides or the removal-service comparisons.",
  '''<section class="blk"><div class="wrap head-grid"><div><h1>That page isn’t here.</h1>
<p class="dek">It may have moved when we rebuilt the site. Try one of these:</p>
<ul class="guide-grid mt-5">
<li><a href="/tools/data-broker-exposure-checklist/"><span><b>Exposure checklist</b><span>10 questions, nothing leaves your browser</span></span></a></li>
<li><a href="/opt-out/"><span><b>Opt-out guides</b><span>Free steps for Spokeo, Whitepages and more</span></span></a></li>
<li><a href="/best-data-removal-services/"><span><b>Removal services compared</b><span>Optery, Incogni, DeleteMe, Aura</span></span></a></li>
<li><a href="/sitemap.html"><span><b>All pages</b><span>The full list</span></span></a></li></ul></div>
<figure class="plate hide-img-sm">''' + pic("optout-guide", "", "(min-width: 60rem) 34vw, 100vw", hide_sm=True) + '''</figure></div></section>''',
  robots="noindex, follow"))
items = "".join(f'<li><strong><a href="{p}">{l}</a></strong><span>{k}</span></li>' for p, l, k, *_ in PAGES if p != "/")
w("sitemap.html", page("/sitemap.html", "All pages | Stealthy Apps", "Every current public page on Stealthy Apps: the exposure checklist, opt-out guides, service pages, comparisons, methodology and policies.",
  f'''<header class="page-head"><div class="wrap"><h1>All pages</h1><p class="dek">The current public pages on Stealthy Apps.</p></div></header>
<section class="blk-tight"><div class="wrap"><ul class="plain-list measure">{items}
<li><strong><a href="/llms.txt">llms.txt</a></strong><span>Plain-text index for language models</span></li>
</ul></div></section>''', ld=[ORG]))

FEED = [  # (date, title, path, summary) — newest first; mirrors the About change log
 ("2026-12-08T05:30:00-05:00", "A more visual, less wordy site", "/", "Price bars, check/cross tables and step timelines replace long paragraphs; details stay one click away. No facts changed."),
 ("2026-12-08T04:00:00-05:00", "Guides for CyberBackgroundChecks, That’s Them and Nuwber", "/opt-out/",
  "CyberBackgroundChecks and That’s Them from their live pages; Nuwber from an archived copy dated March 9, 2026, because the live page blocks our readers. ClustrMaps still has only its link and a note."),
 ("2026-12-08T03:15:00-05:00", "Seven new opt-out guides and six corrected opt-out links", "/opt-out/",
  "New guides: BeenVerified, Radaris, FamilyTreeNow, TruePeopleSearch, PeopleFinders, ZoomInfo, RocketReach. Each says which steps we saw. Corrected links: Radaris, Nuwber, Addresses.com, 411.com, ZoomInfo, RocketReach."),
 ("2026-12-08T02:45:00-05:00", "Opt-out tracker", "/opt-out/", "Tick sites as you finish them; ticks stay in your browser only."),
 ("2026-12-08T02:30:00-05:00", "DeleteMe prices now cited from its plans page", "/services/deleteme/",
  "$129 a year for one person, $229 for two, $329 for four; two-year plans from $209. The one-person price did not change."),
 ("2026-12-08T02:30:00-05:00", "Service pages, two comparisons, a round-up and opt-out guides", "/data-removal/",
  "Pages for Optery, Incogni, DeleteMe and Aura; DeleteMe vs Optery; Aura vs Incogni; picks by situation; guides for Spokeo, Whitepages, PeopleConnect sites and FastPeopleSearch."),
 ("2026-12-07T12:00:00-05:00", "Site relaunched", "/", "The exposure checklist and two comparisons, built from each company’s published terms."),
]
def esc(t): return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
w("feed.xml", '<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">\n'
  f'  <title>Stealthy Apps updates</title>\n  <subtitle>Corrections, price changes and new opt-out guides.</subtitle>\n  <link href="{SITE}/feed.xml" rel="self"/>\n  <link href="{SITE}/"/>\n'
  f'  <id>{SITE}/feed.xml</id>\n  <updated>{FEED[0][0]}</updated>\n  <author><name>Stealthy Apps</name></author>\n'
  + "".join(f'  <entry>\n    <title>{esc(t)}</title>\n    <link href="{SITE}{p}"/>\n    <id>tag:stealthyapps.com,{d[:10]}:{i}</id>\n    <updated>{d}</updated>\n    <summary>{esc(sm)}</summary>\n  </entry>\n' for i, (d, t, p, sm) in enumerate(reversed(FEED)))
  + '</feed>\n')

def xml_url(p, pr, img, lm):
    im = f"\n    <image:image>\n      <image:loc>{SITE}/assets/img/{img}</image:loc>\n    </image:image>" if img else ""
    return f"  <url>\n    <loc>{SITE}{p}</loc>\n    <lastmod>{lm}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>{pr}</priority>{im}\n  </url>\n"
w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
  + "".join(xml_url(p, pr, img, lm) for p, l, k, pr, img, lm in PAGES) + xml_url("/sitemap.html", "0.2", None, MODIFIED) + "</urlset>\n")
