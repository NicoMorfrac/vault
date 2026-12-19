---
type: engineering_review
source_agent: Engineering
created: 2026-12-19
audience: internal
status: pending_review
as_of: 2026-12-19
issue: MORAAAAA-506
issue_uuid: 203cd295-bf96-4f45-93db-7dba14776b47
revision: v01
project_revision: WP-01
related_findings:
  - forward_hatch_roller_inputs_incomplete
related_concepts:
  - carbon_tube_mjf_pa12
  - hollow_sls_pa12
related_projects:
  - Forward Hatch Roller
related_reports: []
confidentiality: internal_copyright_restricted
---

# Forward Hatch Roller Engineering Review and Input Register

## 1. Problem Statement

Review the legacy forward hatch roller drawing, define a common calculation and acceptance basis, compare the carbon tube plus MJF PA12 interface concept with the single-piece hollow SLS PA12 concept, identify whether a third concept is justified, define CAD and FEA interfaces, and estimate Engineering effort.

This is an internal technical review only. The source drawing contains copyright and use restrictions. No source reproduction, production approval, professional sign-off, manufacture, or external communication is authorised.

## 2. Inputs and Assumptions

Known facts verified directly from attachment 9ecd27a6-ea98-4ff1-9501-a0892d6fbb91, page 1, full-page render and tiles A1 through D4:

| Item | Verified drawing fact |
| --- | --- |
| Drawing | S4_1003_A, design 724, sheet 1 of 1 |
| Date and status | 2011-01-12; revision A; FIRST ISSUE, NOT FOR CONSTRUCTION |
| Roller envelope | 696 mm overall |
| Roller external profile | dia 110 mm ends; dia 71 mm shown at the waist; 253 mm from the left end to the shown waist reference line; shown taper angles 4.7 deg and 2.6 deg |
| Roller end detail | dia 100 mm x 2.4 mm quasi-isotropic carbon end caps; R5 external end detail |
| Legacy roller construction | Female-tooled, semi-closed ends, bladder bagged, clear epoxy finish |
| Legacy roller laminate note | CCU200 all over; CDB400 +/-45; CDB400 0/90 |
| Bearings | Two flanged double-shielded 440C stainless steel ball bearings, drawing part 7804K145; 8 mm ID; 12 mm OD; 13.6 mm flange OD; 3.5 mm body width; 0.8 mm flange thickness |
| End pins | Stainless steel; two; dia 8 mm journal; dia 10 mm shoulder; 9 mm journal length; 17 mm shown overall to the flange rear face; 3 mm flange thickness; 19 mm hole-centre spacing; dia 6.2 mm upper hole; dia 10.05 mm lower feature; R6 and R10 shown |
| End brackets | Mirrored composite pair; 110 mm top width; 20 mm flange; R22 local outer feature; dia 44 mm local feature; dia 10.2 mm lower hole; upper hole drilled and tapped M6x1.0 |
| Bracket laminate note | CCU200 outer plies with alternating CDB400 +/-45 and 0/90 plies as drawn; bonded 2.4 mm quasi-isotropic carbon plate on one side |
| Installation context | Roller exposed 25 mm across the indicated point; location note 1813 mm from station 5 approximately |
| Source limitation | Drawing requires builder dimension checks and restricts reproduction and use |

No unreadable value has been inferred. The PDF is not treated as production CAD or as evidence of as-built dimensions.

Common calculation basis for all redesign concepts:

- Use one controlled CAD envelope and one coordinate system.
- Preserve the verified external roller envelope and installation interfaces unless a later approved requirement changes them.
- Use the actual measured bearing-centre support span. Do not substitute the 696 mm roller envelope for the support span.
- Apply identical load cases, load positions, contact lengths, boundary conditions, environmental reductions, life targets, and safety factor to every concept.
- Derive support reactions from the supplied load positions and actual support model.
- Treat each load patch explicitly. Do not assume load distribution.
- Use only authorised material properties from 04_ENGINEERING/Materials/.
- Use project-specified safety factors. If none are approved when calculation starts, the Engineering default Required FoS = 2.0 must be declared before use.
- Evaluate the same output set: mass, radial and axial reactions, deflection, runout contribution, strength, local bearing-interface response, shell or wall buckling, fatigue or creep where applicable, environmental durability, and manufacturing tolerance sensitivity.

## 3. Missing Inputs

| ID | Required input | Minimum definition | Owner / effect if unresolved |
| --- | --- | --- | --- |
| MI-01 | Applied loads | Line or contact loads, units, direction, contact length or patch, and axial positions along the roller | Design owner; blocks reactions, stiffness, strength, buckling, bearing, and mass sizing |
| MI-02 | Static and dynamic cases | Normal operation, opening and closing, vessel motion, hatch slam, transient amplification, and simultaneous loads | Design owner; blocks governing load set |
| MI-03 | Impact and misuse | Impact energy or force-time basis, dropped-object or foot load, jammed hatch, and overload case | Design owner; blocks accidental case screening |
| MI-04 | Safety basis | Required FoS by failure mode and any applicable standard or class requirement | Design authority; default 2.0 is not applied in this review |
| MI-05 | Deflection and runout | Maximum elastic roller deflection, total indicated runout, local surface waviness, and measurement condition | Design owner; blocks stiffness acceptance |
| MI-06 | Life | Design cycles, duty cycle, rotational speed, dwell, bearing life target, maintenance interval, and allowable permanent set | Design owner; blocks fatigue, bearing life, and PA12 creep evaluation |
| MI-07 | Environment | Minimum and maximum temperature, UV exposure, wet and dry duration, seawater, cleaning chemicals, fuels, oils, and galvanic constraints | Design owner; blocks property reductions and durability acceptance |
| MI-08 | Surface interaction | Abrasion limit, friction target, permitted hatch marking, contact material, contact geometry, and finish requirement | Design owner; blocks surface and wear selection |
| MI-09 | Bearing alignment and fit | Bearing retention, housing fit and tolerance, allowable misalignment, axial float, sealing, lubrication, replacement method, and bearing data | Design owner and bearing supplier data; blocks interface acceptance |
| MI-10 | Installation geometry | Measured bracket spacing, bearing-centre span, bracket angular alignment, deck contour, axial clearances, roller-to-hatch clearance, and assembly access | CAD / survey owner; blocks controlled CAD and boundary conditions |
| MI-11 | Mass | Maximum acceptable roller assembly mass and whether bearings, pins, and brackets are included | Design owner; blocks mass acceptance |
| MI-12 | Current problem evidence | Failure mode, photographs, wear, deformation, noise, seizure, corrosion, delamination, runout, maintenance history, and measured as-built condition | Asset owner; blocks failure-targeted redesign |
| MI-13 | Retention decision | Confirm whether brackets, pins, bearings, external profile, and attachment holes must remain unchanged | Design authority; blocks interface freeze |
| MI-14 | Concept architecture | For carbon tube plus MJF PA12: tube OD, wall, layup, printed-section extent, joint length, bond or mechanical retention, and load path. For SLS PA12: wall, ribs, drain or powder removal, print orientation, inserts, and post-processing | Engineering / CAD; blocks section properties and mass |
| MI-15 | Material data | Authorised stiffness, strength, density, fatigue, creep, temperature, moisture, UV, print-orientation, and allowable data for each exact material and process; adhesive data if used | Engineering data owner; no authorised material source is supplied |
| MI-16 | Manufacturing capability | Available carbon tube sizes and tolerances, MJF and large-format SLS build volume, minimum walls, dimensional capability, inspection data, and supplier process controls | Manufacturing owner; blocks feasibility and tolerance basis |
| MI-17 | Quality acceptance | Inspection datums, dimensional tolerances, NDT or proof test, runout method, bearing fit verification, and acceptance sampling | Quality owner; blocks release criteria |
| MI-18 | Authoritative geometry | Native CAD or controlled survey of the roller, brackets, deck interfaces, and hatch contact profile | CAD / survey owner; the PDF is reference evidence only |

All missing inputs should be returned as one controlled package. Load origin must identify how each load was obtained. Loads will be treated as design loads unless explicitly stated otherwise.

## 4. Calculations

No numerical structural or mass calculation is permitted from the supplied inputs.

The common analytical sequence, once MI-01 through MI-18 are resolved as applicable, is:

1. Reactions and internal actions:
   - Sum of forces = 0
   - Sum of moments = 0
   - Derive V(x), M(x), torque T(x), and axial force N(x) from each supplied load patch and position.

2. Stiffness:
   - Derive section properties from controlled CAD.
   - Integrate curvature kappa(x) = M(x) / (E I(x)) using the actual boundary conditions.
   - For composite tube sections, use the authorised laminate stiffness model rather than an assumed isotropic modulus.
   - Compare maximum calculated deflection and calculated runout contribution with MI-05.

3. Strength and stability:
   - For isotropic PA12 sections, calculate stress from the controlled section and authorised properties.
   - For carbon composite sections, calculate ply or laminate response using authorised allowables.
   - Calculate local wall and global shell buckling for the actual taper, ribs, holes, and load patches.
   - Utilization U = applied effect / allowable effect.
   - U <= 1: PASS.
   - U > 1: FAIL.

4. Bearing and pin interfaces:
   - Calculate reactions at each bearing.
   - Check bearing life, static rating, fit, alignment, housing deformation, pin bending, and local printed or bonded interface response using authorised data.
   - If a plain-bearing or pin projected-area check is applicable, p = F / (d x L).
   - Pressure calculated using projected area method; actual distribution not evaluated

5. Mass:
   - Carbon tube plus MJF PA12: m = rho_tube x V_tube + rho_PA12 x V_printed + sum of retained hardware masses + adhesive or inserts.
   - Hollow SLS PA12: m = rho_PA12 x V_net_printed + sum of retained hardware masses.
   - Legacy laminate reference: m = laminate and resin mass from controlled laminate area and authorised cured material data + end caps + retained hardware.
   - CAD net volumes, exact densities, tube wall or laminate, printed wall and ribs, adhesive, inserts, and retention scope are missing. Numerical mass is not determined.

## 5. Results

Concept screen:

| Concept | Global load path | Principal technical risks | Mass result | Screening status |
| --- | --- | --- | --- | --- |
| Carbon tube plus MJF PA12 interface sections | Continuous carbon tube can be sized as the primary global member if the joint architecture confirms that intent | Printed-to-tube load transfer, bond or mechanical retention, bearing-seat deformation, PA12 creep and moisture response, tolerances, differential movement, and preservation of the functional external profile | NOT DETERMINED | No stiffness, strength, buckling, life, or bearing-interface result |
| Single-piece hollow SLS PA12 | Printed shell, ribs, and bearing interfaces carry all global and local loads | Global deflection, long-term creep, local shell buckling, print anisotropy, porosity, distortion over 696 mm, bearing-seat ovalisation, environmental reductions, and large-format process capability | NOT DETERMINED | No stiffness, strength, buckling, life, or bearing-interface result |
| Legacy female-tooled carbon roller | Drawing control reference only; not advanced as a third redesign concept | No verified as-built data, loads, material allowables, test history, or failure evidence; high skilled-labour process is contrary to the redesign objective | NOT DETERMINED | Reference only; no PASS or FAIL conclusion |

A third redesign concept is not justified from the current evidence. Adding one now would introduce unverified materials, interfaces, or manufacturing assumptions.

CAD input and interface definition:

- Create the external roller surface from native CAD or controlled survey, not from raster scaling.
- Freeze the roller coordinate system, 696 mm envelope, verified diameters, taper locations and angles, bearing centres, end clearances, bracket planes, and hatch contact profile.
- Model both retained and replaceable interface options only after MI-13 is decided.
- Carbon tube concept CAD must define tube OD and wall, printed-section extent, joint geometry, bond line or mechanical retention, bearing carriers, fillets, assembly sequence, and inspection datums.
- SLS concept CAD must define wall thickness, ribs, bearing inserts or seats, print orientation, powder removal and drainage, access, fillets, datum strategy, machining allowances, and post-processing.
- Each CAD concept must return net material volumes, centre of mass, section properties, tolerance stack, bearing alignment, and minimum clearances.

FEA input definition and justification:

- Detailed FEA is not justified now because the loads, acceptance criteria, authorised material models, exact wall and rib geometry, interfaces, and boundary stiffness are absent.
- Start with analytical reaction, beam, section, and shell screening after input closure.
- Detailed FEA becomes justified if local bearing or bonded interfaces cannot be bounded analytically, shell buckling governs, nonlinear contact or impact is required, printed anisotropy is material to the result, or analytical utilization approaches 1.0.
- The FEA input deck must include controlled geometry, process-specific material models, property reductions, contact and joint definitions, measured or justified support stiffness, every load patch and case, imperfections for buckling where required, mesh convergence, and sensitivity cases.
- Required outputs are reactions, deflection, bearing-seat deformation, stress or strain utilization, buckling factor, interface forces, contact response where applicable, and sensitivity to wall, fit, alignment, and material reductions.

Engineering effort estimate, person-hours:

| Activity | Accountable person | Optimistic | Expected | Adverse | Basis |
| --- | --- | ---: | ---: | ---: | --- |
| Input consolidation and requirements closure | Lead Engineer | 3 | 5 | 8 | One controlled input package; adverse includes incomplete returns |
| CAD interface and model-definition support | Lead Engineer | 4 | 8 | 14 | Breakdown below |
| Global reaction, stiffness, and strength screening | Lead Engineer | 3 | 6 | 10 | Breakdown below |
| Local bearing-interface and buckling screening | Lead Engineer | 3 | 6 | 10 | Breakdown below |
| Mass, BOM technical comparison, and ranked review | Lead Engineer | 2 | 4 | 6 | Two redesign concepts plus legacy reference |
| FEA decision note and input deck, no solver execution | Lead Engineer | 1 | 2 | 4 | Analytical gate and interface definition |
| Internal report, self-check, and one revision | Lead Engineer | 4 | 6 | 10 | Breakdown below |
| CAD, FEA, Quality, and manufacturing interface coordination | Lead Engineer | 2 | 4 | 8 | Meeting duration x Engineering participant only |
| Total own Engineering effort | Lead Engineer | 22 | 41 | 70 | Base route; detailed FEA execution excluded |

Allowances above 8 hours are constituted as follows:

- CAD interface and model-definition support, 4 / 8 / 14: geometry control 1 / 2 / 4; carbon tube interfaces 1 / 2 / 4; SLS wall and rib definition 1 / 2 / 3; tolerances and manufacturing notes 1 / 2 / 3.
- Global screening, 3 / 6 / 10: loads and reactions 1 / 2 / 3; section properties and stiffness 1 / 2 / 4; strength and utilization 1 / 2 / 3.
- Local screening, 3 / 6 / 10: bearing and pin interfaces 1 / 2 / 4; shell buckling 1 / 2 / 3; life and environment checks 1 / 2 / 3.
- Report, self-check, and revision, 4 / 6 / 10: drafting 2 / 3 / 5; self-check 1 / 2 / 3; one revision 1 / 1 / 2.

Scenario assumptions:

- Optimistic: complete verified inputs and native CAD are supplied once; one concept iteration; analytical screening governs; no detailed FEA.
- Expected: one clarification cycle; two geometry iterations; analytical screening plus interface sensitivity; no solver execution.
- Adverse: geometry reconstruction or survey coordination is required; multiple load positions and property reductions; three concept iterations; interface rework.
- If detailed FEA is triggered, additional own Engineering interface and review effort is 4 / 8 / 14 hours: geometry review 1 / 2 / 4; boundary and load audit 1 / 2 / 3; result review 1 / 3 / 5; comment resolution 1 / 1 / 2. FEA model creation and solver execution belong to the FEA Expert and are excluded.
- Independent technical checking by a separate reviewer is necessary and excluded from own Engineering hours; planning allowance 3 / 5 / 8 hours.
- No comparable recorded actual hours were supplied. This is judgement from the shortest credible competent-team sequence. Confidence is low until MI-01 through MI-18 are closed. The largest uncertainty is whether local interfaces and the hollow SLS shell require detailed FEA and additional geometry iterations.

## 6. Governing Criterion

Input sufficiency governs. No structural, mass, bearing, life, environmental, or manufacturing acceptance criterion can be numerically evaluated.

For future concept acceptance, the governing criterion will be the largest utilization among strength, deflection, runout, buckling, bearing or interface, fatigue or creep, environmental durability, mass, and manufacturing constraints, using one common input set.

## 7. Safety Assessment

- Required FoS: project value not supplied; Engineering default 2.0 is not applied without loads and authorised properties.
- Yield FoS: NOT CALCULATED.
- Ultimate FoS: NOT CALCULATED.
- Bearing/PV FoS: NOT CALCULATED. The source uses ball bearings; bearing life and fit data are missing. PV is not applicable unless a plain-bearing interface is introduced.
- Material FoS: NOT CALCULATED.
- Design margin: NOT CALCULATED.
- Governing utilization: NOT CALCULATED.
- Classification: NOT EVALUATED. No PASS or FAIL conclusion is permitted from the supplied inputs.
- Excluded checks: numerical stiffness, strength, buckling, bearing life, bearing fit, fatigue, creep, impact, environmental durability, wear, abrasion, friction, mass, tolerance capability, and proof test.
- The drawing status is NOT FOR CONSTRUCTION and cannot support production release.

## 8. Recommendations

Ranked recommendation for the next engineering stage only:

1. Carbon tube plus MJF PA12 interface sections.
2. Single-piece hollow SLS PA12.

The ranking is a development priority, not structural acceptance. The carbon tube concept is ranked first because it permits the global member and local interface functions to be sized separately after the load path is defined. The hollow SLS concept places global stiffness, creep, shell buckling, dimensional stability, and bearing-seat performance in one printed structure and therefore needs more unresolved evidence before it can be accepted.

The ranking changes if common-basis calculations show that the carbon-to-PA12 joint or external-profile architecture cannot meet interface, fit, durability, or mass criteria, or if verified SLS PA12 process data and tests demonstrate compliance with the same loads, deflection, runout, life, environment, and bearing requirements.

Before either concept proceeds to detailed CAD or FEA, close MI-01 through MI-18 as applicable in one controlled input package. Do not send the source drawing externally without separate authorisation.

## 9. Sources

- Paperclip issue MORAAAAA-506, UUID 203cd295-bf96-4f45-93db-7dba14776b47, assigned scope and attachment register.
- Root issue MORAAAAA-505, UUID ce106dca-e016-46d7-b17b-00fdaad9d211, approved project objective and deliverables.
- Attachment 9ecd27a6-ea98-4ff1-9501-a0892d6fbb91, 724_S4_1003_A_FORWARD_HATCH_ROLLER.pdf, SHA-256 d183cf96a28fb466a4bda704b9f1dea8ad643665d4f45acd8f1b82d4818b4898, page 1, full-page render and tiles A1 through D4.
- MORFRAC engineering and document-control guidance read for this run.

## Related Links

- Paperclip: MORAAAAA-506
- Origin: MORAAAAA-505
- Intended project context: Forward Hatch Roller
