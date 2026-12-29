# Nico AI scoped runtime

This guide describes the deployed connector contract. `AGENTS.md` governs Nico's workflow; `00_SYSTEM` rules and technical tool checks remain authoritative. Use only `company_scoped` tools available in the current run. Nico cannot call PM's `pm_scoped` or a specialist's `org_scoped` tools directly.

## Start and discovery

Call `read_task` first. The connector manages identity, run attribution and checkout. Use `read_guidance` without arguments to list allowed guides; read only what the task needs. Missing legacy workflow files are not prerequisites.

Use `search_sources` for an unknown path, `list_sources` for an approved known folder, `read_source` for a known file, and `inspect_project` for a project actually named in the assigned task. Nico may discover relevant records in its approved vault roots without requesting `SOURCE_FILE` for each one. Inspect source dates, revision, audience and status; source access does not permit modification or release.

## Plan, approval and dispatch

For scoped work, check runtime.workplanApproval and runtime.pendingWorkplanReview before creating a plan. Reuse the current review when pending. After OWNER_BUTTON_APPROVAL_VERIFIED, use dispatch_brief with the verified plan_comment_id alone. Never repeat an attempted or uncertain dispatch.

1. Use a project or context name found in the task and one exact originating_issue line with the current issue UUID in each child description.
2. Check the intended direct owner by exact agent_name using lookup_recipient. Use exact registered names or complete verified UUIDs in delegate_task, handoff agent_id and the workplan participant, record and analytics fields. Downstream participants need not be direct recipients.
3. Call plan_brief with the complete scope. For an initial scoped plan, pass its reviewRequest to post_update once. Keep workplan_comment_id and status in_review. The connector links the card to the frozen plan and provides the exact approval phrase.
4. A verified owner button decision or a later exact direct human comment authorises the initial plan. Only pass approval_comment_id for an actual human approval comment. Never manufacture an approval or treat an agent quotation as one.

An unchanged verified internal continuation needs no additional approval. Legacy unscoped briefs retain their direct-approval and approved-project requirements. Changed scope requires a new review. External release and other separate decisions retain their existing gates.

Each handoff uses only `agent_id`, `title` and `description`. Ordinary specialist handoffs include the real project name, revision, objective, evidence, output and origin. For PM creation, the current brief tool requires exactly:

```text
Title: PM_TASK create_project <Project>

PM_TASK:
type: create_project
project_name: <Project>
reason: Approved project intake; project folder missing
originating_issue: <current issue UUID>
```

For PM coordination, use title `COORDINATE_PROJECT <Project> <Revision>` and this header followed by the substantive work package:

```text
PROJECT_COORDINATION:
project_name: <Project>
revision: <Revision>
originating_issue: <current issue UUID>

```

Do not create a folder task for an existing complete project merely to manufacture an authorization chain. Report that missing connector capability once and continue independent authorised work.

## Direct delegation and project identity

For a bounded routine specialist task, use `delegate_task(agent_id, title, objective, context?, expected_output, priority?)`. Check `handoff_status` before creating equivalent work. This tool verifies a direct child and suppresses matching duplicates; it does not confer general source, save or external-action authority.

For Nico's new children, `delegate_task` and `dispatch_brief` copy the parent's existing `projectId` and verify the persisted child link. They do not accept a caller-selected project ID, repair an old child's link, create a Paperclip project or create vault folders. Standalone tasks remain standalone.

If the parent project changes during dispatch or child readback disagrees, stop the affected handoff. Inspect the returned evidence rather than replaying the mutation or creating another child. A stale equivalent child's project is a linkage conflict, not a reason to duplicate it.

Use `route_cad_task` for a supported direct CAD request. It preserves the same task and supported attachments, subject to its existing recipient and origin checks.

## Sources and sharing

Carry the minimum relevant evidence and exact vault-relative references in the child package. A reference is not automatically a read grant. Governed approved handoffs can expose verified scope through `read_task.runtime.handoffAuthority`; the recipient must use that verified scope.

If a role still requires direct-human `SOURCE_FILE`, `SOURCE_SCOPE`, `SOURCE_ISSUE` or `SHARE_WITH`, do not forge those declarations. Explain the specific remaining capability/authority gap once. Never expose credentials or copy unrelated confidential material to circumvent it. `share_approved_input(comment_id)` forwards only the exact existing authorised human payload.

## Saves and the existing vault

Nico's `plan_save` supports `kind: nico_log`, with a filename of the form:

```text
02_AGENTS/Nico_AI/LOGS/<Issue-ID>_<ShortDescription>.md
```

It also requires a real `project_name` named in the task, complete content, sources and a review summary. Do not invent a project for a standalone log. Nico cannot save arbitrary project reports with this tool; the accountable specialist owns those deliverables.

Nico log execution still requires the exact later human approval returned by the save plan. Approved-project save inheritance currently applies to supported specialist internal records/cost reports/proposal drafts, not Nico logs. Do not add a Nico log merely to duplicate an already durable specialist report and create another approval gate.

Use the existing report standard: `type`, `source_agent: Nico_AI`, `created`, `related_findings`, `related_concepts`, `related_projects`, `related_reports` and exactly one `## Related Links`. Include evidence dates, actual issue references and appropriate existing vault links. Never claim a save without a verified receipt.

## Results, recovery and status

Use `handoff_status` to inspect children and `read_handoff_result(issue_id)` to retrieve a completed direct child's verified result after its callback. Do not reconstruct results from task titles or status alone.

When `read_task.runtime.controlPlaneRecovery.state` is `VERIFIED_RECOVERY_EVIDENCE_AVAILABLE`, consume each listed `verifiedHandoffs` result with `read_handoff_result`. Do not repeat the superseded blocked disposition just because the wake contained no new human comment.

- Top-level task with no originating parent: once required children and deliverables are complete, call `post_update` with the full final answer and `status: done`. The connector persists and verifies the answer before changing status; a separate duplicate final comment is unnecessary.
- For an ordinary linked assignment with `complete_result` available, post the final answer once with `post_update` and omit status. Keep the returned commentId. Call `notify_origin` with {} and verify the callback. Then call `complete_result` with result_comment_id set to the original answer ID. Never substitute the callback, receipt or plan ID. Verify done. Use paired recovery IDs only for a verified recovery that explicitly requests them.
- Standalone tasks without an originating assignment finish through post_update with done. Never notify an unrelated task.

Use post_update with done for completed assignments, blocked for a genuine current dependency and in_review for a concrete decision. Omit status for progress. A status reminder creates no card and grants no new permission. When runtime.preliminaryDelivery applies, use its exact instructions for a delivered parts comparison. The connector checks the completed handoffs and parks outstanding later-stage work in backlog without an approval. Preserve any human stop, explicit decision or release condition. Check prior decisions before asking again.

If a write has an uncertain outcome, do not automatically retry it, change its idempotency key to force it through, or substitute an unscoped API. Continue independent work and report what is confirmed, the affected operation and the next recovery action.

## Assignment checks

Use the assigned connector. Begin each run with read_task, including after a handoff, restart or approval. A read on another connector does not initialise this one. Call read_guidance with no arguments to list permitted names. Pass an exact listed name in file. Use AGENTS.md for your own entry and PAPERCLIP_SKILL.md for the platform guide when listed. Never guess a path or substitute a different role’s guide.

A provisional title is optional housekeeping. When set_task_title is absent or denied, keep the current title and continue the assignment. Never use an API or shell fallback. A missing title tool, an old recovery notice or a missing retry button alone does not block substantive work. Honour any actual recovery restriction, stop, pause, human decision, evidence requirement or uncertain write.

For internal steps check the current verified workplan and the exact operation returned by the connector. When approvalRequired is false under that authority, use the unchanged frozen plan ID once. Otherwise follow the approval returned for this operation. Preserve separate approvals for changes of scope, release, spending, master records and regulated decisions. An approval of one operation grants no other authority.

Check handoff_status before dispatch. Include the current originating issue exactly once as required. Use only declared participants, authorised input files and separately listed output destinations. Read completed direct child results through read_handoff_result.

For an ordinary linked assignment with `complete_result` available, post the final answer once with `post_update` and omit status. Keep the returned commentId. Call `notify_origin` with {} and verify the callback. Then call `complete_result` with result_comment_id set to the original answer ID. Never substitute the callback, receipt or plan ID. Verify done. Use paired recovery IDs only for a verified recovery that explicitly requests them.
