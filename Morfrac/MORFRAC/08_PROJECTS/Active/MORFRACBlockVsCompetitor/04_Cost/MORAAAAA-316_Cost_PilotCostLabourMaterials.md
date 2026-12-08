---
type: cost_report
source_agent: Project_Costing_Analyst
created: 2026-12-08
audience: internal
status: draft
as_of: 2026-12-08
estimate_maturity: preliminary
currency: EUR
tax_basis: not supplied; VAT is outside this synthetic scenario
paperclip_issue_identifier: MORAAAAA-316
paperclip_issue_id: a4ccd650-aa11-478d-b038-f3af98442ca0
related_findings: []
related_concepts:
  - costing
  - synthetic_scenario
related_projects:
  - MORFRACBlockVsCompetitor
related_reports: []
---

# Pilot cost / labour & materials

## Objective and scope

Internal setup-validation pilot using only the supplied synthetic inputs. It is a preliminary cost estimate and internal price scenario; it is not a real project estimate, controlled rate, supplier quotation, approved selling price, quotation, purchase, or client commitment.

Included: supplied labour, materials, external service, stated overhead, and stated contingency.  
Excluded from this synthetic scenario: VAT, freight, duty, currency conversion, and any other real-world charges not supplied. Their absence from this scenario is not verification that they are zero.

## Evidence and maturity

- Estimate class: preliminary synthetic scenario.
- Currency: EUR.
- Input source: Paperclip issue MORAAAAA-316, task UUID a4ccd650-aa11-478d-b038-f3af98442ca0.
- All values below are supplied synthetic assumptions, not MORFRAC-controlled rates, actuals, supplier quotations, or master data.
- No external research or business-record validation was performed.

## Cost estimate

| Cost item | Quantity / rate basis | Calculation | Estimated cost (EUR) |
|---|---|---:|---:|
| Labour | 12.5 h at EUR 48.00/h | 12.5 × 48.00 | 600.00 |
| Materials | 3 items at EUR 125.50/item | 3 × 125.50 | 376.50 |
| External service | supplied allowance | supplied | 180.00 |
| Base direct cost | labour + materials + external service | 600.00 + 376.50 + 180.00 | 1,156.50 |
| Overhead | 10% of labour cost only | 10% × 600.00 | 60.00 |
| Contingency | 8% of base direct cost plus stated overhead | 8% × (1,156.50 + 60.00) | 97.32 |
| Total estimated cost | base direct cost + overhead + contingency | 1,156.50 + 60.00 + 97.32 | **1,313.82** |

Calculations retain the supplied precision; displayed EUR amounts are rounded to two decimals. No other overhead is included.

## Internal price scenario — no commercial approval

- Target gross margin: 25.00%.
- Price scenario: EUR 1,313.82 / (1 - 0.25) = **EUR 1,751.76**.
- Gross margin value: EUR 1,751.76 - EUR 1,313.82 = **EUR 437.94**.
- Gross margin: **25.00%**.
- Equivalent markup: EUR 437.94 / EUR 1,313.82 = **33.33%** (recurring).

This scenario is not an approved selling price, discount, quotation, or client commitment.

## Assumptions, limitations, and future evidence

The supplied values are synthetic. Independent validation against MORFRAC supplier, pricing, or costing records is not authorised by this assignment because no business-source file/folder declaration or database extract was supplied. Future current-rate validation would require authorised access to the relevant controlled record or extract, including the labour-rate type and effective date, and a current supplier or pricing record with identity, scope/part, quantity, currency, tax basis, validity, inclusions/exclusions, and freight/duty basis.

## Specialist-routing reference

- For standard engineering inputs on a named project, use `request_review` with the exact project name and topic `engineering_inputs`. It carries only the named project and fixed minimal request category; it carries no custom brief, confidential material, or source-access authority.
- For a custom CAD work package requiring a detailed drawing brief, return the precise requirement to the originating coordinator through the existing result/callback workflow. The coordinator's authorised briefing/dispatch workflow must carry the detailed brief, facts, outputs, constraints, return requirements, and any explicit source access. This routing grants none.

No specialist follow-up was initiated for this pilot.

## Related Links

- [[MORAAAAA-316]]
- [[MORFRACBlockVsCompetitor]]
