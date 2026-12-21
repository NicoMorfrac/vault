---
type: seo_template_cluster_analysis
source_agent: SEO_Agent
created: 2026-12-21
related_findings: []
related_concepts: []
related_projects: []
related_reports: []
---

# SEO Template Cluster Analysis

## Generated

2026-12-21

## Input

C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Crawls\2026-12-21_site_crawl.csv

## Purpose

This report identifies structural SEO issues by template/page family.

It is designed to detect repeated template-level weaknesses rather than individual page defects.

---

# Template Cluster Summary

| template_cluster   |   pages |   avg_issue_count |   total_issues |   avg_commercial_seo_score |   avg_title_length |   avg_meta_length |   avg_word_count |   missing_title_count |   short_title_count |   long_title_count |   missing_meta_count |   short_meta_count |   long_meta_count |   missing_h1_count |   multiple_h1_count |   thin_content_count |   missing_alt_count |   weak_internal_linking_count |   structural_risk_score |
|:-------------------|--------:|------------------:|---------------:|---------------------------:|-------------------:|------------------:|-----------------:|----------------------:|--------------------:|-------------------:|---------------------:|-------------------:|------------------:|-------------------:|--------------------:|---------------------:|--------------------:|------------------------------:|------------------------:|
| shop_category      |      81 |           3.09877 |            251 |                          0 |            23.1852 |           26.8765 |          563.938 |                     0 |                  63 |                  0 |                   58 |                  0 |                 0 |                  0 |                  65 |                    0 |                  65 |                             0 |                     746 |
| other              |      54 |           3.05556 |            165 |                          0 |            26      |          114.685  |          470.556 |                     0 |                  39 |                  2 |                    8 |                  0 |                 2 |                 12 |                  29 |                   20 |                  45 |                             6 |                     370 |
| blog               |      59 |           2.33898 |            138 |                          0 |            36.1695 |           97.8644 |          675.729 |                     0 |                  27 |                  2 |                   17 |                  6 |                 9 |                 14 |                   4 |                    0 |                  59 |                             0 |                     310 |
| product_morfblock  |      76 |           1.78947 |            136 |                          0 |            63.8684 |          129.711  |          407.5   |                     0 |                   2 |                 42 |                    0 |                  1 |                 0 |                  0 |                   4 |                   11 |                  74 |                             0 |                     222 |
| product_powerfurl  |      64 |           1.4375  |             92 |                          0 |            57.8906 |          137.75   |          314.469 |                     0 |                   0 |                  4 |                    0 |                  0 |                 0 |                  0 |                   0 |                   24 |                  64 |                             0 |                     156 |
| product_other      |      50 |           1.82    |             91 |                          0 |            46.72   |          125.88   |          353.28  |                     0 |                   1 |                  0 |                    2 |                  6 |                 4 |                  0 |                   2 |                   34 |                  42 |                             0 |                     145 |
| product_dogbone    |      49 |           1.42857 |             70 |                          0 |            55.7347 |          153.041  |          286.388 |                     0 |                   0 |                  0 |                    0 |                  0 |                 3 |                  0 |                   0 |                   18 |                  49 |                             0 |                     119 |
| product_morfring   |      26 |           1.15385 |             30 |                          0 |            53.4615 |          146.308  |          392.846 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    4 |                  26 |                             0 |                      56 |
| product_shackle    |      22 |           1.36364 |             30 |                          0 |            48.4545 |          155.545  |          468.273 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    8 |                  22 |                             0 |                      52 |
| product_mloop      |       8 |           2.5     |             20 |                          0 |            36.5    |          139      |          275.25  |                     0 |                   4 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    8 |                   8 |                             0 |                      36 |
| landing_dogbone    |       2 |           3       |              6 |                          0 |            19      |          134      |          716     |                     0 |                   2 |                  0 |                    0 |                  0 |                 0 |                  0 |                   2 |                    0 |                   2 |                             0 |                      16 |
| landing_padeye     |       2 |           3       |              6 |                          0 |            18      |          133      |         1341     |                     0 |                   2 |                  0 |                    0 |                  0 |                 0 |                  0 |                   2 |                    0 |                   2 |                             0 |                      16 |
| landing_morfblock  |       2 |           2.5     |              5 |                          0 |            31      |          148      |         1305     |                     0 |                   1 |                  0 |                    0 |                  0 |                 0 |                  0 |                   2 |                    0 |                   2 |                             0 |                      13 |
| landing_powerfurl  |       2 |           2.5     |              5 |                          0 |            37.5    |          156      |         1530     |                     0 |                   1 |                  0 |                    0 |                  0 |                 0 |                  0 |                   2 |                    0 |                   2 |                             0 |                      13 |
| shop_home          |       2 |           2       |              4 |                          0 |            55      |          152      |          701.5   |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   2 |                    0 |                   2 |                             0 |                      10 |
| home               |       1 |           2       |              2 |                          0 |            43      |          150      |          967     |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   1 |                    0 |                   1 |                             0 |                       5 |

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
