---
type: quality_inspection_review
source_agent: Quality_Inspection_Metrology_Agent
created: 2026-12-19
audience: internal
confidentiality: copyright-restricted internal review
status: pending_review
as_of: 2026-12-19
issue_identifier: MORAAAAA-510
issue_uuid: 9adbf51f-e7be-4d25-ae49-6ac8892b418f
report_revision: v01
project_revision: WP-01
related_findings:
  - QUALITY_REQUIREMENTS_REQUIRED
  - RELEASE_EVIDENCE_INCOMPLETE
related_concepts:
  - additive manufacturing inspection
  - bearing-seat metrology
  - hybrid adhesive-joint control
related_projects:
  - Forward Hatch Roller
related_reports: []
---

# Forward Hatch Roller — Quality and Inspection Review

> INTERNAL ONLY — COPYRIGHT-RESTRICTED SOURCE. The reviewed legacy drawing is marked FIRST ISSUE and NOT FOR CONSTRUCTION. This record is a Quality planning review, not a released specification, inspection result, certificate, acceptance, or product release. Do not share externally.

## Quality Objective

Define a solve-independent Quality and inspection baseline for redesigned forward hatch roller concepts at WP-01, including MJF PA12 end sections, a carbon-tube/printed hybrid, a single-piece SLS PA12 roller, and any later selected alternative. The requested decision is what must be controlled and evidenced before prototype approval.

This review does not approve any tolerance, material, process, supplier, prototype, or release.

## Evidence and Configuration

Reviewed evidence:

- Assigned issue MORAAAAA-510 and its governed WP-01 scope.
- Attachment 9ecd27a6-ea98-4ff1-9501-a0892d6fbb91, 724_S4_1003_A_FORWARD_HATCH_ROLLER.pdf, SHA-256 d183cf96a28fb466a4bda704b9f1dea8ad643665d4f45acd8f1b82d4818b4898.
- Origin issue MORAAAAA-505 objective and deliverables.
- MORFRAC Quality, Inspection & Metrology methodology.

Legacy drawing observations used only to identify interfaces and inspection needs:

- Farr Yacht Design drawing S4_1003_A, design 724, Rev A, dated 2011-01-12, sheet 1 of 1.
- Drawing status: FIRST ISSUE — NOT FOR CONSTRUCTION.
- Shown legacy roller envelope includes approximately 696 mm overall length, 110 mm end diameter, a 71 mm central diameter, 100 mm end-plate diameter, and R5 end detail.
- Shown bearing recommendation is a flanged stainless bearing with 8 mm ID, 12 mm OD, approximately 13.6 mm flange OD and 3.5 mm overall width.
- The legacy assembly uses stainless end pins/brackets and composite roller construction. An apparent 2 mm closest-point exposure note is visible, but its intended acceptance meaning is not sufficiently controlled for the redesign.
- The drawing requires builder dimension checking and is copyright restricted.

Configuration gaps:

- No approved redesigned drawing, CAD revision, BOM, material specification, selected bearing, selected process, selected alternative, lot, serial, supplier process capability, or approved prototype acceptance specification was available.
- The selected alternative is not established.
- The legacy dimensions above are not adopted as redesigned acceptance limits.

Status: PARTIALLY_BLOCKED for final numeric acceptance criteria, but READY for the solve-independent Quality plan.

Codes: QUALITY_REQUIREMENTS_REQUIRED; RELEASE_EVIDENCE_INCOMPLETE.

## Requirements and Engineering Decisions Required

Engineering/owner must approve, in the controlled redesign drawing/specification:

- functional datums and coordinate system;
- selected bearing and housing-fit strategy;
- pin/bearing fit and axial-retention strategy;
- installation envelope and minimum running clearance through load, temperature and moisture extremes;
- allowable roller runout, straightness and loaded deflection;
- rolling-surface finish and wear/noise criteria;
- sealing versus intentional drainage/venting;
- material grade, build orientation and conditioning state;
- adhesive system, joint geometry and cure requirements for a hybrid;
- mass target and maximum permitted mass;
- design load, proof load, load application, test cycles and allowable permanent set;
- approved conformity decision rule, including treatment of measurement uncertainty.

Until those decisions exist, candidate values below are planning starting points only and must not be copied into an inspection record as approved limits.

## Characteristic Matrix

| ID | Characteristic / measurand | Functional concern | Stage and coverage | Candidate method | Acceptance status / reaction |
|---|---|---|---|---|---|
| C01 | Overall length and installed envelope relative to approved datums | Fit in hatch and bracket spacing | FAI full profile; final 100% overall length and interface envelope | CMM/portable arm or controlled fixture with height gauge; scan-to-CAD for long printed body | Limits require Engineering. Hold affected item from prototype review if outside approved limits. |
| C02 | Outer rolling profile, end diameters and central waist | Contact, clearance and load path | FAI full profile; final 100% key diameters | CMM/structured-light scan; calibrated diameter fixtures where accessible | Profile limits require released CAD. |
| C03 | Bearing-seat diameter, depth, cylindricity and flange face | Bearing retention, creep, drag and service removal | In-process after machining and conditioning; 100% | Three-point bore gauge or suitable CMM; depth gauge; form measurement where tolerance demands | Diameter and fit must come from selected bearing tolerances, PA12 moisture/temperature behaviour and Engineering fit decision. |
| C04 | Bearing-seat axes, mutual alignment and face squareness | Binding, runout and bearing life | First-off and final 100% | Common master arbor/fixture, CMM, or runout fixture | Provisional target: axes/seat faces controlled to support no more than 0.10 mm TIR at the seating interfaces. Engineering confirmation required. |
| C05 | Outer rolling-surface radial runout relative to bearing axis | Smooth rotation, clearance and noise | Final 100% at both ends and mid-span | Rotate on approved bearing/master-arbor fixture; dial test indicator with raw traces | Provisional maximum 0.50 mm TIR; consider 0.25 mm if clearance/noise analysis requires. Engineering confirmation required. |
| C06 | Unloaded straightness and loaded deflection | Clearance, contact distribution and structural performance | FAI unloaded; conditional proof/load test | Defined supports, laser/CMM or indicator path; separate gravity sag from geometric error | Provisional unloaded straightness: 1.0 mm over full length. Loaded deflection/permanent set require Engineering load criteria. |
| C07 | Pin diameter, pin axis, bracket holes, thread and axial retention | Bearing fit and installation | Incoming/in-process/final 100% | Micrometer, bore gauge, thread plug gauge, CMM and assembly gauge | Use bearing supplier fit and released metal drawing. Retain M6x1 only if approved redesign does. |
| C08 | Bracket contour and mounting-hole relation to roller axis | Deck fit and installed alignment | FAI full; final 100% interface gauge | CMM/template fixture; assembly trial in representative jig | Limits require controlled deck/interface geometry. |
| C09 | Minimum installed clearance / exposed roller amount | Prevent rubbing while maintaining contact | FAI assembly and under conditional proof load | Representative installation fixture, feeler gauges/scan at defined positions | The legacy apparent 2 mm note is not adopted. Engineering must clarify the measurand and worst-case minimum. |
| C10 | Rolling-surface texture and local defects | Wear, noise, sealing and friction | Final 100% visual; FAI quantitative texture | Stylus profilometer on machined surfaces; optical/coupon method for powder-bed surfaces | Provisional Ra <= 12.5 micrometres on rolling surface and Ra <= 3.2 micrometres on post-machined bearing seats; confirm against wear/noise and supplier capability. |
| C11 | Edge radii and sharp-edge removal | Handling, stress concentration and adjacent damage | In-process and final 100% visual/tactile | Radius gauge, comparator, visual under controlled lighting | Provisional nonfunctional edge break >= 0.5 mm; preserve drawing-specific radii such as legacy R5 only if redesigned CAD confirms them. |
| C12 | Sealing, drainage, venting and powder-removal features | Water retention, corrosion, trapped powder and imbalance | FAI design review; in-process cleanliness; final 100% | Borescope/visual, mass before/after cleaning, controlled air flow; conditional water test | Geometry and water-ingress/drainage criterion require Engineering. No trapped loose powder or blocked drainage path. |
| C13 | Mass and balance indication | Weight target and rotating behaviour | Final 100% mass; conditional balance if speed demands | Calibrated balance; defined support for balance check | Record to suitable resolution, provisionally 1 g. Acceptance band must reference approved CAD mass and project target. |
| C14 | PA12 material, porosity, anisotropy, warpage and moisture state | Strength, dimension stability and water uptake | Incoming/build record; FAI; conditional validation | Material/build certificate, orientation map, witness coupons, scan; CT/density only if triggered | Grade, property basis, reprocessed-powder limits and conditioning state require Engineering/supplier evidence. |
| C15 | Carbon-tube dimensions and straightness | Hybrid alignment and bond geometry | Incoming 100% | Micrometer/bore gauge, length fixture, straightness check | Released tube specification required. |
| C16 | Adhesive joint engagement, bondline, surface preparation and cure | Load transfer and environmental durability | In-process 100% process record; FAI validation | Witness marks, controlled gap/engagement gauges, cure log, witness coupons; CT/ultrasound or proof test if triggered | Adhesive system and joint acceptance require Engineering. Visual evidence alone cannot establish internal bond integrity. |
| C17 | Free rotation, axial retention, drag/noise and rub | Basic functional operation | Final 100% | Approved assembly fixture; measured starting/running torque if criterion is issued | No roughness, seizure, axial release or contact/rub. Torque and noise limits require Engineering. |

## Provisional Tolerance Strategy by Concept

These are feasibility bands for Engineering review, not approved drawing tolerances.

| Concept | General non-interface geometry | Bearing seats / interfaces | Alignment and runout | Key Quality position |
|---|---|---|---|---|
| MJF PA12 printed end sections on carbon tube | Start design review with +/-0.5 mm for clearance-neutral local printed features and fit-derived limits for the installed envelope. Do not use this as a supplier guarantee. | Provide machining stock; post-machine after controlled conditioning. Fit must be derived from the selected bearing and PA12 state. | Assemble in a coaxial fixture; inspect C04-C06 after cure and machining. | Preferred over as-printed precision at the bearing seat. Freeze build orientation and lot. |
| Carbon tube / printed hybrid | Provisional overall-length target +/-0.5 mm where ends can be trimmed/machined in a controlled assembly; tube specification controls body geometry. | Machine both seats in one referenced setup where practicable, or verify with a common arbor after assembly. | Candidate 0.10 mm seat-interface TIR and 0.50 mm rolling-surface TIR, subject to clearance/load analysis. | Adhesive bond and fixture control become special in-process evidence; final inspection cannot reconstruct missing cure/surface-preparation evidence. |
| Single-piece hollow SLS PA12 | Start design review with +/-1.0 mm for non-interface overall/profile features, but use scan-to-CAD and fit-derived limits. Long-body warpage may dominate and supplier capability must be demonstrated. | Post-machine both seats after printing, depowdering and conditioning; a common setup or verified datum transfer is required. | Same functional candidates as above; do not relax alignment merely because the body is printed. | Require build-volume confirmation, orientation, cooling/warpage evidence, complete powder escape and no trapped powder. |
| Selected alternative | No generic tolerance assigned. | Reissue the characteristic matrix against the selected process and released configuration. | Preserve the same function-derived measurands. | Process capability is evidence, not the source of the functional requirement. |

Overall length, profile, clearance and mass limits must be set by stack-up, load and installation requirements. Supplier advertised additive tolerances do not replace MORFRAC acceptance criteria.

## Measurement Method and Equipment

- Define datums before measurement: preferably the two approved bearing-seat axes/faces plus one clocking feature. If the redesign uses different interfaces, Engineering must define an equivalent datum system.
- Measure flexible rollers in a repeatable support condition. Record support span, orientation, temperature, humidity and whether gravity sag is included.
- For runout, use installed bearings only if their clearance and seating are part of the measurand; otherwise use a calibrated master-arbor fixture. Record indicator traces at both ends and mid-span.
- For post-machined bores, use a bore-measurement method capable of detecting ovality at multiple axial and angular positions.
- For scan-to-CAD, retain the raw point cloud, alignment method, datum scheme, software/version, filtering and colour-map scale.
- For surface texture on powder-bed material, use a defined accessible track or representative build coupon; do not equate visual appearance with an Ra value.
- Equipment suitability, range, resolution, MPE, calibration scope and applicable uncertainty must be reviewed after tolerances are approved. No universal resolution or uncertainty ratio is adopted in this preliminary plan.
- Original raw observations, corrected values, conversions, derived runout/deflection and conformity decisions must remain separate.

Current capability limitations: PHYSICAL_INSPECTION_NOT_AVAILABLE; QUALITY_SYSTEM_ACCESS_NOT_CONFIGURED.

## Calibration / Traceability

Before prototype inspection, record for every instrument:

- equipment identity and serial;
- valid calibration certificate, range and applicable points;
- as-found/as-left status, correction and uncertainty;
- traceability chain applicable to the result;
- intermediate checks and fixture/master identity;
- environmental validity and operator competence.

A sticker or certificate alone is not proof that a particular result is traceable or that the equipment is suitable.

## Additive and Hybrid Process Risks

| Risk | Potential effect | Base control | Conditional escalation trigger |
|---|---|---|---|
| Print porosity / incomplete fusion | Strength reduction, water ingress, local breakout at machined seats | Approved material/process declaration, visual inspection, sealed-surface design review, witness coupon and no unsupported machining into thin porous wall | CT or density/section validation when load path, leakage, unexplained mass, surface indications or supplier evidence makes internal integrity uncertain |
| Warpage / thermal distortion | Misalignment, runout, clearance loss | Freeze build orientation and packing; scan FAI after cooling, depowdering and conditioning; inspect final assembly | Additional spatial samples or supplier corrective action when FAI or build-position extremes show drift |
| Anisotropy | Direction-dependent strength and creep | Engineering freezes build orientation; obtain orientation-specific property evidence and witness coupons | Mechanical coupon or component proof test when property basis is not applicable to the actual build/orientation |
| Moisture conditioning | Bore growth, mass change, creep and fit change | Define controlled inspection/service conditioning state; record temperature, RH, time and mass/dimension stability; machine and inspect in the approved sequence | Environmental conditioning study when seat fit or clearance margin is sensitive to service humidity/water exposure |
| Bearing-seat post-machining | Ovality, breakout, burrs, loss of coaxiality | Leave machining stock; machine after conditioning; use sharp controlled tooling and datum fixture; 100% bore and alignment inspection | Process trial/coupon when minimum wall or porous surface risks breakout |
| Trapped powder / blocked hollow body | Imbalance, contamination, water retention | Designed escape/drain paths, documented depowdering, borescope/air-flow check and mass reconciliation | CT/section only when cleaning cannot be verified nondestructively |
| Adhesive-joint variation | Low strength, eccentricity, creep and water path | Controlled surface preparation, adhesive batch/shelf life, mix, bondline, engagement, fixture, cure and witness coupons | NDT or proof test when the joint is structurally critical, inaccessible, or process evidence is incomplete |
| Carbon/stainless/environmental interface | Moisture path or galvanic/corrosion concern | Engineering material-isolation and sealing review; inspect barrier continuity | Environmental exposure test when service compatibility is not already substantiated |

## Staged Inspection Plan

### Incoming

For every received lot/build:

- verify part identity, revision and quantity;
- verify selected PA12 grade, build ID, machine/process, orientation and supplier inspection/build records;
- verify carbon-tube material, dimensions, straightness and traceability for hybrid concepts;
- verify bearing manufacturer/part/lot and dimensional certificate where required;
- verify stainless pins/brackets and thread/finish evidence;
- verify adhesive identity, batch, shelf life, storage and required cure data;
- inspect all printed and composite items visually for cracks, delamination, incomplete fusion, contamination, warpage, blocked holes and handling damage;
- assign and preserve unit IDs.

### In-process

- Record depowdering and cleaning before any surface is closed.
- Record conditioning state before final machining/measurement.
- Inspect machining stock and minimum remaining wall before/after seat machining.
- Measure bearing seats 100% immediately after machining.
- For hybrids, record tube/end preparation, cleaning, primer if any, adhesive batch/mix, application time, engagement, bondline control, fixture, cure time/temperature and witness coupon.
- Inspect alignment after cure and before any irreversible finishing.
- Record sealing/coating and verify drainage/vent paths remain open.
- Preserve all adverse readings and reasons for any controlled remeasurement.

### First article

A full FAI includes all C01-C17 applicable to the selected concept, raw measurement evidence, equipment/calibration review, process records, material/build evidence and exceptions.

- Quantity 5: one complete FAI from the first controlled setup/build, selected from a challenging build position where applicable, plus 100% CTF checks on all five.
- Quantity 10: one complete FAI per distinct build/orientation/setup; if all ten share one common additive build and one setup, use at least two full-profile FAI units from spatial extremes/first-and-last assembly, plus 100% CTF checks on all ten.
- Repeat FAI after material grade, supplier, machine, orientation, major parameter, geometry, machining setup, adhesive, fixture or controlled drawing change.

This is prototype risk-based coverage, not an AQL plan. It does not imply that every unmeasured characteristic conforms.

### Final

Inspect every prototype for:

- identity and revision;
- overall length/interface envelope;
- bearing-seat diameter/depth and seating condition;
- runout at both ends and mid-span;
- straightness in the defined support state;
- pin/bracket interface and axial retention;
- minimum installed clearance in the approved fixture;
- visual surface/edge/sealing/drainage condition;
- mass;
- free rotation, rub, noise/roughness and retention;
- complete material, build, machining, adhesive and calibration records;
- open NCR, deviation or concession status.

No final inspection substitutes for missing material/build, conditioning, machining or adhesive process evidence.

## Sampling for Prototype Lots of 5 and 10

- All CTF characteristics C01, C03-C09, C11-C13 and C17: 100% inspection for lots of 5 and 10.
- All units: 100% identity, visual condition, mass, rotation and traceability review.
- Full 3D profile: one unit for five when one homogeneous setup/build applies; two units for ten from spatial/setup extremes. Increase to one per distinct build/orientation/setup.
- Destructive sectioning is excluded.
- No AQL, inspection level, Ac/Re number or switching rule is created. If production acceptance sampling is later desired, accountable Quality must approve the lot definition, defect classes and risk basis.

## Proof, Load and Rotation Evidence

Base scope before prototype approval:

- 100% unloaded rotation/retention check in the approved assembly fixture;
- recorded runout and any starting/running torque only after Engineering sets torque limits;
- FAI loaded-rotation demonstration at the approved representative radial/axial load;
- pre/post test dimensional and runout comparison;
- observation of rub, seizure, permanent set, cracking, joint movement, bearing migration, water/powder release and abnormal noise.

Engineering must provide test load, proof factor, rate, dwell, cycles, supports, temperature/moisture state and acceptance limits. No numeric proof load or cycle count is invented here.

Conditional work:

- component proof load when the load path or structural margin is not otherwise validated;
- adhesive-joint proof test and witness-coupon testing when the joint is structural;
- environmental conditioning/water exposure when fit, swelling, sealing or corrosion is material;
- CT/porosity examination when internal integrity or cleaning cannot be substantiated;
- fatigue/endurance test when service cycle life is a prototype-approval requirement.

Destructive ultimate testing requires separate human authority and is not included.

## Raw Data, Uncertainty and Decision Rule

No raw prototype measurements, calibration certificates or uncertainty budgets were supplied. Therefore no conformity conclusion is possible.

Before evaluating conformity:

- define the approved specification limits and measurand;
- retain raw values with unit, unit ID, date/time, method, device, operator/source, environment and calibration state;
- apply only documented corrections and retain both raw and corrected results;
- determine applicable measurement uncertainty for tight fits, runout, deflection and borderline results;
- approve the decision rule before reviewing results;
- state conforming, nonconforming or indeterminate characteristic-by-characteristic.

Near any limit without an approved uncertainty-aware decision rule: INDETERMINATE_DECISION_RULE_REQUIRED.

## NCR / Containment

No measured nonconformance or record-integrity concern is evidenced in the supplied material. If a prototype fails any approved requirement:

- link requirement, actual condition, raw evidence, configuration and unit ID;
- identify affected build, material batch, machine, orientation, machining setup, adhesive batch, fixture and time window;
- request human segregation/containment;
- preserve all results and do not remeasure until pass;
- route disposition to Engineering/Quality/Production: HUMAN_NCR_DECISION_REQUIRED.

## Release Evidence

Prototype approval requires the matrix: requirement -> evidence -> result -> decision status.

Minimum pack:

- approved redesigned drawing/CAD/BOM and selected alternative;
- controlled characteristic matrix and inspection plan;
- material/build, bearing, tube, metal and adhesive traceability;
- build orientation, conditioning and process records;
- FAI and 100% CTF raw results;
- calibration, equipment-suitability and uncertainty evidence;
- approved decision rules;
- proof/load/rotation results where triggered;
- all NCRs, deviations and concessions with accountable decisions;
- Engineering and human Quality review.

Current status: RELEASE_EVIDENCE_INCOMPLETE. HUMAN_RELEASE_REVIEW_READY is not issued.

## Bottom-up Quality Effort Estimate

Scope: internal Quality engineering review, inspection-plan preparation and reporting only. It excludes physical inspection, measurement, laboratory testing, destructive testing, supplier contact, external sharing, prototype acceptance and release.

| Phase | Accountable discipline | Deliverable / activity | Qty | Hours/unit | Person-hours | Basis |
|---|---|---|---:|---:|---:|---|
| Evidence review | Quality | Source/configuration review and controlled extraction | 1 | 2.0 | 2.0 | One preliminary drawing, assigned scope and origin objective |
| Requirements | Quality | CTF matrix and Engineering decision list | 1 | 3.5 | 3.5 | Seventeen characteristics across shared interfaces |
| Metrology | Quality/Metrology | Process-specific tolerance candidates and measurement-method mapping | 1 | 4.0 | 4.0 | MJF, SLS, hybrid and selected-alternative framework |
| Inspection planning | Quality | Incoming, in-process, final, FAI and 5/10-unit coverage | 1 | 3.5 | 3.5 | One integrated plan, not separate duplicate procedures |
| Risk review | Quality | Porosity, warpage, anisotropy, moisture, machining and bond controls | 1 | 2.5 | 2.5 | Solve-independent risk/control table |
| Test evidence | Quality with Engineering inputs | Proof/load/rotation evidence and release checklist | 1 | 2.0 | 2.0 | Protocol requirements only; no physical execution |
| Reporting | Quality | Internal report composition, traceability and limitations | 1 | 3.0 | 3.0 | One versioned internal review |
| Verification | Independent Quality reviewer | Technical check, corrections and issue review | 1 | 2.0 | 2.0 | One independent review cycle |
|  |  | **Expected base total** |  |  | **22.5** | **3.0 person-days at 7.5 h/day** |

Scenario range:

- Optimistic: 18.5 h if approved CAD/BOM, selected concept and all Engineering limits arrive together and one review cycle suffices.
- Expected: 22.5 h for the current preliminary three-concept scope and one independent review.
- Adverse: 30.5 h if revised CAD requires a delta review (+2.5 h), fit/clearance requirements require substantial matrix revision (+3.0 h), and a second consolidated review cycle is needed (+2.5 h).

Conditional additions, only when triggered:

| Trigger | Quality deliverable | Hours |
|---|---|---:|
| Approved redesigned CAD/drawing becomes available | Configuration/tolerance delta review and matrix update | 2.5 |
| Supplier capability/build/FAI evidence supplied | Evidence suitability review | 2.0-4.0 |
| Tight tolerance or borderline result | Characteristic-specific uncertainty budget and decision-rule record | 2.0-3.0 |
| CT/porosity examination required | Inspection specification plus returned-data review | 4.0 total |
| Proof/load/rotation testing required | Test protocol and returned-result review | 5.0-6.0 |
| Structural adhesive validation required | Joint validation plan and returned-result review | 5.0-6.0 |
| Additional consolidated design review cycle | Update/check/issue | 2.5 |

Independent sanity check: the expected sequence is approximately three Quality person-days—one day for evidence/requirements, one day for metrology and staged inspection planning, and one day for risk/test/report/check integration. This reconciles to 22.5 h without a balancing adjustment.

Confidence: medium for the base planning deliverable. The largest uncertainty is the selected concept and maturity of the later Engineering/CAD package; physical inspection/test effort is intentionally not estimated or implied.

## Limitations and Owners

- Engineering/CTO: approve functional datums, tolerances, fits, clearance, loads, material/process basis, selected concept and prototype acceptance criteria.
- CAD/Drafting: issue controlled redesigned CAD and dimensioned drawings with datum scheme and revision.
- Production/supplier: execute and record printing, machining, bonding, conditioning, inspection and testing.
- Quality human authority: approve decision rule, sampling policy if later used, NCR disposition participation and prototype release review.
- This agent did not inspect, measure, test, quarantine, accept, release, certify or share any product externally.

## Related Links

- [Assigned Quality issue MORAAAAA-510](/MORAAAAA/issues/MORAAAAA-510)
- [Origin project issue MORAAAAA-505](/MORAAAAA/issues/MORAAAAA-505)
