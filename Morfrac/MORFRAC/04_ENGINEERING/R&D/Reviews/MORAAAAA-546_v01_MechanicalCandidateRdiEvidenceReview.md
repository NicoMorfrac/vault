---
type: rdi_evidence_review
source_agent: I_D_Documentation_Agent
created: 2026-12-20
audience: internal
confidentiality: internal
status: pending_review
as_of: 2026-12-20
issue_id: MORAAAAA-546
issue_uuid: 2e6f8a80-038f-4626-8701-ab2849cc93c7
revision: v01
project_scope: Market evaluation for new product
project_scope_revision: v02
related_findings:
  - mechanical_candidate_screen
  - technical_uncertainty_evidence_plan
  - routine_engineering_separation
related_concepts:
  - passive_seawater_branch_isolation
  - torque_limiting_manual_recovery_furling
  - dual_sail_selector_furling
  - calibrated_mechanical_load_shedding
  - emergency_steering_transfer
related_projects:
  - Market evaluation for new product
related_reports:
  - 04_ENGINEERING/Calculations/Reviews/MORAAAAA-538_v01_MechanicalArchitectureOpportunityScreen.md
  - 04_ENGINEERING/Calculations/Reviews/MORAAAAA-532_v02_MarketShortlistEngineeringCrosswalk.md
---

# MORAAAAA-546 — Mechanical Candidate R&D Evidence Review

## 1. Controlling state and scope

**Controlling RDI state:** `STATE_OF_ART_EVIDENCE_REQUIRED`; `TECHNICAL_CLASSIFICATION_REVIEW_REQUIRED`; `EXPERIMENT_PLAN_REVIEW_REQUIRED`; `CONFIGURATION_TRACEABILITY_REQUIRED`; `TIME_COST_EVIDENCE_REQUIRED`; `IP_CONFIDENTIALITY_REVIEW_REQUIRED`.

**Audience:** authorised MORFRAC internal team. **Confidentiality:** internal. **Status:** working R&D evidence analysis, pending CTO/Engineering review. This is neither development approval nor an R&D, tax, grant, accounting, certification, safety, IP, commercial, production or release conclusion.

The only direct candidate evidence is (a) the verified market synthesis in MORAAAAA-537 and (b) the verified engineering screen in MORAAAAA-538. The market synthesis supports recurring constraints only; it does not establish prevalence, demand, willingness to pay, pricing or margin. The engineering screen supplies screening estimates and bounded demonstrator concepts; it does not establish loads, geometry, materials, safety, certification route or physical validation. The frozen v02 crosswalk is used only as an exclusion/scope guard; this review does not reuse its prior product concepts or hours.

No RDI project ID, approved project structure, reporting-period baseline, technical owner, use case, representative configuration, approved test method, raw data, timesheets, eligible rate/cost treatment, grant purpose, or technical/IP decision is supplied. The named project core is reported absent in MORAAAAA-538; therefore this is a standalone departmental evidence review, not a project-plan change. Project Manager owns any required project link.

## 2. Evidence discipline and decision vocabulary

A **product novelty claim** would require a defined state-of-practice and, where relevant, Legal/IP review. No such claim is made here. A **technical uncertainty** is a question not yet shown to be readily resolvable in the proposed mechanical architecture. A candidate may enter an evidence-baseline sequence without being technically classified as R&D. **Routine engineering** includes established component selection, sizing, CAD detailing, known installation adaptation, manufacture, certification completion and standard service/maintenance work; these must remain separately recorded and excluded from any R&D evidence set.

All sequences below are **PLANNED evidence sequences**, not performed work. “Success/failure” means a proposed evidence decision criterion to be frozen by Engineering before execution; it is not an approved safety or product acceptance criterion. Any external electrical, electronic, software or specialist-hydraulic contribution is separately logged as external support and is not in the MORFRAC employee-engineering estimates.

## 3. Candidate assessment

| Candidate | Candidate-specific state-of-practice question and evidence limit | Testable technical uncertainties / non-routine evidence work | Routine-adaptation risk | Disposition |
| --- | --- | --- | --- | --- |
| **I1 — passive pressure-differential seawater branch isolation manifold** | What established passive/mechanical seawater-branch isolation or mutually exclusive fluid-path arrangements serve the selected bounded non-propulsion circuit, and what functional boundary do they already achieve? Current evidence only identifies a recurring mutual-exclusion fluid-path constraint; it contains no circuit authority, duty condition, pressure/flow, material, corrosion, sealing, prior-art or baseline performance evidence. | Whether an all-mechanical state mechanism can prevent the defined incompatible branch state while retaining required flow/isolation under the approved pressure-differential envelope; transition behaviour, leakage, sealing/corrosion and repeatability are unresolved. Non-routine work: date-bounded state-of-practice record; configuration and failure-state model; Engineering-approved bench/test plan; controlled flow/leak/state-cycle evidence; configuration-specific negative-result register. | It becomes ordinary adaptation if a known manifold/valve layout, catalogue selection or minor packaging change already meets the defined state boundary without an unresolved mechanism or test question. | **ADVANCE TO EVIDENCE BASELINE ONLY**. It is one of two recommended candidates because it has a direct market-constraint family match. No development approval. |
| **F1 — torque-limiting headsail furling unit with manual recovery** | What established manual-recovery and torque-limiting furling arrangements, line-distribution geometries and anti-stacking interfaces already cover the named headsail/furler boundary? Current evidence identifies recurring geometry/stacking constraints, but no named interface, duty/load envelope, state-of-practice, prior-art, endurance or recovery evidence. | Whether torque limitation can be mechanically controlled without merely moving overload elsewhere; whether line distribution/geometry remains stable through the approved duty sequence; whether manual recovery works after limiting action; endurance/wear/repeatability are unknown. Non-routine work: baseline/prior-practice matrix; controlled configuration definition; mechanism comparison; Engineering-approved rig plan; raw cycle/load/geometry observations; redesign and repeat-test chain. | It becomes ordinary adaptation if it is an OEM guide copy, an excluded low-friction retrofit, a conventional clutch/limiter selection, or an installation/detail variant with no unresolved mechanism-performance interaction. | **ADVANCE TO EVIDENCE BASELINE ONLY**. It has the strongest direct connection to the furling-constraint evidence, subject to the exclusion test. No novelty, patentability or safety conclusion. |
| **F2 — mechanically interlocked dual-sail selector furling cassette** | What existing dual-sail selection and mechanical-interlock architectures already prevent the relevant incompatible operating states at the intended interface? There is no direct market-family evidence for this exact architecture and no state-of-practice, load, interface, recovery or misuse evidence. | Whether a passive interlock retains the intended state separation under the defined load/geometry/duty boundary; whether selection and manual recovery remain repeatable; and whether load transfer, wear and failure states remain controlled. Non-routine work would require a new baseline and controlled interlock-state evidence before any prototype inference. | It is ordinary if the selected architecture is a known selector/coupling applied to a standard furler, or if the apparent advance is only packaging, sail-count adaptation or known hardware integration. | **HOLD** pending independent state-of-practice, target-use-case and configuration evidence. It is not in the recommended maximum-three set because its market/evidence linkage is currently weaker than I1/F1. |
| **D1 — calibrated mechanical load-shedding deck station** | What established deck hardware, breakaway, clutch or load-management arrangements already produce the intended calibrated mechanical shedding behaviour at the selected deck/parent-structure interface? The available market record mentions compression-frame and multi-axis fairlead constraints, not this exact calibrated shedding architecture. No load, backing, installation, material, calibration stability or baseline evidence exists. | Whether the mechanical release/set-point is reproducible over the approved load and environmental envelope; whether interface/load path and reset state remain controlled; and whether the evidence can distinguish release from structural or installation failure. Non-routine work would require a defined baseline, controlled calibration concept and approved structural/test basis. | High: a conventional clutch, fuse, fairlead, frame or standard deck fitting selection/installation is routine unless a documented, unresolved calibration/load-path mechanism remains. | **HOLD**. Do not assemble as an R&D evidence subject until Engineering identifies a specific non-routine mechanism and one representative parent-structure/use-case boundary. |
| **I2 — emergency steering drive transfer and torque-protection unit** | What established emergency-steering transfer and torque-protection arrangements already meet the target vessel/use boundary? No direct market-family evidence supports this architecture; no load, geometry, fault-state, safety, regulatory/class or test evidence is supplied. | The mechanism may contain technical questions, but they cannot responsibly be prioritised without a safety/fault boundary, defined use case and authorised Engineering safety/test ownership. | It may reduce to known emergency-transfer hardware, coupling or torque-protection selection. The primary-steering safety/liability family is also a material scope risk identified by the market synthesis. | **REJECT FROM THE CURRENT V02 R&D EVIDENCE SET**. This is not a permanent product or technical rejection; a future separately authorised safety-led scope could reassess it. |

## 4. Proposed evidence outputs and 12-month sequence

The following applies only to I1 and F1 if a CTO/Engineering owner elects to initiate an internal evidence baseline. It is an illustrative evidence sequence, not a PM schedule, spend authorisation, build authorisation or test-method approval.

| Period | Planned controlled output | I1 focus | F1 focus | Objective evidence decision gate |
| --- | --- | --- | --- | --- |
| Months 1–2 | Intake/baseline record: selected use case, system boundary, configuration ID, owner, source log and uncertainty matrix | Non-propulsion circuit authority and mutually exclusive states | Named furler/headsail interface and excluded-retrofit check | Continue only if one representative configuration and a distinct unresolved technical question are recorded; otherwise classify as routine/hold. |
| Months 3–4 | State-of-practice search record and Engineering review | Existing passive isolation/manifold mechanisms and their limits | Existing torque-limiter/manual-recovery/line-distribution mechanisms and their limits | Continue only if the proposed mechanism is not shown to be a direct known arrangement for the defined boundary; Legal/IP review remains separate. |
| Months 5–6 | Approved experiment-plan and configuration package; raw-data destination/manifest template | State, leakage/flow and transition variables | Torque-limit, recovery and line-distribution variables | No controlled test starts until Engineering approves method, safety/competence owner, equipment/calibration, variables, repetitions and pre-set criteria. |
| Months 7–9 | Configuration-specific controlled demonstration evidence and negative-result records | Observed branch-state, isolation/flow/leak behaviour under the approved plan | Observed limiting, recovery and line-distribution behaviour under the approved plan | Success only if raw evidence is complete and meets the pre-set functional criterion without unreviewed configuration deviation; failure includes an unintended state, unrecoverable function, missing material data or failed criterion. |
| Months 10–11 | Reviewed change/iteration record and repeat evidence, if justified | Documented mechanism/configuration iteration; repeat only under approved revised plan | Documented geometry/limiter/recovery iteration; repeat only under approved revised plan | A change must retain before/after configuration, reason, affected evidence and technical decision owner. Do not overwrite prior runs or hide failures. |
| Month 12 | Evidence review: raw-data manifest, derived-data chain, results/negative results, routine-work split and technical-review request | Configuration-limited uncertainty outcome | Configuration-limited uncertainty outcome | Technical owner may interpret the evidence. This review must not state a classification, TRL, safety or IP conclusion without the accountable reviewer. |

For each testable uncertainty, the required evidence output is: test/plan ID; configuration/drawing/CAD/BOM or explicit absence; method and version; equipment/software/calibration where relevant; raw-data reference and hash where available; observations separated from calculations/derived data/interpretation; pre-set included/excluded-data rule; deviations; acceptance/failure result; and negative-result/failure record. No result from one configuration validates another.

## 5. Resource traceability, dependencies and exclusions

| Candidate | Source screening estimate (low / expected / high employee h) | Required traceability if activated | Key dependencies |
| --- | ---: | --- | --- |
| I1 | 1160 / 1720 / 2530 | `person/role → period/date → I1 WP/uncertainty → output/evidence ID → supplied time record` | CTO/Engineering technical owner; target circuit and configuration; state-of-practice evidence; test/safety approval; approved eligible-rate/cost treatment if threshold is later assessed. |
| F1 | 1320 / 1960 / 2880 | Same chain, with F1 WP/configuration and raw test evidence | CTO/Engineering technical owner; target interface; excluded-retrofit test; state-of-practice; rig/safety/test approval; rate/cost treatment if later assessed. |
| F2 | 1570 / 2340 / 3440 | Retain estimate as a source-screening reference only while held | Target use case, independent recurrence evidence, baseline, technical owner and test/safety basis. |
| D1 | 1210 / 1770 / 2590 | Retain estimate as a source-screening reference only while held | Specific non-routine mechanism, representative parent interface, load/material basis, technical owner and test/safety basis. |
| I2 | 1410 / 2080 / 3060 | Do not open an R&D time chain under current v02 review | Separately authorised safety-led scope, target vessel/use boundary, fault/safety owner and applicable requirements. |

These are **ESTIMATED screening hours**, not performed, approved or eligible hours; no rate, cost, allocation, tax eligibility, grant eligibility or EUR 50,000 conclusion is made. The source record reports that the break-even threshold result is not evaluated because approved eligible employee rate and cost treatment are missing. External electrical/electronic/software/specialist-hydraulic consultant work remains outside MORFRAC employee-engineering totals and must be logged separately if it ever informs a test or review. Potential overlap with existing MORFRAC themes, grants, tax claims, invoices, assets and time records requires Accounting/Funding/Tax review before any allocation.

## 6. Recommendation and next actions

**Recommended R&D evidence set: two candidates, not three — I1 and F1, each at evidence-baseline stage only.** Both have a traceable constraint-family link to the market result and a bounded potential mechanism-performance uncertainty. Neither has adequate state-of-practice, configuration, safety/test or technical-review evidence to support an R&D classification or a development decision.

**Hold:** F2 and D1, because their current problem-to-architecture and state-of-practice evidence is insufficient to separate non-routine uncertainty from an ordinary mechanical adaptation.

**Reject from current v02 evidence set:** I2, because the present scope lacks the safety/fault and state-of-practice evidence needed to make primary-steering work an appropriate first R&D evidence subject. This does not decide the technical merit of a future separately authorised scope.

1. **CTO/Engineering:** name a technical owner and select one use case and representative configuration for I1 and/or F1; approve any method, safety boundary and technical interpretation.
2. **R&D Evidence:** open the stated baseline, uncertainty, configuration, raw-data-manifest, negative-result and change records only after an owner/architecture is supplied; preserve failures and distinguish planned from observed evidence.
3. **Product Incubation/Legal-IP:** perform any required ordinary-variant/prior-art/IP review; this document makes no patentability or ownership conclusion.
4. **Project Manager:** create/verify standard project structure only if project-specific persistence is required; no parallel project structure is authorised here.
5. **Costing/Accounting/Funding:** supply approved rate/cost/eligibility treatment only if a later threshold, tax, grant or allocation review is requested.

Actions not performed: no engineering design, calculation, test-method approval, prototype manufacture, purchase/spend, external contact, project creation, grant/tax activity, safety/certification assessment, IP/legal decision, or external release.

## Related Links

- [[MORAAAAA-537]] — verified market synthesis, result comment `2208977d-b354-4363-b679-14caeb7bb41b`.
- [[MORAAAAA-538]] — verified engineering screen, result comment `ecfafde6-833f-405e-8964-623e4cd85085`.
- [[MORAAAAA-538_v01_MechanicalArchitectureOpportunityScreen]] — screening source record.
- [[MORAAAAA-532_v02_MarketShortlistEngineeringCrosswalk]] — frozen v02 exclusion/scope guard only.
