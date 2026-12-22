---
name: data-architecture
description: Design or review warehouse and lakehouse architecture, dimensional modelling, star schemas, medallion layers, data vault, data contracts, orchestration design, and analytical platform choices. Use when the question is grain, facts versus dimensions, slowly changing history, bronze/silver/gold layers, insert-only historization, consumer contracts, or how analytical data is scheduled, even if the user does not say architecture. For table-level schema, migrations, SQL tuning, or a single ETL/ELT job use database-and-pipelines; for RAG, agents, or knowledge graphs use data-ai-graph; for Snowflake, Databricks, dbt, Spark, or model-lifecycle implementation use data-ai-platforms.
---

# Data Architecture

Choose structures, layers, historization, and orchestration that match the questions the business asks and the change rate of the sources. Keep one clear serving contract for consumers.

## 1. Establish the analytical problem

1. Identify consumers (reporting, finance, operations, data science, reverse ETL), latency needs, grain of the questions, and recovery objectives.
2. Inventory sources, ownership, change frequency, late-arriving data, and deletion or retention rules.
3. Separate operational stores (current state, transactions) from analytical stores (history, conformed metrics, snapshots). Do not force one model to serve both without an explicit trade-off.
4. Do not use a dimensional warehouse model for an OLTP application schema; normalize operational stores and publish an analytical contract separately.

## 2. Choose a modelling approach

- **Dimensional modelling:** declare grain first, in one sentence. One fact table has one grain. Prefer a star schema by default. Use surrogate keys; join facts to the dimension version that was current at event time. Store ratio numerators and denominators; do not store a ratio as if it were additive. Use an unknown-member row rather than a null dimension key.
- **Medallion layers:** bronze captures source-faithful, append-only data with ingest metadata and no business rules. Silver conforms, types, deduplicates, and applies blocking quality checks. Gold publishes consumer products and should read silver, not bronze. Each layer write is idempotent so a replay is safe. Scale the number of layers to the importance of the data; a tiny pipeline does not need ceremony.
- **Data vault:** use when many sources, auditability, and insert-only historization dominate. Hubs hold business keys, links hold relationships, satellites hold descriptive history. Load raw vault first; derive marts for consumers.
- Combine approaches when useful. Name the source of truth at each hop.
- A consumer-facing model needs a contract: grain, keys, column meaning, freshness, and what counts as a breaking change. Additive columns are usually compatible; rename, removal, or type change is breaking and needs a migration window.

Read `references/modelling-and-layers.md` when declaring grain, choosing SCD behavior, assigning layer responsibilities, or defining a consumer contract.

## 3. Warehouse, lakehouse, and platform choice

- Prefer a warehouse when governed SQL, workload isolation, and mature access control are the main needs.
- Prefer a lakehouse when large files, mixed SQL and data-science workloads, and open table formats matter, with a catalog and table transactions still required.
- Choose platforms from workload, skills, governance, cost, and existing estate. Record the decision, alternatives, and exit path.
- Keep environment separation and promotion of the same transformation code through those environments.

Read `references/orchestration-and-platform-choice.md` when designing the dependency graph, backfill rules, or warehouse-versus-lakehouse fit.

## 4. Orchestration design

- Model pipelines as a directed graph of datasets or tasks with explicit dependencies. Prefer data-aware triggers when sources arrive irregularly.
- Make each task idempotent, partitioned, and safely re-runnable. Define watermarks, late-data windows, and backfill procedure.
- Separate ingest, transform, quality gates, and publish. Fail the publish step when quality contracts fail; quarantine bad records instead of silently dropping them.
- Bound concurrency, retries, and fan-out. Alert on freshness, volume, and schema drift, not only on task failure.
- Never run production backfills, drop analytical objects, or change shared orchestration state without explicit scoped authorization.

## 5. Handoff

Report the chosen model and why, grain and layer contracts, historization rules, consumer contracts, orchestration graph, platform-fit rationale, and any production or catalog actions that still need approval.
