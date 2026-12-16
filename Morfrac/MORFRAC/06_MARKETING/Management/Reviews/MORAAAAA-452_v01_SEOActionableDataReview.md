---
type: marketing_management_review
source_agent: Marketing
created: 2026-12-16
audience: internal
status: validated_for_a_stated_scope
as_of: 2026-12-14
report_revision: v01
paperclip_issue: MORAAAAA-452
paperclip_issue_uuid: b6e1990a-57b8-4150-bdd1-785b5a5c8823
related_findings:
  - seo_actionable_data_validation
  - seo_pipeline_reconciliation_required
  - dogbone_controlled_opportunity
related_concepts:
  - seo_remediation
  - technical_seo
  - metadata
  - internal_linking
related_projects: []
related_reports:
  - 06_MARKETING/SEO_Agent/Action_Plans/2026-12-14_seo_action_plan.md
---

# SEO Actionable Data Validation and Remediation Plan v1

## Audience, confidentiality and status

- Audience: internal MORFRAC team, minimum necessary access.
- Confidentiality: internal.
- Status: validated management review for the stated evidence scope; not externally released.
- Intended use: prioritisation, evidence reconciliation and implementation briefing.
- This record does not authorise website changes, publication, external communication, spend, commercial commitments or technical claims.

## Objective and scope

Validate the 14 December SEO action plan, reconcile reliable and conflicting metrics, rank the commercially relevant opportunities, and define a controlled remediation sequence for the first 48 hours, days 1–7 and days 8–30.

Evidence window: 2026-12-07 to 2026-12-14. No fresh analytics query was requested or run.

## Evidence reviewed

1. Canonical source: `06_MARKETING/SEO_Agent/Action_Plans/2026-12-14_seo_action_plan.md`, created 2026-12-14, SHA-256 `f5ecf1f591b93226479a6616859e2dc8cfd5107c9653abb39217679f5e604810`.
2. Parent evidence: issue identifier MORAAAAA-451, issue UUID `8c223af7-04a2-4f48-b55c-97169133e75a`, comment UUID `df8dd27a-f34b-4ee0-a4c7-567b6887fb54`.
3. SEO Intelligence contribution: MORAAAAA-453, issue UUID `1efc4e3c-0594-4f55-aa6d-b7e148db376e`, result-comment UUID `9afa34ce-4c43-4628-bcb8-854568276036`. It validated source integrity, count bases, conflicts, opportunity ranking, assumptions and unsafe claims.
4. SEO Execution contribution: MORAAAAA-454, issue UUID `328ab071-921a-4805-903d-ae357f0a112f`, result-comment UUID `7a2e8f2d-d171-44d8-86c3-767ed4586e69`. It supplied no-mutation remediation instructions, sequencing, ownership, acceptance checks, rollback cautions and recrawl verification.

## Management conclusion

The evidence supports immediate diagnostic and briefing work, not bulk template deployment.

Dogbone is the strongest validated page-level opportunity in the recorded period: reported position 5.31, CTR gap 3.25, opportunity score 135, 134 impressions, one click and 0.75% CTR. These values make it the clearest controlled visibility-and-capture candidate; they do not prove demand, conversion impact or revenue.

The broad warning recomputation may indicate a large structural opportunity, but the action plan's template-cluster table reports zero issues. Until page-level warnings are joined to actual templates/components and a compatible recrawl reconciles the count basis, template attribution, bulk scope and the executive “zero issues” statement are unresolved.

## Validated findings

- Crawl snapshot: 500 crawled URLs, 471 indexable URLs, four HTTP 404 failures and 475 unique flagged pages.
- Page-warning incidences: 465 missing-alt, 142 short-title, 127 thin-content, 115 multiple-H1, 85 missing-description, 50 long-title, 26 missing-H1, 18 long-description, 13 short-description and six weak-internal-linking warnings.
- The warning categories total 1,047 incidences, not unique pages; one page may occur in multiple categories.
- Missing-alt occurrences increased from 3,187 to 3,200, a change of 13 occurrences. The 3,200 value is an image-occurrence count, not a page count, and includes empty or repeated uses.
- Decorative images require deliberate classification; an intentionally empty alt attribute may be correct.
- The source's “500 internal-linking opportunities” is not equivalent to six weak-internal-linking warnings and is not proven to represent 500 unique actionable URLs.
- Selected Powerfurl, Mloop and Morfblock rows are useful candidate targets, but source/target context, locale, canonical route and existing links must be verified.

## Conflicting evidence and controls

| Field | Reliable observation | Conflict or limitation | Management treatment |
| --- | --- | --- | --- |
| Template risk | Recomputed warning incidences are non-zero | Every saved template cluster reports zero issues and zero structural risk | Treat template totals as conflicting or historical; no bulk template remediation |
| Dogbone issue fields | Metadata table flags short title; fix row identifies title/internal-link review | Detailed row reports `issue_count: 0` and `issues: nan` | Use explicit page-level fields; do not treat issue count as reconciled |
| Alt warnings | 465 pages and 3,200 occurrences recorded | Decorative, repeated and missing attributes are not separated | Classify image role before writing alt text |
| Internal links | Six weak-link warnings and selected score-65 candidates | Summary also reports 500 opportunities with unknown deduplication | Require page-level source/target/context export |
| 404s | Four failures recorded | URLs, referrers, business importance and intended routes are absent | Triage as hygiene until mapped; no generic redirects |

## Opportunity ranking

1. Dogbone landing page — high confidence for controlled metadata and contextual-link review.
2. 70XL product page — medium-confidence product-discoverability candidate; validate rendered metadata, canonical/indexability and query evidence.
3. Aluminium/titanium/stainless-steel content cluster — medium-confidence technical-authority candidate; validate language, canonical relationships and topic overlap.
4. Product-family contextual linking — scalable candidate after source/target and locale validation.
5. Metadata, H1, alt and thin-content patterns — potentially large structural lever but only a verification priority until template reconciliation.
6. Four 404s — immediate hygiene triage, with commercial importance unknown until URLs and referrers are mapped.

## Priority matrix and staged plan

| Window | Workstream | Owner | Dependency | Measurable acceptance criterion |
| --- | --- | --- | --- | --- |
| First 48 hours | Baseline and rollback controls | Web/CMS owner | Staging/preview access and current crawl export | Pre-change URL-level manifest records current status, metadata, H1, links, canonical/locale context and rollback reference |
| First 48 hours | Four-404 mapping | SEO Intelligence + Web/CMS owner | Four failing URLs, referrers, sitemap/canonical context and intended disposition | All four URLs are individually classified; no redirect or removal proposed without an evidenced route decision |
| First 48 hours | Warning/template reconciliation | SEO Intelligence + SEO Execution | Page-level warning export with locale, rendered value and component/template | Every selected warning is mapped as page-specific, shared-component or unresolved; zero-issue conflict is documented |
| First 48 hours | Dogbone controlled review | SEO Execution + Marketing + Web/CMS owner | Current Spanish metadata, canonical/hreflang, approved claim source and candidate Spanish link sources | One reviewed metadata candidate and 2–5 contextual-link candidates exist in preview; no live deployment |
| Days 1–7 | Approved 404 dispositions | Web/CMS owner | Completed route classification and implementation authority | Each changed URL has the approved final response; redirects are single-hop and locale-relevant; sitemap/internal links are clean |
| Days 1–7 | Metadata and H1 pilot | Web/CMS owner + SEO Execution | Reconciled URLs/components and reviewed copy | Each selected canonical page has one accurate locale-appropriate title, description and primary H1; unchanged controls show no regression |
| Days 1–7 | Image-alt pilot | Content/UX + Web/CMS owner | Occurrence export and decorative/informative classification | Audited images have deliberate roles; decorative images remain intentionally empty; informative images have accurate alternatives |
| Days 1–7 | Contextual links | SEO Execution + Web/CMS owner | Validated canonical, live, matching-language routes | Each inserted link is contextual, crawlable and non-redirecting; no self-link, boilerplate or cross-language collision |
| Days 1–7 | Thin-content triage | SEO Execution + Marketing | URL role, main-content extraction, duplication context and claim boundary | Each candidate is classified as content gap, legitimate short page, utility page or consolidation-review case; only evidenced gaps receive briefs |
| Days 8–30 | Controlled scale-out | Web/CMS owner + SEO Execution | Successful pilots, reconciled component groups and release authority | Each batch has a manifest and controls; recrawl shows intended warning reduction without metadata, canonical, locale or template regressions |
| Days 8–30 | Content production | Technical Content Production + Engineering/CTO review | Approved brief and verified technical claims | Draft answers the identified intent gap, is unique and locale-appropriate, and contains no unverified technical claims; publication remains separate |
| Days 8–30 | Measurement | Marketing + SEO Intelligence | Authorised like-for-like comparison after sufficient observation window | Implementation recrawl confirms deployment; any later performance comparison uses matching scope and does not claim unsupported causality |

## Implementation instructions

### 404s

Export the four URLs with response evidence, referrers, sitemap inclusion, canonical target and prior purpose. Classify each as broken reference, moved equivalent, deliberate retirement or application failure. Correct broken internal references; use a one-to-one permanent redirect only for validated semantic and locale equivalence; do not redirect unknown or retired URLs to a generic home/category page. Recrawl sources, referrers and destinations and check for chains, loops and remaining sitemap/canonical/hreflang references.

### Metadata

Map each warning to the rendered canonical URL, locale, page role, current field and CMS/component origin. Deduplicate by canonical page and separate legitimate locale/SKU variants. Repair confirmed shared defects at component level; treat editorial pages individually. Preserve prior values and deploy in reversible batches. Acceptance requires one non-empty, accurate, locale-appropriate title and description per selected canonical page, without duplicate, mixed-language or unsupported-claim regressions.

### H1 structure

Export rendered DOM H1 count, text, page role, locale and component origin. Diagnose visible headings, responsive duplicates, modals and reusable components before changing anything. Use one meaningful visible primary H1 per canonical page and retain logical hierarchy and accessibility. Recrawl changed pages and representative component controls; inspect desktop and mobile rendering.

### Image alternatives

Export every flagged occurrence with URL, asset, context, rendered alt, repeat count, component and locale. Classify decorative versus informative/functional before writing. Preserve intentional empty alt for decorative images; write concise contextual alternatives for informative/functional images using approved evidence. Do not use filenames, generic “image” text, keyword stuffing or unverified technical claims. Verify repeated components and accessibility controls separately.

### Thin content

Do not treat word count alone as a defect. Reconcile page role, main-content extraction, indexability and duplicate context. Classify commercial/editorial gaps, legitimate short pages, utility pages and consolidation candidates. Produce content briefs only for evidenced intent gaps. Technical Content Production owns public drafting; Engineering/CTO owns technical-claim verification; publication remains separately controlled.

### Internal linking

Separate the six weak-link warnings from the 500 opportunity summary. Export candidate source/target pairs with locale, canonical route, current links, page role and anchor context. Prefer useful contextual in-body links from relevant authority/landing content to live canonical matching-language commercial/support routes. Avoid footer/sitewide additions, exact-match repetition, redirects and cross-language links. Retain an insertion manifest and recrawl both source and target.

### Dogbone controlled brief

Verify current rendered Spanish title/description, canonical/hreflang, visible content and approved claim source. Prepare one Spanish title and one description candidate for review, not final public copy. Identify 2–5 existing Spanish, indexable, contextually relevant source pages for in-body links to the Spanish canonical landing page. Acceptance requires unique Spanish metadata, direct canonical links, useful context and no unverified technical, performance, safety or material claims.

## Verification and release gates

- Every implementation batch requires preview/staging validation, a pre-change manifest, named owner, rollback path and post-change recrawl.
- A recrawl verifies implementation; it does not approve content quality, technical claims or business impact.
- Technical, product, safety, compatibility, material and performance statements require Engineering/CTO evidence.
- Live CMS changes, publication, analytics reads, external communication, advertising spend and commitments require their existing separate authority.
- No ranking, traffic, CTR, conversion or revenue improvement is promised.

## Limitations and unresolved checks

- The four 404 URLs, referrers and intended destinations are unavailable.
- Page-level URL/template/component mapping is unavailable and conflicts with the zero-issue template table.
- Current rendered metadata, DOM causes, image roles, main-content context and complete internal-link pairs are unavailable.
- The Dogbone approved technical/product claim source is unavailable.
- No fresh analytics or Search Console query was authorised.
- The recorded comparison window is only 2026-12-07 to 2026-12-14.
- Aggregate counts do not establish commercial importance, root cause or safe bulk scope.

## Actions not performed

No website edit, CMS change, publication, external communication, analytics query, advertising spend, commercial commitment, technical-claim approval or final public copy was performed.

## Related Links

- [[06_MARKETING/SEO_Agent/Action_Plans/2026-12-14_seo_action_plan]]
- [Parent project issue MORAAAAA-451](/MORAAAAA/issues/MORAAAAA-451)
- [SEO Intelligence result MORAAAAA-453](/MORAAAAA/issues/MORAAAAA-453#comment-9afa34ce-4c43-4628-bcb8-854568276036)
- [SEO Execution result MORAAAAA-454](/MORAAAAA/issues/MORAAAAA-454#comment-7a2e8f2d-d171-44d8-86c3-767ed4586e69)
