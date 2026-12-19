---
type: fea_strategy_review
source_agent: FEA_Expert_Agent
created: 2026-12-19
audience: internal
status: pending_review
as_of: 2026-12-19
issue: MORAAAAA-508
issue_uuid: 2c388ff2-8481-45bc-9a4f-1f1302ffc381
report_revision: v01
related_findings:
  - solve_independent_structural_risk_comparison
  - missing_inputs_for_validated_results
related_concepts:
  - carbon_tube_with_mjf_pa12_sections
  - single_piece_hollow_sls_pa12
related_projects:
  - Forward Hatch Roller
related_reports: []
---

# Forward Hatch Roller FEA Strategy and Structural Comparison

**INTERNAL — COPYRIGHT-RESTRICTED SOURCE**  
**NOT FOR DESIGN RELEASE**  
**RUN NOT EXECUTED**  
**UNVALIDATED**  
**PASS/FAIL NOT ASSESSED**

## Problem Statement

Define the structural-analysis basis for comparing two replacement roller concepts while preserving the original installation envelope and interfaces:

1. standard carbon tube with MJF PA12 external/end sections; and
2. single-piece hollow SLS PA12 roller.

The supported decision is whether analytical screening is adequate for either concept, what detailed analysis is required, which concept has lower solve-independent structural risk, and which inputs must exist before quantitative or validated results can be produced.

No solver execution was requested through a validated solver connector, and none was available. This note is an internal analysis definition and risk comparison, not a model, solver result, certification, manufacturing release, or structural approval.

## Evidence and Status

- Assigned issue MORAAAAA-508, revision WP-01.
- Originating issue MORAAAAA-505, defining the two concepts and the objective to preserve external geometry and installation interfaces while reducing labour, cost, and weight.
- Drawing attachment 724_S4_1003_A_FORWARD_HATCH_ROLLER.pdf, drawing S4_1003_A, dated 2011-01-12, attachment SHA-256 d183cf96a28fb466a4bda704b9f1dea8ad643665d4f45acd8f1b82d4818b4898.
- The drawing is marked FIRST ISSUE, NOT FOR CONSTRUCTION and contains copyright/reproduction restrictions. It is suitable here only for restricted internal scope definition.
- No separate Engineering input register containing approved values was present in the authorised evidence. The missing entries required for that register are defined below.

## Geometry and Interfaces Observed

The drawing shows a female-tooled composite roller supported at both ends by flanged bearings on stainless pins, with carbon end brackets attached into local deck reinforcement. Dimensions below are drawing observations for analysis scoping only and must be reverified against controlled CAD or a current approved drawing before modelling.

- Approximate roller length: 696 mm.
- Nominal end outside diameter: 110 mm.
- A local reduced outside diameter is shown as 71 mm; the body is variable-section rather than a constant cylinder.
- Semi-closed roller ends use nominal 100 mm diameter by 2.4 mm quasi-isotropic carbon end plates bonded with toughened epoxy.
- The original roller laminate is called up as CCU200 plus CDB400 at ±45 degrees and 0/90 degrees, but cured ply thicknesses, constituent properties, process condition, and allowables are not supplied.
- Two flanged double-shielded stainless bearings are shown with 8 mm ID, 12 mm body OD, 13.6 mm flange OD, nominal 3.5 mm body width, and 0.8 mm flange thickness.
- Stainless end pins are shown with an 8 mm bearing journal, with the pin/support plate geometry welded into an end fitting.
- Each end bracket is a contoured carbon laminate with a local 2.4 mm quasi-isotropic carbon plate, a curved bearing/pin region, M6 fastener features, and a bonded/fastened interface to locally built-up deck structure.
- The installed views show the roller under the forward hatch, locally exposed at a cross joint, with non-parallel surrounding surfaces and end interfaces that can introduce asymmetric reactions.

These observations define the load path but are not adequate to generate model-ready geometry, fits, clearances, wall thicknesses, print build orientations, or as-built tolerances.

## Engineering Question and Quantities of Interest

For each concept, determine whether the roller and its interfaces can carry approved operational, proof, accidental, assembly, and life-cycle loads without unacceptable:

- functional deflection or loss of hatch clearance;
- global bending or shear failure;
- local shell buckling or ovalisation;
- printed-material yield, rupture, creep, or fatigue;
- composite ply failure;
- bearing-seat crushing, pull-out, or relaxation;
- adhesive/interface shear or peel failure;
- pin, bearing, bracket, fastener, or deck-interface overload;
- contact damage, excessive pressure, or wear;
- instability or adverse load redistribution.

Required outputs, once inputs exist, are bearing reactions, roller displacement, directional stresses/strains, contact pressure/resultants, interface resultants, buckling/collapse indicators, utilisation or factor of safety by explicit mode, and mass.

## Exact Missing Critical Inputs

### Engineering / CTO

- Approved load magnitudes, directions, combinations, spatial distributions, durations, cycle counts, and design factors.
- Hatch mass and centre of gravity; operational actuation loads; expected roller contact patch and moving-load path.
- Dynamic amplification, slam/impact, maintenance/person loads, jam or seized-bearing torque, accidental and proof/ultimate cases.
- Required service life, duty cycle, operating speed, allowable permanent set, and inspection interval.
- Maximum permitted roller and hatch deflection/clearance change.
- Acceptance criteria and safety factors for strength, stability, bearing retention, adhesive/interface failure, fatigue, creep, and serviceability.
- Environmental envelope: temperature, water/moisture conditioning, chemicals/UV where applicable, and fire or other regulatory constraints.
- Whether brackets/deck are in comparison scope or treated as verified interfaces.

### CAD / Configuration

- Validated STEP/solid models for both concepts and the installed assembly, including hatch contact surface, bearings, pins, brackets, deck reinforcement, fasteners, and adhesive regions.
- Current configuration/revision and confirmation that the 2011 FIRST ISSUE drawing is geometrically representative.
- Exact reaction-plane spacing, roller profiles, wall thicknesses, ribs, transitions, fillets, bearing-seat geometry, bond lengths, and end-section interfaces.
- Fits, clearances, tolerances, bearing retention method, axial-location scheme, assembly sequence, and permissible misalignment.
- Print orientation and build envelope for every printed part.

### Materials and Manufacturing

- Carbon-tube laminate schedule, cured ply thicknesses, fibre/resin system, process, orthotropic elastic data, directional strength/strain allowables, environmental knockdowns, and statistical basis.
- Adhesive identity, bondline thickness, cure/process, surface preparation, shear/peel or cohesive allowables, durability data, and quality acceptance.
- MJF and SLS PA12 process-specific data in all relevant build directions: elastic modulus, shear modulus, Poisson data, yield/ultimate strength and strain, compression/bearing strength, creep/relaxation, fatigue, moisture/temperature dependence, density, and allowable/statistical basis.
- Approved treatment of print anisotropy, porosity, unfused regions, surface condition, heat history, powder refresh ratio, finishing, and dimensional capability. No arbitrary porosity reduction factor is acceptable.
- Bearing and pin ratings/material condition, bracket/deck laminate data, fastener preload/allowables, and any inserts or local reinforcements.
- As-built inspection plan, minimum wall/rib limits, bearing-installation controls, dimensional inspection, and representative coupon/prototype test evidence.

Until these inputs are controlled, quantitative utilisation and PASS/FAIL are blocked only; the analysis strategy and qualitative comparison remain usable.

## Proposed Load Cases

No numerical loads are assigned in this note. Engineering must populate and approve the following matrix.

1. Normal operational contact load at the governing hatch position, using the physical contact patch rather than an arbitrary point load.
2. Moving/localised contact at the most adverse axial position, including the reduced section and geometric transitions.
3. Asymmetric or one-sided load producing unequal bearing reactions, torsion, and bracket/deck load redistribution.
4. Actuation with bearing friction, misalignment, or a defined jam/seized-bearing torque.
5. Approved proof and ultimate combinations with consistent design factors and material allowable basis.
6. Accidental/maintenance/person or slam/impact load if required by the design basis.
7. Bearing installation, press fit or retention preload, and assembly-induced residual stress.
8. Thermal and moisture-conditioned cases, including differential expansion where the carbon/PA12 interface is relevant.
9. Repeated operational spectrum for fatigue and polymer creep/relaxation over the required life.
10. Manufacturing-tolerance cases for minimum wall, maximum clearance/misalignment, and weakest approved print orientation.

## Model Idealisation

### Global Model

Use an assembly-level model sufficient to retain the variable roller section, both bearings, pins, bracket/deck compliance, and hatch contact path. The global model establishes reactions, overall stiffness, torsion, contact distribution, and boundary loads for local submodels.

- Represent thin smooth roller or carbon-tube regions with composite shells when layup reference surfaces and offsets are controlled.
- Use quadratic solids for thick printed transitions, bearing seats, end fittings, adhesive regions, and local bracket details where through-thickness fields matter.
- Do not use a fixed roller end or broad bonded contact as a substitute for bearings, pins, and compliant deck interfaces.
- A global/local submodel is acceptable if interface displacements and resultants are transferred and equilibrium is demonstrated.

### Supports, Bearings, and Contacts

- Model bearing radial support at the physical reaction planes, with correct radial/axial degrees of freedom and bearing stiffness where available.
- Unless assembly evidence requires otherwise, locate one bearing axially and permit the other to float to avoid artificial axial restraint.
- Represent 8 mm pins and bracket interfaces by connectors or solids that reproduce shear, bending, clearance, and bracket compliance; review connector resultants.
- Use finite-sliding surface contact between hatch and roller with separation permitted. Apply friction only from approved evidence and assess sensitivity if it can change load position or torque.
- Model bearing-seat contact/fit and retention sufficiently to evaluate local pressure, pull-out, creep, and installation stress.
- For the hybrid concept, represent the carbon-tube/printed-section load transfer using the actual adhesive, interference, mechanical interlock, or fasteners. Bonded contact is acceptable only if a fully bonded interface is the controlled manufacturing state and interface failure is assessed separately.
- Represent bracket/deck attachment with actual bolt/bond pattern and surrounding support stiffness. A rigidly fixed bracket flange is suitable only as a bounding sensitivity case.
- Numerical stabilisation must be disclosed, quantified, and shown not to control reactions or governing results.

## Study-Type Selection

- A linear-elastic global study may be used for initial stiffness, reaction, and load-path screening if contact state is fixed and deformations are demonstrably small.
- The comparison model should use nonlinear static solution when contact opening/sliding, changing contact area, bearing clearance/fit, large displacement, or interface separation can affect the decision.
- Geometric nonlinearity is required for thin polymer shells or local instability where deformation changes stiffness or load path.
- Material nonlinearity is required if PA12 approaches directional yield, large strain, or creep-sensitive response; time-dependent analysis is required for life-dependent deformation.
- Eigenvalue buckling is screening only. If stability governs, use an imperfection-sensitive nonlinear collapse analysis based on controlled geometric imperfection bounds.
- Impact/slam requires a justified transient or equivalent dynamic method; a static factor must be approved rather than assumed.
- Fatigue and creep are separate assessments using approved spectra and process-conditioned data.

## Material Modelling and Print Assumptions

Printed PA12 shall not be modelled as generic isotropic library PA12 for a final decision unless controlled evidence demonstrates that this is conservative for all governing modes.

- Define build-coordinate material axes and map them to each printed region.
- Use process-, machine-, orientation-, thickness-, finishing-, temperature-, and moisture-conditioned properties.
- Treat porosity and process variation through controlled lower-bound properties or explicitly approved defect distributions, not an invented modulus/strength discount.
- Assess at least approved lower-bound, nominal, and upper-bound stiffness where stiffness redistributes contact or bearing loads.
- Assess directional strength/strain, compression/bearing, creep, fatigue, and notch sensitivity separately.
- Carbon laminates require actual ply angles, thicknesses, offsets, orthotropic properties, and an approved failure criterion. Max-strain with an approved interaction criterion is preferred over von Mises stress.
- Adhesive or mechanically interlocked interfaces require mode-appropriate shear/peel or cohesive criteria and durability knockdowns.

## Mesh and Convergence Expectations

- Record element family/order, shell formulation, integration, mesh sizes, quality metrics, node/element/DOF counts, contact discretisation, and local controls.
- Use local refinement at bearing seats, printed transitions, ribs/fillets, load patches, bond ends, bracket holes, and contact edges.
- For solid-modelled thin regions, use enough through-thickness resolution to capture bending and local gradients; three quadratic elements through thickness is a starting expectation unless a validated alternative is justified. Shells are preferred where thickness and layup definition support them.
- Use at least three planned mesh levels for governing quantities. Keep geometry, loads, contacts, and extraction method unchanged.
- Proposed numerical targets: less than 5% change in global displacement and reactions, and less than 10% change in non-singular local stress/strain, contact resultant, and connector/interface resultant across the final two refinements.
- Global force and moment reactions should balance applied loads to within 1% unless a tighter solver/energy criterion applies. Investigate any unexplained imbalance.
- Review solver warnings, rigid modes, iteration history, convergence, penetration, contact state, artificial/stabilisation energy, strain energy/work, and deformed shape.
- Likely singular regions include idealised point/edge loads, bearing-seat corners, sharp printed ribs, fixed bracket edges, bond terminations, and contact edges. Do not report a divergent peak node as physical stress; use a consistent path, section, hot-spot, linearised, or interface-specific extraction approved for the failure mode.

## Analytical Screening

Analytical calculations are valuable for verification and early rejection but do not validate either concept.

For a simply supported equivalent span L between bearing reaction planes:

- central load P: maximum moment PL/4 and deflection PL³/(48EI);
- uniformly distributed total load W: maximum moment WL/8 and deflection 5WL³/(384EI);
- off-centre point load P at distance x from the left support: left reaction P(L-x)/L and right reaction Px/L;
- constant tube section: I = π(Do⁴-Di⁴)/64.

For the variable-profile original envelope, use a piecewise EI integration or conservative minimum-section screen and compare against a beam model. Also screen bearing reactions, tube shear, local shell ovalisation/buckling, interface shear/peel demand, bearing pressure, and pin/bracket resultants with mode-appropriate equations.

### Concept 1 — Carbon Tube with MJF PA12 Sections

Analytical screening is sufficient for early sizing of global tube bending, shear, deflection, bearing reactions, and a conservative interface load demand once loads, tube section, and laminate properties are known.

Detailed FEA is necessary for final assessment of:

- load introduction from the hatch into non-axisymmetric printed sections;
- printed-section/contact/bearing-seat stresses and creep;
- adhesive or mechanical interface shear/peel and edge effects;
- local carbon-tube ovalisation/buckling;
- tolerance, misalignment, and bracket/deck stiffness effects.

### Concept 2 — Single-Piece Hollow SLS PA12

Beam/shell calculations can screen gross bending stiffness, mass, and obvious inadequacy, but they are not sufficient for structural equivalence or final acceptance. The variable section, local contact, thin-shell instability, bearing-seat load introduction, build anisotropy, porosity, creep, and tolerance sensitivity require detailed nonlinear analysis and physical evidence.

## Solve-Independent Structural-Risk Comparison

| Topic | Carbon tube + MJF PA12 sections | Single-piece hollow SLS PA12 |
|---|---|---|
| Global bending stiffness/weight | Lower risk if the carbon tube carries the span; efficient stiffness-to-mass | Higher risk; PA12 stiffness and creep govern the full span |
| Load-path clarity | Clear if printed sections have a controlled continuous interface to the tube | Continuous part, but internal load path depends strongly on wall/rib geometry |
| Interfaces | High local risk at adhesive/interlock, bearing seats, and stiffness transitions | Fewer assembly interfaces, but bearing transitions and internal printed features remain critical |
| Print anisotropy/porosity | Localised mainly to printed external/end sections | Governs essentially the entire structural body |
| Contact and wear | Printed contact surfaces require pressure, wear, and creep evidence | Same risks over a more highly stressed structural shell |
| Buckling/ovalisation | Carbon tube can reduce global instability; local printed shells still require checks | Higher sensitivity to thin-wall geometry, imperfection, and local contact |
| Dimensional stability | Mixed-material fits and differential expansion require control | Large-format print warpage, shrinkage, and bearing alignment are major risks |
| Verification burden | Moderate to high; global behaviour is analytically tractable | High; final conclusion depends on coupled geometry/process/material evidence |
| Analytical sufficiency | Adequate for global screening only | Adequate only for initial rejection/sizing |
| Preliminary structural risk | Lower of the two, conditional on a verified interface and bearing design | Higher until process-specific creep, anisotropy, buckling, and tolerance evidence is available |

Preliminary structural preference: carry the carbon-tube/MJF hybrid as the lead concept for structural development. Retain the single-piece SLS concept only if its cost/manufacturing advantage is material and the supplier can provide controlled process data, directional allowables, dimensional capability, and representative test evidence.

This is a risk ranking, not a PASS, material approval, or final concept selection. Confidence is medium for relative global risk and low for quantitative performance.

## Acceptance Metrics for the Detailed Option

Engineering must approve numeric limits before solving. The model shall report, as applicable:

- maximum roller and hatch displacement against functional clearance criteria;
- carbon ply strains and interaction utilisation against directional allowables;
- PA12 directional stress/strain utilisation for yield, ultimate, compression/bearing, creep, and fatigue;
- buckling eigenvalue for screening and nonlinear collapse factor when stability is relevant;
- bearing-seat pressure, retention, pull-out, local deformation, and life-dependent relaxation;
- adhesive/interlock shear, peel, or cohesive utilisation;
- bearing, pin, bracket, fastener, and deck-interface resultants/utilisation;
- contact pressure, area, slip, wear-relevant measures, and permanent set;
- reaction force/moment balance and expected load-path confirmation;
- mass and centre-of-mass comparison.

## Verification and Validation

Verification shall include unit/dimensional checks, beam/reaction calculations, comparison of shell/solid or global/local idealisations where material, mesh convergence by quantity of interest, equilibrium, solver-warning review, contact/resultant checks, and inspection of undeformed/deformed load paths.

Validation requires independent physical evidence. Minimum recommended evidence is:

- process- and orientation-matched PA12 coupons after representative conditioning/finishing;
- adhesive/interface specimens for the hybrid concept;
- dimensional inspection of printed parts and bearing alignment;
- bearing-seat insertion/retention testing;
- representative roller proof/deflection test with measured reactions or displacement;
- cyclic/creep test if life-dependent deformation can govern.

Calibration data are not independent validation. No validation evidence was supplied.

## Recommendation

1. Use the hybrid carbon-tube/MJF concept as the lead structural concept, subject to a controlled tube/printed-section interface and bearing-seat design.
2. Use analytical beam, reaction, and section screens to eliminate inadequate wall/tube options before FEA.
3. Do not claim structural equivalence of either concept from screening alone.
4. Trigger one detailed analysis option only after Engineering-approved loads/criteria, controlled process-specific material allowables, and validated CAD/assembly geometry are available.
5. For that option, analyse both concepts under one common load/acceptance matrix and common verification method; include contact, geometric nonlinearity, convergence, sensitivity, and Engineering review.
6. Validate the selected concept with process-representative coupons and a physical roller load/deflection test before design release.
7. Maintain the copyright restriction and NOT FOR CONSTRUCTION status of the source drawing; do not share it externally without separate authority.

## Bottom-Up Person-Hour Estimate

The estimate assumes one experienced analyst, one common report and issue cycle, two concepts, one approved load matrix, one main revision cycle, and reuse of controlled CAD supplied by the design owner. It is engineering judgement; no comparable recorded hours were supplied. Hours are person-hours.

### Base Work — Strategy, Screening Definition, and Internal Note

| Work item | Accountable discipline | Deliverable / quantity | Optimistic | Expected | Adverse | Basis |
|---|---|---:|---:|---:|---:|---|
| Drawing and interface review | FEA | 1 drawing/assembly basis | 2.0 | 2.5 | 4.0 | One page plus detail tiles; no CAD |
| Input-register reconciliation | FEA | 1 register review/gap list | 1.0 | 1.5 | 3.0 | Register values absent; exact prerequisites defined |
| Question, load-case, and acceptance definition | FEA | 1 common matrix | 2.5 | 3.5 | 5.0 | Two concepts, shared criteria |
| Solve-independent analytical/risk comparison | FEA | 2 concepts | 2.0 | 3.0 | 5.0 | Global screen plus local-risk review |
| Study, contact, mesh, convergence, and sensitivity plan | FEA | 1 common method | 2.0 | 2.5 | 4.0 | Common verification basis |
| Report, internal check, and record issue | FEA | 1 v01 note | 2.5 | 3.5 | 5.0 | Integrated report; one check cycle |
| **Base total** |  |  | **12.0** | **16.5** | **26.0** |  |

Base estimate confidence: medium. Largest uncertainty is the extent and maturity of any Engineering input register or concept geometry not supplied in this task.

### Conditional Triggered Option — Detailed CAD Preparation, Solving, and Review

Trigger: execute only when approved loads/combinations and criteria, process-specific material allowables, and validated CAD for both concepts and the installed interfaces are available. This is one conditional option, not base work. It excludes CAD design ownership, physical testing, material qualification, supplier testing, and additional design iterations.

| Work item | Accountable discipline | Quantity | Hours/unit O/E/A | Total O/E/A | Basis |
|---|---|---:|---:|---:|---|
| Input readiness gate and run matrix freeze | FEA + Engineering | 1 | 2 / 3 / 5 | 2 / 3 / 5 | Confirm common controlled basis |
| Analysis CAD cleanup/idealisation and exchange | CAD/FEA | 2 concepts | 4 / 5 / 8 | 8 / 10 / 16 | Reuse validated CAD; no concept redesign |
| Material cards and orientation mapping | FEA/Materials | 3 families | 2 / 3 / 5 | 6 / 9 / 15 | Carbon, MJF PA12, SLS PA12; adhesive included with hybrid family |
| Assembly model, supports, contacts, connectors | FEA | 2 concepts | 4 / 6 / 8 | 8 / 12 / 16 | Common assembly/interface basis |
| Mesh controls, nonlinear load matrix, solve diagnostics | FEA | 2 concepts | 4 / 6 / 8 | 8 / 12 / 16 | One approved matrix and one main rework cycle |
| Convergence, equilibrium, warnings, analytical verification | FEA | 2 concepts | 3 / 4 / 6 | 6 / 8 / 12 | Quantity-specific verification |
| Sensitivity and uncertainty cases | FEA | 2 concepts | 2 / 3 / 5 | 4 / 6 / 10 | Stiffness, friction, support, tolerances, print orientation |
| Comparative results and recommendation report | FEA | 1 integrated report | 4 / 6 / 8 | 4 / 6 / 8 | Shared report avoids duplicate authorship |
| Independent Engineering review and one revision | Engineering/FEA | 1 cycle | 3 / 4 / 6 | 3 / 4 / 6 | Domain decision remains with Engineering |
| Model exchange/record closeout | FEA | 1 package | 1 / 2 / 3 | 1 / 2 / 3 | Internal package only |
| **Conditional total** |  |  |  | **50 / 72 / 107** |  |

No individual unit allowance exceeds 8 hours; the quantities represent genuinely separate concepts or material families, not artificial row splitting.

Conditional estimate confidence: low to medium. The largest uncertainty is whether supplied CAD and process-specific PA12 data are analysis-ready. If the trigger is met at the optimistic maturity level, use approximately 50 person-hours; expected is 72; adverse is 107. A further concept redesign cycle, material qualification programme, prototype manufacture, or physical validation test must be estimated separately when defined.

If the conditional option is exercised after the base work, expected combined effort is 88.5 person-hours (range 62 to 133).

## Limitations and Confidence

- RUN NOT EXECUTED: no validated FEA/solver execution connector was available.
- No CAD model, mesh, solver log, convergence evidence, reactions, stresses, deflections, or result files exist from this work.
- PASS/FAIL NOT ASSESSED: loads, criteria, design factors, material allowables, and numerical verification are incomplete.
- UNVALIDATED: no independent physical validation evidence was supplied.
- Drawing dimensions are internal scoping evidence only and must be reverified because the source is FIRST ISSUE, NOT FOR CONSTRUCTION.
- The relative risk ranking is medium confidence for global structural behaviour and low confidence for local interface performance.
- Engineering review is required before concept selection, solver execution, prototype definition, or any design/manufacturing release.

## Related Links

- Paperclip issue MORAAAAA-508 (2c388ff2-8481-45bc-9a4f-1f1302ffc381).
- Originating Paperclip issue MORAAAAA-505 (ce106dca-e016-46d7-b17b-00fdaad9d211).
- Restricted attachment 724_S4_1003_A_FORWARD_HATCH_ROLLER.pdf, SHA-256 d183cf96a28fb466a4bda704b9f1dea8ad643665d4f45acd8f1b82d4818b4898.
