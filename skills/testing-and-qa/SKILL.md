---
name: testing-and-qa
description: Design, implement, run, or audit automated tests, QA plans, browser verification, regression suites, and performance benchmarks. Use when test strategy, coverage gaps, flaky tests, E2E verification, or benchmark rigor is the focus. For general feature implementation use engineering-workflow; for read-only diff review use change-review.
---

# Testing and Quality Assurance

Build deterministic, fast, isolated verification that catches real defects without creating false confidence or unintended side effects.

## 1. Define risk and test boundaries

1. Identify the highest-impact failure modes: authorization, data integrity, state transitions, boundary inputs, concurrency, error recovery, and user-critical flows.
2. Choose the lowest test layer that proves the behavior reliably (unit, contract, integration, end-to-end, or benchmark). Reserve browser/E2E tests for wiring, rendering, and real user journeys that lower layers cannot prove.
3. Inspect existing test scripts and fixtures before executing them. Confirm whether any test touches live networks, production/staging services, shared databases, or irreversible local state; stop and ask for scoped authorization before running anything with external side effects.

## 2. Write deterministic, isolated tests

- Control time, randomness, filesystem paths, environment variables, and network boundaries explicitly. Never rely on wall-clock sleeps when an event, condition, or fake clock can synchronize deterministically.
- Make every test own its fixtures and clean up temporary state in an isolated directory. Tests must pass in any order and under parallel execution.
- Assert on observable behavior, invariants, and contracts rather than brittle private implementation details.
- Include negative paths, permission denials, malformed inputs, empty/boundary values, and failure recovery—not only the happy path.
- Never weaken assertions, skip failing tests, or mock away the exact component under test just to obtain a green run.

## 3. Diagnose flakes and regressions

- Reproduce the failure first and record the exact command, seed, environment, and failure output.
- Classify root causes cleanly: shared mutable state, race condition, clock/timezone dependence, ordering coupling, external dependency, or genuine product defect.
- For every confirmed bug fix, add a focused regression test that fails before the fix and passes after it.

## 4. Browser QA and benchmarking discipline

- **Browser / UI verification:** Check functional flows, empty/loading/error states, keyboard navigation, responsive breakpoints, and console/network errors. State clearly which viewports and environments were tested and which were not.
- **Benchmarks:** Control warm-up, input size, hardware/background load, and sample count. Report median, spread/percentiles, exact dataset, and environment rather than cherry-picked single runs.

## 5. Evidence-backed reporting

Report exact commands run, pass/fail/skip counts, covered risk areas, any tests not run (and why), and residual risk. Do not claim full coverage or production readiness from a partial or mocked suite.
