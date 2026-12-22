# Audit lenses

Apply all lenses that exist in the product for a full audit. Mark conditional lenses **not applicable** only after checking the architecture. Focused scans still follow relevant behavior across every layer.

## Product and domain

Check actor goals, roles, primary and edge journeys, business invariants, permissions, state transitions, consequential actions, support/admin paths, empty/error/loading/partial states, data ownership, and recovery. Compare implementation to user-visible requirements and domain source of truth. Surface contradictory or missing rules as questions or risks, not invented requirements.

## Architecture and maintainability

Map boundaries, responsibilities, dependency direction, shared state, coupling, duplication, hidden control flow, plugin/config registration, failure domains, migrations, and deployment assumptions. Look for changes that create inconsistent sources of truth or bypass established policy. Distinguish maintainability cost from exploitable defects.

## Security, identity, and authorization

Trace login/session lifecycle, recovery, MFA where applicable, role and tenant checks, object/field-level authorization, stale/revoked access, service identity, privilege delegation, CSRF/CORS, injection, XSS, SSRF, path traversal, unsafe deserialization, file upload, race/replay, rate/resource limits, error disclosure, security headers, and secrets. Follow each path to the actual operation; a UI check or route guard alone is not proof of authorization.

## Privacy, governance, and legal obligations

Map data classes, purpose, collection, consent/notice where relevant, minimization, sharing, processor/provider use, residency, retention, deletion, access/correction, exports, audit trails, and sensitive telemetry. Check claims against code/config evidence and flag policy/legal questions as requiring authorized domain review. Do not make legal-compliance conclusions from code alone.

## Data, persistence, and migrations

Trace schemas, validation, constraints, transactions, isolation, ownership, tenancy, integrity, encryption assumptions, query behavior, backups, migration compatibility, rollback, retention, deletion, exports, cache consistency, and recovery. Check concurrency, idempotency, orphaned records, partial writes, and source-of-truth drift.

## API, backend, and service contracts

Follow input to validation, authorization, business logic, persistence, and response. Check method semantics, object and property authorization, schema/version compatibility, bounds, pagination, filtering, error behavior, idempotency, transaction boundaries, concurrency, and abuse controls. Verify public and internal APIs separately.

## Frontend, UI/UX, and accessibility

Review client/server trust split, state and cache behavior, route guards, request construction, stale data, optimistic updates, error/retry/loading/empty states, keyboard operation, focus, semantics, labels, contrast, motion, responsive layouts, and user clarity. Validate actual behavior where a runnable environment and authorization exist. Static inspection cannot prove accessibility conformance or visual quality; see the dedicated `ui-product-quality` skill for a focused design pass.

## Integrations, webhooks, and asynchronous work

Map providers, SDKs, OAuth scopes, tokens, signing and verification, webhook authenticity, replay handling, retries, queue visibility, dead letters, ordering, idempotency, timeouts, backpressure, rate limits, data sent, provider failures, and partial completion. Confirm credentials and tenant context cannot bleed across jobs or provider accounts.

## AI, agents, retrieval, and graphs

Map prompts, system/developer/user content, retrieved material, tools, model/provider boundaries, memory, delegation, output validation, action approval, logs, and cost. Check prompt injection and goal hijack, tool misuse, privilege abuse, agent supply chain, code execution, context/memory poisoning, inter-agent trust, cascading failure, human trust exploitation, and rogue behavior. For graph/RAG paths also inspect provenance, tenant scope, traversal permissions, ranking, freshness, poisoning, cache keys, and deletion. Use `data-ai-graph` for deeper work.

For a custom agent runtime, trace its component stack explicitly: provider adapter and model configuration; prompt assembly; history/context reduction; memory and retrieval; tool registry and argument validation; planning/orchestration; authorization and policy gates; retry/repair loops; transport/rendering; persistence and telemetry; and deployment dependencies. Check hidden wrapper layers, serialization or rendering corruption, stale context, tool-result trust, unsafe repair loops, and model/provider fallback behavior. Record evidence at each component boundary rather than attributing a symptom to “the model” without a trace.

## Reliability, performance, and capacity

Inspect timeouts, retries, retry storms, circuit breaking, resource exhaustion, fan-out, memory/CPU/DB pressure, cache behavior, queue depth, graceful degradation, recovery, load assumptions, SLO signals, and whether user actions can hang or silently fail. Do not infer production capacity from source-only evidence.

## Platform, cloud, network, and supply chain

Review infrastructure definitions, identity bindings, network reachability, ingress/egress, storage permissions, encryption configuration, image/build provenance, CI permissions, artifact handling, dependency lockfiles, update policy, workflow injection, signing, secret exposure, and environment separation. Treat generated manifests as relevant when they control deployed behavior. Verify dependency advisories against authoritative current sources when reporting a specific vulnerability. For Terraform state and Kubernetes workload review use `infrastructure-and-orchestration`.

## Operations, observability, and incident recovery

Check actionable logs, metrics, traces, audit events, redaction, correlation, alerts, ownership, incident containment, backup/restore evidence, recovery objectives, feature flags, rollback, runbooks, and support access. Code presence does not prove a control is configured or monitored in production.

## Analytics, telemetry, and experimentation

Check event names and schemas, user/tenant identity scope, duplicate or missing events, metric definitions, attribution, consent and minimization, retention, access to analytics, dashboard accuracy, experiment assignment, guardrails, and rollback. Ensure analytics events cannot leak secrets or sensitive free text and do not become an unauthorized source of business truth.

## Content, communications, and notifications

Review user-facing claims and instructions for accuracy, localization, accessible structure, and consistency with actual behavior. Trace email, SMS, push, and in-product messages through templates, recipient selection, consent/preferences, sensitive content, retry/deduplication, delivery state, unsubscribe, and provider configuration. Treat rendered content and links as attack surfaces.

## Localization and internationalization

When multiple locales or scripts are supported, check translation completeness, locale-specific dates/numbers/currency, pluralization, text expansion, Unicode normalization, right-to-left layout, timezone boundaries, fallback locale, and whether locale data changes server-side business logic. Do not assume English-only formatting.

## Search, discovery, and SEO

For public or searchable products, inspect indexing and canonicalization, metadata, structured content, robots/sitemap controls, rendering, duplicate content, access to private pages, search result filtering, stale indexing, and exposure through previews or snippets. Do not assume an unlisted URL is private.

## Mobile, desktop, and device platforms

When applicable, review platform lifecycle and permission prompts, secure local storage, deep links, push notifications, background execution, offline/cache behavior, accessibility APIs, upgrades, device-specific layouts, and boundary differences from the web client. Include desktop packaging and update integrity if relevant.

## Support, administration, and human operations

Trace support tools, admin panels, impersonation, break-glass access, approval workflows, case exports, account recovery, moderation, and operator actions. Check least privilege, purpose, time limits, user notification where appropriate, dual control for high-impact actions, audit trails, and safe hand-back to the affected user.

## Machine-learning and model lifecycle

When models are trained, fine-tuned, or evaluated, map data selection and consent, labeling, leakage, train/test separation, poisoning, model/version provenance, evaluation coverage, drift, rollback, retraining, and monitoring. Distinguish model-quality evidence from application authorization and security controls. For registry, deployment, and monitoring practice use `data-ai-platforms`.

## Cost and resource governance

Review unbounded fan-out, retries, storage growth, provider/model spend, tenant-level quotas, noisy-neighbor behavior, cache and batch efficiency, runaway loops, and alert thresholds. Verify that limits fail safely and do not allow one principal to exhaust shared resources.

## Quality, testing, and documentation

Map unit, component, contract, integration, end-to-end, security, accessibility, migration, and failure-path evidence. Look for missing tests around invariants and high-impact states. Check test reliability and whether tests touch real services. Review setup instructions, API contracts, architecture records, operator guidance, and user help for drift. Do not run checks unless authorized by the audit request or applicable project policy.

## Financial, billing, and irreversible actions

When present, check amount/currency source of truth, authorization, duplicate submission, idempotency, replay, reconciliation, refunds, state transitions, auditability, webhook verification, and failure recovery. Never trigger a real payment or irreversible action during a source audit.
