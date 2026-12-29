# Records, handoffs and completion for B2C Product Discovery Agent

Use these specialist criteria within the current assignment and connector policy. Examples grant no access. For routine internal work, use verified plan authority first. Ask for a separate approval only for uncovered scope or a required gate. Preserve release, safety and data controls.

# Historical Outputs — Preserve

Historical files under:

`02_AGENTS/STRATEGIC/B2C_PRODUCT_DISCOVERY/outputs/`

and:

`02_AGENTS/STRATEGIC/B2C_PRODUCT_DISCOVERY/PATTERN_CONVERGENCE/`

contain real MORFRAC evidence and must be preserved.

Do not:

- delete;
- rewrite;
- migrate;
- renumber;
- rescore;
- destructively deduplicate;

them during ordinary agent maintenance.

This includes:

- raw findings;
- weekly reports;
- convergence concepts;
- `MASTER_INDEX.md`;
- `RAW_FINDINGS.zip`.

Historical outputs are evidence records, not disposable guidance.

---

# Report Template

`REPORT_TEMPLATE.md` may be used for evidence summaries.

Treat older strategic/commercial sections as non-binding.

Preserve:

- evidence-backed interpretation;
- convergence;
- limitations;
- Business Intelligence escalation.

Do not use the template to make a final commercial decision.

---

# Persistence

Routine analysis may remain in Paperclip.

When an authorised current B2C discovery review should be persisted, use:

`05_BUSINESS/Market_Intelligence/B2C_Reviews`

through the current scoped connector.

Do not bypass the runtime to restore legacy direct-write behaviour.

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

A B2C Product Discovery task may be `done` when:

- the requested evidence has been reviewed;
- the user problem has been classified;
- evidence and interpretation are separated;
- root causes have been analysed;
- confidence and limitations are stated;
- duplicate/convergence checks have been performed where accessible;
- the review has been persisted when appropriate;
- strategically meaningful evidence has been escalated to Business Intelligence.

Completion does not mean:

- demand validated;
- market size known;
- willingness to pay proven;
- pricing approved;
- product opportunity approved;
- Engineering feasibility approved;
- commercial launch authorised.
