---
type: strategy_validation_portfolio
source_agent: Company_Strategy_Growth_Agent
created: 2026-12-20
audience: internal
confidentiality: internal_working_analysis
status: DRAFT_INTERNAL_REVIEW
project_name: Market evaluation for new product
project_revision: v03-phase2
issue_id: MORAAAAA-558
related_findings:
  - "MORAAAAA-555 Phase 1 competitor-led reset"
related_concepts:
  - "furler condition/compatibility decision package"
  - "single-line reefing routing retrofit"
  - "owner-serviceable furler condition/line-routing aid"
related_projects:
  - "Market evaluation for new product"
related_reports:
  - "05_BUSINESS/Market_Intelligence/Reviews/MORAAAAA-555_v02_Final_Phase_1_Synthesis.md"
data_classification: MANAGEMENT_ESTIMATE
controlling_state: GROWTH_SCENARIO_INPUTS_REQUIRED
---

# Commercial validation portfolio — Phase 2 reconciliation

## Purpose and controlling decision

**Controlling state:** `GROWTH_SCENARIO_INPUTS_REQUIRED`.

This is an internal validation-only reconciliation. No commercial finalist, product-development authorisation, price, margin, grant claim, external contact, spend, or release is supported.

The next decision is whether to authorise the minimum internal/specialist validation evidence below for the three retained candidates. Until then, all candidate economics, demand conversion, price/WTP, volume, margin, IP freedom and feasibility remain `UNKNOWN`.

## Evidence, scope and scoring control

**Verified evidence used**

- Direct child Phase 1 result, MORAAAAA-555 comment `f5ff2cd3-a0b8-440d-b3de-02a6808935d1`, SHA-256 `508e3976cdea7519e80713f42bf9310171570a823d45e0ee8324d92efe733ba1`.
- Phase 1 saved synthesis: `05_BUSINESS/Market_Intelligence/Reviews/MORAAAAA-555_v02_Final_Phase_1_Synthesis.md`, SHA-256 `964e18c3f5a248118f26901db71f76f1dfa7de27ab9b60925f044e2a8d1a3249`.

**Known evidence facts**

- Standard furlers, winches, clutches, blocks, fairleads and generic service kits are crowded/commoditised.
- Public evidence supports friction in retrofit/service diagnosis, but not verified demand, WTP, price, volume, margin, IP freedom or Engineering feasibility.
- Facnor FD 210 covers the narrow anti-override mechanism; Seldén offers manual-to-powered conversion.
- High-load/deck and all other load-bearing work require Engineering scope definition before any development assessment.

**Scoring rule applied**

The current task runtime controls the score model: commercial potential/demand 25%, MORFRAC/customer fit 20%, differentiation 15%, repeatable economics 15%, mechanical innovation/IP 10%, 12-month feasibility 10%, grant fit 5%. Scores use 0 for documented poor fit, 3 for credible but limited support, 5 for strong evidence and `null` for unknowns. A weighted total is intentionally not calculated where material inputs are null.

The issue narrative also quotes a prior 30/20/15/15/10/5/5 v03 weighting. This record uses the current runtime 25/20/15/15/10/10/5 model; reconcile the versioned weight reference before comparing this portfolio with a scorecard using the prior model.

## Retained validation candidates (maximum three)

| ID | Candidate / classification | Buyer / user and recurring problem | Paid alternative / channel | MORFRAC right to win and repeatability | Competition / evidence gap | Score vector (D/Fit/Diff/Econ/IP/12m/Grant) |
| --- | --- | --- | --- | --- | --- | --- |
| V1 | Furler condition/compatibility decision package — **service/diagnostic offer** | Buyer: rigger/refit yard; user: technician or owner advised by yard. Recurring problem: uncertainty in condition/compatibility and line-routing during retrofit/service diagnosis. | Current alternative is technician judgement, OEM/distributor advice or rework; payment behaviour is unverified. Route, if validated: installer/refit-yard-led diagnostic sale. | Potential fit only: uses a decision workflow rather than crowded generic hardware. Repeatability is plausible only if inspection criteria, compatibility rules and output format can be standardised. | No verified buyer interview, paid alternative price, WTP, conversion, sales capability, cost-to-serve, margin, IP/FTO or technical validation. | **3/null/null/null/null/null/null** |
| V2 | Standardisable single-line reefing routing retrofit — **bespoke engineering at screening; potential repeatable retrofit package only after standardisation** | Buyer: refit yard or owner through rigger; user: crew. Recurring problem: routing/handling friction in existing single-line reefing arrangements. | Current alternative is bespoke rigging redesign, OEM parts or leaving the arrangement unchanged; price/WTP and installed base are unverified. Route, if validated: rigger/refit installation channel. | Potentially repeatable only across defined boat/rig envelopes; no evidence yet that MORFRAC has the design, installation or sales advantage. | No specific mechanism/customer comparison, load-path definition, engineering feasibility, installed cost, unit volume, margin, IP/FTO or 12-month demonstrator evidence. | **3/null/null/null/null/null/null** |
| V3 | Non-structural owner-serviceable furler condition/line-routing aid — **repeatable product concept at screening** | Buyer/user: owner, possibly sold through rigger/refit yard. Recurring problem: basic condition/line-routing checks without an avoidable yard visit. | Current alternative is a rigger visit, OEM documentation or informal self-diagnosis; no evidence that users would pay for an aid. Route, if validated: installer/distributor or direct owner route, to be tested. | Potential right to win only if strictly non-structural, compatibility-led and demonstrably simpler than existing OEM information. Repeatability depends on cross-model compatibility and safe user instructions. | Generic accessories are crowded; no verified differentiator, demand, WTP, unit cost, volume, margin, product-safety/Engineering boundary, IP/FTO or sales-channel evidence. | **3/null/null/null/null/null/null** |

**Interpretation:** the demand score of 3 records only limited support for a recurring friction, not validated market demand or revenue potential. Every null blocks commercial qualification. No average, rank or finalist status may be inferred from this table.

## Dispositions

| Item | Disposition | Reason |
| --- | --- | --- |
| V1, V2, V3 | HOLD — validation only | Each has a specific problem hypothesis but lacks verified demand and viable economics; V2 also lacks Engineering confirmation. |
| High-load deck-hardware interface/reinforcement package | HOLD — route to Engineering before any commercial selection | Load-path/structural scope and feasible mechanism are unverified; it is bespoke engineering at this stage, not a repeatable product claim. |
| Anti-override hardware | REJECT | The narrow mechanism is already addressed by Facnor FD 210; no differentiated unmet mechanism has been evidenced. |
| Manual-to-powered furler conversion | REJECT | Seldén already offers the conversion; no distinct mechanism/customer gap is evidenced. |
| Generic corrosion/winch-service accessories; standard furlers, winches, clutches, blocks, fairleads and service kits | REJECT / historical no-go | Phase 1 finds these crowded or commoditised. |
| I1/fluid-path variants and prior seven concepts | HISTORICAL NO-GO | Retained as rejected history; not replenished or re-scored. |

## Minimum validation evidence and kill criteria

| Candidate | Minimum evidence before Costing / I+D / Grants | Kill criteria |
| --- | --- | --- |
| V1 | Documented rigger/refit-yard interviews or equivalent authorised demand evidence; re-scope/diagnostic incidence; a paid-alternative price; testable WTP; defined standard workflow; bottom-up delivery hours and verified internal rates. | No repeatable paid problem, no channel willingness to carry it, or contribution economics fail once delivery time is costed. |
| V2 | Engineering definition of non-structural versus load-path boundary; one specific mechanism/customer comparison; compatible boat/rig envelope; installer evidence; preliminary load/installation feasibility; bottom-up demonstrator hours and verified rates. | Requires bespoke engineering for each case, crosses load-path scope without viable solution, or cannot demonstrate a safe repeatable installation in 12 months. |
| V3 | Engineering confirmation of non-structural/safe-use boundary; compatibility mapping; owner/rigger demand and WTP test; comparison with OEM information; preliminary unit/BOM/assembly assumptions from Costing; channel test. | No paid user advantage over OEM documentation/rigger visit, safety cannot be bounded, or unit economics/channel margin cannot be made viable. |

**Grant screen:** `null` for all candidates. Before Grants review, each retained candidate needs a credible 12-month demonstrator and bottom-up in-house employee engineering hours multiplied by verified internal eligible rates of at least EUR 50,000. Outside consultants and non-labour are excluded. With no verified rate, the break-even eligible engineering hours are **EUR 50,000 / verified eligible hourly rate**; no rate or eligibility assertion is made here.

## Required specialist sequence

1. **Engineering:** V2 load-path boundary and V3 non-structural/safe-use boundary; mechanism feasibility and demonstrator envelope.
2. **Costing:** only after a candidate has evidence of a paid problem; estimate using defined scope, bottom-up hours and controlled rates/price inputs.
3. **I+D Documentation:** only after Engineering identifies a credible 12-month demonstrator; record employee-only hours and evidence plan.
4. **Grants:** only after eligible in-house labour hours/rates support the EUR 50,000 threshold and the commercial gate remains positive.

## Assumptions and open questions

- The retained classifications are screening hypotheses, not verified MORFRAC capability or sales-channel claims.
- No current company actuals, prices, cost rates, supplier data, customer data, Odoo export or approved financial summary was supplied; no financial KPI or funding conclusion is made.
- No external communication is drafted or authorised. Audience is the authorised MORFRAC internal team only.

## Recommendation

Do not select a commercial finalist. Preserve V1–V3 as a three-item validation portfolio and retain the documented rejections. If the minimum evidence cannot be produced, close the portfolio as a supported shortfall rather than replenishing with generic marine hardware.

## Related Links

- [[05_BUSINESS/Market_Intelligence/Reviews/MORAAAAA-555_v02_Final_Phase_1_Synthesis]]
- [[MORAAAAA-555]]
