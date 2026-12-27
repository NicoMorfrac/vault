---
type: report
source_agent: Project_Proposal_Agent
created: 2026-12-27
audience: client
status: CLIENT DRAFT — DRAFT NOT RELEASED
related_findings: []
related_concepts: []
related_projects: ["RC332 Catalogue"]
related_reports: []
---

<a id="document-start"></a>

# RC332 Catalogue — Sample Spare Parts Catalogue Update

## Purpose

This proposal describes a bounded, sample-only update to a spare-parts catalogue. Its purpose is to demonstrate an agreed record structure, review approach and handover method using client-supplied sample source information. It does not represent a completed validation or update of a live catalogue.

## Proposed sample scope

MORFRAC proposes to:

- Review the sample source documents supplied for the agreed sample set.
- Prepare sample part records using the schema below.
- Apply the stated pre-update checks to the prepared records.
- Provide the prepared sample records and supporting review material for client review.
- Incorporate agreed client review comments within the defined sample scope.
- Hand over the accepted sample catalogue package.

The sample set, source-document set and any applicable catalogue configuration are to be confirmed before record preparation begins.

## Part-record schema

Each prepared sample record will use the following practical fields.

| Field | Intended content |
| --- | --- |
| Part reference | Client-visible part identifier for the record. |
| Description | Clear item description based on the supplied source information. |
| Applicability | Equipment, configuration, assembly or usage context identified in the supplied information. |
| Revision / status | Source revision and the record’s current preparation status. |
| Source-document reference | Traceable reference to the supplied document or record from which the entry was prepared. |
| Key attributes | Relevant attributes stated in the supplied source information, where available. |
| Quantity / unit | Quantity convention and unit of measure used for the sample record. |
| Supersession / obsolescence | Identified predecessor, successor or obsolescence state where shown by the supplied information. |
| Notes | Clarifications, limitations, unresolved references or client-review notes relevant to the record. |

## Checks before catalogue update

Before a sample record is presented for catalogue update, the following checks will be applied to the extent supported by the supplied source information:

- Identity: the part reference and description are traceable to the identified source.
- Completeness: required fields are populated or explicitly marked as unavailable from the supplied source.
- Revision: the source revision and record status are recorded consistently.
- Duplicate and supersession: apparent duplicate references and stated predecessor/successor relationships are identified for review.
- Consistency: applicability, attributes, quantities and units are checked for consistency within the sample record and against its cited source.
- Approval state: the record is identified as prepared for review, accepted, or otherwise awaiting client direction; no unverified record is represented as approved.

## Controlled sample workflow

1. Confirm the sample boundary and receive the sample source documents.
2. Review the supplied source information for traceability and usable record content.
3. Prepare the sample part records using the agreed schema.
4. Perform the stated identity, completeness, revision, duplicate/supersession, consistency and approval-state checks.
5. Present the prepared sample package for client review.
6. Record agreed review comments and update the sample records within the confirmed scope.
7. Obtain client acceptance against the criteria below.
8. Hand over the accepted sample package.

## Handover and acceptance

The handover package will contain:

- The accepted sample part records.
- The part-record schema and field conventions used.
- Source-document references recorded for each sample record.
- A record-status summary showing the review state of each sample entry.
- A summary of any limitations or items requiring follow-up.

The sample package is ready for client acceptance when the client confirms that:

- The delivered records correspond to the agreed sample set.
- Required schema fields are completed or clearly identified as unavailable from the supplied source information.
- Record references, revision/status fields and stated applicability are traceable to the cited sample source information.
- Identified duplicate, supersession or obsolescence items are recorded for client direction where applicable.
- Agreed review comments within the confirmed sample scope have been addressed or recorded as open follow-up items.

## Responsibilities and dependencies

MORFRAC will prepare and quality-check the sample records within the confirmed sample boundary.

The client will provide the sample source documents, identify the intended sample boundary, clarify ambiguous source information, review the prepared records and provide acceptance or follow-up direction.

Progress depends on timely availability of usable sample source information and client review decisions. Any missing, conflicting or unapproved source information will be recorded for resolution rather than assumed.

## Exclusions

This sample proposal excludes:

- Validation, correction or deployment of a live catalogue.
- Creation of records beyond the agreed sample boundary.
- Verification of information not present in the supplied sample source documents.
- Engineering, certification, fit, interchangeability, stock availability or procurement determinations.
- Resolution of source-document conflicts without client direction.
- Unagreed data migration, system integration or catalogue-platform configuration.

## Change control

A request that changes the agreed sample boundary, record schema, source-document set, acceptance criteria or handover contents will be identified for review before it is incorporated. Any such change will be addressed only after its effect on the sample work is agreed.

## Open items before work begins

- Confirm the sample part set and intended catalogue context.
- Provide the applicable sample source documents and their revisions.
- Confirm any client-specific field conventions, controlled vocabulary or applicability rules.
- Confirm the client reviewer and acceptance contact.

## Related Links

- [Document start](#document-start)
