---
type: strategy_review
source_agent: Company_Strategy_Growth_Agent
created: 2026-12-20
audience: internal
confidentiality: internal
status: working_analysis
project_name: Market evaluation for new product
project_revision: v01
record_version: v01
related_findings:
  - Phase 1 market discovery shortlist
  - Phase 1 engineering opportunity screen
  - Phase 1 Spanish/EU grant-fit framework
related_concepts:
  - controlled marine cleaning and capture
  - active mooring interface
  - battery containment
  - lifting attachments
related_projects:
  - Market evaluation for new product
related_reports:
  - MORAAAAA-524
  - MORAAAAA-525
  - MORAAAAA-526
---

# Strategic portfolio reconciliation and top-three recommendation

**Controlling state:** MANAGEMENT_SITUATION_DRAFT / GROWTH_SCENARIO_INPUTS_REQUIRED.  
**Decision required:** no build, spend, application, price, commitment or release decision is requested. This review recommends the order and gates for internal Phase 2 validation only.

## Purpose, scope and evidence quality

This is an internal, working portfolio decision for the v01 “Market evaluation for new product” workplan. It evaluates genuinely new MORFRAC-aligned development directions against the stated objective: a grant-innovation-capable demonstrator within 12 months and at least EUR 50,000 of employee engineering resources.

The EUR 50,000 threshold is **not evidenced as met**: employee rates and eligible-cost treatment are unavailable. It is not evidence of a programme total-project minimum. No actuals, forecasts, prices, margins, demand, willingness to pay, customer commitment, certification, eligibility, award, production readiness or MORFRAC electronics/software capability are asserted.

| Evidence class | Source | Use in this review | Material limitation |
| --- | --- | --- | --- |
| MANAGEMENT_ESTIMATE / validation priority | MORAAAAA-524, comment 6d710bca-d0b4-42ed-931a-a54876173716, SHA-256 4a9bc3316664dc91b715fdd40db278c112473ceade149b54a3f623d5c5942787 | Five market-shortlisted platforms and comparative Phase 1 scores | Rankings are not demand proof |
| MANAGEMENT_ESTIMATE / engineering screen | MORAAAAA-525, comment 55021140-d8ca-4236-b04a-6bc6a58d844f, SHA-256 9761dac50572557769b6862fd4e92a8e98304febe8580a88b910c3e99f268838 | Four non-production demonstrator pathways and effort ranges | Conditional planning screen; not a design, safety, certification or release pass |
| EXTERNAL_BENCHMARK / grant framework | MORAAAAA-526, comment a63911b7-feaa-45f1-b7ff-c6f2fbd70df4, SHA-256 9b1be2371c70c3244163f56ca0eafef641addbf6884b3ae9f1576aa60f627932 | Funding-route constraints and R&D narrative gates | No eligibility, cost eligibility, co-finance capacity or award conclusion |

The frozen v01 existing-development exclusions remain excluded. Market and engineering labels are mapped only where their stated functional boundaries plausibly overlap; a mapping is not technical confirmation.

## Reconciled opportunity map

| Market platform / Phase 1 score | Engineering archetype | Reconciliation | Portfolio treatment |
| --- | --- | --- | --- |
| Captured in-water-cleaning/niche-area tooling / 24 of 35 | Hull inspection and controlled-cleaning crawler; modular marine water treatment and capture platform | Strongest functional overlap, but crawler and capture platform remain separate engineering boundaries until architecture is defined | Primary |
| Modular mooring energy-management node / 19 of 35 | Active energy-absorbing mooring interface | Adjacent rather than identical: mechanical energy absorption is screened; an energy-management node would add unproven electrical/software scope | Secondary |
| Battery thermal-runaway containment/vent-routing / 25 of 35 | None | High market validation priority but no matched engineering archetype or one-year effort screen | Hold |
| Inspection-ready modular lifting attachments / 25 of 35 | None | High market validation priority but no matched engineering archetype; safety/class and load definition unresolved | Hold |
| Chain-locker wash/debris-management / 22 of 35 | None | Bounded-fit market screen exists; no matched engineering archetype | Reject from current Phase 2 build queue |
| Deployable electric auxiliary manoeuvring pod | Engineering-only archetype | No Phase 1 market shortlist match; adds unverified electric propulsion/electronics capability | Reject from current Phase 2 build queue |

## Recommended portfolio

### 1. Primary — controlled marine cleaning and capture demonstrator

**Definition.** A bounded demonstrator that connects the engineering-screened controlled-cleaning/crawler and marine water capture concepts only after a systems-boundary review. The first decision is whether these should remain separate demonstrators rather than an integrated system.

**Why first.** It is the only direction with a substantial market-platform overlap and two distinct engineering paths. The buyer/adoption hypothesis is B2B operator or service-provider use to address controlled cleaning and capture workflow; it is a hypothesis, not evidence of buyer demand or willingness to pay. Differentiation must be tested against the frozen novelty baseline and incumbent approaches, not assumed.

**12-month / resource basis.** The engineering screen shows conditional non-production demonstrator sequences within 12 months for crawler (1,280 / 1,780 / 2,500 h) and water treatment/capture (1,430 / 2,070 / 2,970 h), low/expected/high. These estimates do not confirm an integrated solution, employee-rate value, prototype manufacture, test access, certification or release.

**Grant narrative.** Potentially stronger than an incremental mechanical adaptation if a truthful, measurable R&D uncertainty and environmental-impact case survives the R&D-versus-incremental-design gate. CDTI I+D is the first detailed Spanish route to test; no eligibility conclusion is made.

**Major risks.** System boundary inflation; test-site and representative water-stream access; capture performance and disposal responsibility; operating safety; certification/class pathway; redesign loops; and untested adoption economics.

**Phase 2 validation tests and gates.**
1. *Architecture gate:* CTO/Engineering defines one bounded function, interfaces, excluded features, target vessel/use case and measurable demonstrator acceptance metric. Stop integration if this requires unverified electronics/software or an unbounded treatment system.
2. *Problem/adoption gate:* authorised desk/market validation establishes named buyer roles, present workflow, incumbent/alternative approach and a falsifiable paid-demonstrator hypothesis. No price or customer interest is to be claimed before evidence.
3. *Novelty and R&D gate:* Product/Engineering records the distinction from frozen v01 themes and a material technical uncertainty; reject if it is incremental packaging of known practice.
4. *Grant-fit gate:* Funding, Accounting and Legal validate R&D character, eligible cost treatment, total-budget logic, co-financing capacity and route-specific prerequisites before any application work.
5. *Demonstrator gate:* Engineering confirms test access, representative conditions, safety review and capacity; no build proceeds from this strategy review.

### 2. Secondary — active energy-absorbing mooring interface

**Definition.** A mechanical active/energy-absorbing mooring interface. It must not be presented as the market “energy-management node” unless a separate capability and architecture screen supports that expansion.

**Why second.** It is a technically bounded engineering archetype with a conditional 12-month non-production route (1,220 / 1,740 / 2,480 h). It offers capability adjacency through mechanical integration, while avoiding an unsupported assumption of electronics or software capability. The buyer/adoption hypothesis is B2B vessel, marina or equipment-service use where variable mooring loads/workflow are material; this remains unvalidated.

**Grant narrative.** A credible narrative is possible only if the project identifies a measurable uncertainty beyond incremental design and a defensible environmental, safety or operational benefit. It is not presently proof of grant eligibility.

**Major risks.** Authoritative load cases, vessel/installation boundary, endurance and environmental exposure, safety/class issues, test access, partner dependency for instrumentation or controls, and weak differentiation from existing mooring hardware.

**Phase 2 validation tests and gates.**
1. *Use-case/load gate:* Engineering obtains target vessel class, use case, authoritative load envelope and pass/fail acceptance measures. Stop if the problem cannot be specified without assumptions.
2. *Capability boundary gate:* document whether a purely mechanical demonstrator is meaningful; if controls/instrumentation are necessary, identify the partner and do not assume MORFRAC capability.
3. *Alternative/novelty gate:* compare against incumbents and the frozen novelty baseline; reject a commodity variant.
4. *Adoption gate:* test the buyer role, installation pathway, maintenance owner and service burden through authorised validation; do not infer demand.
5. *Funding gate:* apply the same R&D, cost and total-budget review as the primary candidate.

### 3. Held — battery containment/vent-routing and inspection-ready lifting attachments

These two market leaders are retained as validation alternatives, not build candidates. Each scored 25/35 in the market discovery, but neither has a corresponding engineering archetype, bounded effort estimate, loads/standards definition, certification route or one-year demonstrator plan. Their safety/compliance intensity makes unsupported progression especially inappropriate.

**Release condition from hold:** a distinct engineering screen that defines system boundary, authoritative requirements, safety/class questions, partner dependency, demonstrator test plan and effort range; plus evidence-based problem/adoption and differentiation tests. Until then, they do not enter the top-two Phase 2 validation queue.

## Rejected from the current v01 build queue

- **Chain-locker wash/debris-management:** keep the bounded geometry/install-variance/owner-priority screen as background evidence; reject from current build queue because no aligned engineering archetype has been screened.
- **Deployable electric auxiliary manoeuvring pod:** reject from current build queue because it lacks a market-shortlist match and would rely on unverified electric/electronics capability.
- **Market-deferred / safety-critical themes:** offshore autonomy/work transfer, stern/solar structures, mast access, vibration isolation, safety-critical boarding and mast access remain outside this portfolio, consistent with Phase 1 treatment.

“Rejected” means not prioritised for this v01 internal portfolio; it is not a technical failure finding or a permanent ban.

## Portfolio sequencing and decision criteria

| Stage | Candidate | Required evidence before advancing | Owner / review needed | Decision consequence |
| --- | --- | --- | --- | --- |
| A | Primary | bounded architecture, novelty comparison, buyer/workflow evidence, test-access feasibility | CTO/Engineering, Business Intelligence/Product, Funding | Continue to scoped demonstrator planning or stop |
| A | Secondary | use-case/load definition, mechanical-capability boundary, alternative screen, buyer/install evidence | CTO/Engineering, Business Intelligence/Product, Funding | Continue only if clearly differentiated and bounded |
| A | Held pair | discrete engineering screen plus safety/class and partner assessment | CTO/Engineering | Remain held or enter a later portfolio review |
| B | Any survivor | employee-rate and eligible-cost treatment, total project budget, co-financing capacity, R&D classification | Accounting, Funding, Legal | Grant route may be assessed; no application authorisation |
| C | Any survivor | demonstrator safety/test protocol, resource availability, external-test permissions and controlled build plan | CTO/Engineering, Project Manager, Legal as applicable | Separate human investment/build decision required |

## Funding and financial qualifications

The grant framework indicates that EUR 50,000 of employee engineering alone is below the stated EUR 175,000 total eligible-project minimum screened for CDTI I+D and NEOTEC; it may form part of a properly evidenced total budget. NEOTEC and Misiones 2026 were reported closed. EIC, Eurostars and Horizon sufficiency depend on programme, topic and consortium conditions. These are route-positioning facts, not eligibility, award or application conclusions.

No cash trough, funding gap, price, margin, financial forecast or investment recommendation is calculated because no approved financial baseline, employee rates, external cost estimates, total budget or financing assumptions were supplied. **WORKING_CAPITAL_REVIEW_REQUIRED** and **FINANCING_NEED_REVIEW_REQUIRED** apply before any commitment-oriented decision.

## Recommendation

Proceed with a tightly bounded, evidence-first Phase 2 validation sequence: primary controlled marine cleaning/capture; secondary active energy-absorbing mooring interface; retain battery containment and lifting attachments on hold pending their own engineering screens. Do not authorise construction, market claims, grant submission or commitment from this recommendation.

## Limitations and required reviews

This is an internal strategy integration, not technical approval, certification advice, legal advice, grant eligibility advice, accounting advice, valuation, financing advice or commercial release. All source labels above are management estimates, validation priorities or external-framework observations unless separately verified. Product safety was not evaluated in the engineering screen.

## Related Links

- [[MORAAAAA-524]] — Phase 1 market/product discovery
- [[MORAAAAA-525]] — Phase 1 engineering opportunity screen
- [[MORAAAAA-526]] — Phase 1 Spanish/EU grant-fit framework
