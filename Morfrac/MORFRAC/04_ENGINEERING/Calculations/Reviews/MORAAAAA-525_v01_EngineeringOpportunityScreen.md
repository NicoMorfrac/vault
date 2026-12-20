---
type: engineering_review
source_agent: Engineering
created: 2026-12-20
audience: internal
confidentiality: internal
status: pending_review
as_of: 2026-12-20
issue: MORAAAAA-525
issue_uuid: 052abcc7-49fc-4a36-94fa-ab981960063f
revision: v01
related_findings:
  - new_platform_archetypes_screened
  - demonstrator_effort_rebuilt_bottom_up
  - phase_2_inputs_required
  - project_storage_required
related_concepts:
  - hull_inspection_controlled_cleaning_crawler
  - active_energy_absorbing_mooring_interface
  - modular_marine_water_treatment_capture_platform
  - deployable_electric_auxiliary_maneuvering_pod
related_projects: []
related_reports:
  - MORAAAAA-99_Decisions_PrototypeGate
  - MORAAAAA-103_Bearing_BlockComparison
  - MORAAAAA-506_v01_ForwardHatchRollerReview
  - MORAAAAA-508_v01_ForwardHatchRollerFEAStrategy
---

# Engineering Opportunity-Space and One-Year Feasibility Screen

## 1. Problem Statement

- Identify 3 to 5 credible MORFRAC-aligned product-platform archetypes for later market evaluation.
- Exclude or materially distinguish the following known work: sail-handling simplification and low-friction retrofit kits; retrofit or serviceability risk-reduction offers; furling-boom partnership or upgrades; bearing or block comparison and redesign; forward-hatch roller redesign; active project themes; and generic engineering-to-manufacturing positioning.
- Define for each retained archetype its function, system boundary, technical uncertainties, engineering activities, interfaces, likely certification questions, and a credible 12-month screening-demonstrator sequence.
- Build employee engineering hours from work-package activities for later Costing. No rates are used and EUR 50,000 is not forced.
- Separate a screening demonstrator from detailed design, conformity assessment, certification, production tooling, manufacturing release, and product release.
- This is an internal working engineering screen. It is not market validation, a novelty or freedom-to-operate opinion, a legal conclusion, a design approval, a certification plan, or a release.
- No CAD or FEA was executed. No supplier contact, external communication, purchasing, prototype manufacture, vessel trial, production action, or release was performed.
- The named project folder "Market evaluation for new product" is absent. The approved workplan authorises this standalone Engineering review in the departmental review root. PROJECT_STORAGE_REQUIRED applies only if later filing into a project is requested. No project index is changed.

## 2. Inputs and Assumptions

- Authorised task: MORAAAAA-525, originating from MORAAAAA-523.
- Workplan novelty exclusions and internal scope are taken from exact comment ae229cfb-693c-4611-8be5-c224c2367278 on issue 9706b33b-92cc-4e98-b418-315ca44c4be0.
- Existing Engineering evidence confirms that sail-handling retrofit, bearing or block redesign, and forward-hatch roller redesign are existing themes and are excluded.
- Three listed strategic-intelligence files and two management knowledge files were denied by the scoped connector as outside the Engineering role. They are not used as evidence in this report and were not accessed through another route.
- The archetypes are engineering hypotheses for later market reconciliation. Buyer demand, willingness to pay, competitor position, prior art, protectable novelty, and grant eligibility are not established here.
- The 12-month target is a screening demonstrator that proves selected technical risk reductions under controlled conditions. It is not a production-intent prototype.
- One competent cross-functional team is assumed for planning. Work packages overlap where interfaces permit. Actual MORFRAC availability is an open Phase 2 input.
- Employee engineering hours include engineering definition, calculations and models, future CAD definition, prototype and test engineering, data reduction, coordination, and independent check.
- Employee engineering hours exclude bought parts, laboratories, travel, supplier effort, external certification bodies, tooling, manufacturing labour, marketing, grant writing, legal or IP work, detailed certification evidence, production documentation, and release.
- Low case: one representative configuration, available test infrastructure, standard critical components, one alpha build, one beta demonstrator, and no major redesign after beta integration.
- Expected case: two representative operating states, dedicated instrumentation, one alpha and one beta build, one planned redesign loop, and one independent technical review.
- High case: three representative configurations, one custom critical subsystem, two redesign loops, environmental or endurance repeats, and additional safety analysis. It still excludes detailed certification, tooling, and release.
- Hours are independent judgement estimates from deliverable quantities and task content. Prior project totals and rates were not reused.
- No dynamic factor, design load, material allowable, or safety factor is assumed because this report performs no product design calculation.
- Archetype A, hull inspection and controlled-cleaning crawler:
  - Function: inspect submerged hull surfaces, map condition, perform controlled cleaning, and retain removed debris for shoreside handling.
  - System boundary: crawler chassis, adhesion and traction, cleaning head, debris capture, cameras and sensors, tether or onboard power, communications, operator station, and test fixtures.
  - Excluded boundary: marina infrastructure, hull coating approval, autonomous open-water operation, waste-disposal service, and vessel release.
  - Material differentiation: a mobile electromechanical product with debris capture and controlled surface interaction, not a retrofit or serviceability consulting offer.
- Archetype B, active energy-absorbing mooring interface:
  - Function: limit transient mooring-line peak load using a fail-safe mechanical energy absorber with load measurement and optional controlled damping.
  - System boundary: vessel-side and berth-side attachments, load path, spring or damper element, travel limits, sensors, controller where used, data logging, guards, and test rig.
  - Excluded boundary: berth structural design, vessel cleat certification, mooring-line supply, marina operating procedure, and production installation.
  - Material differentiation: a physical load-control platform; a sensor-only logger or generic risk-reduction service is excluded.
- Archetype C, modular marine water treatment and capture platform:
  - Function: treat selected onboard contaminated-water streams and retain separated oil, particles, or plastics for controlled disposal.
  - System boundary: defined inlet stream, pump, separator or filter modules, sensors, controls, containment cartridge or tank, cleanable housing, power, and closed-loop test rig.
  - Excluded boundary: blackwater treatment in the first demonstrator, potable-water claims, overboard-discharge approval, vessel plumbing beyond defined interfaces, and production type approval.
  - Material differentiation: a configurable physical separation and containment product, not a generic environmental assessment.
- Archetype D, deployable electric auxiliary maneuvering pod:
  - Function: provide temporary low-speed auxiliary thrust and maneuvering for a defined recreational-craft class.
  - System boundary: deployment mechanism, structural attachment, pod and propulsor, motor and controller, DC supply or battery interface, cooling, sealing, controls, emergency stop and retract functions, and tank or dock test fixtures.
  - Excluded boundary: primary propulsion, high-speed operation, hull redesign, production battery pack, vessel certification, and released sea trials.
  - Material differentiation: a new propulsion and deployment platform; it does not modify sail handling, blocks, hatch rollers, keels, or furling booms.

## 3. Missing Inputs

- Common Phase 2 validation inputs:
  - Intended buyer, operator, use case, vessel class and size range.
  - Target market jurisdictions, installation status, and whether the product is portable, installed, or a partly completed assembly.
  - Quantified baseline and target performance with an acceptance method.
  - Authoritative geometry, interfaces, loads and load origin, duty cycle, environment, service life, misuse cases, and maintenance concept.
  - Approved material and component property data for the exact process and environment.
  - Safety factors, failure-mode acceptance criteria, allowable deflection, leakage, temperature, noise, emissions, contamination, and reliability limits as applicable.
  - Test-site availability, representative vessel or fixture, instrumentation capability, data quality requirements, and permitted demonstration conditions.
  - Approved internal employee cost rates and eligible-cost treatment. These are required before EUR 50,000 can be classified as met.
  - Market evidence, competitor evidence, prior art, protectable technical difference, and legal or IP review.
  - Applicable standard and conformity-assessment route confirmed by a qualified owner. The legal sources in Section 9 frame questions only.
- Archetype A specific:
  - Hull curvature and coating families; target fouling type; permitted surface pressure, shear and material removal; adhesion margin; water depth and current; tether limits; debris-capture efficiency; cleaning-quality metric; and waste classification.
- Archetype B specific:
  - Mooring arrangement; vessel displacement; line properties; berth motion; wind, wave and wake spectra; target peak-load reduction; allowable travel; attachment limits; fail-safe state; cycle spectrum; corrosion envelope; and whether stored pressure exceeds regulatory thresholds.
- Archetype C specific:
  - One first-release stream selected from oily bilge, greywater, or particulate and microplastic capture; contaminant distribution; flow and batch size; temperature; salinity; cleaning chemicals; target retention; pressure-drop limit; fouling rate; waste-cartridge handling; and whether any effluent discharge is claimed.
- Archetype D specific:
  - Vessel displacement and hull form; required thrust and maneuver; operating speed and duration; water depth; propulsor clearance; attachment load path; available DC voltage and energy; thermal limits; ingress requirement; entanglement cases; emergency retraction; and installation class.
- Source limitations:
  - No market shortlist from the other Phase 1 work packages was available in this task.
  - Empty or minimal active-project indices do not establish technical scope beyond their project names.
  - Public regulatory sources do not determine exact product classification or standard applicability.

## 4. Calculations

- Effort total for each concept:
  - H_low = sum of independently estimated low work-package hours.
  - H_expected = sum of independently estimated expected work-package hours.
  - H_high = sum of independently estimated high work-package hours.
- EUR 50,000 employee-engineering threshold test:
  - Break-even loaded employee rate = EUR 50,000 / employee engineering hours.
  - This is a threshold calculation only. It is not a MORFRAC rate, a grant-eligibility conclusion, or a cost estimate.
- Every row has quantity 1; hours per unit equal person-hours. Expected decompositions sum to the expected row allowance.

**Archetype A: hull inspection and controlled-cleaning crawler**

| Phase | Work package | Accountable discipline | Deliverable, quantity 1 | Low h | Expected h | High h | Expected decomposition |
| --- | --- | --- | --- | ---: | ---: | ---: | --- |
| 1 | A1 requirements and hazard basis | Systems Engineering | Requirements, use cases, preliminary hazard and compliance map | 90 | 120 | 160 | requirements 24 + use cases and hazards 28 + compliance map 24 + test objectives 24 + review 20 = 120 |
| 1 | A2 adhesion, traction and tether model | Mechanical Engineering | Analytical model and sensitivities | 120 | 160 | 220 | geometry and cases 32 + adhesion and hydrodynamics 48 + traction and tether 32 + sensitivities 24 + report 24 = 160 |
| 1 | A3 mechatronic architecture | Mechatronics | Power, actuation, thermal, sealing and tether architecture | 140 | 190 | 260 | actuator and power 40 + electrical and control interfaces 40 + thermal 32 + sealing and tether 32 + interfaces 24 + review 22 = 190 |
| 2 | A4 prototype definition | Mechanical and CAD | Alpha and beta definition, drawings and BOM | 220 | 300 | 420 | assembly layout 80 + functional modules 70 + sealing and tether 50 + drawings and BOM 50 + review 30 + revision 20 = 300 |
| 2 | A5 controls and localisation | Controls and Software | Control, sensing, operator UI and logging | 180 | 260 | 380 | control 60 + sensing and localisation 60 + UI and logging 48 + safety states 48 + integration 24 + review 20 = 260 |
| 3 | A6 alpha rig and controlled tests | Prototype and Test Engineering | Instrumented tank rig, alpha tests and report | 200 | 280 | 400 | build support 60 + rig and instrumentation 80 + tests 80 + troubleshooting 40 + report 20 = 280 |
| 3 | A7 beta integration and demonstrator | Systems and Test Engineering | Integrated beta and representative controlled demonstration | 240 | 340 | 480 | beta changes 80 + integrated test 90 + representative demonstration 80 + data and report 50 + review 40 = 340 |
| 4 | A8 coordination and independent check | Project Engineering and QA | Coordination, reviews, independent check and issue control | 90 | 130 | 180 | coordination 48 + design reviews 42 + independent check 24 + document control 16 = 130 |
|  |  |  | Activity total | 1280 | 1780 | 2500 |  |

**Archetype B: active energy-absorbing mooring interface**

| Phase | Work package | Accountable discipline | Deliverable, quantity 1 | Low h | Expected h | High h | Expected decomposition |
| --- | --- | --- | --- | ---: | ---: | ---: | --- |
| 1 | B1 requirements, load spectrum and hazards | Systems Engineering | Requirements, load-case register, hazard and compliance map | 100 | 140 | 190 | use cases 28 + load cases 32 + hazards 28 + compliance 28 + review 24 = 140 |
| 1 | B2 mooring dynamics model | Naval and Mechanical Engineering | Nonlinear dynamic model and control concept | 140 | 200 | 280 | load cases 40 + nonlinear model 60 + damping or control law 40 + sensitivities 36 + report 24 = 200 |
| 1 | B3 load path, fatigue and corrosion screen | Structural Engineering | Preliminary strength, travel, fatigue and durability basis | 150 | 210 | 300 | load path 40 + stress and fatigue 55 + corrosion and material screen 45 + fail-safe and overtravel 40 + report 30 = 210 |
| 2 | B4 sensing, control and fail-safe architecture | Mechatronics and Controls | Instrumentation, control, power and safe-state definition | 140 | 200 | 290 | sensors 44 + control 48 + electrical 40 + fail-safe 36 + HMI 20 + review 12 = 200 |
| 2 | B5 prototype definition | Mechanical and CAD | Full-scale prototype definition, drawings and BOM | 180 | 260 | 380 | architecture 70 + mechanism 60 + interfaces 50 + drawings and BOM 50 + review 30 = 260 |
| 3 | B6 test rig and cyclic testing | Test Engineering | Full-scale load rig, cycle tests and report | 240 | 340 | 480 | rig definition 70 + build support 80 + cycle tests 100 + troubleshooting 60 + report 30 = 340 |
| 3 | B7 demonstrator integration | Systems and Test Engineering | Representative berth or simulator demonstration | 180 | 260 | 380 | integration 70 + representative cases 80 + demonstration 60 + data 30 + review 20 = 260 |
| 4 | B8 coordination and independent check | Project Engineering and QA | Coordination, reviews, independent check and issue control | 90 | 130 | 180 | coordination 48 + design reviews 42 + independent check 24 + document control 16 = 130 |
|  |  |  | Activity total | 1220 | 1740 | 2480 |  |

**Archetype C: modular marine water treatment and capture platform**

| Phase | Work package | Accountable discipline | Deliverable, quantity 1 | Low h | Expected h | High h | Expected decomposition |
| --- | --- | --- | --- | ---: | ---: | ---: | --- |
| 1 | C1 stream requirements, hazards and compliance | Systems and Process Engineering | Selected stream basis, hazards, compliance and test objectives | 120 | 170 | 240 | stream definition 36 + hazards 38 + compliance 36 + test objectives 36 + review 24 = 170 |
| 1 | C2 process model and test matrix | Process Engineering | Mass balance, pressure-flow model and separation test plan | 160 | 230 | 320 | mass balance 50 + pressure and flow 50 + separation and filtration 50 + sensitivities 40 + matrix and report 40 = 230 |
| 2 | C3 hydraulic, mechanical and electrical architecture | Mechanical and Electrical Engineering | Pumps, manifolds, housings, power and interface definition | 140 | 200 | 280 | hydraulics 50 + mechanical 45 + electrical 40 + materials 35 + interfaces 30 = 200 |
| 2 | C4 sensing and controls | Controls Engineering | Sensors, control, logging and fault response | 120 | 170 | 250 | sensors 40 + control 45 + logging 35 + fault response 30 + review 20 = 170 |
| 2 | C5 modular prototype definition | Mechanical and CAD | Module, containment, drawings and BOM | 180 | 260 | 380 | modules 70 + housing and manifold 55 + cartridge and waste 45 + drawings and BOM 55 + review 35 = 260 |
| 3 | C6 bench rig and subcomponent tests | Process and Test Engineering | Instrumented rig and controlled-feed tests | 240 | 360 | 520 | rig and instrumentation 80 + subcomponent tests 100 + controlled-feed tests 100 + troubleshooting 50 + report 30 = 360 |
| 3 | C7 integrated demonstrator and endurance | Test Engineering | Closed-loop integrated endurance demonstration | 260 | 380 | 560 | integrated build 90 + endurance 120 + containment 80 + cleanability 50 + data 40 = 380 |
| 3 | C8 data, reliability and engineering report | Systems and Reliability Engineering | Data-quality review, reliability screen and report | 120 | 170 | 240 | data quality 50 + reliability 40 + result report 50 + review 30 = 170 |
| 4 | C9 coordination and independent check | Project Engineering and QA | Coordination, reviews, independent check and issue control | 90 | 130 | 180 | coordination 48 + design reviews 42 + independent check 24 + document control 16 = 130 |
|  |  |  | Activity total | 1430 | 2070 | 2970 |  |

**Archetype D: deployable electric auxiliary maneuvering pod**

| Phase | Work package | Accountable discipline | Deliverable, quantity 1 | Low h | Expected h | High h | Expected decomposition |
| --- | --- | --- | --- | ---: | ---: | ---: | --- |
| 1 | D1 mission, requirements, hazards and compliance | Systems Engineering | Mission profile, requirements, hazards and compliance map | 120 | 170 | 240 | mission 34 + hazards 40 + compliance 36 + test objectives 36 + review 24 = 170 |
| 1 | D2 propulsion and hydrodynamic model | Naval and Mechanical Engineering | Thrust-power model and propulsor screen | 180 | 260 | 380 | resistance and thrust 60 + propulsor map 70 + cavitation and efficiency 50 + sensitivities 50 + report 30 = 260 |
| 1 | D3 deployment structure and load path | Structural Engineering | Deployment loads, strength, stability and fail-safe screen | 170 | 240 | 350 | deployment loads 50 + strength and stability 60 + attachments 50 + fail-safe 50 + review 30 = 240 |
| 2 | D4 power, battery and thermal architecture | Electrical and Thermal Engineering | Energy, DC protection, thermal and interface definition | 180 | 260 | 380 | energy balance 55 + battery and DC 55 + thermal 50 + protection 45 + architecture 20 + review 35 = 260 |
| 2 | D5 control and safety-state architecture | Controls Engineering | Control, HMI, sensors, emergency stop and retract logic | 140 | 210 | 300 | control 50 + HMI 45 + safety states 45 + sensors 40 + review 30 = 210 |
| 2 | D6 prototype definition | Mechanical and CAD | Pod and deployment prototype definition, drawings and BOM | 240 | 340 | 480 | assembly 90 + mechanism 70 + pod and sealing 60 + drawings and BOM 70 + review 30 + revision 20 = 340 |
| 3 | D7 pod and motor bench tests | Electrical and Test Engineering | Instrumented propulsion, thermal and ingress tests | 240 | 360 | 520 | bench rig 80 + motor and pod 100 + thermal and ingress 90 + troubleshooting 60 + report 30 = 360 |
| 3 | D8 integrated tank or dock demonstrator | Systems and Test Engineering | Integrated controlled demonstration with emergency cases | 280 | 420 | 620 | integration 100 + tank or dock tests 120 + load and emergency cases 100 + demonstration 60 + data 40 = 420 |
| 3 | D9 data, reliability and engineering report | Systems and Reliability Engineering | Data reduction, reliability screen and report | 120 | 180 | 260 | data 60 + reliability 50 + report 50 + review 20 = 180 |
| 4 | D10 coordination and independent check | Project Engineering and QA | Coordination, reviews, independent check and issue control | 100 | 150 | 210 | coordination 55 + design reviews 45 + independent check 30 + document control 20 = 150 |
|  |  |  | Activity total | 1770 | 2590 | 3740 |  |

- Expected phase reconciliation:

| Concept | Phase 1 definition and analysis h | Phase 2 architecture and prototype definition h | Phase 3 build, test and demonstration h | Phase 4 coordination and check h | Expected total h |
| --- | ---: | ---: | ---: | ---: | ---: |
| A crawler | 470 | 560 | 620 | 130 | 1780 |
| B mooring interface | 550 | 460 | 600 | 130 | 1740 |
| C water treatment and capture | 400 | 630 | 910 | 130 | 2070 |
| D maneuvering pod | 670 | 810 | 960 | 150 | 2590 |

- Expected discipline reconciliation:

| Concept | Systems, project, QA and report h | Mechanical, naval, process, CAD or mechatronics h | Electrical or controls h | Test and integration h | Expected total h |
| --- | ---: | ---: | ---: | ---: | ---: |
| A crawler | 250 | 650 | 260 | 620 | 1780 |
| B mooring interface | 270 | 670 | 200 | 600 | 1740 |
| C water treatment and capture | 470 | 690 | 170 | 740 | 2070 |
| D maneuvering pod | 500 | 840 | 470 | 780 | 2590 |

- EUR 50,000 threshold calculation:

| Concept | Low h | Expected h | High h | Break-even rate at low h, EUR/h | Break-even rate at expected h, EUR/h | Break-even rate at high h, EUR/h |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A crawler | 1280 | 1780 | 2500 | 39.06 | 28.09 | 20.00 |
| B mooring interface | 1220 | 1740 | 2480 | 40.98 | 28.74 | 20.16 |
| C water treatment and capture | 1430 | 2070 | 2970 | 34.97 | 24.15 | 16.84 |
| D maneuvering pod | 1770 | 2590 | 3740 | 28.25 | 19.31 | 13.37 |

- Threshold classification:
  - All four retained archetypes could credibly require at least EUR 50,000 of employee engineering if the approved eligible loaded employee rate is at or above the applicable break-even rate.
  - Archetypes C and D have the strongest threshold resilience because their low-case break-even rates are lower and their demonstrator work contains genuine process or propulsion R&D.
  - Archetypes A and B remain credible at the expected case, but the threshold is more sensitive to scope reduction and the approved employee rate.
  - No concept is declared to meet EUR 50,000 until Costing and Grants supply the approved employee cost basis and eligibility treatment.
  - Artificial scope is rejected. Certification completion, production tooling, supplier qualification, detailed design, production documentation, release, grant writing, and external trials are not added to reach EUR 50,000.
  - Commodity variants are rejected from the retained scope: camera-only ROV, sensor-only fender logger, off-the-shelf pump and filter skid, and bracketed off-the-shelf thruster. Adding excluded downstream work to those variants would not create genuine R&D.

## 5. Results

- Archetype A, hull inspection and controlled-cleaning crawler:
  - Technical uncertainties: adhesion over curvature and surface contamination; traction without coating damage; hydrodynamic stability; tether drag and entanglement; sealing; thermal rejection; debris-capture efficiency; localisation; operator recovery; and repeatability of condition mapping.
  - Required calculations and models: adhesion and traction equilibrium; tether load; actuator and power balance; motor and gear sizing; thermal balance; sealing and pressure basis; stability; cleaning contact mechanics; debris flow; fault-tree or FMEA; and test uncertainty.
  - Prototyping and testing: coating coupons; cleaning-head rig; adhesion and traction breadboards; watertight alpha unit; controlled tank test; debris mass-balance test; beta integration; and a controlled representative demonstration.
  - Interfaces: hull coatings and curvature; water environment; tether; power; operator; captured waste container; transport and recovery equipment.
  - Likely certification questions: whether the unit is machinery or partly completed machinery under Regulation (EU) 2023/1230; EMC Directive 2014/30/EU; Radio Equipment Directive 2014/53/EU if radio is used; Battery Regulation (EU) 2023/1542 if a battery is placed on the market; whether the Recreational Craft Directive applies to any installed interface; ingress, electrical safety and machine guarding standards; and local environmental rules for underwater cleaning and captured residue. MARPOL Annex V makes plastic-discharge control relevant to the waste concept.
  - 12-month sequence: M1-M2 requirements, coupons and hazards; M2-M4 adhesion, traction and cleaning breadboards; M4-M6 alpha unit; M6-M8 controlled tank and debris-capture tests; M8-M10 beta redesign and integration; M10-M12 representative controlled demonstration and report.
  - Screening result: 12 <= 12 = PASS. Units: months for a controlled non-production demonstrator, conditional on test-site access, defined coatings and fouling, and parallel controls and mechanical work.
- Archetype B, active energy-absorbing mooring interface:
  - Technical uncertainties: representative transient load spectrum; nonlinear line and device dynamics; damping law; full-travel impacts; attachment load path; fatigue; seal and damper life; corrosion; pressure containment where used; fail-safe behaviour; and human pinch or release hazards.
  - Required calculations and models: time-domain mooring dynamics; load-path statics; spring or damper characteristics; energy absorption; travel and end-stop loads; structural strength; fatigue damage; corrosion allowance; thermal rise; pressure basis; control stability where active; and measurement uncertainty.
  - Prototyping and testing: element coupons or bench characterisation; instrumented dynamic load rig; full-scale prototype; cycle and overload tests; saltwater exposure screen; fail-safe and jam tests; and representative berth-motion simulation.
  - Interfaces: vessel cleat or strong point; mooring line; berth hardware; power where used; data or radio; guards; operator handling; and inspection points.
  - Likely certification questions: Machinery Regulation applicability from 20 January 2027; Pressure Equipment Directive 2014/68/EU if maximum allowable pressure exceeds 0.5 bar and no exclusion applies; EMC and Radio Equipment Directives for electronics; Recreational Craft Directive applicability for an installed craft component or material modification; and port, berth, lifting, guarding and occupational-use requirements.
  - 12-month sequence: M1-M2 load basis and requirements; M2-M4 element characterisation and dynamic model; M3-M5 rig definition; M5-M7 full-scale prototype; M7-M9 cyclic, overload and corrosion screening; M9-M11 integrated simulator testing; M12 controlled demonstration and report.
  - Screening result: 12 <= 12 = PASS. Units: months for a controlled non-production demonstrator, conditional on a representative mooring load spectrum and full-scale test rig.
- Archetype C, modular marine water treatment and capture platform:
  - Technical uncertainties: first-stream selection; contaminant variability; separation efficiency; fouling; pressure drop; pump suction margin; sensor drift; cleaning; waste containment; chemical and seawater compatibility; odour or biological effects for greywater; and repeatable mass balance.
  - Required calculations and models: contaminant and flow mass balance; pump and pressure-loss model; separator or filter sizing; residence time; capture efficiency; cartridge capacity; power balance; thermal balance; containment volume; fault and bypass analysis; and test uncertainty.
  - Prototyping and testing: controlled synthetic feed; subcomponent characterisation; instrumented closed-loop rig; fouling and cleaning cycles; containment and spill tests; integrated endurance test; retained-waste accounting; and closed-loop demonstration with no discharge claim.
  - Interfaces: selected onboard stream; vessel plumbing; power; drain and service access; cartridge or tank handling; operator cleaning; and shoreside waste disposal.
  - Likely certification questions: whether each stream falls under MARPOL Annex I, IV or V and whether vessel size or voyage limits apply; whether a treatment plant or discharge claim requires Administration approval or type approval; Recreational Craft Directive pollution-prevention and installed-system requirements; Machinery Regulation; EMC or Radio Equipment Directive; pressure-equipment applicability; materials and chemicals restrictions; and local port or waste rules.
  - 12-month sequence: M1-M2 select one stream and define metrics; M2-M4 subcomponent tests and process model; M4-M6 alpha module and closed-loop rig; M6-M8 controlled-feed tests; M8-M10 beta module and endurance; M10-M12 integrated closed-loop demonstration, data package and report.
  - Screening result: 12 <= 12 = PASS. Units: months for one selected stream and a closed-loop non-production demonstrator. A multi-stream certified product within 12 months is excluded.
- Archetype D, deployable electric auxiliary maneuvering pod:
  - Technical uncertainties: thrust at the target hull condition; propulsor efficiency and cavitation; deployment and impact loads; attachment stiffness; sealing and ingress; thermal rejection; battery or DC limits; motor-controller compatibility; entanglement; vibration; emergency stop and retract; and operator control.
  - Required calculations and models: mission energy; thrust and power; propulsor map; cavitation screen; deployment statics and dynamics; structural strength and stability; attachment loads; motor and controller thermal balance; conductor protection; sealing pressure basis; fault tree or FMEA; and test uncertainty. FEA may be justified later for local deployment and attachment details after geometry, loads, materials and boundary conditions are controlled.
  - Prototyping and testing: drive-train bench; pod sealing and ingress test; deployment mechanism rig; thrust tank or bollard-style controlled test; thermal endurance; emergency cases; integrated tank or dock demonstration; and data reduction.
  - Interfaces: hull or deck attachment; water flow; power or battery; controls; steering or yaw strategy; transport and deployment envelope; operator; and emergency recovery.
  - Likely certification questions: scope of Directive 2013/53/EU for recreational craft and propulsion components; whether the installed product changes craft conformity; Machinery Regulation; EMC Directive; Radio Equipment Directive if wireless; Battery Regulation; electrical and ingress standards; noise and environmental requirements; flag or class requirements; and whether a controlled demonstration needs separate local operating permission.
  - 12-month sequence: M1-M2 mission and interface definition; M2-M4 propulsion, structure and power models; M3-M6 drive-train and deployment breadboards; M5-M8 integrated alpha pod; M7-M9 bench, ingress and thermal tests; M9-M11 beta tank or dock tests; M12 controlled demonstration and report.
  - Screening result: 12 <= 12 = PASS. Units: months for a low-speed controlled non-production demonstrator. Production-intent vessel integration and released sea trials are excluded.
- Largest effort and schedule uncertainties:
  - Delay in defining the first target vessel class, use case and acceptance metrics.
  - Availability of representative test fixtures, tanks, berths, controlled water streams, and permitted demonstration sites.
  - Long-lead critical components and instrumentation, without treating supplier availability as verified.
  - Number of redesign loops after alpha testing.
  - Endurance, corrosion, fouling, ingress and environmental-conditioning duration.
  - Exact product classification and applicable conformity-assessment route.
  - Availability of parallel mechanical, electrical, controls, process, test and QA resources.
  - Access to representative users and operators for safe-use validation.
- Screening demonstrator versus downstream work:
  - Included: requirements, hazard basis, analytical models, future prototype CAD definition, alpha and beta engineering, controlled tests, data package, and independent check.
  - Excluded: detailed design completion, final FEA, certification testing, notified-body or Administration work, production tooling, supplier qualification, manufacturing-process validation, released drawings, manuals, warranty definition, series-production controls, external trials, and release.

## 6. Governing Criterion

- Governing technical criterion: each archetype must reduce a material technical uncertainty through a representative controlled demonstrator by month 12 without relying on excluded detailed design, certification, tooling, or release work.
- Planned screening duration for A = 12 months.
- Planned screening duration for B = 12 months.
- Planned screening duration for C = 12 months.
- Planned screening duration for D = 12 months.
- 12 <= 12 = PASS for planning-sequence feasibility for all four concepts.
- Governing resource uncertainty: actual MORFRAC discipline availability is not supplied. The calendar PASS is conditional and is not a capacity commitment.
- Governing EUR 50,000 criterion: C = approved eligible employee rate x eligible employee hours. PASS if C >= 50000. Units: EUR.
- No approved employee rate is supplied. Therefore, the EUR 50,000 criterion is NOT EVALUATED as a company-cost or grant-eligibility result. Break-even rates are reported for Costing and Grants.
- Governing concept effort at the expected case: archetype D at 2590 h.
- Governing high-case effort: archetype D at 3740 h.
- Governing uncertainty across all concepts: Phase 2 definition of the target use case, authoritative loads or streams, acceptance criteria, and representative test environment.

## 7. Safety Assessment

- Required FoS: not selected; no design calculation performed.
- Yield FoS: N/A.
- Ultimate FoS: N/A.
- Bearing/PV FoS: N/A.
- Material FoS: N/A.
- Design margin: N/A.
- Governing utilization: N/A.
- Product safety PASS or FAIL: NOT EVALUATED.
- Planning-sequence classification: PASS for a controlled screening demonstrator pathway only.
- No dynamic factor applied.
- No load distribution assumed.
- Excluded safety checks include structural strength, fatigue, buckling, stability, electrical protection, thermal safety, pressure containment, ingress, software safety, pollution performance, machinery guarding, attachment integrity, and vessel integration.
- No concept passes for production, certification, installation, external demonstration, or release from this report.

## 8. Recommendations (only if requested)

- No recommendations were requested. This report provides engineering screening inputs for Phase 2 reconciliation only.

## 9. Sources

- MORAAAAA-523 approved workplan comment ae229cfb-693c-4611-8be5-c224c2367278, issue 9706b33b-92cc-4e98-b418-315ca44c4be0, read 2026-12-20.
- 08_PROJECTS/Active/LowFrictionSailHandlingSimplificationRetrofitKit/00_Project_Index.md, read 2026-12-20.
- 08_PROJECTS/Active/LowFrictionSailHandlingSimplificationRetrofitKit/05_Decisions/MORAAAAA-99_Decisions_PrototypeGate.md, read 2026-12-20.
- 08_PROJECTS/Active/MORFRACBlockVsCompetitor/00_Project_Index.md, read 2026-12-20.
- 08_PROJECTS/Active/MORFRACBlockVsCompetitor/02_Bearings/MORAAAAA-103_Bearing_BlockComparison.md, page 1, read 2026-12-20.
- 04_ENGINEERING/Calculations/Reviews/MORAAAAA-506_v01_ForwardHatchRollerReview.md, page 1, read 2026-12-20.
- 04_ENGINEERING/FEA/Reviews/MORAAAAA-508_v01_ForwardHatchRollerFEAStrategy.md, page 1, read 2026-12-20.
- Regulation (EU) 2023/1230 on machinery, current EUR-Lex consolidated text as read 2026-12-20: https://eur-lex.europa.eu/eli/reg/2023/1230/en
- Directive 2013/53/EU on recreational craft and personal watercraft, EUR-Lex: https://eur-lex.europa.eu/eli/dir/2013/53/oj
- Directive 2014/30/EU on electromagnetic compatibility, current EUR-Lex consolidated text as read 2026-12-20: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02014L0030-20260530
- Directive 2014/53/EU on radio equipment, current EUR-Lex version as read 2026-12-20: https://eur-lex.europa.eu/eli/dir/2014/53/oj/eng
- Regulation (EU) 2023/1542 on batteries and waste batteries, current EUR-Lex consolidated text as read 2026-12-20: https://eur-lex.europa.eu/eli/reg/2023/1542/ojn
- Directive 2014/68/EU on pressure equipment, current EUR-Lex consolidated text as read 2026-12-20: https://eur-lex.europa.eu/eli/dir/2014/68/2026-05-30/eng
- IMO MARPOL Annex I overview, read 2026-12-20: https://www.imo.org/en/ourwork/environment/pages/oilpollution-default.aspx
- IMO MARPOL Annex IV overview, read 2026-12-20: https://www.imo.org/en/ourwork/environment/pages/sewage-default.aspx
- IMO MARPOL Annex V overview, read 2026-12-20: https://www.imo.org/en/ourwork/environment/pages/garbage-default.aspx

## Related Links

- [[MORAAAAA-523]]
- [[MORAAAAA-99_Decisions_PrototypeGate]]
- [[MORAAAAA-103_Bearing_BlockComparison]]
- [[MORAAAAA-506_v01_ForwardHatchRollerReview]]
- [[MORAAAAA-508_v01_ForwardHatchRollerFEAStrategy]]
