# Platform Practices: Snowflake, Databricks, dbt, and Spark

Original review checks for the four platforms. Apply only the sections that match the repository.

## Snowflake

- Use separate roles for load, transform, and read. Grant the minimum objects each role needs.
- Set warehouse auto-suspend and a sensible size. Investigate spilling and queuing before scaling up.
- Prefer `COPY` or staged loads with explicit file formats and error limits over row-by-row inserts.
- Use streams and tasks only with a documented consumption and failure path; do not leave tasks running in unused environments.
- Time travel and fail-safe are recovery tools, not a substitute for tested restore procedures.
- Mask or restrict sensitive columns with platform policies where required; verify the policy applies to the roles that actually query.
- Clones are cheap copies for isolated work; they still inherit sensitive data and must follow the same access rules.

## Databricks

- Production work runs as jobs or workflows with a service identity, not as a personal interactive notebook.
- Pin the runtime and library set. Avoid installing packages at job start unless the environment is approved for that pattern.
- Use the catalog and schema hierarchy to separate environments. Do not write production tables from a development workspace without a promotion path.
- Delta or equivalent table transactions: declare keys, use merge for upserts, and vacuum or retain history according to recovery needs.
- Cluster policies should cap size, enforce tags, and prevent unrestricted public network settings when policy requires isolation.
- Notebook output is not a production interface. Publish tables, jobs, or APIs with contracts.

## dbt

- Sources declare the landing tables; staging models rename, type, and lightly clean; marts publish consumer grain.
- Every model has a description of grain. Primary keys have uniqueness and not-null tests. Relationships that the business relies on have relationship tests.
- Incremental models state the unique key, the incremental predicate, and how late-arriving rows are handled. Full refresh is a deliberate operation, not a surprise.
- Snapshots record SCD history when the source overwrites. Document the strategy and the unique key.
- Do not run production `dbt` jobs that drop or rebuild large objects without authorization.
- Keep macros small and tested. Avoid environment-specific logic hidden in undocumented conditionals.

## Spark

- Read the physical plan or UI evidence when a job is slow; do not guess.
- Repartition or bucket to the join key when a shuffle dominates. Filter early. Avoid exploding nested data without a bound.
- Prefer DataFrame or SQL built-ins. A Python UDF is a last resort and must be justified.
- Never `collect` a large dataset to the driver. Write results to storage.
- Cache only when reuse is proven and memory is bounded. Unpersist when done.
- Write outputs idempotently: overwrite the target partition or merge on a key. A retry must not duplicate rows.
- Handle skew: detect hot keys, salt or isolate them, and verify the fix with the same data shape.
