# ASA · Draft

MAT-ASA · Fillamentum · Fillamentum ASA Extrafill, typical material values only

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

Filament, mechanical specimen preparation unspecified. Material for filament extrusion. Print parameters for tests unspecified..

No confirmed printed-coupon basis or axes. Obtain directional test results for the selected printer and colour. The August 2024 printing guide is separate process guidance. No directional strength assigned.

## Traceability

[ASA Extrafill datasheet — File identifier 03012019 — captured 2027-01-01](https://fillamentum.com/wp-content/uploads/2020/10/Technical-Data-Sheet_ASA-Extrafill_03012019.pdf)

Archived evidence SHA256 83276005B57E9D033BF6FD8756B4BDF34404B0097AB21EC10F0C1DBEFE3CC10D

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| density | Unspecified | 1.07 | g/cm3 | p.1 physical properties, typical ASTM D792 |
| E | Unspecified | 1726 | MPa | p.1 typical tensile modulus, ASTM D638, 1 mm/min |
| tensile_strength | Unspecified | 40 | MPa | p.1 typical, ASTM D638, 50 mm/min |
| elongation | Unspecified | 35 | % | p.1 typical at break, ASTM D638, 50 mm/min |
| flexural | Unspecified | 62 | MPa | p.1 typical strength at yield, ASTM D790, 15 mm/min |

[Separate printing guide, August 2024](https://fillamentum.com/wp-content/uploads/2025/08/3D_PRINTING_GUIDE_ASA_EXTRAFILL_8_2024.pdf). Print recommendations differ by guide and machine. Neither establishes the mechanical specimen orientation.

## Draft import data

~~~json
{
  "id": "MAT-ASA",
  "supplier": "Fillamentum",
  "condition": "Fillamentum ASA Extrafill, typical material values only",
  "product_form": "Filament, mechanical specimen preparation unspecified",
  "process": "Material for filament extrusion. Print parameters for tests unspecified.",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "ASA Extrafill datasheet — File identifier 03012019 — captured 2027-01-01",
  "properties": [
    {
      "key": "density",
      "value": 1.07,
      "unit": "g/cm3",
      "basis": "p.1 physical properties, typical ASTM D792"
    },
    {
      "key": "E",
      "value": 1726,
      "unit": "MPa",
      "basis": "p.1 typical tensile modulus, ASTM D638, 1 mm/min"
    },
    {
      "key": "tensile_strength",
      "value": 40,
      "unit": "MPa",
      "basis": "p.1 typical, ASTM D638, 50 mm/min"
    },
    {
      "key": "elongation",
      "value": 35,
      "unit": "%",
      "basis": "p.1 typical at break, ASTM D638, 50 mm/min"
    },
    {
      "key": "flexural",
      "value": 62,
      "unit": "MPa",
      "basis": "p.1 typical strength at yield, ASTM D790, 15 mm/min"
    }
  ],
  "gaps": "No confirmed printed-coupon basis or axes. Obtain directional test results for the selected printer and colour. The August 2024 printing guide is separate process guidance. No directional strength assigned.",
  "direction": "Unspecified"
}
~~~
