---
type: seo_content_gap_report
source_agent: SEO_Agent
created: 2026-12-07
related_findings: []
related_concepts:
  - PRODUCT_HEAVY_NO_PILLAR
  - FRAGMENTED_TOPIC
related_projects:
  - Search Console
related_reports: []
---

# MORFRAC SEO Content Gap Analysis

## Generated

2026-12-07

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

- Semantic clusters: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Semantic_Clusters\2026-12-07_semantic_clusters.csv`
- Semantic pages: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Semantic_Clusters\2026-12-07_semantic_cluster_pages.csv`
- Search Console merge: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Merged_Analysis\2026-12-07_search_console_merge.csv`
- Contextual links: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Contextual_Links\2026-12-07_contextual_link_recommendations_filtered.csv`

---

# Summary

- Semantic clusters reviewed: 12
- Content gaps detected: 9
- Authority gaps detected: 9
- Missing pillar-page gaps: 4
- Orphan commercial topics: 0

---

# Highest Priority Content Gaps

|   semantic_cluster_id | dominant_label     |   page_count |   product_pages |   category_pages |   landing_pages |   authority_content_pages |   total_impressions |   total_clicks |   avg_seo_priority_score | cluster_health          | top_terms                                                                                                                                         | role_counts                                                          | label_counts                                                                                                                                 | gap_type                                  |   gap_score | recommended_action                                                                         |
|----------------------:|:-------------------|-------------:|----------------:|-----------------:|----------------:|--------------------------:|--------------------:|---------------:|-------------------------:|:------------------------|:--------------------------------------------------------------------------------------------------------------------------------------------------|:---------------------------------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------|:------------------------------------------|------------:|:-------------------------------------------------------------------------------------------|
|                     5 | morfblock          |           20 |              20 |                0 |               0 |                         0 |                   0 |              0 |                     0    | PRODUCT_HEAVY_NO_PILLAR | xl, morfblock xl, xl sailing, sailing block, block, morfblock, sailing, swl, sheave, handling                                                     | {'product': 20}                                                      | {'morfblock': 20}                                                                                                                            | Missing technical authority content       |      155    | Create technical guide content supporting the morfblock product family.                    |
|                     4 | powerfurl          |           22 |              21 |                0 |               1 |                         0 |                   0 |              0 |                     0    | FRAGMENTED_TOPIC        | powerfurl, furling, swl, 10t, 10t swl, unit, 5t, 5t swl, morfrac powerfurl, fork                                                                  | {'product': 21, 'landing': 1}                                        | {'powerfurl': 22}                                                                                                                            | Missing technical authority content       |      115    | Create technical guide content supporting the powerfurl product family.                    |
|                     2 | dogbone            |           25 |              24 |                0 |               1 |                         0 |                   0 |              0 |                     0    | FRAGMENTED_TOPIC        | dogbone, length, morfrac dogbone, aluminium, length morfrac, total, total length, morfrac, 60mm, dogbone aluminium                                | {'product': 24, 'landing': 1}                                        | {'dogbone': 25}                                                                                                                              | Missing technical authority content       |      115    | Create technical guide content supporting the dogbone product family.                      |
|                     8 | morfring           |           13 |              12 |                0 |               1 |                         0 |                   0 |              0 |                     0    | OK                      | morfring, friction, ptfe, friction ring, ring, aluminium friction, aluminium, morfrac morfring, groove, groove max                                | {'product': 12, 'landing': 1}                                        | {'morfring': 13}                                                                                                                             | Missing technical authority content       |       91    | Create technical guide content supporting the morfring product family.                     |
|                     1 | morfblock          |           66 |              44 |                0 |               1 |                        16 |                   0 |              0 |                     0    | FRAGMENTED_TOPIC        | morfblock, sailing, block, light, morfblock light, custom, swl, sailing block, high, lightweight sailing                                          | {'product': 44, 'authority_content': 16, 'general': 5, 'landing': 1} | {'morfblock': 31, 'other': 13, 'custom_engineering': 5, 'mloop': 5, 'mreel': 4, 'powerfurl': 3, 'dogbone': 2, 'hoistlock': 2, 'morfring': 1} | Missing category support                  |       80    | Create or improve category structure for morfblock pages.                                  |
|                    11 | powerfurl          |            9 |               9 |                0 |               0 |                         0 |                   0 |              0 |                     0    | PRODUCT_HEAVY_NO_PILLAR | kit, furling, furling kit, powerfurl, 5t, 5t swl, powerfurl kit, swl, kit complete, swl morfrac                                                   | {'product': 9}                                                       | {'powerfurl': 7, 'shackle': 2}                                                                                                               | Missing category support                  |       77    | Create or improve category structure for powerfurl pages.                                  |
|                     7 | dogbone            |            6 |               6 |                0 |               0 |                         0 |                   0 |              0 |                     0    | PRODUCT_HEAVY_NO_PILLAR | flat, faced, flat faced, faced titanium, dogbone flat, dogbone, morfrac dogbone, titanium, titanium morfrac, titanium dogbone                     | {'product': 6}                                                       | {'dogbone': 6}                                                                                                                               | Missing category support                  |       68    | Create or improve category structure for dogbone pages.                                    |
|                    10 | custom_engineering |           19 |               0 |                0 |               0 |                         3 |                 154 |             34 |                     3.27 | OK                      | engineering, manufacturing, components, manufacturing morfrac, morfrac, design, engineering manufacturing, solutions, product, components morfrac | {'general': 16, 'authority_content': 3}                              | {'custom_engineering': 16, 'morfwing': 2, 'other': 1}                                                                                        | Authority content lacks commercial target |       53.67 | Link existing authority content toward relevant custom_engineering product/category pages. |
|                     9 | padeye             |            9 |               8 |                0 |               1 |                         0 |                   0 |              0 |                     0    | OK                      | padeye, stick, deck, morfrac padeye, stick padeye, 20, ring, deck padeye, padeye ring, ring 20                                                    | {'product': 8, 'landing': 1}                                         | {'padeye': 9}                                                                                                                                | Missing category support                  |       44    | Create or improve category structure for padeye pages.                                     |

---

# Authority Content Gaps

|   semantic_cluster_id | dominant_label   |   page_count |   product_pages |   category_pages |   landing_pages |   authority_content_pages |   total_impressions |   total_clicks |   avg_seo_priority_score | cluster_health          | top_terms                                                                                                                          | role_counts                                 | label_counts                   | gap_type                            |   gap_score | recommended_action                                                      |
|----------------------:|:-----------------|-------------:|----------------:|-----------------:|----------------:|--------------------------:|--------------------:|---------------:|-------------------------:|:------------------------|:-----------------------------------------------------------------------------------------------------------------------------------|:--------------------------------------------|:-------------------------------|:------------------------------------|------------:|:------------------------------------------------------------------------|
|                     5 | morfblock        |           20 |              20 |                0 |               0 |                         0 |                   0 |              0 |                        0 | PRODUCT_HEAVY_NO_PILLAR | xl, morfblock xl, xl sailing, sailing block, block, morfblock, sailing, swl, sheave, handling                                      | {'product': 20}                             | {'morfblock': 20}              | Missing technical authority content |         155 | Create technical guide content supporting the morfblock product family. |
|                     2 | dogbone          |           25 |              24 |                0 |               1 |                         0 |                   0 |              0 |                        0 | FRAGMENTED_TOPIC        | dogbone, length, morfrac dogbone, aluminium, length morfrac, total, total length, morfrac, 60mm, dogbone aluminium                 | {'product': 24, 'landing': 1}               | {'dogbone': 25}                | Missing technical authority content |         115 | Create technical guide content supporting the dogbone product family.   |
|                     4 | powerfurl        |           22 |              21 |                0 |               1 |                         0 |                   0 |              0 |                        0 | FRAGMENTED_TOPIC        | powerfurl, furling, swl, 10t, 10t swl, unit, 5t, 5t swl, morfrac powerfurl, fork                                                   | {'product': 21, 'landing': 1}               | {'powerfurl': 22}              | Missing technical authority content |         115 | Create technical guide content supporting the powerfurl product family. |
|                     8 | morfring         |           13 |              12 |                0 |               1 |                         0 |                   0 |              0 |                        0 | OK                      | morfring, friction, ptfe, friction ring, ring, aluminium friction, aluminium, morfrac morfring, groove, groove max                 | {'product': 12, 'landing': 1}               | {'morfring': 13}               | Missing technical authority content |          91 | Create technical guide content supporting the morfring product family.  |
|                    11 | powerfurl        |            9 |               9 |                0 |               0 |                         0 |                   0 |              0 |                        0 | PRODUCT_HEAVY_NO_PILLAR | kit, furling, furling kit, powerfurl, 5t, 5t swl, powerfurl kit, swl, kit complete, swl morfrac                                    | {'product': 9}                              | {'powerfurl': 7, 'shackle': 2} | Missing category support            |          77 | Create or improve category structure for powerfurl pages.               |
|                     7 | dogbone          |            6 |               6 |                0 |               0 |                         0 |                   0 |              0 |                        0 | PRODUCT_HEAVY_NO_PILLAR | flat, faced, flat faced, faced titanium, dogbone flat, dogbone, morfrac dogbone, titanium, titanium morfrac, titanium dogbone      | {'product': 6}                              | {'dogbone': 6}                 | Missing category support            |          68 | Create or improve category structure for dogbone pages.                 |
|                     9 | padeye           |            9 |               8 |                0 |               1 |                         0 |                   0 |              0 |                        0 | OK                      | padeye, stick, deck, morfrac padeye, stick padeye, 20, ring, deck padeye, padeye ring, ring 20                                     | {'product': 8, 'landing': 1}                | {'padeye': 9}                  | Missing category support            |          44 | Create or improve category structure for padeye pages.                  |
|                     3 | shackle          |           11 |               8 |                2 |               1 |                         0 |                   0 |              0 |                        0 | OK                      | shackle, ti shackle, ti, titanium shackle, shackle morfrac, titanium, cnc machined, cnc, machined, grade titanium                  | {'product': 8, 'category': 2, 'landing': 1} | {'shackle': 11}                | No major gap                        |          24 | Monitor; no immediate content gap detected.                             |
|                     6 | morfblock        |            8 |               6 |                2 |               0 |                         0 |                   0 |              0 |                        0 | OK                      | morfblock max, max, morfblock, efficiency, sailing, sailing block, block, efficiency sailing, maximum reliability, max lightweight | {'product': 6, 'category': 2}               | {'morfblock': 8}               | No major gap                        |          18 | Monitor; no immediate content gap detected.                             |

---

# Missing Pillar / Landing Page Gaps

|   semantic_cluster_id | dominant_label   |   page_count |   product_pages |   category_pages |   landing_pages |   authority_content_pages |   total_impressions |   total_clicks |   avg_seo_priority_score | cluster_health          | top_terms                                                                                                                          | role_counts                   | label_counts                   | gap_type                            |   gap_score | recommended_action                                                      |
|----------------------:|:-----------------|-------------:|----------------:|-----------------:|----------------:|--------------------------:|--------------------:|---------------:|-------------------------:|:------------------------|:-----------------------------------------------------------------------------------------------------------------------------------|:------------------------------|:-------------------------------|:------------------------------------|------------:|:------------------------------------------------------------------------|
|                     5 | morfblock        |           20 |              20 |                0 |               0 |                         0 |                   0 |              0 |                        0 | PRODUCT_HEAVY_NO_PILLAR | xl, morfblock xl, xl sailing, sailing block, block, morfblock, sailing, swl, sheave, handling                                      | {'product': 20}               | {'morfblock': 20}              | Missing technical authority content |         155 | Create technical guide content supporting the morfblock product family. |
|                    11 | powerfurl        |            9 |               9 |                0 |               0 |                         0 |                   0 |              0 |                        0 | PRODUCT_HEAVY_NO_PILLAR | kit, furling, furling kit, powerfurl, 5t, 5t swl, powerfurl kit, swl, kit complete, swl morfrac                                    | {'product': 9}                | {'powerfurl': 7, 'shackle': 2} | Missing category support            |          77 | Create or improve category structure for powerfurl pages.               |
|                     7 | dogbone          |            6 |               6 |                0 |               0 |                         0 |                   0 |              0 |                        0 | PRODUCT_HEAVY_NO_PILLAR | flat, faced, flat faced, faced titanium, dogbone flat, dogbone, morfrac dogbone, titanium, titanium morfrac, titanium dogbone      | {'product': 6}                | {'dogbone': 6}                 | Missing category support            |          68 | Create or improve category structure for dogbone pages.                 |
|                     6 | morfblock        |            8 |               6 |                2 |               0 |                         0 |                   0 |              0 |                        0 | OK                      | morfblock max, max, morfblock, efficiency, sailing, sailing block, block, efficiency sailing, maximum reliability, max lightweight | {'product': 6, 'category': 2} | {'morfblock': 8}               | No major gap                        |          18 | Monitor; no immediate content gap detected.                             |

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

- Content gap analysis: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Content_Gap_Analysis\2026-12-07_content_gap_analysis.csv`
- Authority gap analysis: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Content_Gap_Analysis\2026-12-07_authority_gap_analysis.csv`
- Missing pillar pages: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Content_Gap_Analysis\2026-12-07_missing_pillar_pages.csv`
- Orphan commercial topics: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Content_Gap_Analysis\2026-12-07_orphan_commercial_topics.csv`
- Page support summary: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Content_Gap_Analysis\2026-12-07_page_support_summary.csv`

## Related Links

### Concepts
- [[PRODUCT_HEAVY_NO_PILLAR]]
- [[FRAGMENTED_TOPIC]]

### Projects
- [[Search Console]]
