# Infrastructure-as-Code and Cluster Practices

Use this sheet after `SKILL.md` has established environment, state, cluster context, and authorization.

## Terraform (and equivalent) plan review

- Read the full plan, not only the summary counts. List every destroy and every replace.
- Confirm the workspace or state key matches the intended environment.
- Check provider configuration: region, account, and assume-role or equivalent identity. A plan against the wrong account is a stop condition.
- Look for unintended public exposure: open security groups, public buckets, public cluster endpoints, or wildcard IAM.
- IAM changes: prefer specific actions and resources. Flag `*` actions or resources unless a documented break-glass role requires them.
- Lifecycle rules: `prevent_destroy` or equivalent on stateful stores; ignore-changes only with a written reason.
- Variables: every variable has `type` and `description`. No secret defaults in versioned files. Mark secret values and outputs sensitive.
- Outputs: every output has a description.
- Prefer `for_each` with stable keys for named instances. Use `count` mainly for optional on/off resources.
- Modules from a registry or remote source must be pinned. Do not float on an unbounded version constraint.
- Commit `.terraform.lock.hcl` or the equivalent lock file. Do not commit state, `.terraform/`, plan files, or secret `.tfvars`.

## State, import, and tests

- One state per environment (and per blast-radius boundary when stacks are large). Use a locked remote backend for team state.
- If a lock is stuck, investigate the owner; do not force-unlock without authorization.
- Import existing resources into code rather than recreating them, when recreation would destroy data. After import, confirm addresses with a state list or show command. Never print raw state; it can contain secrets.
- Generated import configuration includes computed attributes. Remove those, restore names and variables, and review the plan before apply.
- State move or remove operations are surgical and require a backup of state plus authorization.
- Plan-mode tests check logic without creating resources. Apply-mode tests create real resources and need authorization plus cleanup.
- Format and validate are read-only checks. Run them when the tools are already installed.

## Kubernetes workload checklist

- Confirm context and namespace before reading or changing cluster objects.
- Review rendered manifests (`helm template` or `kustomize build` output) when the source is a chart or overlay.
- Deployment or equivalent: replica count, update strategy, requests/limits, probes, disruption budget where availability matters.
- Startup probe covers slow initialization. Readiness probe controls traffic. Liveness probe restarts a stuck container. A failing dependency should fail readiness, not liveness, unless a restart is the intended recovery.
- Security context: non-root, read-only root filesystem where feasible, dropped capabilities, no privileged flag, no host network/PID/IPC, no host path or runtime socket mounts unless a documented node-agent exception exists.
- Images: pin a version tag or digest. Do not deploy `latest`.
- Service account: dedicated, with only the roles the workload needs. Flag wildcard verbs or resources, and any binding to cluster-admin.
- Config: non-secret config in ConfigMaps; secrets referenced, not inlined. If a secret value is already in Git, report the path only and recommend rotation.
- Network: ClusterIP by default; expose externally only with an explicit ingress or load balancer and TLS where required.
- Storage: persistent volumes have a reclaim policy that matches data-loss risk.
- Jobs and CronJobs: concurrency policy, backoff limit, and idempotent work.
- Removed or deprecated API versions fail on current clusters; flag them in review.

## Rollout and rollback

- Apply to a non-production cluster first when one exists.
- Default rolling update allows 25% unavailable and 25% surge. Tighten or loosen deliberately. `maxUnavailable` and `maxSurge` cannot both be zero.
- Keep `revisionHistoryLimit` high enough to undo. A value of zero removes the rollback target.
- Watch readiness, error rate, and restart counts after a rollout. A successful apply is not proof of a healthy service. `ProgressDeadlineExceeded` means the rollout stalled.
- Before rollback, read rollout history and identify why new pods are not ready.
- `rollout undo` restores the pod template only. Revert ConfigMaps, Secrets, and data migrations separately.
- Under GitOps, revert in Git. A live undo is overwritten at the next sync unless sync is paused with authorization.
- Keep Git as the source of truth. If an emergency live change is authorized, backport it to Git in the same change window.

## Read-only validation examples

- Format, validate, and speculative plan for infrastructure code.
- Client-side dry-run or diff of manifests against the authorized cluster context.
- Policy checks that report violations without mutating state.

Do not download providers, charts, or modules from the network unless that action is authorized on the current machine.
