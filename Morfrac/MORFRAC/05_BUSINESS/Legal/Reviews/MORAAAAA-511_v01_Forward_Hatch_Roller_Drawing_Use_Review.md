---
type: legal_review
source_agent: Legal_Agent
created: 2026-12-19
audience: internal
status: pending_review
confidentiality: CEO-confidential
matter_id: MORAAAAA-511
project_revision: WP-01
report_revision: v01
state: COUNSEL_REVIEW_REQUIRED
as_of: 2026-12-19
source_document: 724_S4_1003_A_FORWARD_HATCH_ROLLER.pdf
source_sha256: d183cf96a28fb466a4bda704b9f1dea8ad643665d4f45acd8f1b82d4818b4898
related_findings:
  - drawing_use_restriction
  - supplier_disclosure_hold
  - licence_chain_unverified
related_concepts:
  - copyright
  - derivative_CAD
  - confidentiality
  - subcontracting
related_projects:
  - Forward Hatch Roller WP-01
related_reports: []
---

# Forward Hatch Roller drawing use and supplier disclosure review

**COUNSEL_REVIEW_REQUIRED — Legal drafting/review support only; not final legal advice.**

This internal, CEO-confidential review defines the evidence and decision gate for supplier quotation activity. It is not an external communication, licence, production release, consent, signature or legal commitment.

## Objective and scope

Review drawing S4_1003_A and identify the minimum legal prerequisite before sharing the original drawing or drawing-derived information with Weerg or another supplier. Separate internal review/redesign, external disclosure, and manufacture for the original boat, replacement units or additional boats.

## Verified facts

- Source: `724_S4_1003_A_FORWARD_HATCH_ROLLER.pdf`, one page, SHA-256 `d183cf96a28fb466a4bda704b9f1dea8ad643665d4f45acd8f1b82d4818b4898`.
- Title block: Farr Yacht Design, Ltd.; design 724; drawing S4_1003_A; dated 2011-01-12; copyright notice to Farr Yacht Design, Ltd.; “FARR 400 ONE DESIGN”; “PREMIER COMPOSITE TECHNOLOGIES.”
- Revision A is marked “FIRST ISSUE — NOT FOR CONSTRUCTION.”
- The title block states that the drawing must not be reproduced or used for a purpose other than in conjunction with the boat or design for which it was drawn without the designer’s written consent.
- The one-boat fee line is completed for “PCT LLC.” It states that no additional boats may be built from the plans without the designer’s written consent and payment of fees.
- The drawing notes quantities per boat, including one roller, two end pins, one mirrored bracket pair and two bearings.
- The originating project asks for derivative STEP models, manufacturing drawings, and supplier quotations for quantities of 1, 5 and 10 units while maintaining original external geometry and interfaces.
- No executed licence, assignment, consent, fee receipt, chain of title, boat/hull identifier, or authority from PCT LLC to MORFRAC was supplied.

## Legal prerequisite before any drawing-derived supplier disclosure

Do not send the original PDF, screenshots, copied dimensions, derived STEP geometry, manufacturing drawings, or reproducible quotation specifications unless MORFRAC first holds and verifies either:

1. an executed licence/contract with a proven chain to the current rights-holder that expressly or clearly covers the proposed acts; or
2. written consent from the current rights-holder or an authorised representative.

The evidence should identify:

- the current rights-holder and the signatory’s authority;
- MORFRAC’s exact legal entity and the relevant boat/design/hull;
- drawing S4_1003_A, design 724 and the intended use;
- permission to reproduce extracts and dimensions, create or use derivative CAD/STEP/manufacturing specifications, and disclose them to named suppliers or a defined supplier class;
- whether supplier access is allowed for quotation only, prototype manufacture, replacement manufacture and/or series manufacture;
- permitted quantities, number of boats, territories, duration and any fees;
- subcontracting/onward-disclosure limits, confidentiality, retention/deletion and return requirements;
- treatment and ownership/licensing of modifications and derived files.

Consent from a boat owner, PCT LLC or another intermediary is insufficient unless its authority and any right to sublicense or appoint subcontractors are evidenced.

## Activity distinction and current gate

| Activity | Current position |
| --- | --- |
| Internal rights review and need-to-know inspection | May continue for rights clearance. Preserve the source and restrict access. |
| Internal redesign using the drawing, its geometry or copied dimensions | Not cleared merely because it stays internal. It may involve reproduction/transformation and remains subject to the source restriction and the missing licence scope. |
| Clean-room concept work from independently measured physical interfaces | May reduce reliance on the drawing, but independence, contractual restrictions, trade-secret issues and the required matching geometry must be documented and reviewed. Do not treat this route as automatically lawful. |
| Generic supplier capability enquiry | Lowest-risk interim route if it contains no drawing, screenshots, exact source-derived dimensions, boat/designer identity, derived geometry or reproducible specification. Use independently generated broad process/size/material requirements only. |
| Original PDF or screenshot to a supplier | Hold pending verified licence/consent. This is external reproduction/disclosure. |
| Selected dimensions or quotation specification | Hold if copied or derived from the drawing or sufficient to reproduce protected expression. Individual facts may be treated differently under applicable law, but that does not remove contractual/confidentiality restrictions or prove a safe extraction here. |
| Derived STEP/CAD or manufacturing drawing | Hold pending express scope for derivative/transformative work and supplier disclosure. This is the highest-risk disclosure route. |
| One replacement for the same licensed boat | Potentially closer to use “in conjunction with” that boat, but the boat, licence, contractor-manufacture right and replacement scope are unverified. Written clarification/consent or counsel confirmation is required before supplier disclosure/manufacture. |
| Spare or multiple replacement units for the same boat | Ambiguous because the drawing specifies one roller per boat and the licence evidence is missing. Require express quantity scope. |
| Unit for another boat or production for additional boats | The drawing expressly requires designer written consent and payment of fees. Do not proceed without evidence satisfying both conditions. |
| Any manufacture from this revision | Separately blocked by the “NOT FOR CONSTRUCTION” status until the technical owner establishes a construction-approved basis. IP clearance does not cure that technical hold. |

## NDA and minimum-disclosure route

An NDA is relevant but not sufficient. It can restrict supplier use, onward disclosure, security, retention and deletion; it does not grant MORFRAC a copyright licence, cure a breach of the designer’s use restriction, or authorise derivative CAD or manufacture.

Recommended sequence:

1. Pending rights clearance, limit activity to a generic, non-design-specific capability/RFI enquiry.
2. Locate and review the executed design/licence documents, payment evidence and chain from Farr/PCT/boat owner to MORFRAC.
3. If exact scope is absent or ambiguous, obtain rights-holder written consent covering the proposed disclosure, derivatives, quantities, suppliers and boats.
4. Obtain qualified counsel review of the licence/consent and the same-boat replacement question.
5. For an authorised RFQ, disclose a sanitised supplier pack rather than the original drawing where feasible: only necessary interfaces/performance data; no unrelated boat geometry, title-block contacts or third-party bearing image; unique watermark; access control; no onward use; quote-only purpose; deletion/return; and no manufacture without a separate purchase/production authorisation.
6. Use a supplier NDA and RFQ terms with a no-licence clause, but keep the designer licence/consent as the primary authority.
7. Engineering/CTO must separately approve the construction basis; commercial/human authority must separately approve supplier release and any purchase or manufacture.

## Unresolved evidence and focused counsel questions

Required evidence:

- MORFRAC legal entity and capacity;
- identified boat/hull and whether work is repair, replacement, spare, prototype or additional-boat production;
- original Farr/PCT agreement, order, invoice, licence, fee receipt and amendments;
- transfer/sublicence/appointment evidence linking MORFRAC to the licensed party;
- current rights-holder/successor identity and authorised signatory evidence;
- intended suppliers, locations, quantities and retention arrangements;
- proposed governing law/forum and any authoritative-language clause;
- proposed supplier NDA/RFQ terms.

Counsel questions:

1. Does the executed licence allow MORFRAC to create derivative CAD and disclose it to subcontractors for quotation and manufacture?
2. Does same-boat repair or replacement fall within the licensed “in conjunction with” purpose, and what quantity is covered?
3. What rights/controls are required for an independently measured or clean-room redesign that retains the original external geometry and interfaces?
4. Which law governs the licence and which national copyright law(s) apply to the proposed acts?

## Applicable-source candidates and limits

Accessed 2026-12-19:

- Spain, Real Decreto Legislativo 1/1996, BOE-A-1996-8930, official BOE informative consolidated text, last update shown 2022-03-30: Articles 17–18 reserve reproduction and related exploitation rights; Article 21 addresses transformation. Official URL: https://www.boe.es/buscar/act.php?id=BOE-A-1996-8930
- United States, Title 17 U.S.C., official U.S. Copyright Office Chapter 1: sections 101 and 106 address derivative works and exclusive reproduction/derivative-work rights; section 113 addresses reproduction of pictorial/graphic works in useful articles. Official URL: https://www.copyright.gov/title17/92chap1.html
- Berne Convention, Paris Act, WIPO official text, Article 9: treaty baseline for reproduction rights. Official URL: https://www.wipo.int/edocs/pubdocs/en/wipo_pub_287-accessible1.pdf

These are source candidates, not a governing-law conclusion. The designer is identified in the United States, MORFRAC is in Spain, and the licensed party/boat/supplier locations and governing contract are unverified. National applicability, exceptions, contract interpretation and current amendments require qualified counsel verification.

## Risk and review route

- **Level 3 / counsel required:** cross-border IP/licence chain and derivative-use authority are unverified.
- **Material commercial/operational risk:** supplier disclosure could expose MORFRAC to a rights claim, wasted quotation/engineering cost, fee demands or unusable CAD.
- **Technical/manufacturing risk:** the only supplied revision is not for construction.
- Owners: CEO/human owner for consent and commercial decision; Legal/counsel for licence scope; Engineering/CTO for construction basis; authorised commercial owner for supplier release.

## Human decision checklist

Before any design-specific supplier RFQ:

- [ ] Identify MORFRAC entity, boat/hull, purpose and exact quantity/number of boats.
- [ ] Locate the executed licence/contract, fee evidence and all amendments.
- [ ] Verify chain of title and MORFRAC’s right to use/disclose/subcontract.
- [ ] Confirm scope for screenshots, dimensions, STEP/CAD, quotation and manufacture.
- [ ] Obtain designer/rights-holder written consent where scope is absent or ambiguous.
- [ ] Complete qualified counsel review of the exact evidence and intended acts.
- [ ] Approve the minimum supplier pack; avoid the original drawing where possible.
- [ ] Put NDA/RFQ confidentiality, quote-only, no-onward-use and deletion controls in place.
- [ ] Obtain separate technical construction approval and separate human release/purchase/manufacture authority.
- [ ] Record recipient, exact files, version/hash, purpose and disclosure date.

## Review-hours estimate

Planning estimate, not time booked:

- Internal legal-operations evidence review and final checklist: **4.0 hours** once the missing licence/chain documents are available.
- Qualified external counsel review: **2–4 hours** for a focused licence/consent opinion, excluding rights-holder negotiation or drafting a bespoke licence.
- Any consent negotiation, ownership investigation or multi-jurisdiction analysis should be estimated separately after evidence intake.

## Actions taken and not taken

Taken: inspected the assigned drawing and title block; preserved source identification/hash; checked current official source candidates; prepared this internal review.

Not taken: no contact with Farr, PCT, Weerg or any supplier; no disclosure; no NDA or consent drafted; no rights, technical release, quotation, purchase or manufacture authorised.

## Related Links

- [Assigned legal review MORAAAAA-511](/MORAAAAA/issues/MORAAAAA-511)
- [Originating project issue MORAAAAA-505](/MORAAAAA/issues/MORAAAAA-505)
