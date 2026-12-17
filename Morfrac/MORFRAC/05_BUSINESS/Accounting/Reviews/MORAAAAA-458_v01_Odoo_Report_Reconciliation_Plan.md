---
type: accounting_validation_plan
source_agent: Accounting_Agent
created: 2026-12-17
audience: internal
status: draft_review
issue_id: MORAAAAA-458
revision: v01
related_findings:
  - ODOO_CONNECTION_NOT_CONFIGURED
  - SOURCE_OUTSIDE_ROLE_OR_SENSITIVE
related_concepts:
  - least-privilege read-only reconciliation
  - financial field allowlist
  - privacy exclusions
related_projects:
  - Odoo integration
related_reports: []
related_origin_issue: MORAAAAA-456
release_state: not_released
---

# Bounded Odoo Report-Reconciliation Plan

## Objective, scope and current state

This internal-only v01 method defines a later separately authorised, least-privilege, read-only comparison of connector outputs against Odoo Online financial reports. It is not a live-data validation, accounting conclusion, statutory review, production activation, correction plan or Odoo authorisation.

**ODOO_CONNECTION_NOT_CONFIGURED.** No Odoo read, write, correction, posting, reconciliation, payment, master-data change, credential request, configuration action or live-data inference occurred. No correction is authorised.

## Evidence, assumptions and limitations

### Authorised evidence

The assigned task says Accounting is not connected and requests only a draft for later separately approved read-only validation. Scoped runtime says Odoo reads/writes remain disabled pending instance/database/version, company/user scope, private credentials and access review. The only task-authorised source paths are:

- `05_BUSINESS/Management/Knowledge_Base/2026-08-31_Decisions_and_Constraints.md`
- `05_BUSINESS/Management/Knowledge_Base/2026-08-31_Operating_Baseline.md`
- `05_BUSINESS/Management/Knowledge_Base/2026-08-31_Readiness_and_Next_Actions.md`
- `05_BUSINESS/Management/Knowledge_Base/2026-08-31_Validation_and_Lessons.md`

### Evidence-access limitation

On 2026-12-17 each listed source returned `SOURCE_OUTSIDE_ROLE_OR_SENSITIVE` through the authorised reader. Contents were not read or analysed. No source-derived financial, implementation, configuration or readiness fact is claimed. A later authorised readable source scope is required before source-specific criteria are adopted.

### Assumptions and unknowns

The future connector is assumed only to expose fixed fields on posted records through cursor pagination. Customer Invoices, Vendor Bills, Journal Entries/Journal Items and General Ledger are expected comparison targets, not verified report availability. Exact Odoo Online version, database/instance, legal/company and read-only-user scope, customisation, field schema, fiscal/report basis, currencies, report logic, opening balances and live data are all unverified.

## Future least-privilege read model

A human must declare one matching scope per company/date/report:

`ODOO_SCOPE: company=<ID> from=<YYYY-MM-DD> to=<YYYY-MM-DD> report=<invoices|bills|journal_entries|ledger>`

That declaration is read scope only, never write approval. Before a read, verify instance/database/version, company ID/name, read-only user/permissions, report-filter semantics, query time and currency presentation.

| Activity | Permitted narrow method | Prohibited |
| --- | --- | --- |
| Connector extraction | Controlled read-only invoice, bill, journal-entry or ledger query | Arbitrary RPC/SQL/models, exports, server actions, attachments |
| Odoo comparison | Human-reviewed same-scope Customer Invoices, Vendor Bills, Journal Entries/Items or General Ledger report if available | Changes, posting, cancellation, reconciliation, payments, contact/product/master-data access |
| Evidence retention | Restricted aggregates, metadata, approved samples and exception log | Credentials, tokens, private URLs or unrestricted report dumps |

## Financial field allowlist

| Population | Allowed fields | Purpose |
| --- | --- | --- |
| Invoice/bill | Record ID; document type; posted state; accounting date; invoice date when available; due date only if report-relevant; company ID; currency code; untaxed/tax/total amounts; residual only for a current-date receivables/payables question | Population, cutoff, currency, document type and amount reconciliation |
| Journal/ledger | Record ID; posted state; accounting date; company ID; currency code; journal code; account code; debit; credit; signed balance; foreign-currency amount only with its currency | Period, journal/account and debit-credit/balance reconciliation |
| Derived/approved sample | Counts; totals by company/currency/document type/state/date bucket/journal/account; documented sign convention; approved sample record ID plus those dimensions | Aggregate comparison and evidence trace |

Confirm the actual fixed connector schema before execution; never substitute absent fields. Do not request or retain partner names, addresses, contact data, tax IDs, bank/payment references, full invoice references, narration/memo, product descriptions, employee/user identifiers, audit trails or other free text.

## Privacy exclusions

Exclude bank/payment instruments (IBANs, accounts, cards, tokens, mandates); personal, employee, payroll, HR, contact and user-profile data; passwords, keys, sessions, database/server details and permission exports; chatter/messages/activities/attachments/notes/images/document bodies; and unbounded free text. Any future exception requires a specific, necessary, human-approved, recipient-scoped request.

## Later reconciliation procedure

1. Confirm the human scope and semantic basis: named report, legal company, period/as-of date, time zone, fiscal/report basis, accounting-date versus invoice-date basis, posted-state definition, currency presentation, refund/sign treatment, filters and reviewer. Stop if unknown or mismatched.
2. Run only the matching controlled query. Record time, scope, field list, posted filter, cursor/page sequence, record-ID range, counts and completeness limits. Continue only on returned cursor; never treat a partial page as complete.
3. A designated human reviewer runs the named Odoo report with identical filters, capturing report label/version context, time, filters, grouping, row count and totals; retain only approved minimum evidence.
4. Compare count and amounts separately by company and currency, then by report-relevant status, document type, date basis/bucket, journal and account. Keep refunds/credit notes distinct until a documented signed-net basis is approved. Never use current residuals as historical balances.
5. Use a reviewer-approved risk-based sample after aggregate comparison: cover every material population/dimension and exception, plus cut-off, refunds, multicurrency, tax and unusual-status boundaries. No invented fixed sample size; document why coverage fits population and risk.
6. Apply no pre-set numerical tolerance. Identical-population counts reconcile exactly. Compare native-currency money at available precision; only documented, pre-approved report-display rounding may be accepted. Investigate every unexplained difference rather than netting it.
7. Retain the restricted reconciliation matrix, metadata, aggregate table, approved samples, exception log, conclusion and limitation. Accounting reviews method/evidence; qualified accountant/tax adviser reviews statutory or tax implications where relevant; the human owner decides any next action.
8. Conclude only for verified scope. Do not extrapolate to complete P&L, balance sheet, cash flow, aged debt, historical balance or tax liability without complete approved evidence, opening balances and settlement/reconciliation basis.

## Exceptions and stop conditions

| Classification | Examples | Response |
| --- | --- | --- |
| Scope/filter mismatch | Company, period, date basis, state or report filter differs | Stop; correct and re-authorise |
| Completeness limit | Missing page/cursor, partial population, absent opening balances/settlements | Report limited result; no completeness claim |
| Semantic mismatch | Report logic, refund sign, currency conversion, residual versus historical measure | Obtain reviewer-defined basis |
| Schema/configuration limit | Missing allowed field, customisation, unavailable report, unverified version/database | Stop affected test and document limit |
| Data discrepancy | Same approved population, differing count/amount | Preserve evidence; investigate approved sample; no autonomous correction |
| Privacy/control breach | Excluded data, access uncertainty or credential exposure | Stop and contain through authorised human process |

Immediate stop conditions: connection not configured; no valid human scope; instance/company/user mismatch; report/filter semantics unverified; incomplete pagination; non-posted/draft mix contrary to scope; incompatible currencies/signs; excluded data; or any suggestion of Odoo write/correction. No workaround or retry may bypass a stop condition.

## Reviewer roles, human decisions and readiness

- **Human owner:** authorises each future read scope, disclosure recipients and any separate action.
- **Accounting Agent:** performs only permitted bounded reads after activation; records limits and may propose, never autonomously apply, corrections.
- **Designated accounting reviewer / qualified accountant:** validates accounting semantics, sample coverage, rounding/currency basis and statutory/tax implications.
- **CTO / technical coordination:** receives only minimum authorised readiness/integration findings; no ledger-level or excluded data is forwarded automatically.

Later human decisions: exact Odoo Online version/database/instance; company and read-only user; report/filter/date/currency semantics; field availability; evidence-retention recipient boundary; sampling rationale; rounding/conversion; discrepancy route; and any correction/write. A correction needs a separate frozen scope and existing explicit accounting-change approval.

- **NOT READY — live read:** connection, version/database/instance, company/user and report availability are unverified.
- **READY — internal draft method:** allowlist, privacy exclusions, validation steps and stop conditions are defined.
- **HOLD — source-specific criteria:** all four authorised knowledge-base sources were unreadable through the scoped connector.
- **NOT AUTHORISED — Odoo write/correction:** none is planned or approved.

Unblock owner for source-specific criteria: human owner/control-plane administrator to provide a lawful scoped-readable source route or an authorised source-specific extract. The human owner must decide whether and when to activate separately scoped read-only validation.

## Related Links

- Parent coordination issue: [MORAAAAA-456](/MORAAAAA/issues/MORAAAAA-456)
