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
w("404.html", page("/404.html", "Page not found | Stealthy Apps", "That page is not here. Start with the data-broker checklist or the removal-service comparisons.",
  '''<section class="section"><div class="wrap measure"><p class="meta">Error 404</p><h1>That page isn’t here.</h1>
<p class="dek">It may have moved when we rebuilt the site. These are the pages most people come for:</p>
<div class="hero-actions mt-5"><a class="btn btn-primary" href="/tools/data-broker-exposure-checklist/">Run the checklist <span class="arrow" aria-hidden="true">&rarr;</span></a><a class="textlink" href="/compare/incogni-vs-deleteme/">Incogni vs DeleteMe</a><a class="textlink" href="/compare/optery-vs-incogni/">Optery vs Incogni</a><a class="textlink" href="/">Home</a></div></div></section>''',
  robots="noindex, follow"))
w("sitemap.html", page("/sitemap.html", "All pages | Stealthy Apps", "Every current public page on Stealthy Apps: the exposure checklist, comparisons, methodology and policies.",
  '''<header class="article-head"><div class="wrap"><h1>All pages</h1><p class="dek">The current public pages on Stealthy Apps.</p></div></header>
<section class="section-tight ruled-top"><div class="wrap"><ol class="principles measure">
<li><div><strong><a href="/tools/data-broker-exposure-checklist/">Data Broker Exposure Checklist</a></strong><span>Free tool, runs in your browser</span></div></li>
<li><div><strong><a href="/compare/incogni-vs-deleteme/">Incogni vs DeleteMe</a></strong><span>Comparison</span></div></li>
<li><div><strong><a href="/compare/optery-vs-incogni/">Optery vs Incogni</a></strong><span>Comparison</span></div></li>
<li><div><strong><a href="/about/">How we work</a></strong><span>Methodology and disclosures</span></div></li>
<li><div><strong><a href="/privacy/">Privacy policy</a></strong><span>Policy</span></div></li>
<li><div><strong><a href="/support/">Support</a></strong><span>Help</span></div></li>
<li><div><strong><a href="/contact/">Contact and corrections</a></strong><span>Help</span></div></li>
<li><div><strong><a href="/llms.txt">llms.txt</a></strong><span>Plain-text index for language models</span></div></li>
</ol></div></section>''', ld=[ORG]))
