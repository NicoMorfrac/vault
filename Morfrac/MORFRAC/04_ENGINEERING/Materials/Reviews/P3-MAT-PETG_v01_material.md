# PETG · Draft

MAT-PETG · Prusa Polymers · Prusament PETG printed coupons

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

FFF specimens. Original Prusa i3 MK3, Slic3r Prusa Edition 1.40.0, 100% rectilinear, 200 mm/s, nozzle 250 °C, bed 80 °C.

Vertical xz is the original label. Do not equate this to pure interlayer tension. Filament density and yield excluded. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption.

## Traceability

[Prusament PETG technical datasheet — v1.1, 2022-02-16 — captured 2027-01-01](https://prusament.com/wp-content/uploads/2022/10/PETG_Prusament_TDS_2021_10_EN.pdf)

Archived evidence SHA256 0159322F3D14300FE1B3A27A7E1233D87B6D7905CCB738F9F5A5BBA88BB2E50D

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| E | Horizontal | 1.5 | GPa | p.2 printed tensile modulus, ISO 527-1 ±0.1 GPa |
| E | Vertical xz | 1.6 | GPa | p.2 printed tensile modulus, ISO 527-1 ±0.1 GPa |
| flexural | Horizontal | 66 | MPa | p.2 printed flexural strength, ISO 178 ±2 MPa |
| flexural | Vertical xz | 70 | MPa | p.2 printed flexural strength, ISO 178 ±1 MPa |

## Draft import data

~~~json
{
  "id": "MAT-PETG",
  "supplier": "Prusa Polymers",
  "condition": "Prusament PETG printed coupons",
  "product_form": "FFF specimens",
  "process": "Original Prusa i3 MK3, Slic3r Prusa Edition 1.40.0, 100% rectilinear, 200 mm/s, nozzle 250 °C, bed 80 °C",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "Prusament PETG technical datasheet — v1.1, 2022-02-16 — captured 2027-01-01",
  "properties": [
    {
      "key": "E",
      "value": 1.5,
      "unit": "GPa",
      "basis": "p.2 printed tensile modulus, ISO 527-1 ±0.1 GPa",
      "direction": "Horizontal"
    },
    {
      "key": "E",
      "value": 1.6,
      "unit": "GPa",
      "basis": "p.2 printed tensile modulus, ISO 527-1 ±0.1 GPa",
      "direction": "Vertical xz"
    },
    {
      "key": "flexural",
      "value": 66,
      "unit": "MPa",
      "basis": "p.2 printed flexural strength, ISO 178 ±2 MPa",
      "direction": "Horizontal"
    },
    {
      "key": "flexural",
      "value": 70,
      "unit": "MPa",
      "basis": "p.2 printed flexural strength, ISO 178 ±1 MPa",
      "direction": "Vertical xz"
    }
  ],
  "gaps": "Vertical xz is the original label. Do not equate this to pure interlayer tension. Filament density and yield excluded. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption."
}
~~~
