## WorkplanAuthority-v1 — one approval for scoped internal work

For a new top-level Nico plan with an explicit `workplan_scope`, one direct human approval authorises its verified internal chain. This exception takes precedence over repeated work-package, source-declaration, analytics-declaration and internal-record approval requirements below, only within the connector-verified scope. Existing workflows without this scope retain their current rules.

The scope names registered participants, exact vault source files, exact analytics source/report/date combinations per authorised reader, and existing output folders per record author. Each agent still uses its existing tools, routing permissions, source roots and report metadata. A participant list does not let Nico bypass leader routing or give a specialist new tools. Do not silently add participants, sources, reporting periods or deliverables.

After `read_task`, inspect `runtime.workplanAuthority`. Use only the planner and record tools exposed for this role. For a scoped internal step, when the returned `approvalRequired` is false and `approval` is null, dispatch/save the unchanged plan without another approval comment. Recheck actual receipts and returned paths. Exact completed-child result comments can support their leader's report after the verified callback. Return the substantive result, notify the origin and close using the existing completion contract.

This works for existing projects and standalone internal reviews without a completed create-project task. Keep the existing Paperclip project ID; a standalone context label does not create a project or folder. PM reports still require a complete existing project and its `05_Decisions` folder. Other records use the author's existing approved report root and versioned Markdown naming. Only new files directly in the listed existing folders are covered. Preserve the current vault structure, report frontmatter, Related Links and sources.

The root plan, approval, exact ancestor handoffs, dispatch receipts and project links are revalidated before inherited operations. Scope changes, edited approval, changed tasks, cancellation or uncertain mutations stop affected work. A new root scope needs a new review. Ordinary unedited acknowledgements consisting only of “ok”, “okay”, “thanks”, “thank you”, “approved” or “proceed” do not revoke the existing grant; for later owner messages follow the connector’s scope check. A question alone grants no permission to change a plan. Preserve any change-review hold. These acknowledgements never substitute for the initial exact approval phrase.

The scope does not grant the whole project subtree, new folders, overwrites, master changes, external publication/sending, commercial commitments, professional sign-off, Odoo changes or release. Read-only capabilities already held by a role remain subject to that role's rules. Costing, proposal release, CAD and other specialist mechanisms retain their separate contracts; this is not universal automation. Hindsight is not required or installed by this change.

---

## ProjectManagerFlow-v1 — PM report destination

For Project Manager only, the ProjectManagerFlow-v1 exception in GENERAL_AGENT_RULES.md replaces the older departmental review-root restriction with the existing named project's 05_Decisions folder. Use a new <Issue-ID>_<vNN>_<ReportName>.md internal report, with the normal frontmatter and Related Links. No directory creation, index editing or overwrite is authorised by this report-save exception. All other roles and file rules are unchanged.

---

## Approved-project internal draft exception — 2026-09-06

`ApprovedProjectContinuation-v1` in `GENERAL_AGENT_RULES.md` supersedes repeated save-approval clauses below for governed project-internal outputs. After the initial project brief and complete standard folder structure are both verified as human-approved, agents may create new immutable/versioned internal analysis records, costing reports, internal review packs and the first client-draft files without asking for another save approval. Verified same-project sibling results need no separate `SOURCE_ISSUE` declaration.

The Project Manager's single standard-folder approval includes `06_Proposals`, `06_Proposals/Client_Drafts` and `06_Proposals/Internal_Review`. For a legacy approved project where only the core structure exists, the first proposal save may create exactly those three missing standard directories and nothing else.

This exception never permits overwrite, master-register changes, release, sending, publication, signature, external-system writes or production use. Source/policy/path/hash/readback and stop-on-uncertainty controls remain mandatory. Client-facing release retains one exact human approval.

---

## General

- All files must use .md extension
- All files must be written inside:
  C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC
- Do not write outside the vault
- Do not overwrite existing files unless explicitly instructed or updating same IssueID
- If write fails, report error and STOP

---

## Naming Convention

All analysis files must follow:

<IssueID>_<Discipline>_<ShortDescription>.md

Example:
MORAAAAA-33_Bearing_IglidurX.md

Rules:

- IssueID is mandatory
- Discipline must be one of:
  - Structures
  - Bearing
  - Thermal
  - Cost
- ShortDescription:
  - must be concise
  - no spaces
  - no special characters
  - max 3 words
- Use CamelCase for materials and descriptors
- Do not use alternative suffixes (e.g. Evaluation, Analysis)
- Do not change naming structure

---

## Index Link Consistency

- Filename and Project Index link must match exactly
- Link must exclude .md extension

Example:
File:
MORAAAAA-33_Bearing_IglidurX.md

Link:
[[MORAAAAA-33_Bearing_IglidurX]]

---

## Deduplication Rule

- Files are uniquely identified by IssueID
- Same IssueID → update existing file
- Different IssueID → create new file
- Do not merge analyses across IssueIDs

---

## Write Behavior

- Confirm file path before writing
- Write file to correct project discipline folder
- Verify file exists after writing
- Report created or updated files

If file does not exist after write:

- STOP
- Report: File write failure

---

## Controlled Costing Master Registers (CostingMaster-v1)

Apply this exception only to the named Project Costing Analyst and a valid, current `APPROVE COSTING MASTER <Issue-ID>` under the matching `CostingMaster-v1` section in `GENERAL_AGENT_RULES.md`. Both sections are required. It does not grant any other agent write authority.

### Permitted central destinations

All paths below are relative to `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC`:

- `05_BUSINESS/Costing/Parameters/`: costing-parameter registers only.
- `05_BUSINESS/Commercial/Pricing/`: MORFRAC price-list and discount-policy registers only.
- `07_SUPPLIERS/<Supplier_Code>/`: supplier master records and dated quotation registers only, using the actual supplier code in the approved plan.

The entire `05_BUSINESS/Commercial/Pricing/Source_Documents/` subtree is excluded from this write permission. Uploaded originals and their names/locations remain unchanged: no edit, rename, move, archive, delete, or generated files there.

Only the exact Markdown files and any necessary central directories listed in the approved plan may be created/updated. Directory permission is not blanket permission to modify other contents. Resolve every target to its real absolute path inside the approved location; reject path traversal, links/junctions/shortcuts that escape that scope, or paths that cannot be safely verified. No project folders, global rules, agent instructions, or non-Markdown outputs may be changed under this exception.

### Naming, history, and deduplication exception

These central registers are controlled master data, not project analysis reports. For these files only, the project-discipline destination, analysis filename pattern, project-index requirement, and IssueID-only file deduplication rule above are replaced by the following:

- Use the exact stable `.md` register filename and path declared in the approved plan. Do not invent a destination after approval or rename/move existing registers.
- Identify each record by its stable record ID and revision/effective period. Record the originating Paperclip issue and direct human approval comment/reference for every saved change.
- One register may retain approved revisions from multiple issues; one approved issue may name multiple records/files. This never permits merging project analysis reports across issues.
- Updating an existing register is authorised only for the listed changes, with all unrelated records/content preserved. Preserve previous values, sources, dates, and approval evidence. Add new revisions or traceable correction/supersedes/expiry entries; never erase history or replace an old approved value in place.
- Check for the same record/revision before writing. Do not duplicate an already verified saved revision. If the existing state differs from the approved plan or write outcome is uncertain, stop and report it; do not overwrite conflicting content or retry automatically.
- Retain source-of-truth designation and supplied external-system IDs/export dates. An authoritative Odoo record is only mirrored/referenced here; never claim synchronisation or write-back without evidence.
- Follow the existing costing master schema; store no credentials, bank details, personal IDs, or unnecessary personal data. Agent-generated reports still follow `OBSIDIAN_REPORT_STANDARD.md`.
- Re-read and verify every approved file after saving, including the new records and preservation of history/unrelated content. Report exact created/updated paths and revisions; report a failure and stop.

All remaining file rules still apply, including vault-only storage, Markdown format, explicit approval, traceability, and stop-on-error. Project reports keep their existing filename, index, deduplication, destination, and `APPROVE <Project_Name>` requirements unchanged.

---

## Controlled Proposal Files (ProposalWorkflow-v1)

Use only with the matching `ProposalWorkflow-v1` global sections and the exact assigned actors/approvals in `GENERAL_AGENT_RULES.md`. This is a proposal-only exception to project-analysis naming, IssueID-only deduplication, and discipline-folder destinations, not a change to engineering reports or CostingMaster-v1.

- The only proposal write destinations are these existing subfolders under `08_PROJECTS/Active/<Project_Name>/06_Proposals/`:
  - `Client_Drafts/<Proposal_ID>_<Version>_DRAFT.md`: client-safe draft only.
  - `Internal_Review/<Proposal_ID>_<Version>_INTERNAL.md`: confidential review pack only.
- PM alone may create the three optional directories through the separately approved folder workflow. Proposal may not create them, repair projects, or use an ad hoc alternative destination. No project/source migration or renaming is authorised.
- Use a stable proposal ID and monotonic version, declared in the exact save plan. Each proposal ID/version/deliverable type is immutable and has a unique path. Keep the originating issue and existing source/review approvals in the internal pack. Record this save's later approval comment and release evidence in the issue-based audit manifest, not by editing frozen content after approval. Multiple approved versions may originate from one issue without overwriting prior versions.
- If any planned file already exists, do not overwrite or silently bump the version. A previously verified identical save from the same issue/plan may be reported as already saved; otherwise stop, propose a new version, and obtain fresh approval. A partial/uncertain save is not completion and must not trigger automatic retry, cleanup, or repair.
- Resolve real paths and reject traversal, links/junctions or destinations outside the exact existing approved folders. Use exclusive new-file creation, never overwrite mode. Re-check all target states before the first write and stop on any unexpected change.
- Save only the frozen approved bytes/content, with source revisions and complete content previews/fingerprints fixed before approval. Any change, including generated metadata, needs a new plan/approval. Verify every file's content, hash, path, version and audience after saving.
- Both documents must meet `OBSIDIAN_REPORT_STANDARD.md`. Client drafts must not contain internal costs, margins, supplier terms, private approval trails, internal-review links, or other confidential notes. Internal evidence belongs only in the internal pack.
- Proposal files are not engineering analyses: do not add them to `Linked Analyses` or alter the project index. An issue-based release manifest may link the verified saved files but must never be copied into a client draft.
- Preserve all earlier proposals, existing project contents and original source documents. Markdown-only/vault-only rules, stop-on-error, and other scope restrictions remain in force. Sending/signing or producing PDF/Word exports requires a separate authorised workflow; this exception does not permit them.


## Organisation cleanup — SpecialistRecords-v1 and AccountingApproval-v1

Approved 2026-08-31 by the human owner. Read `00_SYSTEM/ORGANISATION.md` and `00_SYSTEM/SCOPED_RUNTIME.md` for current ownership and runtime controls. These narrow additions do not replace CostingMaster-v1, ProposalWorkflow-v1 or standard PM folders. Raffa remains excluded and unchanged.

SpecialistRecords-v1 permits only new internal Markdown review files in exact role-specific departmental review roots listed in the reviewed org_scoped policy/runtime guide. Before any directory/file creation, the agent must publish the complete current plan: exact paths/bytes, proposed directories, source evidence hashes, version, purpose and limitations. Only when the connector requires separate record approval, obtain the later direct human/local-board comment `APPROVE RECORD SAVE <Issue-ID> <Version>` in the same issue. The connector verifies unchanged task/plan/evidence/policies/destinations, records an attempt and verifies exact saved bytes. No overwrite of earlier versions, sources, master registers, project indices, binary files or released documents. No implicit creation of standard project folders. Do not treat this storage approval as technical/legal/commercial release or data-sharing approval. Unsupported legacy save/finalisation flows remain blocked, not silently redirected as completed.

Leadership workplans may dispatch only the exact verified packages within an approved scope. Outside inherited authority, follow the current plan’s actual review request and verify its acceptance before dispatch. No arbitrary reassignment, dependency edits, automatic hiring or permissions changes. Own-task progress/result comments and status bookkeeping are allowed within the assigned task; they do not approve business actions.

AccountingApproval-v1 applies only to Accounting Agent `71aa0ff4-26ff-465a-9fe5-dfb77ffda787`. Odoo is read-only by default. A separately reviewed limited-write connection may apply only a frozen correction to `ref`, `invoice_date` or `invoice_date_due` on one existing draft customer invoice or supplier bill, after the later exact direct human `APPROVE ACCOUNTING CHANGE <Issue-ID> <Version>`. File-save/project/brief approval cannot substitute. The tool rechecks task/plan/record/configuration, persists one durable attempt and verifies readback; uncertainty stops further writes for human investigation. Connection, account rights, company scope, Odoo side effects and concurrency procedure must be reviewed before enabling production writes. The read-then-write check is not an atomic lock. Posting, payments, reconciliation, deletion, tax/amount/bank/access changes and unsupported operations remain human-executed. Generic "ok", quoted/stale/agent-authored approvals or changed plans never authorise execution.

Read and write Odoo connections remain disabled until explicitly configured and verified. No credentials belong in this vault or task comments. All schedules and deferred engineering software integrations remain unchanged.

## KnowledgeRetention-v1 — controlled retention and this setup archive

Apply the matching KnowledgeRetention-v1 shared reporting procedure. Existing role-specific destinations, immutable versions, evidence bindings, source-original protection and required approval phrases remain unchanged. Relevant final-report filing is a procedural completion requirement; this section does not add a blanket write route or automatically export Paperclip content.

For this owner-authorised setup archival change only, dated internal knowledge/reference/evidence notes are created under `05_BUSINESS/Management/Knowledge_Base/`, and the existing MORFRAC dashboard receives an index link. These setup records use record_class: setup_knowledge, owner-authorised-archival status, source provenance and standard report fields. Do not invent a Paperclip IssueID for a Codex setup conversation. This is a narrow exception to project-analysis naming/location, not permission for operational agents to create arbitrary management files or to bypass their scoped tools.

Keep original configuration reports, audit snapshots and recoverable backups in the implementation workspace. Only reviewed relevant knowledge is copied or summarised here. Never copy credentials, secret-bearing config/environment dumps, raw logs, unnecessary personal/bank details or dummy commercial/engineering files.

Do not move existing project, supplier, price-source or departmental records. Use exact source and related-record links. New versions must state what they supersede and why; preserve previous conclusions and approval references. Future updates to the knowledge hub require the applicable owner-authorised maintenance or a separately supported approved route, not a new implied root permission.

