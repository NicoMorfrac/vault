---
type: quality_review
source_agent: Quality_Inspection_Metrology_Agent
created: 2027-01-02
audience: internal
status: draft
project_name: 2612396-Robopedics-ISO
revision: v02
issue: MORAAAAA-788
originating_issue: a8e2e86e-b98d-45a4-9056-42336e6c5dca
related_findings: []
related_concepts: []
related_projects: ["2612396-Robopedics-ISO"]
related_reports: [MORAAAAA-764]
---

# 03 | Manufacturing and inspection control plan
Draft for review · internal · v02. Sheet source. All rows proposed for every applicable size and side. Source names are required inputs, all unverified. Q = KMC quality. Every failure or unknown invokes R10 physical and dispatch hold, interval trace and signed disposition. Q may restart work only after documented correction and verification with required R02 customer/design approvals. Component release still requires C22. Record serial, revision, date, operator, raw evidence and status on each linked entry.

Control|Risk|Check|Variant|Method and equipment|Acceptance|Source needed|Frequency and reason|Performer|Record|Reaction|Resume
---|---|---|---|---|---|---|---|---|---|---|---
C00|F00|R08 Asset drift|all applicable|Reference artefact and channel simulator|TBD — approval required|metrology procedure|each use and after shock for bias|Q|asset history|recheck prior units|Q per R02
C01|F01|R03 Wrong transfer|all applicable|Compare traveller to signed variant register|TBD — approval required|drawing and PO|each job for revision|Q|build header|stop issue|Q per R02
C02|F02|R04 Wrong roll|all applicable|Scan or read label lot expiry certificate against order|TBD — approval required|material spec|each receipt for identity|stores|receipt and lot|segregate shipment|Q per R02
C03|F03|R04 Warm transport or freezer excursion|all applicable|Review logger, alarm and power events|TBD — approval required|supplier storage spec|continuous plus each issue for gaps|stores|cold log|isolate all exposed rolls|Q per R02
C04|F04|R04 Excess exposure|all applicable|Sum timed exits through returns and offcuts using clock log|TBD — approval required|supplier handling data|every withdrawal for cumulative effect|stores|parent and child balance|block descendants|Q per R02
C05|F05|R05 Tool wear or offset|all applicable|Template locators and inspect surface cycle and stops|TBD — approval required|tool drawing|each setup for wear|tool lead|mould cycle and position|bound since last check|Q per R02
C06|F06|R05 Wax transfer|all applicable|Check approved agent lot and application with lit surface check|TBD — approval required|release instruction|each preparation for residue|operator|prep log|isolate interval|Q per R02
C07|F07|R05 Wrong or absent ply|all applicable|Read kit and angle template against axis, witness sequence|TBD — approval required|issued stack|each ply before concealment|operator plus witness|ply tick and angle|stop before covering|Q per R02
C08|F08|R05 Backing retained|all applicable|Pair removed films with ply list, lit sweep|TBD — approval required|lay-up instruction|each face while visible|operator|film tally|isolate stack|Q per R02
C09|F09|R05 Bridging|all applicable|Inspect radii and record roller or vacuum history as applicable|TBD — approval required|qualified consolidation sheet|each stage before closure|operator|stage log|stop lay-up|Q per R02
C10|F10|R06 Uneven closure|all applicable|Check stop gaps and alignment with feelers|TBD — approval required|qualified closure sheet|each close for shift|tool lead|closure map|hold cavity group|Q per R02
C11|F11|R06 Interrupted cure|all applicable|Compare mapped part channels and clock trace to cycle|TBD — approval required|qualified process spec|each load and position for shared risk|oven lead and Q|load file|block load and uncertain interval|Q per R02
C12|F12|R05 Demould damage|all applicable|Maintain serial tag, examine edges under task lamp|TBD — approval required|demould instruction|each extraction for damage|operator|serial and tool link|isolate cracks|Q per R02
C13|F13|R07 Hidden porosity|all applicable|Map indications under defined light before filler, photograph with scale|TBD — approval required|defect atlas|each surface before concealment|inspector|pre-fill map|block finishing|Q per R02
C14|F14|R07 Over-trim|all applicable|Check stock and finished edge using section template|TBD — approval required|trim drawing|each edge for irreversible loss|trimmer|edge map|stop cutting|Q per R02
C15|F15|R07 Wrong mass|all applicable|Weigh dry trimmed part before filler and hardware on tared balance|TBD — approval required|stage mass specification|each unit initially for gross drift|inspector|mass and stage|review stack and trim|Q per R02
C16|F16|R07 Thin section|all applicable|Low-force ball gauge normal to T1 cuff T2 throat T3 foot|TBD — approval required|section drawing|each station per unit for local thinning|inspector|station readings|isolate thin zone|Q per R02
C17|F17|R07 Distorted fit|all applicable|05 free gaps, profile and installed mating gauge|TBD — approval required|interface drawing|each critical fit plus full first article for transfer|inspector|gap and fit map|remove preload and hold|Q per R02
C18|F18|R07 Internal damage|all applicable|Qualified ultrasonic comparison to representative standards if applicable|TBD — approval required|approved integrity plan|each suspect and trial article plus approved coverage for latent risk|qualified specialist|coverage map|hold unexamined required zones|Q per R02
C19|F19|R07 Abnormal response|all applicable|05 load and local displacement trial|TBD — approval required|approved test envelope|qualification only then each if proven safe and required|test lead|curve and set|stop at anomaly|Q per R02
C20|F20|R07 Residue or sharp edge|all applicable|Approved cleaning, light and edge comparator after authorised finishing|TBD — approval required|finish and contact spec|every unit for contact|inspector|final surface check|segregate residue|Q per R02
C21|F21|R09 Lost identity|all applicable|Match side size serial to protected pack and held status label|TBD — approval required|pack instruction|each pack for swap|stores|pack log|reconcile group|Q per R02
C22|F22|R09 Unauthorised release|all applicable|Review mandatory fields deviations reinspection and delegation against live list|TBD — approval required|agreement and release procedure|every serial for authority|appointed releaser|signed dated decision|block release|Q per R02
C23|F23|R09 Shipment mismatch|all applicable|Compare released list to note carrier and delivery confirmation|TBD — approval required|PO and dispatch procedure|each dispatch plus receipt for escape|dispatch|customer link|block or escalate delivery|Q per R02

## Decision and D4 crosswalk
K process owner supplies validated instructions and Q verifies assets before use. Robopedics design authority agrees product limits, variants, defect and repair criteria, service loads and sampling before acceptance. Obtain current supplier storage and exposure rules before issue. Incomplete evidence blocks the relevant step. Never reset out-time on return. Sum each counted interval per approved exposure definition, inherit parent time at cut, add child increments, compare with authorised limit.

V38–40 suggests header and material fields C01–04, lay-up and cycle checks C05–11, inspection C12–20 and signoff C22. Verify or add unique roll/offcut clocks, excursion decisions, tool history, ply witness, pre-fill maps, native trace location and channel position, gauge scope and uncertainty, free or fitted state, concession scope, hold clearance and dispatch reconciliation C00–23. No field confirmed implemented.

For C00 and C14–19 bind drawing revision, datum, station, units, environment, conditioning, asset ID, range, resolution, traceable certificate, uncertainty and validity at time of use. Estimate combined uncertainty including reference, drift, seating, operator, force and temperature. Proposed rule pending agreement for bilateral limits L and H requires corrected reading x with x−U ≥ L and x+U ≤ H for expanded uncertainty U with recorded coverage. Overlap is indeterminate. Escalate outside results. On failed verification quarantine equipment, bound prior results since last valid check by range and direction of bias, identify deliveries, remeasure independently and document impact before reuse.

## Qualification and routine evidence
For the reported manually controlled oven verify actual channel count. Map representative light and heavy loads across hot and cold positions using independently calibrated sensors on representative laminate, mould and air. Determine thermal lag, sensor attachment repeatability and gradients. Challenge placement, interruption and recovery under an approved trial protocol. Repeat independent runs to bound variation against pre-agreed material and product criteria. Correlate histories to authorised coupon cure-state, void and mechanical evidence. Establish worst-case coverage and safe abort rules before production. Requalify after heater, controller, sensor strategy, tooling mass, stack, recipe, loading or site changes or unexplained drift.

Record each load configuration, unit positions, channel IDs and attachment, actual part temperatures versus time, ramp, dwell from qualifying channels, extrema, overshoot, cooling, pressure or vacuum if specified, clock, manual adjustments, alarms and interruptions. Preserve original data and review signature. Air setpoint cannot resolve laminate lag. Lost data triggers R06 simulation in briefing.

First article per variant, cavity and relevant change compares full geometry, lay-up, cure and interfaces to transfer pack. Mass confounds resin and trim. Local thickness misses intervening defects. Profile misses internal damage. Trim and mating checks show sampled clearance only. Visual checks miss buried voids. Ultrasound needs geometry-specific coverage and defect sensitivity, especially at edges. Stiffness integrates response and may miss local flaws. Separate design verification of ultimate strength and fatigue under approved life cases from routine inspection. Obtain representative device validation from L. Reduce repeated noncritical checks only after measurement capability, stable independent lots, escape history, risk rationale and written customer sampling terms. Restore intensive checks on change or failure.

## Estimate • editable sheet
Incremental judgement for one experienced team reusing 02–05. One family and cell, one review, existing bench and oven, no redesign. Low ready files, middle minor corrections, high fragmented records and repeated setup. Observe first batch to replace estimates. Hours per single package or event. B and P minutes are extra checks per load and unit. Exclude manufacturing and oven elapsed time. Optional stiffness and scanning separate.

Activity|Unit|Low|Base|High
---|---|---|---|---
M transfer and limits|h|4|8|14
M qualification protocol and review|h|6|10|18
M fixture concepts to trial definition both|h|6|10|16
M independent check revision coordination issue|h|3|5|8
K registers and hold drill|h|3|5|8
K mapping setup and trial|h|6|10|18
K training and competency demonstration|h|2|4|8
B receipt and exposure review|minutes|5|8|12
B mould and logger setup|minutes|8|12|20
B trace review and reconciliation|minutes|7|12|18
P identity and ply witnesses|minutes|6|10|16
P pre-fill finish and mass|minutes|4|7|12
P geometry including fixture 05|minutes|5|8|12
P release and pack verification|minutes|3|5|8
Optional stiffness 05|minutes|10|15|25
Optional K scan setup|h|2|4|8
M core|h|=SUM(C2:C5)|=SUM(D2:D5)|=SUM(E2:E5)
K core|h|=SUM(C6:C8)|=SUM(D6:D8)|=SUM(E6:E8)
Batch|minutes|=SUM(C9:C11)|=SUM(D9:D11)|=SUM(E9:E11)
Part|minutes|=SUM(C12:C15)|=SUM(D12:D15)|=SUM(E12:E15)
Annual K inspection|h|=(ROUNDUP(C24/C23,0)*C20+C24*C21)/60|=(ROUNDUP(D24/D23,0)*D20+D24*D21)/60|=(ROUNDUP(E24/E23,0)*E20+E24*E21)/60
Batch size|parts|5|5|5
Annual volume|parts|100|100|100
M rate EUR/h|input|||
K rate EUR/h|input|||
Setup labour EUR|conditional|=IF(COUNT(C25:C26)=2,C18*C25+C19*C26,"UNPRICED")|=IF(COUNT(D25:D26)=2,D18*D25+D19*D26,"UNPRICED")|=IF(COUNT(E25:E26)=2,E18*E25+E19*E26,"UNPRICED")
Annual checks EUR|conditional|=IF(ISNUMBER(C26),C22*C26,"UNPRICED")|=IF(ISNUMBER(D26),D22*D26,"UNPRICED")|=IF(ISNUMBER(E26),E22*E26,"UNPRICED")

Sheet starts A1. Scenario inputs assume one roll review per load and full batches except last, illustrative only. M 19/33/56 h, K 11/19/34 h, batch 20/32/50 min, part 18/30/48 min. Optional stiffness adds 10/15/25 min only after qualification. Scope M fixture work here covers trial definition only. Conditional extended activities require separate agreement.

Item|Quantity basis|EUR low|EUR high|Excluded pending
---|---|---|---|---
Dimensional fixture 05|one modular set|||CAD and quote
Functional fixture 05 optional|one rig|||range and quote
Oven logger and probes|one set if needed|||channel survey
External mapping and material qualification|one campaign|||load matrix and lab quote
Internal integrity service|per covered part|||coverage and quote
Recurring calibration|per asset per year|||inventory and intervals
Strength and fatigue|per design programme|||life cases and lab scope
Detailed drawings, rebuilding missing files and extra trials|per change|||scope and fees

Blank prices excluded from labour subtotals. No full implementation price. Add each fixture once here. No hardware purchases.

## Related Links

- [[2612396-Robopedics-ISO]] · MORAAAAA-787 · MORAAAAA-788
- [[MORAAAAA-764_v01_KMC_Robopedics_AFO_AuditChecklist]]
- [[MORAAAAA-788_v02_KMC_Robopedics_AFO_TechnicalBriefing]]
