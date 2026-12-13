# Frozen dictionary & Knowledge-Base Single Source of Truth

The consolidated vocabulary, index, and roadmap of Pick Your AI. Future agents and tools resolve terms, repo locations, and milestones from this single source of truth.

| File | What |
|---|---|
| `upper.json` | Upper (merged) ontology: the 16 top classes (`upper.*`) from the org-wide vocabulary run (Knowledge-Base#5) |
| `terms.json` | Concepts (`term.<area>.<thing>`), seeded from the research#544 glossary v0.1 draft, same SKOS shape |
| `epics.json` | Tracker and epic issue numbers the handback workflow ticks |
| `../vocab/<repo>.yaml` | Each repo's hand-back: `local_docs` (local index, glossary, roadmap), structured `index`, `terms`, `roadmap`, `freeze_request`, `codeowners`, `llms`, and `agents_md` rollout status |

## Hierarchy (Bottom-Up → Consolidated SSoT → Org-Wide `AGENTS.md`)

1. **Per-repo foundation (bottom-up):** Each repository maintains its own local **Index**, **Glossary**, and **Roadmap** (`local_docs` in `vocab/<repo>.yaml`), owned by that repo's lead team via `CODEOWNERS`.
2. **Consolidation into `Knowledge-Base` (Single Source of Truth):** Each repo lead hands its local index, glossary terms, and roadmap back via `vocab/<repo>.yaml` (`handback: ready`). Once all repos are back, the Roadmap epic (#10) converges them into `Knowledge-Base` (consolidated org index, frozen `dictionary/terms.json` + `upper.json`, and consolidated org roadmap), protected by `dictionary-gate` CI and `CODEOWNERS`.
3. **Org-wide `AGENTS.md` propagation:** Once consolidated and frozen in `Knowledge-Base`, **every repository's `AGENTS.md` across the entire `Pick-Your-AI` organization** is updated (or created) to reference the `Knowledge-Base` Single Source of Truth (frozen dictionary, consolidated index & roadmap, and the repo's own `vocab/<repo>.yaml`), alongside `llms.txt` and the shared prompt-injection inoculation block (#11).

## Rules (enforced by `.github/workflows/dictionary-gate.yml`)

- IDs are unique, references (`broader`, `not_to_confuse_with`, `deprecated_by`) resolve.
- `status` is `draft`, `frozen` or `deprecated`. A **frozen** concept never changes and is never removed. To retire a
  meaning, set `status: deprecated` plus `deprecated_by: <new id>` and add the new concept. Nothing else may change.
- Labels are never identifiers: one word may label several concepts. The check reports such labels (and concepts
  not yet under an upper class) without failing.
- Hand-back files must name the lead, link the repo's hand-off issues, declare `local_docs` (`index`, `glossary`,
  `roadmap`) when marked `ready`, attach every term to an `upper.*` class, and record valid `roadmap` and
  `agents_md` metadata when present.

Run locally: `pip install pyyaml && python3 scripts/check_dictionary.py --base origin/main`

## Knowledge-Base hand-back review

Before merging `vocab/Knowledge-Base.yaml`, check that the top-level `codeowners` list matches
the owners in its path-specific `.github/CODEOWNERS` rule. A repository maintainer confirms
that the listed lead team has write access to Knowledge-Base and that `main` requires
code-owner approval. [Issue #20](https://github.com/Pick-Your-AI/Knowledge-Base/issues/20) · [Ownership rules](../.github/CODEOWNERS)

## Flow

1. Each repo has hand-off issues linked from the matching epics here (#6 index, #7 glossary, #8 CODEOWNERS, #9 dictionary, #11 llms.txt + `AGENTS.md`, roadmap #10).
2. Each repo lead publishes/confirms their repo's local **index**, **glossary**, and **roadmap**, fills `vocab/<repo>.yaml` from `vocab/_template.yaml`, and opens a PR.
3. Merging it with `handback: ready` checks the ball back: the handback workflow ticks the repo on the tracker and epics.
4. Once all repos are back, the Roadmap epic (#10) converges the hand-backs into the consolidated `Knowledge-Base` Single Source of Truth and freezes dictionary v1.0; from then on `dictionary-gate` keeps frozen concepts immutable.
5. Post-consolidation, every repository's `AGENTS.md` across the entire organization is updated to reference the consolidated `Knowledge-Base` Single Source of Truth (`agents_md.references_kb_ssot: true`).

Licence: CC0-1.0.
