---
type: seo_entity_relationship_report
source_agent: SEO_Agent
created: 2026-12-07
related_findings: []
related_concepts:
  - COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT
  - VERY_WEAK
  - HIGH_COMMERCIAL_LOW_AUTHORITY
  - COMMERCIAL_ENTITY_NEEDS_PILLAR_PAGE
  - ENTITY_HAS_CONTENT_GAP
  - TOPIC_AT_RISK
  - SEARCH_VISIBLE_COMMERCIAL_ENTITY
  - ENTITY_RULES
related_projects: []
related_reports: []
---

# MORFRAC SEO Entity Relationship Map

## Generated

2026-12-07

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

- Crawl file: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Crawls\2026-12-07_site_crawl.csv`
- Semantic pages: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Semantic_Clusters\2026-12-07_semantic_cluster_pages.csv`
- Content gaps: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Content_Gap_Analysis\2026-12-07_content_gap_analysis.csv`
- Topic authority map: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Topic_Authority_Map\2026-12-07_topic_authority_map.csv`
- Contextual link recommendations loaded for future expansion: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Contextual_Links\2026-12-07_contextual_link_recommendations_filtered.csv`

---

# Summary

- Useful pages analyzed: 422
- Page-entity mappings: 3336
- Unique entities: 35
- Page relationship edges: 11116
- Entity relationship edges: 3996
- Entity opportunities: 35

---

# Highest Entity Opportunities

| entity_type | entity_name | entity_opportunity_score | entity_opportunity_type | page_count | product_pages | landing_pages | authority_content_pages | total_impressions | authority_tier | strategic_status | has_content_gap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| engineering_concept | marine_hardware | 86.16 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 19 | 9 | 0 | 0 | 154 |  |  | False |
| application | soft_connection | 80.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 16 | 14 | 0 | 0 | 0 |  |  | False |
| product_family | padeye | 80.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 30 | 18 | 2 | 0 | 0 | VERY_WEAK | HIGH_COMMERCIAL_LOW_AUTHORITY | True |
| product_family | dogbone | 80.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 64 | 48 | 2 | 0 | 0 | VERY_WEAK | HIGH_COMMERCIAL_LOW_AUTHORITY | True |
| product_family | morfring | 80.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 44 | 34 | 2 | 0 | 0 | VERY_WEAK | HIGH_COMMERCIAL_LOW_AUTHORITY | True |
| material | dyneema | 80.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 10 | 10 | 0 | 0 | 0 |  |  | False |
| product_family | mloop | 80.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 10 | 8 | 0 | 0 | 0 |  |  | False |
| material | ptfe | 80.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 24 | 24 | 0 | 0 | 0 |  |  | False |
| intent | commercial | 66.16 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 354 | 266 | 8 | 0 | 154 |  |  | False |
| intent | technical | 61.16 | COMMERCIAL_ENTITY_NEEDS_PILLAR_PAGE | 113 | 51 | 0 | 36 | 154 |  |  | False |
| application | custom_engineering | 61.16 | ENTITY_HAS_CONTENT_GAP | 100 | 40 | 6 | 21 | 154 | VERY_WEAK | TOPIC_AT_RISK | True |
| engineering_concept | low_friction | 60.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 63 | 52 | 2 | 0 | 0 |  |  | False |
| product_family | shackle | 60.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 28 | 20 | 2 | 0 | 0 | MODERATE | HIGH_COMMERCIAL_LOW_AUTHORITY | False |
| application | rope_management | 55.0 | COMMERCIAL_ENTITY_NEEDS_PILLAR_PAGE | 117 | 102 | 0 | 4 | 0 |  |  | False |
| product_family | powerfurl | 55.0 | ENTITY_HAS_CONTENT_GAP | 102 | 72 | 2 | 3 | 0 | VERY_WEAK | HIGH_COMMERCIAL_LOW_AUTHORITY | True |
| engineering_concept | cnc_machining | 55.0 | COMMERCIAL_ENTITY_NEEDS_PILLAR_PAGE | 22 | 19 | 0 | 3 | 0 |  |  | False |
| product_family | morfblock | 55.0 | ENTITY_HAS_CONTENT_GAP | 97 | 76 | 2 | 4 | 0 | VERY_WEAK | HIGH_COMMERCIAL_LOW_AUTHORITY | True |
| product_family | hoistlock | 45.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 4 | 4 | 0 | 0 | 0 |  |  | False |
| product_family | mreel | 45.0 | COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT | 6 | 4 | 0 | 0 | 0 |  |  | False |
| application | low_friction_rigging | 41.16 | SEARCH_VISIBLE_COMMERCIAL_ENTITY | 178 | 127 | 2 | 11 | 154 |  |  | False |
| application | sail_handling | 41.16 | SEARCH_VISIBLE_COMMERCIAL_ENTITY | 195 | 171 | 3 | 4 | 154 |  |  | False |
| intent | brand | 41.16 | SEARCH_VISIBLE_COMMERCIAL_ENTITY | 408 | 255 | 12 | 36 | 154 |  |  | False |
| material | titanium | 41.16 | SEARCH_VISIBLE_COMMERCIAL_ENTITY | 282 | 221 | 9 | 14 | 154 |  |  | False |
| application | furling_systems | 35.0 | MONITOR | 74 | 62 | 2 | 1 | 0 |  |  | False |
| engineering_concept | breaking_load | 35.0 | MONITOR | 250 | 181 | 6 | 36 | 0 |  |  | False |

---

# Entity Summary

| entity_type | entity_name | page_count | product_pages | category_pages | landing_pages | authority_content_pages | total_impressions | total_clicks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| application | sail_handling | 195 | 171 | 5 | 3 | 4 | 154.0 | 34.0 |
| application | low_friction_rigging | 178 | 127 | 5 | 2 | 11 | 154.0 | 34.0 |
| application | rope_management | 117 | 102 | 3 | 0 | 4 | 0.0 | 0.0 |
| application | sheet_handling | 106 | 79 | 13 | 2 | 4 | 0.0 | 0.0 |
| application | custom_engineering | 100 | 40 | 2 | 6 | 21 | 154.0 | 34.0 |
| application | deck_attachment | 80 | 65 | 4 | 2 | 1 | 0.0 | 0.0 |
| application | furling_systems | 74 | 62 | 1 | 2 | 1 | 0.0 | 0.0 |
| application | soft_connection | 16 | 14 | 2 | 0 | 0 | 0.0 | 0.0 |
| engineering_concept | breaking_load | 250 | 181 | 13 | 6 | 36 | 0.0 | 0.0 |
| engineering_concept | swl | 140 | 135 | 0 | 1 | 4 | 0.0 | 0.0 |
| engineering_concept | lightweight | 133 | 127 | 3 | 2 | 1 | 0.0 | 0.0 |
| engineering_concept | high_load | 123 | 119 | 0 | 1 | 1 | 0.0 | 0.0 |
| engineering_concept | low_friction | 63 | 52 | 3 | 2 | 0 | 0.0 | 0.0 |
| engineering_concept | customizable | 55 | 25 | 2 | 6 | 14 | 0.0 | 0.0 |
| engineering_concept | cnc_machining | 22 | 19 | 0 | 0 | 3 | 0.0 | 0.0 |
| engineering_concept | marine_hardware | 19 | 9 | 0 | 0 | 0 | 154.0 | 34.0 |
| intent | brand | 408 | 255 | 63 | 12 | 36 | 154.0 | 34.0 |
| intent | commercial | 354 | 266 | 63 | 8 | 0 | 154.0 | 34.0 |
| intent | technical | 113 | 51 | 0 | 0 | 36 | 154.0 | 34.0 |
| intent | support | 2 | 0 | 2 | 0 | 0 | 0.0 | 0.0 |
| material | titanium | 282 | 221 | 10 | 9 | 14 | 154.0 | 34.0 |
| material | aluminium | 79 | 69 | 0 | 6 | 4 | 0.0 | 0.0 |
| material | ptfe | 24 | 24 | 0 | 0 | 0 | 0.0 | 0.0 |
| material | dyneema | 10 | 10 | 0 | 0 | 0 | 0.0 | 0.0 |
| material | stainless_steel | 6 | 0 | 0 | 2 | 4 | 0.0 | 0.0 |
| material | carbon | 2 | 0 | 0 | 0 | 2 | 0.0 | 0.0 |
| product_family | powerfurl | 102 | 72 | 17 | 2 | 3 | 0.0 | 0.0 |
| product_family | morfblock | 97 | 76 | 13 | 2 | 4 | 0.0 | 0.0 |
| product_family | dogbone | 64 | 48 | 6 | 2 | 0 | 0.0 | 0.0 |
| product_family | morfring | 44 | 34 | 2 | 2 | 0 | 0.0 | 0.0 |
| product_family | padeye | 30 | 18 | 2 | 2 | 0 | 0.0 | 0.0 |
| product_family | shackle | 28 | 20 | 4 | 2 | 0 | 0.0 | 0.0 |
| product_family | mloop | 10 | 8 | 2 | 0 | 0 | 0.0 | 0.0 |
| product_family | mreel | 6 | 4 | 2 | 0 | 0 | 0.0 | 0.0 |
| product_family | hoistlock | 4 | 4 | 0 | 0 | 0 | 0.0 | 0.0 |

---

# Strongest Entity Relationships

| source_entity_type | source_entity_name | target_entity_type | target_entity_name | relationship_type | relationship_count | total_relationship_weight |
| --- | --- | --- | --- | --- | --- | --- |
| intent | commercial | intent | brand | general_internal_link | 6103 | 6103 |
| intent | commercial | intent | brand | product_links_to_parent | 2376 | 4752 |
| intent | brand | intent | commercial | product_links_to_parent | 2061 | 4122 |
| intent | brand | intent | commercial | general_internal_link | 4105 | 4105 |
| intent | brand | application | low_friction_rigging | general_internal_link | 4061 | 4061 |
| material | titanium | intent | brand | product_links_to_parent | 1991 | 3982 |
| intent | brand | application | custom_engineering | general_internal_link | 3643 | 3643 |
| material | titanium | intent | commercial | product_links_to_parent | 1811 | 3622 |
| material | titanium | intent | brand | general_internal_link | 3609 | 3609 |
| intent | commercial | application | low_friction_rigging | general_internal_link | 3434 | 3434 |
| engineering_concept | breaking_load | intent | brand | general_internal_link | 3415 | 3415 |
| intent | brand | material | titanium | general_internal_link | 3368 | 3368 |
| engineering_concept | breaking_load | intent | brand | product_links_to_parent | 1627 | 3254 |
| application | sail_handling | intent | brand | product_links_to_parent | 1523 | 3046 |
| engineering_concept | breaking_load | intent | commercial | product_links_to_parent | 1483 | 2966 |
| intent | commercial | application | custom_engineering | general_internal_link | 2948 | 2948 |
| intent | commercial | material | titanium | general_internal_link | 2831 | 2831 |
| application | sail_handling | intent | commercial | product_links_to_parent | 1395 | 2790 |
| intent | brand | intent | technical | general_internal_link | 2780 | 2780 |
| material | titanium | application | low_friction_rigging | general_internal_link | 2680 | 2680 |
| intent | brand | engineering_concept | breaking_load | general_internal_link | 2610 | 2610 |
| application | low_friction_rigging | intent | brand | general_internal_link | 2424 | 2424 |
| engineering_concept | breaking_load | application | low_friction_rigging | general_internal_link | 2420 | 2420 |
| intent | brand | application | sail_handling | general_internal_link | 2394 | 2394 |
| application | sail_handling | intent | brand | general_internal_link | 2368 | 2368 |
| material | titanium | application | custom_engineering | general_internal_link | 2347 | 2347 |
| engineering_concept | swl | intent | brand | product_links_to_parent | 1153 | 2306 |
| application | low_friction_rigging | intent | brand | product_links_to_parent | 1147 | 2294 |
| intent | commercial | intent | technical | general_internal_link | 2219 | 2219 |
| engineering_concept | lightweight | intent | brand | product_links_to_parent | 1107 | 2214 |
| engineering_concept | breaking_load | application | custom_engineering | general_internal_link | 2143 | 2143 |
| engineering_concept | swl | intent | commercial | product_links_to_parent | 1051 | 2102 |
| application | low_friction_rigging | intent | commercial | product_links_to_parent | 1047 | 2094 |
| intent | commercial | engineering_concept | breaking_load | general_internal_link | 2092 | 2092 |
| engineering_concept | high_load | intent | brand | product_links_to_parent | 1027 | 2054 |
| intent | commercial | application | sail_handling | general_internal_link | 2043 | 2043 |
| intent | brand | engineering_concept | marine_hardware | general_internal_link | 2021 | 2021 |
| engineering_concept | lightweight | intent | commercial | product_links_to_parent | 1005 | 2010 |
| intent | brand | product_family | powerfurl | general_internal_link | 1949 | 1949 |
| application | rope_management | intent | brand | product_links_to_parent | 942 | 1884 |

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

- Page entity map: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Entity_Relationship_Map\2026-12-07_page_entity_map.csv`
- Entity summary: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Entity_Relationship_Map\2026-12-07_entity_summary.csv`
- Page relationship edges: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Entity_Relationship_Map\2026-12-07_page_relationship_edges.csv`
- Stable page relationship edges: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Entity_Relationship_Map\page_relationship_edges.csv`
- Entity relationship edges: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Entity_Relationship_Map\2026-12-07_entity_relationship_edges.csv`
- Entity opportunities: `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\06_MARKETING\SEO_Agent\Entity_Relationship_Map\2026-12-07_entity_opportunities.csv`

## Related Links

### Concepts
- [[COMMERCIAL_ENTITY_NEEDS_AUTHORITY_CONTENT]]
- [[VERY_WEAK]]
- [[HIGH_COMMERCIAL_LOW_AUTHORITY]]
- [[COMMERCIAL_ENTITY_NEEDS_PILLAR_PAGE]]
- [[ENTITY_HAS_CONTENT_GAP]]
- [[TOPIC_AT_RISK]]
- [[SEARCH_VISIBLE_COMMERCIAL_ENTITY]]
- [[ENTITY_RULES]]
