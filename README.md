# NoSlop
An open, research-driven quality specification for AI-assisted creation.

Standardize quality, not appearance. NoSlop combines universal requirements, composable domain profiles, controlled exploration and evidence-based verification. It complements AGENTS.md and existing design, accessibility and engineering standards.

## Start here
- [Specification](SPECIFICATION.md)
- [Project manifest example](NOSLOP.md)
- [Profile registry](profiles/registry.json)
- [Rule catalog](rules/catalog.json)
- [Research evidence](research/EVIDENCE.md)
- [Experimental plan](research/EXPERIMENTS.md)
- [Revision history](CHANGELOG.md)

## Adoption
Select profiles relevant to your project in NOSLOP.md and instruct agents through AGENTS.md to consult the specification and applicable rules. Explore contrasting feasible approaches for meaningful choices; select by task fit and evidence. Never randomize correctness or safety requirements.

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
