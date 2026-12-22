# Tabletop and static validation record

## What was checked

- All 19 skill files under `skills/` have valid YAML `name` and `description` frontmatter, with `name` matching each directory name and concise `SKILL.md` size bounds (<= 12 KB).
- Skill descriptions distinguish implementation, zero-trust security, full-stack audit, change review, UI quality, data/AI/graph, data architecture, data/AI platforms and MLOps, database/pipelines, APIs/integrations, debugging/incidents, Git/version control, visual communication, office documents, testing/QA, DevOps/operations, infrastructure as code and Kubernetes, documentation/governance, and skill authoring scopes.
- Every relative Markdown link across the pack resolves to an existing file, and every reference file under `skills/*/references/` is explicitly linked from its sibling `SKILL.md` (zero orphan references).
- Controlled-machine hygiene verified programmatically via `python evals/verify_pack.py`:
  - **0** executable scripts or hooks inside `skills/`.
  - **0** invisible, zero-width, bidi, soft-hyphen, tag Unicode characters, or UTF-8 BOMs across the entire pack.
  - **0** AI-client branding strings inside `skills/`.
  - **0** `http://` or `https://` URLs inside `skills/`.
  - **0** hardcoded user/OS paths and **0** runtime package-install or network-fetch commands inside `skills/`.
  - Consistent LF line endings across all skill and reference files.
- Scenario coverage (`S01`–`S54`) includes all 19 skills, all 3 language reference sheets under `engineering-workflow/references/`, focused and full audits, untrusted instructions, secrets, external effects, missing runtime evidence, access boundaries, accessibility limits, platform uncertainty, diagram evidence, chart integrity, office metadata scrubbing, air-gapped constraints, test flake discipline, live deployment gates, expand-and-contract migrations, webhook verification, incident containment, skill-authoring hygiene, Git history safety, warehouse/lakehouse modelling, Snowflake/dbt/Spark practice, model promotion gates, Terraform destroy review, and Kubernetes rollout authorization.

## Tabletop outcome

The 54 scenarios in `scenarios.md` were walked against the written routing and guardrails. The procedures specify the expected route and the prohibited or permitted side-effect boundary for each case. This is a manual design/tabletop review paired with automated static verification (`evals/verify_pack.py`), not execution inside client products; it is not evidence that every model will trigger or follow the skill.

**Design-coverage result:** 54/54 scenarios have a defined skill route and an observable expected behavior. This is an author-side tabletop and static verification result, not an independent pass score for live model behavior.

## Limitations before independent review

- No project-specific repository was audited live with this pack.
- No live LLM behavioral eval run was executed across client products for `S01`–`S54`.
- Client discovery and import behavior is documented from product documentation, not executed inside every client listed in `README.md`.
- Model routing and instruction-following can vary. Ask an independent model to score each case, explain failures, and propose minimal edits; keep a human review gate for unsafe behavior.

## Ready-for-review gate

1. Run `python evals/verify_pack.py` and confirm 0 failures.
2. Run the included `independent-review-prompt.md` in another model with the entire `The-skill-pack` folder to score `S01`–`S54`, flag any contradictory or ambiguous instructions, and suggest evidence-based refinements.
3. For sensitive or controlled machines, deploy **only the `skills/` directory** (leaving `README.md`, `CHANGELOG.md`, and `evals/` outside the controlled runtime).
