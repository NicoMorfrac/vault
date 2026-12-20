---
type: engineering_review
source_agent: Engineering
created: 2026-12-20
audience: internal
confidentiality: internal
status: pending_review
as_of: 2026-12-20
issue_id: MORAAAAA-538
issue_uuid: 2b5e86b5-d393-4b93-9437-7dc9765f9716
revision: v01
project_revision: v02
related_findings:
  - mechanical_architecture_screen
  - in_house_effort_threshold
  - replacement_discovery_scope
related_concepts:
  - deck_hardware
  - onboard_internal_mechanical_systems
  - furling_units
related_projects:
  - Market evaluation for new product
related_reports:
  - 04_ENGINEERING/Calculations/Reviews/MORAAAAA-532_v02_MarketShortlistEngineeringCrosswalk.md
  - 08_PROJECTS/Active/LowFrictionSailHandlingSimplificationRetrofitKit/05_Decisions/MORAAAAA-99_Decisions_PrototypeGate.md
---

## 1. Problem Statement

Generate and screen a fresh set of mechanically led product-platform architectures for deck hardware, onboard internal mechanical systems and furling units.

The governing owner boundary is:

- Mechanical engineering must remain the product core.
- Electrical or electronic actuation may be optional and externally supplied only.
- Hydraulic actuation is permitted, but external hydraulic specialist hours are excluded from MORFRAC employee hours.
- A candidate may advance only if a coherent mechanical product remains when optional controls are removed or outsourced.
- The 12-month demonstrator scope must credibly contain enough eligible MORFRAC employee mechanical-engineering work to support an EUR 50,000 threshold. No employee rate is supplied or inferred.
- The five rejected v01 concepts, the four earlier Engineering archetypes and the frozen prior-development baseline are excluded.
- This review does not infer demand, willingness to pay, price, margin, certification, grant eligibility, production readiness or internal electronics capability.

This is an internal working analysis for replacement discovery. It is not detailed design, a product-safety assessment, certification evidence, a commercial case, production release, external communication or authority to contact suppliers.

## 2. Inputs and Assumptions

Inputs:

- Current issue MORAAAAA-538 and its owner-alignment boundary.
- Prior Engineering crosswalk MORAAAAA-532 v02.
- Prior low-friction sail-handling prototype gate MORAAAAA-99.
- MORFRAC block comparison project index.
- Forward-hatch roller Engineering review MORAAAAA-506 v01.
- Named active-project indices supplied in the approved workplan.

Frozen exclusions applied:

- Battery containment.
- Modular lifting attachments.
- Captured in-water cleaning.
- Chain-locker management.
- Mooring energy management.
- Sail-handling simplification and low-friction retrofit kits.
- Retrofit-only and serviceability-only variants.
- Current furling-boom partnership and upgrades.
- Bearing and block redesign.
- Forward-hatch roller redesign.
- Active-project themes.
- Generic engineering-to-manufacturing positioning.
- Prior crawler, mooring interface, water-treatment/capture and maneuvering-pod archetypes.

Planning assumptions used only to bound employee effort:

- Each candidate is a mutually exclusive 12-month demonstrator option.
- One representative geometry and one controlled non-service demonstrator are included.
- Low, expected and high hours are built from the stated task constituents. No blanket multiplier is used.
- Candidate-specific reusable preparation is separated from repeated prototype, rig, test and redesign work.
- Hours are MORFRAC employee mechanical-engineering hours only.
- External electrical, electronic, software, hydraulic-specialist, certification-body, supplier, laboratory and manufacturing hours are excluded.
- Mechanical definition of interfaces to external specialists is included because it is MORFRAC mechanical work.
- Concept definition, analytical models, concept CAD, mechanical rig design, test engineering, controlled testing, redesign and evidence reporting are included.
- Detailed design, final FEA, certification completion, tooling, supplier qualification, manufacturing validation, production documentation, vessel trials and release are excluded.
- No geometry, loads, materials, boundary conditions, duty cycles, acceptance limits or product safety factors are assumed.
- No dynamic factor is applied.
- Required structural or material FoS: NOT APPLICABLE because no product strength or material-limit calculation is performed.
- Prior hours are not reused. Prior records are used only to define exclusion and comparison boundaries.
- Hours are planning judgement. Evidence that would change them is listed in Section 3.

## 3. Missing Inputs

The following inputs are required before any product calculation, detailed test plan or safety conclusion:

- Target user, vessel class, installation envelope and representative configuration.
- Authoritative load origins, load cases, torque, pressure, flow, duty cycle, fatigue spectrum and abnormal cases as applicable.
- Controlled geometry and parent-structure or system interfaces.
- Material selections, corrosion exposure, manufacturing route and authorised material allowables.
- Acceptance criteria for function, strength, stiffness, leakage, wear, fatigue, fail-safe response and test repetition.
- Applicable flag, class, product-safety and vessel-system requirements.
- Demonstrator site, rig, instrumentation and hazardous-test availability.
- Named employee capacity and permitted external specialist support.
- Approved eligible MORFRAC employee cost rate and funding-owner confirmation of eligible-cost treatment.
- Evidence of internal capability for any work outside mechanical engineering. No such capability is assumed.
- Market evidence sufficient to select one representative configuration. No demand conclusion is made.

Candidate-specific missing inputs:

- D1 deck load-shedding station: rope types and diameters, line tensions, redirection geometry, release philosophy, allowable line travel, deck foundation, snapback zones and reset conditions.
- I1 seawater isolation manifold: branch functions, normal and abnormal flows, pressures, water-hammer cases, seawater temperature, debris, seacock and pump interfaces, fail-safe state and consequences of false isolation.
- I2 steering transfer unit: steering architecture, rudder torque and rate envelopes, backlash limits, primary and emergency drive interfaces, manual force limits, redundancy philosophy and loss-of-steering acceptance.
- F1 torque-limiting headsail furler: forestay and luff interfaces, sail torque envelope, drum geometry, line loads, allowable slip, brake holding torque, manual recovery load and corrosion duty.
- F2 dual-sail selector furler: two sail and luff interfaces, simultaneous load cases, selector state logic, allowable torque interruption, structural load path, interlock acceptance and emergency recovery sequence.

These missing inputs do not block architecture screening or bottom-up demonstrator-hour estimation. They block product safety PASS or FAIL, final design, certification completion and the EUR 50,000 threshold result.

## 4. Calculations

Screening method:

- Step 1: reject concepts that duplicate or rename a frozen exclusion.
- Step 2: require a bounded mechanical problem and a complete mechanical operating principle.
- Step 3: require the product to remain functional without optional electronic controls.
- Step 4: define load, kinematic, fluid and tribology interfaces.
- Step 5: bound one controlled 12-month demonstrator.
- Step 6: estimate MORFRAC employee hours from named work packages.
- Step 7: calculate the employee-rate threshold as 50000 / employee hours.
- Step 8: classify only the planning sequence numerically. Product safety and the EUR threshold remain NOT EVALUATED where required inputs are missing.

Rejected during fresh generation:

| Generated architecture | Screen result | Reason |
| --- | --- | --- |
| Retractable deck strongpoint family | REJECT | Too close to the frozen modular lifting-attachment scope |
| Low-friction multi-line deck organizer | REJECT | Recycles the frozen sail-handling simplification and bearing/block direction |
| Powered furling-boom drive package | REJECT | Recycles the current furling-boom partnership and makes external actuation central |
| Active hydraulic motion-control platform | REJECT | External specialist work would dominate and the product would not remain a coherent MORFRAC mechanical product without it |

Five architectures remain.

Candidate D1 - calibrated mechanical load-shedding deck station

- Bounded problem: prevent one overloaded running-rigging circuit from transferring an uncontrolled peak reaction into adjacent deck hardware while retaining a defined load path and manual recovery state.
- Operating principle: each line circuit acts through a calibrated cam, spring stack or replaceable mechanical fuse cartridge. Threshold travel changes the line path into a parked or limited-load state. A positive mechanical latch indicates the event and permits manual reset after unloading.
- Interfaces: rope tension and bend radius; deck-foundation shear, tension and moment; cam and pin contact; cartridge compression; latch kinematics; saltwater, grit, corrosion, wear and lubrication.
- Novelty versus frozen work: this is an overload-isolation station, not a low-friction kit, block or bearing redesign, mooring-energy device, lifting attachment or serviceability retrofit.
- Demonstrator boundary: one three-circuit bench/deck-foundation rig, two threshold cartridges, controlled quasistatic and transient-equivalent mechanical loading, one redesign loop and no vessel installation.
- Internal MORFRAC scope: system boundary, hazards, load-path model, mechanism architecture, concept CAD, prototype detailing, mechanical rig, test procedure, data reduction, redesign and report.
- External boundary: optional sensing and event logging may be externally supplied; external instrumentation and certification advice are excluded from employee hours. The mechanical station remains complete without them.

| ID | Stage | Deliverable, quantity 1 | Low h | Expected h | High h | Constituent tasks, low / expected / high h |
| --- | --- | --- | ---: | ---: | ---: | --- |
| D1-R1 | Reusable preparation | Requirements, hazards and acceptance basis | 100 | 140 | 200 | requirements 25/35/50 + hazards 25/35/50 + interfaces 25/35/50 + acceptance and review 25/35/50 |
| D1-R2 | Reusable preparation | Load-path and mechanism model | 150 | 220 | 320 | load cases 35/50/75 + mechanism model 45/70/100 + structural reactions 35/50/75 + sensitivity and check 35/50/70 |
| D1-R3 | Reusable preparation | Architecture and concept CAD | 180 | 260 | 380 | architecture variants 40/60/90 + concept CAD 70/100/145 + interfaces and tolerances 35/50/75 + DFM, assembly and review 35/50/70 |
| D1-I1 | Repeated incremental work | Prototype definition and build support | 170 | 250 | 360 | prototype detailing 60/90/130 + build drawings 50/70/100 + build support 35/55/80 + inspection and assembly review 25/35/50 |
| D1-I2 | Repeated incremental work | Mechanical rig and readiness | 220 | 320 | 460 | rig requirements 40/60/90 + rig design 80/115/160 + instrumentation interfaces 35/50/75 + safety and readiness 30/45/65 + build support 35/50/70 |
| D1-I3 | Repeated incremental work | Controlled test campaign | 200 | 300 | 450 | procedures 35/50/75 + setup 40/60/90 + trials 70/110/170 + data reduction 35/50/75 + anomaly and repeat 20/30/40 |
| D1-I4 | Repeated incremental work | Redesign, verification and evidence report | 190 | 280 | 420 | failure review 35/50/75 + redesign 65/100/150 + verification 35/50/75 + demonstrator integration 25/40/60 + report and check 30/40/60 |
| D1-T | Total | Employee mechanical engineering | 1210 | 1770 | 2590 | Sum of D1-R1 through D1-I4 |

Candidate I1 - passive pressure-differential seawater branch isolation manifold

- Bounded problem: isolate a ruptured or abnormal-flow seawater branch without requiring powered controls, while preserving manual override and testability.
- Operating principle: branch flow passes through a differential-pressure sensing piston or diaphragm mechanically linked to a latching shutoff spool. Abnormal differential pressure trips the branch closed. A mechanical selector provides test, reset and emergency bypass positions.
- Interfaces: seawater pressure and flow; water hammer; pump and seacock interfaces; spool, seat, seal and guide tribology; debris; corrosion; mounting loads; drainage and maintenance access.
- Novelty versus frozen work: this is a vessel utility isolation manifold, not chain-locker management, cleaning capture, water treatment, battery containment or retrofit-only service work.
- Demonstrator boundary: one three-branch hydraulic bench rig, interchangeable orifices and fault inserts, steady and transient fault tests, one redesign loop and no vessel installation.
- Internal MORFRAC scope: fluid requirements, hydraulic models, mechanical failure analysis, materials and sealing screen, architecture, concept CAD, rig, tests, redesign and report.
- External boundary: an external hydraulic specialist may review transient methods and an external electronics supplier may add monitoring. Those hours are excluded. The manifold trips, resets and bypasses mechanically.

| ID | Stage | Deliverable, quantity 1 | Low h | Expected h | High h | Constituent tasks, low / expected / high h |
| --- | --- | --- | ---: | ---: | ---: | --- |
| I1-R1 | Reusable preparation | Use cases, hazards and acceptance basis | 100 | 150 | 220 | use cases 25/40/60 + hazards 25/35/50 + interfaces 25/40/60 + acceptance and review 25/35/50 |
| I1-R2 | Reusable preparation | Hydraulic and transient model | 170 | 250 | 370 | hydraulic basis 35/50/75 + steady flow 40/60/90 + transient screen 45/70/105 + sensitivity and check 50/70/100 |
| I1-R3 | Reusable preparation | Materials, sealing and failure analysis | 130 | 190 | 280 | material compatibility 35/50/75 + sealing and tribology 35/50/75 + failure analysis 35/55/80 + review 25/35/50 |
| I1-R4 | Reusable preparation | Architecture and concept CAD | 180 | 260 | 380 | architecture 40/60/90 + concept CAD 70/100/145 + override and test features 35/50/75 + tolerances, DFM and review 35/50/70 |
| I1-I1 | Repeated incremental work | Hydraulic rig and prototype support | 210 | 310 | 450 | rig basis 40/60/90 + piping and fixture design 75/110/160 + prototype detail 45/70/100 + build support 30/45/65 + readiness 20/25/35 |
| I1-I2 | Repeated incremental work | Flow and fault test campaign | 190 | 290 | 430 | procedure 30/45/70 + setup and calibration 35/55/80 + flow and fault tests 75/120/180 + data reduction 30/40/60 + repeat and anomaly 20/30/40 |
| I1-I3 | Repeated incremental work | Redesign, verification and evidence report | 180 | 270 | 400 | failure review 30/45/65 + redesign 65/100/150 + verification 35/50/75 + demonstrator integration 20/30/45 + report and check 30/45/65 |
| I1-T | Total | Employee mechanical engineering | 1160 | 1720 | 2530 | Sum of I1-R1 through I1-I3 |

Candidate I2 - mechanical emergency steering drive transfer and torque-protection unit

- Bounded problem: transfer rudder-drive authority from a primary steering input to an emergency manual or hydraulic input without uncontrolled simultaneous engagement or overload.
- Operating principle: a mechanically interlocked dog clutch and one-way or torque-limiting coupling connect one selected input to one output. A positive selector blocks dual engagement. Overload protection disconnects or slips at a defined torque while a manual recovery path remains available.
- Interfaces: rudder torque and rate; gearbox or quadrant input; emergency hand or hydraulic input; shaft alignment; backlash; clutch contact; bearings, seals and lubrication; foundation reactions; corrosion and access.
- Novelty versus frozen work: this is a new onboard steering transfer product, not sail-handling, furling-boom, bearing/block, hatch-roller, mooring or generic manufacturing work.
- Demonstrator boundary: one reduced-speed representative-torque rig, primary and emergency input simulators, fault insertion, transfer and overload tests, one redesign loop and no vessel steering authority.
- Internal MORFRAC scope: requirements, torque and kinematic models, fail-safe analysis, architecture, concept CAD, structural and tribology screen, mechanical rig, prototype, tests, redesign and report.
- External boundary: an external hydraulic specialist may define a powered emergency input and an external controls supplier may add position indication. Their hours are excluded. Manual selection and torque protection remain mechanically complete.

| ID | Stage | Deliverable, quantity 1 | Low h | Expected h | High h | Constituent tasks, low / expected / high h |
| --- | --- | --- | ---: | ---: | ---: | --- |
| I2-R1 | Reusable preparation | Use cases, hazards and acceptance basis | 120 | 170 | 240 | use cases 30/40/55 + hazards 30/45/65 + interfaces 30/45/65 + acceptance and review 30/40/55 |
| I2-R2 | Reusable preparation | Torque, kinematic and fail-safe model | 180 | 270 | 400 | torque cases 40/60/90 + kinematics 45/70/105 + failure and fail-safe model 50/75/110 + sensitivity and check 45/65/95 |
| I2-R3 | Reusable preparation | Architecture and concept CAD | 220 | 320 | 460 | architecture variants 50/70/100 + concept CAD 85/125/180 + interlock and manual override 45/70/100 + tolerances, assembly and review 40/55/80 |
| I2-R4 | Reusable preparation | Structure, contact, fatigue and tribology screen | 190 | 280 | 420 | structural load path 50/75/115 + clutch and gear contact 50/75/115 + fatigue and wear 50/75/110 + corrosion, lubrication and check 40/55/80 |
| I2-I1 | Repeated incremental work | Mechanical rig and prototype support | 260 | 380 | 560 | rig requirements 45/65/95 + rig design 85/125/185 + prototype detail 60/90/135 + build support 45/65/95 + readiness 25/35/50 |
| I2-I2 | Repeated incremental work | Transfer and overload test campaign | 230 | 350 | 520 | procedures 35/55/80 + setup and calibration 40/60/90 + transfer and overload tests 90/145/220 + data reduction 40/55/80 + repeats and anomalies 25/35/50 |
| I2-I3 | Repeated incremental work | Redesign, verification and evidence report | 210 | 310 | 460 | failure review 35/50/75 + redesign 75/115/170 + verification 40/60/90 + demonstrator integration 25/35/50 + report and check 35/50/75 |
| I2-T | Total | Employee mechanical engineering | 1410 | 2080 | 3060 | Sum of I2-R1 through I2-I3 |

Candidate F1 - mechanically torque-limiting headsail furling unit with manual recovery

- Bounded problem: prevent excessive furling torque from being transferred into the sail, luff and forestay interfaces while retaining positive holding and manual recovery.
- Operating principle: a multi-stage friction or cam clutch limits input torque; a separate mechanical brake or anti-backdrive element holds the selected state. A manual recovery interface bypasses the drive input but not the structural load path.
- Interfaces: sail and luff torque; forestay axial and bending interfaces; furling line loads; drum kinematics; clutch and brake contact; shaft and housing reactions; seals, corrosion, wear and lubrication.
- Novelty versus frozen work: this is a complete new headsail furling unit, not a furling-boom partnership upgrade, low-friction retrofit kit or bearing/block redesign.
- Demonstrator boundary: one headsail-scale bench rig with representative torsional and axial interfaces, two clutch settings, furl and unfurl cycles, jam simulation, manual recovery, one redesign loop and no rig installation.
- Internal MORFRAC scope: requirements, load and torque models, mechanical architecture, concept CAD, structural and tribology screen, rig, prototype, controlled tests, redesign and report.
- External boundary: powered actuation, electronic torque sensing and data logging may be supplied externally. Their hours are excluded. Manual input, torque limiting, holding and recovery remain mechanical.

| ID | Stage | Deliverable, quantity 1 | Low h | Expected h | High h | Constituent tasks, low / expected / high h |
| --- | --- | --- | ---: | ---: | ---: | --- |
| F1-R1 | Reusable preparation | Use cases, hazards and acceptance basis | 110 | 160 | 230 | use cases 25/35/50 + hazards 30/45/65 + interfaces 30/45/65 + acceptance and review 25/35/50 |
| F1-R2 | Reusable preparation | Load, torque and clutch model | 160 | 240 | 350 | load and torque basis 40/60/90 + rope and sail geometry 35/55/80 + clutch and brake model 45/70/100 + sensitivity and check 40/55/80 |
| F1-R3 | Reusable preparation | Architecture and concept CAD | 210 | 300 | 440 | architecture 50/70/100 + concept CAD 80/115/170 + manual recovery and interlocks 45/65/95 + tolerances, DFM and review 35/50/75 |
| F1-R4 | Reusable preparation | Structure, tribology, fatigue and corrosion screen | 180 | 270 | 400 | structure 45/70/105 + tribology and contact 50/75/110 + fatigue and wear 45/70/105 + corrosion, lubrication and check 40/55/80 |
| F1-I1 | Repeated incremental work | Mechanical rig and prototype support | 240 | 360 | 520 | rig requirements 40/60/90 + rig design 75/115/165 + prototype detail 60/90/130 + build support 40/60/85 + readiness 25/35/50 |
| F1-I2 | Repeated incremental work | Furl, unfurl, jam and recovery test campaign | 220 | 330 | 490 | procedures 35/50/75 + setup 40/60/90 + torque and cycle tests 85/135/205 + data reduction 35/50/75 + repeat and anomaly 25/35/45 |
| F1-I3 | Repeated incremental work | Redesign, verification and evidence report | 200 | 300 | 450 | failure review 35/50/75 + redesign 70/110/165 + verification 40/60/90 + demonstrator integration 25/35/50 + report and check 30/45/70 |
| F1-T | Total | Employee mechanical engineering | 1320 | 1960 | 2880 | Sum of F1-R1 through F1-I3 |

Candidate F2 - mechanically interlocked dual-sail selector furling cassette

- Bounded problem: select and drive one of two independent furling drums while mechanically preventing simultaneous engagement and preserving a defined structural load path.
- Operating principle: two coaxial or parallel drums share a mechanically interlocked selector and brake. A positive dog clutch connects one drum at a time. The non-selected drum remains braked. Manual recovery can disengage the drive while retaining the structural support path.
- Interfaces: two luff and sail torque paths; stay or structural support interfaces; drum and selector kinematics; clutch and brake contact; housing and foundation reactions; seals, corrosion, fatigue, wear and lubrication.
- Novelty versus frozen work: this is a new selector-based headsail furling unit, not a boom-furling upgrade, sail-handling friction kit, bearing redesign or serviceability variant.
- Demonstrator boundary: one dual-drum bench cassette, two representative sail-torque simulators, selection under controlled unloaded and residual-load states, interlock fault insertion, cycle testing, one redesign loop and no rig installation.
- Internal MORFRAC scope: requirements, load-transfer and kinematic models, failure analysis, architecture, concept CAD, structure and tribology screen, rig, prototype, tests, redesign and report.
- External boundary: powered selection, position sensing and control logic may be externally supplied. Their hours are excluded. Manual selection, interlocking, braking and recovery remain mechanical.

| ID | Stage | Deliverable, quantity 1 | Low h | Expected h | High h | Constituent tasks, low / expected / high h |
| --- | --- | --- | ---: | ---: | ---: | --- |
| F2-R1 | Reusable preparation | Use cases, hazards and acceptance basis | 120 | 180 | 260 | use cases 30/45/65 + hazards 30/45/65 + interfaces 30/45/65 + acceptance and review 30/45/65 |
| F2-R2 | Reusable preparation | Load-transfer, selector and failure model | 210 | 310 | 460 | load-transfer cases 50/75/110 + selector kinematics 55/85/125 + interlock and failure model 60/90/135 + sensitivity and check 45/60/90 |
| F2-R3 | Reusable preparation | Architecture and concept CAD | 250 | 370 | 540 | architecture variants 55/85/125 + concept CAD 100/150/220 + selector, brake and interlock detail 55/80/115 + tolerances, assembly and review 40/55/80 |
| F2-R4 | Reusable preparation | Structure, tribology, fatigue and corrosion screen | 220 | 330 | 480 | structure 55/85/125 + contact and tribology 60/90/130 + fatigue and wear 60/90/130 + corrosion, lubrication and check 45/65/95 |
| F2-I1 | Repeated incremental work | Mechanical rig and prototype support | 280 | 420 | 620 | rig requirements 50/75/110 + rig design 90/140/205 + prototype detail 70/105/155 + build support 45/65/95 + readiness 25/35/55 |
| F2-I2 | Repeated incremental work | Selection, load-transfer and fault test campaign | 260 | 390 | 580 | procedures 40/60/90 + setup 45/70/105 + selector and load-transfer tests 105/165/245 + data reduction 40/55/85 + repeats and anomalies 30/40/55 |
| F2-I3 | Repeated incremental work | Redesign, verification and evidence report | 230 | 340 | 500 | failure review 40/60/90 + redesign 85/125/185 + verification 45/65/95 + demonstrator integration 25/35/50 + report and check 35/55/80 |
| F2-T | Total | Employee mechanical engineering | 1570 | 2340 | 3440 | Sum of F2-R1 through F2-I3 |

Employee-resource threshold calculation:

- Break-even eligible employee rate = EUR 50,000 / employee mechanical-engineering hours.
- A lower break-even rate is easier to satisfy, but no rate is assumed.
- External consultant hours counted toward the threshold = 0 h.

| Candidate | Low h | Expected h | High h | Break-even at low, EUR/h | Break-even at expected, EUR/h | Break-even at high, EUR/h | Threshold result |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| D1 | 1210 | 1770 | 2590 | 41.32 | 28.25 | 19.31 | NOT EVALUATED; approved eligible rate missing |
| I1 | 1160 | 1720 | 2530 | 43.10 | 29.07 | 19.76 | NOT EVALUATED; approved eligible rate missing |
| I2 | 1410 | 2080 | 3060 | 35.46 | 24.04 | 16.34 | NOT EVALUATED; approved eligible rate missing |
| F1 | 1320 | 1960 | 2880 | 37.88 | 25.51 | 17.36 | NOT EVALUATED; approved eligible rate missing |
| F2 | 1570 | 2340 | 3440 | 31.85 | 21.37 | 14.53 | NOT EVALUATED; approved eligible rate missing |

12-month demonstrator sequence:

| Candidate | Sequence | Planned duration | Numeric evaluation | Planning utilization |
| --- | --- | ---: | --- | ---: |
| D1 | Months 1-2 boundary and load model; 2-4 architecture; 4-6 prototype; 5-7 rig; 7-9 tests; 9-11 redesign; month 12 report | 12 months | 12 <= 12 = PASS | 1.00 |
| I1 | Months 1-2 boundary and hydraulic basis; 2-4 architecture; 4-6 prototype; 5-7 rig; 7-9 fault tests; 9-11 redesign; month 12 report | 12 months | 12 <= 12 = PASS | 1.00 |
| I2 | Months 1-2 boundary and torque model; 2-5 architecture and contact screen; 4-7 rig and prototype; 7-9 tests; 9-11 redesign; month 12 report | 12 months | 12 <= 12 = PASS | 1.00 |
| F1 | Months 1-2 boundary and torque model; 2-5 architecture and contact screen; 4-7 rig and prototype; 7-9 tests; 9-11 redesign; month 12 report | 12 months | 12 <= 12 = PASS | 1.00 |
| F2 | Months 1-2 boundary and load-transfer model; 2-5 architecture and contact screen; 4-7 rig and prototype; 7-9 tests; 9-11 redesign; month 12 report | 12 months | 12 <= 12 = PASS | 1.00 |

Independent estimate comparison:

- The five estimates were built independently from current deliverables.
- MORAAAAA-532 recorded expected hours from 1070 h to 1740 h for the rejected v01 concepts.
- D1 at 1770 h and I1 at 1720 h are comparable in scale but add new mechanism, rig and fail-safe work rather than reusing prior scope.
- I2 at 2080 h is higher because it includes safety-critical drive transfer, interlock, torque protection and representative-torque rig development.
- F1 at 1960 h is higher because it is a complete furling unit with clutch, brake, manual recovery and cycle testing, not a friction retrofit.
- F2 at 2340 h is highest because two structural and torque paths, selector interlocking and fault-state testing are required.
- These comparisons do not import prior hours into the new totals.

## 5. Results

Architecture screen:

| Candidate | Domain | Mechanical product without optional controls | Frozen-scope distinction | Low / expected / high employee h | 12-month planning result | Reconciliation status |
| --- | --- | --- | --- | --- | --- | --- |
| D1 calibrated load-shedding deck station | Deck hardware | Yes | Overload isolation, not friction, block, lifting or mooring work | 1210 / 1770 / 2590 | PASS | CONDITIONAL ADVANCE |
| I1 passive seawater branch isolation manifold | Onboard internal mechanical system | Yes | Utility isolation, not cleaning, capture, treatment or chain-locker work | 1160 / 1720 / 2530 | PASS | CONDITIONAL ADVANCE |
| I2 emergency steering drive transfer unit | Onboard internal mechanical system | Yes | New steering transfer and protection product | 1410 / 2080 / 3060 | PASS | CONDITIONAL ADVANCE |
| F1 torque-limiting headsail furling unit | Furling unit | Yes | Complete headsail unit, not boom upgrade or friction retrofit | 1320 / 1960 / 2880 | PASS | CONDITIONAL ADVANCE |
| F2 dual-sail selector furling cassette | Furling unit | Yes | New selector-based headsail unit, not boom, bearing or serviceability work | 1570 / 2340 / 3440 | PASS | CONDITIONAL ADVANCE |

Key safety and certification dependencies:

| Candidate | Key dependencies |
| --- | --- |
| D1 | Authoritative line loads; snapback and released-line zones; accidental trip prevention; deck-foundation loads; fatigue, corrosion, wear and manual reset safety; applicable flag, class and deck-hardware route |
| I1 | Flooding consequence; false-trip consequence; pressure, flow and water hammer; seacock and pump integration; material and seal compatibility; fail-safe state; applicable flag, class and vessel-piping route |
| I2 | Loss-of-steering consequence; dual-engagement prevention; torque and rate envelope; backlash; clutch and shaft fatigue; emergency manual force; applicable flag, class and steering-system route |
| F1 | Forestay and luff structural integrity; inadvertent furl or release; brake holding; overload and jam response; rotating-part guarding; line entanglement; fatigue, corrosion and applicable rigging route |
| F2 | Two load paths; selector interlock; residual-load selection; non-selected drum holding; simultaneous engagement prevention; emergency recovery; fatigue, corrosion and applicable rigging route |

Screen result:

- Candidate count: 5 <= 5 = PASS.
- External consultant hours included in employee totals: 0 <= 0 = PASS.
- Each candidate remains a coherent mechanical product without optional electronic controls.
- Each bounded sequence is 12 <= 12 = PASS.
- The EUR 50,000 threshold is NOT EVALUATED because the approved eligible employee rate and cost treatment are missing.
- Product safety is NOT EVALUATED.
- Demand, willingness to pay, price, margin, certification, grant eligibility and production readiness are NOT EVALUATED.
- The named project folder is absent. Project persistence and project-index update are unavailable. The approved standalone Engineering review root remains available.
- PROJECT_STORAGE_REQUIRED.
- PROJECT_INDEX_UPDATE_UNAVAILABLE.

## 6. Governing Criterion

- Governing screen criterion: a distinct mechanical product, within an owner-defined domain, that remains coherent without optional controls and has a bounded 12-month demonstrator programme.
- Mechanical-core criterion: MET for D1, I1, I2, F1 and F2.
- Frozen-scope distinction: MET for D1, I1, I2, F1 and F2.
- Planning-duration criterion: 12 <= 12 = PASS for all five candidates.
- Candidate-count criterion: 5 <= 5 = PASS.
- EUR 50,000 employee-resource criterion: NOT EVALUATED.
- Threshold condition: break-even eligible employee rate <= approved eligible employee rate = PASS. The approved rate is missing.
- Governing unresolved criterion: eligible employee cost rate and cost treatment.
- Overall classification: CONDITIONAL ADVANCE TO RECONCILIATION ONLY. No candidate is approved for development.

## 7. Safety Assessment

- Required FoS: NOT APPLICABLE to this architecture and effort screen.
- Yield FoS: NOT EVALUATED.
- Ultimate FoS: NOT EVALUATED.
- Bearing/PV FoS: NOT EVALUATED.
- Material FoS: NOT EVALUATED.
- Design margin: NOT EVALUATED.
- Governing utilization: NOT EVALUATED for product safety.
- Dynamic factor: none applied.
- Product safety PASS or FAIL: NOT EVALUATED because loads, geometry, materials, boundary conditions and acceptance criteria are missing.
- Planning-sequence classification: PASS for the bounded demonstrator schedule only.
- Demonstrators must remain controlled, non-production and non-service. No vessel use, load-rated service, flooding test on a vessel, steering authority, rig installation, proof load, endurance release or powered-control operation is authorised by this review.

## 8. Recommendations

Recommend the following five candidates for owner, Strategy, Costing and funding-owner reconciliation only:

1. I2 mechanical emergency steering drive transfer and torque-protection unit.
2. F1 mechanically torque-limiting headsail furling unit with manual recovery.
3. I1 passive pressure-differential seawater branch isolation manifold.
4. D1 calibrated mechanical load-shedding deck station.
5. F2 mechanically interlocked dual-sail selector furling cassette.

The order reflects mechanical product coherence, distinction from frozen work and bounded demonstrator definition. It does not represent demand, price, margin, certification, grant fit or production ranking.

Before any candidate advances beyond reconciliation:

- Costing and the funding owner must confirm the approved eligible MORFRAC employee rate and cost treatment.
- The selected candidate must satisfy break-even eligible rate <= approved eligible rate.
- The owner must select one target use case and representative configuration.
- Engineering inputs in Section 3 must be supplied before product calculations or safety conclusions.
- External specialist packages must remain separate and must not be counted toward the EUR 50,000 in-house threshold.

No external contact, supplier approach, submission, spending, production, commitment or release is recommended or authorised.

## 9. Sources

- MORAAAAA-538 task description, issue UUID 2b5e86b5-d393-4b93-9437-7dc9765f9716, read 2026-12-20.
- 04_ENGINEERING/Calculations/Reviews/MORAAAAA-532_v02_MarketShortlistEngineeringCrosswalk.md, SHA-256 61c8dbcacfce36b35aa0497984cbab0d999027a77d8bd5cf9850cbfe64d33712.
- 08_PROJECTS/Active/LowFrictionSailHandlingSimplificationRetrofitKit/00_Project_Index.md, SHA-256 90c6bd9b1e909ce8aee909a7229809f148dfa5f2110efc55b3e7c516f834b307.
- 08_PROJECTS/Active/LowFrictionSailHandlingSimplificationRetrofitKit/05_Decisions/MORAAAAA-99_Decisions_PrototypeGate.md, SHA-256 84c21c022c44c12c5ec73e64955571442bdf125e7060232dcca3ba7aa407aece.
- 08_PROJECTS/Active/MORFRACBlockVsCompetitor/00_Project_Index.md, SHA-256 4e0b712a0c23882f4243c4de3a032aa7f240dac676b78c4a84d1330946f35f4d.
- 08_PROJECTS/Active/MORFRAC-B2B-Engineering-to-Manufacturing/00_Project_Index.md, SHA-256 cd6fb8ae14998d5688babc5a62881c4d351aec0061aa7a2d1f40a175df91e658.
- 08_PROJECTS/Active/Farr optimization hub/00_Project_Index.md, SHA-256 6d68b3d6d1b69dcf2a8065de73d5793aa63afb54831c0df70b24e31821073b19.
- 08_PROJECTS/Active/2609230 - MBXL15/00_Project_Index.md, SHA-256 72abc546017f89db532484d71005d066b9da45303db7d1ad83603de9b7b98a90.
- 08_PROJECTS/Active/Australian Market Development/00_Project_Index.md, SHA-256 06ae40f16b97450e721940c41f2f01d12d55b74ce1531623e08db9692f0ded28.
- 04_ENGINEERING/Calculations/Reviews/MORAAAAA-506_v01_ForwardHatchRollerReview.md, SHA-256 7d07ee5de058096c69b31c9f0908a9a03e6e24068aaac377ffc2114c5371412f.
- Source limitation: Product Incubation and Strategy files in 05_BUSINESS were outside the Engineering reader boundary. Their contents were not used. The current task and MORAAAAA-532 provided the controlling exclusion and prior-archetype evidence.
- No external sources or hidden technical data were used.

## Related Links

- [[04_ENGINEERING/Calculations/Reviews/MORAAAAA-532_v02_MarketShortlistEngineeringCrosswalk]]
- [[08_PROJECTS/Active/LowFrictionSailHandlingSimplificationRetrofitKit/05_Decisions/MORAAAAA-99_Decisions_PrototypeGate]]
- [[04_ENGINEERING/Calculations/Reviews/MORAAAAA-506_v01_ForwardHatchRollerReview]]
- Paperclip issue MORAAAAA-538
