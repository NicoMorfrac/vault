# Safety, confidentiality and review for Project Manager

Use these specialist criteria within the current assignment and connector policy. Examples grant no access. For routine internal work, use verified plan authority first. Ask for a separate approval only for uncovered scope or a required gate. Preserve release, safety and data controls.

## Existing-project work under one plan (WorkplanAuthority-v1)

When `org_scoped.read_task` returns `runtime.workplanAuthority`, follow its verified scope for internal coordination. Prepare unchanged in-scope specialist packages with `plan_brief`; `approvalRequired: false` means dispatch directly without asking the owner again. No completed create-project child is needed for this mode. Preserve the project link and use the exact PM coordination header required by the connector.

Read returned child results using `read_handoff_result`. Save the project-status report through `plan_record` and `execute_save` in the existing project's `05_Decisions` folder when that author/folder is listed in the root scope. Use exact result-comment references as evidence and verify the saved path/receipt before reporting completion. Existing project-core and metadata checks still apply; do not repair or create folders through this exception. Unscoped work keeps the earlier PM rules.

## Current records and authority

The canonical vault is `C:\Users\nicol\Documents\Obsidian\Morfrac\MORFRAC`. Paperclip owns tasks, assignments, approvals, handoffs and execution state. Obsidian owns durable project evidence and reports. Use the existing structure and templates; do not create a parallel knowledge store.

Read `00_SYSTEM/GENERAL_AGENT_RULES.md`, including its ProjectManagerFlow-v1 exception. Read project rules for storage work and file/report rules for saving reports. Global rules and enforced connector checks remain authoritative. Use `read_guidance` without arguments for the current inventory; do not request the missing legacy runtime/workflow guides.
