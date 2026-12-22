# Platform Practices: Snowflake, Databricks, dbt, and Spark

Original review checks for the four platforms. Apply only the sections that match the repository.

## Snowflake

- Grant privileges to access roles (read, write, create) and grant those roles to functional roles. Do not grant object privileges directly to users.
- Do not leave object ownership on the account administrator role. Use an admin or domain role.
- Use managed-access schemas when the account relies on a central grant hierarchy, so object owners cannot bypass it.
- Add future grants as well as grants on existing objects. Without future grants, new tables silently lose access.
- When row-access policies must honor more than one active role, check role membership in the session rather than only the current primary role.
- Read the query profile before resizing: partitions scanned versus total, local or remote spill, and the most expensive operator.
- Scale up for a single heavy query that spills. Scale out with additional clusters when queries queue under concurrency. A larger warehouse does not fix a queue.
- Set auto-suspend and auto-resume. An always-on warehouse is a common source of wasted credits.
- Separate warehouses by workload (load, transform, BI, ad hoc) so one job cannot starve another.
- Add clustering only on large tables filtered by a selective column. Reclustering small or low-selectivity tables can cost more than it saves.
- Prefer staged bulk loads with explicit file formats and error limits over row-by-row inserts.
- Use streams, tasks, or dynamic tables only with a documented consumption, lag target, and failure path.
- Time travel and fail-safe are recovery tools, not a substitute for tested restore procedures.
- Mask or restrict sensitive columns with platform policies where required; verify the policy applies to the roles that actually query.
- Clones are cheap copies for isolated work; they still inherit sensitive data and must follow the same access rules.

## Databricks

- Production work runs as jobs or workflows with a service identity, not as a personal interactive notebook.
- Pin the runtime and library set. Avoid installing packages at job start unless the environment is approved for that pattern.
- Use the catalog and schema hierarchy to separate environments. Do not write production tables from a development workspace without a promotion path.
- Choose the dataset shape deliberately: a streaming or incremental source usually lands in a streaming table; a batch aggregate usually lands in a materialized view. Do not convert one into the other in place; create a new dataset and repoint readers.
- Put expectations on datasets that must fail, drop, or warn on bad rows. A pipeline without a quality rule will publish bad data quietly.
- Delta or equivalent table transactions: declare keys, use merge for upserts, and retain history according to recovery needs.
- A full refresh or flow reset can destroy derived state. Use it only with explicit authorization.
- Cluster policies should cap size, enforce tags, and prevent unrestricted public network settings when policy requires isolation.
- Notebook output is not a production interface. Publish tables, jobs, or APIs with contracts.
- Job retries on managed serverless compute may continue unless both the retry count and the platform auto-optimization retry setting are turned off. Confirm both when the user asks to disable retries.

## dbt

- Work backward from the desired output grain before writing SQL. If the output cannot be stated, the model is not ready.
- Use `ref` and `source` rather than hardcoded database, schema, or table names.
- Read the model's YAML description and column descriptions before changing logic. Column names alone do not carry business meaning.
- Sources declare landing tables; staging models rename, type, and lightly clean; marts publish consumer grain.
- Ask why a new model is needed. Extending an existing model is the default when grain stays the same.
- Key tests: uniqueness and not-null on primary keys; relationship tests where the business relies on the join. Add accepted-value tests only after inspecting real values. Do not put not-null on every column.
- Contracts lock column names and types at build time for consumer-facing models. Tests check data content after build. Staging models usually need tests, not contracts.
- Incremental models state the unique key, the incremental predicate, and how late-arriving rows are handled. Full refresh is a deliberate operation, not a surprise.
- A breaking change to a consumed model needs a version or a parallel relation and a migration window. Introducing the new version as the default name in the same change removes that window.
- Sample input and output rows, and check counts, nulls, and key ranges, before declaring a model correct.
- Select the models under change. Running the entire project needs an explicit reason.
- Snapshots record SCD history when the source overwrites. Document the strategy and the unique key.
- Do not run production jobs that drop or rebuild large objects without authorization.
- Keep macros small and tested. Avoid environment-specific logic hidden in undocumented conditionals.

## Spark

- Read the stage view or physical plan when a job is slow. A long tail of task times usually means skew.
- Broadcast the small side of a join when it fits in memory. Repartition to the join key when a shuffle dominates. Filter early.
- Enable adaptive query execution when the runtime supports it, including skew-join handling.
- Salt or isolate a hot key when one value dominates a join or aggregation, then verify with the same data shape.
- Prefer DataFrame or SQL built-ins. A Python UDF is a last resort and must be justified.
- Never `collect` or convert a large dataset to a local frame on the driver. Aggregate first, or write to storage.
- Use `coalesce` to reduce output files when a full shuffle is unnecessary. Many tiny output files are a defect.
- Cache only when reuse is proven and memory is bounded. Unpersist when done.
- Write outputs idempotently: overwrite the target partition or merge on a key. A retry must not duplicate rows.
