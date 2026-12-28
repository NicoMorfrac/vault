---
type: seo_entity_relationship_report
source_agent: SEO_Agent
created: 2026-12-28
related_findings: []
related_concepts:
  - COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT
  - VERY_WEAK
  - HIGH_COMMERCIAL_LOW_AUTHORITY
  - ENTITY_HAS_CONTENT_GAP
  - COMMERCIAL_ENTITY_NEEDS_PILLAR_PAGE
  - SEARCH_VISIBLE_COMMERCIAL_ENTITY
  - AUTHORITY_WITHOUT_COMMERCIAL_CAPTURE
  - ENTITY_RULES
related_projects: []
related_reports: []
---

# MORFRAC SEO Entity Relationship Map

## Generated

2026-12-28

---

# Purpose

This report creates a deterministic entity relationship layer for MORFRAC SEO intelligence.

It maps:

- product families
- applications
- materials
- engineering concepts
- search/content intent
- page-to-page relationships
- entity-to-entity relationships
- entity-level content and authority opportunities

This is the foundation for future SEO knowledge graph, content brief generation, competitor comparison, and AI-assisted planning.

---

# Source Files

- Crawl file: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Crawls\2026-12-28_site_crawl.csv`
- Semantic pages: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Semantic_Clusters\2026-12-28_semantic_cluster_pages.csv`
- Content gaps: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Content_Gap_Analysis\2026-12-28_content_gap_analysis.csv`
- Topic authority map: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Topic_Authority_Map\2026-12-28_topic_authority_map.csv`
- Contextual link recommendations loaded for future expansion: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Contextual_Links\2026-12-28_contextual_link_recommendations_filtered.csv`

---

# Summary

- Useful pages analyzed: 421
- Page-entity mappings: 3327
- Unique entities: 35
- Page relationship edges: 11082
- Entity relationship edges: 3996
- Entity opportunities: 35

---

# Highest Entity Opportunities

| entity_type | entity_name | entity_opportunity_score | entity_opportunity_type | page_count | product_pages | landing_pages | authority_content_pages | total_impressions | authority_tier | strategic_status | has_content_gap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| product_family | dogbone | 100.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 61 | 45 | 2 | 0 | 1173 | VERY_WEAK | HIGH_COMMERCIAL_LOW_AUTHORITY | True |
| product_family | shackle | 100.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 28 | 20 | 2 | 0 | 512 | WEAK | HIGH_COMMERCIAL_LOW_AUTHORITY | True |
| engineering_concept | marine_hardware | 100.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 19 | 9 | 0 | 0 | 833 |  |  | False |
| product_family | morfring | 85.68 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 44 | 34 | 2 | 0 | 142 | VERY_WEAK | HIGH_COMMERCIAL_LOW_AUTHORITY | True |
| product_family | padeye | 85.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 30 | 18 | 2 | 0 | 745 |  |  | False |
| intent | commercial | 85.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 353 | 265 | 8 | 0 | 2849 |  |  | False |
| material | dyneema | 80.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 10 | 10 | 0 | 0 | 0 |  |  | False |
| product_family | mloop | 80.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 10 | 8 | 0 | 0 | 0 |  |  | False |
| product_family | powerfurl | 80.0 | ENTITY_HAS_CONTENT_GAP | 104 | 74 | 2 | 3 | 644 | VERY_WEAK | HIGH_COMMERCIAL_LOW_AUTHORITY | True |
| application | soft_connection | 80.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 16 | 14 | 0 | 0 | 0 |  |  | False |
| intent | technical | 80.0 | COMMERCIAL_ENTITY_NEEDS_PILLAR_PAGE | 113 | 51 | 0 | 36 | 3479 |  |  | False |
| material | ptfe | 80.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 24 | 24 | 0 | 0 | 0 |  |  | False |
| application | rope_management | 74.76 | COMMERCIAL_ENTITY_NEEDS_PILLAR_PAGE | 114 | 99 | 0 | 4 | 494 |  |  | False |
| product_family | morfblock | 71.88 | ENTITY_HAS_CONTENT_GAP | 97 | 76 | 2 | 4 | 422 | VERY_WEAK | HIGH_COMMERCIAL_LOW_AUTHORITY | True |
| engineering_concept | low_friction | 65.68 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 63 | 52 | 2 | 0 | 142 |  |  | False |
| engineering_concept | cnc_machining | 60.36 | COMMERCIAL_ENTITY_NEEDS_PILLAR_PAGE | 22 | 19 | 0 | 3 | 134 |  |  | False |
| application | sail_handling | 60.0 | SEARCH_VISIBLE_COMMERCIAL_ENTITY | 194 | 170 | 3 | 4 | 1760 |  |  | False |
| application | low_friction_rigging | 60.0 | SEARCH_VISIBLE_COMMERCIAL_ENTITY | 178 | 127 | 2 | 11 | 1129 |  |  | False |
| application | furling_systems | 60.0 | SEARCH_VISIBLE_COMMERCIAL_ENTITY | 76 | 64 | 2 | 1 | 644 |  |  | False |
| application | custom_engineering | 60.0 | SEARCH_VISIBLE_COMMERCIAL_ENTITY | 100 | 40 | 6 | 21 | 2978 | WEAK | AUTHORITY_WITHOUT_COMMERCIAL_CAPTURE | False |
| material | titanium | 60.0 | SEARCH_VISIBLE_COMMERCIAL_ENTITY | 280 | 219 | 9 | 14 | 5691 |  |  | False |
| material | aluminium | 60.0 | SEARCH_VISIBLE_COMMERCIAL_ENTITY | 76 | 66 | 6 | 4 | 3646 |  |  | False |
| application | deck_attachment | 60.0 | SEARCH_VISIBLE_COMMERCIAL_ENTITY | 80 | 65 | 2 | 1 | 869 |  |  | False |
| engineering_concept | breaking_load | 60.0 | SEARCH_VISIBLE_COMMERCIAL_ENTITY | 252 | 183 | 6 | 36 | 3604 |  |  | False |
| intent | brand | 60.0 | SEARCH_VISIBLE_COMMERCIAL_ENTITY | 407 | 254 | 12 | 36 | 6193 |  |  | False |

---

# Entity Summary

| entity_type | entity_name | page_count | product_pages | category_pages | landing_pages | authority_content_pages | total_impressions | total_clicks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| application | sail_handling | 194 | 170 | 5 | 3 | 4 | 1760.0 | 41.0 |
| application | low_friction_rigging | 178 | 127 | 5 | 2 | 11 | 1129.0 | 35.0 |
| application | rope_management | 114 | 99 | 3 | 0 | 4 | 494.0 | 6.0 |
| application | sheet_handling | 106 | 79 | 13 | 2 | 4 | 600.0 | 14.0 |
| application | custom_engineering | 100 | 40 | 2 | 6 | 21 | 2978.0 | 51.0 |
| application | deck_attachment | 80 | 65 | 4 | 2 | 1 | 869.0 | 6.0 |
| application | furling_systems | 76 | 64 | 1 | 2 | 1 | 644.0 | 11.0 |
| application | soft_connection | 16 | 14 | 2 | 0 | 0 | 0.0 | 0.0 |
| engineering_concept | breaking_load | 252 | 183 | 13 | 6 | 36 | 3604.0 | 23.0 |
| engineering_concept | swl | 142 | 137 | 0 | 1 | 4 | 280.0 | 10.0 |
| engineering_concept | lightweight | 130 | 124 | 3 | 2 | 1 | 512.0 | 4.0 |
| engineering_concept | high_load | 123 | 119 | 0 | 1 | 1 | 538.0 | 12.0 |
| engineering_concept | low_friction | 63 | 52 | 3 | 2 | 0 | 142.0 | 4.0 |
| engineering_concept | customizable | 55 | 25 | 2 | 6 | 14 | 1857.0 | 19.0 |
| engineering_concept | cnc_machining | 22 | 19 | 0 | 0 | 3 | 134.0 | 1.0 |
| engineering_concept | marine_hardware | 19 | 9 | 0 | 0 | 0 | 833.0 | 33.0 |
| intent | brand | 407 | 254 | 63 | 12 | 36 | 6193.0 | 70.0 |
| intent | commercial | 353 | 265 | 63 | 8 | 0 | 2849.0 | 60.0 |
| intent | technical | 113 | 51 | 0 | 0 | 36 | 3479.0 | 36.0 |
| intent | support | 2 | 0 | 2 | 0 | 0 | 0.0 | 0.0 |
| material | titanium | 280 | 219 | 10 | 9 | 14 | 5691.0 | 63.0 |
| material | aluminium | 76 | 66 | 0 | 6 | 4 | 3646.0 | 13.0 |
| material | ptfe | 24 | 24 | 0 | 0 | 0 | 0.0 | 0.0 |
| material | dyneema | 10 | 10 | 0 | 0 | 0 | 0.0 | 0.0 |
| material | stainless_steel | 6 | 0 | 0 | 2 | 4 | 2368.0 | 4.0 |
| material | carbon | 2 | 0 | 0 | 0 | 2 | 124.0 | 1.0 |
| product_family | powerfurl | 104 | 74 | 17 | 2 | 3 | 644.0 | 11.0 |
| product_family | morfblock | 97 | 76 | 13 | 2 | 4 | 422.0 | 14.0 |
| product_family | dogbone | 61 | 45 | 6 | 2 | 0 | 1173.0 | 12.0 |
| product_family | morfring | 44 | 34 | 2 | 2 | 0 | 142.0 | 4.0 |
| product_family | padeye | 30 | 18 | 2 | 2 | 0 | 745.0 | 5.0 |
| product_family | shackle | 28 | 20 | 4 | 2 | 0 | 512.0 | 4.0 |
| product_family | mloop | 10 | 8 | 2 | 0 | 0 | 0.0 | 0.0 |
| product_family | mreel | 6 | 4 | 2 | 0 | 0 | 0.0 | 0.0 |
| product_family | hoistlock | 4 | 4 | 0 | 0 | 0 | 0.0 | 0.0 |

---

# Strongest Entity Relationships

| source_entity_type | source_entity_name | target_entity_type | target_entity_name | relationship_type | relationship_count | total_relationship_weight |
| --- | --- | --- | --- | --- | --- | --- |
| intent | commercial | intent | brand | general_internal_link | 6093 | 6093 |
| intent | commercial | intent | brand | product_links_to_parent | 2359 | 4718 |
| intent | brand | intent | commercial | general_internal_link | 4101 | 4101 |
| intent | brand | intent | commercial | product_links_to_parent | 2048 | 4096 |
| intent | brand | application | low_friction_rigging | general_internal_link | 4052 | 4052 |
| material | titanium | intent | brand | product_links_to_parent | 1967 | 3934 |
| intent | brand | application | custom_engineering | general_internal_link | 3634 | 3634 |
| material | titanium | intent | brand | general_internal_link | 3589 | 3589 |
| material | titanium | intent | commercial | product_links_to_parent | 1791 | 3582 |
| engineering_concept | breaking_load | intent | brand | general_internal_link | 3435 | 3435 |
| intent | commercial | application | low_friction_rigging | general_internal_link | 3425 | 3425 |
| intent | brand | material | titanium | general_internal_link | 3362 | 3362 |
| engineering_concept | breaking_load | intent | brand | product_links_to_parent | 1635 | 3270 |
| application | sail_handling | intent | brand | product_links_to_parent | 1506 | 3012 |
| engineering_concept | breaking_load | intent | commercial | product_links_to_parent | 1493 | 2986 |
| intent | commercial | application | custom_engineering | general_internal_link | 2939 | 2939 |
| intent | commercial | material | titanium | general_internal_link | 2825 | 2825 |
| intent | brand | intent | technical | general_internal_link | 2774 | 2774 |
| application | sail_handling | intent | commercial | product_links_to_parent | 1382 | 2764 |
| material | titanium | application | low_friction_rigging | general_internal_link | 2662 | 2662 |
| intent | brand | engineering_concept | breaking_load | general_internal_link | 2606 | 2606 |
| engineering_concept | breaking_load | application | low_friction_rigging | general_internal_link | 2438 | 2438 |
| application | low_friction_rigging | intent | brand | general_internal_link | 2424 | 2424 |
| intent | brand | application | sail_handling | general_internal_link | 2389 | 2389 |
| application | sail_handling | intent | brand | general_internal_link | 2358 | 2358 |
| engineering_concept | swl | intent | brand | product_links_to_parent | 1167 | 2334 |
| material | titanium | application | custom_engineering | general_internal_link | 2331 | 2331 |
| application | low_friction_rigging | intent | brand | product_links_to_parent | 1141 | 2282 |
| intent | commercial | intent | technical | general_internal_link | 2213 | 2213 |
| engineering_concept | lightweight | intent | brand | product_links_to_parent | 1082 | 2164 |
| engineering_concept | breaking_load | application | custom_engineering | general_internal_link | 2156 | 2156 |
| engineering_concept | swl | intent | commercial | product_links_to_parent | 1065 | 2130 |
| intent | commercial | engineering_concept | breaking_load | general_internal_link | 2088 | 2088 |
| application | low_friction_rigging | intent | commercial | product_links_to_parent | 1043 | 2086 |
| engineering_concept | high_load | intent | brand | product_links_to_parent | 1027 | 2054 |
| intent | commercial | application | sail_handling | general_internal_link | 2038 | 2038 |
| intent | brand | engineering_concept | marine_hardware | general_internal_link | 2016 | 2016 |
| engineering_concept | lightweight | intent | commercial | product_links_to_parent | 982 | 1964 |
| intent | brand | product_family | powerfurl | general_internal_link | 1946 | 1946 |
| engineering_concept | high_load | intent | commercial | product_links_to_parent | 937 | 1874 |

---

# Interpretation Notes

Entity opportunity types:

- `COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT`: commercial footprint exists but no supporting authority content.
- `COMMERCIAL_ENTITY_NEEDS_PILLAR_PAGE`: many commercial/product pages exist but no clear landing/pillar page.
- `ENTITY_HAS_CONTENT_GAP`: entity appears in the content gap layer.
- `SEARCH_VISIBLE_COMMERCIAL_ENTITY`: entity has visibility and commercial footprint.
- `MONITOR`: no immediate structural issue detected.

Recommended actions:

1. Prioritize product entities with high opportunity scores and no authority content.
2. Build technical guides around applications and engineering concepts, not only product families.
3. Use entity relationships to design internal links and content hubs.
4. Use this layer before generating content briefs or competitor gap reports.
5. Extend `ENTITY_RULES` over time as MORFRAC adds products, applications, materials, and engineering concepts.

---

# Output Files

- Page entity map: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Entity_Relationship_Map\2026-12-28_page_entity_map.csv`
- Entity summary: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Entity_Relationship_Map\2026-12-28_entity_summary.csv`
- Page relationship edges: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Entity_Relationship_Map\2026-12-28_page_relationship_edges.csv`
- Stable page relationship edges: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Entity_Relationship_Map\page_relationship_edges.csv`
- Entity relationship edges: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Entity_Relationship_Map\2026-12-28_entity_relationship_edges.csv`
- Entity opportunities: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Entity_Relationship_Map\2026-12-28_entity_opportunities.csv`

## Related Links

### Concepts
- [[COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT]]
- [[VERY_WEAK]]
- [[HIGH_COMMERCIAL_LOW_AUTHORITY]]
- [[ENTITY_HAS_CONTENT_GAP]]
- [[COMMERCIAL_ENTITY_NEEDS_PILLAR_PAGE]]
- [[SEARCH_VISIBLE_COMMERCIAL_ENTITY]]
- [[AUTHORITY_WITHOUT_COMMERCIAL_CAPTURE]]
- [[ENTITY_RULES]]
