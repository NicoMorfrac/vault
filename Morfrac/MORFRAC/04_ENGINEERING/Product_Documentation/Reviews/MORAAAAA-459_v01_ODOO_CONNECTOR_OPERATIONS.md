---
type: operations_record
source_agent: Product_Documentation_Agent
created: 2026-12-17
audience: internal
status: draft_review
revision: v01
document_id: MORAAAAA-459_v01_ODOO_CONNECTOR_OPERATIONS
related_findings:
  - "Odoo connection remains disabled; no live connection/source data validated."
  - "Implementation evidence was not supplied through a governed Engineering callback."
related_concepts:
  - credential isolation
  - read-only integration
  - staged validation
  - operational rollback
related_projects:
  - "Odoo integration"
related_reports:
  - "[[05_BUSINESS/Management/Knowledge_Base/2026-08-31_Decisions_and_Constraints]]"
  - "[[05_BUSINESS/Management/Knowledge_Base/2026-08-31_Operating_Baseline]]"
  - "[[05_BUSINESS/Management/Knowledge_Base/2026-08-31_Readiness_and_Next_Actions]]"
  - "[[05_BUSINESS/Management/Knowledge_Base/2026-08-31_Validation_and_Lessons]]"
---

# Odoo Online-to-Paperclip MCP connector — deployment and operations record

**DRAFT - NOT RELEASED**

## Applicability and status

- **Configuration:** proposed credential-isolated, read-only Odoo Online-to-Paperclip MCP connector.
- **Revision:** v01.
- **Audience and confidentiality:** internal, limited to authorised implementation/review personnel.
- **Purpose:** staged deployment and operations preparation only.
- **Not performed / not authorised by this record:** deployment, connection, credential request or provisioning, Odoo access, live read, test execution, production activation, Odoo.sh use, new licence, spending, purchase, release, publication, signing, or external communication.
- **Readiness labels:** offline-tested — **not set / unverified**; deployment-prepared — **draft prepared, not verified**; live-read-approved — **not approved**; production-active — **not active**.

Saving this record is not a technical approval, deployment approval, Odoo permission, production activation, or release.

## Evidence classification

### Verified source facts

1. The owner-provided Odoo address is `https://odoo.morfrac.com`; it is not a verified integration. Connection settings and read/write activation remain disabled.
2. Odoo configuration still requires database/version/API, company/user scopes, secure credentials and read tests. Keys must not be put in notes.
3. Odoo is the intended accounting system of record once configured; no live connection or source data was validated by the setup.
4. Existing implementation code, credential-free audit snapshots and recovery backups belong in the local Paperclip 2 workspace; credentials and raw runtime logs must not be copied into the knowledge vault.
5. Current retained workflow evidence consists of offline/scoped checks only. It does not establish live Odoo, live client-project, engineering, safety, financial, or production-integration readiness.
6. The human owner remains final approval authority. A saved document does not approve its technical, legal, commercial, or accounting conclusions.

### Implementation-dependent placeholders — Engineering/security callback required

- [INPUT REQUIRED: Engineering — governed callback identifying implementation repository/location, commit or release revision, runtime command/service definition, supported Odoo API/version, MCP tool schema, authentication method, network boundary, and offline-test evidence.]
- [INPUT REQUIRED: Security/Engineering — approved runtime secret-injection mechanism, executing identity, storage/rotation/revocation owner, log-redaction controls, monitoring integration, and recovery configuration evidence.]
- [INPUT REQUIRED: Engineering — exact read-only allowlist entries, parameter constraints, pagination/record limits, timeout/retry behaviour, rate limits, and health-check semantics.]
- [INPUT REQUIRED: CTO/Accounting/Engineering — approved bounded live-read validation scope, test account/company, permitted objects/fields, date/time window, expected observations, record of results, and go/no-go authority.]
- [INPUT REQUIRED: Engineering — approved rollback command/location and configuration restoration procedure. No command is supplied or inferred here.]

### Live facts requiring later approved verification

- Actual Odoo database, server/API/version, company and user scope.
- Actual connectivity, TLS/endpoint validation, authentication, token/API-key behaviour, and server response.
- Actual MCP process/container/service identity, tool registration, allowlist enforcement, network egress restriction, logging/redaction behaviour, health metrics and rate-limit behaviour.
- Actual backup/restore result, credential rotation/revocation result, offline-test result, bounded live-read result, and production activation state.

## Deployment prerequisites

Before any deployment decision, accountable reviewers must confirm:

1. The governed Engineering implementation callback has supplied all placeholders in the preceding section.
2. The proposed connector is demonstrably read-only at the Odoo permission/API and MCP-tool layers; no write, execute, administrative, configuration, payment, posting, reconciliation, deletion, or credential-management operation is exposed.
3. An explicit deny-by-default allowlist is approved for exact tool names, Odoo models/operations, fields, query filters, pagination/record limits, caller identities and environment(s).
4. Runtime-only secret injection, redaction, monitoring, configuration backup and revocation paths are evidenced and reviewed.
5. Compatibility/version checks cover the exact Odoo Online/API capability, connector/MCP runtime, Paperclip runtime, dependency lock state and configuration revision.
6. A bounded offline test plan and separately approved later live-read plan exist. Production activation remains a separate human decision after evidence review.

## Staged procedure and gates

### Stage 0 — documentation and configuration review

Prepare an immutable, credential-free configuration package containing the approved allowlist, tool role map, version/compatibility matrix, rate-limit policy, logging/redaction policy, monitoring/alert routing, backup/restore procedure and rollback procedure. Record exact Engineering evidence references when supplied.

**Gate:** CTO/Engineering/security review of the exact implementation package. This draft does not pass that gate.

### Stage 1 — agent and tool role configuration

Configure only the roles and tool exposure approved in the Engineering callback. The intended operational design is:

- Paperclip callers receive only approved read-only MCP tools.
- The connector denies every unlisted tool, model, field, filter and parameter by default.
- The connector identity is separate from model context and is granted the least Odoo permissions required by the approved allowlist.
- No secret, API key, token, password, connection string or raw authentication response is placed in model context, task comments, vault notes, committed files or logs.

**Gate:** evidence that the exact configuration matches the approved implementation callback and no unapproved capability is exposed.

### Stage 2 — startup validation and health checks

On startup, use only approved credential-free checks to verify configuration presence, allowlist load, dependency/version match, logger/redactor availability, monitoring registration and fail-closed behaviour for missing/invalid runtime inputs. Do not treat a process-up/status-only result as authentication, access, data-read or production proof.

Health checks and thresholds are **[INPUT REQUIRED: Engineering — exact semantics, endpoint/command, expected response, timeout, alert owner]**.

**Gate:** documented startup result and review against approved criteria.

### Stage 3 — offline test gate

Run only an approved offline/sandbox/mock test suite that proves the specific behaviours supplied by Engineering: denied writes, denied unlisted reads, parameter/field filtering, secret non-disclosure, redaction, error handling, rate limiting, observability and rollback readiness. Preserve credential-free evidence only.

**Gate:** accountable review of exact test evidence. Passing an offline test is not live-read approval.

### Stage 4 — bounded later live-read validation gate

This stage is not authorised by this record. It requires a separate human decision with a bounded scope and an approved executor. The exact Odoo environment, identity, objects/fields, query limits, timing, expected observations, evidence handling and rollback owner must be frozen before execution.

**Gate:** CTO/Accounting/Engineering review of the approved bounded scope and result. The result must distinguish connectivity, authentication, authorisation, allowlist enforcement and data minimisation; a successful status check alone is insufficient.

### Stage 5 — production activation gate

Production activation is a separate human decision after all prior gates, monitoring/incident ownership, rollback evidence and configuration/version review are complete. It is not implied by deployment preparation, a live-read validation, or this saved draft.

## Runtime secret-handling pattern

**Required pattern, pending Engineering/security implementation evidence:**

- Inject a real secret only into the connector process at runtime through the approved secret mechanism.
- Keep the secret outside model prompts/context, Obsidian/vault notes, Paperclip task comments, source-controlled configuration and logs.
- Pass no secret value through shell history, diagnostic output, crash reports or support bundles.
- Use an opaque secret reference/handle where configuration needs to refer to a secret; its resolution mechanism and access controls are **[INPUT REQUIRED: Security/Engineering]**.
- Fail closed if the secret is absent, malformed, expired, revoked or cannot be obtained without disclosure.
- Do not provide, request, configure, test or rotate any real secret under this task.

## Operational controls

### Structured logging, redaction and monitoring

Logging must be structured and credential-free. Record only approved operational metadata such as timestamp, correlation/request ID, connector revision, tool identifier, allow/deny outcome, error class, latency bucket and rate-limit event. Do not log secret values, authentication headers, tokens, passwords, raw Odoo records or unrestricted query payloads.

**[INPUT REQUIRED: Engineering/Security — approved event schema, redaction rules, retention, access recipients, alert thresholds and monitoring destination.]**

### Rate-limit operations

Use the Engineering-approved limits and backoff policy only. Do not infer a numeric quota or retry schedule. Rate-limit events must be observable without exposing confidential request/record content.

**[INPUT REQUIRED: Engineering — limits, concurrency, timeout, retry/backoff, queue/drop behaviour and escalation owner.]**

### Incident response

On suspected secret exposure, unexpected write-capability exposure, allowlist bypass, unapproved data access, logging/redaction failure, repeated authentication failure, integrity/version mismatch, or unexplained connector behaviour:

1. Stop the affected connector path and prevent further reads.
2. Preserve minimal credential-free evidence and timestamps; do not alter raw evidence.
3. Route to Engineering/security and the accountable human authority.
4. Do not diagnose root cause, contact Odoo, rotate a real credential, restore configuration, or resume service unless separately authorised.
5. Record the resulting decision and approved remediation evidence.

## Maintenance, compatibility and backup

Before a planned update, obtain the exact implementation/version change evidence; compare it with the approved allowlist, tool schema, Odoo/API compatibility, runtime/dependency lock state, secret interface, logging/redaction controls, monitoring and rollback method. Re-run approved offline tests before any later live-read decision.

Back up only credential-free configuration, approved allowlist, version manifest, monitoring/alert configuration references and rollback documentation. Do not back up secrets, tokens, passwords, raw runtime logs or live Odoo data into vault records.

**[INPUT REQUIRED: Engineering — maintenance window, owner, exact compatibility check, backup location/format, restore verification and change-control reference.]**

## Credential rotation and rollback/revocation

### Credential rotation

Credential rotation is not authorised by this record. When separately authorised, the accountable owner must supply the approved rotation procedure and verification criteria. At minimum, it must retain credential isolation, avoid disclosure, verify the connector fails closed during an invalid/removed credential state, and confirm only approved read-only capability after the new runtime reference is in place.

**[INPUT REQUIRED: Security/Engineering — rotation owner, approved secret system, overlap policy, validation method, emergency path and evidence location.]**

### Exact rollback triggers for this proposed operating procedure

Treat any of the following as an immediate stop/rollback-or-revocation trigger pending authorised action:

1. Any attempted or observed Odoo write, execute, administrative, configuration, posting, payment, reconciliation, deletion, or other operation outside the approved read-only allowlist.
2. Any secret/API key/token/password appearing in model context, task comments, vault notes, committed files, logs, diagnostics, crash output or support material.
3. Any allowlist bypass, unapproved model/field/filter/parameter access, caller-identity mismatch, or data disclosure outside the later approved live-read scope.
4. Failure of required redaction, audit logging, monitoring/alerting, rate-limit protection, startup validation, compatibility check or configuration-integrity check.
5. Authentication/authorisation behaviour that differs from the approved least-privilege identity or cannot be evidenced.
6. Any unavailable, unverified or failed rollback/revocation mechanism when a live-read or activation decision is being considered.
7. Any unexplained connector failure, suspected compromise, unauthorised configuration drift, or instruction conflicting with the approved implementation/risk decision.

### Verification after a rollback/revocation decision

No technical command is defined in this record. Using the separately approved Engineering procedure, verify and preserve credential-free evidence that:

1. Connector execution is stopped or access is denied/fails closed as intended.
2. The relevant secret reference is revoked/disabled only by its accountable owner, if that action was authorised.
3. No read-only tool is callable until the accountable authority approves the recovery path.
4. The configuration/version/allowlist state is compared with the approved baseline.
5. Monitoring records the event without exposing secrets or raw business data.
6. Engineering/security and the accountable human authority record the disposition before any resumption.

## Required Engineering callback

The following cross-reference is intentionally not populated because no governed Engineering linked result was supplied:

- **Implementation evidence location:** [INPUT REQUIRED: Engineering — governed callback]
- **Implementation revision/commit:** [INPUT REQUIRED: Engineering — governed callback]
- **Deployment/startup/health/rollback commands:** [INPUT REQUIRED: Engineering — governed callback]
- **Connector schema and exact allowlist:** [INPUT REQUIRED: Engineering — governed callback]
- **Offline test evidence:** [INPUT REQUIRED: Engineering — governed callback]

## Review disposition

This internal record is suitable only as a source-separated operations draft. It does not establish technical readiness or grant any operational authority.

Required reviews before an operational decision: Engineering/CTO implementation review; security/secret-handling review; Accounting/Odoo scope review for any bounded live read; and accountable human approval for each consequential action.

## Related Links

- [[05_BUSINESS/Management/Knowledge_Base/2026-08-31_Decisions_and_Constraints|Decisions and constraints]]
- [[05_BUSINESS/Management/Knowledge_Base/2026-08-31_Operating_Baseline|Operating baseline]]
- [[05_BUSINESS/Management/Knowledge_Base/2026-08-31_Readiness_and_Next_Actions|Readiness and next actions]]
- [[05_BUSINESS/Management/Knowledge_Base/2026-08-31_Validation_and_Lessons|Validation and lessons]]
