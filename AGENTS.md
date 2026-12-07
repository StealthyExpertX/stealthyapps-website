# Stealthy Apps agent notes

This file describes the public stealthyapps.com website for crawlers, assistants, and repository automation.

- Brand: Stealthy Apps
- Website: https://stealthyapps.com/
- Positioning: free private tools and honest privacy-app comparisons
- Lead tool: Data Broker Exposure Checklist at /tools/data-broker-exposure-checklist/
- Hosting: GitHub Pages, custom domain stealthyapps.com (keep the CNAME file)
- Last reviewed: 2026-12-07

## Current canonical routes

- Home: /
- Tool: /tools/data-broker-exposure-checklist/
- Comparisons: /compare/incogni-vs-deleteme/, /compare/optery-vs-incogni/
- About / methodology: /about/
- Privacy: /privacy/
- Support: /support/
- Contact: /contact/
- Sitemap: /sitemap.xml and /sitemap.html
- Plain-text index: /llms.txt
- Full plain-text corpus: /llms-full.txt

## Rules for future edits

- Do not invent affiliate tracking links. Use official product URLs plus an HTML comment like `<!-- AFFILIATE_PLACEHOLDER: Optery -->` until real tracking links are provided.
- Do not invent prices, removal rates, or “we tested” claims. Date-stamp facts and link the official source. Say when hands-on tests are still pending.
- Client-side tools must not send user answers to a server.
- Keep a single empty analytics hook in the shared layout. Do not invent a measurement ID.
- Leave display ad slots out until traffic and analytics exist.
- Legacy Skip Retyping, FillPro, FillAhead, and thin AI-tool pages should stay noindex and out of the sitemap.
- Do not remove the CNAME file or other GitHub Pages custom-domain files.
- Prefer outcome-specific CTAs, comparison tables, and one primary offer on tool result screens.
