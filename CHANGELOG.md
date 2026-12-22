# Changelog

All notable changes to The Skill Pack are documented in this file.

## [1.3.0] - 2026-12-22

### Added
- Four new core offline-ready skills under `skills/`:
  - `git-and-version-control` (with `references/workflow-and-history.md`) for branching strategy, pull-request flow, merge versus rebase, conflict resolution, environment sync through Git, and safe history repair.
  - `data-architecture` (with `references/modelling-and-layers.md` and `references/orchestration-and-platform-choice.md`) for warehouse and lakehouse architecture, dimensional modelling, medallion layers, data vault, orchestration design, and platform-class choice.
  - `data-ai-platforms` (with `references/platform-practices.md` and `references/mlops-lifecycle.md`) for Snowflake, Databricks, dbt, and Spark practice, plus model deployment, model registry, and model monitoring.
  - `infrastructure-and-orchestration` (with `references/iac-and-cluster-practices.md`) for infrastructure as code including Terraform, and for Kubernetes workloads, networking, and rollout.
- Expanded `evals/scenarios.md` from 42 to 54 scenarios (`S43`–`S54`) covering the four new skills and their boundaries with existing skills.

### Changed
- README now documents 19 skills, adds an outline and example requests for every skill, and records that platform technology names may appear in `skills/` while AI-client branding remains excluded.
- Cross-routing hints updated in `engineering-workflow`, `change-review`, `debugging-and-incidents`, `database-and-pipelines`, `data-ai-graph`, `devops-and-operations`, and `full-stack-audit` reference lenses.
- Redrafted the four new skills after comparing them with the Agent Skills specification and public skill or practice sources. Descriptions now include user-intent triggers; references gained commit hygiene, grain and contract rules, platform gotchas, Terraform import/test practice, and Kubernetes probe and rollback limits. Sources and the resulting edits are listed in `docs/research-v1.3.0.md`.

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
