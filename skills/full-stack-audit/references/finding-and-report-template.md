# Finding and report template

## Finding template

### [Severity] Short title

- **Confidence:** Confirmed / Likely / Needs verification
- **Lens:**
- **Location:** `path:line`
- **Affected roles/data:**
- **Evidence path:** `actor → entry point → control → operation → effect`
- **Evidence:**
- **Scenario and impact:**
- **Fix:**
- **Prevention invariant:**
- **Suggested regression check:** describe only unless execution was authorized
- **Open evidence needed:**

## Report outline

1. **Executive summary** — scope, most consequential issues, decision needed.
2. **Scope and method** — repository/root, available materials, modes/lenses, exclusions, evidence limits.
3. **Coverage ledger** — module by lens and exact partial/unverified items.
4. **System map** — actors, trust boundaries, important data and action paths.
5. **Findings** — ordered by severity and practical risk, deduplicated by root cause.
6. **Recommended fix sequence** — dependencies, owners/roles if known, verification gate.
7. **Unverified and context-dependent risks** — named evidence needed to resolve each.
8. **Residual limits** — what this review cannot establish.

Avoid claims such as “fully secure”, “all vulnerabilities found”, “compliant”, or “penetration tested” unless a specifically authorized and independently supported process establishes that claim. A source audit alone cannot support those statements.
