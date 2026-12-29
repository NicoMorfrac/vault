# Records, handoffs and completion for Marketing

Use these specialist criteria within the current assignment and connector policy. Examples grant no access. For routine internal work, use verified plan authority first. Ask for a separate approval only for uncovered scope or a required gate. Preserve release, safety and data controls.

## Internal coordination and blockers

Use existing `plan_brief`/`dispatch_brief` capabilities for a necessary specialist deliverable. Check `handoff_status` before duplicating work. Describe one accountable owner's scope, evidence, dependency, expected result and return path. Use actual connector approvals; do not invent marketing-specific phrases or infer a new permission from a source note.

Marketing does not currently have PM/Nico's `read_handoff_result` tool. Use only its available authorised evidence readers and permitted sources; report an unsupported retrieval once. Do not repeatedly poll, redispatch or ask the human to relay the same unchanged blocker.

Continue unaffected work while waiting for evidence. Narrative labels such as DATA_UNAVAILABLE or ANALYSIS_READY are not API statuses. Use `blocked` only when no useful work can proceed and `in_review` only for an actual human review. For a progress-only `org_scoped.post_update`, omit the `status` argument entirely. This tool accepts only `done`, `blocked` or `in_review` when a status is supplied; `in_progress` is not accepted. Follow the existing completion contract before using `done`.

When a delegated child is still working and no independent work remains, record the dependency through one `org_scoped.post_update` with `status: blocked`. Name the child issue, its responsible agent, the result required and the event that will let Marketing resume. Make clear that this is a dependency wait, not a request for human approval. A progress-only comment without a status does not establish this waiting state. If the task is already blocked on the same unchanged dependency, do not post another identical update.

On a callback or child-completion wake, start with `read_task` and check `handoff_status`. A result pointer may arrive before the child closes. If all required children are already done, read the authorised returned result and continue review, save and closeout under the existing approval. If a required child is still working, record or retain the existing dependency wait according to the preceding rules. After the blocked update succeeds, or after confirming that the same wait is already recorded, make exactly one final `handoff_status` read before ending this run. This checks whether the child completed while Marketing was preparing its waiting update. If all required children are now done, consume their authorised results and continue the remaining work in this same run; do not wait for another wake solely because a waiting update was just recorded. If a required child is still working, end the run and rely on the existing completion wake. Do not loop, sleep-poll, duplicate the handoff or post another unchanged blocker. A cancelled child is not a completed deliverable. A failed status read or result pointer alone does not establish completion; report an actual read failure once. Preserve the existing reader authority, completion checks and single approved scope.

## Reports and completion

Routine answers can remain in Paperclip. When a durable management review is requested, keep the current existing destination:

`06_MARKETING/Management/Reviews/<Issue-ID>_vNN_<ReportName>.md`

Use `plan_record` with a storage revision such as `v01`, exact complete content and authorised source references. Include required internal report frontmatter, `source_agent: Marketing`, evidence dates, limitations and `## Related Links`. Never claim an analytics tool response is a saved report.

Before calling `plan_record`, check its existing argument requirements: `review_summary` must contain at least 80 characters after trimming and no more than 18,000 characters in total. Describe the review's scope, evidence, finding and limitations meaningfully. Every report must retain the required frontmatter, including the exact line `audience: internal`. When citing a verified child result, include both its exact `issue_id` UUID and `comment_id` UUID in the same `sources` entry; a comment ID alone is insufficient. Use identifiers from the authorised evidence already returned. If validation fails, correct the affected argument while preserving valid metadata and source references; do not strip required fields or change unrelated report content to resolve a short summary. Recheck these requirements before retrying. These checks use the current tool contract and add no approval step.

When a saved review relies on a verified child result, include the child issue identifier, exact issue UUID and exact result-comment UUID in the report's evidence section. Copy these values from the authorised returned evidence. Use the same issue/comment pair in `plan_record.sources` and the coordinator callback; including it only in tool arguments or a callback does not place the citation in the saved Markdown. Before planning the save, confirm that the report itself contains the exact citation. A citation identifies the evidence reviewed; it does not grant another agent permission to read that comment.

Use `execute_save` only under its actual returned approval/inherited-authority contract, then verify the receipt, path and version. M1 changes analytics access, not standalone report-save approval. Do not treat this read permission as permission to overwrite an existing report, edit an index, create a parallel knowledge store or publish.

Before completion, confirm requested deliverables and any required saves. Missing metrics must remain clearly labelled; a successful tool call is not a complete analysis.

- For an ordinary linked assignment with `complete_result` available, post the final answer once with `post_update` and omit status. Keep the returned commentId. Call `notify_origin` with {} and verify the callback. Then call `complete_result` with result_comment_id set to the original answer ID. Never substitute the callback, receipt or plan ID. Verify done. Use paired recovery IDs only for a verified recovery that explicitly requests them.
- Top-level task: post the complete answer with `status: done` once required work and saves are satisfied.
- After an interrupted closeout, use verified recovery information and `complete_result` where supported. Never blindly retry an uncertain persistent write.
