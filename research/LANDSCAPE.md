# Research landscape and implications
Reviewed 2026-12-07. Targeted search of public project documentation and academic abstracts/publisher pages, not a systematic review or full source-code audit. Selection by relevance, not citation rank. Preprints are not assumed peer-reviewed.

## Ten priority papers
| Reference | Identifier | Finding and implication |
|---|---|---|
| Shaib, Chakrabarty, Garcia-Olano & Wallace (2025), Measuring AI "Slop" in Text | https://arxiv.org/abs/2509.19163 | Expert interviews and span annotations; judgments partly subjective, associated with coherence/relevance. Use localized evidence and multiple dimensions, not authorship detection. |
| Oh et al. (2026), Science or Slop? Benchmarking and Mitigating Scientific Slop in AI-Generated Papers | https://arxiv.org/abs/2610.00531 | Preprint: 390 matched pairs; structural, argumentative and artifact inconsistencies; direct metric optimization can game scores. Require claim-to-evidence traceability and holdout tests. |
| Shin et al. (2026), Interrogating Design Homogenization in Web Vibe Coding | https://www.microsoft.com/en-us/research/publication/interrogating-design-homogenization-in-web-vibe-coding/ | Conceptual risk analysis and case studies; productive friction rather than frictionless defaults. Add meaningful decision checkpoints. |
| de Rooij & Biskjaer (2026), Does generative AI make us think alike? | https://doi.org/10.1080/0144929X.2026.2726451 | Meta-analysis, 19 studies/61 effects, small significant homogenization, task-dependent. Separate diversity from individual quality. |
| Doshi & Hauser (2024), Generative AI enhances individual creativity but reduces the collective diversity of novel content | https://doi.org/10.1126/sciadv.adn5290 | Story-writing evidence; measure individual utility and collective diversity separately. |
| Anderson, Shah & Kreminski (2024), Homogenization Effects of Large Language Models on Human Creative Ideation | https://doi.org/10.1145/3635636.3656204 | 36-person comparative study; less distinct ideas across users despite more detailed ideas. Test independent candidate generation. |
| The shrinking landscape of linguistic diversity in the age of large language models (2026) | https://doi.org/10.1038/s41562-026-02550-0 | Over 880,000 texts; writing-complexity variance declines 21–50% in studied settings. Preserve author voice; avoid uniform rewriting. |
| Weisz et al. (2024), Design Principles for Generative AI Applications | https://doi.org/10.1145/3613904.3642466 | Six principles including variability, co-creation and imperfection; support user control and appropriate trust. |
| Catalyst for Creativity or a Hollow Trend? (2025) | https://doi.org/10.1145/3706598.3713233 | 28 artifact-based interviews; concerns about ownership, foundational skills and refinement labor. Track reference provenance and human review cost. |
| Holtzman et al., The Curious Case of Neural Text Degeneration (ICLR 2020) | https://arxiv.org/abs/1904.09751 | Decoding strategy affects repetition and diversity; controlled exploration is a hypothesis, not a guarantee. |

## Practitioner and project landscape
| Project | Observed approach | NoSlop implication |
|---|---|---|
| https://github.com/pbakaus/impeccable | Paul Bakaus; design vocabulary, critique and automated detectors | Integrate external detectors with contextual exceptions; do not duplicate their engine. |
| https://github.com/Nutlope/hallmark | Design skill; browser lint and staged quality gates (reported in comparative review) | Separate baseline correctness from refinement. |
| https://github.com/Studio-Groei/anti-slop | Curated references, distinct variants, iterative refinement | Independent exploration and reference grounding; avoid fixed aesthetic catalog. |
| https://github.com/sboghossian/design-skill | Brand/category grounding, selective reference loading, browser verification | Context first, progressive loading, rendered evidence. |
| https://github.com/nyrthoughts/anti-slop-design | Comparative skill review, conflicting prescriptions and telemetry concerns | Adapter isolation, conflict reporting, privacy; no blind installation. |
| https://github.com/blader/humanizer | Writing-style pattern review | Treat stylistic tells as prompts for editorial review, never proof of AI authorship. |
| https://github.com/CurryTang/humanizer-for-paper-writing | Technical writing-specific adaptation | Different genres need different rules; preserve technical precision. |
| https://www.vitsoe.com/gb/about/good-design | Dieter Rams: purpose, usability, restraint and attention to detail | Judge choices by usefulness; randomness belongs in exploration, not arbitrary final decisions. |

Secondary comparison: https://github.com/nyrthoughts/anti-slop-design describes Taste Skill, Unslop, Hallmark and Anthropic frontend-design; their implementations and licenses require direct review before integration. No third-party code or rule text imported. No ranking of designers or projects asserted.

## Proposed amendments (not yet normative)
1. Context grounding: audience, task, medium, constraints, existing conventions and reference provenance; do not force a new style on maintenance tasks.
2. Productive friction: decision checkpoints proportional to stakes and ambiguity; no mandatory extra questions for routine tasks.
3. Independent exploration: vary semantic strategy, not merely palette or wording; avoid anchoring all candidates on the first draft. Seed optional, log selection and budget.
4. Evidence graph: claim -> source/test/artifact, localized finding, cross-section consistency; no unsupported repairs.
5. Separate correctness gates, contextual quality and cohort diversity; no authorship detection or single slop score. Report unknowns and exceptions.
6. Anti-Goodhart: holdout tests, blinded human review, assess whether optimization of proxy metrics degrades real quality.
7. Preserve author voice, cultural context, accessibility and established product identity. No universal style bans.
8. External validator adapters with pinned versions, permissions, provenance, privacy and license review; no arbitrary remote execution.
9. Add domain profiles for print/posters, scientific manuscripts, and maintenance/review as scoped overlays after pilot tests.
10. Compare fixed rules, controlled exploration, independent candidates and external verification under equal budget; measure quality-conditioned diversity, repair cost and reviewer agreement.

## Limitations
No tools installed or benchmark run; no systematic search protocol, citation-count ranking or comprehensive full-text appraisal. Some papers are preprints; DOI omitted where not verified. Claims concern specific study settings, not all AI output. Existing EVIDENCE.md retains earlier references. Next step: full-text extraction, study quality assessment, additional code/print/data research, and pilot before freezing rules.
