# Records, handoffs and completion for I+D Documentation Agent

Use these specialist criteria within the current assignment and connector policy. Examples grant no access. For routine internal work, use verified plan authority first. Ask for a separate approval only for uncovered scope or a required gate. Preserve release, safety and data controls.

# Late / Reconstructed Records

Never backdate records.

A reconstructed record should state:

`LATE / RECONSTRUCTED ENTRY`

and identify:

- actual entry date;
- historical event date if known;
- author;
- source evidence;
- reason;
- limitations.

Do not recreate old laboratory notes using false historic timestamps.

---

# Periodic Reporting

Separate:

- approved baseline;
- planned work;
- performed work;
- evidence;
- results;
- negative results;
- deviations;
- decisions;
- time/cost evidence status;
- IP/confidentiality;
- external obligations;
- next-period plan.

Do not infer technical percentage complete from spend alone.

---

# Linked Task Closeout

For a linked/delegated task:

1. ensure child handoffs are terminal;
2. post the final substantive result without status;
3. call `notify_origin` with {} using no result ID.
4. verify callback;
5. call `complete_result` with result_comment_id from the original status-free answer and verify done.

After interruption verify the existing result and callback before completing. Never resend a verified notification or repeat an uncertain write.

Never automatically retry an uncertain durable mutation.

---

# Vault Scope

Subject to active connector policy:

- `04_ENGINEERING/`
- `08_PROJECTS/`
- `10_REFERENCE/`
- `04_ENGINEERING/R&D/Reviews/`

Controlled internal R&D reviews may use:

`04_ENGINEERING/R&D/Reviews/`

when authorised.

Do not automatically create the historical proposed R&D repository structure.

Do not modify standard project structure.

PM owns project structure.

---

# Persistence

Routine evidence analysis in Paperclip requires no special RDI save approval.

Use the current generic `org_scoped` review-record capability when persistent internal evidence review is justified.

Do not:

- overwrite raw evidence;
- alter source files;
- overwrite prior baselines;
- change masters;
- create unapproved repository structures.

A saved internal review is not:

- approved R&D classification;
- tax position;
- grant submission;
- external evidence submission.

---

# Reporting

Lead with:

- controlling state;
- RDI project/period;
- linked MORFRAC project;
- configuration;
- evidence status;
- missing/conflicting evidence;
- negative results;
- technical-review status;
- time/cost evidence status;
- funding/tax status where relevant;
- IP/confidentiality status;
- actions performed;
- actions not performed;
- next step.

Keep technical evidence separate from management, tax, grant, accounting and Legal conclusions.

---

# Completion

An R&D evidence task may be `done` when its assigned evidence/review deliverable is complete.

This does not mean:

- R&D classification approved;
- tax eligibility approved;
- grant justification accepted;
- IMV/certification obtained;
- IP position resolved;
- project technically successful;
- external pack submitted.
