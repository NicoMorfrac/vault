---
type: marketing_management_review
source_agent: Marketing
created: 2026-12-06
audience: internal
status: validated_for_stated_scope
as_of: 2026-11-30
issue_identifier: MORAAAAA-300
issue_uuid: 4cc028cf-0458-4ff5-be30-001b4cb0f6f6
report_revision: v01
related_findings:
  - November GA4 traffic increased sharply and was concentrated in Email, Direct, appointment and contact paths.
  - Organic search clicks and impressions increased, while impression-weighted average position worsened.
  - Returned query evidence indicates the covered organic click gain was predominantly branded.
related_concepts:
  - website performance
  - acquisition quality
  - organic search visibility
related_projects: []
related_reports: []
---

# MORFRAC website performance: November 2026 versus October 2026

## Objective and scope

This standalone internal review compares only 2026-11-01–2026-11-30 with 2026-10-01–2026-10-31 for MORFRAC's fixed GA4 property `435000386` and Search Console property `https://www.morfrac.com/`. It uses the 12 authorised current-reader responses: GA4 daily/channels/pages and Search Console daily/queries/pages for each month. No other period, source, project, specialist task or public research was added.

The report separates GA4 traffic from Search Console organic-search performance. It does not infer conversions, leads, revenue, engagement rate, device mix, geography or commercial quality because those fields are not supplied.

## Management summary

November recorded 2,768 GA4 sessions versus 945 in October (+1,823; +192.9%) and 6,861 page views versus 2,142 (+4,719; +220.3%). Normalising for the 30-day versus 31-day months strengthens the increase: sessions/day rose 30.48 to 92.27 (+202.7%) and views/day rose 69.10 to 228.70 (+231.0%).

The increase is not evenly distributed. Email appeared with 955 November sessions from a zero October baseline, Direct added 617 sessions, and Organic Social page views rose from 20 to 1,128. At page-path level, `/appointment/11` rose from 11 to 883 sessions and `/contactus` from 29 to 869. These are observations, not proof of cause. The concentration is consistent with a campaign, mailing, attribution change, automated traffic or another event, but the available reader cannot distinguish among them.

Organic search improved more moderately: Search Console clicks rose 146 to 207 (+41.8%), impressions 6,194 to 7,459 (+20.4%), and derived CTR 2.36% to 2.78% (+0.42 percentage points; +17.7% relative). Impression-weighted average position worsened from 7.89 to 9.13 (+1.25 positions; higher is worse). In the limited 100-query lists, explicit MORFRAC-brand variants produced 36 October clicks and 67 November clicks; those +31 clicks account for most of the +33 click change within the returned query rows. This supports a branded-growth interpretation only for the covered rows, not the full query universe.

## Comparison table

| Metric | October | November | Absolute change | % change | October/day | November/day | Daily-rate change |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GA4 sessions | 945 | 2,768 | +1,823 | +192.9% | 30.48 | 92.27 | +202.7% |
| GA4 page views | 2,142 | 6,861 | +4,719 | +220.3% | 69.10 | 228.70 | +231.0% |
| GA4 average daily users* | 27.19 | 82.30 | +55.11 | +202.6% | 27.19 | 82.30 | +202.6% |
| Search Console clicks | 146 | 207 | +61 | +41.8% | 4.71 | 6.90 | +46.5% |
| Search Console impressions | 6,194 | 7,459 | +1,265 | +20.4% | 199.81 | 248.63 | +24.4% |
| Derived Search Console CTR | 2.36% | 2.78% | +0.42 pp | +17.7% | — | — | — |
| Impression-weighted position** | 7.89 | 9.13 | +1.25 worse | +15.8% worse | — | — | — |

*Average daily users is the arithmetic mean of the daily `totalUsers` values: 843/31 and 2,469/30. It is not a deduplicated monthly unique-user count. Daily or dimension-level `totalUsers` values are never summed and presented as monthly uniques.

**Weighted position is calculated only from complete daily Search Console coverage: `sum(position × impressions) / sum(impressions)`. A higher number is worse.

## Acquisition channels

The channel reports returned 6 October rows and 8 November rows, below the 100-row limit. Channel session and page-view totals reconcile exactly to the daily GA4 totals for each month.

| Channel | Oct sessions | Nov sessions | Abs. | % | Oct views | Nov views | Abs. | % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Direct | 538 | 1,155 | +617 | +114.7% | 906 | 1,634 | +728 | +80.4% |
| Email | 0 | 955 | +955 | N/A | 0 | 2,409 | +2,409 | N/A |
| Organic Search | 276 | 339 | +63 | +22.8% | 1,083 | 1,398 | +315 | +29.1% |
| Unassigned | 95 | 188 | +93 | +97.9% | 104 | 176 | +72 | +69.2% |
| Organic Social | 19 | 88 | +69 | +363.2% | 20 | 1,128 | +1,108 | +5,540.0% |
| AI Assistant | 4 | 23 | +19 | +475.0% | 6 | 92 | +86 | +1,433.3% |
| Referral | 12 | 13 | +1 | +8.3% | 23 | 18 | -5 | -21.7% |
| Organic Video | 0 | 2 | +2 | N/A | 0 | 6 | +6 | N/A |

Percentage change is N/A where the October baseline is zero.

## Relevant GA4 page rows

GA4 page results are limited lists: 100 returned rows from `rowCount=431` in October and 100 from `rowCount=533` in November. The rows below are individually valid but are not additive full-site totals; page-path sessions can overlap, and page-level users are not monthly unique users.

| Page path | Oct sessions | Nov sessions | % | Oct views | Nov views | % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `/` | 173 | 1,121 | +548.0% | 222 | 1,279 | +476.1% |
| `/appointment/11` | 11 | 883 | +7,927.3% | 17 | 911 | +5,258.8% |
| `/contactus` | 29 | 869 | +2,896.6% | 30 | 924 | +2,980.0% |
| `/shop` | 78 | 178 | +128.2% | 93 | 265 | +184.9% |
| `/products` | 64 | 154 | +140.6% | 88 | 255 | +189.8% |
| `/morfblock` | 36 | 57 | +58.3% | 46 | 70 | +52.2% |

November's highest-session dates were 9 Nov (370), 10 Nov (322), 6 Nov (252) and 5 Nov (225). October's highest was 30 Oct (82). This timing reinforces the need to identify the event or traffic source behind the November spike.

## Organic search evidence

Daily Search Console rows cover all 31 October and 30 November dates and use `responseAggregationType=byProperty`. This supports the month totals, derived CTR and impression-weighted position above.

Selected page rows:

| Search page | Oct clicks | Nov clicks | Oct impr. | Nov impr. | Oct CTR | Nov CTR | Oct pos. | Nov pos. |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Homepage | 26 | 56 | 374 | 525 | 6.95% | 10.67% | 11.86 | 14.00 |
| `/dogbone` | 15 | 16 | 876 | 812 | 1.71% | 1.97% | 10.06 | 10.35 |
| `/morfwing` | 9 | 16 | 209 | 205 | 4.31% | 7.80% | 5.58 | 9.56 |
| Aluminium/titanium/stainless article | 7 | 11 | 1,682 | 1,630 | 0.42% | 0.67% | 4.79 | 7.14 |
| `/morfblock` | 10 | 11 | 234 | 314 | 4.27% | 3.50% | 4.63 | 5.84 |
| `/shackle` | 9 | 8 | 157 | 186 | 5.73% | 4.30% | 7.10 | 8.32 |
| `/powerfurl` | 9 | 6 | 271 | 282 | 3.32% | 2.13% | 8.45 | 7.48 |

Selected query rows:

| Query | Oct clicks | Nov clicks | Oct impr. | Nov impr. | Oct CTR | Nov CTR | Oct pos. | Nov pos. |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `morfrac` | 30 | 58 | 79 | 131 | 37.97% | 44.27% | 1.22 | 1.62 |
| `morfrac systems` | 4 | 5 | 43 | 73 | 9.30% | 6.85% | 1.00 | 1.53 |
| `morfac` | 2 | 4 | 31 | 29 | 6.45% | 13.79% | 3.13 | 2.38 |
| `dogbone` | 1 | 2 | 202 | 228 | 0.50% | 0.88% | 6.66 | 5.42 |
| `powerfurl` | 4 | 2 | 72 | 60 | 5.56% | 3.33% | 2.97 | 2.17 |
| `morf block` | 1 | 3 | 39 | 52 | 2.56% | 5.77% | 1.38 | 1.21 |

Each query and Search Console page response returned exactly 100 rows and is potentially truncated. The returned October queries contain 50 clicks/1,172 impressions (34.2%/18.9% of daily property totals); November contains 83 clicks/1,451 impressions (40.1%/19.5%). Therefore they support row-level opportunity signals, not complete full-site query totals or an exhaustive branded/non-branded classification.

## Findings and interpretation

1. **The GA4 increase is material but its quality is unverified.** Monthly and daily-normalised sessions/views rose sharply, yet the concentration in Email, Direct, Organic Social views, `/appointment/11` and `/contactus` is atypical. No causal claim is made. Conversions, leads and engagement are unavailable, so the traffic cannot be called commercially successful.
2. **Organic visibility and capture improved overall, but ranking breadth weakened.** Clicks, impressions and CTR increased, while weighted position worsened. Homepage click growth was strong. Several high-impression non-brand pages still show weak or declining CTR, leaving an evidence-backed capture opportunity.
3. **Covered query growth was mostly branded.** The limited query rows show explicit brand-variant clicks rising by 31, nearly all of the +33 returned-query click increase. This does not prove full-site organic growth was branded, because the query list covers only about 40% of clicks and 19% of impressions in November.

## Recommended actions

1. **Validate the November acquisition spike before treating it as sustainable growth.** Evidence: 955 new Email sessions, Direct +617 sessions, Organic Social views +1,108, `/appointment/11` +872 sessions, `/contactus` +840 sessions, and clustering on 5–10 November. Purpose: identify the campaign/event and verify channel tagging, automated/bot traffic risk and whether the visits produced any separately measured business outcome. Owner: Marketing with the human analytics/site owner. Confidence: **high** that validation is necessary; **low** on the cause.
2. **Prioritise a focused SEO capture review for high-impression pages.** Evidence: the materials article retained 1,630 November impressions at 0.67% CTR; `/morfblock` impressions rose 34.2% while CTR fell to 3.50%; `/shackle` impressions rose 18.5% while clicks fell; `/powerfurl` impressions rose 4.1% while clicks fell 33.3%. Purpose: have SEO Execution assess titles/snippets, intent alignment and internal-link opportunities, with implementation kept separate. Owner: Marketing priority; SEO Execution for any later approved implementation plan. Confidence: **medium**, because each cited row is valid but the page list is capped at 100.
3. **Build non-branded technical discovery rather than assuming the organic uplift is broad.** Evidence: explicit brand variants account for 67 of 83 clicks in the returned November query list and 31 of its +33 click increase, while `dogbone` has 228 impressions at 0.88% CTR. Purpose: obtain fuller query evidence in a separately authorised future scope and then prioritise technically relevant non-brand topics/landing pages; do not infer a complete classification from this limited list. Owner: Marketing, with SEO Intelligence for detailed interpretation if later commissioned. Confidence: **medium-low** because query coverage is partial.

## Source and extraction register

| Source | Property/site | Report | Dates | Extracted UTC | Returned coverage |
| --- | --- | --- | --- | --- | --- |
| GA4 | 435000386 | daily | 2026-10-01–2026-10-31 | 2026-12-06T19:20:02.380Z | rowCount 31; 31 rows |
| GA4 | 435000386 | channels | 2026-10-01–2026-10-31 | 2026-12-06T19:20:03.766Z | rowCount 6; 6 rows |
| GA4 | 435000386 | pages | 2026-10-01–2026-10-31 | 2026-12-06T19:20:05.312Z | rowCount 431; first 100 rows |
| Search Console | https://www.morfrac.com/ | daily | 2026-10-01–2026-10-31 | 2026-12-06T19:20:06.523Z | 31 rows; byProperty |
| Search Console | https://www.morfrac.com/ | queries | 2026-10-01–2026-10-31 | 2026-12-06T19:20:07.621Z | 100-row limited list; byProperty |
| Search Console | https://www.morfrac.com/ | pages | 2026-10-01–2026-10-31 | 2026-12-06T19:20:08.679Z | 100-row limited list; byPage |
| GA4 | 435000386 | daily | 2026-11-01–2026-11-30 | 2026-12-06T19:20:09.988Z | rowCount 30; 30 rows |
| GA4 | 435000386 | channels | 2026-11-01–2026-11-30 | 2026-12-06T19:20:12.025Z | rowCount 8; 8 rows |
| GA4 | 435000386 | pages | 2026-11-01–2026-11-30 | 2026-12-06T19:20:13.736Z | rowCount 533; first 100 rows |
| Search Console | https://www.morfrac.com/ | daily | 2026-11-01–2026-11-30 | 2026-12-06T19:20:14.879Z | 30 rows; byProperty |
| Search Console | https://www.morfrac.com/ | queries | 2026-11-01–2026-11-30 | 2026-12-06T19:20:16.007Z | 100-row limited list; byProperty |
| Search Console | https://www.morfrac.com/ | pages | 2026-11-01–2026-11-30 | 2026-12-06T19:20:16.923Z | 100-row limited list; byPage |

GA4 metadata for every response: `currencyCode=EUR`, `timeZone=Atlantic/Canary`. All readers reported a 100-row limit and `mayBeTruncated=true`; completeness was assessed using GA4 `rowCount`, returned row counts, date boundaries and Search Console aggregation metadata.

## Calculation basis

- Absolute change = November − October.
- Percentage change = `(November − October) / October × 100`; N/A when October is zero.
- Daily average = monthly count divided by 31 days for October and 30 days for November.
- GA4 monthly sessions/page views = sums of complete daily rows.
- Search Console monthly clicks/impressions = sums of complete daily rows.
- Search Console CTR = total clicks / total impressions, not an average of row CTRs.
- Search Console position = impression-weighted average from complete daily rows only.
- GA4 page/channel `totalUsers` are per-row values; they are not summed into monthly uniques.

## Limitations

- GA4 page results are incomplete: 100 of 431 October rows and 100 of 533 November rows.
- Search Console query and page reports are 100-row limited lists without a returned total row count; they are not exhaustive.
- The current GA4 reader does not supply deduplicated monthly users, engagement, conversions/leads, revenue, devices or geography.
- The evidence cannot establish traffic quality, campaign attribution, bot status, commercial value or causality.
- Search Console and GA4 use different measurement systems and are not combined into one traffic total.
- Position is an average visibility measure; worsening does not negate click growth and cannot by itself diagnose a cause.

## Storage verification

Planned immutable vault-relative path: `06_MARKETING/Management/Reviews/MORAAAAA-300_v01_WebsitePerformance_November_vs_October_2026.md`.

The exact post-write verification receipt is generated only after this frozen content is saved and therefore cannot be self-referentially embedded without overwriting the immutable v01 file. The verified path and receipt are retained in the Paperclip result and origin callback.

## Related Links

- Workplan origin: [MORAAAAA-299](/MORAAAAA/issues/MORAAAAA-299)
- Assigned analysis: [MORAAAAA-300](/MORAAAAA/issues/MORAAAAA-300)
- Canonical reporting standard: [[00_SYSTEM/OBSIDIAN_REPORT_STANDARD]]
