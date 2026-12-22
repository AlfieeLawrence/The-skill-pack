---
name: debugging-and-incidents
description: Investigate bugs, regressions, performance bottlenecks, and production incidents through evidence-first triage, minimal reproduction, root-cause isolation, and blameless postmortems. Use when diagnosing an unknown failure or stabilizing an incident. For implementing planned features use engineering-workflow; for writing test suites use testing-and-qa; for deployment operations use devops-and-operations; for branching, merge versus rebase, or rewriting shared history use git-and-version-control.
---

# Debugging and Incident Investigation

Follow evidence, not hunches. Isolate the smallest reproducible cause before proposing fixes, and protect live systems and sensitive data during triage.

## 1. Triage and containment first

1. Capture the exact failure symptom: error message, stack trace, affected component, start time, scope of impact, and recent changes (commits, config, dependencies, data).
2. Separate **containment** (stopping active harm via rollback, feature flag, or traffic isolation) from **root-cause remediation**. Never run live restarts, rollbacks, or state-mutating commands without explicit scoped authorization.
3. Redact secrets, tokens, credentials, and personal data whenever reading or quoting logs, traces, crash dumps, or error payloads.

## 2. Reproduce and narrow systematically

- Build the smallest deterministic reproduction (minimal input, unit test, or isolated command) before editing production logic.
- Form explicit, falsifiable hypotheses and test them one variable at a time. Record what each check proved or ruled out.
- For regressions, narrow the change window with commit history or binary search (`git bisect`) rather than guessing across dozens of commits.
- For performance or resource incidents, measure first with profiler output, query plans, memory snapshots, or I/O timings—never optimize blind.

## 3. Root-cause fix and verification

- Fix the underlying defect and its violated invariant, not merely the surface symptom (avoid swallowing exceptions, adding arbitrary sleeps, or masking corrupted state).
- Add a focused regression test that fails on the bug and passes with the fix.
- Verify adjacent paths that share the same assumption or failure mode.

## 4. Incident handoff and postmortem

For incidents, document a concise, blameless timeline:
- **Impact & duration:** who/what was affected and exact time bounds.
- **Root cause & contributing factors:** confirmed evidence versus open unknowns.
- **Immediate containment & durable fix:** exact changes and verification results.
- **Preventive actions:** concrete guardrails, alerts, or tests with clear owners.

Never invent timeline facts or claim an incident is resolved without verifying recovery signals.
