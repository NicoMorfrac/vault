# 6061-T6 · Draft

MAT-6061-T6 · Hydro · 6061-T6

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

Extrusion, test section wall up to 6.30 mm. Extruded, solution heat treated and artificially aged.

Verify purchase specification, batch certificate, direction, size, service temperature and any weld or heat-affected zone separately. Exclude sheet and plate. Other wall bands need their own check.

## Traceability

[Alloy 6061 — 2019/01, February 2019 — captured 2027-01-01](https://www.hydro.com/Document/Index?id=560718&name=Alloy+6061.pdf)

Archived evidence SHA256 CC3CC79EF34D7CCD2A69FE5216F726BE23D23D0B07E12C2EA1091ADBBA7FD009

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| yield_02 | Unspecified | 240 | MPa | p.2 standard T6 row, 0.2% offset minimum |
| ultimate | Unspecified | 260 | MPa | p.2 standard T6 row, minimum |

## Draft import data

~~~json
{
  "id": "MAT-6061-T6",
  "supplier": "Hydro",
  "condition": "6061-T6",
  "product_form": "Extrusion, test section wall up to 6.30 mm",
  "process": "Extruded, solution heat treated and artificially aged",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "Alloy 6061 — 2019/01, February 2019 — captured 2027-01-01",
  "properties": [
    {
      "key": "yield_02",
      "value": 240,
      "unit": "MPa",
      "basis": "p.2 standard T6 row, 0.2% offset minimum"
    },
    {
      "key": "ultimate",
      "value": 260,
      "unit": "MPa",
      "basis": "p.2 standard T6 row, minimum"
    }
  ],
  "gaps": "Verify purchase specification, batch certificate, direction, size, service temperature and any weld or heat-affected zone separately. Exclude sheet and plate. Other wall bands need their own check."
}
~~~
