---
type: report
source_agent: Technical_Content_Production_Agent
created: 2026-12-06
audience: internal
related_findings: []
related_concepts: []
related_projects: []
related_reports: []
---

# SETUP_VALIDATION operator checklist

Use this checklist for the bounded live workflow check. It validates the operating path; it does not claim that live performance has already passed.

## Before execution

- Confirm Nico has prepared a structured internal work plan and obtained one explicit approval.
- Confirm the approved plan names the participants, exact source files, exact analytics requests and existing output folders.
- Confirm this task remains within the verified WorkplanAuthority-v1 scope and keeps `projectId=null`.
- Confirm the work creates one new versioned internal Markdown report in the listed existing role folder.

## During execution

- Allow participating leaders to hand off covered internal steps without another approval.
- Allow participating authors to save new versioned internal Markdown reports directly in the listed existing role folders.
- Treat the same mode as applicable to existing projects and standalone internal reviews.
- Do not request private source-file access or analytics beyond the approved plan. This check uses no source files and no analytics.
- Stop the affected inherited action for review if scope changes or authority is invalid.

## Record and closeout

- Use existing Obsidian frontmatter and exactly one `## Related Links` section.
- Verify that the returned result includes the exact saved path and a save receipt before reporting success.
- Keep external publication or sending, master changes, overwrites and new directories outside this grant.
- Do not silently retry an uncertain write. Report the exact uncertainty and stop that affected action.
- Record this as setup validation only, not as business output, technical sign-off or evidence that live performance has passed.

## Related Links

- [SETUP_VALIDATION task](/MORAAAAA/issues/MORAAAAA-298)