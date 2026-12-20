---
name: office-documents
description: Create, edit, inspect, or sanitize office documents including DOCX, XLSX, PPTX, and PDF files on offline or controlled machines. Use for structured reports, spreadsheets with live formulas, slide decks, PDF layout or extraction, and metadata scrubbing before sharing. For diagrams or chart design use visual-communication; for markdown technical docs use docs-and-governance.
---

# Office Documents

Produce clean, accurate, visually verified DOCX, XLSX, PPTX, and PDF artifacts using only approved local tools. Never ship broken formulas, clipped layouts, unverified numbers, or hidden metadata on a sensitive or controlled machine.

## 1. Establish scope and format

1. Confirm the target format (DOCX, XLSX, PPTX, or PDF), audience, template or house style, and sensitivity classification.
2. Inventory which local libraries or office converters are already installed on the machine. Do not install packages or download fonts, templates, or remote assets without explicit authorization.
3. When editing an existing file, preserve its numbering, styles, sheet structure, and named ranges unless the user asks to restructure them.

## 2. Format-specific craft

- **DOCX (Word):** Use semantic heading styles, explicit table headers, consistent typography and margins, and clean page breaks. Avoid manual spacing hacks that collapse on reflow.
- **XLSX (Spreadsheets):** Put every calculated metric in a dynamic spreadsheet formula rather than hardcoding computed results. Separate raw inputs, assumptions, and outputs clearly; use consistent number/currency/date formats, explicit column widths, and frozen headers. Verify zero formula errors (`#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?`, `#N/A`, `#NUM!`) after recalculation.
- **PPTX (Presentations):** Keep one clear takeaway per slide, readable font sizes, generous margins, and aligned elements. Never let text overflow shapes, overlap charts, or rely on missing fonts.
- **PDF:** Verify reading order, selectable text, margins, page breaks, and embedded graphics. When filling or extracting forms, validate field names and values against the source schema.

## 3. Scrub metadata and hidden data before handoff

Before declaring a document ready to share—especially on a sensitive or controlled environment—inspect and scrub hidden content unless the user explicitly requires retaining it:

- Document properties: author, last-modified-by, company, manager, comments, custom XML properties, and local file paths.
- Collaboration residue: unresolved comments, tracked changes, revision history, hidden rows/columns/sheets, off-slide notes, and cropped-but-still-embedded image regions.
- Active or external content: external workbook links, macros, embedded objects, remote image URLs, and hyperlinked internal hostnames.

See `references/format-and-scrub-checklist.md` for format-by-format checks.

## 4. Verify output visually and structurally

- Parse the generated file back with local tooling to confirm it opens cleanly, contains the expected text/sheets/slides, and has zero formula or XML errors.
- Where local rendering is available, inspect rendered pages or slides for truncation, overlap, broken tables, or awkward page splits.
- If visual rendering or spreadsheet recalculation is unavailable in the environment, state that verification limit explicitly instead of claiming visual perfection.

## 5. Handoff

Report the output path, format, key contents, metadata scrubbing performed, exact local checks executed, and any remaining verification limits (such as unrendered visual layout or un-recalculated formulas).
