---
type: engineering_review
source_agent: Engineering
created: 2026-12-20
audience: internal
confidentiality: internal
status: pending_review
as_of: 2026-12-20
issue_id: MORAAAAA-532
issue_uuid: 08c467aa-a16c-4574-a895-f088e1396394
revision: v02
related_findings:
  - engineering_feasibility_screen
  - market_shortlist_crosswalk
  - morfrac_alignment_not_met
related_concepts:
  - grant_innovation
  - demonstrator_feasibility
  - employee_engineering_hours
related_projects:
  - Market evaluation for new product
related_reports:
  - 04_ENGINEERING/Calculations/Reviews/MORAAAAA-525_v01_EngineeringOpportunityScreen.md
supersedes:
  - MORAAAAA-532 v01 planned record; save outcome unverified
decision_source_comment: 17bbe7c0-2f8b-425e-ae54-ce2dead83626
---

## 1. Problem Statement

Reconcile five market-shortlisted product platforms against the four prior Engineering archetypes and apply the human owner's portfolio-alignment decision recorded in comment 17bbe7c0-2f8b-425e-ae54-ce2dead83626: "Projects not aligned with morfrac."

This v02 revision supersedes the earlier conditional next-gate recommendation. The technical mapping, demonstrator boundaries and employee-hour estimates are retained as internal screening evidence, but none of the five concepts is recommended for further development because MORFRAC alignment is the governing portfolio criterion.

This is an internal decision revision. It is not detailed design, a product-safety assessment, certification, grant eligibility, a commercial case, production readiness, external release, or evidence of demand or willingness to pay.

## 2. Inputs and Assumptions

Inputs:

- Current task MORAAAAA-532 and approved v01 workplan.
- Human owner portfolio-alignment decision: comment 17bbe7c0-2f8b-425e-ae54-ce2dead83626, dated 2026-12-20.
- Market shortlist result: issue a0eb7446-9415-45e1-baef-b4411e13f491, comment 6d710bca-d0b4-42ed-931a-a54876173716.
- Earlier Engineering screen: issue 052abcc7-49fc-4a36-94fa-ab981960063f, comment 55021140-d8ca-4236-b04a-6bc6a58d844f.
- Grant framework: issue 1933ad51-ee4b-4de2-84fa-b10380e15479, comment a63911b7-feaa-45f1-b7ff-c6f2fbd70df4.
- Prior Engineering archetype totals: crawler 1280 / 1780 / 2500 h; mooring interface 1220 / 1740 / 2480 h; water treatment and capture 1430 / 2070 / 2970 h; maneuvering pod 1770 / 2590 / 3740 h.

Scope assumptions used only to bound the planning estimate:

- One controlled, non-production demonstrator per candidate.
- One representative geometry or configuration unless a row explicitly allows variants.
- Employee engineering person-hours only. Hardware, external laboratory, supplier, certification-body, travel, facility and grant-administration costs are excluded.
- Phases may overlap where interfaces are frozen; person-hours do not equal elapsed hours.
- Low, expected and high cases are built row by row from changes in configurations, model cases, rig iterations, test repetitions and redesign loops. No blanket multiplier is used.
- Screening calculations, concept CAD and test engineering are included. Detailed design, final FEA, certification completion, tooling, supplier qualification, manufacturing validation, production documentation, external trials and release are excluded.
- No design loads, geometry, material allowables, boundary conditions or product acceptance criteria are assumed.
- No dynamic factor is applied.
- Required structural or material FoS: NOT APPLICABLE because no product strength or material-limit calculation is performed.
- Prior hours are reused only for the direct mooring match. All other allowances are newly built for the stated demonstrator boundary.
- The five candidate totals are mutually exclusive option estimates. Their aggregate is a reconciliation check, not a proposed combined programme or budget.
- No technical input changed after the v01 screen; therefore the technical hours and demonstrator calculations are unchanged.
- The human alignment decision governs portfolio selection and overrides the earlier conditional advance recommendations.
- The retained hours are historical screening evidence only and are not an active scope, budget, commitment or grant-cost claim.

## 3. Missing Inputs

No missing technical input can reverse the current portfolio decision. Reconsideration requires an explicit new human direction defining the MORFRAC-alignment criteria and authorising a new or revised candidate scope.

If any concept is reconsidered, the following inputs remain required before product calculations, final test planning or a safety conclusion:

- Target customer, exact use case, vessel class and operating environment.
- Representative geometry, installation envelope and parent-structure interfaces.
- Authoritative loads, pressure, temperature, flow, duty cycle, fatigue spectrum and abnormal cases as applicable.
- Material selections, corrosion exposure, manufacturing route and material allowables.
- Product acceptance metrics and required confidence or test repetition.
- Applicable flag, class, product-safety, environmental and port requirements.
- Test-site, rig, instrumentation and hazardous-test availability.
- Named team capacity, parallel discipline availability and permitted external specialist support.
- Approved employee cost rates and funding-owner confirmation of eligible employee-cost treatment.
- Evidence of MORFRAC capability or an approved partner boundary for electronics, controls and software.
- Market evidence sufficient to select one representative configuration without inventing scope.

Platform-specific missing inputs:

- Battery: cell chemistry, module format, energy, fault source term, vent-gas composition and rate, compartment volume, allowable pressure and temperature, vent destination, fire strategy and safe abuse-test route.
- Lifting: lifted item, working load limit, load directions, sling geometry, parent structure, allowable deflection, duty cycles, proof factor, inspection method and whether personnel lifting is excluded.
- Cleaning: surface/coating, fouling type, permitted contact force, debris size, required capture efficiency, discharge rule, water depth, operator or vehicle interface and cleaning-rate target.
- Chain locker: locker and chain geometry, debris mix, drainage, available water and power, corrosion state, access, acceptable residual debris and vessel-configuration range.
- Mooring: line type, pretension, load-time history, energy target, allowable stroke, foundation, fatigue life, fail-safe state, passive versus active architecture and instrumentation boundary.

These missing inputs do not affect the current alignment FAIL. They prevent product safety PASS or FAIL, detailed design, certification planning completion and grant-cost threshold confirmation if a concept is reconsidered.

## 4. Calculations

Method:

- Each row is one named deliverable or work package with quantity 1.
- Expected-case constituent steps are shown for every unit over 8 h and sum to the row expected value.
- Low and high values change the actual row scope through configuration count, model cases, rig iteration, test repetitions and redesign loops.
- Platform total = sum of its eight work packages.
- EUR 50,000 employee-rate threshold = 50000 / employee engineering hours.
- The threshold calculation is a break-even rate only. It is not an assumed rate, sale price, grant-eligible amount or proof of programme minimum budget.


**Battery thermal-runaway containment/vent-routing architecture**

| ID | Accountable discipline | Deliverable and quantity | Low h | Expected h | High h | Expected constituent steps, h |
| --- | --- | --- | ---: | ---: | ---: | --- |
| B1 | Systems and safety | Requirements, hazard boundary and acceptance basis; 1 package | 80 | 120 | 180 | use-case boundary 24 + hazard analysis 32 + acceptance metrics 32 + review 32 |
| B2 | Safety and certification | Standards, class and evidence-route matrix; 1 package | 70 | 100 | 150 | code matrix 24 + class/flag questions 32 + evidence plan 24 + review 20 |
| B3 | Thermal and fluids | Containment and vent-routing analytical concept; 1 model set | 180 | 260 | 400 | source envelopes 40 + thermal model 80 + vent sizing 60 + concept variants 48 + check 32 |
| B4 | Structures and materials | Pressure, mounting, material and load-path screen; 1 calculation set | 140 | 210 | 320 | load cases 40 + structural calculations 60 + material compatibility 48 + mounting load path 40 + check 22 |
| B5 | Mechanical design | Concept CAD and interfaces; 1 representative configuration | 140 | 200 | 300 | envelope definition 32 + concept CAD 80 + interfaces 48 + DFM/BOM 24 + review 16 |
| B6 | Test engineering | Controlled rig design and build support; 1 rig | 160 | 230 | 340 | rig specification 40 + drawings 72 + safety/instrumentation 40 + build support 48 + readiness review 30 |
| B7 | Test and data | Controlled test campaign and reduction; 1 campaign | 140 | 210 | 320 | procedure 32 + setup 40 + test runs 72 + data reduction 40 + anomaly review 26 |
| B8 | Integrated engineering | Redesign, demonstrator integration and report; 1 package | 180 | 260 | 400 | redesign 80 + demonstrator build support 56 + verification 48 + report 48 + review 28 |
| Total | Integrated employee engineering | 8 work packages | 1090 | 1590 | 2410 | Expected constituent steps reconcile to each row total |

Basis: New bounded allowance. Low assumes one module envelope, one vent route, available instruments and one controlled campaign. Expected assumes two concept variants, one rig, one redesign loop and repeat runs. High allows multiple module/compartment envelopes, a rig revision, expanded hazardous-test controls and repeated tests. No battery abuse test is assumed available.

Independent comparison: Expected 1590 h is below the prior crawler 1780 h and mooring 1740 h because autonomy and full mooring endurance are excluded, but it retains dedicated thermal, vent, fire-hazard and controlled-test engineering.

**Inspection-ready modular lifting attachments**

| ID | Accountable discipline | Deliverable and quantity | Low h | Expected h | High h | Expected constituent steps, h |
| --- | --- | --- | ---: | ---: | ---: | --- |
| L1 | Systems and safety | Use cases, load cases, hazards and acceptance basis; 1 package | 90 | 130 | 190 | use cases 24 + load cases 40 + hazards 32 + acceptance/review 34 |
| L2 | Safety and certification | Lifting-rule, class and evidence-route matrix; 1 package | 80 | 120 | 180 | standards matrix 32 + certification route 32 + evidence plan 32 + review 24 |
| L3 | Structures | Load-path, joint and strength calculations; 1 calculation set | 180 | 260 | 390 | load-path definition 48 + hand calculations 88 + joint/contact checks 64 + independent check 36 + review 24 |
| L4 | Structures and FEA | Screening FEA and sensitivity set; 1 model family | 140 | 210 | 320 | model plan 32 + model/mesh 88 + load/boundary cases 56 + sensitivity 20 + check 14 |
| L5 | Mechanical design | Modular interface and concept CAD; 1 attachment family | 160 | 230 | 340 | architecture 40 + CAD 96 + interfaces 48 + DFM 30 + review 16 |
| L6 | Quality and inspection | Inspectability, NDT access and traceability definition; 1 package | 100 | 150 | 230 | inspectability 32 + NDT access 40 + traceability 40 + inspection plan 22 + review 16 |
| L7 | Test engineering | Prototype proof-test rig and controlled campaign; 1 rig and campaign | 200 | 300 | 460 | rig specification 48 + drawings 72 + instrumentation/safety 48 + test runs 84 + data reduction 48 |
| L8 | Integrated engineering | Redesign, non-service demonstrator and report; 1 package | 170 | 250 | 380 | redesign 80 + demonstrator build support 56 + verification 48 + report 44 + review 22 |
| Total | Integrated employee engineering | 8 work packages | 1120 | 1650 | 2490 | Expected constituent steps reconcile to each row total |

Basis: New bounded allowance. Low assumes one load class, one parent interface and established proof-test equipment. Expected assumes two interface variants, screening FEA, one prototype, one proof campaign and one redesign loop. High allows multiple load paths, joint redesign, added NDT development and repeated proof testing. Personnel lifting and service use are excluded.

Independent comparison: Expected 1650 h is close to the prior mooring interface 1740 h. The lifting concept has less dynamic-system development but adds proof-test, inspectability, NDT and traceability work.

**Captured in-water-cleaning/niche-area tooling**

| ID | Accountable discipline | Deliverable and quantity | Low h | Expected h | High h | Expected constituent steps, h |
| --- | --- | --- | ---: | ---: | ---: | --- |
| C1 | Systems | Use case, system boundary and acceptance basis; 1 package | 80 | 120 | 180 | use case 28 + boundary 32 + acceptance metrics 32 + review 28 |
| C2 | Environmental and safety | Environmental, discharge and capture evidence route; 1 package | 90 | 140 | 220 | regulatory screen 36 + capture/discharge boundary 36 + biofouling controls 32 + evidence plan 20 + review 16 |
| C3 | Mechanical and hydrodynamics | Cleaning contact and hydrodynamic concept; 1 calculation set | 140 | 210 | 320 | contact mechanics 48 + force/torque 56 + coating-damage screen 40 + hydrodynamic screen 40 + check 26 |
| C4 | Fluids | Capture, separation and pressure-loss concept; 1 model set | 160 | 240 | 380 | flow/debris basis 48 + separation concept 64 + pressure loss 48 + containment 48 + check 32 |
| C5 | Mechanical design | Tool, operator and vehicle interfaces; 1 representative configuration | 130 | 190 | 280 | architecture 32 + CAD 72 + interfaces 40 + ergonomics 28 + review 18 |
| C6 | Test engineering | Controlled-water rig and prototype support; 1 rig | 150 | 220 | 330 | rig specification 40 + drawings 64 + instrumentation 40 + build support 48 + readiness review 28 |
| C7 | Test and data | Tank or controlled-water campaign; 1 campaign | 140 | 210 | 330 | procedure 32 + setup 40 + trials 72 + data reduction 40 + anomaly review 26 |
| C8 | Integrated engineering | Redesign, controlled demonstrator and report; 1 package | 130 | 190 | 280 | redesign 56 + final-demo preparation 40 + verification 36 + report 40 + review 18 |
| Total | Integrated employee engineering | 8 work packages | 1020 | 1520 | 2320 | Expected constituent steps reconcile to each row total |

Basis: Partial hybrid map to the prior hull crawler and water-treatment/capture archetypes, but the boundary is a niche tool rather than a mobile crawler or full treatment platform. Low assumes one surface and debris type in a tank. Expected assumes two tool heads, one capture loop and one redesign. High allows coating variants, capture-loop revision, clogging trials and repeated controlled-water testing. No open-water trial or discharge is included.

Independent comparison: Expected 1520 h is below the prior crawler 1780 h and water-treatment/capture platform 2070 h because autonomous mobility, broad treatment and external-water trials are excluded. The prior totals are not reused.

**Chain-locker wash/debris-management platform**

| ID | Accountable discipline | Deliverable and quantity | Low h | Expected h | High h | Expected constituent steps, h |
| --- | --- | --- | ---: | ---: | ---: | --- |
| K1 | Systems | Representative locker geometry and installation envelope; 1 package | 60 | 90 | 140 | vessel configurations 24 + survey envelope 32 + installation basis 20 + review 14 |
| K2 | Safety and systems | Hazards, cleaning acceptance and debris boundary; 1 package | 60 | 90 | 140 | hazards 24 + cleaning acceptance 24 + debris boundary 24 + review 18 |
| K3 | Fluids | Wash hydraulics, debris transport and clogging concept; 1 model set | 100 | 150 | 230 | flow/debris source 32 + hydraulic sizing 48 + nozzle/wash concept 36 + clogging screen 20 + check 14 |
| K4 | Structures and materials | Mounting, drainage, corrosion and access screen; 1 calculation set | 90 | 130 | 190 | load paths 32 + mount/drain interfaces 36 + corrosion/material screen 32 + access 18 + check 12 |
| K5 | Mechanical design | Modular architecture and concept CAD; 1 representative configuration | 110 | 160 | 240 | architecture 28 + CAD 64 + configurations 32 + DFM 20 + review 16 |
| K6 | Test engineering | Full-scale mock-up and prototype support; 1 rig | 110 | 160 | 250 | rig specification 32 + drawings 48 + instrumentation 32 + build support 32 + readiness review 16 |
| K7 | Test and data | Wash/debris campaign; 1 campaign | 100 | 150 | 230 | procedure 24 + setup 32 + cycles 48 + data reduction 28 + anomaly review 18 |
| K8 | Integrated engineering | Redesign, mock-up demonstrator and report; 1 package | 90 | 140 | 210 | redesign 44 + final-demo preparation 28 + verification 24 + report 28 + review 16 |
| Total | Integrated employee engineering | 8 work packages | 720 | 1070 | 1630 | Expected constituent steps reconcile to each row total |

Basis: Narrow partial map to the prior water-treatment/capture archetype. Low assumes one representative locker mock-up, one debris mix and existing pumps. Expected assumes two nozzle arrangements, one separation concept and one redesign. High allows geometry variation, drainage revision, clogging remediation and repeated campaigns. Vessel installation and discharge approval are excluded.

Independent comparison: Expected 1070 h is below the prior water-treatment/capture platform 2070 h because the boundary is one locker mock-up with wash and debris management, not a modular treatment platform. The prior total is not reused.

**Modular mooring energy-management node**

| ID | Accountable discipline | Deliverable and quantity | Low h | Expected h | High h | Expected constituent steps, h |
| --- | --- | --- | ---: | ---: | ---: | --- |
| M1 | Systems | Duty cases, load environment and acceptance basis; 1 package | 80 | 120 | 180 | duty cases 32 + load/environment basis 40 + acceptance metrics 24 + review 24 |
| M2 | Safety and certification | Hazards, class route and evidence plan; 1 package | 80 | 110 | 160 | hazard analysis 28 + standards/class screen 32 + evidence plan 28 + review 22 |
| M3 | Mechanical dynamics | Load, energy and response model; 1 model set | 150 | 220 | 320 | load envelope 40 + energy model 72 + response cases 48 + sensitivity 36 + check 24 |
| M4 | Structures and materials | Structure, corrosion, fatigue and joint screen; 1 calculation set | 170 | 240 | 350 | structural screen 48 + materials/corrosion 56 + fatigue 56 + joints 48 + check 32 |
| M5 | Mechanical design | Mechanism, line and foundation interfaces; 1 representative configuration | 180 | 250 | 350 | architecture 40 + CAD 96 + interfaces 48 + DFM/assembly 40 + review 26 |
| M6 | Systems interface | Instrumentation, fail-safe and data boundary; 1 package | 100 | 140 | 200 | sensing needs 32 + interface specification 32 + fail-safe modes 36 + data plan 24 + review 16 |
| M7 | Test engineering | Representative-load rig and endurance campaign; 1 rig and campaign | 270 | 380 | 540 | rig specification 56 + drawings 80 + instrumentation/safety 56 + trials 120 + data reduction 68 |
| M8 | Integrated engineering | Redesign, rig demonstrator and report; 1 package | 190 | 280 | 380 | redesign 88 + demonstrator build support 56 + validation 48 + report 56 + review 32 |
| Total | Integrated employee engineering | 8 work packages | 1220 | 1740 | 2480 | Expected constituent steps reconcile to each row total |

Basis: Direct map to the prior active energy-absorbing mooring interface. The total 1220 / 1740 / 2480 h is reused exactly because the system boundary remains a controlled non-production mooring energy-management interface. The row allocation is a current reconciliation, not a claim about the inaccessible prior row structure. Low assumes a passive or self-contained mechanism and one load family. Expected assumes one instrumented mechanism, representative load histories and one redesign. High allows active-control interfaces, broader fatigue cases, a rig revision and repeated endurance work. No MORFRAC electronics or software capability is assumed.

Independent comparison: The total is the exact verified prior archetype allowance. If the market node is software-led, networked or autonomous rather than a mechanical energy interface, the match fails and a new estimate is required.

Reconciliation by phase:

| Phase | Low h | Expected h | High h |
| --- | ---: | ---: | ---: |
| Definition, hazards and certification route | 770 | 1140 | 1720 |
| Engineering analysis and concept definition | 2370 | 3450 | 5160 |
| Prototype, rig and controlled testing | 1270 | 1860 | 2800 |
| Redesign, demonstrator integration and reporting | 760 | 1120 | 1650 |
| All five options, reconciliation only | 5170 | 7570 | 11330 |

Expected-case reconciliation by accountable discipline group:

| Discipline group | Expected h |
| --- | ---: |
| Systems, safety and certification | 1140 |
| Thermal, fluids, hydrodynamics and dynamics | 1080 |
| Structures, materials and screening FEA | 1050 |
| Mechanical design, interfaces, inspection and systems interface | 1320 |
| Prototype, test and data engineering | 1860 |
| Integrated redesign, demonstrator and reporting | 1120 |
| All five options, reconciliation only | 7570 |

12-month planning sequence:

| Platform | Controlled demonstrator sequence | Planned duration | Numeric evaluation | Planning-duration utilization |
| --- | --- | ---: | --- | ---: |
| Battery | Months 1-2 boundary and hazard route; 2-5 thermal, vent and structural concept; 4-7 rig; 7-9 controlled tests; 9-11 redesign; month 12 evidence package | 12 months | 12 <= 12 = PASS | 1.00 |
| Lifting | Months 1-2 use/load cases and rule route; 2-5 calculation, FEA and CAD; 4-7 rig and prototype; 7-9 proof tests; 9-11 redesign; month 12 evidence package | 12 months | 12 <= 12 = PASS | 1.00 |
| Cleaning | Months 1-2 boundary and environmental route; 2-5 contact, flow and CAD work; 4-7 controlled-water rig; 7-9 trials; 9-11 redesign; month 12 evidence package | 12 months | 12 <= 12 = PASS | 1.00 |
| Chain locker | Months 1-2 geometry and acceptance; 2-4 hydraulic and structural concept; 3-6 mock-up; 6-8 wash/debris tests; month 9 redesign; month 10 evidence package | 10 months | 10 <= 12 = PASS | 0.83 |
| Mooring | Months 1-2 duty and class route; 2-5 dynamics, fatigue and CAD; 4-7 rig; 7-9 load/endurance tests; 9-11 redesign; month 12 evidence package | 12 months | 12 <= 12 = PASS | 1.00 |

The schedule PASS applies only to the stated planning sequence, subject to input freeze, team capacity and test access. It is not a product safety, certification, installation, grant or release PASS.

## 5. Results

Revised crosswalk and portfolio decision:

| Market-shortlisted platform | Earlier archetype map | Low / expected / high h | MORFRAC alignment | Portfolio status |
| --- | --- | --- | --- | --- |
| Battery thermal-runaway containment/vent-routing | No direct map; new bounded allowance | 1090 / 1590 / 2410 | NOT MET | REJECT |
| Inspection-ready modular lifting attachments | No direct map; new bounded allowance | 1120 / 1650 / 2490 | NOT MET | REJECT |
| Captured in-water-cleaning/niche-area tooling | Partial hybrid of crawler and water-treatment/capture; new bounded allowance | 1020 / 1520 / 2320 | NOT MET | REJECT |
| Chain-locker wash/debris-management | Narrow partial map to water-treatment/capture; new bounded allowance | 720 / 1070 / 1630 | NOT MET | REJECT |
| Modular mooring energy-management node | Direct map to active energy-absorbing mooring interface; exact prior total reused | 1220 / 1740 / 2480 | NOT MET | REJECT |

- Candidate recommendation count: 0.
- The earlier conditional recommendations for battery, lifting and chain-locker concepts are superseded.
- The schedule and hour calculations remain valid only for their stated screening assumptions; they do not establish MORFRAC alignment.
- No shortlisted platform maps to the prior deployable electric auxiliary maneuvering pod. Its prior effort is not reused.

Employee-resource threshold screen:

| Platform | Break-even rate at low hours, EUR/h | Break-even rate at expected hours, EUR/h | Break-even rate at high hours, EUR/h | EUR 50,000 employee-resource result |
| --- | ---: | ---: | ---: | --- |
| Battery | 45.87 | 31.45 | 20.75 | NOT EVALUATED; approved eligible employee rate is missing |
| Lifting | 44.64 | 30.30 | 20.08 | NOT EVALUATED; approved eligible employee rate is missing |
| Cleaning | 49.02 | 32.89 | 21.55 | NOT EVALUATED; approved eligible employee rate is missing |
| Chain locker | 69.44 | 46.73 | 30.67 | NOT EVALUATED; approved eligible employee rate is missing |
| Mooring | 40.98 | 28.74 | 20.16 | NOT EVALUATED; approved eligible employee rate is missing |

Critical interfaces, safety/certification dependencies and conclusion-changing evidence:

| Platform | Critical interfaces | Safety and certification dependencies | Evidence that would change the conclusion |
| --- | --- | --- | --- |
| Battery | Module, enclosure, compartment structure, vent path, detection/suppression, marine electrical system and safe exhaust destination | Thermal propagation, pressure relief, toxic/flammable gas, fire containment, marine class/flag route and hazardous-test controls | A defined module/compartment and accepted test route support advance; unavailable safe testing, unacceptable pressure/vent routing or a certification path outside the bounded architecture causes HOLD |
| Lifting | Lifted item, attachment, parent structure, rigging, operator exclusion zone, inspection access and traceability | Working-load definition, load combinations, fatigue, proof testing, NDT, lifting-equipment route, marine class/flag interface and personnel-lifting exclusion | Representative load and parent interface plus a credible proof/NDT route support advance; no distinct inspectability benefit or no safe proof route causes HOLD or REJECT |
| Cleaning | Cleaning head, coating, operator/vehicle, capture hose, pump, separator, waste container and water environment | Coating damage, entanglement, electrical-in-water risk, biofouling transfer, capture/discharge rule, waste handling and local port/environmental route | Verified strategic fit and an accepted closed capture/disposal route support advance; open-water discharge dependence, unacceptable coating risk or no capture advantage causes HOLD or REJECT |
| Chain locker | Locker geometry, chain, drainage, wash supply, debris separator, bilge/waste route, power and maintenance access | Moving-chain isolation, confined access, pressure and electrical safety, corrosion, contaminated wash water, drainage and waste handling | A bounded vessel-family geometry and measurable cleaning/debris acceptance support advance; excessive geometry variation, low owner priority or no safe waste route causes HOLD |
| Mooring | Mooring line, mechanism, foundation, vessel/shore interface, sensor package, overload path and data interface | Peak load, snapback, fatigue, corrosion, fail-safe response, class/port route, endurance evidence and any active-control assurance | A passive or self-contained mechanical architecture with defined load history supports reconsideration; a software-led, networked or autonomous product without evidenced capability invalidates the reuse and remains HOLD |

No shortlisted platform maps to the prior deployable electric auxiliary maneuvering pod. Its prior effort is not reused.



## 6. Governing Criterion

- Governing portfolio criterion: alignment with MORFRAC.
- Human owner decision: alignment NOT MET.
- Portfolio classification for all five candidates: FAIL.
- The prior planning-duration results remain 12 <= 12 = PASS for four candidates and 10 <= 12 = PASS for chain locker, but schedule feasibility does not override portfolio alignment.
- Product safety: NOT EVALUATED.
- EUR 50,000 employee-resource threshold: NOT EVALUATED because approved eligible employee rates and cost treatment are missing.
- Evidence that would change the conclusion: a new explicit human direction defining the required MORFRAC-alignment criteria and authorising reconsideration of a named candidate or a new shortlist.

## 7. Safety Assessment

- Required FoS: NOT APPLICABLE to this planning review.
- Yield FoS: NOT EVALUATED.
- Ultimate FoS: NOT EVALUATED.
- Bearing/PV FoS: NOT APPLICABLE.
- Material FoS: NOT EVALUATED.
- Design margin: NOT EVALUATED.
- Governing safety utilization: NOT EVALUATED.
- Dynamic factor: none applied.
- Product safety PASS or FAIL: NOT EVALUATED because loads, geometry, materials, boundary conditions and acceptance criteria are missing.
- Planning-sequence classification: PASS for the bounded demonstrator schedule only.
- The demonstrators must remain controlled, non-production and non-service. No vessel use, personnel lifting, open-water discharge, live hazardous test, proof load, endurance trial or active-control operation is authorised by this review.

## 8. Recommendations

Recommend no candidate from the current shortlist for the next gate.

- REJECT battery thermal-runaway containment/vent-routing architecture from the current programme.
- REJECT inspection-ready modular lifting attachments from the current programme.
- REJECT captured in-water-cleaning/niche-area tooling from the current programme.
- REJECT chain-locker wash/debris-management from the current programme.
- REJECT modular mooring energy-management node from the current programme.

Retain the technical crosswalk and hour estimates only as historical screening evidence. Do not start further engineering, costing, grant positioning, external validation, supplier engagement, prototyping or test planning for these concepts under the current programme.

Any future shortlist must begin with explicit MORFRAC-alignment criteria before engineering hours are estimated. No replacement concepts are proposed in this task because the human comment rejects the current projects but does not define the new alignment criteria or authorise a new discovery scope.

## 9. Sources

- Human owner portfolio-alignment decision, MORAAAAA-532 comment 17bbe7c0-2f8b-425e-ae54-ce2dead83626, dated 2026-12-20.
- MORAAAAA-532 task description and approved v01 workplan, issue UUID 08c467aa-a16c-4574-a895-f088e1396394.
- Frozen v01 Engineering record plan, comment 75928c86-238b-47c6-b8e1-9db9b864165a. The v01 save outcome is unverified.
- Market discovery result, issue a0eb7446-9415-45e1-baef-b4411e13f491, comment 6d710bca-d0b4-42ed-931a-a54876173716, dated 2026-12-20.
- Engineering opportunity screen result, issue 052abcc7-49fc-4a36-94fa-ab981960063f, comment 55021140-d8ca-4236-b04a-6bc6a58d844f, dated 2026-12-20.
- Grant-fit framework result, issue 1933ad51-ee4b-4de2-84fa-b10380e15479, comment a63911b7-feaa-45f1-b7ff-c6f2fbd70df4, dated 2026-12-20.
- Prior Engineering record cited by its verified result comment: 04_ENGINEERING/Calculations/Reviews/MORAAAAA-525_v01_EngineeringOpportunityScreen.md, save receipt 9ebf6a88-0731-49ba-9e3f-4bd4c7891229.
- Source limitation: the current authorised evidence exposed the prior verified archetype totals but not the detailed stored row allocation. The mooring total is reused exactly; its current row allocation is a new reconciliation. No hidden or external technical data is used.

## Related Links

- [[04_ENGINEERING/Calculations/Reviews/MORAAAAA-525_v01_EngineeringOpportunityScreen]]
- [[05_BUSINESS/Public_Funding/Reviews/MORAAAAA-526_v01_Spanish_EU_Innovation_Grant_Fit_Framework]]
- Paperclip issue MORAAAAA-532
- Paperclip comment 17bbe7c0-2f8b-425e-ae54-ce2dead83626