# Office Format and Metadata Scrubbing Checklist

Use this checklist before finalizing any DOCX, XLSX, PPTX, or PDF artifact for review or external distribution.

## Structural integrity

- **DOCX:** Headings use outline styles (not bold-only paragraphs); tables repeat header rows across page breaks; no orphaned headings at page bottoms; no broken cross-references or empty placeholders.
- **XLSX:** All totals, ratios, and rollups use live formulas; no circular references unless intentional and documented; zero `#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?`, `#N/A`, or `#NUM!` cells; column widths fit formatted values without `###` truncation; print area and page orientation are sensible.
- **PPTX:** Slide dimensions are consistent; text fits inside bounding boxes; charts and tables use legible contrast and units; speaker notes contain no internal scratch text.
- **PDF:** Page count and order match intent; text is selectable (unless intentionally scanned); fonts render cleanly; no clipped margins or overlapping footers.

## Metadata and hidden-data scrubbing

- **Core properties:** Clear or standardize `creator`, `lastModifiedBy`, `company`, `manager`, `keywords`, and internal template paths in document properties (`docProps/core.xml`, `docProps/app.xml`, PDF `/Info` and XMP streams).
- **Hidden content:** Remove or resolve tracked changes and comments; inspect for hidden worksheets, hidden rows/columns, very-hidden sheets, and off-canvas slide elements.
- **External references:** Confirm no external workbook links, remote image fetches, UNC paths, or active macros remain unless explicitly required and approved.
- **Embedded media:** Verify images do not carry unwanted EXIF/GPS metadata or uncropped sensitive regions.

## Evidence to report

Record which checks were run programmatically, which pages/sheets were visually inspected, and which checks could not run in the current offline environment.
