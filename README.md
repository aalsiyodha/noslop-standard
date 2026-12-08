# NoSlop
An open, research-driven quality specification for AI-assisted creation.

Standardize quality, not appearance. NoSlop combines universal requirements, composable domain profiles, controlled exploration and evidence-based verification. It complements AGENTS.md and existing design, accessibility and engineering standards.

## Apply to any project
Tell your agent: **Redesign this website using https://github.com/aalsiyodha/noslop-standard. Preserve functionality.**

The agent starts at [ADOPT.md](ADOPT.md), chooses the relevant route, and reads only its skill and applicable rules. Unlisted tasks use the [custom fallback](skills/custom/SKILL.md), not an arbitrary preset. No installation required for a capable agent. For web-specific work, [open the full web skill](skills/web/SKILL.md).

## Start here
- [Specification](SPECIFICATION.md)
- [Project manifest example](NOSLOP.md)
- [Profile registry](profiles/registry.json)
- [Rule catalog](rules/catalog.json)
- [Research evidence](research/EVIDENCE.md)
- [Experimental plan](research/EXPERIMENTS.md)
- [Revision history](CHANGELOG.md)

## Adoption
For one-off tasks use ADOPT.md. For recurring use, select profiles in the target project's NOSLOP.md and reference the standard from its AGENTS.md. Explore contrasting feasible approaches for meaningful choices; select by task fit and evidence. Never randomize correctness or safety requirements.

## Status
Experimental specification. A dependency-free Python reference engine resolves profiles, plans exploration and gates supplied evidence. No certification or cross-model benchmark results yet. Research citations require independent revalidation. Contributions should distinguish evidence from hypotheses and avoid universal aesthetic prescriptions.

## Research foundations
See [Research landscape and proposed improvements](research/LANDSCAPE.md) for ten priority papers with DOI or stable identifiers, practitioner projects, evidence limitations and proposed amendments. NoSlop separates correctness from meaningful diversity and does not treat stylistic patterns as proof of AI authorship. Research review is preliminary; selected amendments are incorporated in the specification.

- [Deeper research synthesis](research/DEEP_REVIEW.md): eleven additional references, controlled exploration strategies, external verification, code quality, cultural context and falsifiable evaluation design.

## Reference engine
See [ENGINE.md](ENGINE.md). Try `python noslop.py plan examples/plan.json` and `python -m unittest discover -s tests -v`. Model generation and independent evidence collection remain caller responsibilities.

## Full skills and evaluation
- [Web skill](skills/web/SKILL.md): reference grounding, independent concepts, art direction, rendered verification and repair.
- [Pilot 001 results](research/PILOT-001.md): limited typography improvement, neither artifact preferred.
- [Pilot 002 protocol](research/PILOT-002.md): full instructions and isolated generation, not yet run.

## Research-to-rule traceability
See [research/TRACEABILITY.md](research/TRACEABILITY.md) for how research motivates particular rules and where rules instead represent engineering practice or project policy. This is research-informed, not independently validated certification.
