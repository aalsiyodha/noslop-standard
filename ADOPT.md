# Apply NoSlop to a project

A repository URL is sufficient for an agent with repository-reading and target-editing capabilities. This is a scoped quality workflow, not an installation requirement.

## Agent entry point

1. Inspect the target project's instructions, actual task, constraints and current implementation. Do not confuse this standard's own repository configuration with the target project.
2. Choose the smallest applicable route below. If none fits, use the custom fallback and its full skill; do not reject an unlisted task. Combine routes only when the user actually requests multiple domains. A product's subject does not automatically select a domain: redesigning an educational website does not require auditing its question database or pedagogy.
3. Read [SPECIFICATION.md](SPECIFICATION.md), the selected full skill if listed, and only rules belonging to selected profiles and their dependencies (core is implicit). Use [profiles/registry.json](profiles/registry.json) and [rules/catalog.json](rules/catalog.json), or the optional Python router. Pin the source revision. No need to read research archives, other skills, engine internals or unrelated rules for ordinary adoption.
4. Apply the task proportionately. For redesigns inspect existing rendered screens and baseline user journeys first; preserve working behavior, data, access controls, brand and useful conventions. Fix observed defects, not presumed AI authorship. Follow the full selected skill for substantial work.
5. Implement in the target project, run relevant tests and inspect the actual result. Do not change backend, database, business logic, dependencies or unrelated pages simply to satisfy a visual guideline. If a necessary change exceeds the task, disclose it and seek authorization.
6. Deliver the changes and a concise evidence summary: scope, resolved profiles/revision, concrete improvements, checks actually performed, and remaining unknowns. No certification claims. No mandatory new target-project files unless requested.

| Task | Route | Full skill |
|---|---|---|
| New website or substantial UI redesign | web.design | [Web](skills/web/SKILL.md) |
| Dashboard or data-heavy interface redesign | web.dashboard | [Web](skills/web/SKILL.md) |
| Small UI bug or routine frontend fix | web.fix | Applicable rules only |
| Backend/API | backend | Applicable rules only |
| Native mobile | mobile | Applicable rules only |
| Library or CLI | library / cli | Applicable rules only |
| Dataset or ML | dataset / ml | Applicable rules only |
| Research | research | Applicable rules only |
| Writing or document | writing / document | Applicable rules only |
| Visual design | visual | Applicable rules only |
| Learning content | education | Applicable rules only |
| Unlisted or cross-domain task | custom | [Custom fallback](skills/custom/SKILL.md) |

Routes are defined in [profiles/routes.json](profiles/routes.json). Web and custom fallback have dedicated skills; other routes use their existing profile rules. For mixed tasks, explicitly load the full skills applicable to substantial subtasks. The agent selects profiles by task meaning; the optional Python router resolves explicit route names and defaults unlisted names to custom. The agent may resolve the files manually; no Python or internet execution is required. If remote access fails, ask for the selected files or report the missing capability instead of claiming compliance.

## Copyable instruction

> Apply NoSlop Standard (https://github.com/aalsiyodha/noslop-standard) to the requested task in this project. Follow ADOPT.md, load only the relevant route and its full skill/rules, preserve existing functionality and validate the changes.

For a one-off task, no installation is needed. For repeated adoption, optionally pin the standard revision in the target AGENTS.md or NOSLOP.md. Do not execute remote code automatically; inspect and run the optional reference engine only in an authorized environment.
