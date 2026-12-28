---
type: report
source_agent: Marketing
created: 2026-12-28
audience: internal
status: draft
revision: v03
related_findings: []
related_concepts: []
related_projects: ["SEO report"]
related_reports: ["MORAAAAA-667_v02_SEO_Fixes_Checklist"] 
---
# SEO fixes checklist

**Start with the four 404s.** The 28 December crawl recorded four missing pages. The other 471 pages have warnings that need checking.

### 1. Missing pages — Web team and product owner

- [ ] [Morfblock product](https://www.morfrac.com/shop/morfblock-light-4-p-12338)
- [ ] [Morfblock in Spanish](https://www.morfrac.com/es/shop/morfblock-light-4-p-12338)
- [ ] [Solution](https://www.morfrac.com/solution)
- [ ] [Solution in Spanish](https://www.morfrac.com/es/solution)

Check the English and Spanish Morfblock Light 4 P pages against the product code, specifications and availability. For /solution and /es/solution, check the old content and referring links. A similar name like /solutions is insufficient evidence for a redirect.

| Finding | Required outcome |
|---|---|
| Page should still exist | Restore it. The correct content loads at the original address with HTTP 200. |
| An equivalent page exists in the same language | Use one permanent redirect (301 or 308). The destination returns 200 with the right product or content. |
| Intentionally removed without an equivalent | Document the decision and retain 404 or 410. Avoid sending visitors to the homepage. |

**Pass** when each URL has a verified outcome, no redirect chain or loop, and internal links, sitemaps and language references no longer point to retired addresses.

### 2. Category pages — Web team and Marketing

- [ ] [Dogbone](https://www.morfrac.com/shop/category/dogbone-25)
- [ ] [Morfblock ES](https://www.morfrac.com/es/shop/category/morfblock-17)

The 81 categories include 58 missing-description flags and 65 multiple-H1 flags. These overlap. Inspect the rendered English Dogbone and Spanish Morfblock categories as samples before changing a shared template.
- [ ] **Title** — identify the category clearly in the page language. A short title alone is fine if it describes the page accurately.
- [ ] **Meta description** — give a brief, distinct summary of what shoppers will find. Avoid generic text repeated across categories.
- [ ] **H1** — use one clear visible main heading as the design target. Retain useful subheadings and correct redundant headings only after confirming the duplication.

**Pass** when the title, description and heading match the category on desktop and mobile, and unrelated categories remain correct.

#### Read the evidence before assigning fixes

The 28 December 2026 template analysis (lines 1–2, shop_category) counts pages once per flag. Of 81 pages, 58 lack a meta description (71.6%), 65 have multiple H1s (80.2%) and 0 lack an H1 (0%). Assuming the same 81 distinct pages, at least 58 + 65 − 81 = 42 have both flags and at most min(58, 65) = 58 do. Start with a shared template inspection. These counts establish neither a penalty nor a cause.

The indexation audit (lines 1–501) gives 81 distinct URLs filtering the URL column for /shop/category/. Of these, 40 use English paths and 41 use /es/. The 16 /page/ paths include six English and ten Spanish paths already counted. Verify rendered language. Equal totals cannot establish template membership. The raw crawl exceeds the reader limit. For exact overlap, SEO needs one row per URL in the same crawl with crawl ID, exact URL, template, description value and missing flag, H1 count and multiple flag. Check unmatched and duplicate keys before counting both flags together.

| Pilot path on https://www.morfrac.com | Audit line | Snapshot |
|---|---|---|
| /shop/category/powerfurl-1 | 16 | English, 200 |
| /es/shop/category/powerfurl-1 | 26 | Spanish, 200 |
| /shop/category/powerfurl-1/page/2 | 127 | English, 200, noindex |
| /es/shop/category/powerfurl-1/page/2 | 219 | Spanish, 200, noindex |

Duplicate H1 lines 11 and 14 group repeated headings across Powerfurl URLs. Duplicate meta line 4 groups ten URLs sharing a populated description. Neither export assigns missing meta or multiple H1 to these examples. SEO should check pagination intent and product discovery before proposing any indexation change.

#### Pilot before wider changes

- [ ] **Web** checks Dogbone, Morfblock ES and the four paths above in an authorised test environment. Compare source and rendered head on desktop and mobile. A shopper can see introductory copy while the head lacks a meta description. If a populated field disappears across categories, trace template mapping and locale fallback. If individual translations are blank, Marketing supplies the missing text after checking the listing.
- [ ] **Marketing and site owner** verify language and selection. Illustrative drafts only — EN “Explore Powerfurl models and compare the options listed for each model.” ES “Consulta los modelos Powerfurl y compara las opciones de cada modelo.” For page two, identify the next selection in the correct language where appropriate.
- [ ] **Web** counts H1 elements within each rendered document, including hidden responsive variants. Check whether a shared banner and category title both use H1 or an editor added an H1 in the introduction. Keep one visible category H1, use H2 for sections and H3 for nested groups. Illustrative hierarchy — H1 Powerfurl → H2 Models / Modelos → H3 model name. Preserve navigation, styling and meaningful copy.
- [ ] **Proposed 2026-12-29** — Web records before and after HTML and screenshots at both widths, including an unrelated control category. Pass with one nonempty localized meta description in the head, one visible descriptive H1, logical subordinate headings, accurate titles and working pagination with no control regression.
- [ ] **Proposed 2026-12-30** — SEO recrawls the authorised test set with equivalent settings, joins by URL and confirms zero missing descriptions, missing H1s or multiple H1s on corrected pages. Compare canonical and robots values against intended settings. Hold rollout on failures. Log URL, locale, date, evidence, owner and outcome. Site owner records any exception with rationale and expiry. Web corrects failures and SEO retests on 2027-01-04 or records a revised date if access is pending. All dates are proposed.

### 3. Images — Content and Web



- [ ] Check each image in context. Describe meaningful details for product images, give an image-only button an accessible action label, and use `alt=""` for decoration. **Pass** when someone using a screen reader can understand the information or action without hearing redundant text.

### 4. Preferred URLs and languages — SEO and Web



- [ ] Verify that each canonical tag identifies the intended page that search engines should index. Confirm it loads directly with 200 in the correct language. Check that English and Spanish translation tags (`hreflang`) point to each other where applicable. **Pass** when language links work both ways and products on later category pages remain reachable.

### 5. Dogbone — SEO and Web

- [ ] [English](https://www.morfrac.com/shop/dogbone60-23-12467)
- [ ] [Spanish](https://www.morfrac.com/es/shop/dogbone60-23-12467)

The two addresses with zero incoming links are alternate URLs. Check the preferred product pages first. If links are genuinely missing, add direct links from relevant pages in the same language. **Pass** when a fresh crawl shows the intended links reaching the correct product without redirects.

### 6. Torlon Balls — Marketing

- [ ] [Torlon Balls](https://www.morfrac.com/shop/torbol-3-8-torlon-balls-9-525-3-8-10-pack-12816)

- [ ] Hold the rewrite. One click from 15 impressions is too little to establish a problem. Confirm the Search Console date range, filters, query and exact product URL, then compare the title and description with the actual page. **Pass** when a specific change is justified or the reason for leaving the copy unchanged is recorded.

For each check, record the URL, language, owner, original finding, decision and dated retest. These are acceptance criteria based on saved evidence. No live checks or edits were made.
## Related Links

- [[06_MARKETING/Management/Reviews/MORAAAAA-667_v02_SEO_Fixes_Checklist]]
- [[06_MARKETING/SEO_Agent/Template_Analysis/2026-12-28_template_cluster_analysis.csv]]
- [[06_MARKETING/SEO_Agent/Indexation_Audit/2026-12-28_indexation_audit.csv]]
- [[06_MARKETING/SEO_Agent/Duplicate_Content/2026-12-28_duplicate_h1.csv]]
- [[06_MARKETING/SEO_Agent/Duplicate_Content/2026-12-28_duplicate_meta_descriptions.csv]]
- Specialist reviews MORAAAAA-671 and MORAAAAA-672

- Previous report — v01 SEO_Fixes_Checklist.md
- MORAAAAA-667 · Source MORAAAAA-662 (ac0dbb64-2176-4a2c-af22-ea42206b6b17, comments 9900b52e-f56d-427d-8793-1a5d4362d15d and ccaf01c2-0af1-4a6c-9d51-c522cfed80f3)
