from layout import *

Q = [
 ("region", "Where do you live now?", "Only used to pick a service that sells in your region. Nothing is looked up.",
  [("us", "United States"), ("ca", "Canada"), ("uk-eu", "UK, EU or a nearby country (e.g. Switzerland, Norway)"), ("au", "Australia"), ("other", "Somewhere else")]),
 ("property", "Have you ever owned a home or other property?", "", [("yes", "Yes, now or in the past"), ("no", "No"), ("unsure", "Not sure")]),
 ("voter", "If you live in the US, are you registered to vote there?", "", [("yes", "Yes"), ("no", "No"), ("na", "Doesn’t apply to me")]),
 ("phone", "Has your phone or address been in a public directory, or do you get a lot of unsolicited calls or mail?", "", [("yes", "Yes"), ("no", "No"), ("unsure", "Not sure")]),
 ("social", "Do you use social media or a public professional profile under your real name?", "", [("yes", "Yes"), ("no", "No, or not sure")]),
 ("records", "Do you have a professional license, a registered business, or court records that are usually public?", "", [("yes", "Yes"), ("no", "No"), ("unsure", "Not sure")]),
 ("marketing", "Have you given a home address or phone number for shopping accounts, warranties or rewards programs?", "", [("yes", "Yes"), ("no", "No"), ("unsure", "Not sure")]),
 ("already", "Have you, or someone you know, already found you on a people-search site?", "", [("yes", "Yes"), ("no", "No"), ("unsure", "I haven’t looked")]),
 ("family", "Are you mainly trying to clean up listings that also name someone in your household?", "", [("yes", "Yes"), ("no", "No, mostly my own listings")]),
 ("professional", "Is your work identity fairly public (sales, press, healthcare, law, or a leadership page)?", "", [("yes", "Yes"), ("no", "No")]),
]

def tool():
    fs = []
    for i, (name, legend, fine, opts) in enumerate(Q, 1):
        stack = " stack" if name == "region" else ""
        o = "".join(f'<label><input type="radio" name="{name}" value="{v}" required> {t}</label>' for v, t in opts)
        f = f'<p class="fine">{fine}</p>' if fine else ""
        fs.append(f'<fieldset id="q-{name}"><legend><span class="qn">Question {i} of {len(Q)}</span>{legend}</legend>{f}<div class="choices{stack}">{o}</div></fieldset>')
    form = "\n".join(fs)
    sticky = f'''<div class="sticky-cta" id="sticky-cta" role="region" aria-label="Recommended next step"><div class="wrap">
<p><b id="sticky-offer-label">Want the requests sent for you?</b><span>Opens the official pricing page.</span></p>
<div class="btns">{offer_link("optery", "tool-sticky", "See plans", "btn btn-primary btn-sm", arrow=False).replace('<a ', '<a id="sticky-offer-link" ', 1)}</div></div></div>'''
    main = f'''
<header class="tool-head"><div class="wrap tool-grid">
<div>
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">Exposure checklist</span></nav>
<h1>Data Broker Exposure Checklist</h1>
<p class="dek">Ten quick questions. You get the kinds of brokers that usually list people like you, 20 official opt-out pages, and one service that fits if you would rather not do it yourself.</p>
<div class="promise">{pic("spot-on-device", "", "72px", display_w=160)}<p><strong>Nothing you pick leaves this browser.</strong>No name or email fields, no server calls.</p></div>
</div>
<figure class="plate hide-img-sm">{pic("hero-tool", "Illustration: a checklist on a clipboard with a magnifying glass showing a house, a phone and an envelope.", "(min-width: 60rem) 38vw, 100vw", eager=True, hide_sm=True)}</figure>
</div></header>

<div class="progress" aria-hidden="true"><div class="wrap"><span id="progress-text">0 of {len(Q)} answered</span><span class="progress-bar"><i id="progress-fill"></i></span><span>About 2 minutes</span></div></div>

<section class="section-tight"><div class="wrap">
<noscript><p class="note"><strong>JavaScript is required</strong> so the checklist can run on your device without sending answers anywhere.</p></noscript>
<div class="panel">
<form id="checklist-form" class="tool-form" novalidate>
{form}
<p id="form-error" class="form-error" role="alert" hidden></p>
<div class="form-actions"><button class="btn btn-primary" type="submit">See my results <span class="arrow" aria-hidden="true">&rarr;</span></button><button class="btn-reset" type="button" id="reset-checklist">Clear answers</button></div>
</form>
</div>

<div id="results-live" class="visually-hidden" aria-live="polite"></div>

<div id="results" class="results" hidden tabindex="-1">
<div class="results-head"><p class="meta">Your estimate &middot; made in this browser</p><h2>Where people like you usually show up</h2><p id="result-summary" class="dek"></p></div>
<div id="score-row" class="meters"></div>

<div id="primary-offer" class="offer" data-sticky-trigger><!-- AFFILIATE_PLACEHOLDER: Optery --></div>

<h3>Other services, if that one doesn’t fit</h3>
<ul class="alt-list">
<li><span class="svc">Incogni</span><p>Standard from $7.99/mo billed yearly ($95.88). Sells in the US, UK, EU, Canada and more. <a href="/compare/incogni-vs-deleteme/">Compare with DeleteMe</a></p>{offer_link("incogni", "tool-secondary", "See Incogni plans", "textlink")}</li>
<li><span class="svc">DeleteMe</span><p>$129/yr for 1 person. A personal privacy expert on every plan. US plans for US residents.</p>{offer_link("deleteme", "tool-secondary", "See DeleteMe plans", "textlink")}</li>
<li><span class="svc">Aura</span><p>Identity-protection bundle that includes removal from 525+ brokers (per its pricing page). Individual from $12/mo, 14-day trial.</p>{offer_link("aura", "tool-secondary", "See Aura plans", "textlink")}</li>
</ul>

<h3>Do it yourself: official opt-out pages</h3>
<p class="small">These go to each company’s own page and can move. This is a starter list, not a full catalog, and a link here does not mean the site has a record about you.</p>
<ul id="broker-list" class="broker-list"></ul>
<div class="form-actions"><button class="btn btn-line" type="button" id="download-checklist">Download this list (.txt)</button><button class="btn btn-line" type="button" id="remind-checklist">Remind me in 3 months (calendar file)</button></div>
<p class="fine mt-3">Both files are made in your browser, not uploaded. Listings often come back, so a re-check every few months is worth it.</p>
</div>
</div></section>

<section class="section ruled-top"><div class="wrap layout-article"><div class="prose">
<h2 class="mt-0">Questions</h2>
<div class="faq">
<details open><summary>Does any of this leave my device?</summary><div><p>No. The script on this page makes no network requests, and you are never asked for your name or contact details. GitHub Pages, our host, still sees that your browser loaded the page, as described in the <a href="/privacy/">privacy policy</a>.</p></div></details>
<details><summary>Why not just search for my name for me?</summary><div><p>That would mean sending your name to us or to someone else. This tool is built so that never happens. If you want a company to search for you, use a removal service and read its privacy policy first.</p></div></details>
<details><summary>How should I read “often listed”?</summary><div><p>It describes common public sources for people who answered like you did. It is not a measurement of your actual records; we have not looked you up.</p></div></details>
<details><summary>Why is one service recommended over the others?</summary><div><p>It is picked by your region: Optery for US residents because it has a free plan and the lowest published paid price we found; Incogni elsewhere because Optery says it only serves US customers. It is not a test result.</p></div></details>
</div></div>
<aside><div class="note"><strong>Comparing services?</strong> See <a href="/best-data-removal-services/">all four services compared by situation</a>, or <a href="/compare/incogni-vs-deleteme/">Incogni vs DeleteMe</a>. Both start with a quick answer.</div></aside>
</div></section>
'''
    ld = [ORG,
          {"@type": "WebApplication", "name": "Data Broker Exposure Checklist", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
           "browserRequirements": "Requires JavaScript", "url": SITE + "/tools/data-broker-exposure-checklist/",
           "image": SITE + "/assets/img/hero-tool-1152.webp", "isAccessibleForFree": True,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": SITE + "/#org"},
           "description": "A free, client-side checklist that estimates which kinds of data-broker and people-search sites often list people in your situation. Answers stay in the browser."},
          crumbs_ld([("Home", "/"), ("Data Broker Exposure Checklist", "/tools/data-broker-exposure-checklist/")])]
    return page("/tools/data-broker-exposure-checklist/", "Data Broker Exposure Checklist: free, private, 2 minutes | Stealthy Apps",
                "Ten questions that estimate which kinds of data brokers and people-search sites likely list you, with 20 official opt-out links. Runs in your browser; nothing is sent to a server.",
                main, og="checklist", ld=ld, preload_img=("hero-tool", "(min-width: 60rem) 38vw, 100vw"),
                scripts=("/tools/data-broker-exposure-checklist/app.js?v=" + CSS_V,), sticky=sticky, preload_media="(min-width: 40.01rem)")
