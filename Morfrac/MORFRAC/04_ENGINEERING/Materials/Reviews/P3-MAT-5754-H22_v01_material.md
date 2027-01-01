# 5754-H22 · Draft

MAT-5754-H22 · Hulamin · 5754-H22

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

Sheet over 0.5 through 3.0 mm. Rolled.

Verify purchase specification, batch certificate, direction, size, service temperature and any weld or heat-affected zone separately.

## Traceability

[5754 Data Sheet — Edition not stated in selected table — captured 2027-01-01](https://www.hulamin.com/sites/default/files/downloads/5754%20Data%20Sheet.pdf)

Archived evidence SHA256 0F1AE0FC8D3C17F47CECF45763689DCF72E005DD28274040049BB34D8062AC8C

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| density | Unspecified | 2.66 | g/cm3 | p.1 physical properties |
| E | Unspecified | 68 | GPa | p.1 physical properties |
| G | Unspecified | 26.5 | GPa | p.1 modulus of rigidity |
| yield_02 | Unspecified | 130 | MPa | p.1 H22, both thickness bands, minimum Rp0.2 |
| ultimate | Unspecified | 220 | MPa | p.1 lower endpoint of specified 220–270 MPa range, H22 |

## Draft import data

~~~json
{
  "id": "MAT-5754-H22",
  "supplier": "Hulamin",
  "condition": "5754-H22",
  "product_form": "Sheet over 0.5 through 3.0 mm",
  "process": "Rolled",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "5754 Data Sheet — Edition not stated in selected table — captured 2027-01-01",
  "properties": [
    {
      "key": "density",
      "value": 2.66,
      "unit": "g/cm3",
      "basis": "p.1 physical properties"
    },
    {
      "key": "E",
      "value": 68,
      "unit": "GPa",
      "basis": "p.1 physical properties"
    },
    {
      "key": "G",
      "value": 26.5,
      "unit": "GPa",
      "basis": "p.1 modulus of rigidity"
    },
    {
      "key": "yield_02",
      "value": 130,
      "unit": "MPa",
      "basis": "p.1 H22, both thickness bands, minimum Rp0.2"
    },
    {
      "key": "ultimate",
      "value": 220,
      "unit": "MPa",
      "basis": "p.1 lower endpoint of specified 220–270 MPa range, H22"
    }
  ],
  "gaps": "Verify purchase specification, batch certificate, direction, size, service temperature and any weld or heat-affected zone separately."
}
~~~
