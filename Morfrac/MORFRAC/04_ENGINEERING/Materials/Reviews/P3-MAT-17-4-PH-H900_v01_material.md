# 17-4 PH H900 · Draft

MAT-17-4-PH-H900 · Cleveland-Cliffs · H900, aged at 482 °C for 1 hour, air cooled

Prepared independently for internal review. No engineering decision or solver authority.

## Scope

Sheet and strip. Condition A followed by H900 per p.3.

These are typical transverse test results. Verify purchase specification, batch certificate, direction, size, service temperature and any weld or heat-affected zone separately.

## Traceability

[17-4 PH Stainless Steel — May 2021 — captured 2027-01-01](https://www.clevelandcliffs.com/_assets/_feab9767e822a6e90812a25dadff20e9/clevelandcliffs/db/1190/10503/file/CLF_ProductData_17-4-PHSS_052021.pdf)

Archived evidence SHA256 D84B055F52745F4DAA2C94A1FD32E5F9F9F58FEEFE3352B00A3B9A5532C0968C

## Source values

| Property | Axis | Value | Unit | Source and test basis |
|---|---|---:|---|---|
| yield_02 | Transverse | 1275 | MPa | p.4 Table 2, typical H900 0.2% yield |
| ultimate | Transverse | 1379 | MPa | p.4 Table 2, typical H900 UTS |
| elongation | Transverse | 9 | % | p.4 Table 2, typical H900 50.8 mm gauge |
| hardness_HRC | Transverse | 45 | HRC | p.4 Table 2, typical H900 Rockwell C |

## Draft import data

~~~json
{
  "id": "MAT-17-4-PH-H900",
  "supplier": "Cleveland-Cliffs",
  "condition": "H900, aged at 482 °C for 1 hour, air cooled",
  "product_form": "Sheet and strip",
  "process": "Condition A followed by H900 per p.3",
  "scope": "Research only for this exact example. No application, service envelope, design allowable or production release.",
  "revision": "17-4 PH Stainless Steel — May 2021 — captured 2027-01-01",
  "properties": [
    {
      "key": "yield_02",
      "value": 1275,
      "unit": "MPa",
      "basis": "p.4 Table 2, typical H900 0.2% yield",
      "direction": "Transverse"
    },
    {
      "key": "ultimate",
      "value": 1379,
      "unit": "MPa",
      "basis": "p.4 Table 2, typical H900 UTS",
      "direction": "Transverse"
    },
    {
      "key": "elongation",
      "value": 9,
      "unit": "%",
      "basis": "p.4 Table 2, typical H900 50.8 mm gauge",
      "direction": "Transverse"
    },
    {
      "key": "hardness_HRC",
      "value": 45,
      "unit": "HRC",
      "basis": "p.4 Table 2, typical H900 Rockwell C",
      "direction": "Transverse"
    }
  ],
  "gaps": "These are typical transverse test results. Verify purchase specification, batch certificate, direction, size, service temperature and any weld or heat-affected zone separately."
}
~~~
