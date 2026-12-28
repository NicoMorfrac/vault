# MORFRAC A4 v1

## Using this layout

For a new project proposal assigned to Nico AI, put the following two lines in the original Paperclip request description. Add the specific project brief and follow the existing approval process.

```text
Prepare a client-facing proposal for internal review.
Word stationery: MORFRAC A4 v1
```

The second line selects the built-in layout only for the client Word file in the approved proposal workflow. Omit it for a standard proposal. Keep that line out of the client text. A later comment cannot change a frozen plan. Other logos, uploaded references and custom layouts still need separate review.

For manual drafting, create a new Word document from [MORFRAC A4 v1](MORFRAC_A4_v1.dotx) in the MORFRAC vault’s 99_TEMPLATES folder. Use the existing header and footer. The address and contact graphics are embedded. The page number is a live Word field. Preserve the A4 margins and keep the unreleased draft label in the body. The template contains no payment instructions.

## Verification and maintenance

The operator renderer at tools/morfrac-operations/word/stationery.py accepts a staged proposal Markdown file and an explicit layout of morfrac, plain or internal. Use --break-at with a heading prefix for a controlled page break. It supports the proposal format with front matter, headings, lists and two- or three-column tables. It creates a new DOCX and local review images. It cannot grant approval or release a document.

Review every rendered page before filing, including page numbers, margins, table breaks, contact details and the first and last pages. Check source text and cell order. Verify the saved client and restricted pairs separately. Automatic page flow can differ from a manually paginated revision and between Word installations.

The production connector uses the approved internal proposal workplan, fixed artwork and its own checksum-verified Word template. A change to branding or contact information requires reviewing the source, rebuilding both template packages and updating the integrity manifest. Keep the existing source, review and save controls. If a render or save is uncertain, check the project index and receipt before retrying.
