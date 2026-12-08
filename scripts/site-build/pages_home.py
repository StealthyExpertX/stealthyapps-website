from layout import *
from facts import svc_matrix, svc_prices, PRICE_NOTE

CATS = [
 ('spot-people-search', 'People-search sites', 'Name, age, addresses, relatives', 'Compiled from public records, marketing data and other brokers.'),
 ('spot-property', 'Property records', 'Owner, price, mailing address', 'County deed and tax rolls, copied by brokers.'),
 ('spot-public-records', 'Public records', 'Voter, court, licenses', 'Government databases that are public by law in many US states.'),
 ('spot-marketing', 'Marketing lists', 'Address, phone, interests', 'Warranty cards, loyalty programs, online accounts.'),
 ('spot-professional', 'Work directories', 'Title, employer, work email', 'Company pages, professional profiles, B2B data vendors.'),
]

LISTING = '''<figure class="listing">
<div class="card" aria-hidden="true">
<div class="row"><span class="k">Name</span><span class="name"><span class="hl">Your Name</span></span></div>
<div class="row"><span class="k">Age</span><span class="bar" style="width:18%"></span></div>
<div class="row"><span class="k">Lives at</span><span class="bar" style="width:88%"></span></div>
<div class="row"><span class="k">Lived at</span><span class="bars"><span class="bar" style="width:72%"></span><span class="bar" style="width:64%"></span><span class="bar" style="width:80%"></span></span></div>
<div class="row"><span class="k">Phone</span><span class="bar" style="width:46%"></span></div>
<div class="row"><span class="k">Relatives</span><span class="bars"><span class="bar" style="width:58%"></span><span class="bar" style="width:40%"></span></span></div>
<div class="row"><span class="k">Pulled from</span><span class="src"><span>deed</span><span>voter file</span><span>marketing list</span></span></div>
</div>
<figcaption>Illustration: the kind of fields a people-search listing shows. Not a real record.</figcaption>
</figure>'''

def home():
    strip = "".join(f'<li>{pic(img, "", "64px", display_w=160)}<b>{t}</b><span>{d}</span></li>' for img, t, d, s in CATS)
    detail = "".join(f"<dt>{t}</dt><dd>{d}. Source: {s}</dd>" for img, t, d, s in CATS)
    main = f'''
<section class="hero"><div class="wrap hero-grid">
<div>
<h1>Get your address off <span class="nw">people-search</span> sites.</h1>
<p class="dek">Ten questions show which brokers likely list you, with their official opt-out pages. Your answers stay in this browser.</p>
<div class="hero-actions">
<a class="btn btn-primary" href="/tools/data-broker-exposure-checklist/">Start the free checklist</a>
<a class="textlink" href="#services">Compare removal services</a>
</div>
</div>
{LISTING}
</div></section>

<section class="blk blk-wash" aria-labelledby="what-h"><div class="wrap">
<h2 id="what-h" class="lead-in">Where a listing comes from</h2>
<ul class="sources-strip">{strip}</ul>
<div class="mt-5">{more("What each source holds", f"<dl>{detail}</dl>")}</div>
</div></section>

<section class="blk" id="services" aria-labelledby="svc-h"><div class="wrap">
<div class="two">
<div><h2 id="svc-h">Or pay someone to keep at it</h2>
<p>Removal services send the opt-outs for you and repeat them when listings come back.</p>
<p><a class="textlink" href="/best-data-removal-services/">Which one fits your situation</a></p></div>
<div>{svc_prices(placement="home-prices")}{PRICE_NOTE}</div>
</div>
<div class="mt-6">{svc_matrix()}</div>
<div class="mt-5">{tested_box()}</div>
</div></section>

<section class="blk blk-tight" aria-labelledby="cmp-h"><div class="wrap">
<h2 id="cmp-h">Head to head</h2>
<ul class="vs-list">
<li><a href="/compare/incogni-vs-deleteme/"><strong>Incogni <i>vs</i> DeleteMe</strong><span>Cheaper and more countries, or a named expert</span></a></li>
<li><a href="/compare/optery-vs-incogni/"><strong>Optery <i>vs</i> Incogni</strong><span>Free start in the US, or wider country list</span></a></li>
<li><a href="/compare/deleteme-vs-optery/"><strong>DeleteMe <i>vs</i> Optery</strong><span>A person from day one, or start free</span></a></li>
<li><a href="/compare/aura-vs-incogni/"><strong>Aura <i>vs</i> Incogni</strong><span>Identity-theft bundle, or removal only</span></a></li>
</ul>
</div></section>

<section class="blk blk-ink" aria-labelledby="loop-h"><div class="wrap two flip">
<div><h2 id="loop-h">Listings come back</h2>
<p>Opting out is free. Brokers rebuild listings from new records, so it has to be repeated.</p>
{CYCLE}
<p class="mt-5"><a class="btn btn-primary" href="/opt-out/">Free opt-out guides</a></p></div>
<figure class="plate">{pic("section-regrowth", "Illustration: index cards sprouting from soil like weeds while a trowel pulls one out.", "(min-width: 56rem) 40vw, 100vw")}</figure>
</div></section>

<section class="blk blk-tight" aria-labelledby="how-h"><div class="wrap">
<h2 id="how-h" class="visually-hidden">How we work</h2>
<p class="measure">Every price links to the company’s own page and carries a date. We haven’t tested removal results yet, so there are no stars or scores here. The checklist sends nothing anywhere. <a href="/about/">How we work</a></p>
</div></section>
'''
    ld = [ORG, WEBSITE, {"@type": "WebPage", "@id": SITE + "/#webpage", "url": SITE + "/", "name": "Stealthy Apps: data-broker checklist and removal-service comparisons",
          "isPartOf": {"@id": SITE + "/#website"}, "dateModified": MODIFIED, "primaryImageOfPage": SITE + "/assets/img/hero-home-1280.webp",
          "description": "A free client-side data-broker exposure checklist and comparisons of data-removal services based on published terms."}]
    return page("/", "Stealthy Apps: see where your data is sold, then compare removal services",
                "A free two-minute checklist that runs only in your browser, plus plain comparisons of Optery, Incogni, DeleteMe and Aura built from each company’s published terms.",
                main, og="home", ld=ld)
