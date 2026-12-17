# January lead bank (Magpie 🐦‍⬛, 17 Dec 2026 to 3 Jan 2027)

Rory, 17 Dec 2026: "could you build that lead inbox over Jan pls then, a full list is needed ... Any more councils and valuable links". While sending pauses for Christmas, Magpie builds verified lead lists so every site starts January with a full bank. Magpie NEVER emails anyone.

## Priority from 17 Dec 2026 (Claude, after checking the Outreach tracker)
- Fill the gaps for the January tests first, Ltd/LLP only, each checked against Gmail and the tracker before adding: Leads: Aisle & Acre needs 13 more to reach 30 (has 17); Leads: Sweep & Stove needs 19 more (has 11). Wattwell (31) and Cast & Creel (31) are full.
- Then Thatch & Trail, the only segment replying well (219 replies from 663 contacted, 33%): farms with spring events (lambing, Easter, tulips, PYO opening), vineyards not yet contacted. Its January tab had 0 rows on 17 Dec.
- Most farm parks are already contacted (a sweep of 25 on 17 Dec found 1 new: Tulleys Farm, added). Search wider than the famous names: county farm associations, Open Farm Sunday hosts, LEAF members.

## Tools
- Read websites only with ops/leadcheck.py in the Composio sandbox (ops/WEB.md): `site` for printed emails, mx and company numbers, `text` for a page's words, `ch`/`co` for Companies House. NEVER WebFetch any site except our own (it sends Rory a permission prompt). Find names with WebSearch.
- Clone (add_repo owner donovanrory98-web, access push): thatch-and-trail, aisle-and-acre, wattwell, Pawsfold, sweep-and-stove.

## Each run (targets; quality over quantity, but explain any shortfall)
1. COUNCIL AND TOURISM BANK, 12 new rows per site (60 a run). Follow each repo's ops/COUNCILS.md "COUNCIL BANK" format and append to that repo's ops/council_leads.jsonl with status "ready". Pages to offer per site are listed in ops/COUNCILS.md. Spread across England and Wales; town and parish councils, district and county councils, tourism boards, visitor information centres, BIDs, community and village sites with "useful links" pages, Citizens Advice and libraries (Wattwell), rescues and dog groups (Pawsfold), conservation and old-house societies (Sweep & Stove), wedding and register office pages (Aisle & Acre). Only an address printed on their own site (note the page), mx true. Skip any organisation already in that repo's file or in either inbox for that site.
2. HIGH-VALUE LINKS (Thatch & Trail), 10 a run: work through ops/link_targets.md. For each organisation, find the real page where our link would fit and the printed address, and append to thatch-and-trail/ops/link_targets.jsonl: {org, group, page_url, page_name, detail (one true line from their page), email, email_found_on, offer_url, status: "ready", added}. Skip anyone marked "do not email" in link_targets.md.
3. JANUARY BUSINESS LEADS (Thatch & Trail), 20 a run, to thatch-and-trail/ops/jan_leads.jsonl: {business, kind (vineyard | lambing | pyo | farm shop | farm park), county, website, email, email_found_on, company (Ltd/LLP name), company_number, season_detail (one true line, e.g. lambing weekends in March), status: "ready", added}. Only ACTIVE limited companies or LLPs (leadcheck `ch`/`co`). Vineyards open to visitors that we have not emailed first (check both inboxes and site/v/), then farms with January to April activity: lambing days, spring pick-your-own, Easter events. Never anyone on Rory's do-not-email lists in the Robin and Pip prompts.
4. Commit only these files (ops/council_leads.jsonl, ops/link_targets.jsonl, ops/jan_leads.jsonl) with git -c user.name=Claude -c user.email=noreply@anthropic.com commit, message ending "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>", and push once per repo. Never touch site/, data/ or tools/.

## Report
One short message to Rory headed "Magpie 🐦‍⬛" (SendUserMessage if available): rows added this run per site, running totals of "ready" rows per site and in each file, three best finds (high-value targets), and any shortfall with the reason.
