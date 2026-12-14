---
type: seo_fix_recommendations
source_agent: SEO_Agent
created: 2026-12-14
related_findings: []
related_concepts: []
related_projects:
  - Search Console
related_reports: []
---

# SEO Fix Recommendations

## Generated

2026-12-14

## Purpose

This report converts SEO leverage intelligence into practical fix recommendations.

It uses:

- Search Console query-page opportunity data
- crawl metadata
- template cluster analysis
- deterministic commercial intent classification

---

# Highest Priority Fixes

| query   | page                               |   clicks |   impressions |   ctr_percent |   expected_ctr |   ctr_gap |   position | intent     | page_type   |   issue_count |   title_length |   meta_description_length |   issues |   opportunity_score | opportunity_level   | fix_types                                                    | priority_reason                                                                                    | recommended_action                                                                   | suggested_title_direction                      | suggested_meta_direction                                                                                                                |
|:--------|:-----------------------------------|---------:|--------------:|--------------:|---------------:|----------:|-----------:|:-----------|:------------|--------------:|---------------:|--------------------------:|---------:|--------------------:|:--------------------|:-------------------------------------------------------------|:---------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------|:-----------------------------------------------|:----------------------------------------------------------------------------------------------------------------------------------------|
| dogbone | https://www.morfrac.com/es/dogbone |        1 |           134 |          0.75 |              4 |      3.25 |       5.31 | commercial | landing     |             0 |             19 |                       134 |      nan |                 135 | VERY HIGH           | internal_linking_review; serp_ctr_improvement; title_rewrite | high existing visibility; CTR below expected; already ranking on page 1; commercial/product intent | Strengthen landing page copy around the query cluster and link to relevant products. | Dogbone for High-Performance Sailing | MORFRAC | Discover MORFRAC dogbone solutions for high-performance sailing hardware, engineered for strength, reliability, and simple integration. |

---

# Template-Level Risk Summary

| template_cluster   |   pages |   avg_issue_count |   total_issues |   avg_commercial_seo_score |   avg_title_length |   avg_meta_length |   avg_word_count |   missing_title_count |   short_title_count |   long_title_count |   missing_meta_count |   short_meta_count |   long_meta_count |   missing_h1_count |   multiple_h1_count |   thin_content_count |   missing_alt_count |   weak_internal_linking_count |   structural_risk_score |
|:-------------------|--------:|------------------:|---------------:|---------------------------:|-------------------:|------------------:|-----------------:|----------------------:|--------------------:|-------------------:|---------------------:|-------------------:|------------------:|-------------------:|--------------------:|---------------------:|--------------------:|------------------------------:|------------------------:|
| shop_category      |      81 |                 0 |              0 |                          0 |            23.1852 |           26.8765 |          563.938 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| product_morfblock  |      76 |                 0 |              0 |                          0 |            63.8684 |          129.711  |          407.5   |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| product_powerfurl  |      64 |                 0 |              0 |                          0 |            57.8906 |          137.75   |          314.469 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| blog               |      59 |                 0 |              0 |                          0 |            36.1695 |           97.8644 |          675.729 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| other              |      54 |                 0 |              0 |                          0 |            26      |          114.685  |          470.556 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| product_other      |      50 |                 0 |              0 |                          0 |            46.72   |          125.88   |          351.04  |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| product_dogbone    |      49 |                 0 |              0 |                          0 |            55.7347 |          153.041  |          286.388 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| product_morfring   |      26 |                 0 |              0 |                          0 |            53.4615 |          146.308  |          392.846 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| product_shackle    |      22 |                 0 |              0 |                          0 |            48.4545 |          155.545  |          468.273 |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |
| product_mloop      |       8 |                 0 |              0 |                          0 |            36.5    |          139      |          275.25  |                     0 |                   0 |                  0 |                    0 |                  0 |                 0 |                  0 |                   0 |                    0 |                   0 |                             0 |                       0 |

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
