# new-qual-site constitution

The existing repository governing sources are [AGENTS.md](../../AGENTS.md), [CONTRIBUTING.md](../../CONTRIBUTING.md), [README.md](../../README.md). Preserve their requirements and the original mathematical and technical acceptance criteria.

Every authorized work unit follows the [shared native Spec Kit workflow](https://github.com/dzackgarza/ai/blob/main/spec-kit/workflows/README.md). The global policy supplies the common constitution defaults and required contribution alignment; the existing repository-specific rules govern the substantive work. The owning issue and its existing feature artifacts retain requirements, dependencies, proofs, tests and delivery evidence. No local copy of the global workflow or Frontier extension is required.

## Where the principles are stated

This constitution does not restate the repository's policies; it names where each binding rule is stated. Each source below is enforceable by its codes.

| Rule | Stated in |
| --- | --- |
| Repository policy codes `QUAL-01`–`QUAL-11` (source-faithful mathematics, semantic authorship, one card one proof owner, dependency-directed work, capture on encounter, verification by reading with fast local gates, concurrent authorship, process off public cards, one checkout one branch, the qual examiner as proof standard, append-only dated records) | [CONTRIBUTING.md, Named policies](../../CONTRIBUTING.md#named-policies) |
| Writing codes (`STANCE-*`, `PROSE-*`, `PR-*`, `MA-*`, `DEF-*`, `XREF-*`, `CITE-*`, `SEC-*` and the other families) | the shared [mathematical writing policy](https://github.com/dzackgarza/ai/blob/main/opencode/skills/mathematics/writing/policy/policy.md), indexed in [CONTRIBUTING.md, Policy families](../../CONTRIBUTING.md#policy-families) |
| Corpus review patterns (`CARD-*`, `MODEL-*`, `TAXON-*`, `SOURCE-*`, `COLL-*`, `GUIDE-*`, `THEOREM-*`, `RENDER-*`, `NAV-*`, `RES-*`), presentation conventions (`STYLE-*`) and the writing house conventions | [CONTRIBUTING.md](../../CONTRIBUTING.md) |
| Audience and scope of public prose | [CONTRIBUTING.md, Audience and scope](../../CONTRIBUTING.md#audience-and-scope) |
| Corpus data model, sources and gaps, working procedure, Lean certificates only on lean-categories | [AGENTS.md](../../AGENTS.md) |
| Open work, its order and acceptance | the [issue tree](https://github.com/dzackgarza/new-qual-site/issues/83) and each issue's feature artifacts under `specs/` |
| Recorded mathematical issues and papercuts (`QUAL-05`) | [COMPLAINTS.md](../../COMPLAINTS.md) |

## Engineering defaults particular to this repository

### E1. Test tiers and feedback loop

The development feedback loop is specified in [docs/agents/running-checks.md](../../docs/agents/running-checks.md), with `QUAL-06`: `just test-file FILE [CASE]` is the focused tier (serial, 60-second process bound, no install, no corpus compile); `test-commit` and `test-push` check only staged and outgoing blobs and compile nothing, a shape that `tests/test_push_gate_dependencies.py` holds; the complete suite, corpus reports, build, link crawl and deployment run on every push to `main` in `.github/workflows/development.yml`. That document is this repository's feedback-loop specification and the only one that states timing.

### E2. Timing history

Every suite and `qualc` run writes a duration record under `$XDG_STATE_HOME/new-qual-site/run-records`, outside the checkout and outside Git, and CI uploads each run's records as an artifact retained 90 days (docs/agents/running-checks.md). The global constitution default says timing history ships with the repository; the conflict between that default and the out-of-Git store is [dzackgarza/ai#84](https://github.com/dzackgarza/ai/issues/84).

## Governance

An amendment names the source it follows from and updates the version and date.

**Version**: 1.0.0 | **Ratified**: 2026-12-12 | **Last Amended**: 2026-12-12
