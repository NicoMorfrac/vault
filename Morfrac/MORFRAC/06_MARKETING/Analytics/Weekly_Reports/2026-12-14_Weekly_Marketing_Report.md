---
type: weekly_report
source_agent: Marketing
created: 2026-12-14
related_findings: []
related_concepts: []
related_projects:
  - GA4
related_reports:
  - 2026-12-14_GA4_Raw_Data
---

# Weekly Marketing Report

## Objective

Review MORFRAC website traffic performance using GA4 data and identify actionable changes.

## Executive Summary

- Current 7-day sessions: 441
- Previous 7-day sessions: 577
- 7-day sessions change: -23.6%
- Current 28-day sessions: 1931
- Previous 28-day sessions: 2178
- 28-day sessions change: -11.3%

## Key Metrics

| Metric | Current 7d | Previous 7d | Change | Current 28d | Previous 28d | Change |
|---|---:|---:|---:|---:|---:|---:|
| Sessions | 441 | 577 | -23.6% | 1931 | 2178 | -11.3% |
| Users | 416 | 529 | -21.4% | 1774 | 1924 | -7.8% |

## Critical Issues

- CRITICAL: Sessions dropped -23.6% over 7 days.

## Traffic Analysis

### Source / Medium

| sessionSourceMedium | sessions | totalUsers | engagedSessions |
| --- | --- | --- | --- |
| (direct) / (none) | 330 | 322 | 45 |
| google / organic | 52 | 38 | 33 |
| (not set) | 44 | 40 | 11 |
| chatgpt.com / ai-assistant | 16 | 4 | 8 |
|  | 3 | 3 | 0 |
| pinterest.com / referral | 2 | 2 | 1 |
| m.facebook.com / referral | 1 | 1 | 1 |

### Top Landing Pages

| landingPage | sessions | totalUsers | engagedSessions |
| --- | --- | --- | --- |
| / | 42 | 32 | 16 |
| (not set) | 18 | 17 | 0 |
| /blog/manufacturing-9/aluminium-titanium-stainless-steel-39 | 18 | 18 | 8 |
| /shop | 13 | 13 | 6 |
|  | 11 | 11 | 1 |
| /morfwing | 11 | 10 | 5 |
| /powerfurl | 10 | 9 | 5 |
| /blog | 8 | 8 | 0 |
| /morfblock | 8 | 8 | 2 |
| /shopshop/page/14 | 8 | 8 | 0 |

### Device Analysis

| deviceCategory | sessions | totalUsers |
| --- | --- | --- |
| desktop | 363 | 333 |
| mobile | 76 | 64 |
| tablet | 3 | 3 |

### Geography

| country | sessions | totalUsers |
| --- | --- | --- |
| Singapore | 108 | 108 |
| United States | 96 | 95 |
| China | 62 | 60 |
| Spain | 45 | 22 |
| Germany | 24 | 22 |
| United Kingdom | 19 | 17 |
| Brazil | 10 | 10 |
| Croatia | 10 | 4 |
| France | 8 | 8 |
| Poland | 8 | 8 |

## Opportunities

Review manually:

- Pages with good sessions but low engaged sessions
- Sources bringing traffic with weak engagement
- Countries that may not match MORFRAC commercial targets
- Mobile vs desktop performance

## Recommendations

### Recommendation 1

- Action: Review top landing pages with low engagement.
- Reason: High traffic without engagement usually indicates weak intent match, weak CTA, or poor page structure.
- Expected impact: Better lead quality and improved conversion.
- Priority: Medium
- Data source: GA4

### Recommendation 2

- Action: Compare traffic sources by engagement before increasing effort in any channel.
- Reason: Session volume alone does not prove quality.
- Expected impact: Avoid wasting time on low-quality traffic.
- Priority: Medium
- Data source: GA4

## Sources

- Google Analytics 4
- Property ID: 435000386

## Traceability

- Date data pulled: 2026-12-14
- Raw GA4 file written: C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\Analytics\Raw_Data\GA4\2026-12-14_GA4_Raw_Data.md
- Weekly report written: C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\Analytics\Weekly_Reports\2026-12-14_Weekly_Marketing_Report.md
- Script used: weekly_ga4_report.py

## Related Links

### Projects
- [[GA4]]

### Reports
- [[2026-12-14_GA4_Raw_Data]]
