# PEI 9085 · Draft

MAT-PEI-9085 · Stratasys · ULTEM 9085 Natural

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

FDM coupons. F900, T16 tip, 0.254 mm layers.

No ZX yield given. Keep tip and colour specific. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption.

## Traceability

[ULTEM 9085 Resin — MDS FDM ULTEM9085 0921a — captured 2027-01-01](https://www.stratasys.com/assets/material-wizard/direct/material-datasheets/fused-deposition-modeling/spec-sheet---ultem-9085-en.pdf)

Archived evidence SHA256 DAFA7DF81F02530582B738CE0E1BC1F2B9113BE80E6235D5614AF7EB3D4F4948

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| E | XZ | 2.52 | GPa | p.6 Table 4, ASTM D638, reported value and SD ±0.062 GPa |
| E | ZX | 2.41 | GPa | p.6 Table 4, ASTM D638, reported value and SD ±0.15 GPa |
| tensile_strength | XZ | 68.1 | MPa | p.6 Table 4, ASTM D638 strength at break and SD ±1.6 MPa |
| tensile_strength | ZX | 39.4 | MPa | p.6 Table 4, ASTM D638 strength at break and SD ±8.7 MPa |

## Draft import data

~~~json
{
  "id": "MAT-PEI-9085",
  "supplier": "Stratasys",
  "condition": "ULTEM 9085 Natural",
  "product_form": "FDM coupons",
  "process": "F900, T16 tip, 0.254 mm layers",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "ULTEM 9085 Resin — MDS FDM ULTEM9085 0921a — captured 2027-01-01",
  "properties": [
    {
      "key": "E",
      "value": 2.52,
      "unit": "GPa",
      "basis": "p.6 Table 4, ASTM D638, reported value and SD ±0.062 GPa",
      "direction": "XZ"
    },
    {
      "key": "E",
      "value": 2.41,
      "unit": "GPa",
      "basis": "p.6 Table 4, ASTM D638, reported value and SD ±0.15 GPa",
      "direction": "ZX"
    },
    {
      "key": "tensile_strength",
      "value": 68.1,
      "unit": "MPa",
      "basis": "p.6 Table 4, ASTM D638 strength at break and SD ±1.6 MPa",
      "direction": "XZ"
    },
    {
      "key": "tensile_strength",
      "value": 39.4,
      "unit": "MPa",
      "basis": "p.6 Table 4, ASTM D638 strength at break and SD ±8.7 MPa",
      "direction": "ZX"
    }
  ],
  "gaps": "No ZX yield given. Keep tip and colour specific. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption."
}
~~~
