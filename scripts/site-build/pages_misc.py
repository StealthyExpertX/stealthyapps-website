from layout import *
import re

def about():
    main = f'''
<header class="article-head"><div class="wrap tool-grid">
<div><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">How we work</span></nav>
<h1>How we work</h1>
<p class="dek">Stealthy Apps makes free privacy tools and compares the services that remove your data from brokers. We would rather tell you what we don’t know than sound more certain than we are.</p></div>
<figure class="plate">{pic("about-method", "Illustration: a research desk with a notebook, ruler, stopwatch, calendar and redacted pages.", "(min-width: 60rem) 38vw, 100vw", eager=True)}</figure>
</div>
<div class="wrap"><div class="byline"><span>Last reviewed {CHECKED}</span><span>Contact: support@stealthyapps.com</span></div></div></header>
<section class="section-tight"><div class="wrap prose">
<h2>What we publish</h2>
<p>Right now: one tool, the <a href="/tools/data-broker-exposure-checklist/">Data Broker Exposure Checklist</a>; free <a href="/opt-out/">opt-out guides</a> built from each people-search site’s own page; pages on four removal services (<a href="/services/optery/">Optery</a>, <a href="/services/incogni/">Incogni</a>, <a href="/services/deleteme/">DeleteMe</a>, <a href="/services/aura/">Aura</a>); four head-to-head comparisons; and <a href="/best-data-removal-services/">a round-up by situation</a>. None of it is a hands-on test yet, and every page says so in one box titled “What we have and haven’t tested”. Older pages about our Skip Retyping extension and a short-lived AI-tools directory still exist so bookmarks keep working, but they are hidden from search.</p>
<h2 id="method">How a comparison is researched</h2>
<ol class="principles">
<li><div><strong>Published facts only, with a date.</strong><span>Prices, plan contents, broker counts and country lists come from each company’s own pages. Every comparison says when we read them and links the source.</span></div></li>
<li><div><strong>Company claims are labeled as claims.</strong><span>A broker count or “average removals” figure from a vendor is their number, not our audit.</span></div></li>
<li><div><strong>No test, no score.</strong><span>We do not publish star ratings, removal percentages or “we tested this” wording for anything we have not tested. Hands-on tests are pending, and the pages say so.</span></div></li>
<li><div><strong>When we do test, we show the method.</strong><span>A finished test will say what was measured, on which dates, and what we could not verify, especially records in private databases. Screenshots and logs will be real.</span></div></li>
</ol>
<h2>How the “closer fit” labels work</h2>
<p>Labels such as “Closer fit: outside the US” follow directly from published terms: price, country list, free tier or human support. They are not a ranking of how well a service removes data.</p>
<h2>How the checklist works</h2>
<p>The checklist runs entirely in your browser. It asks ten questions, none of them for your name or contact details, and estimates which kinds of databases usually list people with similar answers. The script makes no network requests. See the <a href="/privacy/">privacy policy</a>.</p>
<h2 id="money">How we make money</h2>
<p>We plan to join the affiliate programs of some services we cover. If you buy through one of those links, we may earn a commission; you never pay more. Those tracked links are not live yet, so every button currently goes to the company’s official page. When they go live, the service a page recommends will still be decided by your situation and published terms, and we will keep covering services that don’t pay us.</p>
<p>There are no display ads on the site.</p>
<h2 id="changes">Change log</h2>
<p>Follow changes with the <a href="/feed.xml">Atom feed</a> in any feed reader; it lists corrections and new guides, and needs no sign-up.</p>
<ul>
<li><strong>December 8, 2026, 4 a.m. EST.</strong> Added guides for CyberBackgroundChecks and That’s Them from their live pages, and for Nuwber from an archived copy of its opt-out page dated March 9, 2026, because the live page blocks our readers. The Nuwber guide is labeled with that date. ClustrMaps still refuses our connection, so it keeps only its link and a note.</li>
<li><strong>December 8, 2026 (later).</strong> Six official opt-out links in our list had moved or broken; they now point to the current pages: Radaris (control-privacy), Nuwber (removal/link), Addresses.com (Intelius’s Data Privacy Center, which its footer names), 411.com (Your Privacy Choices), ZoomInfo (Trust Center) and RocketReach (remove-profile). Added seven opt-out guides, each marking which steps we saw ourselves.</li>
<li><strong>December 8, 2026.</strong> DeleteMe prices now come from its plans page ($129 a year for one person, $229 for two, $329 for four; two-year plans from $209), not from its blog. The one-person price did not change. Optery vs Incogni: we had listed a 30-day money-back guarantee only for Incogni; Optery’s pricing page lists one for its paid plans too, so the “choose Incogni if” reason was replaced. Optery’s Free Basic description was updated to match its pricing page. Added service pages, two comparisons, a round-up and opt-out guides.</li>
<li><strong>December 7, 2026.</strong> Site relaunched around the exposure checklist and two comparisons. Facts read from each company’s pages that day.</li>
</ul>
<h2>Corrections</h2>
<p>If a price or plan has changed, <a href="/contact/">send us the link</a> and we will update the page and its date. You can also write to <a href="mailto:support@stealthyapps.com">support@stealthyapps.com</a>.</p>
</div></section>
{NEXT_BAND}'''
    ld = [ORG, {"@type": "AboutPage", "name": "How Stealthy Apps works", "url": SITE + "/about/", "dateModified": MODIFIED, "about": {"@id": SITE + "/#org"}},
          crumbs_ld([("Home", "/"), ("How we work", "/about/")])]
    return page("/about/", "How we work: methodology and disclosures | Stealthy Apps",
                "How Stealthy Apps researches data-removal comparisons, labels company claims, keeps the checklist private, and plans to make money from affiliate links.",
                main, og="about", ld=ld, preload_img=("about-method", "(min-width: 60rem) 38vw, 100vw"))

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
    meta = f'<p class="meta">{eyebrow.group(1)}</p>' if eyebrow and '·' in eyebrow.group(1) else ""
    main = f'''
<header class="article-head"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">{crumbs_name}</span></nav>
{meta}<h1>{h1}</h1>{f'<p class="dek">{lead.group(1)}</p>' if lead else ''}
</div></header>
<section class="section-tight ruled-top"><div class="wrap prose">
{body}
</div></section>
{NEXT_BAND}'''
    return main

def contact():
    main = f'''
<header class="article-head"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">Contact</span></nav>
<h1>Contact and corrections</h1>
<p class="dek">Questions about the checklist, a comparison, privacy, a price that changed, or the older Skip Retyping extension. Leave passwords, payment details and ID numbers out of your message.</p>
</div></header>
<section class="section-tight ruled-top"><div class="wrap layout-article"><div>
<form class="panel tool-form" action="https://formsubmit.co/support@stealthyapps.com" method="POST" style="padding-top:var(--s5)">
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
