# SLS PA11 · Draft

MAT-SLS-PA11 · EOS · PA 1101 dry mechanical results

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

Laser sintered components. SLS.

Conditioned properties not given in selected rows. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption.

## Traceability

[PA 1101 material data sheet — Edition not stated in selected table — captured 2027-01-01](https://www.eos.info/polymer-solutions/polymer-materials/data-sheets/mds-pa-1101)

Archived evidence SHA256 07E8D303373E7B73E5E67CFB5B9DDAAA15D641871A26C40E95CBDEA5A07B1C0B

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| density | Unspecified | 1.03 | g/cm3 | Density, ISO 1183-1 |
| E | X | 1650 | MPa | Mechanical properties, dry ISO 527-1/-2 |
| E | Y | 1650 | MPa | Mechanical properties, dry ISO 527-1/-2 |
| E | Z | 1650 | MPa | Mechanical properties, dry ISO 527-1/-2 |
| tensile_strength | X | 50 | MPa | Mechanical properties, dry ISO 527-1/-2 |
| tensile_strength | Y | 50 | MPa | Mechanical properties, dry ISO 527-1/-2 |
| tensile_strength | Z | 48 | MPa | Mechanical properties, dry ISO 527-1/-2 |

## Draft import data

~~~json
{
  "id": "MAT-SLS-PA11",
  "supplier": "EOS",
  "condition": "PA 1101 dry mechanical results",
  "product_form": "Laser sintered components",
  "process": "SLS",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "PA 1101 material data sheet — Edition not stated in selected table — captured 2027-01-01",
  "properties": [
    {
      "key": "density",
      "value": 1.03,
      "unit": "g/cm3",
      "basis": "Density, ISO 1183-1"
    },
    {
      "key": "E",
      "value": 1650,
      "unit": "MPa",
      "basis": "Mechanical properties, dry ISO 527-1/-2",
      "direction": "X"
    },
    {
      "key": "E",
      "value": 1650,
      "unit": "MPa",
      "basis": "Mechanical properties, dry ISO 527-1/-2",
      "direction": "Y"
    },
    {
      "key": "E",
      "value": 1650,
      "unit": "MPa",
      "basis": "Mechanical properties, dry ISO 527-1/-2",
      "direction": "Z"
    },
    {
      "key": "tensile_strength",
      "value": 50,
      "unit": "MPa",
      "basis": "Mechanical properties, dry ISO 527-1/-2",
      "direction": "X"
    },
    {
      "key": "tensile_strength",
      "value": 50,
      "unit": "MPa",
      "basis": "Mechanical properties, dry ISO 527-1/-2",
      "direction": "Y"
    },
    {
      "key": "tensile_strength",
      "value": 48,
      "unit": "MPa",
      "basis": "Mechanical properties, dry ISO 527-1/-2",
      "direction": "Z"
    }
  ],
  "gaps": "Conditioned properties not given in selected rows. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption."
}
~~~
