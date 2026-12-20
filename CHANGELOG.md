# Changelog

All notable changes to The Skill Pack are documented in this file.

## [1.2.1] - 2026-12-20

### Added
- `.gitattributes` (`* text=auto eol=lf`) so LF line endings are preserved on every checkout, including Windows clones.
- `.gitignore` for Python caches, OS metadata, and temporary files.
- README section **Install from GitHub** with clone and copy commands for installing `skills/*` on another machine.

### Changed
- README skill table wording for `skill-authoring` aligned with the skill text (`attribution-free`).

## [1.2.0] - 2026-12-20

### Added
- Four new core offline-ready skills under `skills/`:
  - `database-and-pipelines` for relational/analytical schema design, expand-and-contract zero-downtime migrations, query plan tuning, transaction isolation, and idempotent ETL/ELT/backfill pipelines.
  - `debugging-and-incidents` for evidence-first triage, minimal reproduction, secret-safe log/trace analysis, `git bisect`, profiling, containment vs. durable fixes, and blameless postmortems.
  - `api-and-integrations` for REST/RPC/event contracts, backward-compatible versioning, cursor pagination, idempotency keys, retries/circuit breakers, and webhook signature/replay verification.
  - `skill-authoring` for creating, refactoring, and auditing portable, watermark-free Agent Skills under this pack's format and hygiene rules.
- Three lightweight language reference sheets under `skills/engineering-workflow/references/`:
  - `python.md`, `typescript.md`, and `shell-and-powershell.md`.
- Expanded `evals/scenarios.md` from 30 to 42 scenarios (`S31`–`S42`) covering the four new skills, language references, and cross-skill boundaries.
- Strengthened `evals/verify_pack.py` to also check orphan reference files, unknown cross-skill references, and `SKILL.md` conciseness/size bounds.

### Changed
- Updated cross-routing hints in `engineering-workflow`, `data-ai-graph`, `README.md`, and `evals/tabletop-results.md` for all 15 skills.

## [1.1.0] - 2026-12-20

### Added
- Four offline-ready skills: `office-documents` (with `references/format-and-scrub-checklist.md`), `testing-and-qa`, `devops-and-operations`, and `docs-and-governance`.
- Expanded `evals/scenarios.md` (`S21`–`S30`), added `evals/verify_pack.py`, and added `CHANGELOG.md`.

### Changed
- Stripped all 10 external `https://` URLs from `skills/full-stack-audit/references/standards.md` so `skills/` contains zero URLs.

## [1.0.0] - Initial Release

### Added
- Initial seven portable pure-Markdown skills: `engineering-workflow`, `zero-trust-engineering`, `full-stack-audit` (with four reference files), `change-review`, `ui-product-quality`, `data-ai-graph`, and `visual-communication`.
- Initial `README.md` and `evals/` suite (`scenarios.md` S01–S20, `tabletop-results.md`, `independent-review-prompt.md`).
