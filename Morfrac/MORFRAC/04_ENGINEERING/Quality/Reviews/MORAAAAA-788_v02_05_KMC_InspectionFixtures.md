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

# 05 | Inspecting a flexible AFO
Draft for review · MORFRAC internal · v02. Schematic side views, no CAD or scale. Assume continuous foot plate and upright. Confirm actual geometry, side, handedness, load axis, datum targets, tolerance zones, mating hardware and installation procedure with Robopedics before detailing. All forces, locations, limits and decision rules TBD — approval required. Use only under agreed trial scope.

## D • Free contour and installed fit • C16–17
```
       proximal
        _____  ← T1 cuff section / profile probe
       /    :  ← independent profile template
      /  g1 :    g1 = free gap along local normal
     /  ← T2 throat      ↓ removable mating master
 B →(_________________________  ← trim edge E
heel   ^ A1      ^ A2    ^ A3   toe → X
       +-------- base --------+
       C = transverse stop at heel (out of page)
       T3 = foot interface near A2
```
A1–3 are three non-collinear broad support pads in plan. Place A2 and A3 across the width. B locates longitudinally and C laterally. Agree secondary rotation locator where needed for unique clocking, independently of profile probes. Key interchangeable left/right and size inserts against the serial and master. Keep trim witness lines visible. Use separate released part definition, never a production mould as the sole reference.

Condition to agreed temperature and recovery time. Seat under gravity first. Record rocking, initial gaps, free edge offsets, interface alignment and T1–3 profile before attaching anything. Probe normal to the section with low force or optical readout. Avoid drawing a wall against the template. Derive maximum seating force by comparison with independent unloaded scans and the actual installation condition across compliant variants. Verify applied force with a calibrated force indicator. Stop if seating moves a critical reading beyond its agreed error allocation. Check installed fit separately with approved hardware sequence, restraint and preload. Record resulting gaps, force and interference. A forced fit cannot clear a free-state discrepancy.

Use a rigid plate, indexed supports, keyed inserts, section bridges, verified pins, gap standards, indicators and force gauge. Verify coordinates independently by traceable CMM and compare reference parts to independent scans. Check zero, stops and wear each session and after impact. Verify insert revision after swaps. Challenge with known offsets. Limited sections can miss twist between stations and internal flaws.

## S • Functional response • C19
```
     rigid frame reaction ←────────────┐
     actuator → [load cell] → (pad)    │
                             | cuff P  │
 independent probe frame →   • xP      │
                             |         │
                      xB •   )         │
                         ____|______   │
                         ↓ shoe clamp ↓│
                      ===foot nest=====┘
                          ↑ reaction
             horizontal force F → at height h
```
Foot held in a representative shoe insert at defined contact areas, cuff driven horizontally through a self-aligning saddle. Confirm axis and sign for each side, effective moment arm h, allowed rotation, strap loads and stop positions. Frame returns force through the nest to the actuator. Use independent differential probes at cuff and base along the load direction. Check slipping and pad indentation. Provide overload stop, guarding, alignment adjustment, calibrated load cell and amplifier, displacement probes and synchronised logger.

Establish limits from approved use loads, failure investigation, verified strain margins and repeated non-damaging trials on authorised development specimens including weakest variant and environmental extremes. Compare pre/post profile, residual response and appropriate damage examinations. Establish cumulative test budget including retests. Until signed, exclude production loading. No strength or fatigue inference.

1. Check unloaded zero and a reference spring. Fit part, document seating preload and zero at defined reference force.
2. Apply controlled increasing load through agreed stations, hold and log time, force and displacement. Stop on slip, anomaly or travel/force guard.
3. Unload at agreed rate through matching stations, recover for specified time and measure set relative to initial position at the same reference force. Preserve both branches.
4. Subtract fixture motion measured with a characterised rigid surrogate in the same path. For each force use d = change in (xP − xB) minus measured parasitic change within that span, corrected for surrogate deformation. Exclude motion already removed by the base probe. Calculate secant stiffness ΔF/Δd over specified stations only when resolvable. Compare each branch with approved lower and upper displacement bounds at each force, plus loop loss and absolute residual set limits. Apply 03 uncertainty rule to each. Any invalid curve holds the decision.

Cross-check force and displacement independently against traceable reference transducer and length standard across range in both directions. Compare curves with independent laboratory rig. Challenge blinded known-good and independently characterised anomalous development samples covering fibre angle, undercure and delamination. Document false accepts and false rejects by defect and location. A weak separation leaves C18 and process evidence essential and prevents substitution. Global response may miss small local defects.

## Trial and workload
For each concept two trained operators independently remove and reseat three representative parts including boundary cases three times each in random order. For S obtain cycle budget first. Compare within-operator spread, between-operator bias and reference error by station against agreed uncertainty allocation. Expand across sides and sizes before use. Verify software calculations with independent reference data. Set intervals from drift and use. Apply C00 retrospective review after drift.

Concept|Per check low/base/high min|Low EUR basis|High EUR basis
---|---|---|---
D|5/8/12|existing plate and manual probes, quote pending|new indexed base and optical readout, quote pending
S|10/15/25|existing qualified frame with adapters, quote pending|dedicated guarded rig and acquisition, quote pending

Times cover seating, reading and logging. Long conditioning, special recovery and full first article extra. Numeric price endpoints unpriced pending inventory, ranges, tolerances and quotations. Use 03 only for monetary inputs. Agree specifications, uncertainty budget, validation sample set, fee, scope and authority before engineering detail or fabrication.

## Related Links

- [[2612396-Robopedics-ISO]] · MORAAAAA-787 · MORAAAAA-788
- [[MORAAAAA-764_v01_KMC_Robopedics_AFO_AuditChecklist]]
- [[MORAAAAA-788_v02_KMC_Robopedics_AFO_TechnicalBriefing]]
