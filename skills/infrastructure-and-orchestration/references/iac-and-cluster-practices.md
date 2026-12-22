# Infrastructure-as-Code and Cluster Practices

Use this sheet after `SKILL.md` has established environment, state, and authorization.

## Terraform (and equivalent) plan review

- Read the full plan, not only the summary counts. List every destroy and every replace.
- Confirm the workspace or state key matches the intended environment.
- Check provider configuration: region, account, and assume-role or equivalent identity. A plan against the wrong account is a stop condition.
- Look for unintended public exposure: open security groups, public buckets, public cluster endpoints, or wildcard IAM.
- IAM changes: prefer specific actions and resources. Flag `*` actions or resources unless a documented break-glass role requires them.
- Lifecycle rules: `prevent_destroy` or equivalent on stateful stores; ignore-changes only with a written reason.
- Variables: no secret defaults in versioned files. Use a secrets backend or CI-injected values referenced by name.
- Modules from a registry or remote source must be pinned. Do not float on an unbounded version constraint.

## State and collaboration

- One state per environment (and per blast-radius boundary when stacks are large).
- Locking must be on. If a lock is stuck, investigate the owner; do not force-unlock without authorization.
- Import existing resources into code rather than recreating them, when recreation would destroy data.
- State move or remove operations are surgical and require a backup of state plus authorization.

## Kubernetes workload checklist

- Deployment or equivalent: replica count, update strategy, requests/limits, probes, disruption budget where availability matters.
- Security context: non-root, read-only root filesystem where feasible, dropped capabilities, no privileged flag.
- Service account: dedicated, with only the roles the workload needs.
- Config: non-secret config in ConfigMaps; secrets referenced, not inlined.
- Network: ClusterIP by default; expose externally only with an explicit ingress or load balancer and TLS where required.
- Storage: persistent volumes have a reclaim policy that matches data-loss risk.
- Jobs and CronJobs: concurrency policy, backoff limit, and idempotent work.

## Rollout and rollback

- Apply to a non-production cluster first when one exists.
- Watch readiness, error rate, and restart counts after a rollout. A successful apply is not proof of a healthy service.
- Rollback means restoring the previous revision or manifest set from Git, not editing live objects by hand.
- Keep Git as the source of truth. If an emergency live change is authorized, backport it to Git in the same change window.

## Read-only validation examples

- Format, validate, and speculative plan for infrastructure code.
- Client-side dry-run or diff of manifests against the authorized cluster context.
- Policy checks that report violations without mutating state.

Do not download providers, charts, or modules from the network unless that action is authorized on the current machine.
