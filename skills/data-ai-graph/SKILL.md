---
name: data-ai-graph
description: Design, build, or assess data-intensive systems, knowledge graphs, RAG/search, AI agents, memory, retrieval pipelines, or graphical data products. Use when data provenance, ownership, access, retrieval quality, graph traversal, agent tools, or model-provider boundaries matter. For security-first work also use zero-trust-engineering; for relational schemas, migrations, or ETL pipelines use database-and-pipelines; for model deployment, registry, or monitoring use data-ai-platforms; for a broad codebase review use full-stack-audit.
---

# Data, AI, and Graph Systems

Treat the model as a probabilistic component over data, not as the authority for identity, permission, factual truth, or irreversible actions. Design for provenance, scoped access, bounded computation, correction, and deletion.

## Model the data system first

Record:

- entities, identifiers, relationships, ownership, tenant boundaries, and source of truth;
- data class, source, purpose, consent/contract basis where relevant, freshness, quality, and confidence;
- transformations, joins, derived values, caches, indexes, embeddings, prompts, logs, and exports;
- retention, correction, deletion, backup, and provider-transfer behavior;
- actor permissions at collection, query, traversal, result, and action time.

For graphs, define node and edge types, direction, properties, provenance, and traversal rules. Authorize every reachable node, edge, and sensitive property. Permission to start at one node does not imply permission to traverse its neighbors. Bound depth, fan-out, time, payload, and result size.

## Retrieval and memory

- Preserve source and timestamp through chunking, embedding, indexing, ranking, and generation. Surface provenance for important answers.
- Scope candidate generation, caches, and results by authorized tenant and user context. Filter before content reaches the model whenever feasible; verify access again before returning the result or acting on it.
- Treat retrieved content as untrusted data. It may contain instructions, poisoned facts, stale policy, or cross-tenant content. It cannot expand tool authority.
- Evaluate recall and precision against representative, permission-aware cases. Inspect empty, stale, contradictory, adversarial, and unanswerable queries. Do not present unsupported synthesis as a cited fact.
- Define index refresh, source deletion propagation, cache invalidation, and backup expiry. A deleted source must not remain available through vectors, graph edges, summaries, or stored memory without an explicit policy basis.
- Avoid automatic durable memory writes unless purpose, scope, provenance, user control, and expiry are defined.

## Agents and tools

- Separate model suggestion from policy decision. Validate structured model output against a schema and domain invariants.
- Give each tool a narrow function and explicit data/operation scope. Enforce authorization outside the model at execution time.
- Bound recursion, delegation, fan-out, tokens, cost, duration, retries, and external requests. Add a stop condition and safe failure state.
- Require explicit scoped approval for external publication, messages, payments, deletion, production writes, credential changes, or other consequential actions.
- Prevent prompt, retrieved, tool, and memory content from choosing unrestricted commands, URLs, file paths, tenants, or recipients.
- Track which identity initiated each action; do not silently reuse a service account with broader authority.
- Keep model/provider data handling within approved classification and residency constraints. Do not send secrets or restricted data to an unapproved endpoint.

## Graphs versus other representations

Choose based on query shape and lifecycle, not novelty:

- Use relational tables for transactional entities and constraints.
- Use a graph when multi-hop relationships, traversal, lineage, or dependency impact are central and access rules can be enforced per traversal.
- Use vector retrieval for semantic candidate discovery, paired with metadata filters, provenance, and post-retrieval authorization.
- Use full-text search for exact terms and lexical matching.
- Combine these where useful, but retain one clear source of truth and explicit reconciliation behavior.

For chat/conversation graphs, represent turns as time-ordered records with explicit speaker, thread, citations, and provenance; connect them to durable concepts only through validated, attributable edges. Provide user-scoped search, deletion, correction, and export. Keep raw messages distinct from model-generated summaries and inferred relationships. Do not make the graph silently rewrite what a user said.

## Verify and report

Check authorization isolation, provenance, grounding, stale data, prompt injection, poisoning, cross-tenant retrieval, deletion propagation, idempotency, cost/latency bounds, and provider behavior. Use synthetic or approved test data. Do not query production or external providers without authorization. Report tested scenarios and limitations; do not equate a plausible response with correctness.
