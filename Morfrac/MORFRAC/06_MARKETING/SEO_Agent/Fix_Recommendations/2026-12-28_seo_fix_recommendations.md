---
type: seo_fix_recommendations
source_agent: SEO_Agent
created: 2026-12-28
related_findings: []
related_concepts: []
related_projects:
  - Search Console
related_reports: []
---

# SEO Fix Recommendations

## Generated

2026-12-28

## Purpose

This report converts SEO leverage intelligence into practical fix recommendations.

It uses:

- Search Console query-page opportunity data
- crawl metadata
- template cluster analysis
- deterministic commercial intent classification

---

# Highest Priority Fixes

| query        | page                                                                         |   clicks |   impressions |   ctr_percent |   expected_ctr |   ctr_gap |   position | intent     | page_type   |   issue_count |   title_length |   meta_description_length |   issues |   opportunity_score | opportunity_level   | fix_types                                            | priority_reason                                      | recommended_action                                                           | suggested_title_direction                   | suggested_meta_direction                                                                                                                     |
|:-------------|:-----------------------------------------------------------------------------|---------:|--------------:|--------------:|---------------:|----------:|-----------:|:-----------|:------------|--------------:|---------------:|--------------------------:|---------:|--------------------:|:--------------------|:-----------------------------------------------------|:-----------------------------------------------------|:-----------------------------------------------------------------------------|:--------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------|
| torlon balls | https://www.morfrac.com/shop/torbol-3-8-torlon-balls-9-525-3-8-10-pack-12816 |        1 |            15 |          6.67 |              2 |     -4.67 |       9.27 | commercial | product     |             0 |              0 |                         0 |      nan |                  90 | HIGH                | internal_linking_review; meta_rewrite; title_rewrite | already ranking on page 1; commercial/product intent | Add internal links from related landing/category pages to this product page. | Torlon Balls for Sailing Hardware | MORFRAC | Discover MORFRAC torlon balls solutions for high-performance sailing hardware, engineered for strength, reliability, and simple integration. |

---

# Template-Level Risk Summary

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

---

# Recommended Execution Order

## 1. Fix template-level H1 duplication

Multiple H1 issues appear repeatedly across product, category, landing, and blog templates.

This should be corrected at template level before individual page edits.

## 2. Rewrite high-leverage SERP titles

Prioritize pages with:

- high impressions
- page 1 rankings
- CTR below expected
- commercial/product intent

## 3. Improve meta descriptions

Focus first on pages with:

- missing meta descriptions
- short meta descriptions
- commercial query visibility
- product/category intent

## 4. Add image alt text at template level

Missing alt text appears structurally across product and category templates.

Fixing this at template level is more efficient than page-by-page edits.

## 5. Strengthen internal linking

Use high-authority landing pages to support:

- mloop products
- dogbone products
- shackle products
- padeye pages
- morfblock product families

---

# Notes

This report is deterministic.

It does not publish or edit website content.

It generates fix recommendations for review before implementation.

## Related Links

### Projects
- [[Search Console]]
