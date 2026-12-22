# Orchestration and Platform Choice

Use this sheet when designing schedules, dependency graphs, or choosing an analytical platform class.

## Orchestration shape

- Prefer data-aware scheduling (run when upstream datasets are ready) over purely clock-based chains when sources arrive irregularly.
- Declare inputs, outputs, partition keys, and success criteria for every task.
- Use a single orchestrator graph per product area so retries, backfills, and lineage stay visible.
- Parameterize backfills by partition or business date. A backfill must not double-count published metrics.
- Quality gates sit on the edge before publish: row counts, uniqueness, null thresholds, referential checks, freshness, and accepted-value sets.
- Separate development runs (sampled or isolated schemas) from production schedules.

## Failure and recovery

- Retry only transient failures, with a bound. Poison records go to quarantine with enough context to repair and replay.
- A failed quality gate blocks publish and keeps the previous good consumer table available when the platform supports swap or view indirection.
- Document who may trigger a production backfill and how to confirm the published grain after replay.

## Platform-fit questions

Ask these before recommending a warehouse, lakehouse, or mixed estate:

1. What is the dominant workload: governed SQL reporting, large-scale transformation, data science, streaming, or mixed?
2. What latency is required (daily batch, hourly, near-real-time)?
3. What governance is mandatory: column masking, row access, audit, residency, retention?
4. What skills and existing pipelines already exist? Migration cost is part of the architecture.
5. How will environments be isolated and how will the same code be promoted?
6. What is the exit path if the platform must change (open table formats, SQL portability, exported contracts)?

## Warehouse versus lakehouse

- **Warehouse:** strong SQL governance, workload isolation, and mature sharing controls. Best when most consumers are analysts and BI tools.
- **Lakehouse:** files plus table transactions, catalog, and mixed compute. Best when data science, large raw retention, and SQL must share one copy.
- **Mixed:** land raw in a lake, serve conformed marts in a warehouse, with explicit contracts at the boundary. Avoid two unsynchronized sources of truth.

Do not treat a platform brand as the architecture. Name the layers, contracts, and operating model first; then map them onto the chosen platform in `data-ai-platforms`.
