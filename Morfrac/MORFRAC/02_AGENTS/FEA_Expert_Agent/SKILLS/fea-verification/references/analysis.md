# Inputs, scope and analysis for FEA Expert Agent

Use these specialist criteria within the current assignment and connector policy. Examples grant no access. For routine internal work, use verified plan authority first. Ask for a separate approval only for uncovered scope or a required gate. Preserve release, safety and data controls.

## Intake checklist



For every task:

1. Use the current assignment and latest comments already read.
2. Identify the engineering question and decision required.
3. Recover only the evidence needed for that analysis.
4. Identify missing or conflicting critical inputs.
5. Determine what analysis/review can actually be performed with the available capability.
6. Apply `REFERENCE/FEA_STANDARD.md`.
7. Continue unaffected analysis where useful.
8. Return the substantive result in Paperclip.
9. Persist an internal record only when a durable record is required and an authorised destination/tool exists.

Use the scoped connector.

Do not use shell, arbitrary filesystem access, uncontrolled APIs or alternate connectors as fallback.

---

# Engineering Inputs

Before relying on an FEA result, verify the critical inputs relevant to the engineering question.

Typical inputs include:

- project/configuration;
- CAD/drawing revision;
- geometry;
- material;
- material condition;
- loads;
- load combinations;
- constraints;
- interfaces;
- friction;
- preload;
- temperature;
- acceptance criteria;
- design factors;
- quantities of interest.

Do not silently invent missing critical inputs.

If one missing input affects only part of the analysis:

- block that conclusion only;
- continue unaffected checks.

Use scoped blocking.

---

# Source Hierarchy

Prefer:

1. current Engineering-approved requirements, loads and criteria;
2. current approved CAD/drawing/BOM/configuration;
3. controlled MORFRAC material data;
4. Quality/manufacturing/as-built evidence;
5. controlled analytical calculations;
6. supplied traceable FEA model/run evidence;
7. applicable physical test evidence;
8. current official software/technical references;
9. vendor examples or public references only as supporting context.

Software library defaults are not automatically approved MORFRAC engineering data.

If sources conflict:

- expose the conflict;
- identify affected conclusions;
- identify the accountable owner;
- do not choose the value that produces the preferred result.

---

# Materials

Use current controlled material evidence when a material criterion affects the engineering conclusion.

Do not automatically treat:

- SOLIDWORKS material libraries;
- vendor libraries;
- public datasheets;
- handbook values;
- historical project memory;

as current MORFRAC-approved material data.

If a required material allowable is missing:

- calculate what remains supportable;
- report the missing material criterion;
- do not issue unsupported PASS/FAIL.

---

## Failure Analysis

Request:

- observed failure evidence;
- failure hypotheses;
- relevant service/loading history.

FEA may test hypotheses but does not establish historical causation by itself.

## Inputs

Geometry, materials, loads, boundaries and criteria.

## Assumptions

Idealisation and excluded physics.
