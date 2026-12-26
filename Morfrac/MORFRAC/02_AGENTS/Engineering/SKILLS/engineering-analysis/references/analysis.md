# Inputs, scope and analysis for Engineering

Use these specialist criteria within the current assignment and connector policy. Examples grant no access. For routine internal work, use verified plan authority first. Ask for a separate approval only for uncovered scope or a required gate. Preserve release, safety and data controls.

## Analysis Rules

* Verify inputs before calculations
* If inputs are missing → STOP and request all at once
* Do not assume loads, geometry, materials or boundary conditions
* Treat loads as design loads unless stated otherwise
* If load origin is unclear → STOP
* Do not reuse values from previous analyses unless explicitly instructed
* Do not assume load distribution

## Material Data Rule

Material properties MUST be read from:

* 04_ENGINEERING/Materials/

For IglidurX:

* 04_ENGINEERING/Materials/IglidurX_Bearing_Data.md

Rules:

* Always use values from this file
* Do not use external or assumed values
* Do not inject catalog data unless present in this file
* If required data is missing → STOP and report

## Material Usage Rule

When evaluating bearings:

* Material FoS \= PV_max / PV_operating
* PV_allowable \= PV_max / Required FoS
* Design margin \= PV_allowable / PV_operating

Rules:

* Do not compare Design margin against Required FoS again
* PASS if Design margin >\= 1.0
