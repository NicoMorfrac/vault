---
type: engineering_review
source_agent: Engineering
created: 2026-12-20
audience: internal
confidentiality: internal_working_analysis
status: pending_review
as_of: 2026-12-20
revision: v01
project_revision: v03-phase2
issue_identifier: MORAAAAA-559
issue_id: e57bdc25-e3a6-468d-ad8d-d68a0da90b70
related_findings:
  - Phase 1 found no commercial finalist
  - Four validation-only candidates required mechanical boundary screening
related_concepts:
  - furler condition and compatibility decision package
  - deck hardware retrofit interface and reinforcement package
  - single-line reefing routing retrofit
  - non-structural furler condition and routing aid
related_projects:
  - Market evaluation for new product
related_reports:
  - MORAAAAA-555 v02 Final Phase 1 Synthesis
---

## 1. Problem Statement

Screen the four Phase 1 validation-only marine opportunities for mechanical boundary, interfaces, safety-critical scope, ordinary competitor overlap, controlled demonstrator, 12-month feasibility, bottom-up eligible employee engineering hours, EUR 50,000 break-even rate, disposition, and kill criteria.

This is an internal engineering screen. It is not production design, a released FEA, a build instruction, manufacturing authority, a vessel-trial plan, technical approval, commercial release, or external communication.

The approved v03 weights used are demand 30%, MORFRAC/customer fit 20%, differentiation 15%, repeatable economics 15%, mechanical innovation/IP 10%, 12-month feasibility 5%, and grant fit 5%. The later generic 25/20/15/15/10/10/5 text in the task is not used because the task explicitly identifies the 30/20/15/15/10/5/5 set as approved v03.

## 2. Inputs and Assumptions

Inputs:

- Verified Phase 1 result: MORAAAAA-555, comment f5ff2cd3-a0b8-440d-b3de-02a6808935d1.
- Phase 1 conclusion: no commercial finalist; retrofit and service-diagnosis friction is supported, while demand, willingness to pay, price, volume, margin, IP freedom, and engineering feasibility are unverified.
- Public manufacturer evidence listed in Section 9.
- Current task exclusions: no production design, FEA release, build, manufacture, or vessel trials.

Assumptions used only for the effort forecast:

- Hours are eligible in-house employee engineering labour only.
- Consultants, purchased parts, test articles, travel, vessel time, laboratory charges, certification charges, and all other non-labour cost are excluded.
- No approved employee rate was supplied.
- Each estimate begins from the stated screening deliverables and does not reuse prior task hours.
- Low, expected, and high cases reflect different evidence breadth, configuration count, access quality, iteration count, and review effort. They are not blanket multipliers.
- A future physical demonstrator would require separate authority. This task defines it and forecasts employee engineering effort only.
- No MORFRAC internal design, mechanism, or product source was authorised. MORFRAC overlap is therefore not verified beyond the Phase 1 statement that prior no-go concepts remain rejected.
- Safety factor used: none. No load or strength calculation is performed.
- Utilization: not calculated.
- Engineering PASS/FAIL: not evaluated because verified loads, geometry, materials, boundary conditions, and acceptance criteria are missing.

Commercial fields common to all candidates:

| Field | Evidence status |
| --- | --- |
| Buyer | Candidate buyer only, not validated |
| Recurring problem | Retrofit and service-diagnosis friction supported at category level by Phase 1 |
| Paid alternative | Manufacturer dealer, rigger, refit yard, chandlery hardware, or replacement system; exact customer choice not measured |
| Route to sale | Not verified |
| Price or willingness to pay | Null |
| Likely unit cost | Null |
| Volume | Null |
| Margin | Null |
| MORFRAC sales and development fit | Null |
| IP freedom | Null |

## 3. Missing Inputs

The following inputs are required before any engineering design calculation or safety conclusion:

- Vessel and rig class, intended operating environment, duty cycle, and use case.
- Component make, model, revision, age, service history, and installation history.
- Verified geometry, photographs, accessible measurements, tolerances, and interfaces.
- Origin and definition of every load, including whether it is line tension, resultant hardware load, rig load, proof load, or other design load.
- Load cases, combinations, accidental cases, fatigue cycles, and any approved dynamic factors.
- Material grades, laminate schedule, core type, thicknesses, fastener grades, corrosion state, and material allowables from authorised MORFRAC sources.
- Boundary conditions, existing reinforcement, global load path, inspection access, installation access, drainage, and sealing constraints.
- Applicable standards, class or owner requirements, acceptance criteria, required safety factors, proof-test limits, and inspection intervals.
- Approved eligible employee rate and funding-program eligibility rules.
- Demand, paid incidence, willingness to pay, price, unit cost, expected volume, margin, sales route, and MORFRAC portfolio alignment.
- Authorised MORFRAC mechanism/design evidence for duplicate-development checking.

All missing inputs must be requested together at the relevant next gate. No value above is assumed in this screen.

## 4. Calculations

Scoring method:

- Scores are 0 to 5 or null.
- Null is not converted to zero.
- Known weighted contribution = sum(score x criterion weight / 5).
- Full possible score range = known weighted contribution to known weighted contribution plus the maximum contribution from null criteria.
- For every candidate, demand, MORFRAC/customer fit, repeatable economics, and grant fit are null. Their combined weight is 70%, so they add a possible 0.00 to 3.50 points.

| Candidate | Demand 30 | Fit 20 | Diff. 15 | Economics 15 | Innovation 10 | Feasibility 5 | Grant 5 | Known contribution | Full possible range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| C1 Furler decision package | null | null | 1 | null | 2 | 4 | null | 0.55 | 0.55 to 4.05 |
| C2 Deck interface/reinforcement | null | null | 3 | null | 3 | 2 | null | 0.85 | 0.85 to 4.35 |
| C3 Single-line reefing retrofit | null | null | 1 | null | 2 | 3 | null | 0.50 | 0.50 to 4.00 |
| C4 Owner furler aid | null | null | 1 | null | 1 | 4 | null | 0.45 | 0.45 to 3.95 |

Score basis:

- C1 differentiation 1: Selden and Facnor provide selection inputs, calculators/configurators, manuals, and dealer routes; Harken supplies detailed installation, troubleshooting, and inspection material. A cross-brand decision record could add integration but not a new mechanical mechanism.
- C1 innovation 2: potential value is cross-brand evidence normalisation and controlled decision logic, not mechanical novelty.
- C1 feasibility 4: a bounded non-structural information demonstrator can be completed without modifying a vessel.
- C2 differentiation 3: ordinary hardware already includes wide bases, central shafts, backing products, load ratings, and installation patterns, but a repeatable substrate-specific interface/reinforcement method is not the same as a standard catalogue item.
- C2 innovation 3: possible innovation lies in parametric load-path, substrate, sealing, and installation interfaces. No IP freedom conclusion is made.
- C2 feasibility 2: deck construction, access, geometry, and load-path variability are high, and missing load/substrate data blocks calculation.
- C3 differentiation 1: Selden already supplies integrated single-line reefing systems and operating guidance.
- C3 innovation 2: a validated retrofit for a narrow legacy-boom family may add interface knowledge, but the mechanism is ordinary.
- C3 feasibility 3: a one-family demonstrator is credible within 12 months; a universal retrofit is not supported.
- C4 differentiation 1 and innovation 1: manufacturer manuals already cover routing, inspection, maintenance, and common failure modes.
- C4 feasibility 4: a non-load-bearing aid is simple to prototype, but simple execution does not establish safety, demand, or differentiation.

Break-even method:

- Break-even eligible employee rate = EUR 50,000 / forecast eligible employee hours.
- Because no rate is approved, grant-threshold PASS/FAIL remains open.
- A lower break-even rate in a higher-hours case does not establish value, eligibility, or efficient scope.

C1 Furler condition/compatibility decision package:

Mechanical boundary and interfaces:

- Non-structural information and inspection-decision package only.
- Inputs may cover forestay material, diameter and length; terminal and clevis-pin geometry; turnbuckle and toggle arrangement; drum height and anchor clearance; foil and swivel configuration; sail luff and UV-cover orientation; halyard lead and swivel position; furling-line entry, blocks and cleat; service history; visible corrosion, wear, chafe, looseness, and contamination.
- Boundary ends at data capture, compatibility logic, evidence traceability, and a STOP/refer decision.
- It does not certify the forestay or rig, disconnect standing rigging, set rig tension, drill the mast, select a load-bearing replacement, or approve sailing.

Loads, materials, corrosion, installation, inspection, serviceability, fail-safe, validation:

- Loads are recorded only as verified manufacturer or vessel inputs; no load is inferred.
- Relevant interfaces include stainless wire and terminals, aluminium foils, polymer bearings, running rigging, and mixed-metal joints. Stress corrosion, galvanic corrosion, salt contamination, water trapping, chafe, and UV exposure require inspection criteria.
- No installation is performed. Any aloft work, forestay disconnection, rig adjustment, terminal change, mast drilling, or load-bearing intervention is referred to a qualified rigger.
- Serviceability requires revision-controlled manufacturer data and a traceable decision output.
- Fail-safe behaviour is a conservative STOP when identity, revision, geometry, condition, compatibility, or load basis is unknown or outside an approved rule.
- Smallest controlled demonstrator: a versioned cross-brand worksheet and decision log applied to at least two manufacturer families and four anonymised archived cases, followed by independent rigger review. No live vessel intervention.
- 12-month feasibility: YES for the bounded information demonstrator; NO conclusion for a certification service or load-bearing retrofit.

Overlap and commercial boundary:

- Ordinary solutions include manufacturer calculators/configurators, detailed manuals, dealer selection, rigger inspection, and refit-yard diagnosis.
- MORFRAC overlap is not verified from authorised internal mechanism evidence.
- Candidate buyer: rigger or refit yard. Route to sale, price, willingness to pay, cost, volume, and margin remain null.

Effort forecast:

| Work package and expected-hours basis | Low h | Expected h | High h |
| --- | ---: | ---: | ---: |
| Requirements and evidence matrix: source extraction 8 + field mapping 8 + check 4 | 12 | 20 | 32 |
| Cross-brand interface taxonomy and decision logic: taxonomy 12 + rules 20 + exceptions 8 | 24 | 40 | 64 |
| Inspection, service, hazard boundary: hazard review 12 + inspection states 10 + referral logic 6 | 16 | 28 | 44 |
| Desk demonstrator dataset and templates: data template 12 + case encoding 16 + output format 8 | 20 | 36 | 56 |
| Representative case verification: case review 24 + discrepancy resolution 16 + reviewer session 8 | 24 | 48 | 80 |
| Independent check, report, revision: check 12 + report 10 + one revision 6 | 16 | 28 | 40 |
| Total eligible employee hours | 112 | 200 | 316 |
| EUR 50,000 break-even rate, EUR/h | 446.43 | 250.00 | 158.23 |

C2 High-load deck-hardware retrofit interface/reinforcement package:

Mechanical boundary and interfaces:

- Load-bearing deck change.
- Boundary is the interface between one selected hardware base and fastener pattern and an existing deck laminate/core/internal support system.
- Interfaces include rope lead angle and line tension, hardware SWL and base stiffness, fastener tension and shear, prying and base bending, laminate bearing and punching, core compression and shear, panel bending, local-to-global load transfer, deck curvature, under-deck access, backing/reinforcement geometry, sealing, drainage, and replaceability.
- Standing-rig attachments, chainplates, mast partners, hull primary structure, and global rig redesign are excluded unless separately scoped.

Loads, materials, corrosion, installation, inspection, serviceability, fail-safe, validation:

- Required loads include verified line tension, vector resultant from deflection, fastener actions, off-axis cases, accidental overload basis, fatigue duty, and the supporting structure boundary. No dynamic factor is applied.
- Material candidates cannot be selected without authorised grades and properties. Interfaces may include anodised aluminium, stainless fasteners, fibre-reinforced laminate, structural laminate or plate, core, adhesives, sealants, and isolation layers.
- Corrosion review must cover galvanic couples, crevice corrosion, water ingress, wet-core risk, coating damage, drainage, and inspectability.
- Installation review must cover access, drilling/cutting, core close-out, bonding, fastener torque, surface preparation, sealing, cure control, and post-install inspection.
- Serviceability requires replaceable deck hardware, visible or inspectable seals, accessible fasteners where feasible, and a defined inspection interval.
- Fail-safe rule: unknown substrate, unknown load path, inaccessible critical bond, or nonlocal structural demand produces STOP. No hidden single-point load path is accepted without verified design and inspection.
- Smallest controlled demonstrator: one future instrumented representative deck-panel coupon with interchangeable backing/interface geometry and one hardware dummy, loaded off-vessel through one defined line angle. The current task does not authorise its build or test.
- 12-month feasibility: CONDITIONAL. A one-substrate, one-hardware-family demonstrator is credible within 12 months after loads, laminate/core, geometry, materials, test acceptance, and build authority are verified. A universal package is not credible from current evidence.

Overlap and commercial boundary:

- Ordinary solutions include rated deck organisers, line diverters with wide load-spreading bases or central shafts, manufacturer drill guides, backing products, and bespoke yard/engineer reinforcement.
- Differentiation must be a repeatable, verified substrate-and-load interface method, not another standard deck fitting.
- MORFRAC overlap is not verified from authorised internal mechanism evidence.
- Candidate buyer: refit yard, rigger, or yacht owner through a professional installer. Route to sale, price, willingness to pay, cost, volume, and margin remain null.

Effort forecast:

| Work package and expected-hours basis | Low h | Expected h | High h |
| --- | ---: | ---: | ---: |
| Scope, load-case, interface requirements: use cases 12 + load definitions 16 + acceptance map 12 | 24 | 40 | 64 |
| Geometry and substrate survey schema: measurement plan 16 + substrate fields 16 + access review 16 | 24 | 48 | 80 |
| Load-path analytical models: hardware reactions 24 + fasteners 20 + laminate/core 28 + checks 16 | 48 | 88 | 144 |
| Material, corrosion, fastener, sealing matrix: materials 16 + corrosion 16 + sealing 12 + review 12 | 32 | 56 | 88 |
| Interface/reinforcement concepts and drawings: concepts 32 + sizing layout 40 + drawings 24 + revision 16 | 64 | 112 | 176 |
| Demonstrator design: panel definition 24 + fixture/load introduction 24 + instrumentation 16 + acceptance 8 | 40 | 72 | 120 |
| Bench validation plan: procedure 16 + measurements 12 + safety controls 12 + data reduction 16 | 32 | 56 | 88 |
| DFM, installation, service, fail-safe review: install 12 + service 8 + hazards 12 + closeout 8 | 24 | 40 | 64 |
| Independent check, report, revision: model check 24 + report 16 + revision 16 | 32 | 56 | 88 |
| Total eligible employee hours | 320 | 568 | 912 |
| EUR 50,000 break-even rate, EUR/h | 156.25 | 88.03 | 54.82 |

C3 Standardisable single-line reefing routing retrofit:

Mechanical boundary and interfaces:

- Load-bearing running-rigging system. It remains non-structural only if it uses existing verified attachment points and does not modify boom, mast, deck, sail structure, or standing rigging.
- Interfaces include boom section and internal clearance, sail luff and leech cringles, reefing-line path, moving blocks or cars, boom-end and mast-end sheaves, turning blocks, organisers, clutches, winch, halyard marks, vang and mainsheet operating sequence, and manual release.
- Any new drilling, local boom reinforcement, new deck attachment, altered sail reinforcement, or load-bearing mast fitting enters a separate structural branch and requires verified loads and materials.

Loads, materials, corrosion, installation, inspection, serviceability, fail-safe, validation:

- Required loads include reefing-line tension, purchase ratio, friction at every turn, block reaction from line deflection, luff and leech cringle actions, clutch and winch limits, boom local reactions, jam cases, and interaction with halyard, vang, and sheet operation.
- Relevant materials include rope fibre and cover, sheaves and bearings, aluminium boom fittings, stainless fasteners, polymers, and sail reinforcements. Chafe, UV, salt, wear, galvanic couples, and trapped water require review.
- Installation must preserve clear running paths, verified fastener interfaces, access for reeving and unjamming, and no interference with moving internal components.
- Inspection covers line wear, sheaves, blocks, attachment points, cringles, fastener security, chafe, corrosion, and free release.
- Serviceability requires replaceable line and blocks and access to clear a jam.
- Fail-safe requirement: a single-line jam must not remove the defined manual sail-reduction or release fallback. The system must not rely on an unverified owner sequence to avoid overload.
- Smallest controlled demonstrator: one future off-vessel boom/sail surrogate for one identified boom family, two reef positions, instrumented line tension at key points, repeated deploy/release cycles, and one deliberate jam/recovery sequence. The current task does not authorise build or test.
- 12-month feasibility: CONDITIONAL YES for one bounded boom and sail family; NO support for a universal retrofit.

Overlap and commercial boundary:

- Selden already supplies integrated single-line booms with guided internal blocks, a 2:1 arrangement, and cockpit operation. Ordinary riggers also route slab-reefing systems using catalogue blocks, organisers, clutches, and winches.
- Differentiation requires a validated legacy-family compatibility map and predictable installation, friction, and release performance.
- MORFRAC overlap is not verified from authorised internal mechanism evidence.
- Candidate buyer: rigger, refit yard, or owner through an installer. Route to sale, price, willingness to pay, cost, volume, and margin remain null.

Effort forecast:

| Work package and expected-hours basis | Low h | Expected h | High h |
| --- | ---: | ---: | ---: |
| Requirements and reefing sequence: scenarios 8 + operating sequence 12 + acceptance map 8 | 16 | 28 | 44 |
| Representative boom, sail, routing survey: geometry 16 + interface map 12 + access review 12 | 24 | 40 | 64 |
| Rope load, friction, geometry model: reactions 16 + friction 16 + jam cases 12 + check 12 | 32 | 56 | 96 |
| Interface-kit concept and compatibility: concepts 20 + compatibility 20 + layout 20 + revision 12 | 40 | 72 | 112 |
| Materials, corrosion, wear, service, fail-safe: materials 8 + wear 10 + corrosion 8 + hazards 14 | 24 | 40 | 64 |
| Demonstrator design and test plan: surrogate 16 + instrumentation 16 + cycles 12 + acceptance 12 | 32 | 56 | 88 |
| Future controlled bench execution engineering: setup 16 + runs 32 + data reduction 16 + anomalies 8 | 40 | 72 | 112 |
| Independent check, report, revision: check 16 + report 14 + revision 10 | 24 | 40 | 64 |
| Total eligible employee hours | 232 | 404 | 644 |
| EUR 50,000 break-even rate, EUR/h | 215.52 | 123.76 | 77.64 |

C4 Non-structural owner-serviceable furler condition/line-routing aid:

Mechanical boundary and interfaces:

- Non-load-bearing visual, tactile, or information aid only.
- It may mark inspection points or line-routing checks on an unloaded surrogate but cannot restrain the furling line, modify the drum, forestay, foil, swivel, halyard, mast, deck, or cleat, carry rig or line load, or certify continued use.
- Any clip, marker, or guide must remain outside the operating envelope, not snag line or clothing, not trap water, and not abrade rope, sail, foil, or coating.

Loads, materials, corrosion, installation, inspection, serviceability, fail-safe, validation:

- Only incidental handling and retention loads apply; no structural load is accepted.
- Candidate materials would require UV, salt-water, abrasion, temperature, adhesive-compatibility, and non-staining checks before selection.
- Installation must require no drilling, disassembly, rig adjustment, or permanent change.
- The aid must be removable and replaceable, and its own degradation must be visible.
- Fail-safe behaviour is harmless detachment or visible invalidation without entanglement. It must not display a false safe state and must refer corrosion, damaged wire/terminal, looseness, halyard-wrap risk, or uncertain configuration to a qualified rigger.
- Smallest controlled demonstrator: one future unloaded furler-and-line surrogate with routing, snag, chafe, salt-spray, UV-screening, and misuse scenarios. The current task does not authorise build or test.
- 12-month feasibility: YES technically, but commercial and safety-semantic merit is not established.

Overlap and commercial boundary:

- Harken and Selden manuals already specify line routing, halyard lead, inspection, cleaning, wear, and troubleshooting. Existing blocks and cleats control routing.
- The remaining product space is narrow and risks replacing professional inspection with owner confidence.
- MORFRAC overlap is not verified from authorised internal mechanism evidence.
- Candidate buyer: owner or chandlery customer. Route to sale, price, willingness to pay, cost, volume, and margin remain null.

Effort forecast:

| Work package and expected-hours basis | Low h | Expected h | High h |
| --- | ---: | ---: | ---: |
| User scenario and hazard boundary: tasks 6 + misuse 8 + boundary 6 | 12 | 20 | 32 |
| Manual evidence and condition taxonomy: extraction 10 + taxonomy 10 + review 8 | 16 | 28 | 44 |
| Non-structural concept: concepts 12 + interface layout 16 + revision 12 | 24 | 40 | 64 |
| Human factors, misuse, fail-safe labelling: states 10 + wording 8 + misuse review 10 | 16 | 28 | 44 |
| Environmental and material screening: UV/salt 8 + abrasion/compatibility 8 + check 4 | 12 | 20 | 32 |
| Unloaded demonstrator and test plan: surrogate 10 + tests 14 + acceptance 8 | 20 | 32 | 48 |
| Usability verification and review: sessions 20 + findings 12 + revision 8 | 24 | 40 | 64 |
| Independent report and closeout: check 8 + report 8 + revision 4 | 12 | 20 | 32 |
| Total eligible employee hours | 136 | 228 | 360 |
| EUR 50,000 break-even rate, EUR/h | 367.65 | 219.30 | 138.89 |

## 5. Results

| Candidate | Mechanical class | 12-month demonstrator | Engineering disposition | Commercial finalist |
| --- | --- | --- | --- | --- |
| C1 Furler decision package | Non-structural information/service | Feasible if cross-brand case evidence and rigger review are available | HOLD | NO |
| C2 Deck interface/reinforcement | Load-bearing deck structure | Conditional for one substrate and hardware family | ADVANCE to controlled engineering definition only | NO |
| C3 Single-line reefing retrofit | Load-bearing running rigging; structural if new attachments are required | Conditional for one boom/sail family | HOLD | NO |
| C4 Owner furler aid | Non-structural aid | Technically feasible | REJECT as standalone opportunity | NO |

Commercial finalist gate: FAIL for all four candidates because credible demand, MORFRAC sales and development fit, willingness to pay, price, unit cost, volume, and margin are not established.

Grant threshold: NOT EVALUATED. Break-even rates are calculated, but no approved eligible employee rate or funding eligibility decision was supplied.

Three validation candidates remain: C1, C2, and C3. There are zero credible commercial finalists, so the shortfall against the required three commercial finalists is three. Engineering does not replenish the longlist because no additional candidate or authorised market evidence was provided and weak concepts must not be promoted.

## 6. Governing Criterion

The governing criterion is the commercial finalist gate, not mechanical effort or technical feasibility.

For C2, the governing engineering constraint is the unverified vessel-specific load path and deck construction.

For C1 and C4, the governing engineering-commercial constraint is high overlap with manufacturer/dealer information and inspection solutions.

For C3, the governing engineering constraint is configuration-specific boom, sail, attachment, friction, and release behaviour.

No material, yield, ultimate, bearing, PV, fatigue, corrosion-life, or structural utilization calculation was possible.

## 7. Safety Assessment

- Required FoS: not applied.
- Yield FoS: not calculated.
- Ultimate FoS: not calculated.
- Bearing/PV FoS: not calculated.
- Material FoS: not calculated.
- Design margin: not calculated.
- Governing utilization: not calculated.
- Engineering safety PASS/FAIL: NOT EVALUATED.
- Commercial finalist gate: FAIL.
- No candidate is approved for installation, operation, manufacture, release, or vessel trial.

C2 and any structural branch of C3 are load-bearing changes. They require verified loads, geometry, materials, boundary conditions, acceptance criteria, corrosion controls, installation controls, independent checking, and controlled validation before a safety conclusion.

C1 and C4 must not certify rig condition or continued safe use. Unknown identity, configuration, condition, load basis, or manufacturer requirement must produce a STOP and qualified-rigger referral.

## 8. Recommendations

C1 disposition: HOLD.

Advance only if authorised validation shows repeated paid re-scope or diagnosis incidents across multiple rigger/refit cases and a cross-brand package reduces decision time or error beyond manufacturer/dealer support.

C1 kill criteria:

- Fewer than two manufacturer families can be supported with current, traceable rules.
- Qualified reviewers cannot reach repeatable decisions from the same input record.
- The package would be interpreted as rig certification or safe-to-sail approval.
- Manufacturer/dealer tools already resolve the target decision at equal or lower effort.
- No buyer, paid alternative, willingness to pay, or MORFRAC route to sale is verified.

C2 disposition: ADVANCE to controlled engineering definition only.

This does not authorise detailed design, FEA release, build, manufacture, installation, or vessel trial.

C2 kill criteria:

- Design loads, load origin, substrate, geometry, or global load path cannot be verified.
- A bounded substrate/hardware family cannot be defined.
- Required reinforcement transfers load into unverified or nonlocal primary structure.
- Critical bonds, core close-outs, fasteners, or seals cannot be installed and inspected repeatably.
- Corrosion and water-ingress controls cannot be verified.
- Yard or manufacturer solutions already provide an equivalent repeatable package.
- Paid incidence, willingness to pay, and viable economics remain unverified after commercial validation.

C3 disposition: HOLD.

Advance only for one identified boom/sail family after verified geometry, loads, materials, attachment points, operating sequence, manual fallback, and installer demand are supplied.

C3 kill criteria:

- A standard family boundary cannot be defined.
- Required drilling, reinforcement, or sail modification cannot be verified within the controlled scope.
- Friction, chafe, peak line load, or jamming prevents predictable operation.
- A jam removes the defined manual release or sail-reduction fallback.
- Existing Selden or ordinary rigger solutions already cover the target configuration.
- No paid retrofit incidence, price, volume, or margin is verified.

C4 disposition: REJECT as a standalone opportunity.

C4 kill criteria already met:

- Ordinary manuals and routing hardware cover much of the function.
- Mechanical differentiation is low.
- The safety-semantic risk of false owner confidence is material.
- Demand, willingness to pay, unit cost, volume, margin, and MORFRAC fit are null.

A later concept may be reconsidered only as a subordinate, non-load-bearing component of C1 with conservative referral logic, not as a separate commercial finalist.

Next evidence required to change the overall conclusion:

- Commercial owner: verified buyer, recurring paid incidence, paid alternative, route to sale, willingness to pay, price, volume, and margin.
- Portfolio owner: explicit MORFRAC sales and development fit.
- Engineering: representative geometry, loads, materials, boundary conditions, acceptance criteria, and controlled demonstrator family.
- Costing and funding owner: approved eligible employee rate and eligible-cost treatment.
- Legal/IP review: freedom-to-operate evidence after a specific mechanism and claim set exist.

## 9. Sources

- MORAAAAA-555, verified result comment f5ff2cd3-a0b8-440d-b3de-02a6808935d1, 2026-12-20.
- Selden Furlex installation manual, halyard routing and inspection requirements: https://support.seldenmast.com/files/1553006792/597-181-E.pdf
- Selden Furlex line-routing guidance, individually adapted blocks, working-load requirements, and secure belaying: https://support.seldenmast.com/files/1520439269/595-240-E.pdf
- Selden single-line boom guidance, internal guided blocks, 2:1 system, routing, operation, and interference warning: https://support.seldenmast.com/files/1416926327/595-540-e.pdf
- Harken MKIV installation manual, commissioning, line routing, halyard-wrap prevention, maintenance, inspection, and troubleshooting: https://gallery.harken.com/gallery/5d94c158-2939-4f9c-b506-e56c2433d4af.pdf
- Harken MKIV maintenance and inspection details: https://gallery.harken.com/gallery/dc2da9b4-68c7-4462-a5d6-c2a2b21e242f.pdf
- Facnor furler selection and service guidance: https://www.facnor.com/headsail-furlers/choose-your-headsail-furler-faq/faq-headsail-furlers-advice/
- Facnor configuration inputs: https://www.facnor.com/headsail-furlers/choose-your-headsail-furler-faq/configuration-of-the-headsail-furler/
- Spinlock T50 deck organiser ratings and fastening data: https://www.spinlock.co.uk/en-GB/uk/products/t50
- Spinlock TWR load-spreading deck diverter features and ratings: https://www.spinlock.co.uk/en-GB/uk/products/twr

## Related Links

- Paperclip issue MORAAAAA-559, Engineering screen under approved v03.
- Paperclip issue MORAAAAA-555, verified Phase 1 competitor-led reset.
- Project context: Market evaluation for new product, revision v03-phase2.
