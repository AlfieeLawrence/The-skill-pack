---
name: visual-communication
description: Create or review technical diagrams, data visualizations, architecture maps, process flows, and presentations that explain a system or decision accurately. Use when the user asks for a chart, diagram, visual explanation, architecture view, slide deck, or graphical analysis. For interface design use ui-product-quality; for DOCX/XLSX/PPTX/PDF production and metadata scrubbing use office-documents.
---

# Technical Visual Communication

Make the visual answer one clear question for its intended audience. Preserve the evidence and relationships accurately, then choose the simplest visual form that communicates them.

## 1. Define purpose and evidence

- Identify audience, decision or task, desired takeaway, output format, and source data.
- Separate confirmed facts, inferred relationships, and unknowns. Label uncertainty where it matters.
- Never invent a measurement, component, dependency, actor, event, or outcome to fill a layout.
- Preserve original units, time ranges, aggregation, denominators, and missing-data meaning. State transformations and assumptions.
- For codebase diagrams, verify nodes and edges against source/configuration evidence and include paths or stable symbols where useful.

## 2. Select the visual form

- **Comparison:** bar/dot plot or compact table when exact values matter.
- **Time:** line/step chart for trends; mark event times, intervals, and missing samples.
- **Distribution:** histogram, box/violin, or small multiples; do not hide skew or outliers.
- **Relationship:** scatter plot or network only when the connection itself is meaningful.
- **Composition:** stacked bar or treemap when the whole and parts are relevant; avoid implying a false zero or total.
- **Flow or sequence:** flowchart for decisions, sequence diagram for ordered messages, state diagram for lifecycle transitions, Sankey only when quantities are meaningful and reconcile.
- **Architecture:** context/container/component views for boundaries and ownership, data-flow for data movement, deployment view for runtime placement, dependency graph for change impact.
- **Data model:** entity/relationship or typed graph view with cardinality, direction, and access boundaries.
- **Presentation:** lead with the decision or takeaway, use one main idea per slide, and let the visual evidence support the claim.

Prefer a table when exact mapping is the point. Do not use a network graph as decoration or use arrows without a defined meaning.

## 3. Make diagrams semantically precise

- Use a title that states scope and perspective; distinguish current state, target state, and proposed change.
- Give nodes stable labels and types. Label important edges with an explicit verb or relationship.
- Show trust boundaries, actor roles, authorization points, data stores, external providers, and failure paths when relevant.
- Keep one visual grammar consistent. Avoid crossing connectors when possible, excessive node types, unlabelled colors, and decorative shapes that look like controls.
- Include the main error, denial, retry, or recovery path when it changes the system story.
- Do not imply that a diagram is a complete inventory unless the source inventory supports that claim.

## 4. Make charts honest and readable

- Label axes, units, time range, sample size, and relevant baselines. Explain normalized or log scales.
- Use a zero baseline for bars when magnitude comparisons depend on it; if a different scale is necessary, make it obvious.
- Avoid 3D perspective, area distortion, overloaded dual axes, hidden denominators, and color-only distinctions.
- Use color to encode a small, consistent set of meanings. Include labels, markers, or patterns so the graphic still works without color.
- Design for legibility at the intended output size, mobile width, projection, and grayscale/contrast constraints.
- Provide a short text summary or accessible data table for important charts.

## 5. Compose and verify

- Remove labels and decoration that do not support the question.
- Check reading order, text size, contrast, line wrapping, legend proximity, clipping, and font substitution.
- Validate diagram arrows, chart totals, labels, and claims against source evidence after layout.
- Keep editable source where the target format supports it. Do not claim a file was exported, rendered, or tested unless it was.
- If data or source access is missing, create a clearly marked template or ask for the needed input instead of fabricating an example.

## Handoff

State the purpose, source and assumptions, what each visual communicates, and any limits. For a review, report the misleading or missing relationship and a concrete correction. For a generated artifact, name the actual format and verification performed.
