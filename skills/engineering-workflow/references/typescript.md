# TypeScript Engineering Reference

Concise, offline-safe defaults for TypeScript and JavaScript codebases.

- **Strictness and boundaries:** Preserve strict compiler settings (`strict: true`). Avoid `any` and unverified `as` casts; validate external inputs (HTTP bodies, JSON files, env vars, IPC messages) at the boundary using explicit schemas or type guards.
- **Async and error handling:** Always `await` or explicitly handle returned promises; attach timeouts or `AbortController` signals to I/O and timers, and clean up listeners/intervals to prevent leaks.
- **Immutability and state:** Favor pure functions and narrow module interfaces over shared mutable globals. Handle `null` and `undefined` explicitly rather than relying on truthy coercion for numbers or empty strings.
- **Dependencies and build:** Follow the repo's existing package manager and lockfile. Do not add new runtime dependencies or run package installs without explicit approval.
- **Testing:** Run the repository's typecheck and test suite against isolated fixtures, covering error paths and edge cases without weakening types.
