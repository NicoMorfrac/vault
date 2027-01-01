# ABS · Draft

MAT-ABS · Polymaker · PolyLite ABS

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

Printed coupons. FFF 260 °C, bed 90 °C, environment 90 °C, two shells, three top and bottom layers, 100% infill, fan off.

Conflict in two X-Y tensile rows, 33.4 and 29.7 MPa. Both withheld pending clarification. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption.

## Traceability

[PolyLite ABS technical data sheet — Edition not stated in selected table — captured 2027-01-01](https://wiki.polymaker.com/polymaker-products/more-about-our-products/documents/technical-data-sheets/abs-asa/polylite-tm-abs)

Archived evidence SHA256 39124BCCA14158D378CD79D52AD9DB60AE50C4AE872E6D7521D12C44D54BAEDF

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| E | X-Y | 2246.6 | MPa | Mechanical properties, typical ISO 527 and GB/T 1040 ±58.2 MPa |
| E | Z | 2080.9 | MPa | Mechanical properties, typical ISO 527 and GB/T 1040 ±92.7 MPa |
| tensile_strength | Z | 29.7 | MPa | Mechanical properties, typical ISO 527 and GB/T 1040 ±0.3 MPa |

## Draft import data

~~~json
{
  "id": "MAT-ABS",
  "supplier": "Polymaker",
  "condition": "PolyLite ABS",
  "product_form": "Printed coupons",
  "process": "FFF 260 °C, bed 90 °C, environment 90 °C, two shells, three top and bottom layers, 100% infill, fan off",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "PolyLite ABS technical data sheet — Edition not stated in selected table — captured 2027-01-01",
  "properties": [
    {
      "key": "E",
      "value": 2246.6,
      "unit": "MPa",
      "basis": "Mechanical properties, typical ISO 527 and GB/T 1040 ±58.2 MPa",
      "direction": "X-Y"
    },
    {
      "key": "E",
      "value": 2080.9,
      "unit": "MPa",
      "basis": "Mechanical properties, typical ISO 527 and GB/T 1040 ±92.7 MPa",
      "direction": "Z"
    },
    {
      "key": "tensile_strength",
      "value": 29.7,
      "unit": "MPa",
      "basis": "Mechanical properties, typical ISO 527 and GB/T 1040 ±0.3 MPa",
      "direction": "Z"
    }
  ],
  "gaps": "Conflict in two X-Y tensile rows, 33.4 and 29.7 MPa. Both withheld pending clarification. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption."
}
~~~
