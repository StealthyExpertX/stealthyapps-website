"""v3 pages: data-removal hub, comparison round-up, service pages, two more comparisons, opt-out guides.
Every number here comes from the company page named in `sources`, read on the date shown. No ratings, no test claims."""
from layout import *
from pages_compare import compare, faq_html, faq_ld, INCOGNI, DELETEME, OPTERY

AURA = dict(key="aura", name="Aura", bestfor="Closer fit: identity-theft protection bundle")

def head(crumbs, h1, dek, img=None, alt="", meta=None, extra=""):
    cr = "".join((f'<a href="{u}">{n}</a><span aria-hidden="true">/</span>' if u else f'<span aria-current="page">{n}</span>') for n, u in crumbs)
    fig = f'<figure class="plate hide-img-sm">{pic(img, alt, "(min-width: 60rem) 34vw, 100vw", hide_sm=True)}</figure>' if img else ""
    by = f'<p class="honest">{"".join(f"<span>{m}</span>" for m in meta)}</p>' if meta else ""
    return f'''<header class="page-head"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb">{cr}</nav>
<div class="head-grid"><div><h1>{h1}</h1><p class="dek">{dek}</p>{by}{extra}</div>{fig}</div>
</div></header>'''

def src_list(sources):
    return '<ol class="sources">' + "".join((f'<li><a href="{u}" rel="nofollow noopener noreferrer">{t}</a>{n}</li>' if u else f'<li>{t}{n}</li>') for t, u, n in sources) + '</ol>'

def art_ld(path, headline, desc, img, about=None):
    d = {"@type": "Article", "headline": headline, "url": SITE + path, "description": desc,
         "image": [SITE + f"/assets/img/{img}-1280.webp"], "datePublished": MODIFIED, "dateModified": MODIFIED,
         "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}}
    if about: d["about"] = about
    return d

# ---------------------------------------------------------------- service facts
S = {
 "optery": dict(name="Optery", url="https://www.optery.com/pricing/", img="svc-optery",
   alt="Illustration: a magnifying glass over a map while tweezers lift one pin off it.",
   one="A US-only removal service with a free plan and the lowest published paid price of the four we cover.",
   entry="Free Basic; Core $3.99/mo or $39/yr", entry_short="Free, or $39/yr", countries="USA only (per Optery’s affiliate FAQ)",
   coverage="375+ sites on Core (150+ without “Expanded Reach”); up to 615+ on Ultimate", human="Privacy Agent on Extended and Ultimate; Core is fully automated",
   guarantee="30-day money-back guarantee on paid plans", free="Yes: Free Basic (self-service tools + exposure report)",
   plans=[("Free Basic", "Free", "Exposure report with screenshots, Google and Bing scan, self-service removal tools."),
          ("Core", "$3.99/mo, or $39/yr", "Automated removals from 375+ sites (150+ without Expanded Reach); one name and one city/state for removals; monthly scans."),
          ("Extended", "$14.99/mo, or $12.42/mo yearly", "550+ sites (325+ without Expanded Reach); human Privacy Agent; before/after screenshot reports about every 90 days; home blurring on Google Maps and Apple Maps."),
          ("Ultimate", "$24.99/mo, or $20.70/mo yearly", "615+ sites (390+ without Expanded Reach); unlimited custom removal requests for 930+ sites total after 30 days; outdated-content tool submissions to search engines; priority email support.")],
   good=["Free plan that shows where you are listed, with screenshots", "Lowest published paid entry: $39 a year for Core", "Clear limits printed on the pricing page (names, cities, Expanded Reach)", "Human Privacy Agent from the Extended tier"],
   watch=["Customers supported in the USA only, per its affiliate FAQ", "Core removes for one name and one city/state", "Site counts drop sharply without Expanded Reach (375+ → 150+ on Core)"],
   who="Optery says it is headquartered in the San Francisco Bay Area and operates as a fully remote team. Its pricing page lists a 30-day money-back guarantee on paid plans.",
   sources=[("Optery pricing", "https://www.optery.com/pricing/", f", read {PRICES}."), ("Optery affiliate program FAQ (customer countries)", "https://www.optery.com/affiliate-program/", f", read {PRICES}."), ("Optery About Us", "https://www.optery.com/about-us/", f", read {PRICES}.")],
   compares=[("Optery vs Incogni", "/compare/optery-vs-incogni/"), ("DeleteMe vs Optery", "/compare/deleteme-vs-optery/")]),
 "incogni": dict(name="Incogni", url="https://incogni.com/pricing", img="svc-incogni",
   alt="Illustration: sealed envelopes flying outward from a desk globe.",
   one="An automated removal service that sells in the US, UK, EU, Canada and several other countries, with one broker list on every plan.",
   entry="Standard $7.99/mo billed yearly ($95.88)", entry_short="$95.88/yr", countries="US, UK, EU, Canada, Isle of Man, Switzerland, Norway, Iceland, Liechtenstein",
   coverage="420+ data broker sites on every plan", human="24/7 live chat on all plans; live phone support on Unlimited plans",
   guarantee="Money-back guarantee on all plans", free="No free plan",
   plans=[("Standard", "$7.99/mo billed yearly ($95.88); $15.98/mo month-to-month", "Automated, recurring removal requests to 420+ data brokers; 24/7 live chat."),
          ("Unlimited", "$14.99/mo billed yearly ($179.88)", "Adds an exposure scanner, unlimited custom removal requests, a Privacy Score and live phone support."),
          ("Family", "$15.99/mo billed yearly ($191.88)", "Standard features for up to 5 members."),
          ("Family Unlimited", "$22.99/mo billed yearly ($275.88)", "Unlimited features for up to 5 members, with family account management."),
          ("Protect", f"$20.74/mo billed yearly ($248.88), read {CHECKED}", "Data removal plus identity-theft protection; US only.")],
   good=["Widest published country list of the four", "Month-to-month billing available", "24/7 live chat on every plan", "Family plan for up to 5 people"],
   watch=["No free plan", "Custom removals and phone support need an Unlimited plan", "Protect (identity features) is US only"],
   who="Incogni’s About page says it is owned by Surfshark, the VPN company. Its site footer names Incogni Inc. of Mission Viejo, California. It says it is SOC 2 Type 2 compliant; that is its claim, which we have not audited.",
   sources=[("Incogni pricing", "https://incogni.com/pricing", f", prices read {PRICES}; countries, support and Protect read {CHECKED}."), ("Incogni About Us", "https://incogni.com/about-us", f", read {PRICES}.")],
   compares=[("Incogni vs DeleteMe", "/compare/incogni-vs-deleteme/"), ("Optery vs Incogni", "/compare/optery-vs-incogni/"), ("Aura vs Incogni", "/compare/aura-vs-incogni/")]),
 "deleteme": dict(name="DeleteMe", url="https://joindeleteme.com/privacy-protection-plans/", img="svc-deleteme",
   alt="Illustration: a hand signing letters under a desk lamp beside a sealed envelope.",
   one="An annual US service that assigns a personal privacy expert to every plan and sends quarterly reports.",
   entry="$129/yr for 1 person", entry_short="$129/yr", countries="US plans are for U.S. residents only",
   coverage="“All major data broker websites” (no single number on the plans page)", human="A personal DeleteMe expert on every plan",
   guarantee="“100% Satisfaction Guarantee” (read the refund terms)", free="No free plan",
   plans=[("1 person", "$129/yr (1 year) or $209 (2 years)", "Personal DeleteMe expert, quarterly privacy reports, new opt-outs added during the year."),
          ("2 people", "$229/yr (1 year) or $349 (2 years)", "Adds unlimited aliases, previous names and emails; email and phone masking; custom removal requests; email, chat and phone support."),
          ("4 people (Family)", "$329/yr (1 year) or $499 (2 years)", "Same additions as the 2-person plan, for four people.")],
   good=["A named human expert on every plan", "Household plans for 2 and 4 people", "Quarterly privacy reports", "Two-year plans lower the yearly cost"],
   watch=["US residents only on the US plans", "Annual or two-year billing only; renews automatically", "No single broker count published next to the plans"],
   who="DeleteMe’s plans page says the service is built and run by Abine, Inc., has operated since 2010, and offers a “100% Satisfaction Guarantee”.",
   sources=[("DeleteMe privacy protection plans", "https://joindeleteme.com/privacy-protection-plans/", f", prices read {PRICES} on the 1-year and 2-year toggles.")],
   compares=[("Incogni vs DeleteMe", "/compare/incogni-vs-deleteme/"), ("DeleteMe vs Optery", "/compare/deleteme-vs-optery/")]),
 "aura": dict(name="Aura", url="https://www.aura.com/pricing", img="svc-aura",
   alt="Illustration: an umbrella sheltering a house, a card, a padlock and an envelope from rain.",
   one="An identity-theft protection bundle (credit monitoring, insurance, VPN, antivirus) that now includes data removal from 525+ sites.",
   entry="Individual $12/mo", entry_short="$12/mo", countries="Not stated on the pricing page we read",
   coverage="525+ data brokers, people-search sites and junk-mailers, plus Google search results", human="Support details not compared yet",
   guarantee="14-day free trial; 60-day money-back guarantee on annual plans", free="14-day free trial",
   plans=[("Individual", "$12/mo", "1 adult, 10 devices, $1M identity-theft insurance, 3-bureau credit monitoring, VPN, antivirus, password manager, data removal from 525+ sites."),
          ("Couple", "$22/mo", "2 adults, same feature list."),
          ("Family", "$32/mo", "5 adults and unlimited kids.")],
   good=["Data removal bundled with credit monitoring and identity-theft insurance", "Couple and family plans", "14-day free trial and a 60-day money-back guarantee on annual plans"],
   watch=["You pay for a full security suite, not just removal", "The pricing page does not say whether $12/mo is the monthly or annual-billing rate; check at checkout", "Insurance has terms and limits; read the policy summary before relying on it"],
   who="Aura’s About page says it was founded in 2017 as iSubscribed.",
   sources=[("Aura pricing", "https://www.aura.com/pricing", f", read {PRICES}."), ("Aura About", "https://www.aura.com/about", f", read {PRICES}.")],
   compares=[("Aura vs Incogni", "/compare/aura-vs-incogni/")]),
}
ORDER = ["optery", "incogni", "deleteme", "aura"]

def svc_table(placement):
    rows = "".join(f'''<tr><th scope="row"><a class="svc" href="/services/{k}/">{S[k]['name']}</a></th><td data-label="Entry price" class="num">{S[k]['entry']}</td><td data-label="Free option">{S[k]['free']}</td><td data-label="Coverage (their number)">{S[k]['coverage']}</td><td data-label="Where it sells">{S[k]['countries']}</td><td class="go">{offer_link(k, placement, "See plans", "btn btn-line btn-sm")}</td></tr>''' for k in ORDER)
    return f'''<div class="table-scroll"><table class="glance wide">
<caption class="visually-hidden">Four data-removal services, published terms. Prices read {PRICES}.</caption>
<thead><tr><th scope="col">Service</th><th scope="col">Entry price</th><th scope="col">Free option</th><th scope="col">Coverage (their number)</th><th scope="col">Where it sells</th><th scope="col"><span class="visually-hidden">Link</span></th></tr></thead>
<tbody>{rows}</tbody></table></div>'''

# ---------------------------------------------------------------- service page
def service(k):
    from facts import ROWS, ENTRY, ENTRY_SUB
    s = S[k]; n = s['name']
    ladder = "".join(f'<li><b>{p}</b><span class="p">{pr}</span><span class="d">{d}</span></li>' for p, pr, d in s['plans'])
    good = "".join(f"<li>{ico('yes', 'i-yes')}<span>{x}</span></li>" for x in s['good'])
    watch = "".join(f"<li>{ico('warn')}<span>{x}</span></li>" for x in s['watch'])
    comps = "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in s['compares'])
    others = "".join(f'<li><a href="/services/{o}/">{S[o]["name"]}</a></li>' for o in ORDER if o != k)
    icons = {"Free plan": "free", "Sells outside the US": "globe", "A person on your case": "person", "Money-back terms": "refund"}
    full = {"Free plan": s['free'], "Sells outside the US": s['countries'], "A person on your case": s['human'], "Money-back terms": s['guarantee']}
    sc = "".join(f'<li>{ico(STATE[v[k][0]][0], STATE[v[k][0]][1], STATE[v[k][0]][2])}<b>{r}</b><span>{full[r]}</span></li>' for r, v in ROWS)
    sc += f'<li>{ico("list")}<b>Sites covered (their count)</b><span>{s["coverage"]}</span></li>'
    faqs = [(f"Is {n} legit?", f"{s['who']} We haven’t tested its removal results."),
            (f"How much does {n} cost?", f"{s['entry']}, per its pricing page read {PRICES}."),
            (f"Does {n} have a free plan?", s['free'] + "."),
            (f"Where does {n} work?", s['countries'] + "."),
            (f"Have you tested {n}?", "Not yet. When we do, we will publish the dates, what we measured and what we could not verify.")]
    worth = f'''<h3>Who runs it</h3><p>{s['who']}</p><h3>Is it worth it?</h3><p>Doing it yourself is free: the <a href="/opt-out/">opt-out guides</a> and the <a href="/tools/data-broker-exposure-checklist/">checklist</a> cover the biggest sites. A service is the trade if you don’t want to repeat requests every few months.</p>'''
    main = f'''<article>
{head([("Home", "/"), ("Removal services", "/data-removal/"), (n, None)], f"{n}: plans, prices and fine print", s['one'], s['img'], s['alt'], extra=tested_box())}
<div class="wrap">
<section class="verdict" aria-labelledby="v-h" data-sticky-trigger>
<div><h2 id="v-h">Lowest price</h2><p class="big">{ENTRY[k]}</p><p class="fine mb-0">{ENTRY_SUB[k]}</p>{offer_link(k, "verdict", f"See {n} plans", "btn btn-primary btn-block")}</div>
<div><h3 class="visually-hidden">Key terms</h3><ul class="score">{sc}</ul></div>
</section>
<section class="blk-tight" aria-labelledby="plans-h"><div class="two">
<div><h2 id="plans-h">Every plan</h2><p class="fine">From {n}’s pricing page, read {PRICES}.</p></div>
<ul class="ladder">{ladder}</ul></div></section>
<section class="blk-tight gw" aria-label="Strengths and limits, on paper"><div><h3>Good, on paper</h3><ul class="ticks">{good}</ul></div><div><h3>Watch for</h3><ul class="ticks">{watch}</ul></div></section>
<section class="blk-tight" aria-labelledby="more-h"><h2 id="more-h" class="visually-hidden">More detail</h2>
{more("Who runs it, and is it worth it", worth)}
{more(f"Questions ({len(faqs)})", qa_list(faqs), id_="faq")}
{more("Sources", src_list(s['sources']), id_="sources")}
</section>
<section class="blk-tight" aria-labelledby="rel-h"><h2 id="rel-h">Compare {n}</h2><ul class="related">{comps}<li><a href="/best-data-removal-services/">All four side by side</a></li>{others}</ul></section>
</div></article>'''
    sticky = f'''<div class="sticky-cta" id="sticky-cta" role="region" aria-label="Official plans"><div class="wrap"><p><b>{n}: {s['entry_short']}</b><span>Prices change. Check the live page.</span></p><div class="btns">{offer_link(k, "sticky", "See plans", "btn btn-primary btn-sm")}</div></div></div>'''
    path = f"/services/{k}/"; title = f"{n} review 2026: plans, prices and fine print (documented, not yet tested)"
    desc = f"{n}’s published plans, prices, coverage, countries and refund terms, with sources. {s['entry']}. Prices read {PRICES}. No hands-on test yet."
    ld = [ORG, art_ld(path, f"{n}: plans, prices and fine print", desc, s['img'], {"@type": "Organization", "name": n, "url": s['url']}),
          crumbs_ld([("Home", "/"), ("Removal services", "/data-removal/"), (n, path)]), faq_ld(faqs)]
    return page(path, title, desc, main, og=f"svc-{k}", ld=ld, og_type="article", sticky=sticky)

# ---------------------------------------------------------------- hub
def hub():
    from facts import svc_matrix, svc_prices, svc_coverage, PRICE_NOTE, COVER_NOTE
    guides = "".join(f'<li><a href="/opt-out/{g}/">{ico(guide_icon(GUIDES[g]))}<span><b>{GUIDES[g]["name"]}</b><span>{GUIDES[g]["short"]}</span></span></a></li>' for g in GUIDES)
    why = "<p>People-search sites build profiles from public records (property, voter and court files), marketing lists and other brokers. Opting out hides one profile on one site. When a new record arrives, the site can build a new profile. Spokeo’s own opt-out page says your information “may reappear” and asks you to check regularly. That repeat work is what removal services charge for.</p>"
    main = f'''
{head([("Home", "/"), ("Removal services", None)], "Data removal, explained", "How listings get made, three ways off them, and what each service publishes.", "hub-removal", "Illustration: papers flying out of an open filing-cabinet drawer.", extra=tested_box())}
<section class="blk-tight" aria-labelledby="ways-h"><div class="wrap">
<h2 id="ways-h">Three ways off</h2>
<div class="scale"><div class="scale-axis" aria-hidden="true"><span>Costs your time</span><span>Costs money</span></div>
<ol>
<li><b><a href="/opt-out/">Do it yourself</a></b><span>Free. Repeat every few months.</span></li>
<li><b><a href="/tools/data-broker-exposure-checklist/">Both</a></b><span>Big sites now, decide later.</span></li>
<li><b><a href="/best-data-removal-services/">Pay a service</a></b><span>From {S['optery']['entry_short']} (Optery, US only).</span></li>
</ol></div>
</div></section>
<section class="blk blk-wash" id="services" aria-labelledby="svc-h"><div class="wrap">
<h2 id="svc-h">The four services we cover</h2>
<div class="two mt-5">
<div><h3>Lowest published price</h3>{svc_prices()}{PRICE_NOTE}</div>
<div><h3>Sites covered, by their count</h3>{svc_coverage()}{COVER_NOTE}</div>
</div>
<div class="mt-6">{svc_matrix()}</div>
<p class="mt-5"><a class="btn btn-ink" href="/best-data-removal-services/">Which one fits your situation</a></p>
</div></section>
<section class="blk blk-ink" aria-labelledby="flow-h"><div class="wrap">
<h2 id="flow-h">How a listing gets made</h2>{FLOW}
<h2 class="mt-6">And why it comes back</h2>{CYCLE}
</div></section>
<section class="blk-tight" aria-labelledby="go-h"><div class="wrap">
<div class="two"><div><h2 id="go-h">Opt-out guides</h2><p><a href="/opt-out/">All 20 official opt-out links</a></p>
<h3 class="mt-6">Head to head</h3><ul class="related"><li><a href="/compare/incogni-vs-deleteme/">Incogni vs DeleteMe</a></li><li><a href="/compare/optery-vs-incogni/">Optery vs Incogni</a></li><li><a href="/compare/deleteme-vs-optery/">DeleteMe vs Optery</a></li><li><a href="/compare/aura-vs-incogni/">Aura vs Incogni</a></li></ul></div>
<ul class="guide-grid">{guides}</ul></div>
<div class="mt-6">{more("Why listings come back", why)}</div>
</div></section>'''
    desc = f"How data removal works, the three ways to get off people-search sites, and the published prices, coverage and countries of Optery, Incogni, DeleteMe and Aura. Prices read {PRICES}."
    ld = [ORG, {"@type": "CollectionPage", "name": "Data removal, explained", "url": SITE + "/data-removal/", "description": desc, "dateModified": MODIFIED},
          {"@type": "ItemList", "name": "Data-removal services covered", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": S[k]['name'], "url": SITE + f"/services/{k}/"} for i, k in enumerate(ORDER)]},
          crumbs_ld([("Home", "/"), ("Removal services", "/data-removal/")])]
    return page("/data-removal/", "Data removal services and opt-out guides (2026) | Stealthy Apps", desc, main, og="hub", ld=ld)

def guide_icon(d):
    t = d["short"].lower()
    return "mail" if "email" in t else ("link" if "url" in t else ("phone" if "phone" in t else "form"))

# ---------------------------------------------------------------- round-up
PICKS = [
 ("free", "Start free, US", "optery", "Optery Free Basic", "The only free plan of the four: an exposure report and self-service tools.", "Free", "free"),
 ("cheap", "Lowest price, US", "optery", "Optery Core", "375+ sites; one name and one city/state. 150+ sites without Expanded Reach.", "$39/yr or $3.99/mo", "tag"),
 ("intl", "Outside the US", "incogni", "Incogni Standard", "Lists the UK, EU, Canada, Switzerland, Norway and more.", "$95.88/yr", "globe"),
 ("human", "A person on your case", "deleteme", "DeleteMe", "A personal privacy expert on every plan, plus quarterly reports.", "$129/yr, 1 person", "person"),
 ("family", "Households", "incogni", "Incogni Family Unlimited", "Up to 5 members. DeleteMe: 4 people for $329/yr. Aura Family: 5 adults, $32/mo.", "$275.88/yr", "house"),
 ("bundle", "Identity-theft cover too", "aura", "Aura Individual", "Credit monitoring, $1M insurance, VPN and antivirus, plus removal from 525+ sites.", "$12/mo, 14-day trial", "shield"),
]
def roundup():
    from facts import svc_matrix, svc_prices, svc_coverage, PRICE_NOTE, COVER_NOTE
    rows = "".join(f'''<li id="{pid}">{ico(icon)}<h3>{label}</h3><div><span class="pick-name"><a href="/services/{k}/">{title}</a></span><span class="why">{why}</span></div><div><span class="price">{price}</span>{offer_link(k, "roundup-" + pid, f"See {S[k]['name']} plans", "btn btn-primary btn-sm btn-block")}</div></li>''' for pid, label, k, title, why, price, icon in PICKS)
    faqs = [("What is the best data removal service?", "By published terms: Optery to start free or pay least (US only), Incogni outside the US, DeleteMe for a named person, Aura if you also want identity-theft insurance. We haven’t ranked removal results; we haven’t tested them."),
            ("Are data removal services worth it?", "They save repeat work. Opting out yourself is free, but sites re-list people, so it has to be repeated. Try the free opt-out guides first."),
            ("Why no star ratings?", "Stars would imply we measured something. We haven’t yet, so we compare what each company publishes and say so."),
            ("How often are prices checked?", f"Prices on this page were read on {PRICES}. Every service page links the pricing page it came from.")]
    how = f"<p>Each pick rests on one published fact: a free plan, the lowest price, the country list, a named human, household pricing or bundled identity protection. Pricing pages were read {PRICES} and are linked. Commissions play no part; tracked links aren’t live, and won’t change these rules when they are.</p><p>A pick changes if a hands-on test, a price change or a new country list says it should.</p>"
    main = f'''
{head([("Home", "/"), ("Compare", None)], "Data removal services compared", "Pick your situation. The service whose published terms fit it is on the right.", "roundup-shelf", "Illustration: a locked mailbox, a shredder, a shield, a magnifier and an eraser on a shelf.", extra=tested_box())}
<div class="wrap">
<section aria-labelledby="picks-h" data-sticky-trigger><h2 id="picks-h" class="visually-hidden">Picks by situation</h2><ul class="decide">{rows}</ul></section>
<section class="blk" aria-labelledby="all-h"><h2 id="all-h">All four, side by side</h2>
<div class="two mt-5"><div><h3>Lowest published price</h3>{svc_prices()}{PRICE_NOTE}</div><div><h3>Sites covered, by their count</h3>{svc_coverage()}{COVER_NOTE}</div></div>
<div class="mt-6">{svc_matrix()}</div></section>
<section class="blk-tight" aria-labelledby="more-h"><h2 id="more-h" class="visually-hidden">More detail</h2>
{more("How we picked", how, id_="how")}
{more(f"Questions ({len(faqs)})", qa_list(faqs), id_="faq")}
{more("Sources", src_list([x for k in ORDER for x in S[k]['sources'][:1]]), id_="sources")}
</section>
<section class="blk-tight" aria-labelledby="rel-h"><h2 id="rel-h">Head to head</h2><ul class="related"><li><a href="/compare/incogni-vs-deleteme/">Incogni vs DeleteMe</a></li><li><a href="/compare/optery-vs-incogni/">Optery vs Incogni</a></li><li><a href="/compare/deleteme-vs-optery/">DeleteMe vs Optery</a></li><li><a href="/compare/aura-vs-incogni/">Aura vs Incogni</a></li><li><a href="/opt-out/">Or do it yourself: opt-out guides</a></li></ul></section>
</div>'''
    desc = f"Data removal services compared by situation: free start, lowest price, outside the US, a human expert, households, identity-theft bundle. Optery, Incogni, DeleteMe, Aura. Prices read {PRICES}."
    ld = [ORG, art_ld("/best-data-removal-services/", "Data removal services compared: which one fits you", desc, "roundup-shelf"),
          {"@type": "ItemList", "name": "Data removal picks by situation", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f"{label}: {title}", "url": SITE + f"/services/{k}/"} for i, (pid, label, k, title, why, price, icon) in enumerate(PICKS)]},
          crumbs_ld([("Home", "/"), ("Compare", "/best-data-removal-services/")]), faq_ld(faqs)]
    return page("/best-data-removal-services/", "Best data removal services (2026): picks by situation, from published terms", desc, main, og="roundup", ld=ld, og_type="article")

# ---------------------------------------------------------------- two more comparisons
OPT2 = dict(OPTERY, price_short="Free Basic &middot; Core $39/yr", price_long="<b>Free</b> Basic &middot; Core <b>$39/yr</b> or $3.99/mo &middot; Extended $14.99/mo &middot; Ultimate $24.99/mo",
  summary="Starts free with an exposure report and self-service tools. Paid tiers automate removals; a human Privacy Agent arrives on Extended ($14.99/mo).",
  pros=["Free Basic plan", "Core: 375+ sites for $39/yr", "Privacy Agent on Extended and Ultimate", "30-day money-back guarantee on paid plans"],
  cons=["USA only, per its affiliate FAQ", "Core: one name and one city/state", "No human on Core"])
DM2 = dict(DELETEME, price_short="$129/yr for 1 person", price_long="<b>$129/yr</b> for 1 person &middot; $229 for 2 &middot; $329 for 4 &middot; 2-year from $209",
  summary="A personal DeleteMe expert on every plan and quarterly privacy reports. Household plans for 2 and 4 people.",
  pros=["Personal expert on every plan", "Quarterly privacy reports", "2- and 4-person plans", "Since 2010, per its plans page"],
  cons=["US residents only", "Annual or 2-year billing only", "No published broker count"])
DVO = dict(path="/compare/deleteme-vs-optery/", og="deleteme-vs-optery", img="compare-deleteme-optery", published=MODIFIED,
  img_alt="Illustration: a hand posting one letter beside a conveyor belt of envelopes.",
  h1="DeleteMe vs Optery", title="DeleteMe vs Optery (2026): a human expert vs a free start, compared",
  desc=f"DeleteMe vs Optery from published terms: prices, human help, coverage, limits and refund terms. Quick answer first. Prices read {PRICES}. No hands-on test yet.",
  dek="Both are US services. DeleteMe puts a personal expert on every plan from $129 a year. Optery starts free and automates removals from $39 a year, with a human from its Extended tier.",
  a=dict(DM2, choose_if=["You want a named person handling your removals from day one", "You need one plan for 2 or 4 people", "You prefer quarterly reports over a dashboard"]),
  b=dict(OPT2, choose_if=["You want to see where you are listed before paying anything", "You want the lowest published paid price ($39/yr)", "You are fine with automation, or will pay for Extended to get a human"]),
  verdict_foot="",
  rows=[("Cheapest plan, 1 person", "<strong>$129/yr</strong> (1 year) or $209 for 2 years.", "Free Basic; Core <strong>$39/yr</strong> or $3.99/mo."),
        ("Human help", "Personal DeleteMe expert on every plan.", "Core fully automated; Privacy Agent on Extended ($14.99/mo) and Ultimate."),
        ("Coverage (their number)", "“All major data broker websites”, no single number.", "Core 375+ (150+ without Expanded Reach); Extended 550+; Ultimate 615+."),
        ("Names and addresses", "Unlimited aliases, previous names and emails on 2- and 4-person plans.", "Core: 1 name and 1 city/state for removals. Higher tiers widen this; see the pricing page."),
        ("Reports", "Quarterly privacy reports.", "Exposure reports; before/after screenshot reports about every 90 days on Extended."),
        ("Refunds", "“100% Satisfaction Guarantee.”", "30-day money-back guarantee on paid plans."),
        ("Countries", "US plans: U.S. residents only.", "USA only, per its affiliate FAQ.")],
  body=f'''<h2>The short version</h2>
<p>If you want a person, DeleteMe includes one on every plan; Optery charges $14.99 a month (Extended) for its Privacy Agent. If you want to start free or pay least, Optery’s Free Basic and $39-a-year Core plans are the cheapest published options of the services we cover.</p>
<h2>Comparing like with like</h2>
<p>Optery Extended ($12.42 a month billed yearly, about $149 a year) is the closer match to DeleteMe’s 1-person plan ($129 a year): both include a human. Optery publishes a site count (550+ on Extended); DeleteMe does not publish one number. Neither figure tells you how many of your listings will come down.</p>
<h2>Can you skip both?</h2><p>Yes. The <a href="/opt-out/">opt-out guides</a> cover the biggest sites for free. Expect to repeat the work.</p>''',
  faqs=[("Have you tested DeleteMe and Optery?", "Not yet. This page compares what each company publishes, with sources."),
        ("Which is cheaper?", f"Optery: Free Basic, or Core at $39/yr. DeleteMe: $129/yr for one person. Prices read {PRICES}."),
        ("Which one has a human?", "DeleteMe on every plan. Optery on Extended and Ultimate."),
        ("Do they work outside the US?", "DeleteMe’s US plans are for U.S. residents; Optery says USA only. Outside the US, see <a href=\"/services/incogni/\">Incogni</a>.")],
  sources=[S['deleteme']['sources'][0], S['optery']['sources'][0], S['optery']['sources'][1]], related=("", ""))

AUR2 = dict(AURA, price_short="Individual $12/mo &middot; 14-day free trial", price_long="<b>$12/mo</b> Individual &middot; Couple $22/mo &middot; Family $32/mo",
  summary="An identity-theft protection suite with data removal from 525+ sites included, plus credit monitoring, insurance, VPN and antivirus.",
  pros=["Removal from 525+ sites, their number", "3-bureau credit monitoring and $1M insurance (Individual)", "14-day free trial", "60-day money-back guarantee on annual plans"],
  cons=["You pay for a full suite", "Billing period for $12/mo not stated on the pricing page", "Country availability not stated on the pricing page"])
INC2 = dict(INCOGNI, price_short="Standard $7.99/mo billed yearly ($95.88)", price_long="<b>$7.99/mo</b> Standard, billed yearly ($95.88) &middot; $15.98 month-to-month",
  summary="Data removal only: 420+ brokers on every plan, recurring requests, and a broad country list.",
  pros=["420+ brokers on every plan", "Sells in the US, UK, EU, Canada and more", "Month-to-month option", "24/7 live chat"],
  cons=["No free plan or trial", "Custom requests need Unlimited", "Identity features (Protect) US only"])
AVI = dict(path="/compare/aura-vs-incogni/", og="aura-vs-incogni", img="compare-aura-incogni", published=MODIFIED,
  img_alt="Illustration: a single eraser beside an open toolbox holding a shield, padlock, key and eraser.",
  h1="Aura vs Incogni", title="Aura vs Incogni (2026): identity-protection bundle vs removal-only, compared",
  desc=f"Aura vs Incogni from published terms: what each includes, prices, coverage, trials and refunds. Quick answer first. Prices read {PRICES}. No hands-on test yet.",
  dek="Incogni does one job, data removal, from $95.88 a year and sells outside the US. Aura is an identity-theft protection suite that includes removal from 525+ sites, from $12 a month.",
  a=dict(AUR2, choose_if=["You also want credit monitoring and identity-theft insurance", "You want a free trial before paying", "You would use the VPN, antivirus and password manager"]),
  b=dict(INC2, choose_if=["You only want data removal, not a security suite", "You live outside the US", "You want month-to-month billing"]),
  verdict_foot="",
  rows=[("What it is", "Identity-theft protection suite with data removal included.", "Data-removal service."),
        ("Entry price", "<strong>$12/mo</strong> Individual (1 adult).", "<strong>$7.99/mo</strong> billed yearly ($95.88); $15.98 month-to-month."),
        ("Removal coverage (their number)", "525+ brokers, people-search sites and junk-mailers, plus Google results.", "420+ data broker sites on every plan."),
        ("Also included", "3-bureau credit monitoring, $1M insurance, VPN, antivirus, password manager.", "Unlimited plans add an exposure scanner, custom requests and a Privacy Score."),
        ("Households", "Couple $22/mo; Family $32/mo (5 adults, unlimited kids).", "Family Unlimited $22.99/mo billed yearly, up to 5 members."),
        ("Trial and refunds", "14-day free trial; 60-day money-back guarantee on annual plans.", "No free trial; money-back guarantee on all plans."),
        ("Countries", "Not stated on the pricing page.", "US, UK, EU, Canada, Isle of Man, Switzerland, Norway, Iceland, Liechtenstein.")],
  body='''<h2>The short version</h2>
<p>If removal is all you want, Incogni is the narrower and cheaper published option, and it sells in more countries. If you would also pay for credit monitoring and identity-theft insurance, Aura bundles removal into that suite, and the 14-day trial lets you look before paying.</p>
<h2>What the counts mean</h2><p>Aura says 525+ sites; Incogni says 420+. Each company counts its own list, which may include different kinds of sites (Aura names junk-mailers and Google results). A bigger number is not proof of more removals for you.</p>''',
  faqs=[("Have you tested Aura and Incogni?", "Not yet. This page compares what each company publishes, with sources."),
        ("Is Aura cheaper than Incogni?", f"Not for removal alone: Incogni Standard is $95.88 a year; Aura Individual is listed at $12 a month. Aura includes more than removal. Prices read {PRICES}."),
        ("Does Aura remove data from people-search sites?", "Its pricing page says data removal from 525+ data brokers, people-search sites and junk-mailers, plus Google search results, on its plans."),
        ("Which works outside the US?", "Incogni lists the UK, EU, Canada and more. Aura’s pricing page does not state countries.")],
  sources=[S['aura']['sources'][0], S['incogni']['sources'][0]], related=("", ""))

# ---------------------------------------------------------------- opt-out guides (read Dec 8; we did not submit requests)
GUIDES = {
 "spokeo": dict(name="Spokeo", short="Profile URL + email confirmation", url="https://www.spokeo.com/optout",
   needs=["The URL of your Spokeo profile (search your name on spokeo.com first)", "An email address for the confirmation link"],
   steps=["Search your name on spokeo.com and open the listing that is you.", "Copy the profile URL from the address bar. Spokeo’s example looks like spokeo.com/Smith-Sample/Houston/TX/p12345678.", "Open the opt-out page, paste the URL and enter your email address, then press Opt Out.", "Click the confirmation link Spokeo emails you.", "Repeat for every listing that is you. Spokeo says each profile has its own URL and must be opted out separately."],
   says=["Requests are processed “in 24-48 hours”, depending on the request.", "Opting out does not remove data from the original source.", "Your information “may reappear on Spokeo in the future without notice”, so check again regularly.", "Spokeo lists privacy@spokeo.com for questions."]),
 "whitepages": dict(name="Whitepages", short="Profile URL, 5-step form", url="https://www.whitepages.com/suppression-requests",
   needs=["The URL of your Whitepages profile"],
   steps=["Search your name on whitepages.com and open the listing that is you.", "Copy the profile URL.", "Open the suppression-request page. It says opting out has your listing removed from the Whitepages website, and shows the process as five steps.", "Paste the URL in step 1 and follow the remaining steps on screen."],
   says=["The form is labeled “Step 1 of 5”; we did not go past step 1, so later steps (such as phone verification) are not described here.", "The Whitepages footer links to 411.com and PeopleSearch.com; search those sites separately."]),
 "peopleconnect": dict(name="Intelius, TruthFinder, Instant Checkmate and US Search", short="One free tool for four sites",
   h1="How to opt out of Intelius and three sister sites", dek="One free PeopleConnect form also covers TruthFinder, Instant Checkmate and US Search. Steps from its own page.", url="https://www.intelius.com/opt-out",
   needs=["An email address (you get a verification link)"],
   steps=["Open the PeopleConnect Suppression Center (the Intelius, TruthFinder and Instant Checkmate opt-out pages all lead to it).", "Enter your email address and agree to the terms; you will get a verification email.", "Follow the link in the email to find and suppress your Background Report."],
   says=["The tool is free and covers name searches on TruthFinder, Instant Checkmate, Intelius and US Search.", "It does not apply to Classmates.com, and your name may still appear in phone, address or email reports.", "It does not remove the data from the original sources.", "Judges, law-enforcement officers and other protected persons can email a separate request; the page lists the details required."]),
 "fastpeoplesearch": dict(name="FastPeopleSearch", short="Email link, then a form that matches your record", url="https://www.fastpeoplesearch.com/removal",
   needs=["Your first and last name (middle name optional)", "An email address", "The details on the record you want removed, for the second form"],
   steps=["Open the removal page, choose whether you are the subject or an authorized agent, and enter your name and email. Complete the captcha.", "Click the link FastPeopleSearch emails you. It expires: the page says to request a new one if you wait more than 24 hours.", "Fill in the opt-out form so it matches the record you want removed.", "You get a confirmation page and a confirmation email."],
   says=["“Please allow 3 days for your record to be fully removed.”", "Leaving out or giving inaccurate information “will only hinder the opt-out process.”"]),
}

GUIDES.update({
 "beenverified": dict(name="BeenVerified", short="Search your record, then confirm by email", url="https://www.beenverified.com/app/optout/search",
   needs=["Your first and last name, and your state (optional)", "An email address for the verification link"],
   steps=["Open the opt-out search page. It may show a short security check first.", "Enter your first name, last name and state, then press Search.", "Find your record in the results and press “Proceed to Opt Out”.", "Enter your email address. BeenVerified sends a verification email.", "Click the link in that email. BeenVerified says a confirmation email follows once the record is opted out."],
   unseen="We saw steps 1 to 3. Steps 4 and 5 are from BeenVerified’s own description; we did not enter an email, so we have not seen those screens.",
   says=["No membership and no payment are needed.", "Changes show “the next time our server refreshes. In most cases, this will take 24 hours.”", "Only one record can be removed through the online form; for more, email privacy@beenverified.com.", "Your name may still appear in BeenVerified’s property and contact searches, which have their own links.", "A record can reappear if a data partner sends a new record that doesn’t match the one you removed."],
   alts=["Email privacy@beenverified.com (more than one record, or protected persons such as judges under Daniel’s Law)."]),
 "radaris": dict(name="Radaris", short="Find your page, then confirm by email", url="https://radaris.com/control-privacy",
   needs=["Your name and city/state, or the URL of your Radaris page", "An email address for the verification link"],
   steps=["Open Radaris’s “Information Control & Removal” page and press Next.", "Tick “I confirm the information I would like to remove is my personal information.”", "Find your page by name and city/state, or paste your page’s URL (Radaris’s example looks like <span style=\"overflow-wrap:anywhere\">newyorkmaps.radaris.com/person/~Tom-Lee/1591681303</span>).", "Select the record, enter your email, and click the verification link Radaris sends. A confirmation email follows."],
   unseen="We saw steps 1 to 3. Step 4 comes from Radaris’s Data Privacy Center FAQ: its search returned a bot check for our automated browser, so we did not see the result or email screens.",
   says=["“Federal law does not require data brokers to delete publicly available information”; Radaris says it removes it “as a courtesy”.", "No account and no payment. If it can’t verify you on the site, it may ask for your name, email and phone number.", "“In most cases, this will take 24 hours” after the confirmation email.", "Only one record can be removed online; for more, email customer-service@radaris.com.", "The removal applies to Radaris only, and new records can bring a listing back.", "Note: radaris.com/radar is Radaris’s “Privacy Monitor” scan product, not the opt-out."],
   alts=["Email removals@radaris.com (authorized agents, Daniel’s Law, state appeals).", "Phone (855) 723-2747, Mon–Fri 9–5 and Sat 10–4 ET, per Radaris."]),
 "familytreenow": dict(name="FamilyTreeNow", short="Privacy request form, residents of privacy-law states", url="https://www.familytreenow.com/optout",
   needs=["Your first and last name (middle name optional)", "An email address", "Your current state of residence"],
   steps=["Open the “Privacy Request” page and choose whether you are the person, or an authorized agent.", "Enter your first name, last name, email and current state, then press Next.", "Complete the next screen. We did not go past Next, so we can’t describe it."],
   unseen="We saw the first screen only. What happens after Next (more questions, or an email) is not described here because we did not see it.",
   says=["The form is an opt-out of the sale and sharing of personal information, for residents of states with privacy laws (such as California, Oregon and Texas).", "Its privacy notice says its data comes from public records, which those laws don’t cover, so it applies opt-outs “as a courtesy”.", "It does not remove the data from the original sources, and new public records can make a listing reappear; it recommends refreshing your request periodically.", "Its privacy notice says opt-out requests do not require verification. No processing time is stated."],
   alts=["Phone (877) 838-4889, per its privacy page.", "Global Privacy Control or its cookie settings, for sharing through cookies."]),
 "truepeoplesearch": dict(name="TruePeopleSearch", short="Email link, then a form that matches your record", url="https://www.truepeoplesearch.com/removal",
   needs=["Your first and last name (middle name optional)", "An email address", "The details on the record you want removed, for the second form"],
   steps=["Open the removal page, choose whether you are the subject or an authorized agent, enter your name and email, tick the certification box and complete the captcha. Press Send Request.", "Click the link TruePeopleSearch emails you. If you wait more than 24 hours, you need to request a new one.", "Fill in the opt-out form so it matches the record you want removed.", "You get a confirmation page and a confirmation email."],
   unseen="We saw the first form. Steps 2 to 4 are quoted from the same page; we did not send a request.",
   says=["“Please allow 3 days for your record to be fully removed from our site.”", "Leaving out or giving inaccurate information “will only hinder the opt-out process.”", "Its privacy notice says opt-outs of public-records data are applied “as a courtesy”, don’t remove the original source, and may need refreshing if records reappear."],
   alts=["Phone 888-838-4803, per its privacy page.", "support@truepeoplesearch.com."]),
 "peoplefinders": dict(name="PeopleFinders", short="Free “Do Not Sell” opt-out, online or by phone", url="https://www.peoplefinders.com/opt-out",
   needs=["Whatever the opt-out form asks for (we did not open it past the first screen)"],
   steps=["Open PeopleFinders’ opt-out page, titled “Do Not Sell My Personal Information”.", "Press Next to start the opt-out form. The page says it is free, with no trial or payment.", "Complete the form. We did not go past Next, so the fields are not described here.", "Also turn on Global Privacy Control or adjust cookie settings; PeopleFinders says this is needed to stop sharing through its tracking technologies."],
   unseen="We saw the start page and the “Do Not Sell” notice, not the form after Next.",
   says=["Its notice says its data is publicly available information that state privacy laws don’t cover; it applies opt-outs to that data “as a courtesy”.", "Opting out does not remove the data from its original source.", "It regularly receives new public records, so your information may appear again; it recommends refreshing your opt-out periodically."],
   alts=["Phone (877) 551-9688, per its “Do Not Sell” notice."]),
 "zoominfo": dict(name="ZoomInfo", short="Work-profile removal from its Trust Center", url="https://www.zoominfo.com/trust-center/your-privacy",
   needs=["Details that identify your work profile. The removal form was behind a human check, so we can’t list its fields."],
   steps=["Open ZoomInfo’s Trust Center page “Manage Your Personal Privacy”.", "Under “Request Removal/Deletion from ZoomInfo”, press Request Removal.", "Follow the removal form. It opened with a “press and hold” human check for our automated browser, so we did not see its fields."],
   unseen="We saw the Trust Center page only; the form behind “Request Removal” was behind a human check.",
   says=["Once processed, “your profile will no longer be available in our products.”", "ZoomInfo may keep limited information to honor the request and to help prevent your information from being re-added.", "Where the law applies, removal also counts as an opt-out of sale or sharing.", "Removing your profile does not remove company information, and cookie preferences are managed separately.", "Covered persons under New Jersey’s Daniel’s Law and similar laws can email stateremoval@zoominfo.com."],
   alts=["“Request Access” on the same page shows what ZoomInfo holds about you."]),
 "rocketreach": dict(name="RocketReach", short="Enter your email, confirm the link", url="https://rocketreach.co/remove-profile",
   needs=["An email address. RocketReach uses it to locate your information and sends a verification link to it."],
   steps=["Open RocketReach’s “Opt-Out of RocketReach” page.", "Under “Remove Your Profile”, enter your email address and press Submit Request.", "Follow the verification link RocketReach emails you. We did not submit, so the screens after that are not described here."],
   unseen="We saw the form only; the next steps arrive by email.",
   says=["“You are not creating an account.” The data you enter is used only to confirm you own the profile.", "Depending on where you live, the same form works as an opt-out of the “sale” of your data.", "Sharing for targeted ads is handled separately, through Global Privacy Control or cookie preferences."],
   alts=["Email privacy@rocketreach.co, listed in its privacy policy."]),
 "cyberbackgroundchecks": dict(name="CyberBackgroundChecks", short="Request an emailed link to its removal form", url="https://www.cyberbackgroundchecks.com/removal",
   needs=["Your name (the form has first, middle and last name fields)", "An email address. The removal link goes there, and you have to use it within 24 hours.", "The details on the record you want removed, for the form behind the email link"],
   steps=["Open the “CyberBackgroundChecks Opt-Out Form” page. It may show a short security check first.", "Enter your name and email, tick the box confirming you are the person tied to that email, complete the “I’m not a robot” check and press Send Request.", "Click the link CyberBackgroundChecks emails you. The page says it may take some time to arrive, and if you wait more than 24 hours to click it you need to request a new one.", "Fill in the removal form the link opens. The page says your details “should match the info on the record you want opted out.”", "The page says you then see a confirmation page and get a confirmation email."],
   unseen="We saw the first form only. Steps 3 to 5 come from the site’s own instructions. The removal form arrives by email, so we haven’t seen its fields.",
   says=["“Please allow 3 days for your request to be fully processed.”", "Leaving out information or giving inaccurate information “will only hinder the opt-out process.”", "It says it won’t use information from this process for anything except processing your request.", "Its privacy notice says opt-outs of public-records data are applied as a courtesy, don’t remove the data from the original sources, and new records can appear, so refresh your opt-out from time to time."],
   alts=["Its “Privacy Rights Form” (cyberbackgroundchecks.com/privacy-rights) to access, delete or correct your information, or to appeal a decision.", "Phone (773) 666-4759, listed in its Notice of Right to Opt-Out.", "Global Privacy Control or its cookie settings, for sharing through cookies."]),
 "thatsthem": dict(name="That’s Them", short="One form: name, address, email and phone", url="https://thatsthem.com/optout",
   needs=["Your full name", "Your street address, city, state and ZIP code", "An email address", "A phone number (the form requires one)"],
   steps=["Open That’s Them’s “Opt Out” page. It may run a short “Checking your browser” step first.", "Under “Submit opt-out request”, fill in your full name, street address, city, state, ZIP code, email and phone. Every field is required.", "Wait for the Cloudflare check under the form to show “Success!”, then press Submit Opt-Out Request.", "That’s Them says you’ll get a confirmation email once the request is complete."],
   unseen="We saw the form but didn’t submit it. The page doesn’t mention a verification email, so we can’t say whether one comes before the confirmation.",
   says=["“Requests are typically processed within 72 hours.”", "Opting out removes your data from That’s Them’s public search results; it “does not affect data held by other services or public records.”", "The form has no account, ID or record-search step."],
   alts=["Its Contact page has a contact form and a “Go to Opt-Out” button.", "A “Do Not Sell My Personal Information” link in the site footer."]),
 "nuwber": dict(name="Nuwber", short="Paste your listing’s URL, then confirm by email (archived page)", url="https://nuwber.com/removal/link",
   archive=("March 9, 2026", "https://web.archive.org/web/20260309172446/https://nuwber.com/removal/link"),
   dek="Steps from an archived copy of Nuwber’s opt-out page, dated March 9, 2026. The live page blocked our readers, so check these steps against what you see.",
   meta=["Archived page from March 9, 2026", "Live page couldn’t be rechecked on Dec 8"],
   needs=["Your name and state, to find your listing on Nuwber", "Your listing’s URL (Nuwber’s example: <span style=\"overflow-wrap:anywhere\">nuwber.com/person/563a151aa219445d5225ff38</span>)", "An email address for the opt-out link"],
   steps=["Search Nuwber for your name and state and open the listing you want removed.", "Copy the listing’s URL, paste it into the field on the opt-out page and press “Opt out”.", "Check the details under “Is this what you want to remove?”. If they’re yours, enter your email and submit. If not, choose “This is the wrong person”.", "Open Nuwber’s email and follow its removal link to confirm."],
   unseen="This guide comes from an archived copy (Wayback Machine) of Nuwber’s opt-out page dated March 9, 2026. On December 8, 2026 the live page blocked our readers, so we couldn’t recheck it and the steps may have changed. We haven’t seen the email or the screens after it.",
   says_h="What the archived page says",
   says=["You don’t need a membership, and opting out is free.", "Removal “may take up to 48 hours” after you confirm through the emailed link.", "Each listing has its own URL and has to be removed separately.", "To check, open your listing’s URL. Nuwber says a 410 response code means the page has been removed.", "The database is updated often, so a listing can come back. Nuwber asks you to email support@nuwber.com if it does.", "It removes data only from its own site; public records stay available from government offices and other sites."],
   alts=["Email support@nuwber.com (listed on the archived page)."]),
})

def optout_index():
    import re
    js = open(os.path.join(os.path.dirname(__file__), "..", "..", "tools", "data-broker-exposure-checklist", "app.js")).read()
    brokers = re.findall(r'\{ name: "([^"]+)", url: "([^"]+)", kind: "([^"]+)"', js)
    gmap = {"Spokeo": "spokeo", "Whitepages": "whitepages", "Intelius": "peopleconnect", "Instant Checkmate": "peopleconnect", "TruthFinder": "peopleconnect", "US Search": "peopleconnect", "FastPeopleSearch": "fastpeoplesearch",
            "BeenVerified": "beenverified", "Radaris": "radaris", "FamilyTreeNow": "familytreenow", "TruePeopleSearch": "truepeoplesearch", "PeopleFinders": "peoplefinders", "ZoomInfo": "zoominfo", "RocketReach": "rocketreach", "CyberBackgroundChecks": "cyberbackgroundchecks", "That's Them": "thatsthem", "Nuwber": "nuwber"}
    notes = {"Nuwber": "Guide from an archived copy (Mar 9, 2026); the live page blocked our readers.",
             "ClustrMaps": "Its site closed our connection on Dec 8. An archived copy (May 9, 2026) shows an email form, then a “Next Step” we couldn’t see.",
             "Addresses.com": "Its footer sends privacy requests to Intelius’s Data Privacy Center.", "411.com": "Run by Whitepages; requests go through Whitepages."}
    rows = "".join(f'<li data-broker="{n}"><label class="done-box"><input type="checkbox"><span class="visually-hidden">Mark {n} done</span></label><span class="bname"><strong>{n}</strong><span class="kind">{k}</span>{f'<span class="bnote">{notes[n]}</span>' if n in notes else ''}<span class="when"></span></span><span class="links">{f"<a href=\"/opt-out/{gmap[n]}/\">Guide<span class=\"visually-hidden\"> to opting out of {n}</span></a>" if n in gmap else ""}<a href="{u}" rel="noopener noreferrer" target="_blank">Official page<span class="visually-hidden"> for {n} (opens in a new tab)</span></a></span></li>' for n, u, k in brokers)
    cards = "".join(f'<li><a href="/opt-out/{g}/">{ico(guide_icon(GUIDES[g]))}<span><b>{GUIDES[g]["name"]}</b><span>{GUIDES[g]["short"]}</span></span></a></li>' for g in GUIDES)
    before = '<ul><li>Use an email address you don’t mind sharing; most forms send a confirmation link.</li><li>Opt out of one profile at a time. Sites often hold several profiles for the same person.</li><li>Tick each site as you finish; the date is saved in this browser only. The <a href="/tools/data-broker-exposure-checklist/">checklist</a> can also set a calendar reminder to re-check in three months.</li><li>If you would rather not repeat this, <a href="/best-data-removal-services/">removal services</a> send requests for you.</li></ul>'
    main = f'''
{head([("Home", "/"), ("Opt-out guides", None)], "Opt-out guides for people-search sites", "Free steps from each site’s own opt-out page, and a tick-list of 20 official links.", "optout-guide", "Illustration: a form card with a ticked box, scissors and an envelope flying away.", [f"Pages read {PRICES}", "We read each page; we did not submit requests"])}
<section class="blk-tight" aria-labelledby="g-h"><div class="wrap"><h2 id="g-h">Step-by-step guides</h2>
<ul class="legend" aria-label="Key"><li>{ico("link")}Needs your profile URL</li><li>{ico("mail")}Email confirmation</li><li>{ico("form")}Form on the site</li></ul>
<ul class="guide-grid mt-5">{cards}</ul></div></section>
<section class="blk blk-ink" aria-labelledby="c-h"><div class="wrap"><h2 id="c-h">Every opt-out works the same way</h2>{CYCLE}</div></section>
<section class="blk-tight" aria-labelledby="t-h"><div class="wrap"><h2 id="t-h">All 20 official links</h2><div class="tracker-bar"><p id="tracker-status" tabindex="-1" role="status">Tick each site as you finish. Ticks stay in this browser.</p><button type="button" class="textlink" id="tracker-clear" hidden>Clear all ticks</button></div>
<ul class="broker-list tracker" data-tracker>{rows}</ul>
<p class="fine mt-3">Links go to each company’s own page and can move. A link here doesn’t mean the site has a record about you.</p>
<div class="mt-5">{more("Before you start", before)}</div></div></section>'''
    desc = "Free opt-out guides for Spokeo, Whitepages, BeenVerified, Radaris, TruePeopleSearch, FastPeopleSearch, PeopleConnect sites and more, from each site’s own page, plus 20 official opt-out links."
    ld = [ORG, {"@type": "CollectionPage", "name": "Opt-out guides for people-search sites", "url": SITE + "/opt-out/", "description": desc, "dateModified": MODIFIED},
          crumbs_ld([("Home", "/"), ("Opt-out guides", "/opt-out/")])]
    return page("/opt-out/", "Opt-out guides: remove yourself from people-search sites (2026) | Stealthy Apps", desc, main, og="optout", ld=ld, scripts=("/js/optout-tracker.js?v=" + CSS_V,))

def need_icon(t):
    t = t.lower()
    return "link" if "url" in t else ("mail" if "email" in t else ("phone" if "phone" in t else ("id" if any(w in t for w in ("name", "birth", "id", "address")) else "form")))

def guide(g):
    d = GUIDES[g]
    steps = "".join(f"<li>{x}</li>" for x in d['steps'])
    needs = "".join(f"<li>{ico(need_icon(x))}<span>{x}</span></li>" for x in d['needs'])
    says = "".join(f"<li>{x}</li>" for x in d['says'])
    others = "".join(f'<li><a href="/opt-out/{o}/">{GUIDES[o]["name"]}</a></li>' for o in GUIDES if o != g)
    title_name = d['name'] if g != "peopleconnect" else "Intelius, TruthFinder and Instant Checkmate"
    label = d['name'] if g != 'peopleconnect' else 'Suppression Center'
    arch = f'<p class="fine">Steps are from the <a href="{d["archive"][1]}">archived copy from {d["archive"][0]}</a><span class="visually-hidden"> (Wayback Machine)</span>.</p>' if d.get("archive") else ""
    alts = ('<h2>Other ways to ask</h2><ul>' + "".join(f"<li>{x}</li>" for x in d["alts"]) + '</ul>') if d.get("alts") else ""
    main = f'''<article>
{head([("Home", "/"), ("Opt-out guides", "/opt-out/"), (d['name'] if g != "peopleconnect" else "PeopleConnect sites", None)], d.get('h1', f"How to opt out of {d['name']}"), d.get('dek', f"Steps from {d['name']}’s own opt-out page."), None, "", d.get('meta', [f"Page read {PRICES}", "We read the page; we did not submit a request"]))}
<div class="wrap"><div class="layout-article"><div class="prose">
<div class="start-box"><a class="btn btn-primary" href="{d['url']}" target="_blank" rel="noopener noreferrer">Open the {label} opt-out page<span class="visually-hidden"> (opens in a new tab)</span></a><p class="fine">Free. Opens {d['url'].split('/')[2]} in a new tab.</p>{arch}</div>
<h2>You need</h2><ul class="needs">{needs}</ul>
<h2>Steps</h2><ol class="timeline">{steps}</ol>{f'<p class="unseen"><strong>What we saw:</strong> {d["unseen"]}</p>' if d.get("unseen") else ""}
<h2>{d.get('says_h', 'What the page says')}</h2><ul>{says}</ul>{alts}
<h2>Then</h2><p>Search again after the wait the site gives, and every few months after that. The <a href="/tools/data-broker-exposure-checklist/">checklist</a> can add a re-check reminder to your calendar. Rather not repeat this? <a href="/best-data-removal-services/">Removal services</a> do it on a schedule.</p>
</div>
<aside><div class="aside-sticky"><div class="note"><strong>More guides</strong><ul class="related">{others}<li><a href="/opt-out/">All 20 opt-out links</a></li></ul></div></div></aside>
</div></div></article>'''
    path = f"/opt-out/{g}/"
    desc = (f"How to opt out of {title_name}, from an archived copy of its opt-out page dated {d['archive'][0]}; the live page couldn’t be rechecked." if d.get("archive") else f"How to opt out of {title_name}: what you need, the steps on the official page, and what it says about removal and re-listing. Page read {PRICES}.")
    ld = [ORG, {"@type": "HowTo", "name": f"How to opt out of {d['name']}", "url": SITE + path, "description": desc, "dateModified": MODIFIED,
                "supply": [{"@type": "HowToSupply", "name": re.sub(r"<[^>]+>", "", x)} for x in d['needs']], "estimatedCost": {"@type": "MonetaryAmount", "currency": "USD", "value": "0"},
                "step": [{"@type": "HowToStep", "position": i + 1, "text": re.sub(r"<[^>]+>", "", x)} for i, x in enumerate(d['steps'])]},
          crumbs_ld([("Home", "/"), ("Opt-out guides", "/opt-out/"), (d['name'], path)])]
    return page(path, f"How to opt out of {title_name} (2026 steps) | Stealthy Apps", desc, main, og="optout", ld=ld, og_type="article")
