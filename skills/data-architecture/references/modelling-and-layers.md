# Modelling and Layer Contracts

Use this sheet when choosing or reviewing dimensional, medallion, or data-vault designs.

## Dimensional modelling

- Choose the business process first (orders, payments, sessions). Prefer one star per process.
- State the grain of every fact table in one sentence (for example: one row per order line). Every fact column must be true at that grain. Never mix grains in one fact table. Enforce the grain with a uniqueness check.
- Prefer a star schema: denormalized dimensions and fewer joins. Snowflake a dimension only when it is large and shared, and accept the extra joins.
- Fact types: transaction (one row per event), periodic snapshot (one row per entity per period), accumulating snapshot (one row per process instance, updated as it progresses).
- Prefer surrogate keys in dimensions; keep natural keys as attributes for lineage and reconciliation.
- Classify measures as additive, semi-additive (balances, inventory), or non-additive (ratios, percentages). Store numerator and denominator; compute the ratio at query time. Do not sum non-additive measures.
- Document slowly changing dimension behavior per attribute group:
  - Type 1: overwrite; use for corrections when history does not matter.
  - Type 2: new row with validity dates and a current flag; default when history matters.
  - Type 3: prior-value column; keeps only the previous value.
- Join facts to the dimension version that was current at the event time, using the surrogate key captured at load time, not the natural key.
- Use a dedicated unknown-member row instead of a null dimension foreign key so joins and counts stay stable.
- Conform dimensions that multiple facts share (date, customer, product) so metrics can be compared.
- Keep degenerate dimensions (order number) on the fact when they have no descriptive attributes worth a table.

## Medallion layers

| Layer | Purpose | Write mode | Quality gate | Must not |
|---|---|---|---|---|
| Raw / bronze | Durable source-faithful landing | Append, with source, ingest time, and file or offset metadata | Schema capture only | Business metrics, silent drops, or business rules |
| Cleaned / silver | Conformed, typed, keyed, deduplicated entities | Merge or overwrite by key | Blocking checks | Consumer-specific aggregations |
| Curated / gold | Published products for a named consumer | Overwrite by partition or published contract | Business-rule checks | Unvalidated source quirks, or a direct read of bronze |

- Bronze is the replay source. Fixing a silver or gold defect should re-derive from bronze, not re-pull the source, unless bronze itself is wrong.
- Each layer has an owner and a freshness target.
- Reprocessing raw into cleaned must be deterministic. Do not make gold the only copy of a correction.
- Propagate deletes, retention, and tenant boundaries into every layer that stores personal or confidential data.
- Do not add layers that the data volume and consumer risk do not justify.

## Data vault

- **Hub:** business key, load timestamp, record source. No descriptive attributes.
- **Link:** relationship between hubs, with its own load metadata. Do not hide a changing relationship only inside a satellite.
- **Satellite:** descriptive attributes and history for one hub or link, split by rate of change or source when that reduces churn.
- Load insert-only. Corrections are new rows with lineage, not silent updates, unless a documented exception exists.
- Build marts or dimensional views for consumers. Do not ask reporting tools to join raw vault tables ad hoc without a published contract.

## Consumer contracts and breaking changes

- Publish grain, keys, column meanings, freshness, and owner for every gold or mart product.
- Additive columns are usually compatible. Renaming, removing, or retyping a column that dashboards, reverse ETL, or other models read is a breaking change.
- Give consumers a migration window: keep the old shape available until they move, then retire it. Do not edit a consumed contract in place and deploy.
- Internal staging models can stay flexible; contracted shapes belong on the consumer boundary.

## Historization and late data

- Define event time versus load time. Late events update the correct business period through a documented merge or restatement, not by rewriting unrelated partitions.
- Snapshot facts need a declared snapshot cadence and a rule for restating a closed period.
- Keep a reconciliation path from gold metrics back to silver keys and bronze source counts.
