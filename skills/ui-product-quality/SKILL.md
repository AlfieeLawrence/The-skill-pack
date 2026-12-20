---
name: ui-product-quality
description: Design, refine, implement, or review a product interface for usability, visual coherence, interaction quality, responsive behavior, and accessibility. Use for UI redesigns, visual polish, frontend UX, design systems, or accessibility improvements. For implementation spanning the full stack use engineering-workflow; for a whole-app audit use full-stack-audit.
---

# UI and Product Quality

Make the interface clearer and more usable while honoring the brief, product model, brand, and existing architecture. Distinguish a requested refinement from a redesign. Do not invent product facts, customer claims, capabilities, or content.

## Understand before changing

- Identify the user, task, context, platform, existing design language, and success criteria.
- Inspect the actual page/component, neighboring routes, shared tokens/components, and real application states before proposing changes.
- Preserve established patterns unless they create the problem or the user asks for a new direction. Explain any necessary departure.
- Separate product hierarchy, content, visual styling, responsive behavior, interaction, and accessibility concerns.
- If a key goal or brand constraint is missing, make a conservative assumption and label it when reversible; ask only when the decision changes the product direction.

## Design and implementation checks

- Clarify information hierarchy and primary action. Remove competing emphasis and redundant steps.
- Use consistent typography, spacing, color roles, component states, and interaction patterns. Avoid gratuitous gradients, glass effects, decorative badges, generic dashboard layouts, fake data, and novelty that does not serve the product.
- Design complete states: initial, loading, empty, success, error, offline/partial, disabled, validation, and recovery where applicable.
- Keep layouts usable at narrow and wide viewports. Check wrapping, overflow, target size, sticky regions, and content order.
- Ensure semantic structure, keyboard reachability, visible focus, accessible names, labels, errors, contrast, reduced-motion behavior, and meaningful status announcements where applicable.
- Keep client state aligned with API contracts and server authorization. Do not let hidden controls substitute for permission checks.
- Prefer existing components and tokens. Avoid duplicating design-system primitives or adding dependencies without a reason.

## Evaluate evidence

- Use browser or device preview only when available and authorized. Compare actual states at representative viewports; do not claim visual verification if only source was inspected.
- Automated accessibility tools can find some issues, not certify conformance. Use keyboard and screen-reader checks when authorized and available; otherwise list them as follow-up.
- Do not change unrelated flows to make a single screenshot look polished.
- For generated copy, verify accuracy against product source; do not fabricate testimonials, metrics, legal text, or guarantees.

## Deliver

For a review, list actionable issues with location, affected journey, user impact, and proposed correction. For an implementation, summarize the changed interaction and relevant visual states, and report actual checks and limits. Never claim that a design is accessible or usable for everyone from appearance alone.
