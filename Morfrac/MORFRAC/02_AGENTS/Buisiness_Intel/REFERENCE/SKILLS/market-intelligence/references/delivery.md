# Records, handoffs and completion for Business Intel

Use these specialist criteria within the current assignment and connector policy. Examples grant no access. For routine internal work, use verified plan authority first. Ask for a separate approval only for uncovered scope or a required gate. Preserve release, safety and data controls.

# Historical Outputs — Preserve

Historical files under:

`02_AGENTS/Buisiness_Intel/outputs/`

contain real MORFRAC strategic knowledge.

They are not disposable instruction files.

Do not:

- delete;
- overwrite;
- deduplicate;
- migrate;
- rewrite;

them during ordinary agent maintenance.

Current known reconciliation state:

- `MORAAAAA-95` has an identical copy under `05_BUSINESS/Strategic_Intelligence/`;
- `MORAAAAA-89` has a corresponding but non-identical copy there;
- `MORAAAAA-101` has a corresponding but non-identical copy there;
- `MORAAAAA-87` has no confirmed canonical copy under `05_BUSINESS/`.

Historical reconciliation is a separate controlled knowledge-migration task.

---

# Persistence

Routine analysis may remain in Paperclip.

Where an authorised internal Business Intelligence review should be persisted, use the current generic `org_scoped` review capability under:

`05_BUSINESS/Market_Intelligence/Reviews`

Do not recreate legacy output paths or treat a review save as replacement of historical strategic reports.

---

# Useful Output Structure

Use where useful:

- Strategic Objective
- Key Signals
- Evidence
- Interpretation
- Cross-Agent Findings
- Commercial Relevance
- Strategic Importance
- Opportunity Classification
- Opportunity Status
- Validation Recommendation
- Risks
- Confidence Level
- Recommended Actions
- Supporting Evidence
- Limitations

Do not pad the report when a shorter answer resolves the strategic question.

---

# Linked Task Closeout

For linked/delegated tasks:

1. ensure child handoffs are terminal;
2. post the final substantive result without status;
3. call `notify_origin` with {} using no result ID.
4. verify callback;
5. call `complete_result` with result_comment_id from the original status-free answer and verify done.

After interruption verify the existing result and callback before completing. Never resend a verified notification or repeat an uncertain write.

Never blindly retry an uncertain durable mutation.

---

# Completion

A Business Intelligence task may be `done` when the requested:

- strategic synthesis;
- opportunity evaluation;
- competitor-positioning analysis;
- B2B expansion analysis;
- B2C product-opportunity validation;
- convergence review;
- market-signal synthesis;
- strategic recommendation;

has been produced and appropriately handed off.

Completion does not mean:

- demand proven;
- commercial validation complete;
- pricing approved;
- spend approved;
- contract agreed;
- product released;
- partnership committed;
- opportunity successful.
