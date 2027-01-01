# 7075-T651 · Draft

MAT-7075-T651 · Kaiser Aluminum · 7075-T651

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

Sheet, coil and plate. Wrought.

Typical yield 503 MPa, offset unspecified in table. No guaranteed strength or interchange between forms. Verify purchase specification, batch certificate, direction, size, service temperature and any weld or heat-affected zone separately.

## Traceability

[Sheet, coil and plate alloy 7075 — Rev. 05/06 — captured 2027-01-01](https://online.kaiseraluminum.com/depot/PublicProductInformation/Document/1017/Kaiser_Aluminum_7075_Sheet_Coil_and_Plate.pdf)

Archived evidence SHA256 D25360F06B1A0A9B125A36998606C08612AAE7C54F1C8D1069DD87CEBED2423D

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| density | Unspecified | 2.8 | g/cm3 | p.2 nominal at 20 °C, 2.80 Mg/m3 expressed as g/cm3 |
| E | Unspecified | 71.0 | GPa | p.1 typical properties, T651 |
| ultimate | Unspecified | 572 | MPa | p.1 typical ultimate, 0.500 in diameter specimen |
| shear_strength | Unspecified | 331 | MPa | p.1 typical ultimate shearing strength |

## Draft import data

~~~json
{
  "id": "MAT-7075-T651",
  "supplier": "Kaiser Aluminum",
  "condition": "7075-T651",
  "product_form": "Sheet, coil and plate",
  "process": "Wrought",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "Sheet, coil and plate alloy 7075 — Rev. 05/06 — captured 2027-01-01",
  "properties": [
    {
      "key": "density",
      "value": 2.8,
      "unit": "g/cm3",
      "basis": "p.2 nominal at 20 °C, 2.80 Mg/m3 expressed as g/cm3"
    },
    {
      "key": "E",
      "value": 71.0,
      "unit": "GPa",
      "basis": "p.1 typical properties, T651"
    },
    {
      "key": "ultimate",
      "value": 572,
      "unit": "MPa",
      "basis": "p.1 typical ultimate, 0.500 in diameter specimen"
    },
    {
      "key": "shear_strength",
      "value": 331,
      "unit": "MPa",
      "basis": "p.1 typical ultimate shearing strength"
    }
  ],
  "gaps": "Typical yield 503 MPa, offset unspecified in table. No guaranteed strength or interchange between forms. Verify purchase specification, batch certificate, direction, size, service temperature and any weld or heat-affected zone separately."
}
~~~
