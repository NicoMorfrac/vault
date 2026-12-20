---
type: engineering_review
source_agent: Engineering
created: 2026-12-20
audience: internal
confidentiality: internal
status: completed_working_analysis
as_of: 2026-12-20
issue_id: MORAAAAA-551
issue_uuid: 27c02486-5962-467e-9801-bf18032bdf50
revision: v01
project_scope_revision: v02
handoff_revision: commercial-01
related_findings:
  - mechanical_product_opportunity_reassessment
  - commercial_finalist_shortfall
  - engineering_validation_priorities
related_concepts:
  - headsail_furling
  - deck_load_management
  - deck_compression
  - fairlead_load_path
related_projects:
  - Market evaluation for new product
related_reports:
  - 04_ENGINEERING/Calculations/Reviews/MORAAAAA-532_v02_MarketShortlistEngineeringCrosswalk.md
  - 04_ENGINEERING/Calculations/Reviews/MORAAAAA-538_v01_MechanicalArchitectureOpportunityScreen.md
---

## 1. Problem Statement

Reassess mechanical product opportunities for deck hardware, furling units and onboard mechanical sailing systems. The named mechanisms are:

- Torque-limiting headsail furling with manual recovery.
- Mechanically interlocked dual-sail selection.
- Calibrated mechanical deck load management.
- Structural deck-penetration compression frames.
- Passive multi-axis fairleads.

Two fresh alternatives supported by the approved evidence are also screened:

- Positive-geometry furling line-distribution cartridge.
- Furler geometry diagnostic fixture.

The passive seawater branch-isolation manifold and equivalent fluid-path variants are excluded. They are not reopened, costed, ranked or considered for grant support.

This is an internal opportunity and planning screen. It is not detailed design, a product-safety assessment, a demand study, a supplier quotation, a costing result, a patentability opinion, a grant-eligibility decision, a development approval, a manufacturing release or an external communication.

## 2. Inputs and Assumptions

Inputs:

- MORAAAAA-551 assigned scope and verified approved workplan.
- MORAAAAA-537 result comment 2208977d-b354-4363-b679-14caeb7bb41b: five prior validation concepts, recurring-problem evidence limitations and explicit ordinary-variant rejects.
- MORAAAAA-538 result comment ecfafde6-833f-405e-8964-623e4cd85085: five prior mechanically coherent architectures, planning interfaces, safety limits and grant-rate dependency. Prior hours were not reused in this estimate.
- 04_ENGINEERING/Calculations/Reviews/MORAAAAA-532_v02_MarketShortlistEngineeringCrosswalk.md: planning method, 12-month sequencing logic, rate-threshold method and scope exclusions. Its rejected candidate conclusions are historical evidence only.
- 08_PROJECTS/Active/LowFrictionSailHandlingSimplificationRetrofitKit/00_Project_Index.md and 05_Decisions/MORAAAAA-99_Decisions_PrototypeGate.md: existing low-friction work is limited to reefing-path friction reduction, aft-led line separation and line-tail stowage or clearance; headsail furling and in-mast furling optimization are excluded from that first prototype scope.
- 08_PROJECTS/Active/2609230 - MBXL15/00_Project_Index.md: the authorised index contains no linked analysis defining the present furling-boom technical boundary. No overlap clearance is inferred from that empty index.

Planning assumptions:

- Each candidate is one controlled, non-production demonstrator using one representative interface or configuration.
- Employee engineering person-hours only are included.
- Outside consultants, non-labour cost, hardware, tooling, supplier work, external laboratory work, certification-body work, travel, grant administration and release work are excluded.
- Low, expected and high cases change actual quantities of configurations, calculations, rig iterations, tests and redesign loops. No blanket multiplier is used.
- The estimate is rebuilt bottom-up. Prior totals and employee rates are not reused.
- No geometry, loads, materials, boundary conditions, duty cycles, market volumes, prices, margins or employee rates are assumed.
- No dynamic factor is applied.
- Detailed design, final FEA, certification completion, production tooling, supplier qualification, manufacturing validation, vessel trials and release are excluded.
- Required structural FoS is not applicable because no product strength calculation is performed.
- The stated buyer, alternative and route-to-sale entries are hypotheses to validate, not evidence of demand.
- Commercial demand, profitability and grant suitability are scored null because the approved Engineering evidence does not establish them.

Candidate boundaries:

| ID | Candidate | Bounded mechanism | Distinction from existing work |
| --- | --- | --- | --- |
| TLF | Torque-limiting furler with manual recovery | Mechanical torque-limiting drive and deterministic manual recovery path within a headsail furling interface | Not a low-friction reefing-path kit and not a furling-boom mechanism |
| DSS | Dual-sail selector | Mechanical interlock that permits selection of one of two bounded headsail furling paths while preventing conflicting states | Not a boom-furling drive and not a generic rope-organizer retrofit |
| DLS | Deck load management | Calibrated mechanical overload-shedding station with defined reset or inspection state | Not a low-friction line guide; it changes overload response |
| DCF | Deck compression frame | Inspectable clamp, seal and load-transfer frame around one representative deck penetration | Not a fairlead, block, roller or furling-boom structure |
| MAF | Multi-axis fairlead | Captive lead and bend-radius module for one defined multi-axis rope envelope and backing interface | Must remain outside ordinary low-friction rings, fairleads and line-separation modules |
| FLC | Furling line-distribution cartridge | Passive positive-geometry insert or cartridge controlling line lay on one named headsail furler drum and lead interface | Not a general low-friction retrofit and not a boom-furling mechanism |
| GDF | Furler geometry diagnostic fixture | Calibrated mechanical gauges and workflow for one named furler installation geometry | Diagnostic product or service tool, not a load-carrying furler or furling-boom mechanism |

## 3. Missing Inputs

Commercial inputs missing for every candidate:

- Named buyer segment and independent confirmation of the recurring purchase problem.
- Prevalence, frequency, consequence and current spend associated with the problem.
- Willingness-to-pay or transaction evidence.
- Route-to-sale validation with an OEM, distributor, rigger, yard or direct owner channel.
- Target sale price and product configuration.
- Likely unit cost supported by a process route, material selection, BOM, quantities and supplier or internal rates.
- Addressable annual unit volume, adoption assumptions, warranty allowance and margin.
- Approved eligible employee rate and funding-owner confirmation of eligible employee-cost treatment.
- Prior-art and freedom-to-operate review.
- Current furling-boom boundary sufficiently detailed to clear overlap.

Technical inputs missing by candidate:

| ID | Required technical evidence before detailed Engineering |
| --- | --- |
| TLF | Named furler interface; torque and load-time envelope; manual recovery use case; failure and jam states; duty cycle; corrosion environment; target torque repeatability; allowable slip and heat; certification route |
| DSS | Two-sail use case; mechanical state definition; line paths and loads; prohibited transitions; mis-selection and jam cases; manual recovery; installation envelope; required reliability |
| DLS | Load origin; trigger and reset philosophy; absorbed or released energy; dynamic load history; parent structure; human factors; inspection after operation; fail-safe state |
| DCF | Representative deck laminate and core; penetration geometry; compression, shear, pullout and bending loads; seal and drainage details; corrosion couples; installation tolerances; proof and leak criteria |
| MAF | Rope type and diameter; tension; lead angles; motion speed; minimum bend radius; wear limit; backing structure; installation envelope; acceptance criteria |
| FLC | Named furler drum and lead geometry; rope diameter and construction; line-lay and stacking failure metrics; torque, chafe and cycle requirements; compatibility envelope |
| GDF | Measurands; reference geometry; calibration method; measurement uncertainty; operator workflow; repeatability and reproducibility target; liability boundary |

These gaps prevent product safety PASS or FAIL, commercial qualification, final cost, margin, grant eligibility and release conclusions.

## 4. Calculations

Scoring method:

- Commercial potential and market demand: 25 percent.
- MORFRAC strategy and customer fit: 20 percent.
- Competitive differentiation: 15 percent.
- Manufacturing cost and profitability: 15 percent.
- Mechanical innovation and IP potential: 10 percent.
- Development feasibility within 12 months: 10 percent.
- Grant suitability: 5 percent.
- Each known dimension is scored from 0 to 5.
- Unknown dimensions are null.
- Weighted score range = known weighted points / 100 to (known weighted points + 5 x unknown weight) / 100.
- A numerical range does not qualify a candidate.

Independent employee-hour estimate:

| ID | Work package | Low h | Expected h | High h | Expected constituent tasks, h |
| --- | --- | ---: | ---: | ---: | --- |
| TLF-1 | Requirements, interface, hazards and test route | 120 | 180 | 260 | use case 32 + requirements 40 + interfaces 32 + hazards 44 + route 32 |
| TLF-2 | Torque, mechanism, recovery and wear analysis | 220 | 320 | 460 | torque envelope 64 + clutch mechanism 80 + recovery and fail-safe 64 + tolerance and wear 64 + check 48 |
| TLF-3 | Concept CAD, DFM and BOM | 200 | 300 | 450 | architecture 48 + CAD 120 + DFM and BOM 56 + interface review 40 + design review 36 |
| TLF-4 | Representative-load rig and prototype support | 250 | 360 | 520 | rig specification 48 + drawings 96 + instrumentation and safety 56 + build support 96 + readiness 64 |
| TLF-5 | Overload, jam and endurance campaign | 250 | 390 | 600 | procedure 48 + commissioning 48 + overload and jam 96 + endurance 120 + data and check 78 |
| TLF-6 | Redesign, demonstrator and evidence report | 240 | 360 | 520 | failure review 56 + redesign 120 + integration 80 + verification 48 + report and review 56 |
| TLF total | 6 work packages | 1280 | 1910 | 2810 | Sum of TLF-1 to TLF-6 |
| DSS-1 | Use cases, state matrix, hazards and route | 150 | 220 | 320 | buyer use cases 40 + state matrix 48 + interfaces 40 + hazards 52 + route 40 |
| DSS-2 | Load paths, interlock architecture and failure analysis | 280 | 420 | 620 | load paths 72 + interlock architecture 96 + mis-selection and jam 64 + tolerance and wear 96 + variant comparison 40 + check 52 |
| DSS-3 | Concept CAD, DFM and BOM | 250 | 380 | 560 | architecture 64 + CAD 160 + DFM and BOM 64 + interface 52 + review 40 |
| DSS-4 | Dual-path rig and prototype support | 300 | 460 | 700 | specification 64 + drawings 120 + instrumentation and safety 64 + build support 128 + readiness 84 |
| DSS-5 | State, jam and endurance campaign | 300 | 480 | 750 | procedure 56 + commissioning 64 + mis-selection and jam 120 + endurance 160 + data 80 |
| DSS-6 | Redesign, demonstrator and evidence report | 290 | 450 | 680 | failure review 64 + redesign 160 + integration 96 + verification 64 + report 66 |
| DSS total | 6 work packages | 1570 | 2410 | 3630 | Sum of DSS-1 to DSS-6 |
| DLS-1 | Use cases, trigger requirements, hazards and route | 100 | 150 | 220 | use cases 32 + trigger requirements 32 + interfaces 28 + hazards 32 + route 26 |
| DLS-2 | Load, release, calibration and fail-safe analysis | 200 | 300 | 440 | load envelope 56 + release model 72 + energy screen 56 + fail-safe 64 + check 52 |
| DLS-3 | Concept CAD, DFM and BOM | 180 | 260 | 390 | architecture 48 + CAD 104 + DFM and BOM 48 + interface 32 + review 28 |
| DLS-4 | Calibration rig and prototype support | 220 | 320 | 470 | specification 48 + drawings 80 + instrumentation and safety 48 + build support 88 + readiness 56 |
| DLS-5 | Calibration, overload and repeatability campaign | 230 | 340 | 500 | procedure 40 + commissioning 44 + calibration 72 + overload and repeatability 112 + data 72 |
| DLS-6 | Redesign, demonstrator and evidence report | 220 | 330 | 480 | anomaly review 48 + redesign 112 + integration 72 + verification 44 + report 54 |
| DLS total | 6 work packages | 1150 | 1700 | 2500 | Sum of DLS-1 to DLS-6 |
| DCF-1 | Vessel family, interface, hazards and route | 110 | 160 | 240 | vessel family 32 + load needs 40 + interfaces 32 + hazards and leak 32 + route 24 |
| DCF-2 | Load path, laminate, joint, seal and corrosion analysis | 240 | 360 | 540 | load path 80 + laminate and core 80 + joint and compression 64 + seal and corrosion 64 + check 72 |
| DCF-3 | Concept CAD, DFM and installation definition | 180 | 270 | 400 | architecture 40 + CAD 112 + DFM and BOM 48 + installation 40 + review 30 |
| DCF-4 | Coupon, rig and prototype support | 240 | 360 | 540 | specification 56 + drawings 88 + instrumentation 48 + build support 104 + readiness 64 |
| DCF-5 | Combined load, leak and installation campaign | 240 | 360 | 540 | procedure 40 + commissioning 40 + load and leak 112 + installation cycles 80 + data 88 |
| DCF-6 | Redesign, demonstrator and evidence report | 200 | 300 | 450 | failure review 40 + redesign 104 + integration 64 + verification 40 + report 52 |
| DCF total | 6 work packages | 1210 | 1810 | 2710 | Sum of DCF-1 to DCF-6 |
| MAF-1 | Use case, rope, interface, hazards and route | 90 | 140 | 210 | use case 28 + load and rope needs 32 + interfaces 28 + hazards 28 + route 24 |
| MAF-2 | Rope force, bend, wear, joint and backing analysis | 210 | 320 | 480 | force envelope 64 + bend and chafe 72 + multi-axis joint 72 + backing 64 + check 48 |
| MAF-3 | Concept CAD, DFM and BOM | 170 | 250 | 380 | architecture 40 + CAD 96 + DFM and BOM 48 + rope interface 32 + review 34 |
| MAF-4 | Multi-angle rig and prototype support | 220 | 330 | 500 | specification 48 + drawings 80 + instrumentation 48 + build support 96 + readiness 58 |
| MAF-5 | Angle, load, wear and cycling campaign | 240 | 360 | 550 | procedure 40 + commissioning 40 + angle and load matrix 96 + wear cycling 112 + data 72 |
| MAF-6 | Redesign, demonstrator and evidence report | 190 | 290 | 430 | failure review 40 + redesign 96 + integration 64 + verification 40 + report 50 |
| MAF total | 6 work packages | 1120 | 1690 | 2550 | Sum of MAF-1 to MAF-6 |
| FLC-1 | Named interface, user problem, metrics and route | 90 | 140 | 210 | interface 32 + user problem 28 + metrics 28 + failure modes 28 + route 24 |
| FLC-2 | Line-lay geometry, friction, wear and tolerance analysis | 180 | 280 | 420 | geometry model 56 + line lay and stacking 64 + friction and wear 56 + tolerance 56 + check 48 |
| FLC-3 | Concept CAD, DFM and BOM | 160 | 240 | 360 | architecture 32 + CAD 96 + DFM and BOM 48 + interface 32 + review 32 |
| FLC-4 | Drum and lead rig and prototype support | 200 | 300 | 450 | specification 40 + drawings 72 + instrumentation 40 + build support 92 + readiness 56 |
| FLC-5 | Line-lay, cycling and wear campaign | 220 | 340 | 520 | procedure 40 + commissioning 40 + line-lay matrix 96 + cycling and wear 100 + data 64 |
| FLC-6 | Redesign, demonstrator and evidence report | 170 | 260 | 390 | failure review 32 + redesign 88 + integration 56 + verification 36 + report 48 |
| FLC total | 6 work packages | 1020 | 1560 | 2350 | Sum of FLC-1 to FLC-6 |
| GDF-1 | Workflow, measurands, operator and route | 80 | 120 | 180 | workflow 32 + measurands 24 + interface 24 + liability 20 + route 20 |
| GDF-2 | Measurement model, uncertainty and calibration architecture | 130 | 200 | 300 | measurement model 40 + uncertainty 40 + architecture 48 + calibration 40 + check 32 |
| GDF-3 | Concept CAD, adapters, DFM and BOM | 140 | 210 | 320 | architecture 32 + CAD 80 + adapters 40 + DFM and BOM 32 + review 26 |
| GDF-4 | Prototype and calibration setup | 160 | 240 | 360 | specification 32 + drawings 64 + calibration setup 40 + build support 72 + readiness 32 |
| GDF-5 | Operator repeatability and workflow campaign | 180 | 270 | 420 | procedure 32 + operator trials 64 + repeatability and reproducibility 80 + workflow 56 + data 38 |
| GDF-6 | Redesign, documentation and evidence report | 150 | 230 | 340 | gap review 32 + redesign 72 + documentation 48 + verification 32 + report 46 |
| GDF total | 6 work packages | 840 | 1270 | 1920 | Sum of GDF-1 to GDF-6 |

Low case basis: one representative interface, one prototype, one rig, one controlled campaign and one redesign loop with limited variants.

Expected case basis: two architecture or interface variants where relevant, one instrumented rig, repeated critical tests and one redesign loop.

High case basis: broader interface variation, rig revision, additional failure cases, repeat testing and two redesign loops.

12-month demonstrator sequence:

| ID | Controlled sequence | Duration | Numeric evaluation |
| --- | --- | ---: | --- |
| TLF | Months 1-2 requirements and hazards; 2-4 analysis; 3-6 rig and CAD; 6-9 overload, jam and endurance; 9-11 redesign; month 12 evidence package | 12 months | 12 <= 12 = PASS |
| DSS | Months 1-2 use cases and state matrix; 2-5 architecture; 4-7 rig; 7-10 state, jam and endurance; 10-11 redesign; month 12 evidence package | 12 months | 12 <= 12 = PASS |
| DLS | Months 1-2 trigger and fail-safe basis; 2-5 analysis and CAD; 4-7 rig; 7-9 calibration and overload; 9-11 redesign; month 12 evidence package | 12 months | 12 <= 12 = PASS |
| DCF | Months 1-2 geometry and load basis; 2-5 structural and sealing concept; 4-7 coupons and rig; 7-9 load and leak testing; 9-11 redesign; month 12 evidence package | 12 months | 12 <= 12 = PASS |
| MAF | Months 1-2 rope and load envelope; 2-5 analysis and CAD; 4-7 rig; 7-9 wear and cycling; 9-11 redesign; month 12 evidence package | 12 months | 12 <= 12 = PASS |
| FLC | Months 1-2 interface and failure metric; 2-4 geometry; 3-6 rig and prototype; 6-9 line-lay and wear tests; 9-11 redesign; month 12 evidence package | 12 months | 12 <= 12 = PASS |
| GDF | Months 1-2 workflow and measurands; 2-4 measurement architecture; 3-6 prototype; 6-8 calibration and operator trial; month 9 redesign; month 10 evidence package | 10 months | 10 <= 12 = PASS |

EUR 50,000 eligible employee engineering threshold:

- Break-even eligible employee rate = EUR 50,000 / employee engineering hours.
- Threshold condition: break-even eligible employee rate <= approved eligible employee rate = PASS.
- Approved eligible employee rate and eligible-cost treatment are missing.

| ID | Low hours rate, EUR/h | Expected hours rate, EUR/h | High hours rate, EUR/h | Result |
| --- | ---: | ---: | ---: | --- |
| TLF | 39.06 | 26.18 | 17.79 | NOT EVALUATED |
| DSS | 31.85 | 20.75 | 13.77 | NOT EVALUATED |
| DLS | 43.48 | 29.41 | 20.00 | NOT EVALUATED |
| DCF | 41.32 | 27.62 | 18.45 | NOT EVALUATED |
| MAF | 44.64 | 29.59 | 19.61 | NOT EVALUATED |
| FLC | 49.02 | 32.05 | 21.28 | NOT EVALUATED |
| GDF | 59.52 | 39.37 | 26.04 | NOT EVALUATED |

Weighted scoring:

| ID | Demand 25% | Fit 20% | Differentiation 15% | Profitability 15% | Innovation 10% | 12-month feasibility 10% | Grant 5% | Weighted range / 5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| TLF | null | 4 | 3 | null | 3 | 4 | null | 1.95 to 4.20 |
| DSS | null | 4 | 3 | null | 4 | 3 | null | 1.95 to 4.20 |
| DLS | null | 4 | 3 | null | 3 | 4 | null | 1.95 to 4.20 |
| DCF | null | 4 | 3 | null | 3 | 4 | null | 1.95 to 4.20 |
| MAF | null | 3 | 2 | null | 2 | 4 | null | 1.50 to 3.75 |
| FLC | null | 4 | 3 | null | 3 | 5 | null | 2.05 to 4.30 |
| GDF | null | 3 | 2 | null | 2 | 5 | null | 1.60 to 3.85 |

Example for FLC:

- Known weighted points = 4 x 20 + 3 x 15 + 3 x 10 + 5 x 10 = 205.
- Unknown weight = 25 + 15 + 5 = 45.
- Minimum = 205 / 100 = 2.05.
- Maximum = (205 + 5 x 45) / 100 = 4.30.

## 5. Results

Engineering and commercial screen:

| ID | Buyer hypothesis and recurring problem | Current alternative | Route-to-sale hypothesis | Manufacturability and repeatability | Main cost drivers | Decision |
| --- | --- | --- | --- | --- | --- | --- |
| TLF | Furler OEM, rigger, refit yard or offshore owner; overload, jam and loss of powered recovery | Existing manual override, operating procedure or full furler replacement | OEM integration or named-interface retrofit through riggers | Medium manufacturability; medium repeatability after interface freeze | Torque element, corrosion-resistant drive, bearings, seals, override, calibration and endurance | ADVANCE TO TARGETED EVIDENCE ONLY; strongest mechanical fit, but demand, prior art, safety and economics are open |
| DSS | Furler OEM, rigger, refit yard or owner using two bounded headsail systems; line or mechanism selection error | Separate furlers, manual line swaps, clutches and operating procedures | OEM architecture or vessel-family retrofit | Low to medium manufacturability; medium repeatability; high part and tolerance count | Interlocks, selector, dual load paths, bearings, corrosion materials, assembly and test | HOLD; complexity, mis-selection hazard and unverified buyer demand |
| DLS | Deck-hardware OEM, yard or operator; overload needs a defined mechanical response | Existing clutches, winch procedures, replaceable weak links or conservative hardware | OEM hardware module or retrofit station | Medium manufacturability; low to medium repeatability until load family is fixed | Calibrated element, high-load structure, reset or inspection feature, mounting variants and proof testing | HOLD; primary load-path liability, calibration and dynamic-load evidence are missing |
| DCF | Yard, builder, refit specialist or owner; deck penetrations need controlled compression, sealing and load transfer | Bespoke backing plates, core reinforcement, sealant and local fabrication | Yard-installed vessel-family kit or builder supply | Medium manufacturability; low to medium repeatability until deck family is fixed | Frame manufacture, seal system, corrosion-resistant fasteners, backing, installation tooling and test | ADVANCE TO TARGETED EVIDENCE ONLY; bounded structure and repeatable kit hypothesis, but geometry, load, leak, novelty, demand and economics are open |
| MAF | Rigger, deck-hardware OEM, yard or owner; changing lead direction creates bend, chafe and backing problems | Fairleads, organizers, turning blocks, low-friction rings and bespoke backing | Rigger-installed module or OEM component | High manufacturability; medium repeatability if one envelope is fixed | Rope-contact surfaces, pins or bushings, housing, backing and wear testing | HOLD; high ordinary-variant and low-friction-kit overlap risk |
| FLC | Furler OEM, service yard, rigger or owner; poor line lay and stacking at one drum and lead interface | Lead-angle adjustment, replacement drum, manual respooling and operating guidance | OEM cartridge or named-interface service retrofit | High manufacturability; medium to high repeatability after interface freeze | Precision geometry, wear material, interface adapters and cyclic test | ADVANCE TO TARGETED EVIDENCE ONLY; lowest bounded mechanism burden, but prior art, demand and economics are open |
| GDF | Rigger or service yard; inconsistent diagnosis of furler installation geometry | Expert inspection, manual measurement and manufacturer service | Professional tool sold to service network or internal diagnostic kit | High manufacturability; low to medium repeatable product value across interfaces | Gauges, adapters, calibration, traceability and documentation | REJECT FROM COMMERCIAL PRODUCT FINALIST TRACK; retain only as a possible validation tool because product demand and separation from a service workflow are not established |

Commercial evidence status:

| ID | Demand evidence | Price or willingness-to-pay | Likely unit cost | Annual volume | Margin |
| --- | --- | --- | --- | --- | --- |
| TLF | null; recurring constraint only | null | null; process route and BOM missing | null | null |
| DSS | null | null | null; architecture and BOM missing | null | null |
| DLS | null | null | null; load class, process route and BOM missing | null | null |
| DCF | null; recurring geometry and inspection constraint only | null | null; deck family, process route and BOM missing | null | null |
| MAF | null; recurring rope geometry constraint only | null | null; load class, material and BOM missing | null | null |
| FLC | null; recurring line-stacking constraint only | null | null; named interface, material and BOM missing | null | null |
| GDF | null; diagnostic uncertainty only | null | null; adapter family and calibration route missing | null | null |

Finalist result:

- Commercial finalists: 0.
- Required finalists: 3.
- Shortfall: 3.
- The longlist was replenished from five named candidates to seven candidates by adding FLC and GDF.
- No candidate satisfies the mandatory demand, MORFRAC sales and development fit, and viable economics gate.
- TLF, DCF and FLC are engineering validation priorities only. They are not commercial finalists and are not approved for development.
- Grant suitability remains null and cannot compensate for weak sales evidence.
- PROJECT_STORAGE_REQUIRED: the named project core is absent.
- The internal review may be retained in the authorised Engineering departmental review root.
- PROJECT_INDEX_UPDATE_UNAVAILABLE: no project index exists and no authorised index-update operation is available.

## 6. Governing Criterion

Governing criterion: credible demand and viable economics.

- Demand evidence is null for all seven candidates.
- Price or willingness-to-pay evidence is null for all seven candidates.
- Likely unit cost, annual volume and margin are null for all seven candidates.
- Commercial finalist requirement: demand evidence, MORFRAC sales and development fit, and viable economics must all be credible.
- Candidates meeting commercial finalist requirement: 0.
- Commercial finalist classification: FAIL.
- 12-month planning duration: PASS for the bounded demonstrator sequences only.
- EUR 50,000 eligible in-house employee engineering: NOT EVALUATED because the approved eligible employee rate and cost treatment are missing.
- Governing technical-development risk among the three validation priorities:
  - TLF: overload, jam, recovery and endurance safety.
  - DCF: parent-structure load path, deck-core damage, sealing and corrosion.
  - FLC: ordinary-variant and prior-art risk plus line wear and stacking performance.

## 7. Safety Assessment

- Required FoS: NOT APPLICABLE to this opportunity and planning screen.
- Yield FoS: NOT EVALUATED.
- Ultimate FoS: NOT EVALUATED.
- Bearing/PV FoS: NOT EVALUATED.
- Material FoS: NOT EVALUATED.
- Design margin: NOT EVALUATED.
- Governing safety utilization: NOT EVALUATED.
- Dynamic factor: none applied.
- Product safety PASS or FAIL: NOT EVALUATED.
- Missing loads, geometry, materials, boundary conditions, duty cycles and acceptance criteria prevent safety calculations.
- The demonstrators are controlled, non-production and non-service. No vessel use, proof load, hazardous live operation, endurance release, manufacture or production use is authorised.

## 8. Recommendations

Proceed only with targeted evidence work for TLF, DCF and FLC. Do not label them commercial finalists.

TLF next gate:

- Buyer and demand: validate one furler OEM or rigger workflow and independent recurrence.
- Technical: define one furler interface, rated torque envelope, overload and jam cases, manual recovery state, endurance target and test acceptance.
- Economics: freeze a representative BOM and process route before unit-cost work.
- Kill criteria: no distinct advantage over an existing manual override; failure to recover deterministically after overload or jam; unacceptable heat, wear or unintended release; no credible buyer problem or route to sale.

DCF next gate:

- Buyer and demand: validate one builder or refit-yard deck-penetration family and recurring installation or failure cost.
- Technical: define laminate, core, penetration geometry, load path, seal, corrosion environment, proof and leak metrics.
- Economics: define kit variant count, installation time and process route before unit-cost work.
- Kill criteria: required geometry remains bespoke per vessel; no measurable structural or sealing benefit; unacceptable deck-core damage or corrosion risk; no credible buyer problem or route to sale.

FLC next gate:

- Buyer and demand: validate one named furler interface and recurring line-stacking problem.
- Technical: define drum, lead, rope, cycle, torque, chafe and line-lay metrics; complete prior-art review.
- Economics: define cartridge material, process, adapter count and assembly time before unit-cost work.
- Kill criteria: ordinary OEM guide or lead-angle adjustment solves the problem; the concept duplicates the excluded low-friction retrofit; no measurable reduction in stacking or chafe; no credible buyer problem or route to sale.

Remaining decisions:

- DSS remains HOLD until a named two-sail buyer use case, prohibited-state definition and safe manual recovery case are evidenced.
- DLS remains HOLD until a named load family, dynamic load history, fail-safe trigger and post-event inspection basis are evidenced.
- MAF remains HOLD until a specific multi-axis load envelope proves differentiation from ordinary fairleads, organizers, blocks, rings and the existing low-friction kit.
- GDF is REJECTED from the commercial product finalist track unless evidence establishes a repeatable product purchase rather than a bespoke diagnostic service.
- Do not reopen the seawater manifold or any equivalent fluid-path variant.
- Costing and the funding owner must verify the eligible employee rate and cost treatment before any EUR 50,000 threshold result is classified PASS or FAIL.

## 9. Sources

- MORAAAAA-551 assigned task, issue UUID 27c02486-5962-467e-9801-bf18032bdf50, revision v02, handoff revision commercial-01.
- MORAAAAA-537 result, issue UUID 5c7645fb-8e69-42aa-a048-7091769dde34, comment 2208977d-b354-4363-b679-14caeb7bb41b.
- MORAAAAA-538 result, issue UUID 2b5e86b5-d393-4b93-9437-7dc9765f9716, comment ecfafde6-833f-405e-8964-623e4cd85085.
- 04_ENGINEERING/Calculations/Reviews/MORAAAAA-532_v02_MarketShortlistEngineeringCrosswalk.md, SHA-256 61c8dbcacfce36b35aa0497984cbab0d999027a77d8bd5cf9850cbfe64d33712.
- 08_PROJECTS/Active/LowFrictionSailHandlingSimplificationRetrofitKit/00_Project_Index.md, SHA-256 90c6bd9b1e909ce8aee909a7229809f148dfa5f2110efc55b3e7c516f834b307.
- 08_PROJECTS/Active/LowFrictionSailHandlingSimplificationRetrofitKit/05_Decisions/MORAAAAA-99_Decisions_PrototypeGate.md, SHA-256 84c21c022c44c12c5ec73e64955571442bdf125e7060232dcca3ba7aa407aece.
- 08_PROJECTS/Active/2609230 - MBXL15/00_Project_Index.md, SHA-256 72abc546017f89db532484d71005d066b9da45303db7d1ad83603de9b7b98a90.
- Source limitation: authorised Business and Strategy files named in the workplan were outside Engineering read scope and were not used. No public or external sources were used.

## Related Links

- [[04_ENGINEERING/Calculations/Reviews/MORAAAAA-532_v02_MarketShortlistEngineeringCrosswalk]]
- [[08_PROJECTS/Active/LowFrictionSailHandlingSimplificationRetrofitKit/05_Decisions/MORAAAAA-99_Decisions_PrototypeGate]]
- Paperclip issue MORAAAAA-551
- Paperclip issues MORAAAAA-537 and MORAAAAA-538
