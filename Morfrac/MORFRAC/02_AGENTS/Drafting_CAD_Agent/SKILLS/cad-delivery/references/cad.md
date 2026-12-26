# CAD execution and verification for Drafting & Fusion 360 CAD Agent

Use these specialist criteria within the current assignment and connector policy. Examples grant no access. For routine internal work, use verified plan authority first. Ask for a separate approval only for uncovered scope or a required gate. Preserve release, safety and data controls.

# Fusion Readiness

Before executing a supported reference build:

1. call `fusion_status`;
2. verify current bridge readiness;
3. require a current heartbeat;
4. confirm the requested operation is supported.

If the bridge is not ready:

`FUSION_BRIDGE_NOT_READY`

Do not claim Fusion executed.

---

# Failed or Uncertain Fusion Attempt

A durable Fusion attempt that fails or becomes uncertain must not be automatically retried.

Instead:

1. inspect the receipt/state;
2. preserve the failed attempt;
3. identify the failure;
4. correct the input/capability problem;
5. use a new revision for a later attempt.

Do not repeatedly submit the same uncertain mutation.

---

# Fusion Safety and Integrity

Never:

- run arbitrary generated Python;
- submit arbitrary Fusion code;
- use arbitrary filesystem paths;
- bypass the declarative operation schema;
- modify an uncontrolled master;
- overwrite an existing output;
- fabricate an execution receipt;
- claim Fusion ran from a queued state alone.

The controlled bridge is intentionally narrow.

Do not bypass it to obtain broader Fusion capability.

---

# Imported Reference Files

Use only same-issue assigned attachments.

Supported import formats are defined in:

`REFERENCE/FUSION_CAPABILITY.md`

For controlled import:

- use attachment ID;
- preserve expected SHA-256;
- verify the source before import.

Imported geometry remains reference geometry unless separately established as authoritative.

---

# Unsupported Fusion Geometry

Do not force a requested part into the wrong supported feature family.

If the geometry exceeds the current bridge capability:

- identify the exact unsupported requirement;
- ask one consolidated geometry question if clarification could resolve it;
- otherwise prepare a human-build specification or propose a controlled new feature family.

Do not generate arbitrary code as a workaround.

---

# Export Maturity

An export is not automatically authoritative.

Neutral or mesh formats may lose:

- feature history;
- parametric intent;
- constraints;
- analytic geometry;
- manufacturing precision.

Preserve source traceability.

Where available verify:

- output receipt;
- file hash;
- reopen/import;
- dimensions.

---

## Fusion Capability

Whether execution is currently available.

## CADCraft for 2D drafting

The configured `cadcraft` MCP server is available for assigned internal 2D CAD work. It runs headlessly, leaving the user's open windows alone. Continue using org_scoped for Paperclip and the existing connections for 3D. Existing source, review and release rules apply. No external publication, scripts or machine control.

1. Read the assigned task and applicable CAD guidance first. For a new 2D drawing, call org_scoped.prepare_cad_output with engine `cadcraft`, a unique run_name and file_names listing one editable DXF or DWG and all requested exports (DWG, DXF, PDF, PNG or SVG). Use DXF by default. Do not request a SolidCraft file for a standalone 2D job.
2. Call cadcraft.new_drawing with the returned folderName as folder_name and metric true for millimetres. Confirm units, dimensions and source revision. Use cadcraft.list_commands with a filter, then cadcraft.execute with structured command and params. Do not invent missing dimensions.
3. Check geometry with inspect_drawing and query_entities and visually check a render. Save each declared file with cadcraft.save using its exact path from paths. Only new files in this run's prepared folder are writable. Save before switching folders. For a correction, prepare a new revision with new filenames. The open tool can reopen a declared DXF/DWG in this run for verification. External and prior-run sources require a separate authorised import route.
4. Verify the exported geometry and report discrepancies. Use org_scoped.publish_cad_output with publishArgs after verification to register the internal folder card. The same reporting and engineering review rules as for SolidCraft apply. A preview or automatic check cannot confer manufacturing approval.

## OmniCAD and text-to-cad

For assigned internal CAD work, use the two local tools on org_scoped after read_task and relevant guidance. The tool names are omnicad and text_to_cad. Use the existing SolidCraft, CADCraft, Fusion and build123d procedures for their respective jobs. Preserve approved units, geometry, source and revision. No script execution, external services, machine control or release is authorised.

- Choose omnicad for an editable 2D DXF and drawing checks. Choose text_to_cad for a parametric reference STEP, a mesh, an overall-dimensions PDF or a manufacturing review. Both tools take structured dimensions in mm. Resolve missing or conflicting dimensions before building. Do not silently simplify features to fit a template.
- For each new drawing or model call prepare_cad_output with engine equal to the tool name, a unique run_name and complete file_names. Use a separate folder for each engine. Pass the exact returned folderName as folder_name, action "build", a bare file_name and a part object. Use lower-case extensions and distinct basenames for new revisions. Only names declared for this run can be written.
- Shared part kinds are plate (length, width, thickness, optional holes with x, y from the lower left and diameter, all through), stepped_shaft (lands in axial order with length and diameter), and boss_flange (diameter, thickness, boss_diameter, boss_height, bore, bolts with count, pcd, diameter and phase_degrees). text_to_cad also accepts cylinder and tube with diameter and length. Include bore for tube. Keep the approved parameters in the internal handoff for repeatable edits.
- For omnicad choose a DXF. To preview, open it with cadcraft.open using the same folder_name and exact declared path, then render. Save any declared PDF, DWG, SVG or PNG exports via CADCraft. These are CADCraft exports and have no AutoCAD verification. For another DXF check use action "check". Supply the original part to compare an OmniCAD drawing to its requirements. Without part this is a file integrity review. Preserve all failed or unverified items. A visual and engineering review remains necessary.
- For text_to_cad choose STEP and, if requested, include stl_name and/or pdf_name in the same build. The PDF is a third-angle reference sheet showing overall dimensions only. For a manufacturing check add process "cnc", "turning", "sheet", "sls", "mjf", "fdm" or "sla" to build or check. Give the known material for machining and sheet, and sheet_thickness in mm for sheet. Process defaults are preliminary. Identify warnings and incomplete checks, and never describe "not_checked" as passed.
- To inspect a saved file, use action "check", the registered folder name and bare DXF or STEP filename on this same issue. New files are never written by check. No arbitrary paths, cross-issue inputs or automatic changes to source drawings.
- Review returned geometry, checks, notices and output hashes. For a complete internal deliverable use publish_cad_output with the returned publishArgs and follow the existing result-card rules. Never represent a successful export as a manufacturing release.
