---
type: seo_content_gap_report
source_agent: SEO_Agent
created: 2026-12-21
related_findings: []
related_concepts:
  - FRAGMENTED_TOPIC
  - PRODUCT_HEAVY_NO_PILLAR
related_projects:
  - Search Console
related_reports: []
---

# MORFRAC SEO Content Gap Analysis

## Generated

2026-12-21

---

# Purpose

This report identifies missing content and authority gaps across MORFRAC semantic SEO clusters.

It uses deterministic data from:

- semantic cluster analysis
- crawl data
- Search Console merge data
- contextual linking outputs

It detects:

- product-heavy clusters without technical authority content
- product-heavy clusters without pillar/landing pages
- authority content without commercial targets
- orphan commercial topics
- search-demand topics without supporting authority content

---

# Source Files

- Semantic clusters: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Semantic_Clusters\2026-12-21_semantic_clusters.csv`
- Semantic pages: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Semantic_Clusters\2026-12-21_semantic_cluster_pages.csv`
- Search Console merge: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Merged_Analysis\2026-12-21_search_console_merge.csv`
- Contextual links: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Contextual_Links\2026-12-21_contextual_link_recommendations_filtered.csv`

---

# Summary

- Semantic clusters reviewed: 12
- Content gaps detected: 9
- Authority gaps detected: 8
- Missing pillar-page gaps: 5
- Orphan commercial topics: 0

---

# Highest Priority Content Gaps

|   semantic_cluster_id | dominant_label   |   page_count |   product_pages |   category_pages |   landing_pages |   authority_content_pages |   total_impressions |   total_clicks |   avg_seo_priority_score | cluster_health          | top_terms                                                                                                                | role_counts                                                          | label_counts                                                                                                                                 | gap_type                                |   gap_score | recommended_action                                                           |
|----------------------:|:-----------------|-------------:|----------------:|-----------------:|----------------:|--------------------------:|--------------------:|---------------:|-------------------------:|:------------------------|:-------------------------------------------------------------------------------------------------------------------------|:---------------------------------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------|:----------------------------------------|------------:|:-----------------------------------------------------------------------------|
|                     6 | morfblock        |           25 |              24 |                0 |               1 |                         0 |                 290 |              9 |                     3.79 | FRAGMENTED_TOPIC        | morfblock, morfblock light, block, sailing block, light, swl, sailing, lightweight sailing, high load, wood              | {'product': 24, 'landing': 1}                                        | {'morfblock': 25}                                                                                                                            | Missing technical authority content     |      156.79 | Create technical guide content supporting the morfblock product family.      |
|                     9 | powerfurl        |           16 |              16 |                0 |               0 |                         0 |                   0 |              0 |                     0    | PRODUCT_HEAVY_NO_PILLAR | kit, furling, powerfurl, 5t, 5t swl, furling kit, swl, swl morfrac, morfrac powerfurl, powerfurl furling                 | {'product': 16}                                                      | {'powerfurl': 14, 'shackle': 2}                                                                                                              | Missing technical authority content     |      155    | Create technical guide content supporting the powerfurl product family.      |
|                     4 | powerfurl        |           15 |              15 |                0 |               0 |                         0 |                   0 |              0 |                     0    | PRODUCT_HEAVY_NO_PILLAR | powerfurl, furling, 10t, 10t swl, unit, drum, swl, fork, powerfurl drum, swl furling                                     | {'product': 15}                                                      | {'powerfurl': 15}                                                                                                                            | Missing technical authority content     |      155    | Create technical guide content supporting the powerfurl product family.      |
|                     1 | morfblock        |           20 |              20 |                0 |               0 |                         0 |                   0 |              0 |                     0    | PRODUCT_HEAVY_NO_PILLAR | xl, morfblock xl, xl sailing, sailing block, block, morfblock, sailing, swl, sheave, handling                            | {'product': 20}                                                      | {'morfblock': 20}                                                                                                                            | Missing technical authority content     |      155    | Create technical guide content supporting the morfblock product family.      |
|                     2 | dogbone          |           24 |              24 |                0 |               0 |                         0 |                   0 |              0 |                     0    | FRAGMENTED_TOPIC        | dogbone, length, morfrac dogbone, aluminium, total, total length, length morfrac, morfrac, 60mm, dogbone aluminium       | {'product': 24}                                                      | {'dogbone': 24}                                                                                                                              | Missing technical authority content     |      145    | Create technical guide content supporting the dogbone product family.        |
|                     5 | other            |           52 |              25 |                0 |               3 |                        17 |                3905 |             29 |                    14.23 | FRAGMENTED_TOPIC        | custom, padeye, morfrac, deck, snatch, titanium, flat faced, faced, flat, high performance                               | {'product': 25, 'authority_content': 17, 'general': 7, 'landing': 3} | {'other': 14, 'dogbone': 9, 'custom_engineering': 6, 'padeye': 6, 'powerfurl': 5, 'mloop': 5, 'morfblock': 4, 'hoistlock': 2, 'morfring': 1} | Missing category support                |      144.23 | Create or improve category structure for other pages.                        |
|                     7 | morfblock        |           14 |              12 |                2 |               0 |                         0 |                   0 |              0 |                     0    | OK                      | morfblock max, max, morfblock, efficiency, sailing, reeler, rope reeler, mreel, block, maximum                           | {'product': 12, 'category': 2}                                       | {'morfblock': 10, 'mreel': 4}                                                                                                                | Missing technical authority content     |      101    | Create technical guide content supporting the morfblock product family.      |
|                     8 | morfring         |           16 |              15 |                0 |               1 |                         0 |                   0 |              0 |                     0    | OK                      | ring, friction, friction ring, morfring, ptfe, aluminium friction, aluminium, ring morfrac, morfrac morfring, groove max | {'product': 15, 'landing': 1}                                        | {'morfring': 13, 'padeye': 3}                                                                                                                | Missing technical authority content     |       95    | Create technical guide content supporting the morfring product family.       |
|                     3 | shackle          |           11 |               8 |                2 |               1 |                         0 |                 335 |              3 |                     9.37 | OK                      | shackle, ti shackle, ti, titanium shackle, shackle morfrac, titanium, machined, cnc, cnc machined, grade                 | {'product': 8, 'category': 2, 'landing': 1}                          | {'shackle': 11}                                                                                                                              | Search demand without authority support |       66.37 | Build authority content around shackle queries and link to commercial pages. |

---

# Authority Content Gaps

|   semantic_cluster_id | dominant_label   |   page_count |   product_pages |   category_pages |   landing_pages |   authority_content_pages |   total_impressions |   total_clicks |   avg_seo_priority_score | cluster_health          | top_terms                                                                                                                | role_counts                                 | label_counts                    | gap_type                                |   gap_score | recommended_action                                                           |
|----------------------:|:-----------------|-------------:|----------------:|-----------------:|----------------:|--------------------------:|--------------------:|---------------:|-------------------------:|:------------------------|:-------------------------------------------------------------------------------------------------------------------------|:--------------------------------------------|:--------------------------------|:----------------------------------------|------------:|:-----------------------------------------------------------------------------|
|                     6 | morfblock        |           25 |              24 |                0 |               1 |                         0 |                 290 |              9 |                     3.79 | FRAGMENTED_TOPIC        | morfblock, morfblock light, block, sailing block, light, swl, sailing, lightweight sailing, high load, wood              | {'product': 24, 'landing': 1}               | {'morfblock': 25}               | Missing technical authority content     |      156.79 | Create technical guide content supporting the morfblock product family.      |
|                     4 | powerfurl        |           15 |              15 |                0 |               0 |                         0 |                   0 |              0 |                     0    | PRODUCT_HEAVY_NO_PILLAR | powerfurl, furling, 10t, 10t swl, unit, drum, swl, fork, powerfurl drum, swl furling                                     | {'product': 15}                             | {'powerfurl': 15}               | Missing technical authority content     |      155    | Create technical guide content supporting the powerfurl product family.      |
|                     9 | powerfurl        |           16 |              16 |                0 |               0 |                         0 |                   0 |              0 |                     0    | PRODUCT_HEAVY_NO_PILLAR | kit, furling, powerfurl, 5t, 5t swl, furling kit, swl, swl morfrac, morfrac powerfurl, powerfurl furling                 | {'product': 16}                             | {'powerfurl': 14, 'shackle': 2} | Missing technical authority content     |      155    | Create technical guide content supporting the powerfurl product family.      |
|                     1 | morfblock        |           20 |              20 |                0 |               0 |                         0 |                   0 |              0 |                     0    | PRODUCT_HEAVY_NO_PILLAR | xl, morfblock xl, xl sailing, sailing block, block, morfblock, sailing, swl, sheave, handling                            | {'product': 20}                             | {'morfblock': 20}               | Missing technical authority content     |      155    | Create technical guide content supporting the morfblock product family.      |
|                     2 | dogbone          |           24 |              24 |                0 |               0 |                         0 |                   0 |              0 |                     0    | FRAGMENTED_TOPIC        | dogbone, length, morfrac dogbone, aluminium, total, total length, length morfrac, morfrac, 60mm, dogbone aluminium       | {'product': 24}                             | {'dogbone': 24}                 | Missing technical authority content     |      145    | Create technical guide content supporting the dogbone product family.        |
|                     7 | morfblock        |           14 |              12 |                2 |               0 |                         0 |                   0 |              0 |                     0    | OK                      | morfblock max, max, morfblock, efficiency, sailing, reeler, rope reeler, mreel, block, maximum                           | {'product': 12, 'category': 2}              | {'morfblock': 10, 'mreel': 4}   | Missing technical authority content     |      101    | Create technical guide content supporting the morfblock product family.      |
|                     8 | morfring         |           16 |              15 |                0 |               1 |                         0 |                   0 |              0 |                     0    | OK                      | ring, friction, friction ring, morfring, ptfe, aluminium friction, aluminium, ring morfrac, morfrac morfring, groove max | {'product': 15, 'landing': 1}               | {'morfring': 13, 'padeye': 3}   | Missing technical authority content     |       95    | Create technical guide content supporting the morfring product family.       |
|                     3 | shackle          |           11 |               8 |                2 |               1 |                         0 |                 335 |              3 |                     9.37 | OK                      | shackle, ti shackle, ti, titanium shackle, shackle morfrac, titanium, machined, cnc, cnc machined, grade                 | {'product': 8, 'category': 2, 'landing': 1} | {'shackle': 11}                 | Search demand without authority support |       66.37 | Build authority content around shackle queries and link to commercial pages. |

---

# Missing Pillar / Landing Page Gaps

|   semantic_cluster_id | dominant_label   |   page_count |   product_pages |   category_pages |   landing_pages |   authority_content_pages |   total_impressions |   total_clicks |   avg_seo_priority_score | cluster_health          | top_terms                                                                                                          | role_counts                    | label_counts                    | gap_type                            |   gap_score | recommended_action                                                      |
|----------------------:|:-----------------|-------------:|----------------:|-----------------:|----------------:|--------------------------:|--------------------:|---------------:|-------------------------:|:------------------------|:-------------------------------------------------------------------------------------------------------------------|:-------------------------------|:--------------------------------|:------------------------------------|------------:|:------------------------------------------------------------------------|
|                     1 | morfblock        |           20 |              20 |                0 |               0 |                         0 |                   0 |              0 |                        0 | PRODUCT_HEAVY_NO_PILLAR | xl, morfblock xl, xl sailing, sailing block, block, morfblock, sailing, swl, sheave, handling                      | {'product': 20}                | {'morfblock': 20}               | Missing technical authority content |         155 | Create technical guide content supporting the morfblock product family. |
|                     4 | powerfurl        |           15 |              15 |                0 |               0 |                         0 |                   0 |              0 |                        0 | PRODUCT_HEAVY_NO_PILLAR | powerfurl, furling, 10t, 10t swl, unit, drum, swl, fork, powerfurl drum, swl furling                               | {'product': 15}                | {'powerfurl': 15}               | Missing technical authority content |         155 | Create technical guide content supporting the powerfurl product family. |
|                     9 | powerfurl        |           16 |              16 |                0 |               0 |                         0 |                   0 |              0 |                        0 | PRODUCT_HEAVY_NO_PILLAR | kit, furling, powerfurl, 5t, 5t swl, furling kit, swl, swl morfrac, morfrac powerfurl, powerfurl furling           | {'product': 16}                | {'powerfurl': 14, 'shackle': 2} | Missing technical authority content |         155 | Create technical guide content supporting the powerfurl product family. |
|                     2 | dogbone          |           24 |              24 |                0 |               0 |                         0 |                   0 |              0 |                        0 | FRAGMENTED_TOPIC        | dogbone, length, morfrac dogbone, aluminium, total, total length, length morfrac, morfrac, 60mm, dogbone aluminium | {'product': 24}                | {'dogbone': 24}                 | Missing technical authority content |         145 | Create technical guide content supporting the dogbone product family.   |
|                     7 | morfblock        |           14 |              12 |                2 |               0 |                         0 |                   0 |              0 |                        0 | OK                      | morfblock max, max, morfblock, efficiency, sailing, reeler, rope reeler, mreel, block, maximum                     | {'product': 12, 'category': 2} | {'morfblock': 10, 'mreel': 4}   | Missing technical authority content |         101 | Create technical guide content supporting the morfblock product family. |

---

# Orphan Commercial Topics

No commercial orphan topics detected.

---

# Interpretation Notes

Gap type meanings:

- `Missing technical authority content`: product cluster exists, but there are no supporting technical/educational pages.
- `Missing commercial pillar page`: many pages exist, but no central commercial landing page supports the cluster.
- `Missing category support`: product pages exist without enough category-level support.
- `Authority content lacks commercial target`: educational/blog content exists but does not clearly connect to products/categories.
- `Search demand without authority support`: impressions exist, but the topic lacks supporting authority content.
- `Orphan topic`: topic has only one semantic cluster/page path and may need support if commercially useful.

Recommended actions:

1. Build technical guides for product-heavy clusters.
2. Build commercial landing pages where product families lack a central pillar.
3. Link authority content toward product/category pages.
4. Avoid creating new content in fragmented topics before consolidation.
5. Prioritize gaps with impressions, product pages, and high gap scores.

---

# Output Files

- Content gap analysis: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Content_Gap_Analysis\2026-12-21_content_gap_analysis.csv`
- Authority gap analysis: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Content_Gap_Analysis\2026-12-21_authority_gap_analysis.csv`
- Missing pillar pages: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Content_Gap_Analysis\2026-12-21_missing_pillar_pages.csv`
- Orphan commercial topics: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Content_Gap_Analysis\2026-12-21_orphan_commercial_topics.csv`
- Page support summary: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Content_Gap_Analysis\2026-12-21_page_support_summary.csv`

## Related Links

### Concepts
- [[FRAGMENTED_TOPIC]]
- [[PRODUCT_HEAVY_NO_PILLAR]]

### Projects
- [[Search Console]]
