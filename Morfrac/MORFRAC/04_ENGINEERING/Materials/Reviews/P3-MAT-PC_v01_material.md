# PC · Draft

MAT-PC · Polymaker · PolyLite PC

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

Printed coupons. FFF 260 °C, bed 100 °C, environment 90 °C, two shells, three top and bottom layers, 100% infill, fan off.

Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption.

## Traceability

[PolyLite PC technical data sheet — Edition not stated in selected table — captured 2027-01-01](https://wiki.polymaker.com/polymaker-products/more-about-our-products/documents/technical-data-sheets/polycarbonate/polylite-tm-pc)

Archived evidence SHA256 67F1910265CDD7AC641ACA7EDD35EC5BE7A58F720950DA1D0692035CA86388AE

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| E | X-Y | 2497 | MPa | Mechanical properties, typical ISO 527 and GB/T 1040 ±154 MPa |
| E | Z | 2371 | MPa | Mechanical properties, typical ISO 527 and GB/T 1040 ±55 MPa |
| tensile_strength | X-Y | 69.1 | MPa | Mechanical properties, typical ISO 527 and GB/T 1040 ±3.0 MPa |
| tensile_strength | Z | 52.8 | MPa | Mechanical properties, typical ISO 527 and GB/T 1040 ±1.7 MPa |

## Draft import data

~~~json
{
  "id": "MAT-PC",
  "supplier": "Polymaker",
  "condition": "PolyLite PC",
  "product_form": "Printed coupons",
  "process": "FFF 260 °C, bed 100 °C, environment 90 °C, two shells, three top and bottom layers, 100% infill, fan off",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "PolyLite PC technical data sheet — Edition not stated in selected table — captured 2027-01-01",
  "properties": [
    {
      "key": "E",
      "value": 2497,
      "unit": "MPa",
      "basis": "Mechanical properties, typical ISO 527 and GB/T 1040 ±154 MPa",
      "direction": "X-Y"
    },
    {
      "key": "E",
      "value": 2371,
      "unit": "MPa",
      "basis": "Mechanical properties, typical ISO 527 and GB/T 1040 ±55 MPa",
      "direction": "Z"
    },
    {
      "key": "tensile_strength",
      "value": 69.1,
      "unit": "MPa",
      "basis": "Mechanical properties, typical ISO 527 and GB/T 1040 ±3.0 MPa",
      "direction": "X-Y"
    },
    {
      "key": "tensile_strength",
      "value": 52.8,
      "unit": "MPa",
      "basis": "Mechanical properties, typical ISO 527 and GB/T 1040 ±1.7 MPa",
      "direction": "Z"
    }
  ],
  "gaps": "Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption."
}
~~~
