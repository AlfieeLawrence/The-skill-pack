---
name: devops-and-operations
description: Design, implement, or review CI/CD pipelines, container builds, deployment workflows, environment configuration, cross-platform scripts, and operational readiness. Use when build reproducibility, release safety, rollback, environment config, or observability is central. For Terraform or other infrastructure as code and for Kubernetes use infrastructure-and-orchestration; for security threat modeling also use zero-trust-engineering; for application features use engineering-workflow.
---

# DevOps and Operations

Keep builds reproducible, deployments reversible, configurations explicit, and operational actions safe across both Linux and Windows environments. For declarative cloud resources, Terraform state, or Kubernetes cluster objects, use `infrastructure-and-orchestration`.

## 1. Establish operational scope and safety

1. Identify target environments (local, CI, staging, production), operating systems, runtime versions, and deployment boundaries.
2. Treat infrastructure, CI workflows, container definitions, and deployment scripts as high-impact code. Never run destructive commands, trigger live deployments, mutate cloud state, or rotate credentials without explicit, scoped authorization.
3. Verify offline and controlled-machine constraints early: do not assume public registry access, runtime package downloads, or outbound telemetry endpoints.

## 2. Build and CI/CD hygiene

- Pin base images, toolchains, and dependency lockfiles so builds are reproducible and auditable.
- Keep build, test, lint, and package stages cleanly separated and deterministic. Avoid hidden state carried between jobs.
- Enforce least privilege on pipeline tokens, runner permissions, and artifact publishing steps. Do not execute untrusted pull-request code with access to release secrets.
- Fail builds explicitly on errors; never swallow non-zero exit codes or mask failing checks.

## 3. Containers, configuration, and cross-platform safety

- Run containers as non-root users with minimal base images, explicit health checks, and no secrets baked into image layers or build args.
- Validate required environment variables and configuration at startup with clear, non-sensitive error messages.
- Keep scripts portable or explicitly scoped to their target shell (avoid silent path-separator, line-ending, or quoting bugs between Bash and PowerShell).
- Never hardcode user home paths, machine-specific directories, or environment-specific endpoints into shared scripts.

## 4. Safe deployment, rollback, and observability

- Prefer staged, reversible rollouts and backward-compatible schema/config changes (expand-and-contract) so rollback remains viable.
- Define concrete rollback steps, health checks, and readiness signals before releasing.
- Emit structured logs, metrics, and error traces that aid diagnosis while strictly redacting secrets, tokens, credentials, and regulated personal data.

## 5. Handoff

Summarize configuration or pipeline changes, exact local validation performed (linting, dry-runs, build checks), required environment variables or secrets (by name only, never values), rollback plan, and any live-environment steps still requiring human approval.
