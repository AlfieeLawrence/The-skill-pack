---
name: infrastructure-and-orchestration
description: Design, implement, or review infrastructure as code (including Terraform) and Kubernetes cluster workloads, networking, rollout, and configuration. Use when declarative cloud resources, state, plans, cluster objects, or orchestrated deployments are central. For CI/CD pipelines, container image builds, and application release rollback use devops-and-operations; for security threat modeling also use zero-trust-engineering; for application code use engineering-workflow.
---

# Infrastructure and Orchestration

Treat infrastructure as reviewed, versioned code. Plans and cluster changes are high-impact: inspect first, apply only with scoped authorization, and keep a rollback path.

## 1. Establish scope and authority

1. Identify environments, accounts or projects, state backends, cluster names, and who may apply changes.
2. Read existing modules, state layout, variable files, and manifests before editing. Do not assume a resource name from a ticket or comment.
3. Never run apply, destroy, import, state surgery, cluster mutation, or secret rotation without explicit scoped authorization naming the environment and the change.
4. On a controlled machine, do not assume public module registries, provider downloads, or outbound cluster access.

## 2. Infrastructure as code (Terraform and equivalent)

- Keep modules small, with explicit inputs, outputs, and provider constraints. Pin provider and module versions.
- Separate state by environment. Enable locking. Never commit state files or secret values.
- Review the plan as the source of truth for create, update, replace, and destroy. A replace or destroy of stateful resources needs a named backup and recovery check.
- Use remote state data sources or explicit outputs for cross-stack references; do not copy resource IDs by hand.
- Drift is a finding: explain it, then reconcile through code rather than console edits.
- Mark sensitive outputs. Pass secrets by reference to an approved store, never as plaintext in versioned files.

See `references/iac-and-cluster-practices.md` for plan review and module checks.

## 3. Kubernetes workloads and cluster configuration

- Declare workloads, services, config, and policies as versioned manifests or charts. Avoid undocumented live edits.
- Set resource requests and limits, probes, and a non-root security context unless a documented exception exists.
- Keep secrets out of images and out of plain ConfigMaps. Mount them from an approved secret mechanism.
- Use namespaces, network policy, and least-privilege service accounts. A default service account with broad rights is a defect.
- Roll out with a strategy that can halt: readiness gates, surge limits, and a previous ReplicaSet or revision to restore.
- Do not `kubectl apply`, delete, scale, or exec against a shared or production cluster without authorization.

See `references/iac-and-cluster-practices.md` for workload and rollout checks.

## 4. Verification and handoff

Prefer read-only validation: format and validate, speculative plan, manifest dry-run, and policy checks that do not mutate remote state. Report resources or objects changed, environment, plan summary (including destroys and replacements), identity and network impact, rollback, and any apply or cluster action still requiring approval.
