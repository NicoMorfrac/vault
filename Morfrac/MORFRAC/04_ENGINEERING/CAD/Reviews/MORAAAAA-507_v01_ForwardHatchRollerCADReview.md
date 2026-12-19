---
type: cad_review
source_agent: Drafting_CAD_Agent
created: 2026-12-19
audience: internal
status: pending_review
confidentiality: internal_copyright_restricted
related_findings:
  - source drawing S4_1003_A is FIRST ISSUE, NOT FOR CONSTRUCTION
  - CAD_INPUT_BASELINE_REQUIRED for mature redesign concepts
related_concepts:
  - carbon_tube_mjf_pa12_end_sections
  - single_piece_sls_pa12
related_projects:
  - Forward Hatch Roller
related_reports: []
issue_id: 1f54c95e-1b2b-4844-a39c-567f294a0395
issue_identifier: MORAAAAA-507
report_revision: v01
source_revision: WP-01
source_attachment: 724_S4_1003_A_FORWARD_HATCH_ROLLER.pdf
source_attachment_sha256: d183cf96a28fb466a4bda704b9f1dea8ad643665d4f45acd8f1b82d4818b4898
---

# Forward Hatch Roller — CAD Review v01

## Objective and status

Internal CAD comparison-package intake and controlled reference-envelope reconstruction for the Forward Hatch Roller redesign, WP-01.

**REFERENCE ONLY — UNVERIFIED — INTERNAL ONLY — NOT FOR MANUFACTURE — NOT RELEASED**

The supplied drawing is copyright restricted and labelled **FIRST ISSUE, NOT FOR CONSTRUCTION**. This record is for the internal team only; no supplier/external distribution is authorised.

## Source evidence

- Assigned attachment: `724_S4_1003_A_FORWARD_HATCH_ROLLER.pdf`, SHA-256 `d183cf96a28fb466a4bda704b9f1dea8ad643665d4f45acd8f1b82d4818b4898`, page 1 and tiles A1–D4 reviewed.
- Drawing identity: S4_1003_A, Forward Hatch Roller, dated 12 Jan 2011, revision note: first issue/not for construction.
- The source shows the historic female-tooled composite roller, fixed end brackets, end pins and flanged bearings. Those installation components are preserved as interfaces only and are not redesigned here.

## Geometry baseline

Coordinate system used in the reference model: origin at roller axial mid-plane; X axial; Y/Z radial. Units: mm.

| Parameter | Value | Status | Source / derivation |
|---|---:|---|---|
| Overall length, L_OVERALL | 696 | source | roller longitudinal view |
| End outer diameter, D_END | 110 | source | roller longitudinal/end-cap view |
| Waist outer diameter, D_WAIST | 71 | source | roller longitudinal view |
| Taper length, L_TAPER | 253 | source | longitudinal view, left-side dimension |
| Waist length, L_WAIST | 190 | derived | 696 − 2 × 253; symmetry is a bounded visual assumption |
| Bearing family | McMaster 7804K145, flanged 440C SS | source | bearing detail |
| Bearing OD / ID / body length / flange thickness | 12 / 8 / 3.5 / 0.8 | source | bearing detail |
| Pin-interface nominal | Ø8 | source | drawing note/bearing ID |
| Carbon end-cap plate | Ø100 × 2.4 thick | source | roller end-cap note |

Reference-model verification: one closed body, X envelope −348 to +348 mm, Y/Z envelope ±55 mm, volume 4,057,517.709 mm³. The model contains only the externally derived envelope; it does not claim internal laminate, end-seat, pin, or bracket geometry.

## Unresolved dimensions and design decisions

**CAD_INPUT_BASELINE_REQUIRED** for mature concept models, manufacturing drawings, BOM/mass properties and any production-facing export.

1. Engineering: confirm whether the apparent 253 mm taper is mirrored at the opposite end, and provide the controlling axial stations/profile if not.
2. Engineering/Quality: specify bearing-seat datum scheme, actual seat diameter/depth, fit/tolerance, axial retention, and permissible coaxiality/runout.
3. Engineering: specify allowable wall thickness, minimum safety factor/load case, stiffness/deflection target and material/finish requirements for carbon/MJF PA12/SLS PA12 concepts.
4. Engineering/Production: approve drainage/cleaning opening policy, rib layout envelope, anti-rotation/retention concept, assembly method and any post-processing constraints.
5. Engineering/FEA/Quality: provide acceptance criteria and required analysis/inspection configuration.
6. Project/Engineering: identify the normal internal revision-cycle input and reviewers before creating replacement-concept drawings.

The source shows a historic carbon composite laminate and end-cap construction, but no authorised basis for substituting material, wall thickness, ribs, drainage, bearing-seat tolerances or retention. These are not inferred.

## Model and drawing disposition

- Built: `MORAAAAA-507_WP-01_reference-envelope_v01.sc` and STEP reference export, one external-envelope body only.
- Deferred: carbon-tube + MJF PA12 interfaces; hollow SLS PA12; any alternative concept; manufacturing and assembly drawings; BOM; mass properties for mature concepts.
- Automated production-drawing creation is not an approved release workflow. Any later drawing requires supervised technical review.

## Reference-output verification

| Check | Result |
|---|---|
| Native model saved | verified |
| STEP export provenance | verified, status match |
| Feature health | solved profile and one revolve feature; no errors |
| Body count | 1 |
| Units | mm |
| Release status | reference only; not for manufacture |

Native output: `C:/Users/nicol/Documents/paperclip 2/cad-output/solidcraft/MORAAAAA-507_forward-hatch-roller-reference-v01_05602e3d/MORAAAAA-507_WP-01_reference-envelope_v01.sc`

STEP output: `C:/Users/nicol/Documents/paperclip 2/cad-output/solidcraft/MORAAAAA-507_forward-hatch-roller-reference-v01_05602e3d/MORAAAAA-507_WP-01_reference-envelope_v01.step`

## Conditional CAD effort estimate

Judgement estimate for one experienced CAD specialist, excluding Engineering/FEA/Quality/Production review effort and based on receiving the unresolved baseline in one consolidated response.

| Activity | Quantity | Hours | Basis |
|---|---:|---:|---|
| Source clean-up, dimension register and reference-envelope reconstruction | 1 | 6 | drawing-only baseline; completed reference intake informs this allowance |
| Carbon tube + MJF PA12 concept model | 1 | 12 | 4 h interface layout + 4 h parametric features/assembly + 2 h verification + 2 h export/check |
| Hollow SLS PA12 concept model | 1 | 12 | 4 h shell/rib/drainage layout + 4 h feature modelling + 2 h verification + 2 h export/check |
| Concept drawing sheet | 2 | 6 each | controlled dimensions/notes, not release drawings |
| Assembly drawing sheet | 1 | 8 | views/BOM/balloons/checking; requires approved interfaces |
| CAD checking and mass properties | 2 concepts | 3 each | model/drawing/source-configuration checks |
| Normal internal revision cycle | 1 | 8 | consolidate comments, revise models/drawings, recheck and issue |
| Issue pack / review record | 1 | 3 | manifest, limitations, handoff package |

Expected CAD effort after baseline: **67 h**. Optimistic: **54 h** if all interfaces and criteria are already controlled and concepts need no rework. Adverse: **88 h** if source survey/reconciliation, additional interface iterations, or a third selected alternative is required. Largest uncertainty: approved bearing-seat/retention and structural wall/rib criteria.

## Required handoffs

- Engineering: resolve the six baseline/design decisions above.
- FEA: define analysis configuration after Engineering selects a concept; no FEA claim is made here.
- Production: provide process constraints for MJF/SLS and carbon-tube bonding/finishing after material route selection.
- Quality: identify datum/inspection expectations after Engineering establishes tolerances.

## Related Links

- Paperclip issue: MORAAAAA-507
- Source attachment: 724_S4_1003_A_FORWARD_HATCH_ROLLER.pdf (assigned attachment only)
- Controlled CAD output run: MORAAAAA-507_forward-hatch-roller-reference-v01_05602e3d
