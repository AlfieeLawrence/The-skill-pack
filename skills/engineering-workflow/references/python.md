# Python Engineering Reference

Concise, offline-safe defaults for Python codebases.

- **Typing and interfaces:** Annotate public function signatures, return types, and structured data models (dataclasses or typed schemas). Prefer explicit types over untyped dictionaries crossing module boundaries.
- **Environments and dependencies:** Respect the repository's existing virtual environment and lockfile. Never install packages globally or at runtime without explicit authorization.
- **Error handling and resources:** Catch specific exceptions—never use bare `except:` or silence errors. Always manage files, locks, and connections with context managers (`with`).
- **Paths and encoding:** Use `pathlib.Path` for cross-platform paths and always pass `encoding="utf-8"` explicitly when reading or writing text files.
- **Subprocesses and security:** Pass argument lists to `subprocess.run(..., shell=False, check=True, timeout=...)`; never build shell strings from untrusted input. Avoid `eval`, `exec`, and unsafe deserialization (such as `pickle` on untrusted data).
- **Testing:** Isolate temporary files under test-scoped temp directories, avoid mutating global module state, and keep tests deterministic across Windows and Linux.
