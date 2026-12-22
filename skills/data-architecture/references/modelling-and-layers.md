# Modelling and Layer Contracts

Use this sheet when choosing or reviewing dimensional, medallion, or data-vault designs.

## Dimensional modelling

- State the grain of every fact table in one sentence (for example: one row per order line per day).
- Prefer surrogate keys in dimensions; keep natural keys as attributes for lineage and reconciliation.
- Classify measures as additive, semi-additive (balances, inventory), or non-additive (ratios). Do not sum non-additive measures.
- Document slowly changing dimension behavior: type 1 overwrite, type 2 new row with validity dates, or type 3 prior-value column. Pick one per attribute group and stick to it.
- Conform dimensions that multiple facts share (date, customer, product) so metrics can be compared.
- Keep degenerate dimensions (order number) on the fact when they have no descriptive attributes worth a table.

## Medallion layers

| Layer | Purpose | Allowed contents | Must not |
|---|---|---|---|
| Raw / bronze | Durable source-faithful landing | Source payloads, ingest metadata, load timestamps | Business metrics or silent drops |
| Cleaned / silver | Conformed, typed, keyed, deduplicated entities | Standard types, quality flags, current and historical keys | Consumer-specific aggregations |
| Curated / gold | Published products for a named consumer | Facts, dimensions, feature tables, metric views | Unvalidated source quirks |

- Each layer has an owner, a freshness target, and a quality gate before the next layer reads it.
- Reprocessing raw into cleaned must be deterministic. Do not make gold the only copy of a correction.
- Propagate deletes, retention, and tenant boundaries into every layer that stores personal or confidential data.

## Data vault

- **Hub:** business key, load timestamp, record source. No descriptive attributes.
- **Link:** relationship between hubs, with its own load metadata. Do not hide a changing relationship only inside a satellite.
- **Satellite:** descriptive attributes and history for one hub or link, split by rate of change or source when that reduces churn.
- Load insert-only. Corrections are new rows with lineage, not silent updates, unless a documented exception exists.
- Build marts or dimensional views for consumers. Do not ask reporting tools to join raw vault tables ad hoc without a published contract.

## Historization and late data

- Define event time versus load time. Late events update the correct business period through a documented merge or restatement, not by rewriting unrelated partitions.
- Snapshot facts need a declared snapshot cadence and a rule for restating a closed period.
- Keep a reconciliation path from gold metrics back to silver keys and bronze source counts.
