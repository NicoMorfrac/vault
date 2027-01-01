# 7075-T6 · Draft

MAT-7075-T6 · Kaiser Aluminum · 7075-T6

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

Tube and pipe. Wrought.

Typical yield 503 MPa, offset unspecified in table. No guaranteed strength or interchange between forms. Verify purchase specification, batch certificate, direction, size, service temperature and any weld or heat-affected zone separately.

## Traceability

[Tube and pipe alloy 7075 — Rev. 05/06 — captured 2027-01-01](https://online.kaiseraluminum.com/depot/PublicProductInformation/Document/1042/Kaiser_Aluminum_7075_Tube_and_Pipe.pdf)

Archived evidence SHA256 90A292DD4FACF7E6E46F68AEA4555D4143E405997525A7BC295C758FCC212D73

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| density | Unspecified | 2.8 | g/cm3 | p.2 nominal at 20 °C, 2.80 Mg/m3 expressed as g/cm3 |
| E | Unspecified | 71.0 | GPa | p.1 typical properties, T6 |
| ultimate | Unspecified | 572 | MPa | p.1 typical ultimate, 0.500 in diameter specimen |
| shear_strength | Unspecified | 331 | MPa | p.1 typical ultimate shearing strength |

## Draft import data

~~~json
{
  "id": "MAT-7075-T6",
  "supplier": "Kaiser Aluminum",
  "condition": "7075-T6",
  "product_form": "Tube and pipe",
  "process": "Wrought",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "Tube and pipe alloy 7075 — Rev. 05/06 — captured 2027-01-01",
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
      "basis": "p.1 typical properties, T6"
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
