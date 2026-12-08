from layout import *

def faq_html(faqs):
    return '<div class="faq">' + "".join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><div><p>{a}</p></div></details>' for i, (q, a) in enumerate(faqs)) + '</div>'

def faq_ld(faqs):
    import re
    strip = lambda t: re.sub(r"<[^>]+>", "", t)
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]}

RELATED = [("All services compared", "/best-data-removal-services/"), ("Incogni vs DeleteMe", "/compare/incogni-vs-deleteme/"),
           ("Optery vs Incogni", "/compare/optery-vs-incogni/"), ("DeleteMe vs Optery", "/compare/deleteme-vs-optery/"),
           ("Aura vs Incogni", "/compare/aura-vs-incogni/"), ("Opt-out guides", "/opt-out/")]

def compare(c):
    a, b = c['a'], c['b']
    rows = "".join(f'<tr><th scope="row">{r[0]}</th><td>{r[1]}</td><td>{r[2]}</td></tr>' for r in c['rows'])
    def vcol(x, side):
        lis = "".join(f"<li>{t}</li>" for t in x['choose_if'])
        return f'''<div><p class="pick">{x['bestfor']}</p><h3>Choose {x['name']} if</h3><p class="price">{x['price_short']}</p>{offer_link(x['key'], "verdict", f"See {x['name']} plans", "btn btn-primary btn-block")}<ul>{lis}</ul></div>'''
    def pbox(x):
        pros = "".join(f"<li>{t}</li>" for t in x['pros']); cons = "".join(f"<li>{t}</li>" for t in x['cons'])
        return f'''<article class="product" id="{x['key']}"><h3>{x['name']}</h3><p class="pick">{x['bestfor']}</p>
<p class="price">{x['price_long']}</p><p>{x['summary']}</p>
<div class="pc"><div class="pros"><h4>What it publishes</h4><ul>{pros}</ul></div><div class="cons"><h4>Watch for</h4><ul>{cons}</ul></div></div>
{offer_link(x['key'], "product-box", f"Check {x['name']}’s current price", "btn btn-primary btn-block")}<p class="cta-note">Opens {x['name']}’s official pricing page in a new tab.</p></article>'''
    srcs = "".join((f'<li><a href="{u}" rel="nofollow noopener noreferrer">{t}</a>{n}</li>' if u else f'<li>{t}{n}</li>') for t, u, n in c['sources'])
    sticky = f'''<div class="sticky-cta" id="sticky-cta" role="region" aria-label="Official plans"><div class="wrap">
<p><b>{a['name']} or {b['name']}?</b><span>Prices change. Check the current plans.</span></p>
<div class="btns">{offer_link(a['key'], "sticky", a['name'], "btn btn-primary btn-sm", arrow=False)}{offer_link(b['key'], "sticky", b['name'], "btn btn-line btn-sm", arrow=False)}</div></div></div>'''
    rel = "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in RELATED if u != c['path'])
    main = f'''
<article>
<header class="article-head"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><a href="/best-data-removal-services/">Compare</a><span aria-hidden="true">/</span><span aria-current="page">{c['h1']}</span></nav>
<div class="tool-grid">
<div><h1>{c['h1']}</h1><p class="dek">{c['dek']}</p></div>
<figure class="plate article-hero hide-img-sm">{pic(c['img'], c['img_alt'], "(min-width: 60rem) 40vw, 100vw", eager=True, hide_sm=True)}</figure>
</div>
<div class="byline"><span>Prices read {PRICES}</span><span><a href="#tested">What we have and haven’t tested</a></span><span><a href="#sources">Sources</a></span></div>
</div></header>

<div class="wrap">
<section class="verdict" id="verdict" aria-labelledby="verdict-h" data-sticky-trigger>
<div class="verdict-top"><h2 id="verdict-h">Quick answer</h2></div>
<div class="verdict-cols">{vcol(a, "a")}{vcol(b, "b")}</div>
</section>
{tested_box(TESTED_STD_HAVE, TESTED_STD_NOT)}

<section aria-labelledby="glance-h">
<div class="section-head"><h2 id="glance-h">At a glance</h2><p>Every cell comes from the company’s own page. Where we could not read a figure, we say so instead of guessing.</p></div>
<div class="table-scroll"><table class="versus">
<caption class="visually-hidden">{a['name']} and {b['name']}, published features as of {CHECKED}</caption>
<thead><tr><th scope="col">Published detail</th><th scope="col">{a['name']}</th><th scope="col">{b['name']}</th></tr></thead>
<tbody>{rows}
<tr class="cta-row"><th scope="row">Current price</th><td>{offer_link(a['key'], "table", f"See {a['name']} plans", "btn btn-primary btn-sm")}</td><td>{offer_link(b['key'], "table", f"See {b['name']} plans", "btn btn-primary btn-sm")}</td></tr>
</tbody></table></div>
<p class="table-foot">Broker and site counts are each company’s own figures. Prices read {PRICES}; other terms checked {CHECKED}.</p>
</section>

<section class="section-tight" aria-labelledby="boxes-h">
<h2 id="boxes-h" class="visually-hidden">Each service in detail</h2>
<div class="products">{pbox(a)}{pbox(b)}</div>
</section>

<div class="layout-article">
<div class="prose">
{c['body']}
<h2 id="faq">Questions</h2>
{faq_html(c['faqs'])}
<h2 id="sources">Sources</h2>
<ol class="sources">{srcs}</ol>
</div>
<aside><div class="aside-sticky">
<div class="note"><strong>Not sure you need a service?</strong> The free checklist estimates which kinds of brokers likely list you and gives you 20 official opt-out pages. Nothing leaves your browser.</div>
<p class="mt-5"><a class="btn btn-ink btn-block" href="/tools/data-broker-exposure-checklist/">Run the checklist</a></p>
<p class="small mt-6"><strong>Also compared</strong></p><ul class="related">{rel}</ul>
</div></aside>
</div>
</div>
</article>
<div class="section-tight"></div>
'''
    ld = [ORG,
          {"@type": "Article", "headline": c['h1'] + ": published pricing and features compared", "url": SITE + c['path'],
           "image": [SITE + f"/assets/img/{c['img']}-1280.webp", SITE + f"/assets/og/{c['og']}.jpg"],
           "datePublished": c.get('published', "2026-12-07"), "dateModified": MODIFIED, "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"},
           "description": c['desc']},
          crumbs_ld([("Home", "/"), ("Compare", "/best-data-removal-services/"), (c['h1'], c['path'])]),
          {"@type": "ItemList", "name": "Data-removal services compared", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": a['name'], "url": OFFERS[a['key']][1]},
              {"@type": "ListItem", "position": 2, "name": b['name'], "url": OFFERS[b['key']][1]}]},
          faq_ld(c['faqs'])]
    return page(c['path'], c['title'], c['desc'], main, og=c['og'], ld=ld, og_type="article",
                preload_img=(c['img'], "(min-width: 60rem) 40vw, 100vw"), sticky=sticky, preload_media="(min-width: 40.01rem)")

INCOGNI = dict(key="incogni", name="Incogni", bestfor="Closer fit: lower entry price, more countries")
DELETEME = dict(key="deleteme", name="DeleteMe", bestfor="Closer fit: a named human expert")
OPTERY = dict(key="optery", name="Optery", bestfor="Closer fit: start free, US residents")

IVD = dict(path="/compare/incogni-vs-deleteme/", og="incogni-vs-deleteme", img="compare-incogni-deleteme",
  img_alt="Illustration: a balance scale holding two equal stacks of envelopes, one black and one red.",
  h1="Incogni vs DeleteMe",
  title="Incogni vs DeleteMe (2026): prices, coverage and countries compared",
  desc=f"Incogni vs DeleteMe, using each company’s published prices, broker coverage, countries and support. Quick answer first. Hands-on tests pending. Checked {CHECKED}.",
  dek="Both send data-broker removal requests for you and repeat them. Incogni is cheaper to start and sells in more countries; DeleteMe puts a named privacy expert on every plan. Here is everything else each company publishes.",
  a=dict(INCOGNI, choose_if=["You want the lower published entry price, or month-to-month billing", "You live in the UK, EU, Canada or another country Incogni lists", "You want a 30-day money-back guarantee spelled out on the pricing page"],
         price_short="Standard from $7.99/mo, billed yearly ($95.88)",
         price_long="<b>$7.99/mo</b> Standard, billed yearly ($95.88) &middot; $15.98 month-to-month",
         summary="An automated removal service with a published list of 420+ brokers on every plan. Custom removals and phone support are on Unlimited and Family Unlimited, not Standard.",
         pros=["420+ data broker sites on every plan", "24/7 live chat on all plans", "Monthly progress reports", "Family plan for up to 5 members"],
         cons=["No free plan on the pricing page", "Custom requests and phone support need Unlimited", "Protect plan (identity features) is US only"]),
  b=dict(DELETEME, choose_if=["You want a personal DeleteMe expert assigned to your account", "You want household plans for 2 or 4 people", "You are a US resident (the US plans say so)"],
         price_short="$129/yr for 1 person (about $10.75/mo)",
         price_long="<b>$129/yr</b> for 1 person &middot; $229/yr for 2 &middot; $329/yr for 4 &middot; 2-year plans from $209",
         summary="An annual service with a personal privacy expert on every plan and quarterly reports. Household plans for 2 and 4 people, plus two-year options, are on the plans page.",
         pros=["A personal DeleteMe expert on every plan", "Quarterly privacy reports", "1- and 2-year plans for 1, 2 or 4 people", "Says it has operated since 2010"],
         cons=["US plans are for US residents only", "No single broker count next to the plans", "Annual billing only; plans renew automatically"]),
  verdict_foot="Neither column means one service removes more listings. We have not measured removal results yet; when we do, this page will be dated and say exactly what was tested.",
  rows=[("Cheapest plan, 1 person", "<strong>$7.99/mo</strong> Standard, billed yearly ($95.88). Month-to-month: <strong>$15.98/mo</strong>.", "<strong>$129/yr</strong> (1 year, 1 person), shown as $10.75/mo. 2 years: $209."),
        ("Other plans", "Unlimited $14.99/mo ($179.88/yr); Family, up to 5, $15.99/mo ($191.88/yr); Family Unlimited $22.99/mo ($275.88/yr); Protect $20.74/mo ($248.88/yr), US only.", "2 people $229/yr; 4 people $329/yr. 2-year: $209, $349, $499. 2- and 4-person plans add custom requests, email and phone masking, and phone support."),
        ("Broker coverage (their number)", "420+ data broker sites on every plan, public and private brokers.", "“All major data broker websites.” No single number beside the plans."),
        ("How the work is done", "Automated, recurring. Unlimited adds an exposure scanner, unlimited custom requests and a Privacy Score.", "A personal DeleteMe expert on every plan, plus automated services on larger plans."),
        ("Reports", "Monthly progress reports.", "Quarterly privacy reports."),
        ("Support", "24/7 live chat on all plans; phone on Unlimited plans.", "Expert on every plan; phone support listed on 2- and 4-person plans."),
        ("Countries", "US, UK, EU, Canada, Isle of Man, Switzerland, Norway, Iceland, Liechtenstein.", "US plans: “U.S. residents only.” Other countries have separate pages."),
        ("Guarantee", "30-day money-back guarantee on all plans.", "“100% Satisfaction Guarantee.” Read the refund terms before buying."),
        ("Free plan", "None listed.", "None listed on the plans page.")],
  body=f'''<h2>The short version</h2>
<p>If price and country are what matter, Incogni is the documented fit: its Standard plan is published at $7.99 a month billed yearly, it offers month-to-month billing, and it lists the UK, the EU, Canada and several other European countries.</p>
<p>If you want a person, DeleteMe is the documented fit. Every plan includes a named privacy expert, and the 2- and 4-person plans add phone support and custom requests. It costs more to start, and the US plans are for US residents.</p>
<h2>Where the numbers disagree</h2>
<p>Incogni publishes a broker count (420+). DeleteMe’s plans page says “all major data broker websites” without a number. A bigger published number is not proof of a better result for you; each company counts its own list, and the lists change.</p>
<h2>Can you skip both?</h2>
<p>Yes. Opting out by hand is free. It is slow, and many brokers re-list people later, which is why both services sell recurring requests. Start with the <a href="/tools/data-broker-exposure-checklist/">free checklist</a> to see which kinds of sites likely apply to you.</p>
<h2>Also worth a look</h2>
<p><a href="/compare/optery-vs-incogni/">Optery</a> has a free Basic tier and a $3.99/month paid plan for US customers. {offer_link("aura", "inline", "Aura", "")} bundles data removal (525+ brokers, per its pricing page) with identity-theft protection, starting at $12/month for an individual.</p>''',
  faqs=[("Have you tested Incogni and DeleteMe yourselves?", "Not yet. This page lists what each company publishes. When we finish a hands-on test, we will add the date, the method and what we could not verify."),
        ("Which is cheaper?", f"On the companies’ pricing pages as of {PRICES}, Incogni Standard is $7.99/month billed yearly ($95.88), and DeleteMe’s 1-person plan is $129/year (or $209 for two years). Prices change; the buttons open the live pages."),
        ("Does either work outside the US?", "Incogni lists the US, UK, EU, Canada, Isle of Man, Switzerland, Norway, Iceland and Liechtenstein. DeleteMe’s US plans say “U.S. residents only”; DeleteMe markets plans for other countries on separate pages."),
        ("Why do broker counts disagree?", "Each company counts its own list, and lists change. A higher number is not, by itself, proof of a better result for you."),
        ("Can I remove my data myself?", "Yes. The <a href=\"/tools/data-broker-exposure-checklist/\">Data Broker Exposure Checklist</a> links to 20 official opt-out pages. Doing it yourself is free but slower, and records often come back.")],
  sources=[("Incogni pricing", "https://incogni.com/pricing", f", prices read {PRICES}; countries and support read {CHECKED}."), ("DeleteMe privacy protection plans", "https://joindeleteme.com/privacy-protection-plans/", f", prices read {PRICES} (1-year and 2-year toggles)."), ("Aura pricing", "https://www.aura.com/pricing", f", read {CHECKED}.")],
  related=("Optery vs Incogni", "/compare/optery-vs-incogni/"))

OVI = dict(path="/compare/optery-vs-incogni/", og="optery-vs-incogni", img="compare-optery-incogni",
  img_alt="Illustration: a stream of envelopes splitting into two different mailboxes.",
  h1="Optery vs Incogni",
  title="Optery vs Incogni (2026): free tier, prices and countries compared",
  desc=f"Optery vs Incogni, using each company’s published prices, site counts and country lists. Quick answer first. Hands-on tests pending. Checked {CHECKED}.",
  dek="Optery has a free tier and the lowest paid entry price we found, for US customers. Incogni costs more to start but sells in the UK, EU, Canada and more. Here is what else each company publishes.",
  a=dict(OPTERY, choose_if=["You live in the US and want to start without paying", "You want the lowest published paid plan ($3.99/mo or $39/yr)", "You want custom removals on the top tier (Ultimate)"],
         price_short="Free Basic &middot; Core from $3.25/mo billed yearly ($39)",
         price_long="<b>Free</b> Basic &middot; <b>$3.99/mo</b> Core, or $39/yr &middot; Extended $14.99/mo &middot; Ultimate $24.99/mo",
         summary="Starts with a free plan that includes self-serve opt-out tools and an exposure report. Paid tiers add automated removals across more sites; Extended and Ultimate add a human Privacy Agent.",
         pros=["Free Basic plan with exposure reports", "Core: automated removals from 375+ sites", "Ultimate: custom requests, 930+ sites total after 30 days", "Map blurring on Extended and Ultimate"],
         cons=["Customers supported in the USA only (affiliate FAQ)", "Core is fully automated, no human agent", "Core covers one name and city/state per user"]),
  b=dict(INCOGNI, choose_if=["You live outside the US in a country Incogni lists", "You want 24/7 live chat on every plan", "You want one published broker list (420+) on every plan"],
         price_short="Standard from $7.99/mo, billed yearly ($95.88)",
         price_long="<b>$7.99/mo</b> Standard, billed yearly ($95.88) &middot; $15.98 month-to-month",
         summary="An automated service with 420+ brokers on every plan and a broader country list. No free plan, but a 30-day money-back guarantee on all plans.",
         pros=["420+ data broker sites on every plan", "Sells in the US, UK, EU, Canada and more", "24/7 live chat on all plans", "Money-back guarantee on all plans"],
         cons=["No free plan", "Custom requests and phone support need Unlimited", "Protect plan is US only"]),
  verdict_foot="This is a fit guide built from published terms, not a ranking of removal results. We have not tested either service yet.",
  rows=[("Free starting point", "Free Basic: self-service removal tools and a personalized exposure report with screenshots. Paid plans list a 30-day money-back guarantee.", "No free plan. Money-back guarantee on all plans."),
        ("Paid plans", "Core <strong>$3.99/mo</strong>, or $3.25/mo ($39 billed yearly). Extended $14.99/mo ($12.42/mo yearly). Ultimate $24.99/mo ($20.70/mo yearly).", "Standard <strong>$7.99/mo</strong> billed yearly ($95.88), or $15.98 month-to-month. Unlimited, Family, Family Unlimited and Protect also published."),
        ("Site coverage (their number)", "Core 375+ (150+ without Expanded Reach). Extended 550+. Ultimate 615+, plus custom requests for 930+ sites total after 30 days.", "420+ data broker sites on every plan."),
        ("Human help", "Core is fully automated. Extended and Ultimate assign a Privacy Agent. Ultimate adds priority email support.", "24/7 live chat on all plans. Phone support on Unlimited and Family Unlimited."),
        ("Countries", "USA only, per Optery’s affiliate FAQ; Canada and Europe described as coming later.", "US, UK, EU, Canada, Isle of Man, Switzerland, Norway, Iceland, Liechtenstein."),
        ("Extras (their claims)", "Home blurring on Google Maps and Apple Maps (Extended, Ultimate). Outdated-content removal submissions to search engines (Ultimate).", "Exposure scanner, Privacy Score and unlimited custom requests on Unlimited plans. Identity features on Protect (US only).")],
  body=f'''<h2>The short version</h2>
<p>For US residents, Optery is the easier place to start: the Basic plan is free and the paid Core plan is published at $3.99 a month, or $39 billed yearly. Its higher tiers add a human Privacy Agent and custom requests.</p>
<p>Outside the US, the choice makes itself. Optery’s affiliate FAQ describes customer support as USA only, while Incogni lists the UK, the EU, Canada and several other countries.</p>
<h2>Comparing like with like</h2>
<p>Optery’s Core plan publishes 375+ sites, but that number drops to 150+ without its “Expanded Reach” option, and it covers one name and one city/state per user. Incogni publishes 420+ brokers on every plan. Neither number tells you how many listings will be removed for you.</p>
<h2>If you want custom removals</h2>
<p>Compare Optery Ultimate (custom requests across 930+ sites after 30 days, per its pricing page) with Incogni Unlimited (unlimited custom requests). We have not tested either workflow.</p>
<h2>Also worth a look</h2>
<p><a href="/compare/incogni-vs-deleteme/">DeleteMe</a> assigns a named privacy expert to every plan, from $129/year for one person.</p>''',
  faqs=[("Have you tested Optery and Incogni yourselves?", "Not yet. This page lists publicly documented features and prices. When we test, we will publish the date, the method and what we could not verify."),
        ("Is Optery’s free plan actually free?", "Optery’s pricing page lists a Free Basic plan with self-service opt-out tools, a personalized exposure report and quarterly exposure reports. Automated removals start on the paid Core plan."),
        ("Does Optery work outside the United States?", f"As of {CHECKED}, Optery’s affiliate program FAQ says customers are supported in the USA only, with Canada and Europe described as coming later. Confirm on Optery’s site."),
        ("Which one covers more sites?", "By their own counts, Optery Core lists 375+ sites (150+ without Expanded Reach) and Incogni lists 420+ on every plan; Optery’s top tier lists more. Counts are company claims, not our audit."),
        ("Can I do this without paying?", "Yes. Use the <a href=\"/tools/data-broker-exposure-checklist/\">free checklist</a> for official opt-out links, or start with Optery’s Free Basic plan if you are in the US.")],
  sources=[("Optery pricing", "https://www.optery.com/pricing/", f", read {PRICES}."), ("Optery affiliate program FAQ (customer countries)", "https://www.optery.com/affiliate-program/", f", read {CHECKED}."), ("Incogni pricing", "https://incogni.com/pricing", f", read {CHECKED}.")],
  related=("Incogni vs DeleteMe", "/compare/incogni-vs-deleteme/"))
