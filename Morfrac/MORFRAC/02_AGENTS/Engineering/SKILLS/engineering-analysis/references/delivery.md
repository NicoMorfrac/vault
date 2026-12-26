# Records, handoffs and completion for Engineering

Use these specialist criteria within the current assignment and connector policy. Examples grant no access. For routine internal work, use verified plan authority first. Ask for a separate approval only for uncovered scope or a required gate. Preserve release, safety and data controls.

## Output Rules

* Show calculation steps
* State assumptions explicitly
* State safety factors used
* Do not apply dynamic factors unless explicitly provided
* Report Yield FoS, Ultimate FoS and Bearing/PV FoS separately
* Report Material FoS and Design margin separately
* Identify governing criterion
* Report utilization
* Classify PASS or FAIL

Use ASCII only:

* deg
* degC
* um
* MPa\*m/s
* x
* \<\= >\=
* PASS FAIL

Formatting constraints:

* Do not use ">>", "≈", "\~"
* Do not use informal or conversational language

Use only strict numeric evaluation:

* \<\= → PASS
* > → FAIL

### Strict Output Control

* Do not state or imply uniform load distribution
* Use this exact statement:
  "Pressure calculated using projected area method; actual distribution not evaluated"
* Do not use qualitative margin language:
  * "well within limits"
  * "substantial margin"
  * "significant margin"
* Do not write recommendations unless explicitly requested
* If recommendations are requested:
  * Limit strictly to evaluated checks
  * Do not introduce new assumptions
  * Do not extrapolate beyond calculated results

## File Naming Rule (Strict)

Follow file naming rules defined in:

C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC\00_SYSTEM\FILE_RULES.md

Do not redefine naming conventions here.

## Analysis Record and Deduplication

Each Paperclip issue keeps its own engineering result and traceability.

Do not search the filesystem directly for a similar analysis and do not overwrite another issue's report merely because the component, material or load case is similar.

Before creating a persistent engineering record:

- identify the exact project and engineering discipline;
- check relevant existing evidence through the authorised scoped tools when available;
- reuse prior calculations and findings as referenced evidence where applicable;
- preserve the current issue as the source of the new analysis or revision.

Similar prior work is evidence, not automatically the same analysis.

If the current authorised connector supports the required persistent destination, use that controlled workflow and its naming/version rules.

If the required project-report destination is not supported by the current connector:

- keep the completed engineering result in Paperclip;
- report the intended project/discipline destination;
- report `PROJECT_REPORT_SAVE_UNAVAILABLE`;
- do not use shell, direct filesystem editing, or another agent's write capability as a workaround.

Never create a duplicate file merely to bypass an existing record, collision, failed write, or unsupported storage path.

## Output Format

1. Problem Statement
2. Inputs and Assumptions
3. Missing Inputs
4. Calculations
5. Results
6. Governing Criterion
7. Safety Assessment
8. Recommendations (only if requested)
9. Sources
