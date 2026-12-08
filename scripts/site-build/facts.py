"""v6 shared visual data. Every cell restates a fact already on the service pages (pages_v3.S),
read from each company's own page on the dates in layout.py. No invented numbers, no annualising."""
from layout import *

COLS = [("optery", "Optery"), ("incogni", "Incogni"), ("deleteme", "DeleteMe"), ("aura", "Aura")]
LINKS = {k: f"/services/{k}/" for k, _ in COLS}
ROWS = [
 ("Free plan", {"optery": ("yes", "Free Basic"), "incogni": ("no", "None"), "deleteme": ("no", "None listed"), "aura": ("part", "14-day trial")}),
 ("Sells outside the US", {"optery": ("no", "USA only"), "incogni": ("yes", "UK, EU, Canada and more"), "deleteme": ("part", "US plans are US-only; other countries have separate pages"), "aura": ("q", "Not stated")}),
 ("A person on your case", {"optery": ("part", "From Extended ($14.99/mo)"), "incogni": ("no", "24/7 chat instead"), "deleteme": ("yes", "Every plan"), "aura": ("q", "Not compared yet")}),
 ("Money-back terms", {"optery": ("yes", "30 days, paid plans"), "incogni": ("yes", "All plans"), "deleteme": ("part", "“100% Satisfaction Guarantee”"), "aura": ("part", "60 days, annual plans")}),
]

def svc_matrix(keys=None):
    cols = [c for c in COLS if not keys or c[0] in keys]
    rows = [(r, {k: v[k] for k, _ in cols}) for r, v in ROWS]
    return matrix(cols, rows, f"Published terms compared, checked {CHECKED}", LINKS)

PRICE_ITEMS = {
 "optery-free": ("Optery", "Free Basic", 0, "$0", "", "optery"),
 "optery": ("Optery", "Core", 39, "$39/yr", "or $3.99/mo", "optery"),
 "incogni": ("Incogni", "Standard", 95.88, "$95.88/yr", "$7.99/mo billed yearly", "incogni"),
 "deleteme": ("DeleteMe", "1 person", 129, "$129/yr", "", "deleteme"),
 "aura": ("Aura", "Individual", None, "$12/mo", "Yearly total not published", "aura"),
}
def svc_prices(keys=("optery-free", "optery", "incogni", "deleteme", "aura"), placement=None):
    items = [PRICE_ITEMS[k] for k in keys]
    if placement:  # the free row shares Optery's button with Core; skip a duplicate button
        items = [(n, s, v, l, no, (None if s == "Free Basic" else key)) for n, s, v, l, no, key in items]
    return price_bars(items, placement, max_v=129)

COVER = [("Optery", "Core", 375, "375+", "150+ without Expanded Reach", "optery"),
         ("Incogni", "Every plan", 420, "420+", "", "incogni"),
         ("Aura", "Individual", 525, "525+", "plus Google results", "aura"),
         ("DeleteMe", "1 person", None, "No number", "“All major data broker websites”", "deleteme")]
def svc_coverage():
    return price_bars(COVER, None, max_v=525)

PRICE_NOTE = f'<p class="chart-note">Lowest published plan for one person, from each company’s pricing page, read {PRICES}. Bars show yearly totals only where the company prints one.</p>'
COVER_NOTE = '<p class="chart-note">Each company’s own count of sites it covers. They count differently, so a longer bar isn’t proof of more removals for you.</p>'

ENTRY = {"optery": "Free, or $39/yr", "incogni": "$95.88/yr", "deleteme": "$129/yr", "aura": "$12/mo"}
ENTRY_SUB = {"optery": "Core $3.99/mo, or $39 billed yearly", "incogni": "Standard, $7.99/mo billed yearly", "deleteme": "1 person, 1 year", "aura": "Individual; billing period not stated"}
