# MJF PA12 · Draft

MAT-MJF-PA12 · HP · HP 3D High Reusability PA 12 S, Balanced

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

Printed Type I tensile specimens. Multi Jet Fusion 5600/5200 series, 15% refresh, natural cooling, glass bead blasting at 5–6 bar.

Do not transfer to standard PA 12, PA 12 W or PA 12 GB. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption.

## Traceability

[HP 3D HR PA 12 S enabled by Arkema — 4AA8-4684ENW — captured 2027-01-01](https://h20195.www2.hp.com/v2/getpdf.aspx/4AA8-4684ENW.pdf)

Archived evidence SHA256 1ABEAF504CE66F5D41C05B7451DECB0B39F2B2F49BA9C5A5B7C1F1591B0093F7

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| density | Unspecified | 0.98 | g/cm3 | p.2 mechanical properties, average, ASTM D792, printed parts |
| E | XY | 1700 | MPa | p.2 ASTM D638 Type I average |
| E | Z | 1700 | MPa | p.2 ASTM D638 Type I average |
| tensile_strength | XY | 45 | MPa | p.2 ASTM D638 Type I average |
| tensile_strength | Z | 43 | MPa | p.2 ASTM D638 Type I average |

## Draft import data

~~~json
{
  "id": "MAT-MJF-PA12",
  "supplier": "HP",
  "condition": "HP 3D High Reusability PA 12 S, Balanced",
  "product_form": "Printed Type I tensile specimens",
  "process": "Multi Jet Fusion 5600/5200 series, 15% refresh, natural cooling, glass bead blasting at 5–6 bar",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "HP 3D HR PA 12 S enabled by Arkema — 4AA8-4684ENW — captured 2027-01-01",
  "properties": [
    {
      "key": "density",
      "value": 0.98,
      "unit": "g/cm3",
      "basis": "p.2 mechanical properties, average, ASTM D792, printed parts"
    },
    {
      "key": "E",
      "value": 1700,
      "unit": "MPa",
      "basis": "p.2 ASTM D638 Type I average",
      "direction": "XY"
    },
    {
      "key": "E",
      "value": 1700,
      "unit": "MPa",
      "basis": "p.2 ASTM D638 Type I average",
      "direction": "Z"
    },
    {
      "key": "tensile_strength",
      "value": 45,
      "unit": "MPa",
      "basis": "p.2 ASTM D638 Type I average",
      "direction": "XY"
    },
    {
      "key": "tensile_strength",
      "value": 43,
      "unit": "MPa",
      "basis": "p.2 ASTM D638 Type I average",
      "direction": "Z"
    }
  ],
  "gaps": "Do not transfer to standard PA 12, PA 12 W or PA 12 GB. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption."
}
~~~
