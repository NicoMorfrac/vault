# PLA · Draft

MAT-PLA-r001

[Library index](Index.md)

Use only within the human decision scope. Draft or obsolete values cannot be used for engineering decisions.

## Evidence and applicability

- Condition — Prusament PLA printed coupons
- Gaps — Vertical xz is the original label. Do not equate this to pure interlayer tension. Filament density and yield excluded. Check printer, batch, conditioning, orientation, raster, layer height, parameters and post-processing against the actual part. No isotropic strength assumption.
- Process — Original Prusa i3 MK3, Slic3r Prusa Edition 1.40.0, 100% rectilinear, 200 mm/s, nozzle 215 °C, bed 60 °C
- Product form — FFF specimens
- Revision — Prusament PLA technical datasheet — v1.1, 2022-02-16 — captured 2027-01-01
- Scope — Research only for this exact example. No application, service envelope, design allowable or production release.
- Sha — 464253F18FC49FB249AECA4D635747BB0FE4AD0D3F1694261A158E409591899C
- Source — Reviews/P3-MAT-PLA\_v01\_material.md
- Supplier — Prusa Polymers

## Properties

| Key | Direction | Original | Normalized | Basis |
|---|---|---|---|---|
| E | Horizontal | 2.3 GPa | 2300.0 MPa | p.2 printed tensile modulus, ISO 527-1 ±0.1 GPa |
| E | Vertical xz | 2.4 GPa | 2400.0 MPa | p.2 printed tensile modulus, ISO 527-1 ±0.1 GPa |
| flexural | Horizontal | 83 MPa | 83 MPa | p.2 printed flexural strength, ISO 178 ±6 MPa |
| flexural | Vertical xz | 99 MPa | 99 MPa | p.2 printed flexural strength, ISO 178 ±1 MPa |

## Review history

Revision SHA256 C666C4334A9F41F9296C61CD07045E90CE66CC8AE9FBD8A4C3A3C59451B0CB0E

- 2027-01-01T16:35:30.213583+00:00 · Draft
