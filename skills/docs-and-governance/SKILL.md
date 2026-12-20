---
name: docs-and-governance
description: Write, restructure, or audit technical documentation, READMEs, architecture decision records (ADRs), runbooks, API references, and release notes. Use when documentation clarity, doc-to-code accuracy, link integrity, or decision tracking is the focus. For visual diagrams use visual-communication; for DOCX/PDF/PPTX office files use office-documents.
---

# Documentation and Governance

Keep technical documentation accurate, concise, verifiable against the codebase, and free of stale claims, broken references, or leaked internal details.

## 1. Anchor documentation in verified facts

1. Identify the audience (developer, operator, reviewer, or end user), document type (README, ADR, runbook, API reference, changelog), and canonical source of truth in the repository.
2. Verify every command, file path, flag, configuration key, port, and behavior against actual source files before writing or updating docs. Never copy claims from stale docs without checking the implementation.
3. Mark unverified, planned, or environment-dependent behavior explicitly instead of presenting it as guaranteed.

## 2. Structure by document type

- **README / Overview:** State what the project does, prerequisites, exact setup/run/test commands, layout, and known limitations in scannable order.
- **Architecture Decision Record (ADR):** Record context, decision, alternatives considered, concrete trade-offs/consequences, and status (proposed, accepted, superseded).
- **Runbook / Playbook:** Include preconditions, exact read-only diagnostic checks first, step-by-step remediation with safety gates, verification checks, and rollback steps.
- **API / Interface Reference:** Document inputs, outputs, auth requirements, error cases, invariants, and minimal accurate examples.
- **Changelog / Release Notes:** Group user-visible changes clearly (added, changed, fixed, breaking) and tie entries to verified changes.

## 3. Audit for drift, links, and sensitivity

- Check for doc-to-code drift: renamed files, removed flags, outdated version numbers, or claims about tests/security controls that do not exist.
- Verify every internal relative Markdown link and referenced file path resolves cleanly.
- Keep documentation safe for its distribution scope: scrub secrets, internal hostnames, private tokens, personal file paths, and unapproved vendor/environment details.

## 4. Handoff

Report files created or updated, factual claims verified against source, broken links or drift items fixed, and any remaining documentation gaps that require domain-owner confirmation.
