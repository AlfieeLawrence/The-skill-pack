# Evidence and coverage method

## Compact evidence graph

Map consequential behavior as a directed graph. Useful node types include actor, role, UI surface, client event, route, middleware, service, entity, database, queue, provider, model, retrieval store, graph node/edge type, configuration, secret reference, and test. Useful edge types include `triggers`, `calls`, `guards`, `reads`, `writes`, `sends`, `receives`, `transforms`, `delegates`, and `tests`.

An edge should have a source path and line or other concrete evidence. Mark it:

- **Confirmed** — directly visible in source, configuration, or authorized runtime evidence.
- **Inferred** — likely based on framework convention or indirect evidence; state the reason.
- **Unknown** — code or context needed to resolve it is unavailable.

Do not collapse a chain into “protected” or “secure.” Record which principal is authorized, against what object and operation, and where the check occurs.

## Coverage ledger format

Use a compact table per repository/package or report one table with both dimensions:

| Module / path group | Lens | Status | Evidence reviewed | Gap or reason |
|---|---|---|---|---|
| `src/orders/**` | API, data, security | Reviewed / Partial / N/A / Not verified | route, service, schema paths | exact gap |

- **Reviewed:** intended checks were completed for the stated scope.
- **Partial:** some identified modules or checks were not completed; name them.
- **N/A:** the lens does not apply; state the architecture evidence.
- **Not verified:** a check depends on unavailable runtime, policy, credentials, or environment evidence.

Do not mark every lens reviewed because an overview pass occurred. Keep profile scope distinct from modules inspected. For a large codebase, list excluded dependency, generated, vendored, or binary areas and any reason they may matter.

## Evidence quality

Use exact source location where possible. Support an issue with the whole relevant path (input, control, sink/effect) and inspect compensating controls. Distinguish implementation facts from deployment assumptions. If a line number is unavailable, identify a stable symbol or config key.

For every finding, make confidence explicit and state what new evidence would change the conclusion. Report a plausible scenario without presenting it as an executed exploit. Use “could” for an unverified abuse path and “does” only when evidence establishes it.

## Scope limits

Source inspection cannot establish production IAM, actual network policy, tenant configuration, provider retention, secret rotation, alert operation, backup recovery, runtime exploitability, or current dependency exploit status unless those are separately inspected with authorization. List such limitations rather than filling the gap with assumptions.
