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

# 04 | Preliminary process FMEA
Draft for review · internal · v02. Editable grid. All consequences hypothetical for Robopedics confirmation before transfer. Existing prevention and detection unverified for every row. V = 764 v01 line, topic leads only. No agreed scores or occurrence, detection or residual data. H = serious potential or compromised containment, M = indirect screen with separate mandatory gates. Priority sets action sequence. All critical gaps prevent reliance. K = KMC quality coordinating the performers in 03. Verify before use, again after changes and after representative production. Close only with effectiveness evidence.

ID|Step|Failure|Cause|Local effect|Potential consequence|Existing prevention|Existing detection|Evidence|Priority|Proposed action|Control|Owner|Verify|Residual
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
F00|asset history|Asset drift|Reference degraded|systematic false pass across deliveries|systematic false pass across deliveries|unknown|unknown|V37|H|Reference artefact and channel simulator, recheck prior units|C00 R08|K|independent reference comparison and retrospective trace|open
F01|build header|Wrong transfer|Old print retained|wrong handed interface|wrong handed interface and unstable fit|unknown|unknown|V35|H|Compare traveller to signed variant register, stop issue|C01 R03|K|challenge withdrawn revision|open
F02|receipt and lot|Wrong roll|Similar labels|wrong reinforcement|wrong reinforcement and early fracture|unknown|unknown|V34|H|Scan or read label lot expiry certificate against order, segregate shipment|C02 R04|K|blind challenge mixed kits|open
F03|cold log|Warm transport or freezer excursion|Power loss|several rolls degraded, premature failure|several rolls degraded, premature failure|unknown|unknown|V34|H|Review logger, alarm and power events, isolate all exposed rolls|C03 R04|K|review alarm challenge and logger gaps|open
F04|parent and child balance|Excess exposure|Offcut clock lost|poor bonding|poor bonding and loss of support|unknown|unknown|V38|H|Sum timed exits through returns and offcuts using clock log, block descendants|C04 R04|K|reconstruct split and return transaction|open
F05|mould cycle and position|Tool wear or offset|Worn pins|shifted features across cycles, pressure points|shifted features across cycles, pressure points|unknown|unknown|V36|H|Template locators and inspect surface cycle and stops, bound since last check|C05 R05|K|compare first and latest independent profiles|open
F06|prep log|Wax transfer|Excess application|surface contamination|surface contamination and finish detachment|unknown|unknown|V36|H|Check approved agent lot and application with lit surface check, isolate interval|C06 R05|K|review preparation trial and witness panel|open
F07|ply tick and angle|Wrong or absent ply|Kit transposed|weak load path|weak load path and fall potential|unknown|unknown|V39|H|Read kit and angle template against axis, witness sequence, stop before covering|C07 R05|K|independent ply sequence demonstration|open
F08|film tally|Backing retained|Film blends with stack|internal separation|internal separation and fracture|unknown|unknown|V39|H|Pair removed films with ply list, lit sweep, isolate stack|C08 R05|K|witness film reconciliation on training kit|open
F09|stage log|Bridging|Radius inaccessible|void cluster|void cluster and fatigue initiation|unknown|unknown|V39|H|Inspect radii and record roller or vacuum history as applicable, stop lay-up|C09 R05|K|compare approved trial sections to stage records|open
F10|closure map|Uneven closure|Debris at stops|thickness wedge|thickness wedge and asymmetric support|unknown|unknown|V36|H|Check stop gaps and alignment with feelers, hold cavity group|C10 R06|K|check independent closure map|open
F11|load file|Interrupted cure|Power or sensor loss|shared undercure|shared undercure and sudden failure|unknown|unknown|V44|H|Compare mapped part channels and clock trace to cycle, block load and uncertain interval|C11 R06|K|simulate missing channel and dispatch lock|open
F12|serial and tool link|Demould damage|Early extraction|edge split|edge split and crack growth|unknown|unknown|V36|H|Maintain serial tag, examine edges under task lamp, isolate cracks|C12 R05|K|review mapped edges against defect references|open
F13|pre-fill map|Hidden porosity|Cosmetic filling first|hidden voids|hidden voids and later fracture|unknown|unknown|V44|H|Map indications under defined light before filler, photograph with scale, block finishing|C13 R07|K|challenge pre-finish gate using reference images|open
F14|edge map|Over-trim|Wrong trim guide|lost section|lost section and stress concentration|unknown|unknown|V39|H|Check stock and finished edge using section template, stop cutting|C14 R07|K|independent boundary measurement|open
F15|mass and stage|Wrong mass|Wrong stage or tare|material loss masked|material loss masked and weak unit accepted|unknown|unknown|V39|M|Weigh dry trimmed part before filler and hardware on tared balance, review stack and trim|C15 R07|K|use check mass and repeat stage|open
F16|station readings|Thin section|Excess probe force|biased reading|biased reading and undetected weak section|unknown|unknown|V39|H|Low-force ball gauge normal to T1 cuff T2 throat T3 foot, isolate thin zone|C16 R07|K|compare to independent low-force method|open
F17|gap and fit map|Distorted fit|Forced seating|springback masked|springback masked and poor alignment|unknown|unknown|V39|H|05 free gaps, profile and installed mating gauge, remove preload and hold|C17 R07|K|blind reseat against free scan|open
F18|coverage map|Internal damage|Edge shadow|missed delamination|missed delamination and sudden support loss|unknown|unknown|V39|H|Qualified ultrasonic comparison to representative standards if applicable, hold unexamined required zones|C18 R07|K|demonstrate coverage with known defects|open
F19|curve and set|Abnormal response|Rig flex|false stiffness decision|false stiffness decision and abnormal gait support|unknown|unknown|V39|H|05 load and local displacement trial, stop at anomaly|C19 R07|K|compare reference spring and local sensor|open
F20|final surface check|Residue or sharp edge|Dirty bench|residue or sharp fibre|residue or sharp fibre and skin injury|unknown|unknown|V39|H|Approved cleaning, light and edge comparator after authorised finishing, segregate residue|C20 R07|K|inspect after handling under agreed light|open
F21|pack log|Lost identity|Mixed racks|wrong side issued|wrong side issued and delayed containment|unknown|unknown|V38|H|Match side size serial to protected pack and held status label, reconcile group|C21 R09|K|reconcile mock swaps both directions|open
F22|signed dated decision|Unauthorised release|Shared signature|unreviewed unit reaches user|unreviewed unit reaches user|unknown|unknown|V31|H|Review mandatory fields deviations reinspection and delegation against live list, block release|C22 R09|K|challenge obsolete appointment|open
F23|customer link|Shipment mismatch|Stale dispatch list|held unit delivered|held unit delivered and exposure persists|unknown|unknown|V40|H|Compare released list to note carrier and delivery confirmation, block or escalate delivery|C23 R09|K|reconcile simulated blocked note with release list|open

## Shared failures and first actions
1. F11 and F03 can affect whole loads or freezer contents. Identify common power supply, logger and clock. Simulate loss and require independent evidence or hold every linked serial.
2. F01, F05 and F07 can reproduce the same defect through a whole revision, tool interval or kit. Check independently against tested configuration before hiding layers. Include F13 and F18 before any filling. Trace a failed tool back to its last verified state.
3. F00 and F21–23 can invalidate every apparent pass. Reconcile all affected releases and delivered records during a simulated failed gauge check. Require proof an unauthorised user cannot remove the block.

For F11 use briefing simulation. Add KMC occurrence by opportunities, escapes by independent recheck and approved device harm assessment before reassessing priority.

## Related Links

- [[2612396-Robopedics-ISO]] · MORAAAAA-787 · MORAAAAA-788
- [[MORAAAAA-764_v01_KMC_Robopedics_AFO_AuditChecklist]]
- [[MORAAAAA-788_v02_KMC_Robopedics_AFO_TechnicalBriefing]]
