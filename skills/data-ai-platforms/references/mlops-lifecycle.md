# Model Deployment, Registry, and Monitoring

Use this sheet when a model moves from experiment to a repeatable production lifecycle.

## Registry record

Every registered version stores:

- model name and version or alias;
- training dataset identifier and time range;
- feature list and training code revision;
- input and output signature;
- evaluation metrics on a held-out or approved set, with the metric definition;
- owner, intended use, and known limitations;
- artifact location and runtime dependencies.

Do not promote a version that cannot be reproduced from the recorded inputs.

## Promotion and deployment

1. Evaluate the candidate against the current production version on the same approved dataset and metric definitions.
2. Record the decision, including any fairness, leakage, or slice checks that policy requires.
3. Deploy to a staging endpoint or batch job first when the platform supports it. Confirm input schema, output schema, timeout, and error behavior.
4. Switch the production alias and the serving configuration together, and only with authorization. Keep the previous version available for rollback.
5. For a canary or A/B route, set explicit traffic percentages and a rollback rule before shifting production traffic.
6. Wait until the endpoint reports ready and the current configuration update has completed. Do not treat a ready flag during an in-progress update as proof that the new version is serving.
7. Batch scoring writes idempotent outputs keyed by entity and scoring time. Online endpoints bound payload size, concurrency, and latency.
8. Scale-to-zero is usually wrong for a production endpoint that must answer immediately.

## Training and serving consistency

- Feature definitions live in one place used by both training and serving, or a documented reconciliation job proves they match.
- If serving looks up features by entity key, confirm the online feature tables are available and synced before creating the endpoint.
- Handle missing features explicitly. Do not silently impute in serving with a rule training never used.
- Log the model version with every prediction used for a business decision.

## Monitoring

| Signal | Why it matters |
|---|---|
| Request or batch volume | Detect silent stoppage |
| Latency and error rate | Detect serving breakage |
| Input schema and range | Detect upstream contract drift |
| Prediction distribution | Detect drift before labels arrive |
| Delayed ground-truth metric | Detect quality loss |
| Slice metrics for important groups | Detect uneven failure |

- Define who is paged and what rollback looks like before the first production deploy.
- Retraining is a pipeline with the same registry gates, not an untracked notebook run.
- Do not log raw personal data or secrets in prediction logs. Redact or hash according to policy.

## Safety boundary

Do not deploy, undeploy, or redirect production traffic without explicit scoped authorization. Do not query production prediction stores or live endpoints unless that action and target are authorized.
