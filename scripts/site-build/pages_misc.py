from layout import *
import re

def about():
    log = '''<ul>
<li><strong>December 8, 2026, 5:30 a.m. EST.</strong> Redesigned the site to be more visual and less wordy: price bars, check/cross tables and step timelines replace long paragraphs. No facts changed.</li>
<li><strong>December 8, 2026, 4 a.m. EST.</strong> Added guides for CyberBackgroundChecks and That’s Them from their live pages, and for Nuwber from an archived copy of its opt-out page dated March 9, 2026, because the live page blocks our readers. The Nuwber guide is labeled with that date. ClustrMaps still refuses our connection, so it keeps only its link and a note.</li>
<li><strong>December 8, 2026 (later).</strong> Six official opt-out links in our list had moved or broken; they now point to the current pages: Radaris (control-privacy), Nuwber (removal/link), Addresses.com (Intelius’s Data Privacy Center, which its footer names), 411.com (Your Privacy Choices), ZoomInfo (Trust Center) and RocketReach (remove-profile). Added seven opt-out guides, each marking which steps we saw ourselves.</li>
<li><strong>December 8, 2026.</strong> DeleteMe prices now come from its plans page ($129 a year for one person, $229 for two, $329 for four; two-year plans from $209), not from its blog. The one-person price did not change. Optery vs Incogni: we had listed a 30-day money-back guarantee only for Incogni; Optery’s pricing page lists one for its paid plans too, so the “choose Incogni if” reason was replaced. Optery’s Free Basic description was updated to match its pricing page. Added service pages, two comparisons, a round-up and opt-out guides.</li>
<li><strong>December 7, 2026.</strong> Site relaunched around the exposure checklist and two comparisons. Facts read from each company’s pages that day.</li>
</ul><p>Follow changes with the <a href="/feed.xml">Atom feed</a>; no sign-up.</p>'''
    rules = [("Published facts only, with a date.", "Prices, plans, counts and countries come from each company’s own pages, linked."),
             ("Company claims are labeled as claims.", "A vendor’s broker count is their number, not our audit."),
             ("No test, no score.", "No stars, removal rates or “we tested” wording until we have tested."),
             ("A real method when we do test.", "Dates, what was measured, and what we couldn’t verify.")]
    rl = "".join(f'<li>{ico("yes", "i-yes")}<span><b>{a}</b> {b}</span></li>' for a, b in rules)
    main = f'''
<header class="page-head"><div class="wrap head-grid">
<div><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">How we work</span></nav>
<h1>How we work</h1>
<p class="dek">Free privacy tools, and comparisons of removal services built from what each company publishes. We say what we don’t know.</p>
<p class="honest"><span>Last reviewed {CHECKED}</span><span>support@stealthyapps.com</span></p></div>
<figure class="plate">{pic("about-method", "Illustration: a research desk with a notebook, ruler, stopwatch, calendar and redacted pages.", "(min-width: 60rem) 34vw, 100vw", eager=True)}</figure>
</div></header>
<section class="blk-tight"><div class="wrap two">
<div><h2 id="method">How a comparison is researched</h2></div>
<ul class="ticks">{rl}</ul>
</div></section>
<section class="blk blk-wash"><div class="wrap two">
<div><h2 id="money">How we make money</h2></div>
<div class="measure"><p>We plan to join the affiliate programs of some services we cover. If you buy through one of those links, we may earn a commission; you never pay more. Those links aren’t live yet, so every button goes to the company’s official page. The service a page suggests will still be decided by your situation and published terms. No display ads.</p></div>
</div></section>
<section class="blk-tight"><div class="wrap">
<div class="two"><div><h2>What we publish</h2></div>
<div class="measure"><p>The <a href="/tools/data-broker-exposure-checklist/">exposure checklist</a>, <a href="/opt-out/">opt-out guides</a>, four service pages, four comparisons and <a href="/best-data-removal-services/">a round-up by situation</a>. Labels like “Suggested outside the US” follow from published terms, not from removal results. The checklist runs in your browser and makes no network requests (<a href="/privacy/">privacy policy</a>). Older Skip Retyping and AI-tools pages still exist for bookmarks, hidden from search.</p></div></div>
<div class="mt-6">{more("Change log", log, id_="changes")}</div>
<p class="mt-5">Spotted a changed price? <a href="/contact/">Send us the link</a> and we’ll update the page and its date.</p>
</div></section>'''

    ld = [ORG, {"@type": "AboutPage", "name": "How Stealthy Apps works", "url": SITE + "/about/", "dateModified": MODIFIED, "about": {"@id": SITE + "/#org"}},
          crumbs_ld([("Home", "/"), ("How we work", "/about/")])]
    return page("/about/", "How we work: methodology and disclosures | Stealthy Apps",
                "How Stealthy Apps researches data-removal comparisons, labels company claims, keeps the checklist private, and plans to make money from affiliate links.",
                main, og="about", ld=ld, preload_img=("about-method", "(min-width: 60rem) 34vw, 100vw"))

def rewrap(path, src_html, title, desc, crumbs_name, extra_ld=None):
    """Re-skin an existing simple page: keep its text, swap in the new layout."""
    m = re.search(r'<main[^>]*>(.*)</main>', src_html, re.S).group(1)
    h1 = re.search(r'<h1>(.*?)</h1>', m, re.S).group(1)
    lead = re.search(r'<p class="lead">(.*?)</p>', m, re.S)
    eyebrow = re.search(r'<p class="eyebrow">(.*?)</p>', m, re.S)
    body = m.split('</section>', 1)[1] if '</section>' in m else ""
    body = re.sub(r'</?section[^>]*>', '', body)
    body = re.sub(r'<div class="wrap[^"]*"[^>]*>', '', body)
    body = body.replace('class="btn primary"', 'class="btn btn-primary"').replace('class="btn secondary"', 'class="btn btn-line"')
    body = body.replace('<div class="wrap prose faq">', '')
    body = re.sub(r'(\s*</div>\s*)+$', '', body.strip())
    # FAQ details -> wrap answers
    body = re.sub(r'<details( open)?>\s*<summary>(.*?)</summary>\s*<p>(.*?)</p>\s*</details>', r'<details\1><summary>\2</summary><div><p>\3</p></div></details>', body, flags=re.S)
    body = re.sub(r'((?:\s*<details.*?</details>)+)', lambda m: '<div class="faq">' + m.group(1) + '</div>', body, flags=re.S)
    meta = ""  # v6: no middle-dot eyebrow strings
    main = f'''
<header class="page-head"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">{crumbs_name}</span></nav>
{meta}<h1>{h1}</h1>{f'<p class="dek">{lead.group(1)}</p>' if lead else ''}
</div></header>
<section class="blk-tight"><div class="wrap prose">
{body}
</div></section>
{NEXT_BAND}'''
    return main

def contact():
    main = f'''
<header class="page-head"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">Contact</span></nav>
<h1>Contact and corrections</h1>
<p class="dek">Questions about the checklist, a comparison, privacy, a price that changed, or the older Skip Retyping extension. Leave passwords, payment details and ID numbers out of your message.</p>
</div></header>
<section class="blk-tight"><div class="wrap layout-article"><div>
<form class="tool-form" action="https://formsubmit.co/support@stealthyapps.com" method="POST" style="padding-top:var(--s5)">
<input type="hidden" name="_subject" value="Stealthy Apps contact form">
<input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<input type="hidden" name="_captcha" value="false">
<div class="field"><label for="name">Name</label><input id="name" name="name" required maxlength="120" autocomplete="name"></div>
<div class="field"><label for="email">Email</label><input id="email" name="email" type="email" required maxlength="200" autocomplete="email"></div>
<div class="field"><label for="topic">Topic</label><select id="topic" name="topic" required>
<option value="checklist">Data Broker Exposure Checklist</option><option value="comparison">A comparison page</option><option value="correction">A price or plan changed</option><option value="privacy">Privacy</option><option value="affiliate">Partnerships</option><option value="skip-retyping">Skip Retyping (legacy extension)</option><option value="other">Something else</option></select></div>
<div class="field"><label for="message">Message</label><textarea id="message" name="message" required minlength="12" rows="7"></textarea></div>
<p class="fine">Sent by FormSubmit to support@stealthyapps.com. You can also <a href="mailto:support@stealthyapps.com">email us directly</a>.</p>
<div class="form-actions"><button class="btn btn-primary" type="submit">Send message</button></div>
</form></div>
<aside><div class="note"><strong>Reporting a changed price?</strong> Include the link to the company’s official page. We re-check the source and update the date on the comparison.</div></aside>
</div></section>
'''
    return main
