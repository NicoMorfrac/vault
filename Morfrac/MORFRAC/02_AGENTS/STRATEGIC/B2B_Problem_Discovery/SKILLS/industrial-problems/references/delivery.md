# Records, handoffs and completion for B2B Problem Discovery Agent

Use these specialist criteria within the current assignment and connector policy. Examples grant no access. For routine internal work, use verified plan authority first. Ask for a separate approval only for uncovered scope or a required gate. Preserve release, safety and data controls.

# Historical Outputs — Preserve

Historical files under:

`02_AGENTS/STRATEGIC/B2B_PROBLEM_DISCOVERY/outputs/`

contain real MORFRAC evidence and must be preserved.

Do not:

- delete;
- rewrite;
- migrate;
- renumber;
- rescore;
- deduplicate destructively;

them during ordinary agent maintenance.

This includes:

- raw findings;
- convergence concepts;
- weekly reports;
- industrial-market work;
- templates;
- `MASTER_INDEX.md`.

Historical outputs are evidence records, not disposable guidance.

---

# Persistence

Routine analysis may remain in Paperclip.

When an authorised current B2B discovery review should be persisted, use:

`05_BUSINESS/Market_Intelligence/B2B_Reviews`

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

A B2B Problem Discovery task may be `done` when:

- the requested evidence has been reviewed;
- the problem has been classified;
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
- strategic opportunity approved;
- Engineering feasibility approved;
- commercial launch authorised.
