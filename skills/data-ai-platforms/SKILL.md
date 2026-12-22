---
name: data-ai-platforms
description: Design, implement, or review Snowflake, Databricks, dbt, and Spark workloads, plus MLOps practices such as model deployment, model registry, canary traffic, and model monitoring. Use when warehouse sizing, role grants, lakehouse jobs, dbt models or tests, Spark skew, model promotion, or serving readiness is central, even if the user names only one of those platforms. For warehouse or lakehouse modelling and orchestration design use data-architecture; for generic schema, migration, or ETL contracts use database-and-pipelines; for RAG, agents, or retrieval quality use data-ai-graph.
---

# Data and AI Platforms

Implement analytical and model workloads on the platform the repository already uses. Keep compute bounded, transformations testable, environments isolated, and model versions traceable from training data to production predictions.

## 1. Establish platform and environment facts

1. Identify the platform in use (Snowflake, Databricks, dbt, Spark, or a combination), the environments, catalogs or databases, and how code is promoted.
2. Inspect existing warehouses or clusters, roles, jobs, projects, and deployment definitions before proposing new objects.
3. Classify data sensitivity and tenant scope. Do not copy production data into a lower environment without an approved masking or subsetting rule.
4. Never create, resize, or drop production warehouses, clusters, jobs, schemas, or model endpoints without explicit scoped authorization.

## 2. Snowflake, Databricks, dbt, and Spark

- **Snowflake:** read query evidence before resizing. Scale up when a heavy query spills; scale out when concurrent queries queue. Set auto-suspend. Separate load, transform, and consume warehouses when contention matters. Grant object rights to access roles, then grant those roles to people or jobs; do not grant privileges directly to users. Include future grants so new objects do not silently lose access.
- **Databricks:** keep notebooks and jobs reproducible (pinned runtime, declared libraries, no hidden cluster state). Production work runs as jobs with a service identity, not as a personal interactive notebook. Store durable tables in the catalog with explicit schemas. Treat a full refresh or pipeline reset as a destructive action that needs authorization.
- **dbt:** plan the output grain before writing SQL. Use `ref` and `source`, not hardcoded relation names. Read existing model descriptions before changing a column. Prefer extending a model over adding a new one unless grain or reuse requires a new model. Put uniqueness and not-null tests on keys; do not test every column. A rename, removal, or type change on a consumed model is breaking: version it or keep the old shape until consumers move. Select the models under change; do not run the whole project unless asked.
- **Spark:** diagnose from the job UI or plan. Broadcast a small join side, handle skew, and let adaptive execution coalesce partitions when it is available. Prefer built-in functions over row-wise Python UDFs. Never collect a large dataset to the driver. Write idempotent outputs by partition overwrite or merge.

Read `references/platform-practices.md` for the platform-specific review checks that match the repository.

## 3. Model deployment, registry, and monitoring

- Register every candidate model with training data version, code revision, metrics, input signature, and owner. Promote by stage or alias; do not overwrite a production alias without a recorded evaluation.
- A zero-downtime version swap updates both the registry alias and the serving endpoint or batch job. Changing only one of them leaves traffic on the old version or points the alias at a version that is not served.
- For a canary, route a declared traffic percentage to the new version and keep the previous version available for rollback.
- Do not send traffic until the endpoint is ready and the current config update has finished. A ready flag alone can still mean the old version is serving.
- Monitor input drift, prediction drift, latency, error rate, and a delayed ground-truth metric where labels arrive later.
- Keep feature computation consistent between training and serving. A training-only feature is a production defect.
- Do not send restricted data to an unapproved model endpoint. Pair with `zero-trust-engineering` when identity, tenancy, or provider boundaries are in scope.

Read `references/mlops-lifecycle.md` when registering, promoting, serving, or monitoring a model.

## 4. Verification and handoff

Verify with local or authorized non-production runs: sample the input and output data, run focused dbt tests, inspect Spark plans on bounded samples, and evaluate models on approved data. Report objects changed, environment, cost or concurrency risk, promotion path, rollback, monitoring signals, and any live-platform action still requiring approval.
