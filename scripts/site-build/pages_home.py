from layout import *

CATS = [
 ('spot-people-search', 'People-search sites', 'Name, age, current and past addresses, phone numbers, relatives.', 'Compiled from public records, marketing data and other brokers.'),
 ('spot-property', 'Property records', 'Owner name, purchase date, price and mailing address.', 'County deed and tax rolls, copied by brokers.'),
 ('spot-public-records', 'Public records', 'Voter registration, court cases, licenses, business filings.', 'Government databases that are public by law in many US states.'),
 ('spot-marketing', 'Marketing lists', 'Home address, phone, purchase interests, household details.', 'Warranty cards, loyalty programs, online accounts.'),
 ('spot-professional', 'Work directories', 'Name, title, employer, work email and phone.', 'Company pages, professional profiles, B2B data vendors.'),
]

def home():
    cats = "".join(f'''<article class="index-item">{pic(img, "", "(min-width: 72rem) 120px, 88px", display_w=160)}<div><h3>{t}</h3><p>{d}</p><span class="src">Source: {s}</span></div></article>''' for img, t, d, s in CATS)
    glance = f'''<div class="table-scroll"><table class="glance">
<caption class="visually-hidden">Data-removal services at a glance, from each company’s published terms, checked {CHECKED}</caption>
<thead><tr><th scope="col">Service</th><th scope="col">Lowest published price</th><th scope="col">Free option</th><th scope="col">Where it works (as published)</th><th scope="col"><span class="visually-hidden">Link</span></th></tr></thead>
<tbody>
<tr><th scope="row"><span class="svc">Optery</span><span class="bestfor">Closer fit: start free, US only</span></th><td data-label="Lowest published price" class="num">$3.99/mo Core<br>or $39/yr</td><td data-label="Free option">Free Basic plan with self-serve opt-out tools</td><td data-label="Where it works">USA (per Optery’s affiliate FAQ)</td><td class="go">{offer_link("optery", "home-glance", "See plans", "btn btn-primary btn-sm")}</td></tr>
<tr><th scope="row"><span class="svc">Incogni</span><span class="bestfor">Closer fit: outside the US</span></th><td data-label="Lowest published price" class="num">$7.99/mo<br>billed yearly ($95.88)</td><td data-label="Free option">No free plan; 30-day money-back guarantee</td><td data-label="Where it works">US, UK, EU, Canada, Switzerland, Norway and others</td><td class="go">{offer_link("incogni", "home-glance", "See plans", "btn btn-primary btn-sm")}</td></tr>
<tr><th scope="row"><span class="svc">DeleteMe</span><span class="bestfor">Closer fit: a named human expert</span></th><td data-label="Lowest published price" class="num">$129/yr<br>(1 person)</td><td data-label="Free option">Not listed on the plans page we read</td><td data-label="Where it works">US plans are for US residents</td><td class="go">{offer_link("deleteme", "home-glance", "See plans", "btn btn-primary btn-sm")}</td></tr>
<tr><th scope="row"><span class="svc">Aura</span><span class="bestfor">Closer fit: identity-theft bundle</span></th><td data-label="Lowest published price" class="num">$12/mo<br>Individual</td><td data-label="Free option">14-day trial</td><td data-label="Where it works">See Aura’s pricing page</td><td class="go">{offer_link("aura", "home-glance", "See plans", "btn btn-line btn-sm")}</td></tr>
</tbody></table></div>
<p class="table-foot">Prices come from each company’s own pages, read {PRICES}; other terms checked {CHECKED}. Both change, so each company’s site has the current price. “Closer fit” follows from published features, not from a hands-on test.</p>'''
    main = f'''
<section class="hero"><div class="wrap hero-grid">
<div>
<p class="meta">Free &middot; No sign-up &middot; Prices read {PRICES}</p>
<h1>Get your address off <span class="nw">people-search</span> sites.</h1>
<p class="dek">A two-minute checklist shows which kinds of brokers likely list you and links their official opt-out pages. Your answers never leave this browser.</p>
<div class="hero-actions">
<a class="btn btn-primary" href="/tools/data-broker-exposure-checklist/">Start the free checklist <span class="arrow" aria-hidden="true">&rarr;</span></a>
<a class="textlink" href="#services">Compare removal services</a>
</div>
<div class="facts" aria-label="About the checklist">
<div><b>10</b><span>questions, no name or email asked</span></div>
<div><b>0</b><span>answers sent to a server</span></div>
<div><b>20</b><span>official opt-out links to start with</span></div>
</div>
</div>
<div class="hero-art">{pic("hero-home", "Illustration: index cards with blacked-out lines flying out of an open card-catalog drawer.", "(min-width: 60rem) 50vw, 100vw", eager=True)}</div>
</div></section>

<section class="section ruled-top" aria-labelledby="what-h"><div class="wrap">
<div class="section-head"><h2 id="what-h">What data brokers usually have on file</h2><p>The checklist looks at five common kinds of databases. Here is what each one usually holds and where the data comes from.</p></div>
<div class="index">{cats}</div>
<p class="mt-6"><a class="btn btn-ink" href="/tools/data-broker-exposure-checklist/">Check which ones apply to you <span class="arrow" aria-hidden="true">&rarr;</span></a></p>
</div></section>

<section class="section ruled-top" id="services" aria-labelledby="svc-h"><div class="wrap">
<div class="section-head"><h2 id="svc-h">Removal services, side by side</h2><p>These companies send opt-out requests to brokers for you and repeat them when records come back. Here is what each one publishes.</p></div>
{glance}
</div></section>

<section class="section ruled-top" aria-labelledby="cmp-h"><div class="wrap">
<div class="section-head"><h2 id="cmp-h">The comparisons</h2><p>Each one starts with a quick answer, then shows every published fact with a date and a source.</p></div>
<div class="stories">
<article class="story"><a class="story-link" href="/compare/incogni-vs-deleteme/">{pic("compare-incogni-deleteme", "Illustration: a balance scale holding two equal stacks of envelopes.", "(min-width: 56rem) 45vw, 100vw")}
<span class="meta">Comparison &middot; prices read {PRICES}</span><h3>Incogni vs DeleteMe</h3>
<p>Incogni is cheaper to start and works in more countries. DeleteMe assigns a named privacy expert to every plan. What else separates them.</p></a></article>
<article class="story"><a class="story-link" href="/compare/optery-vs-incogni/">{pic("compare-optery-incogni", "Illustration: envelopes streaming into two different mailboxes.", "(min-width: 56rem) 45vw, 100vw")}
<span class="meta">Comparison &middot; prices read {PRICES}</span><h3>Optery vs Incogni</h3>
<p>Optery has a free tier and the lowest paid entry price we found, but only for US customers. Incogni covers the UK, EU and Canada.</p></a></article>
</div>
<ul class="guide-cards mt-6">
<li><a href="/best-data-removal-services/"><strong>All four, by situation</strong><span>Free start, lowest price, outside the US, a human, households, identity bundle</span></a></li>
<li><a href="/opt-out/"><strong>Do it yourself: opt-out guides</strong><span>Spokeo, Whitepages, Intelius and more, free</span></a></li>
<li><a href="/compare/deleteme-vs-optery/"><strong>DeleteMe vs Optery</strong><span>A human expert vs a free start</span></a></li>
<li><a href="/compare/aura-vs-incogni/"><strong>Aura vs Incogni</strong><span>Identity-protection bundle vs removal only</span></a></li>
</ul>
</div></section>

<section class="section ruled-top"><div class="wrap split">
<figure class="plate">{pic("section-regrowth", "Illustration: index cards sprouting from soil like weeds while a trowel pulls one out.", "(min-width: 56rem) 45vw, 100vw")}</figure>
<div class="measure">
<h2>Removal is not a one-time job</h2>
<p>You can opt out of a people-search site for free. The catch is that many brokers rebuild a listing later from the same public sources, so the record comes back. That is the whole business case for paid services: they keep sending the requests on a schedule.</p>
<p>If you have time, do the big sites yourself first. The checklist gives you the official opt-out pages. If you would rather not repeat it every few months, a service is the trade.</p>
<p class="mb-0"><a class="textlink" href="/tools/data-broker-exposure-checklist/">Get the opt-out list</a></p>
</div>
</div></section>

<section class="section ruled-top"><div class="wrap split flip">
<figure class="plate">{pic("about-method", "Illustration: a research desk with a notebook, ruler, stopwatch, calendar and redacted pages.", "(min-width: 56rem) 45vw, 100vw")}</figure>
<div>
<h2>How we work</h2>
<ol class="principles">
<li><div><strong>We quote what companies publish.</strong><span>Every price and coverage figure has a date and a link to the company’s own page.</span></div></li>
<li><div><strong>We say when we have not tested something.</strong><span>Hands-on removal tests are still pending. No star ratings or removal rates until we have measured them.</span></div></li>
<li><div><strong>Our tools do not phone home.</strong><span>The checklist runs in your browser. There is no account, no tracking pixel, and no name field.</span></div></li>
<li><div><strong>We tell you how we get paid.</strong><span>Some links may earn a commission later. That never changes the price you pay or which service fits your answers.</span></div></li>
</ol>
<p class="mt-5"><a class="textlink" href="/about/">Read the full methodology</a></p>
</div>
</div></section>

<section class="band"><div class="wrap">
<div><h2>Two minutes, nothing to sign up for</h2><p>Ten questions. Your answers stay in this browser tab and disappear when you close it.</p></div>
<a class="btn btn-primary" href="/tools/data-broker-exposure-checklist/">Start the checklist <span class="arrow" aria-hidden="true">&rarr;</span></a>
</div></section>
'''
    ld = [ORG, WEBSITE, {"@type": "WebPage", "@id": SITE + "/#webpage", "url": SITE + "/", "name": "Stealthy Apps: data-broker checklist and removal-service comparisons",
          "isPartOf": {"@id": SITE + "/#website"}, "dateModified": "2026-12-07", "primaryImageOfPage": SITE + "/assets/img/hero-home-1280.webp",
          "description": "A free client-side data-broker exposure checklist and comparisons of data-removal services based on published terms."}]
    return page("/", "Stealthy Apps: see where your data is sold, then compare removal services",
                "A free two-minute checklist that runs only in your browser, plus plain comparisons of Optery, Incogni, DeleteMe and Aura built from each company’s published terms.",
                main, og="home", ld=ld, preload_img=("hero-home", "(min-width: 60rem) 50vw, 100vw"))
