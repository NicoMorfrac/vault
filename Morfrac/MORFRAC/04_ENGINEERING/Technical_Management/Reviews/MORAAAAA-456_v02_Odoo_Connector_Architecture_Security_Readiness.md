---
type: technical_coordination_review
source_agent: CTO
created: 2026-12-17
audience: internal
status: draft_review
related_findings:
  - Odoo connector architecture and security readiness
  - Governed downstream evidence access
related_concepts:
  - deny-by-default read-only integration
  - credential isolation
  - offline security testing
related_projects:
  - Odoo integration v01
related_reports:
  - MORAAAAA-458_v01_Odoo_Report_Reconciliation_Plan
---

# MORAAAAA-456 — Odoo Connector Architecture, Security and Readiness v02

Audience: internal technical coordination. Status: draft review and blocked evidence consolidation. This record is not an external release, technical release, deployment approval, live-read approval or production activation.

## 1. Problem Framing

The approved work is a secure read-only Python MCP connector from Odoo Online to Paperclip using existing infrastructure, subscription and account only. The model-facing surface must expose structured business-domain reads for finance/accounting, sales, CRM, purchasing, inventory, products and projects. It must not expose generic RPC, arbitrary endpoints, SQL or any create, write, unlink or action mutation.

No live Odoo connection, credentials, API-key request/configuration, real data, write, deployment, production activation, spending, purchasing, new licence, Odoo.sh use or external release is authorised or evidenced.

## 2. Key Unknowns

### Verified evidence

- Accounting result comment `65a2f3c1-c35b-4efa-bcbc-bcdf5962f82d` is readable and reports a verified private save at `05_BUSINESS/Accounting/Reviews/MORAAAAA-458_v01_Odoo_Report_Reconciliation_Plan.md`.
- Accounting save receipt: `893b66ba-29d7-4172-8882-64cfffb01a15`; 10,675 bytes; SHA-256 `6851b43a38f5e2a476bbd2939e5716293f13437949167541455f9b5dbd24dae7`.
- Accounting reports `ODOO_CONNECTION_NOT_CONFIGURED` and no Odoo operation.
- Engineering and Product Documentation result pointers exist in the parent task, but the exact result reads returned `HUMAN_SOURCE_ISSUE_DECLARATION_REQUIRED`.
- Handoff status: MORAAAAA-457 Engineering is blocked; MORAAAAA-458 Accounting is done; MORAAAAA-459 Product Documentation is in review.

### Unverified live and implementation facts

- Actual Odoo Online version, database/instance, company/user scope, report schemas and JSON-2 support.
- Engineering implementation location, revision/content identifier, test command, inventory and pass/fail evidence.
- Product Documentation durable path, version, save receipt and implementation-specific operating commands.
- Contents of the four declared Management Knowledge Base files; prior reads were denied as outside role or sensitive.

## 3. Proposed Task Breakdown

1. Human owner/control-plane administrator authorises the minimum CTO source route for the exact Engineering and Product Documentation result comments and the four declared source files, without broader departmental access.
2. Engineering completes MORAAAAA-457 and supplies credential-free implementation plus deterministic mocked test evidence.
3. Product Documentation completes MORAAAAA-459 review and supplies the verified durable record receipt.
4. CTO performs independent challenge review of tool schemas, model/field projection, role denial, mutation bypasses, secret redaction, rate limiting, transport containment and test reproducibility.
5. A later separately approved bounded live read verifies actual Odoo version/API/report compatibility. Secret provisioning and production activation remain separate human gates.

## 4. Delegated Analyses

### Engineering — MORAAAAA-457

Pointer issue: `2bcbe7e7-253d-4693-8de0-ed56e7e44fa4`; result comment: `052cf220-a231-4a86-9533-83750968913c`.

Status: blocked. The result body is not authorised for CTO consumption, so no implementation, revision, test or security claim is accepted.

### Accounting — MORAAAAA-458

Pointer issue: `8e5fbfcc-0195-4672-9bf6-7bc8e52c99d8`; result comment: `65a2f3c1-c35b-4efa-bcbc-bcdf5962f82d`.

Verified plan elements:

- One human-approved bounded Odoo scope per company, period and report.
- Compare identical company/date/state/currency semantics; preserve query/report metadata and pagination evidence.
- Compare counts and native-currency amounts by relevant dimensions; use reviewer-approved risk-based samples.
- Do not invent numeric tolerances; investigate unexplained differences.
- Narrow allowlist: record ID/type/state, relevant dates, company/currency, invoice/bill untaxed/tax/total and narrowly relevant residual, and journal/account codes, debit, credit, balance and native-currency amount.
- Exclude banking/payment instruments; personal, employee and contact data; authentication/access data; chatter, messages, attachments and free text.
- Stop on scope, completeness, semantic, schema/configuration, data or privacy/control failure. No autonomous correction route.

### Product Documentation — MORAAAAA-459

Pointer issue: `af62215d-83af-4414-9b78-293849ec238b`; result comment: `2bc7d627-ba48-436e-8d08-f805ae111dfb`.

Status: in review. The result body is not authorised for CTO consumption; its durable path, save receipt and operational claims remain unverified.

## 5. Critical Review

### Compatibility decision

Use a transport compatibility adapter. Prefer JSON-2 only after a separately approved bounded check verifies support on the actual Odoo version and instance. Before that verification, JSON-2 is a conditional design preference, not a compatibility finding. No generic RPC fallback may be exposed to model agents.

### Security control matrix

| Control | Required design | Verified state |
| --- | --- | --- |
| Tool surface | Named domain tools; no caller-supplied model, method, endpoint or SQL | Implementation unverified |
| Mutation denial | Block create, write, unlink, action and generic execute paths | Implementation/tests unverified |
| Model and field access | Explicit per-tool allowlists and post-response projection | Accounting policy drafted; code unverified |
| Credentials | Runtime-only secret injection; absent from model context, vault, task comments, errors and logs | No credential configured; enforcement unverified |
| Role permissions | Deny-by-default role-to-tool matrix | Unverified |
| Request validation | Strict schemas, bounded domains, pagination, limits and timeouts | Unverified |
| Rate controls | Per-role/tool rate limits and abuse rejection | Unverified |
| Logging | Structured access events with secret and sensitive-value redaction | Unverified |
| Privacy | Exclude personal/employee/contact/banking/payment/auth/chatter/attachment/free-text data | Accounting exclusions verified as draft policy; enforcement unverified |
| Transport containment | Fixed approved base and compatibility adapter; no arbitrary URL | Unverified |
| Offline tests | Allowed reads plus rejected mutations, generic execution, undeclared models/fields, malformed requests, abuse and leakage | No readable evidence |
| Accounting validation | Same-scope report comparison with reviewer stop conditions | Draft method verified; no live validation |

### Independent verification requirement

Before accepting offline-tested status, CTO or Engineering review must reproduce the deterministic mock suite and challenge bypass cases, including action-like method aliases, nested/extra fields, domain and pagination abuse, rate-boundary behaviour, exception/log leakage and response-field projection. Mock success cannot prove live API compatibility or report semantics.

## 6. Tradeoffs and Risks

- Structured business tools require more schema maintenance than generic RPC but materially reduce injection, privilege and leakage risk.
- Narrow field projections may omit useful dimensions; additions should require specific accounting/operational justification and review.
- A compatibility adapter reduces transport coupling but cannot remove the live version/API verification gate.
- Aggregates minimise privacy exposure; any sample records need a separately bounded human-approved scope.
- Strong redaction can reduce diagnosability; retain non-sensitive correlation IDs, control outcomes and error classes.
- The unread Engineering and Product Documentation results prevent implementation and deployment-readiness acceptance.
- The unread Management Knowledge Base sources prevent source-specific baseline acceptance.
- A saved document is not evidence that code exists, tests passed, deployment occurred or live access works.

## 7. Recommended Decision

Disposition: BLOCKED pending minimum evidence access and completion of Engineering and Product Documentation review.

Named unblock owners and actions:

1. Human owner/control-plane administrator: authorise CTO consumption of result comments `052cf220-a231-4a86-9533-83750968913c` and `2bc7d627-ba48-436e-8d08-f805ae111dfb`, plus a minimum readable route or authorised extracts for the four exact declared knowledge-base files.
2. Engineering owner: complete MORAAAAA-457 with exact implementation location/revision and reproducible offline negative-test evidence.
3. Product Documentation reviewer: complete MORAAAAA-459 and provide exact saved path/version/receipt.
4. CTO: independently challenge recovered evidence and issue a new immutable review version.

Readiness labels:

- offline-tested: NO — evidence inaccessible and Engineering blocked
- deployment-prepared: NO — Product Documentation remains in review and inaccessible
- live-read-approved: NO
- production-active: NO
- external release: NO
- Odoo writes/corrections: NOT AUTHORISED

## Related Links

- Parent coordination task: MORAAAAA-456
- Engineering handoff: MORAAAAA-457
- Accounting handoff: MORAAAAA-458
- Product Documentation handoff: MORAAAAA-459
