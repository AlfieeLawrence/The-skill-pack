---
name: data-architecture
description: Design or review warehouse and lakehouse architecture, dimensional modelling, medallion layers, data vault, orchestration design, and analytical platform choices. Use when the question is how analytical data is structured, layered, historized, or scheduled across a platform. For table-level schema, migrations, SQL tuning, or a single ETL/ELT job use database-and-pipelines; for RAG, agents, or knowledge graphs use data-ai-graph; for Snowflake, Databricks, dbt, Spark, or model-lifecycle implementation use data-ai-platforms.
---

# Data Architecture

Choose structures, layers, historization, and orchestration that match the questions the business asks and the change rate of the sources. Keep one clear serving contract for consumers.

## 1. Establish the analytical problem

1. Identify consumers (reporting, finance, operations, data science, reverse ETL), latency needs, grain of the questions, and recovery objectives.
2. Inventory sources, ownership, change frequency, late-arriving data, and deletion or retention rules.
3. Separate operational stores (current state, transactions) from analytical stores (history, conformed metrics, snapshots). Do not force one model to serve both without an explicit trade-off.

## 2. Choose a modelling approach

- **Dimensional modelling:** use when consumers need stable facts and conformed dimensions, slowly changing attributes, and understandable star or snowflake schemas for reporting. Declare grain, additive versus semi-additive measures, and surrogate keys.
- **Medallion layers:** use when raw ingest, cleaned conformed data, and consumption-ready products must be staged with increasing quality. Bronze (or raw) keeps source fidelity; silver (or cleaned) applies types, keys, and deduplication; gold (or curated) publishes consumer contracts.
- **Data vault:** use when many sources, auditability, and insert-only historization dominate. Hubs hold business keys, links hold relationships, satellites hold descriptive history. Load raw vault first; derive business vault or marts for consumers.
- Combine approaches when useful (for example vault or medallion upstream, dimensional marts downstream). Name the source of truth at each hop.

See `references/modelling-and-layers.md` for grain, SCD, and layer contracts.

## 3. Warehouse, lakehouse, and platform choice

- Prefer a warehouse when governed SQL, workload isolation, and mature access control are the main needs.
- Prefer a lakehouse when large files, mixed SQL and data-science workloads, and open table formats matter, with a catalog and table transactions still required.
- Choose platforms from workload, skills, governance, cost, and existing estate—not from novelty. Record the decision, alternatives, and exit path.
- Keep environment separation (development, test, production) and promotion of the same transformation code through those environments.

See `references/orchestration-and-platform-choice.md` for orchestration shape and platform-fit questions.

## 4. Orchestration design

- Model pipelines as a directed graph of datasets or tasks with explicit dependencies, not as a hidden chain of clock times.
- Make each task idempotent, partitioned, and safely re-runnable. Define watermarks, late-data windows, and backfill procedure.
- Separate ingest, transform, quality gates, and publish. Fail the publish step when quality contracts fail; quarantine bad records instead of silently dropping them.
- Bound concurrency, retries, and fan-out. Alert on freshness, volume, and schema drift, not only on task failure.
- Never run production backfills, drop analytical objects, or change shared orchestration state without explicit scoped authorization.

## 5. Handoff

Report the chosen model and why, grain and layer contracts, historization rules, orchestration graph, platform-fit rationale, consumer-facing contracts, and any production or catalog actions that still need approval.
