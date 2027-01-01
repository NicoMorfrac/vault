# PLA · Draft

MAT-PLA · Prusa Polymers · Prusament PLA printed coupons

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

FFF specimens. Original Prusa i3 MK3, Slic3r Prusa Edition 1.40.0, 100% rectilinear, 200 mm/s, nozzle 215 °C, bed 60 °C.

Vertical xz is the original label. Do not equate this to pure interlayer tension. Filament density and yield excluded. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption.

## Traceability

[Prusament PLA technical datasheet — v1.1, 2022-02-16 — captured 2027-01-01](https://prusament.com/wp-content/uploads/2022/10/PLA_Prusament_TDS_2021_10_EN.pdf)

Archived evidence SHA256 68C8298B9329A7B0E5F8D35CF4CB0172708184F7D4F95491643163E4F140B1B7

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| E | Horizontal | 2.3 | GPa | p.2 printed tensile modulus, ISO 527-1 ±0.1 GPa |
| E | Vertical xz | 2.4 | GPa | p.2 printed tensile modulus, ISO 527-1 ±0.1 GPa |
| flexural | Horizontal | 83 | MPa | p.2 printed flexural strength, ISO 178 ±6 MPa |
| flexural | Vertical xz | 99 | MPa | p.2 printed flexural strength, ISO 178 ±1 MPa |

## Draft import data

~~~json
{
  "id": "MAT-PLA",
  "supplier": "Prusa Polymers",
  "condition": "Prusament PLA printed coupons",
  "product_form": "FFF specimens",
  "process": "Original Prusa i3 MK3, Slic3r Prusa Edition 1.40.0, 100% rectilinear, 200 mm/s, nozzle 215 °C, bed 60 °C",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "Prusament PLA technical datasheet — v1.1, 2022-02-16 — captured 2027-01-01",
  "properties": [
    {
      "key": "E",
      "value": 2.3,
      "unit": "GPa",
      "basis": "p.2 printed tensile modulus, ISO 527-1 ±0.1 GPa",
      "direction": "Horizontal"
    },
    {
      "key": "E",
      "value": 2.4,
      "unit": "GPa",
      "basis": "p.2 printed tensile modulus, ISO 527-1 ±0.1 GPa",
      "direction": "Vertical xz"
    },
    {
      "key": "flexural",
      "value": 83,
      "unit": "MPa",
      "basis": "p.2 printed flexural strength, ISO 178 ±6 MPa",
      "direction": "Horizontal"
    },
    {
      "key": "flexural",
      "value": 99,
      "unit": "MPa",
      "basis": "p.2 printed flexural strength, ISO 178 ±1 MPa",
      "direction": "Vertical xz"
    }
  ],
  "gaps": "Vertical xz is the original label. Do not equate this to pure interlayer tension. Filament density and yield excluded. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption."
}
~~~
