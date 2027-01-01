# 316L · Draft

MAT-316L · Alleima · 3R60 — S31603, solution annealed

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

Seamless tube or pipe, wall up to 10 mm. Seamless.

Confirm exact UNS, dimensions and delivery condition. Exclude cold-worked stock. Verify purchase specification, batch certificate, direction, size, service temperature and any weld or heat-affected zone separately.

## Traceability

[3R60 seamless tube and pipe — 2025-09-30 — captured 2027-01-01](https://www.alleima.com/en/technical-center/material-datasheets/tube-and-pipe-seamless/alleima-3r60/)

Archived evidence SHA256 8049651FF0C72A5C65BA80C51CEF78C49B211E1F1B4D3032A8D7DEE1936C9F78

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| density | Unspecified | 8.0 | g/cm3 | Physical properties, listed density |
| E | Unspecified | 200 | GPa | Modulus of elasticity at 20 °C, source scale 10³ MPa |
| yield_02 | Unspecified | 220 | MPa | Mechanical properties, metric 20 °C, Rp0.2 minimum |
| ultimate | Unspecified | 515 | MPa | Mechanical properties, 20 °C, lower endpoint of Rm 515–690 MPa |

## Draft import data

~~~json
{
  "id": "MAT-316L",
  "supplier": "Alleima",
  "condition": "3R60 — S31603, solution annealed",
  "product_form": "Seamless tube or pipe, wall up to 10 mm",
  "process": "Seamless",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "3R60 seamless tube and pipe — 2025-09-30 — captured 2027-01-01",
  "properties": [
    {
      "key": "density",
      "value": 8.0,
      "unit": "g/cm3",
      "basis": "Physical properties, listed density"
    },
    {
      "key": "E",
      "value": 200,
      "unit": "GPa",
      "basis": "Modulus of elasticity at 20 °C, source scale 10³ MPa"
    },
    {
      "key": "yield_02",
      "value": 220,
      "unit": "MPa",
      "basis": "Mechanical properties, metric 20 °C, Rp0.2 minimum"
    },
    {
      "key": "ultimate",
      "value": 515,
      "unit": "MPa",
      "basis": "Mechanical properties, 20 °C, lower endpoint of Rm 515–690 MPa"
    }
  ],
  "gaps": "Confirm exact UNS, dimensions and delivery condition. Exclude cold-worked stock. Verify purchase specification, batch certificate, direction, size, service temperature and any weld or heat-affected zone separately.",
  "temperature": "20 °C mechanical data"
}
~~~
