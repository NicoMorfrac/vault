# SLS PA12 · Draft

MAT-SLS-PA12 · EOS · PA 2200 Balance dry mechanical results

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

Laser sintered components. SLS, Balance profile, 120 µm.

Conditioned properties not given in selected rows. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption.

## Traceability

[PA 2200 Balance material data sheet — Edition not stated in selected table — captured 2027-01-01](https://www.eos.info/polymer-solutions/polymer-materials/data-sheets/mds-pa-2200)

Archived evidence SHA256 E762B53E6CD3EEA19D42CE4AA4C4F4A74714C06A5D50F4A800832F886810059B

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| density | Unspecified | 0.93 | g/cm3 | Density, EOS method |
| E | X | 1650 | MPa | Mechanical properties, dry ISO 527-1/-2 |
| E | Y | 1650 | MPa | Mechanical properties, dry ISO 527-1/-2 |
| E | Z | 1650 | MPa | Mechanical properties, dry ISO 527-1/-2 |
| tensile_strength | X | 48 | MPa | Mechanical properties, dry ISO 527-1/-2 |
| tensile_strength | Y | 48 | MPa | Mechanical properties, dry ISO 527-1/-2 |
| tensile_strength | Z | 42 | MPa | Mechanical properties, dry ISO 527-1/-2 |

## Draft import data

~~~json
{
  "id": "MAT-SLS-PA12",
  "supplier": "EOS",
  "condition": "PA 2200 Balance dry mechanical results",
  "product_form": "Laser sintered components",
  "process": "SLS, Balance profile, 120 µm",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "PA 2200 Balance material data sheet — Edition not stated in selected table — captured 2027-01-01",
  "properties": [
    {
      "key": "density",
      "value": 0.93,
      "unit": "g/cm3",
      "basis": "Density, EOS method"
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
      "value": 48,
      "unit": "MPa",
      "basis": "Mechanical properties, dry ISO 527-1/-2",
      "direction": "X"
    },
    {
      "key": "tensile_strength",
      "value": 48,
      "unit": "MPa",
      "basis": "Mechanical properties, dry ISO 527-1/-2",
      "direction": "Y"
    },
    {
      "key": "tensile_strength",
      "value": 42,
      "unit": "MPa",
      "basis": "Mechanical properties, dry ISO 527-1/-2",
      "direction": "Z"
    }
  ],
  "gaps": "Conditioned properties not given in selected rows. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption."
}
~~~
