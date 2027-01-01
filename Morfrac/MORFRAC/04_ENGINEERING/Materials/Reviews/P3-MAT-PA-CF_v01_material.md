# PA-CF · Draft

MAT-PA-CF · Polymaker · Fiberon PA6-CF20, dry, annealed at 100 °C for 16 hours

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

Printed coupons. FFF, 300 °C, bed 50 °C, 100% infill, two shells, three top and bottom layers, fan off.

Wet or as-printed conditions require separate records. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption.

## Traceability

[Fiberon PA6-CF20 technical data sheet — v1.0 — captured 2027-01-01](https://fiberon.polymaker.com/wp-content/uploads/TDS_FIBERON-PA6-CF20_V1.0_EN.pdf)

Archived evidence SHA256 357F591D0F96E64A6533B2E0C7ABE054D34122AA6509F336BC6C8A6DD0841DCD

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| E | X-Y | 8636.5 | MPa | p.1 dry typical ISO 527, GB/T 1040 ±211.4 MPa |
| E | Z | 3759.5 | MPa | p.1 dry typical ISO 527, GB/T 1040 ±118.5 MPa |
| tensile_strength | X-Y | 109.3 | MPa | p.1 dry typical ISO 527, GB/T 1040 ±2.4 MPa |
| tensile_strength | Z | 54.0 | MPa | p.1 dry typical ISO 527, GB/T 1040 ±5.2 MPa |

## Draft import data

~~~json
{
  "id": "MAT-PA-CF",
  "supplier": "Polymaker",
  "condition": "Fiberon PA6-CF20, dry, annealed at 100 °C for 16 hours",
  "product_form": "Printed coupons",
  "process": "FFF, 300 °C, bed 50 °C, 100% infill, two shells, three top and bottom layers, fan off",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "Fiberon PA6-CF20 technical data sheet — v1.0 — captured 2027-01-01",
  "properties": [
    {
      "key": "E",
      "value": 8636.5,
      "unit": "MPa",
      "basis": "p.1 dry typical ISO 527, GB/T 1040 ±211.4 MPa",
      "direction": "X-Y"
    },
    {
      "key": "E",
      "value": 3759.5,
      "unit": "MPa",
      "basis": "p.1 dry typical ISO 527, GB/T 1040 ±118.5 MPa",
      "direction": "Z"
    },
    {
      "key": "tensile_strength",
      "value": 109.3,
      "unit": "MPa",
      "basis": "p.1 dry typical ISO 527, GB/T 1040 ±2.4 MPa",
      "direction": "X-Y"
    },
    {
      "key": "tensile_strength",
      "value": 54.0,
      "unit": "MPa",
      "basis": "p.1 dry typical ISO 527, GB/T 1040 ±5.2 MPa",
      "direction": "Z"
    }
  ],
  "gaps": "Wet or as-printed conditions require separate records. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption."
}
~~~
