---
name: skill-authoring
description: Design, refactor, audit, or maintain portable, attribution-free Agent Skills following the open Agent Skills folder format. Use when creating a new skill, splitting references, sharpening trigger descriptions, or auditing skills for controlled-machine readiness. For repository documentation use docs-and-governance; for codebase audits use full-stack-audit.
---

# Skill Authoring and Hygiene

Write concise, high-signal, original skills that trigger accurately, compose cleanly without overlapping other skills, and remain safe for sensitive or offline environments.

## 1. Scope and non-overlapping triggers

1. Give each skill one clear operational responsibility. Merge trivial overlaps rather than multiplying near-duplicate skills.
2. Write valid YAML frontmatter with:
   - `name`: lowercase kebab-case matching the parent directory name exactly (1–64 characters).
   - `description`: concrete trigger conditions (what it does, when to choose it, and explicit cross-routing to adjacent skills so clients route cleanly).
3. Keep `SKILL.md` focused and scannable (typically 35–90 lines). Move detailed checklists, matrices, or language sheets into `references/` and link every reference file explicitly from `SKILL.md`.

## 2. Controlled-machine and zero-residue discipline

When authoring skills for sensitive, offline, or controlled environments:
- Write original, synthesized guidance—never copy third-party skill text, attribution footers, or upstream vendor/client branding into `skills/`.
- Keep `skills/` pure Markdown with LF line endings and UTF-8 encoding without BOM. Place no executable scripts, hooks, or binaries inside `skills/`.
- Exclude invisible/zero-width/bidi/soft-hyphen Unicode characters, external web URLs, hardcoded user home directories, and runtime package-install or network-fetch commands from `skills/`.
- Make side-effect boundaries explicit: default to read-only inspection when asked to review/audit, and require scoped human authorization before destructive, external, or credentialed actions.

## 3. Verification and scenario testing

- Pair every new or changed skill with concrete routing and boundary-test scenarios (happy path, cross-skill disambiguation, and unsafe-request refusal).
- Run the pack's automated static verifier and relative-link checker after every edit; resolve every failure before handoff.
- Update the pack's top-level documentation and changelog whenever adding, renaming, or retiring a skill.
