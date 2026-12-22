---
name: database-and-pipelines
description: Design, modify, or review relational/analytical schemas, zero-downtime migrations, query tuning, transactions, and idempotent ETL/ELT or backfill pipelines. Use when SQL performance, migration safety, incremental loads, or data quality contracts are central. For warehouse or lakehouse modelling, medallion layers, data vault, or orchestration design use data-architecture; for Snowflake, Databricks, dbt, Spark, or MLOps use data-ai-platforms; for RAG, agents, or knowledge graphs use data-ai-graph; for security threat modeling also use zero-trust-engineering.
---

# Database and Data Pipelines

Keep schemas evolvable, migrations reversible, queries bounded, and batch or streaming pipelines idempotent and auditable. For warehouse or lakehouse layering, dimensional models, data vault, or platform-wide orchestration design, use `data-architecture`. For Snowflake, Databricks, dbt, Spark, or model lifecycle work, use `data-ai-platforms`.

## 1. Establish data and concurrency boundaries

1. Identify the database engine, workload profile (OLTP, analytical, or mixed), table sizes, traffic patterns, and recovery objectives.
2. Classify data sensitivity (public, internal, confidential, personal, financial) and tenant ownership before designing tables, indexes, or extracts.
3. Inspect existing migrations, constraints, and downstream consumers before changing any column, type, or contract.

## 2. Schema design and safe migrations

- Enforce critical invariants in the database (primary keys, foreign keys, unique constraints, non-null checks) rather than relying solely on application code.
- Use **expand-and-contract** for live schema changes: add nullable columns or new structures first, deploy dual-read/dual-write code, backfill in bounded batches, validate, and drop legacy columns only after readers have cut over.
- Avoid long-held exclusive table locks on large tables (prefer concurrent/online index creation, lock timeouts, and statement timeouts where supported).
- Make every migration idempotent or strictly versioned with an explicit rollback or forward-fix plan. Never execute migrations against production or shared environments without explicit scoped authorization.

## 3. Query performance and transaction discipline

- Inspect execution plans before guessing at optimizations; eliminate unnecessary full-table scans, N+1 query loops, unbounded result sets, and non-sargable predicates on indexed columns.
- Keep transactions as short as possible and never hold an open database transaction across external network calls or user waits.
- Choose isolation levels intentionally; guard against lost updates, phantom reads, and deadlocks (consistent lock ordering, optimistic versioning, or bounded retries on serialization failures).

## 4. Idempotent pipelines, backfills, and data quality

- Design every ETL/ELT stage and backfill to be safely re-runnable (deterministic partitioning, upsert/merge semantics, explicit watermarks, and atomic swap or staging tables).
- Enforce explicit schema and quality contracts at pipeline boundaries: row counts, null/uniqueness checks, freshness SLAs, and quarantine paths for malformed records.
- Propagate deletion, retention, and tenant-isolation rules into derived tables, snapshots, and warehouse exports.

## 5. Verification and handoff

Report schema or pipeline changes, lock/downtime risk, exact local query or migration checks executed, backfill and rollback steps, and any runtime/production statistics not observable from source alone.
