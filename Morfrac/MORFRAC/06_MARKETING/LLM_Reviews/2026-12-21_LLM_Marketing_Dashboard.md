---
type: llm_marketing_dashboard
source_agent: Marketing
created: 2026-12-21
related_findings: []
related_concepts: []
related_projects:
  - GA4
related_reports: []
---

# Latest LLM Marketing Review Dashboard

Generated: 2026-12-21

Source review: [[2026-12-21_LLM_Marketing_Review]]

```dashboard
title: LLM Review Overview
rows:
  - columns:
      - width: 3
        widget:
          type: stat
          label: 7-day sessions
          value: "-5.5%"
          trend: "-5.5% risk"
          icon: activity
      - width: 3
        widget:
          type: stat
          label: 28-day sessions
          value: "-28.1%"
          trend: "-28.1% risk"
          icon: line-chart
      - width: 3
        widget:
          type: stat
          label: Organic clicks
          value: "-55.0%"
          trend: "-55% risk"
          icon: mouse-pointer-click
      - width: 3
        widget:
          type: stat
          label: Organic CTR
          value: "-48.0%"
          trend: "-48% risk"
          icon: gauge
  - columns:
      - width: 4
        widget:
          type: stat
          label: Impressions
          value: "-13.5%"
          trend: "-13.5% risk"
          icon: eye
      - width: 4
        widget:
          type: stat
          label: Position change
          value: "2.56"
          trend: "+2.56 risk"
          icon: move-vertical
      - width: 4
        widget:
          type: markdown
          content: "### Detected Topics\ndogbone, dogbones, furling, mreel, pad eye, rigging"
  - columns:
      - width: 6
        widget:
          type: link
          target: "[[2026-12-21_LLM_Marketing_Review]]"
          description: Full generated LLM review
      - width: 6
        widget:
          type: link
          target: "[[Latest_Marketing_Dashboard]]"
          description: Marketing KPI dashboard
```

> [!summary] Executive Summary
> MORFRAC has experienced a significant decline in organic search performance and overall traffic over the past month. Key metrics show a 28.1% drop in 28-day sessions, a 55.0% decrease in organic clicks, and a 48.0% reduction in organic CTR. SEO trends indicate that dogbone and mreel-related queries are gaining visibility, presenting both risks and opportunities. The overall priority is high due to the critical nature of these changes.

> [!danger] Key Risks
> 1. **Traffic Drop**: A 28.1% decline in 28-day sessions signals a significant decrease in overall traffic, potentially impacting brand awareness and customer acquisition.
> 2. **CTR Deterioration**: A 48.0% drop in organic CTR indicates a decline in click-through rates, which can affect visibility and organic traffic.
> 3. **Ranking Losses**: The position change of 2.56 suggests a slight increase in rankings, but overall, the decline in CTR and clicks raises concerns about organic visibility.
> 4. **Dependency on Branded Traffic**: MORFRAC is heavily reliant on branded search terms, with a 172.8% increase in branded sessions, indicating a potential vulnerability if branded terms perform poorly.

> [!success] Key Opportunities
> 1. **Low CTR + High Impressions**: Opportunities exist to optimize queries with high impressions but low CTR, such as dogbone-related terms.
> 2. **Ranking Opportunities**: Expanding content around rising search topics like dogbone and mreel can improve visibility and rankings.
> 3. **Growing Topics**: Utilizing dogbone and mreel-related searches to drive traffic and engagement.
> 4. **Strong Performing Pages**: Leveraging top-performing pages, such as those related to mreel, to enhance SEO strategies and content optimization.

> [!todo] Strategic Priorities
> 1. **High Priority**
>    - **Investigate Major Traffic and SEO Drops**: Immediate investigation into the causes of the significant traffic and SEO drops.
>    - **Optimize Low CTR Queries**: Focus on improving the CTR for high-impression queries such as dogbone.
>    - **Expand Content on Rising Topics**: Develop and optimize content around dogbone and mreel to capitalize on growing search interest.
> 2. **Medium Priority**
>    - **Strengthen Non-Branded SEO Visibility**: Enhance non-branded SEO efforts to reduce dependency on branded traffic.
>    - **Validate Changes and Correlate with External Factors**: Review potential correlations between website changes, indexing, campaigns, and external market factors.
> 3. **Low Priority**
>    - **Continue Monitoring Trends**: Maintain the current monitoring and reporting processes to ensure continuous improvement.

> [!tip] Recommended Actions
> ### High Priority
> 
> 1. **Action**: Investigate Major Traffic and SEO Drops
>    - **Reason**: Critical decline in organic search performance.
>    - **Expected Impact**: Immediate resolution of underlying issues to stabilize traffic and SEO.
>    - **Priority**: High
> 
> 2. **Action**: Optimize Low CTR Queries
>    - **Reason**: High-impression queries with low CTR can be optimized to improve click-through rates.
>    - **Expected Impact**: Improved user engagement and organic traffic.
>    - **Priority**: High
> 
> 3. **Action**: Expand Content on Rising Topics
>    - **Reason**: Leverage growing search interest in dogbone and mreel.
>    - **Expected Impact**: Increased organic traffic and brand visibility.
>    - **Priority**: High
> 
> ### Medium Priority
> 
> 1. **Action**: Strengthen Non-Branded SEO Visibility
>    - **Reason**: Reduce dependency on branded traffic.
>    - **Expected Impact**: Diversify traffic sources and enhance overall SEO performance.
>    - **Priority**: Medium
> 
> 2. **Action**: Validate Changes and Correlate with External Factors
>    - **Reason**: Ensure changes are correlated with website updates, indexing, and external market factors.
>    - **Expected Impact**: Accurate understanding of performance drivers.
>    - **Priority**: Medium
> 
> ### Low Priority
> 
> 1. **Action**: Continue Monitoring Trends
>    - **Reason**: Maintain current reporting processes.
>    - **Expected Impact**: Continuous improvement and optimization.
>    - **Priority**: Low

> [!quote] Final Assessment
> Overall: **Negative**
> 
> The significant declines in organic search performance and overall traffic indicate a negative trend. The critical nature of these changes, along with the dependency on branded traffic, necessitates urgent attention and strategic interventions to mitigate risks and capitalize on opportunities.

## Review Inputs

| Source | File |
| --- | --- |
| GA4 report | [[2026-12-21_Weekly_Marketing_Report]] |
| SEO report | [[2026-12-21_SEO_Query_Analysis]] |
| Marketing review | [[2026-12-21_Marketing_Review]] |
| Full LLM review | [[2026-12-21_LLM_Marketing_Review]] |

## LLM Review History

```dataview
TABLE created AS "Created", source_agent AS "Agent", related_reports AS "Inputs"
FROM "06_MARKETING/LLM_Reviews"
WHERE type = "llm_marketing_review"
SORT created DESC
LIMIT 10
```

## Related Links

### Projects
- [[GA4]]
