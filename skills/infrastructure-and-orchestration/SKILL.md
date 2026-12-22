---
name: infrastructure-and-orchestration
description: Design, implement, or review infrastructure as code (including Terraform) and Kubernetes cluster workloads, networking, rollout, and configuration. Use when writing or reviewing Terraform, reading a plan, importing existing resources, hardening manifests, setting probes, or planning a rollout or rollback, even if the user does not say infrastructure as code. For CI/CD pipelines, container image builds, and application release rollback use devops-and-operations; for security threat modeling also use zero-trust-engineering; for application code use engineering-workflow.
---

# Infrastructure and Orchestration

Treat infrastructure as reviewed, versioned code. Plans and cluster changes are high-impact: inspect first, apply only with scoped authorization, and keep a rollback path.

## 1. Establish scope and authority

1. Identify environments, accounts or projects, state backends, cluster context, namespace, and who may apply changes.
2. Read existing modules, state layout, variable files, and manifests before editing. Review rendered Helm or Kustomize output, not only templates. Do not assume a resource name from a ticket or comment.
3. Confirm the Kubernetes context and namespace before any cluster command. A command against the wrong context is a stop condition.
4. Never run apply, destroy, import, state surgery, cluster mutation, or secret rotation without explicit scoped authorization naming the environment and the change.
5. On a controlled machine, do not assume public module registries, provider downloads, or outbound cluster access.

## 2. Infrastructure as code (Terraform and equivalent)

- Keep modules small, with explicit inputs, outputs, and provider constraints. Pin provider and module versions. Commit the dependency lock file; never commit state, plan files, or secret variable files.
- Give every variable a type and description, and every output a description. Mark secrets sensitive. Prefer `for_each` with stable keys over `count` when instances have identity.
- Separate state by environment. Enable locking. Use remote state data sources or explicit outputs for cross-stack references.
- Review the plan as the source of truth for create, update, replace, and destroy. A replace or destroy of stateful resources needs a named backup and recovery check.
- Import existing resources into state rather than recreating them when recreation would destroy data. Generated import config still needs review before apply.
- Prefer plan-mode tests for module logic. Apply-mode tests create real resources and need authorization.
- Drift is a finding: explain it, then reconcile through code rather than console edits.
- Run format and validate before handoff when those tools are already available.

Read `references/iac-and-cluster-practices.md` when reviewing a plan, importing resources, or checking module structure.

## 3. Kubernetes workloads and cluster configuration

- Declare workloads, services, config, and policies as versioned manifests or charts. Avoid undocumented live edits.
- Set resource requests and limits. Use a startup probe for slow starts, a readiness probe to withhold traffic, and a liveness probe only to restart a stuck container. Do not use liveness as a stand-in for readiness.
- Use a non-root security context, drop unneeded capabilities, and avoid privileged mode, host namespaces, and host path mounts unless a documented node-agent exception exists.
- Pin image tags or digests. A mutable `latest` tag makes rollback unreliable.
- Keep secrets out of images and out of plain ConfigMaps. Mount them from an approved secret mechanism.
- Use namespaces, network policy, and least-privilege service accounts. A default service account with broad rights is a defect.
- Roll out with readiness gates and surge limits that cannot take every replica down. Keep enough revision history to undo. `maxUnavailable` and `maxSurge` must not both be zero.
- A rollout undo restores the pod template only. ConfigMaps, Secrets, and data migrations need their own rollback. Under GitOps, revert in Git; a live undo will be overwritten at the next sync.
- Do not apply, delete, scale, or exec against a shared or production cluster without authorization.

Read `references/iac-and-cluster-practices.md` when reviewing manifests, probes, or rollout settings.

## 4. Verification and handoff

Prefer read-only validation: format and validate, speculative plan, manifest dry-run, and policy checks that do not mutate remote state. Report resources or objects changed, environment and cluster context, plan summary (including destroys and replacements), identity and network impact, rollback, and any apply or cluster action still requiring approval.
