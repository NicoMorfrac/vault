# PETG · Draft

MAT-PETG-r001

[Library index](Index.md)

Use only within the human decision scope. Draft or obsolete values cannot be used for engineering decisions.

## Evidence and applicability

- Condition — Prusament PETG printed coupons
- Gaps — Vertical xz is the original label. Do not equate this to pure interlayer tension. Filament density and yield excluded. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption.
- Process — Original Prusa i3 MK3, Slic3r Prusa Edition 1.40.0, 100% rectilinear, 200 mm/s, nozzle 250 °C, bed 80 °C
- Product form — FFF specimens
- Revision — Prusament PETG technical datasheet — v1.1, 2022-02-16 — captured 2027-01-01
- Scope — Research only for this exact example. No application, service envelope, design allowable or production release.
- Sha — E44E9F1F243195C68AF10C16EC4EAD52543525ABCDA0C70DB2F8151C69A61338
- Source — Reviews/P3-MAT-PETG\_v01\_material.md
- Supplier — Prusa Polymers

## Properties

| Key | Direction | Original | Normalized | Basis |
|---|---|---|---|---|
| E | Horizontal | 1.5 GPa | 1500.0 MPa | p.2 printed tensile modulus, ISO 527-1 ±0.1 GPa |
| E | Vertical xz | 1.6 GPa | 1600.0 MPa | p.2 printed tensile modulus, ISO 527-1 ±0.1 GPa |
| flexural | Horizontal | 66 MPa | 66 MPa | p.2 printed flexural strength, ISO 178 ±2 MPa |
| flexural | Vertical xz | 70 MPa | 70 MPa | p.2 printed flexural strength, ISO 178 ±1 MPa |

## Review history

Revision SHA256 4CCDA531B1A96E439B814028A614AFD28FC5D97104037161A863FB1620F1F18F

- 2027-01-01T16:35:30.216661+00:00 · Draft
