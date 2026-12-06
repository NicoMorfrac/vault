---
type: marketing_management_review
source_agent: Marketing
created: 2026-12-06
audience: internal
status: validated_for_stated_scope
as_of: 2026-11-30
issue_identifier: MORAAAAA-302
issue_id: d35bc42b-2ae4-426d-98b2-86eda41ed335
report_revision: v01
related_findings: [November_traffic_surge, Organic_search_growth, Attribution_and_quality_gap]
related_concepts: [GA4, Search_Console, acquisition_channels, landing_pages, SEO]
related_projects: [MORFRACWebsiteNovOct2026Recheck]
related_reports: []
---

# MORFRAC website performance: November 2026 versus October 2026

## Objective and scope

Compare only 2026-11-01–2026-11-30 with 2026-10-01–2026-10-31 using the 12 authorised current-reader responses: GA4 daily, channels and pages, and Search Console daily, queries and pages for each month. GA4 property: `435000386`. Search Console property: `https://www.morfrac.com/`.

This review separates observed data from interpretation. The readers do not provide conversions, leads, revenue, engagement rate, device or geography. No causal or commercial outcome is claimed.

## Management summary

November produced a large measured GA4 traffic increase: 2,768 sessions versus 945 in October (+1,823; +192.9%) and 6,861 page views versus 2,142 (+4,719; +220.3%). Normalising for the 30-day versus 31-day months strengthens the result: sessions/day rose from 30.48 to 92.27 (+202.7%) and views/day from 69.10 to 228.70 (+231.0%).

The increase was not evenly distributed. November introduced 955 Email sessions, while Direct rose by 617 sessions and Organic Social by 69. The leading November GA4 page rows were the homepage (1,121 sessions), `/appointment/11` (883), and `/contactus` (869). These patterns establish a concentrated acquisition and landing-page shift, but the available reader cannot determine whether it represents qualified prospects, a campaign, internal/bot traffic, or attribution/tagging effects.

Organic search also improved in quantity. Search Console property-level daily rows show 207 clicks versus 146 (+41.8%), 7,459 impressions versus 6,194 (+20.4%), and derived CTR of 2.775% versus 2.357% (+0.418 percentage points; +17.7% relative). Impression-weighted average position worsened numerically from 7.89 to 9.13 (+1.25 positions; higher is worse). Query evidence indicates a meaningful branded contribution: the exact query `morfrac` rose from 30 to 58 clicks. Non-branded opportunities remain visible, especially high-impression pages with weak CTR, but query and page lists are limited to 100 rows.

## Comparable monthly counts and daily averages

| Metric | October | November | Absolute change | % change | October/day | November/day | Daily-average % change |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GA4 sessions | 945 | 2,768 | +1,823 | +192.9% | 30.48 | 92.27 | +202.7% |
| GA4 page views | 2,142 | 6,861 | +4,719 | +220.3% | 69.10 | 228.70 | +231.0% |
| GA4 daily-user values (sum; not monthly uniques) | 843 | 2,469 | +1,626 | +192.9% | 27.19 | 82.30 | +202.6% |
| Search Console clicks | 146 | 207 | +61 | +41.8% | 4.71 | 6.90 | +46.5% |
| Search Console impressions | 6,194 | 7,459 | +1,265 | +20.4% | 199.81 | 248.63 | +24.4% |
| Search Console CTR, derived clicks/impressions | 2.357% | 2.775% | +0.418 pp | +17.7% relative | — | — | — |
| Search Console impression-weighted position | 7.89 | 9.13 | +1.25 (worse) | +15.8% numerically | — | — | — |

The GA4 `totalUsers` entry above is only the sum and daily average of the daily report's per-day user values. It is not a deduplicated monthly unique-user count. Channel/page user values are likewise per returned dimension row and are not summed or presented as monthly unique users.

## Acquisition channels

| GA4 channel | Oct sessions | Nov sessions | Change | % change | Oct sessions/day | Nov sessions/day | Oct views | Nov views |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Direct | 538 | 1,155 | +617 | +114.7% | 17.35 | 38.50 | 906 | 1,634 |
| Email | 0 | 955 | +955 | N/A | 0.00 | 31.83 | 0 | 2,409 |
| Organic Search | 276 | 339 | +63 | +22.8% | 8.90 | 11.30 | 1,083 | 1,398 |
| Unassigned | 95 | 188 | +93 | +97.9% | 3.06 | 6.27 | 104 | 176 |
| Organic Social | 19 | 88 | +69 | +363.2% | 0.61 | 2.93 | 20 | 1,128 |
| AI Assistant | 4 | 23 | +19 | +475.0% | 0.13 | 0.77 | 6 | 92 |
| Referral | 12 | 13 | +1 | +8.3% | 0.39 | 0.43 | 23 | 18 |
| Organic Video | 0 | 2 | +2 | N/A | 0.00 | 0.07 | 0 | 6 |

N/A is used where the October baseline is zero. GA4 daily is the headline source: channel sessions total 944 in October and 2,763 in November, respectively 1 and 5 below daily-report totals; the cause is unresolved. Channel views reconcile exactly to daily views in both months.

## Leading GA4 page rows

The GA4 page lists returned 100 rows but reported 431 total rows in October and 533 in November. They are truncated and page-row metrics are not additive property totals.

| October page | Sessions | Views | November page | Sessions | Views |
| --- | ---: | ---: | --- | ---: | ---: |
| `/` | 173 | 222 | `/` | 1,121 | 1,279 |
| `/shop` | 78 | 93 | `/appointment/11` | 883 | 911 |
| `/products` | 64 | 88 | `/contactus` | 869 | 924 |
| `/morfblock` | 36 | 46 | `/shop` | 178 | 265 |
| `/blog/stories-4/aluminium-titanium-stainless-steel-39` | 35 | 38 | `/products` | 154 | 255 |

November GA4 daily peaks were 9 November (370 sessions), 10 November (322), 6 November (252), and 5 November (225), compared with October's highest returned day, 30 October (82). This timing supports investigation of the acquisition event but does not prove its cause.

## Organic search evidence

### Property-level comparison

The complete daily date coverage (31 October rows and 30 November rows) supports the property-level click, impression, derived CTR and impression-weighted-position comparison in the main table. Search and GA4 metrics remain separate.

### Relevant query rows from the 100-row limited lists

| Query | Oct clicks / impressions / CTR / position | Nov clicks / impressions / CTR / position | Interpretation |
| --- | --- | --- | --- |
| `morfrac` | 30 / 79 / 37.97% / 1.22 | 58 / 131 / 44.27% / 1.62 | Strong branded growth; position slightly worse |
| `morfrac systems` | 4 / 43 / 9.30% / 1.00 | 5 / 73 / 6.85% / 1.53 | Branded impressions grew; CTR weakened |
| `morfac` | 2 / 31 / 6.45% / 3.13 | 4 / 29 / 13.79% / 2.38 | Misspelling/brand variant improved |
| `dogbone` | 1 / 202 / 0.50% / 6.66 | 2 / 228 / 0.88% / 5.42 | Non-branded/product discovery remains weakly captured |
| `powerfurl` | 4 / 72 / 5.56% / 2.97 | 2 / 60 / 3.33% / 2.17 | Better position but fewer clicks and impressions |

The query lists cover only 100 rows. Their aggregates do not equal property totals: October 50 clicks/1,172 impressions and November 83/1,451 versus daily property totals of 146/6,194 and 207/7,459. Therefore no full branded/non-branded share is claimed.

### Leading Search Console page rows and opportunities

| Page | Oct clicks / impressions / CTR / position | Nov clicks / impressions / CTR / position |
| --- | --- | --- |
| Homepage | 26 / 374 / 6.95% / 11.86 | 56 / 525 / 10.67% / 14.00 |
| `/es` | 17 / 116 / 14.66% / 6.34 | 18 / 145 / 12.41% / 6.26 |
| `/dogbone` | 15 / 876 / 1.71% / 10.06 | 16 / 812 / 1.97% / 10.35 |
| `/morfwing` | 9 / 209 / 4.31% / 5.58 | 16 / 205 / 7.80% / 9.56 |
| Aluminium/titanium/stainless article | 7 / 1,682 / 0.42% / 4.79 | 11 / 1,630 / 0.67% / 7.14 |

Both page reports contain 100 rows and are limited. October page-row aggregates (149 clicks; 6,554 impressions) differ from daily property totals (146; 6,194) by +3 clicks and +360 impressions. November page-row aggregates (207; 8,335) differ by 0 clicks and +876 impressions. The cause is unresolved; headline organic totals use the daily property report. Page rows are used only for page-level observations.

## Findings: observation, interpretation and uncertainty

1. **Observed traffic expansion:** GA4 sessions and views more than tripled on a daily-average basis. The strongest measured channel additions were Email and Direct, with pronounced traffic to the homepage, appointment and contact routes.
   - **Interpretation:** a discrete acquisition or attribution event likely shaped November more than broad-based steady growth.
   - **Uncertainty:** campaign identity, lead quality, conversion, bot/internal traffic and tagging integrity are unavailable, so the cause and business value remain unverified.

2. **Observed organic growth with ranking pressure:** Search Console clicks and impressions increased, and derived CTR improved, while weighted average position worsened.
   - **Interpretation:** demand/capture grew despite weaker average placement; branded demand contributed materially, particularly `morfrac`.
   - **Uncertainty:** the 100-query limit prevents a complete branded/non-branded split, and one month-to-month movement is insufficient to establish a durable trend.

3. **Observed page-level capture gaps:** the aluminium/materials article and dogbone page retained high impressions with low CTR, while homepage clicks grew strongly.
   - **Interpretation:** there is an SEO capture opportunity on technically relevant pages and a need to connect branded discovery to product/contact journeys.
   - **Uncertainty:** page/query lists are limited, and the reader supplies no conversion or engagement outcome.

## Exactly three recommended actions

1. **Audit the November acquisition spike and landing-route quality.** Marketing should reconcile available campaign/UTM, referrer, consent/tagging and lead records for Email, Direct and Organic Social, focusing on 5–12 November and `/appointment/11`, `/contactus` and the homepage. **Evidence:** 955 new Email sessions, Direct +617 sessions, Organic Social views 20→1,128, and four large daily spikes. **Purpose:** determine whether the surge is qualified campaign response, attribution leakage, internal/bot traffic or measurement change before scaling it. **Confidence:** high that validation is necessary; low on the underlying cause.

2. **Commission an SEO capture brief for high-impression, low-CTR technical pages.** Route detailed interpretation to SEO Intelligence and implementation planning to SEO Execution for the aluminium/materials article, dogbone, morfwing and relevant non-branded query clusters. **Evidence:** November aluminium article 1,630 impressions at 0.67% CTR; dogbone 812 at 1.97%; weighted position worsened overall. **Purpose:** improve qualified non-branded capture through evidence-based title/snippet, intent and internal-link recommendations without changing the live site in this task. **Confidence:** high on opportunity existence; medium on expected business effect because conversions are unavailable.

3. **Strengthen the branded-discovery path to product and contact decisions.** Review homepage and Spanish-homepage search snippets and the on-site route from branded entry to products/contact, with technical claims referred to CTO/Engineering before any public use. **Evidence:** exact `morfrac` clicks 30→58 and homepage Search Console clicks 26→56, while homepage weighted position worsened and GA4 homepage sessions rose 173→1,121. **Purpose:** turn increased brand demand into clearer qualified navigation and measurable next-step behaviour. **Confidence:** medium; branded growth is evidenced, but journey quality and conversion are not measured.

## Source, extraction and calculation details

| Source/report | Dates | Extracted at (UTC) | Returned coverage | Completeness use |
| --- | --- | --- | --- | --- |
| GA4 daily | 2026-10-01–2026-10-31 | 2026-12-06T20:02:20.455Z | 31 rows; rowCount 31 | All dates present; headline GA4 totals |
| GA4 channels | 2026-10-01–2026-10-31 | 2026-12-06T20:02:21.976Z | 6 rows; rowCount 6 | Channel comparison; session mismatch noted |
| GA4 pages | 2026-10-01–2026-10-31 | 2026-12-06T20:02:23.104Z | 100 rows; rowCount 431 | Truncated; ranking only |
| Search Console daily | 2026-10-01–2026-10-31 | 2026-12-06T20:02:24.285Z | 31 rows; byProperty | All dates present; headline search totals |
| Search Console queries | 2026-10-01–2026-10-31 | 2026-12-06T20:02:25.492Z | 100 rows; byProperty | Limited query evidence |
| Search Console pages | 2026-10-01–2026-10-31 | 2026-12-06T20:02:27.788Z | 100 rows; byPage | Limited page evidence; mismatch noted |
| GA4 daily | 2026-11-01–2026-11-30 | 2026-12-06T20:02:28.855Z | 30 rows; rowCount 30 | All dates present; headline GA4 totals |
| GA4 channels | 2026-11-01–2026-11-30 | 2026-12-06T20:02:30.397Z | 8 rows; rowCount 8 | Channel comparison; session mismatch noted |
| GA4 pages | 2026-11-01–2026-11-30 | 2026-12-06T20:02:31.618Z | 100 rows; rowCount 533 | Truncated; ranking only |
| Search Console daily | 2026-11-01–2026-11-30 | 2026-12-06T20:02:32.618Z | 30 rows; byProperty | All dates present; headline search totals |
| Search Console queries | 2026-11-01–2026-11-30 | 2026-12-06T20:02:33.646Z | 100 rows; byProperty | Limited query evidence |
| Search Console pages | 2026-11-01–2026-11-30 | 2026-12-06T20:02:34.794Z | 100 rows; byPage | Limited page evidence; mismatch noted |

All responses specify a 100-row limit and `mayBeTruncated: true`. GA4 metadata: currency EUR and timezone Atlantic/Canary. Monthly counts are sums of the daily rows. Daily averages divide October by 31 and November by 30. Percentage change is `(November - October) / October × 100`; N/A is used for zero October baselines. Search Console CTR is derived as total clicks / total impressions. Position is impression-weighted from the complete daily rows only.

## Limitations

- No conversions, leads, revenue, engagement rate, device or geography evidence is available.
- GA4 `totalUsers` is not used as a deduplicated monthly unique-user total.
- GA4 page rows and Search Console page/query rows are limited to 100 and are not full-site totals.
- GA4 daily/channel session totals do not reconcile exactly; daily is used for headline totals.
- Search Console page aggregates do not reconcile to daily property totals; daily is used for headline totals.
- Organic and GA4 metrics describe different systems and are not combined.
- Causality, campaign identity, traffic quality and commercial value remain unverified.

## Related Links

- [Assigned review issue MORAAAAA-302](/MORAAAAA/issues/MORAAAAA-302)
- [Originating workplan issue MORAAAAA-301](/MORAAAAA/issues/MORAAAAA-301)
- Search Console property: https://www.morfrac.com/
