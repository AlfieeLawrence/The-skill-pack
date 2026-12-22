---
name: data-ai-platforms
description: Design, implement, or review Snowflake, Databricks, dbt, and Spark workloads, plus MLOps practices such as model deployment, model registry, and model monitoring. Use when platform-specific warehouse, lakehouse, transformation, distributed compute, or model-lifecycle work is central. For warehouse or lakehouse modelling and orchestration design use data-architecture; for generic schema, migration, or ETL contracts use database-and-pipelines; for RAG, agents, or retrieval quality use data-ai-graph.
---

# Data and AI Platforms

Implement analytical and model workloads on the platform the repository already uses. Keep compute bounded, transformations testable, environments isolated, and model versions traceable from training data to production predictions.

## 1. Establish platform and environment facts

1. Identify the platform in use (Snowflake, Databricks, dbt, Spark, or a combination), the environments, catalogs or databases, and how code is promoted.
2. Inspect existing warehouses or clusters, roles, jobs, projects, and deployment definitions before proposing new objects.
3. Classify data sensitivity and tenant scope. Do not copy production data into a lower environment without an approved masking or subsetting rule.
4. Never create, resize, or drop production warehouses, clusters, jobs, schemas, or model endpoints without explicit scoped authorization.

## 2. Snowflake, Databricks, dbt, and Spark

- **Snowflake:** size and auto-suspend warehouses to the workload; separate load, transform, and consume warehouses when contention matters; use roles and grants rather than shared owner credentials; prefer set-based SQL, clustering keys only with evidence, and zero-copy clones for isolated experiments when policy allows.
- **Databricks:** keep notebooks and jobs reproducible (pinned runtime, declared libraries, no hidden cluster state); use jobs or workflows for production rather than interactive runs; store durable tables in the lakehouse catalog with explicit schemas; separate interactive and job compute.
- **dbt:** one model, one grain, declared sources, tests on keys and relationships, and incremental models with a documented unique key and late-data rule. Keep staging, intermediate, and mart layers aligned with the architecture skill. Do not put business logic only in a BI tool.
- **Spark:** partition for the join and aggregation shape; avoid accidental wide shuffles and unbounded `collect` to the driver; prefer built-in functions over row-wise Python UDFs; write idempotent outputs by partition overwrite or merge.

See `references/platform-practices.md` for platform-specific review checks.

## 3. Model deployment, registry, and monitoring

- Register every candidate model with training data version, code revision, metrics, and owner. Promote by stage or alias; do not overwrite a production alias without a recorded evaluation.
- Deploy through a declared endpoint or batch scoring job with input schema, timeout, and rollback to the previous registered version.
- Monitor input drift, prediction drift, latency, error rate, and a delayed ground-truth metric where labels arrive later. Alert on contract breakage, not only on infrastructure failure.
- Keep feature computation consistent between training and serving. A training-only feature is a production defect.
- Do not send restricted data to an unapproved model endpoint. Pair with `zero-trust-engineering` when identity, tenancy, or provider boundaries are in scope.

See `references/mlops-lifecycle.md` for registry, deployment, and monitoring gates.

## 4. Verification and handoff

Verify with local or authorized non-production runs: dbt tests, Spark job plans or bounded samples, warehouse query history only when authorized, and model evaluation on approved data. Report objects changed, environment, cost or concurrency risk, promotion path, rollback, monitoring signals, and any live-platform action still requiring approval.
