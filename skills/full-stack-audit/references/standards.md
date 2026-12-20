# Standards and reference baseline

Check the current edition and applicability at the start of an audit where a precise version matters. Standards provide prompts and control objectives; they do not substitute for product context or prove conformance.

## Useful baselines

- **NIST SP 800-207 (Zero Trust Architecture)** — per-resource access, explicit authorization, least privilege, continuous evaluation.
- **NIST SP 800-218 (Secure Software Development Framework, SSDF)** — secure development and supply-chain practices.
- **NIST AI Risk Management Framework (AI RMF)** — AI risk governance, mapping, measurement, and management.
- **OWASP Application Security Verification Standard (ASVS)** — application control verification objectives.
- **OWASP Top 10 (2025)** — common web application risk categories.
- **OWASP API Security Top 10** — API-specific risk categories; check the current release.
- **OWASP Top 10 for Agentic Applications (2026)** — goal hijack, tool misuse, identity/privilege abuse, supply chain, execution, memory/context poisoning, inter-agent communication, cascading failures, human-agent trust, and rogue-agent risks.
- **OWASP Top 10 for LLM Applications** — LLM application risks; check the current release.
- **W3C WCAG 2.2** — accessibility success criteria. Automated checks cover only part of conformance.
- **Agent Skills Specification** — package structure and metadata for portable skills.

## How to apply

1. Select only applicable control areas and record why.
2. Map each control to concrete implementation and deployment evidence.
3. Record unverified configuration and operational controls as gaps in evidence, not as passed.
4. Cite the edition checked when a finding depends on a specific control.
5. Do not copy a checklist mechanically or use a standards label as a severity score.
