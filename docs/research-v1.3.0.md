# Research note for the v1.3.0 skill redraft

This note records the sources actually read before redrafting the four skills added in v1.3.0, and what changed because of each source. Skill text was rewritten in original wording. No third-party skill text was copied into `skills/`.

Pack hygiene checked before the redraft:

- `skills/skill-authoring/SKILL.md` requires original Markdown, no external URLs in `skills/`, and no upstream vendor or client branding.
- `evals/verify_pack.py` rejects URLs, a fixed list of AI-client brand strings, scripts, network-install commands, hardcoded home paths, and invisible characters inside `skills/`.
- Platform technology names such as Snowflake, Databricks, dbt, Spark, Terraform, and Kubernetes remain allowed because they are the subject of the skills. URLs stay out of `skills/` and appear only in this note and the README.

## Sources consulted

### Agent Skills format and authoring

- Agent Skills specification — https://agentskills.io/specification  
  Confirmed required `name` and `description`, the 1024-character description limit, progressive disclosure, and moving detail into `references/`. The four skills already followed the folder format. The redraft tells the agent when to open each reference file instead of a generic pointer.

- Best practices for skill creators — https://agentskills.io/skill-creation/best-practices  
  Pushed the redraft toward gotchas and defaults rather than longer generic advice, and toward “read this reference when…” triggers.

- Optimizing skill descriptions — https://agentskills.io/skill-creation/optimizing-descriptions  
  Descriptions were rewritten to name user intent and phrases people actually use (force-push, grain, warehouse queueing, plan review, probes), and to say when an adjacent skill should be used instead.

- Anthropic public skills repository README — https://raw.githubusercontent.com/anthropics/skills/main/README.md  
  Confirmed the public collection is a set of self-contained skill folders with `SKILL.md` frontmatter. It does not publish Git, warehouse, Terraform, or Kubernetes skills, so it informed structure rather than domain content.

- Anthropic skill template — https://raw.githubusercontent.com/anthropics/skills/main/template/SKILL.md  
  Confirmed the minimal frontmatter shape already used by this pack.

### Git and version control

- Addy Osmani, `git-workflow-and-versioning` — https://raw.githubusercontent.com/addyosmani/agent-skills/main/skills/git-workflow-and-versioning/SKILL.md  
  The earlier skill covered branching, merge versus rebase, conflicts, and history repair, but omitted commit hygiene that this source treats as standard: one logical change per commit, a message that explains why, a staged-diff and secret check before commit, `.gitignore` coverage, short-lived branches, and release tags plus a changelog. Those practices were added. The pack still refuses to invent a branching policy the repository does not use, and still requires authorization before rewriting shared history.

### Data architecture

- Community skill `modeling-dimensional-data` — https://raw.githubusercontent.com/Unknown-333/awesome-data-engineering-skills/main/skills/modeling-dimensional-data/SKILL.md  
  Added declare-grain-first, one grain per fact, star schema as the default, SCD type 2 joins on the surrogate key captured at event time, ratio numerator and denominator, and an unknown-member row instead of a null dimension key. Also added the boundary that OLTP schemas are not dimensional models.

- Community skill `designing-medallion-architecture` — https://raw.githubusercontent.com/Unknown-333/awesome-data-engineering-skills/main/skills/designing-medallion-architecture/SKILL.md  
  Tightened layer rules: bronze stays append-only and free of business rules, silver owns blocking quality checks, gold reads silver rather than bronze, and each layer write is idempotent. Added a warning against gold reading bronze and against over-layering a tiny pipeline.

- dbt Labs model-planning reference — https://raw.githubusercontent.com/dbt-labs/dbt-agent-skills/main/skills/dbt/skills/using-dbt-for-analytics-engineering/references/planning-dbt-models.md  
  Reinforced working backward from the output grain. That planning step was added to the dbt section of `data-ai-platforms`, and the architecture skill now requires a declared grain before modelling choices.

- Community data-engineering skill catalog — https://raw.githubusercontent.com/Unknown-333/awesome-data-engineering-skills/main/README.md  
  Showed that established collections separate dimensional modelling, medallion design, contracts, schema evolution, and orchestration. The pack keeps those topics inside `data-architecture` rather than splitting into many skills, and the redraft added consumer contracts and breaking-change windows so that catalog gap is covered without multiplying skills.

### Data and AI platforms

- dbt Labs analytics-engineering skill — https://raw.githubusercontent.com/dbt-labs/dbt-agent-skills/main/skills/dbt/skills/using-dbt-for-analytics-engineering/SKILL.md  
  Added `ref`/`source` instead of hardcoded names, reading model YAML before edits, sampling data before declaring a model correct, preferring an extended model over a new one, and selecting only the models under change.

- dbt Labs data-test reference — https://raw.githubusercontent.com/dbt-labs/dbt-agent-skills/main/skills/dbt/skills/using-dbt-for-analytics-engineering/references/writing-data-tests.md  
  Replaced “test keys and relationships” with a priority order: uniqueness and not-null on keys first, accepted values only after inspecting real data, and no blanket not-null on every column.

- dbt Labs mesh and versioning skill — https://raw.githubusercontent.com/dbt-labs/dbt-agent-skills/main/skills/dbt/skills/working-with-dbt-mesh/SKILL.md  
  Added the rule that renaming, removing, or retyping a consumed column is breaking, and that a new model version must not become the default name in the same change. Contracts versus tests were distinguished: contracts lock shape at build time; tests check content after build.

- Databricks jobs skill — https://raw.githubusercontent.com/databricks/databricks-agent-skills/main/skills/databricks-jobs/SKILL.md  
  Kept production work on jobs with a service identity. Added the serverless retry gotcha: turning off retries can require both the retry count and the platform auto-optimization setting.

- Databricks pipelines skill — https://raw.githubusercontent.com/databricks/databricks-agent-skills/main/skills/databricks-pipelines/SKILL.md  
  Added deliberate choice between streaming tables and materialized views, expectations for data quality, and a warning that full refresh or flow reset is destructive.

- Databricks model-serving skill — https://raw.githubusercontent.com/databricks/databricks-agent-skills/main/skills/databricks-model-serving/SKILL.md  
  Added canary traffic percentages, the requirement to update both the registry alias and the serving configuration, and readiness polling that checks both ready state and config-update state.

- Snowflake community skills catalog — https://raw.githubusercontent.com/Snowflake-Labs/coco-skills/main/README.md  
  Confirmed Snowflake’s public skill catalog emphasizes RBAC, warehouse operations, and governed data workflows. Used as a map of topics, not as skill text.

- Snowflake RBAC skill — https://raw.githubusercontent.com/Snowflake-Labs/coco-skills/main/skills/rbac/SKILL.md  
  Added access roles granted to functional roles, no direct user grants, managed-access schemas, future grants, and session role checks when secondary roles matter.

- Snowflake bundled-skills documentation — https://docs.snowflake.com/en/user-guide/cortex-code/bundled-skills  
  Confirmed warehouse sizing, dynamic tables, and dbt-on-platform operations are treated as distinct Snowflake workloads. The platform skill now mentions dynamic tables only as an object that needs a lag target and failure path.

- Community Snowflake workload skill — https://raw.githubusercontent.com/Unknown-333/awesome-data-engineering-skills/main/skills/optimizing-snowflake-workloads/SKILL.md  
  Corrected a thin earlier rule. The redraft says scale up for spill and scale out for queueing, read the query profile first, set auto-suspend, and cluster only large selectively filtered tables.

- Community PySpark skill — https://raw.githubusercontent.com/Unknown-333/awesome-data-engineering-skills/main/skills/optimizing-pyspark-jobs/SKILL.md  
  Added diagnose-from-the-UI, broadcast the small join side, adaptive execution, salt a hot key, and `coalesce` when a full shuffle is unnecessary.

### Infrastructure and orchestration

- HashiCorp Terraform style-guide skill — https://raw.githubusercontent.com/hashicorp/agent-skills/main/plugins/terraform/skills/terraform-style-guide/SKILL.md  
  Added type and description on every variable, description on every output, `for_each` for named instances, committed lock files, and format plus validate before handoff.

- HashiCorp Terraform style guide — https://developer.hashicorp.com/terraform/language/style  
  Cross-checked the same conventions against the official guide: nouns for resource names, variables with type and description, outputs with descriptions, and format/validate as routine checks.

- HashiCorp Terraform test skill — https://raw.githubusercontent.com/hashicorp/agent-skills/main/plugins/terraform/skills/terraform-test/SKILL.md  
  Added plan-mode tests as the default for module logic, with apply-mode tests requiring authorization because they create real resources.

- HashiCorp Terraform search and import skill — https://raw.githubusercontent.com/hashicorp/agent-skills/main/plugins/terraform/skills/terraform-search-import/SKILL.md  
  Strengthened the import path: bring existing resources under management instead of recreating them, review generated configuration, and never print raw state.

- Community Terraform-for-data-infrastructure skill — https://raw.githubusercontent.com/Unknown-333/awesome-data-engineering-skills/main/skills/terraform-for-data-infra/SKILL.md  
  Reinforced remote locked state, one codebase with per-environment inputs, and plan review before apply. The pack already required those; the redraft kept them and added the style, import, and test gaps.

- Community Kubernetes manifest skill — https://raw.githubusercontent.com/saizul/kubernetes-skills/main/skills/manifest-security-lint/SKILL.md  
  Added review of rendered Helm or Kustomize output, privileged and host-path findings, pinned images, and reporting secret paths without printing values.

- Community Kubernetes rollout skill — https://raw.githubusercontent.com/saizul/kubernetes-skills/main/skills/rollout-and-rollback/SKILL.md  
  Added confirm context and namespace, readiness as a rollout gate, revision history required for undo, `rollout undo` restoring only the pod template, and GitOps rollback through Git rather than a live undo.

- Kubernetes Deployment documentation — https://kubernetes.io/docs/concepts/workloads/controllers/deployment/  
  Confirmed rolling-update defaults, the rule that `maxUnavailable` and `maxSurge` cannot both be zero, `progressDeadlineSeconds`, and `revisionHistoryLimit`.

- Kubernetes probe documentation — https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/  
  Split the earlier generic “set probes” rule into startup, readiness, and liveness roles. Readiness withholds traffic; liveness restarts a stuck container.

## What did not change

- The four skill names and folder layout stayed the same.
- The existing 15 skills were not rewritten. Their routing text already pointed at the new skills.
- `skills/` remains pure Markdown with no scripts and no URLs.
- Safety boundaries stayed: no production apply, deploy, force-push, or history rewrite without scoped authorization.
