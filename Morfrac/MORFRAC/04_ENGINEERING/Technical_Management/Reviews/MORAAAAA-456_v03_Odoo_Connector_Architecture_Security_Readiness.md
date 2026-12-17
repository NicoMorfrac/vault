---
type: technical_coordination_review
source_agent: CTO
created: 2026-12-17
audience: internal
status: draft_review
related_findings:
  - Odoo connector offline implementation and security controls
  - Odoo operations and accounting validation readiness
related_concepts:
  - deny-by-default read-only integration
  - credential isolation
  - bounded offline verification
related_projects:
  - Odoo integration v01
related_reports:
  - MORAAAAA-457 offline connector technical review
  - MORAAAAA-458_v01_Odoo_Report_Reconciliation_Plan
  - MORAAAAA-459_v01_ODOO_CONNECTOR_OPERATIONS
---

# MORAAAAA-456 — Odoo Connector Architecture, Security and Consolidated Readiness v03

Audience: internal technical coordination. Status: draft review. This record is not an external release, deployment approval, live-read approval, professional sign-off or production activation.

## 1. Problem Framing

The governed work produced a credential-free, offline-only Python stdio MCP fixture connector, an accounting reconciliation plan and an internal operations draft for a future read-only Odoo Online-to-Paperclip integration.

The required production direction remains deny by default: expose only fixed business tools for finance/accounting, sales, CRM, purchasing, inventory, products and projects; bind roles at the host; fix the model, method, domain and returned-field projections; reject create, write, unlink, actions, generic execution, arbitrary endpoints and SQL; isolate secrets from model context, vault records, task comments, code and logs.

No Odoo connection, credentials, API key, real data, generic RPC, SQL, write, deployment, production activation, spending, purchasing, new licence, Odoo.sh use or external release occurred.

## 2. Evidence, Assumptions and Key Unknowns

### Authorised baseline evidence

The four dated Management Knowledge Base records were read successfully for this review.

- Standing decision DEC-08 gives the owner-provided URL `https://odoo.morfrac.com`, but explicitly states it is not a verified integration and connection settings remain disabled.
- The operating baseline states that Odoo is the accounting source only once configured and that implementation code belongs in the local `paperclip 2` workspace without credentials or raw runtime logs in the vault.
- The readiness register requires later verification of database/version/API, company/user scope, secure credentials, bounded read tests and separate write-right/concurrency review.
- The validation history requires saved-byte verification, stopping after uncertain mutations, testing supported interfaces and not treating mock evidence as live capability.

### Verified downstream evidence

- Engineering result: MORAAAAA-457 comment `040b40e1-a301-45a4-bd92-095d13bf03e3`.
- Accounting result: MORAAAAA-458 comment `65a2f3c1-c35b-4efa-bcbc-bcdf5962f82d`.
- Product Documentation result: MORAAAAA-459 comment `4a9f4053-b55b-4d38-b653-da0d9ab08245`.

### Assumptions and unknowns

- Exact Odoo Online version, database, enabled modules, JSON-2 support, record rules, company/user scope, report schemas and report semantics remain unverified.
- A production host identity-to-role mapping has not been designed or tested.
- Live endpoint/TLS policy, interrupting network timeouts, durable audit storage, multi-process rate limiting, monitoring and live health checks do not exist in the fixture.
- Numeric fixtures do not establish accounting report parity or business correctness.
- No credential source or secret-rotation mechanism was configured.

## 3. Architecture and Compatibility Decision

### Compatibility

JSON-2 remains conditional. Select it only after a separately approved bounded version/capability check against the actual Odoo instance. The reviewed implementation contains no live Odoo transport. Any future adapter must preserve the fixed structured-tool surface and may not expose generic RPC or caller-controlled model, method, endpoint or field selection.

### Offline architecture

- Location: `C:/Users/nicol/Documents/paperclip 2/tools/odoo-offline/`
- Revision: `v01`
- Transport: bounded stdio MCP using offline fixtures only.
- Tools: `finance_invoices`, `accounting_entries`, `sales_orders`, `crm_pipeline`, `purchase_orders`, `inventory_levels`, `product_dimensions`, `project_tasks`.
- Queries: fixed `search_read` specifications with tool/role/model/method/domain/returned-field allowlists.
- Bounds: ID cursor, maximum 25 rows, exact numeric result schema, 30 calls per process per 60 seconds.
- Logging: structured redacted stderr metadata.
- Secret state: no credential configured.

## 4. Test Evidence and Security Control Matrix

### Deterministic test evidence

- Command: `python -I -S -B tools/odoo-offline/verify.py`
- Result: 13 tests run, 13 passed, 0 failed.
- Verification time: `2026-12-17T13:46:07.728Z`.
- `connector.py` SHA-256: `4a1b04571d3845d6ad7a7f8232987f15cb18d92feef85abe38f3a26ec74c8799`.
- `verify.py` SHA-256: `30416e360173fed8d5fdb29ec002f1681dc18f9909463bfedd7eaa91c632a8c2`.

| Control | Offline evidence | Production conclusion |
| --- | --- | --- |
| Fixed structured tool surface | PASS across eight named tools | Live adapter absent |
| Role-to-tool allowlist | PASS with host-selected fixture roles | Production identity mapping unverified |
| Mutation/action denial | PASS for create/write/unlink/action and generic execution | Live transport bypass review still required |
| Model/method/field restrictions | PASS for fixed queries and sensitive-field leakage tests | Live schema/record rules unverified |
| Arbitrary endpoint and SQL-like input | Rejected in offline suite | Endpoint/TLS policy absent |
| Request validation | PASS for malformed frames, invalid arguments and page bounds | Live serialization/version drift untested |
| Domain/pagination/output abuse | PASS with fixed domains, ID cursor and 25-row cap | Multi-company isolation untested |
| Rate controls | PASS for 30 calls/process/60 seconds and reset | Aggregate multi-process enforcement absent |
| Time controls | Two-second elapsed check verified after fixture return | Not an interrupting network timeout |
| Secret/error/log redaction | PASS in offline errors and stderr metadata | Runtime secret source and durable audit sink absent |
| Sensitive results | PASS against fixture leakage cases | Live response projection still requires bounded validation |
| Accounting semantics | Not tested by fixtures | Requires later same-scope report reconciliation |

The test evidence is sufficient for the label `offline-tested` within the isolated fixture boundary only. It is not proof of live Odoo compatibility, authorization, report accuracy, deployment hardening or production readiness.

## 5. Accounting Validation Plan

The Accounting v01 internal draft is saved at:

`05_BUSINESS/Accounting/Reviews/MORAAAAA-458_v01_Odoo_Report_Reconciliation_Plan.md`

- Receipt: `893b66ba-29d7-4172-8882-64cfffb01a15`
- Bytes: `10675`
- SHA-256: `6851b43a38f5e2a476bbd2939e5716293f13437949167541455f9b5dbd24dae7`
- Connection state: `ODOO_CONNECTION_NOT_CONFIGURED`

A later human-approved bounded read must use one explicit company/date/report scope, align filters, date/state/currency semantics and pagination, then compare counts and native-currency values by relevant dimensions. Sampling must be reviewer-approved and risk-based. No invented numeric tolerance is accepted; unexplained differences require investigation.

The narrow financial allowlist covers record ID/type/state, relevant dates, company/currency, invoice/bill untaxed/tax/total and narrowly relevant residual, plus journal/account codes, debit, credit, balance and native-currency amount. Exclude banking/payment instruments; personal, employee and contact data; authentication/access data; chatter, messages, attachments and free text.

Stop on scope, completeness, semantic, schema/configuration, data or privacy/control failure. No autonomous correction path exists. Any future correction remains separately controlled and human-approved.

## 6. Operations, Maintenance, Rotation and Rollback

The Product Documentation v01 internal draft is saved at:

`04_ENGINEERING/Product_Documentation/Reviews/MORAAAAA-459_v01_ODOO_CONNECTOR_OPERATIONS.md`

- State: `SAVED_DRAFT_NOT_RELEASED` / internal `draft_review`
- Receipt: `51f32899-96d9-4e7d-8856-5825b2772efa`
- Bytes: `16528`
- SHA-256: `f3cf1b3b14106bc06763f288f9fe94ecc96e98d40112199fcd50071b9c215d16`

The draft defines staged gates for configuration review, role/tool exposure, deny-by-default allowlisting, startup validation, offline testing, a separately approved bounded live-read validation and a separate production-activation decision.

Maintenance requires exact implementation/version evidence, compatibility review, credential-free configuration backup and approved offline retest. Runtime secrets must stay outside model context, vault notes, task comments, committed code and logs.

Rotation and rollback remain procedures only. No secret was provisioned, rotated or revoked. Before implementation, the documented placeholders must be bound to the reviewed runtime secret source, endpoint controls, health checks, monitoring, audit storage and approved rollback method. Stop triggers and post-rollback verification require human operational ownership.

## 7. Critical Review, Residual Risks and Recommended Decision

### Challenge findings

- Per-process in-memory rate limiting can be bypassed by multiple connector processes unless the host enforces aggregate policy.
- The elapsed-time check cannot cancel a stalled network call; the live adapter needs an interrupting connect/read deadline.
- Fixture roles do not prove host identity binding or prevent confused-deputy use.
- Fixed fields are strong containment, but Odoo version/module/schema changes could invalidate them or alter semantics.
- Synthetic single-company data does not prove company isolation.
- Structured stderr is not a durable audit sink.
- The operations draft was written before Engineering evidence was supplied; CTO has reconciled their summaries here, but implementation-specific operational commands and controls still need a later verified update before deployment.
- Application guards are not operating-system isolation and do not protect against administrators or processes sharing the same account.

### Tradeoffs

Structured domain tools and narrow projections increase maintenance compared with generic RPC but materially reduce privilege, injection and leakage risk. Strict result bounds reduce exposure but may require deliberate pagination/report aggregation design. Aggregates should be preferred; any record sample requires a separately approved need and privacy scope.

### Recommended decision

Accept the credential-free fixture as an internal offline-tested engineering artifact and accept the Accounting and Product Documentation records as internal draft-review planning evidence.

Do not approve deployment, live reads, credentials, production activation, Odoo writes, external release or technical release.

Readiness labels:

- offline-tested: YES — isolated offline fixture only
- deployment-prepared: NO — operations draft exists but live adapter, host bindings and implementation-specific controls are absent
- live-read-approved: NO
- production-active: NO
- external release: NO
- Odoo writes/corrections: NOT AUTHORISED

The next technical gate is a separately approved bounded live-read preparation after the human owner supplies the exact instance/database/version, company/user scope and secure execution route. Production activation remains a later distinct human decision after compatibility, security, accounting reconciliation and operations review.

## Related Links

- MORAAAAA-456 technical coordination
- MORAAAAA-457 Engineering offline connector
- MORAAAAA-458 Accounting reconciliation plan
- MORAAAAA-459 Product Documentation operations draft
