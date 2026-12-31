---
title: "Wiki Schema"
last_updated: "2026-12-28"
sources:
  - "PROJECT_CONTEXT.md"
  - "KNOWLEDGE_ARCHITECTURE.md"
  - "INGEST_WORKFLOW.md"
  - "README.md"
related:
  - "[[KNOWLEDGE_ARCHITECTURE]]"
  - "[[PROJECT_CONTEXT]]"
  - "[[INGEST_WORKFLOW]]"
  - "[[MAINTENANCE_WORKFLOW]]"
  - "[[RUNTIME_RULES]]"
---

# Wiki Schema

This file defines the page types, frontmatter, and section conventions for the FoodEx2 wiki.

It exists so ingest passes stay consistent and so external callers can understand what kind of page they are looking at.

## Layer Model

The repo has four practical layers:

1. `foodex2_docs/`: immutable source material
2. `raw/efsa-guidance/`: compiled markdown knowledge pages
3. root runtime and maintenance docs such as `RUNTIME_RULES.md`, `MAINTENANCE_WORKFLOW.md`, `README.md`, and this file
4. `wiki_api/`: retrieval and serving layer

Do not write generated interpretations back into `foodex2_docs/`.
Do not move canonical policy or runtime guidance into service code when it can live as markdown.

## Page Types

### Orientation

Examples:

- `README.md`
- `PROJECT_CONTEXT.md`
- `KNOWLEDGE_ARCHITECTURE.md`
- `WIKI_ARCHITECTURE_FOR_MODELS.md`
- `INGEST_WORKFLOW.md`
- `MAINTENANCE_WORKFLOW.md`
- `SCHEMA.md`

Use for:

- repo purpose
- architecture
- retrieval and knowledge-layer architecture decisions
- ingest method
- maintenance conventions
- deterministic and LLM-assisted wiki health checks

### Runtime

Examples:

- `RUNTIME_RULES.md`

Use for:

- prompt-facing execution order
- always-on rules attached by retrieval
- compact runtime guidance for external callers

### Guidance

Examples:

- `foodex2-overview.md`
- `base-term-selection.md`
- `implicit-vs-explicit-facets.md`
- `process-facets.md`
- `ingredient-facets.md`

Use for:

- FoodEx2 concepts
- operational coding guidance
- worked examples
- term and facet interpretation

### Validation

Examples:

- `business-rules.md`
- `validation-rules.md`
- `structural-validation.md`
- `term-type-facet-constraints.md`
- `process-validation-rules.md`

Use for:

- validator behavior
- `BRxx` constraints
- syntax and cardinality rules
- raw-vs-derivative and facet legality checks

### Domain Overlay

Examples:

- `chemical-monitoring-foodex2.md`
- `pesticides-foodex2.md`
- `contaminants-foodex2.md`
- `domoic-acid-scallops.md`
- `vmpr-foodex2.md`
- `additives-flavourings-foodex2.md`
- `domain-specific-validation.md`

Use for:

- conditional reporting overlays
- pesticide residue, contaminants, VMPR/VETDRUG, additives, and flavourings domains
- legislative matrix or class mapping
- domain-mandated explicit facets
- substance-specific contaminant rules and infant/baby reporting edge cases

### Maintenance

Examples:

- `maintenance-history.md`
- `maintenance-2015.md`
- `maintenance-2024.md`
- `log.md`

Use for:

- annual changes
- maintenance deltas
- ingest history
- known updates and drift points

## Frontmatter

Every markdown page that is part of the served wiki should use YAML frontmatter.

Preferred fields:

- `title`
- `last_updated`
- `sources`
- `related`

Operational and maintenance pages also require `source_tier`.

Optional fields:
- `source_inspiration`
- `select_when`
- other page-specific metadata when clearly useful

Field meanings:

- `title`: human-readable page title
- `last_updated`: ISO date string
- `sources`: canonical backing sources for the page
- `source_tier` describes the page as a whole. A page that mixes authorities uses `mixed`. The source for each statement is recorded separately.
- `related`: nearest neighboring wiki pages
- `select_when`: required on every prompt-facing page (categories `runtime`, `guidance`, `validation`, `domain_overlay`); a candidate-aware selection hint answering "in what coding situations does this page change the outcome?"

### `select_when`

`select_when` is what the candidate-aware selector reads to decide whether a prompt-facing page belongs in a given coding pass's context pack. It is not a summary of the page and not a keyword index — it describes the *situation* in which the page's content changes the outcome.

Writing rules:

- Use situation vocabulary: describe the coding decision or ambiguity the page resolves, not the page's topic label.
- Keep the hint concise while retaining the conditions that distinguish the page. There is no character limit.
- Write complete sentences, not a keyword list or a mapping.
- Only prompt-facing pages (`runtime`, `guidance`, `validation`, `domain_overlay` categories) carry `select_when`. Orientation and maintenance pages do not need it.
- Sibling pages must stay distinguishable — two validation pages, for example, should each name what they uniquely resolve rather than both saying "validation matters."
- Never write query-keyword phrasing (matching on words the user's question might contain) or termType-to-page routing rules (a mechanical `if termType is X, pick page Y` mapping). Both are bright-line violations: they overfit to today's queries or hard-code selector logic in prose instead of describing the underlying situation.

Good example (situation vocabulary, grounded in the page's actual content):

```yaml
select_when: >-
  The case requires deciding whether a candidate term is legal as a
  reportable base term, or which facet categories a chosen term type
  permits or forbids — including when hierarchy, group, or facet terms
  appear among the candidates.
```

Forbidden examples (never write these):

```yaml
select_when: "Select when the query mentions scallops"          # query keyword
select_when: "If termType is d, select implicit-vs-explicit"    # termType→page rule
```

The doctor (`wiki_api/doctor.py`, check `selection_metadata`) fails any prompt-facing page missing `select_when`.

## Source Tiers

Use `mixed` for several kinds of evidence, `authoritative_rule` for a formal rule source, `expert_guidance` for supporting guidance, `local_policy` for project choices and `diagnostic` for observations. A page tier cannot make every sentence on a page binding.

## Pages Are Prose

The wiki is a wiki, not a ruleset. A page is condensed knowledge: connected explanation with the reasons and examples that let a reader work out a case the page never mentions, much as the source documents are written. Put the source in the sentence, for example `(EFSA guidance p39-40)`.

A person must be able to open any page, change or add a sentence in plain Markdown, and save it. Tooling serves the text. A check that forces writing into separately tagged statements, or that fails on a plain edit, is a defect in the tooling.

Every guidance, validation, reporting and maintenance page is in this form. Do not add statement tags, statement identifiers or a per-statement register to a page, and do not split a paragraph into separately labelled statements. Tables and numbered procedures stay where the content is reference data or a sequence.

No file carries statement tags, and the service has no rule register. The wiki also ships no structured rulebook: the former `policy-contract.md` was retired in API version 0.4.0 after its knowledge was confirmed on the guidance pages (issue #119).

Tests are of two kinds. The default run checks the software and takes what it expects from the pages as they are written, so rewording a page cannot fail it. Tests that read the wording of a page are marked `content` and stay out of the default run. `pytest -m content` runs them as a review, and CI reports the result without failing: a failure shows which earlier correction an edit touched, and the maintainer decides whether the page or the check is right. A new test of the software must not quote page wording; use `tests/wiki_samples.py`.

## Statement Evidence

State the source in the sentence or at the end of the paragraph it supports. Cite physical PDF pages. Split a recommendation from an obligation and a local inference from its evidence. Keep comparison rows and the conditions of a numbered business rule together where they have one basis. Keep page sources in sync with all cited files.

FoodEx2 definitions, annual changes, reporting instructions, validator behaviour, correspondence, supporting material and wiki decisions have separate source families. First match the scope and collection. A later forecast alone never changes an active warning into an error. Where two EFSA texts with the same scope give different rules, the later one applies, including a coding rule that first appears in a maintenance report; state what the earlier text had. A later example alone does not replace a general rule. Preserve conflicts and earlier editions explicitly. Use external catalogue and validator tools to establish current eligibility and implementation behaviour.

## Wiki Interpretations

A conclusion that goes further than its source must be visible as the wiki's own.

- Put it in its own sentence or paragraph that starts with `Wiki interpretation, not EFSA text:`.
- Do not place it before or inside a source citation that does not state it.
- Say what it rests on when that is not obvious, for example a scope note.
- Do not use it for a question the sources leave open. State the competing evidence together on the page, say that it is unresolved, and record the follow-up in `log.md`.

## Section Conventions

Not every page needs every section, but pages should follow recognizable patterns.

Recommended sections by page type:

- Guidance pages:
  - concise concept sections
  - worked examples when useful
  - `Relevant Policy`
  - `Relevant Business Rules`
- Validation pages:
  - rule summaries
  - severity or applicability notes
  - worked examples when useful
  - `Relevant Policy`
  - `Relevant Business Rules`
- Runtime pages:
  - purpose
  - execution order or always-on rules
  - references back to richer guidance pages
- Maintenance pages:
  - what changed
  - why it matters
  - links to affected guidance or validation pages

## Linking Rules

- Prefer inline links when one page directly depends on another concept.
- Use `related` in frontmatter for near neighbors.
- Add `Relevant Business Rules` only for `BRxx` rules that materially constrain the page.
- Use `Relevant Policy` to say in prose how the page fits the order of coding decisions, with links to the guidance pages that hold the neighbouring steps.
- Avoid backlink spam. The purpose is navigation, not exhaustiveness.

## Relationship Model

The wiki has a lightweight markdown-native relationship model.

It is graph-like, but it is not a separate graph database or a formal graph engine.

The current architecture intentionally keeps this graph markdown-authored. For the repo's current scale and rare-update pattern, improve links, summaries, graph traversal, and tests before adding an external graph store.

Today the main edge types are:

- `related` in frontmatter: explicit near-neighbor edges between pages.
- Inline `[[page]]` links in the body: conceptual dependency edges used inside explanations, examples, and rule references.
- `Relevant Policy`: edges from a page to the guidance pages that hold the neighbouring coding decisions.
- `Relevant Business Rules`: validator-layer edges from an operational page to `business-rules.md` and specific `BRxx` constraints.
- `index.md`: catalog and hub node that helps selectors and humans discover the first hop into the graph.

What this means in practice:

- The relationship model is authored in markdown, not in service code.
- The API reads and exposes the `related` frontmatter field directly.
- The selector also benefits from the inline links and section conventions because they make neighboring concepts legible inside retrieved page text.
- Generated graph views can be built from the same markdown without introducing a separate authoring format.
- Backlinks, adjacency maps, or graph traversal can be added later without changing how pages are authored.

See [[KNOWLEDGE_ARCHITECTURE]] for the runtime stance: compiled wiki pages are the durable knowledge layer; long-source indexes are ingest aids; graph expansion should be derived from markdown unless selector evidence proves that heavier infrastructure is needed.

## Runtime Serving Rules

- `/wiki/ask` is the compact guidance endpoint. It selects wiki pages, can add graph-expanded summary context, and returns a cited answer. Use it for strategy briefs, routing questions, and quick "what should I think about?" guidance.
- `/wiki/ask` callers may supply optional `selector_model` and `answerer_model` request fields to choose the page-selection and answer-synthesis models for that request. If omitted, the service uses the configured environment defaults. `claude*` models route to Anthropic, `gpt*` models route to OpenAI, and `gemini*` models route to the Gemini API.
- `/wiki/ask-rag` is the compact guidance endpoint for vector retrieval experiments. It accepts the same kind of natural-language question as `/wiki/ask`, plus `retrieval_mode: "wiki"` for `foodex2_wiki_markdown_v2` or `retrieval_mode: "source"` for `foodex2_source_docs_v2`. Its response shape matches `/wiki/ask` and adds embedding plus Qdrant trace metadata.
- `/wiki/context-pack` is the page-evidence endpoint. It returns prompt-ready pages and trace metadata for a downstream classifier.
- `RUNTIME_RULES.md` is a compact summary of the decision order and the rules common to every coding case. `context-pack` and other page-evidence prompt contexts attach it to every response; a reader who starts from the index opens it like any other page.
- `business-rules.md` is not automatically attached to every request. It should be reached through relevant pages and explicit need.
- `ask` and `ask-rag` answers are grounded in retrieved text, but they are not a replacement for catalogue term data, candidate retrieval, or validator output.
- `foodex2_wiki_markdown_v2` is an optional Qdrant collection built from the served markdown pages for retrieval A/B testing. Its payload mirrors wiki concepts (`page_name`, `category`, `heading_path`, `summary`, `source_path`, `sources`, `related`, and `content`) and must be rebuilt from markdown rather than edited directly.
- `foodex2_source_docs_v2` is an optional Qdrant collection built from immutable source files under `foodex2_docs/`. Its payload uses source-oriented fields (`source_file`, `source_path`, `source_suffix`, `location`, page/section metadata, and `content`) and is intended for source-audit or hybrid-retrieval experiments.

## Ingest Checklist

When adding or revising pages:

1. keep raw sources unchanged
2. update or create the right page type
3. set or refresh frontmatter
4. add inline cross-links
5. add `Relevant Business Rules` where material
6. add `Relevant Policy` where decision order matters
7. update `index.md`
8. run `python -m wiki_api.doctor`
9. update `log.md` if the change is material
