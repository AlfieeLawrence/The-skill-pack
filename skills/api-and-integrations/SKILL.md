---
name: api-and-integrations
description: Design, implement, or review REST, RPC, webhook, and event-driven APIs and third-party service integrations. Use when interface contracts, versioning, pagination, idempotency, retries, rate limits, or webhook verification matter. For auth and trust boundaries also use zero-trust-engineering; for general coding use engineering-workflow; for API docs use docs-and-governance.
---

# APIs and External Integrations

Design explicit, backward-compatible contracts and treat every network boundary as slow, unreliable, and untrusted.

## 1. Contract design and compatibility

- Define request/response schemas, status codes, content types, and error envelopes explicitly before writing handlers or clients.
- Use consistent, structured error responses (stable error code, safe human message, correlation ID) without leaking stack traces, SQL fragments, or internal hostnames.
- Require bounded pagination (prefer cursor pagination for large or shifting collections), explicit sorting/filtering allowlists, and payload size limits on every list or upload endpoint.
- Keep contract evolution backward compatible (additive fields, tolerant readers, explicit deprecation windows, and versioned breaking changes).

## 2. Idempotency and state safety

- Make mutating endpoints and external write calls safe to retry using client-supplied idempotency keys scoped to the actor/tenant and request fingerprint, with explicit conflict handling and retention windows.
- Separate synchronous request validation from slow downstream work (use durable queues or outbox patterns where partial failure would otherwise orphan state).

## 3. Resilient outbound calls and webhooks

- Set explicit connect, read, and total deadlines on every outbound request. Never leave default infinite timeouts.
- Retry only transient failures on idempotent operations using bounded exponential backoff with jitter; pair with circuit breakers or bulkheads to prevent cascading failures.
- For inbound webhooks and callbacks: verify cryptographic signatures using constant-time comparison, enforce replay-window timestamps, deduplicate event IDs, and acknowledge quickly while processing asynchronously.
- Validate all third-party responses and webhook payloads against strict schemas before trusting or persisting them.

## 4. Security, rate limits, and verification

- Enforce authentication, object/tenant authorization, and per-principal rate limits on every route—never rely on API gateway defaults without verifying them.
- Verify contracts with automated positive, negative, malformed-input, timeout, and duplicate-delivery tests (using local mocks/stubs unless live endpoint testing is explicitly authorized).
- Report contract changes, compatibility impact, failure-handling guarantees, and any unverified live-provider behavior.
