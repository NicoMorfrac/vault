# Add or correct a material

Send Materials Expert the product, condition, manufacturing process, use, service conditions and original datasheet or test report. Specify which part and revision the request concerns. Ask for gaps first. Authorize the precise files or scope required by the task, including this Library folder. For comparisons use the same test basis, direction, temperature and environment.

The specialist can submit a private review in 04_ENGINEERING/Materials/Reviews under the existing record workflow. Use a new filename such as MOR-123_v01_material.md. Preserve the required internal report metadata and references. In the report identify the exact original evidence and revision, table or page, method, statistic and limitations. Archive the primary document separately. The importer binds the review file and its hash. It cannot certify the primary evidence.

Include one fenced JSON block. Replace every placeholder in the example below. Use a JSON number from the source in place of null. Do not invent missing properties. If there are no supported values, return the gap to the requester and defer import.

~~~json
{
  "id": "MAT-EXAMPLE",
  "family": "Exact family",
  "name": "Distinct grade and condition",
  "condition": "Product form and treatment",
  "scope": "Component, service and intended use",
  "process": "Manufacturing route",
  "revision": "Source document and revision",
  "gaps": "Missing tests or limits",
  "properties": [
    {"key":"E","value":null,"unit":"GPa","direction":"Specify axis","basis":"Source, table, method, temperature and statistic"}
  ]
}
~~~

ID, condition, scope, gaps and properties are required. Include family and name for a new ID. Match existing names exactly for corrections. Other optional text fields include supplier, product_form, batch, direction, temperature, environment and test_method. Use distinct IDs for different production conditions. Record print settings and axes for additive material. Enter only one value per property and direction. Keep curves and layup data in the source evidence pending a dedicated model review.

A human administrator imports a new Draft revision. A separate evidence check can mark it Verified. Engineering can approve a specific use after review. A new draft never inherits approval. Obsolete a superseded approval explicitly. These records do not authorize production or release. Check the original evidence before relying on any value.


## Accepted input units

- E in MPa, GPa, Pa, N/mm2
- G in MPa, GPa, Pa, N/mm2
- yield_02 in MPa, GPa, Pa, N/mm2
- ultimate in MPa, GPa, Pa, N/mm2
- flexural in MPa, GPa, Pa, N/mm2
- compression in MPa, GPa, Pa, N/mm2
- dynamic_pressure in MPa, GPa, Pa, N/mm2
- static_pressure in MPa, GPa, Pa, N/mm2
- shear_strength in MPa, GPa, Pa, N/mm2
- tensile_strength in MPa, GPa, Pa, N/mm2
- density in kg/m3, g/cm3
- nu in 1
- CTE in 1/K
- conductivity in W/mK
- KIC in MPa sqrt(m)
- hardness_HRC in HRC
- HV10 in HV10
- pv_max in MPa m/s
- pv_allowable in MPa m/s
- pv_factor in 1
- sliding_speed in m/s
- water_absorption in %
- elongation in %
