---
type: seo_template_cluster_analysis
source_agent: SEO_Agent
created: 2026-12-07
related_findings: []
related_concepts: []
related_projects: []
related_reports: []
---

# SEO Template Cluster Analysis

## Generated

2026-12-07

## Input

C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Crawls\2026-12-07_site_crawl.csv

## Purpose

This report identifies structural SEO issues by template/page family.

It is designed to detect repeated template-level weaknesses rather than individual page defects.

---

# Template Cluster Summary

| template_cluster   |   pages |   avg_issue_count |   total_issues |   avg_commercial_seo_score |   avg_title_length |   avg_meta_length |   avg_word_count |   missing_title_count |   short_title_count |   long_title_count |   missing_meta_count |   short_meta_count |   long_meta_count |   missing_h1_count |   multiple_h1_count |   thin_content_count |   missing_alt_count |   weak_internal_linking_count |   structural_risk_score |
|:-------------------|--------:|------------------:|---------------:|---------------------------:|-------------------:|------------------:|-----------------:|----------------------:|--------------------:|-------------------:|---------------------:|-------------------:|------------------:|-------------------:|--------------------:|---------------------:|--------------------:|------------------------------:|------------------------:|
| shop_category      |      80 |                 0 |              0 |                          0 |            23.0875 |           27.2125 |          563.712 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| product_morfblock  |      76 |                 0 |              0 |                          0 |            63.8684 |          129.711  |          407.5   |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| product_powerfurl  |      62 |                 0 |              0 |                          0 |            57.9355 |          137.645  |          311.516 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| blog               |      59 |                 0 |              0 |                          0 |            36.1695 |           97.8644 |          675.729 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| other              |      54 |                 0 |              0 |                          0 |            26      |          114.685  |          470.556 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| product_dogbone    |      52 |                 0 |              0 |                          0 |            55.8077 |          153.788  |          285.442 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| product_other      |      50 |                 0 |              0 |                          0 |            46.72   |          125.88   |          351.26  |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| product_morfring   |      26 |                 0 |              0 |                          0 |            53.4615 |          146.308  |          392.846 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| product_shackle    |      22 |                 0 |              0 |                          0 |            48.4545 |          155.545  |          466     |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| product_mloop      |       8 |                 0 |              0 |                          0 |            36.5    |          139      |          275.25  |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| landing_dogbone    |       2 |                 0 |              0 |                          0 |            19      |          134      |          716     |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| landing_morfblock  |       2 |                 0 |              0 |                          0 |            31      |          148      |         1305     |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| landing_padeye     |       2 |                 0 |              0 |                          0 |            18      |          133      |         1341     |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| landing_powerfurl  |       2 |                 0 |              0 |                          0 |            37.5    |          156      |         1530     |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| shop_home          |       2 |                 0 |              0 |                          0 |            55      |          152      |          701.5   |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| home               |       1 |                 0 |              0 |                          0 |            43      |          150      |          967     |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |

---

# Interpretation Notes

Higher structural risk scores indicate repeated SEO defects across a page family.

Primary template-level signals include:

- repeated short or missing titles
- repeated missing or weak meta descriptions
- repeated multiple H1 issues
- repeated missing image alt text
- repeated thin content
- weak internal linking

This report should be used to prioritize structural fixes before page-by-page edits.

## Related Links

No structured related links identified.
