# Shell and PowerShell Engineering Reference

Concise, offline-safe defaults for Bash and PowerShell automation scripts.

## Bash / POSIX shell

- Start Bash scripts with `set -euo pipefail` and set safe `IFS` handling where word splitting matters.
- Quote every variable expansion (`"$var"`) and array expansion (`"${arr[@]}"`). Never construct commands with `eval` on untrusted input.
- Use `mktemp -d` with a `trap` cleanup handler for temporary directories rather than hardcoded temp paths.

## PowerShell

- Set `$ErrorActionPreference = 'Stop'` (and check `$LASTEXITCODE` after invoking native executables).
- Keep scripts compatible with both Windows PowerShell 5.1 and PowerShell 7 when targeting mixed Windows machines.
- Use `Join-Path` for paths, `$env:TEMP` for scratch files, and explicit `-Encoding UTF8` when reading or writing text.

## Cross-platform safety

- Never hardcode user home directories or machine-specific paths; derive paths from repo root, script root, or environment variables.
- Support dry-run inspection and require explicit confirmation before destructive filesystem, service, or deployment commands.
- Never print secrets, tokens, or credentials to stdout, stderr, or log files.
