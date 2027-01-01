# 6082-T6 · Draft

MAT-6082-T6 · Hydro · 6082-T6

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

Extrusion, test section wall 5.00–20.00 mm. Extruded, solution heat treated and artificially aged.

Verify purchase specification, batch certificate, direction, size, service temperature and any weld or heat-affected zone separately. Exclude sheet and plate. Other wall bands need their own check.

## Traceability

[Alloy 6082 — 2019/02, March 2019 — captured 2027-01-01](https://www.hydro.com/globalassets/01-products--services/extruded-profiles/americas/ena-resources/alloy-data-sheets/hydro_2019_data_sheet_6082_revise_1.pdf)

Archived evidence SHA256 D7558E451216C2D10AC8F26F1E568B3AF6C7CC7FB60DEBBAB61E41DE6F9257EB

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| yield_02 | Unspecified | 260 | MPa | p.2 standard T6 row, 0.2% offset minimum |
| ultimate | Unspecified | 310 | MPa | p.2 standard T6 row, minimum |

## Draft import data

~~~json
{
  "id": "MAT-6082-T6",
  "supplier": "Hydro",
  "condition": "6082-T6",
  "product_form": "Extrusion, test section wall 5.00–20.00 mm",
  "process": "Extruded, solution heat treated and artificially aged",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "Alloy 6082 — 2019/02, March 2019 — captured 2027-01-01",
  "properties": [
    {
      "key": "yield_02",
      "value": 260,
      "unit": "MPa",
      "basis": "p.2 standard T6 row, 0.2% offset minimum"
    },
    {
      "key": "ultimate",
      "value": 310,
      "unit": "MPa",
      "basis": "p.2 standard T6 row, minimum"
    }
  ],
  "gaps": "Verify purchase specification, batch certificate, direction, size, service temperature and any weld or heat-affected zone separately. Exclude sheet and plate. Other wall bands need their own check."
}
~~~
