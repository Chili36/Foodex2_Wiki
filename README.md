# FoodEx2 LLM Knowledge Base

A curated Markdown knowledge base and retrieval API for EFSA FoodEx2 coding guidance and validation policy.

The project keeps immutable source documents separate from concise, linked topic pages that are easier for humans and language models to retrieve, cite, and maintain.

## Status: Beta

The Markdown knowledge layer, maintenance checks, and four ways of using the wiki through the API are ready for integration testing and supervised production use:

| Endpoint | Use it for | Who chooses the pages |
| --- | --- | --- |
| `GET /wiki/index`, then `GET /wiki/pages/{page_name}` | Reading the wiki as it is written: the index first, then the pages the case needs | The reader, from the index and the links on each page |
| `POST /wiki/ask` | A short, cited guidance brief | The service: LLM page selection over curated wiki pages |
| `POST /wiki/ask-rag` | The same answer shape with vector retrieval | The service: Qdrant over curated wiki pages or raw sources |
| `POST /wiki/context-pack` | Prompt-ready page evidence for a downstream model | The service: LLM page selection plus deterministic coverage rules |

Reading from the index is the way the wiki is meant to be used (see [Principles](#principles)). The other three are kept for callers with a fixed pipeline, and they answer from the same pages.

The service provides guidance and evidence, not authoritative catalogue lookup or final validation. DMT and other downstream callers should keep candidate search, code construction, and validator checks in their own pipeline.

`/wiki/policy-pack` remains an experimental surface. The service does not construct final codes: `/wiki/solve` was removed in API version 0.3.0, and the `policy_contract` response field and `GET /wiki/rules` in 0.4.0.

## Principles

The FoodEx2 wiki is a human-readable, human-editable, interconnected body of condensed knowledge derived from authoritative source documents. People and AI maintain it together, and either can navigate it. It follows the LLM wiki pattern: immutable sources, written pages, an `index.md` that says what each page covers, and a `log.md`.

- **The wiki explains. The agent decides. The validator checks.** The wiki holds knowledge. It does not construct codes and it is not a rules engine.
- **Pages are prose.** A page is connected explanation with reasons and examples, written much as the source documents are, so a reader can work out a case the page never mentions. The source is cited in the sentence it supports.
- **A person can edit any page.** Open a page, change or add a sentence in plain Markdown, save. No check fails because a sentence was reworded. A check that does is a defect in the check.
- **The index is the way in.** A reader starts from `index.md`, opens the pages the case needs and follows their links. Nothing has to choose pages on the reader's behalf, although `/wiki/context-pack` still does so for callers that want it.
- **Sources stay as published.** Where sources disagree, the page says so and the disagreement stays open until a source settles it.
- **Tooling serves the text.** Markdown is the authored truth. Indexes, graphs and API responses are derived from it and can be rebuilt.

[SCHEMA.md](SCHEMA.md) holds the working rules that follow from these.

### December 2026: a wrong turn and the way back

On 29 December 2026 we merged a change (#101) that gave every statement on a page its own tag and identifier and recorded them in a rule register, so that each statement could be traced to its source. The aim was sound and the audit behind it found real errors. The form was a mistake. Pages turned into lists of separately labelled statements, tests failed when a sentence was reworded, and a person could no longer simply edit a page. The wiki was becoming a rulebook.

On 30 December we reversed the form and kept the corrections:

- All 38 guidance pages were rewritten as prose with their sources cited in the text (#111 to #116).
- Tests were divided into software checks, which take what they expect from the pages as written, and a content review that reports and never blocks (#117, #123).
- The remaining tags, the rule register and the separate policy contract were retired, after confirming that the contract's knowledge was on the guidance pages (#118, #121, #122). The `/wiki/solve` endpoint was removed (#120). These are API versions 0.3.0 and 0.4.0.

What this cost: a changed publication is no longer traced automatically to the statements it affects, and there is no generated list of pending forecasts or open conflicts. Those statements are on the pages, and finding them is a reading task again.

The history keeps both forms. Anyone who wants to see why per-statement tagging was dropped can read a page as it stood after #101.

## Architecture

```mermaid
flowchart LR
    S["EFSA sources and validator rules"] --> W["Curated Markdown wiki"]
    W --> I["/wiki/index and /wiki/pages"]
    I --> N["Reader or agent that chooses its own pages"]
    W --> A["/wiki/ask"]
    W --> C["/wiki/context-pack"]
    W --> Q["Derived Qdrant indexes"]
    Q --> R["/wiki/ask-rag"]
    A --> B["Cited guidance brief"]
    R --> B
    C --> P["Downstream model prompt"]
```

Markdown is the authored source of truth. Qdrant collections, graph views, and API projections are rebuildable derived artifacts.

## Current Runtime Defaults

- Page selector: `jev-1.13.0` (TypeSafe)
- Answerer for `/wiki/ask` and `/wiki/ask-rag`: `claude-sonnet-5-5`
- The selector keeps all relevant picks unless the caller sets `max_pages`.
- `/wiki/ask` graph expansion: off
- For `/wiki/context-pack`, an explicit budget includes `RUNTIME_RULES.md` and the three required roles.
- `/wiki/ask`: `index.md` is available to the selector as catalogue metadata but is not returned as answer evidence
- Anthropic selector prompts: stable instructions, tools, and page catalogue use five-minute prompt caching

Request-level `selector_model` and `answerer_model` values override the configured defaults where supported. Runtime traces report models, timings, token use, selected pages, and Anthropic cache reads/writes.

## Quick Start

Requires Python 3.12 or later.

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

For the default selector and answerer, configure:

```bash
TYPESAFE_API_KEY=...
ANTHROPIC_API_KEY=...
WIKI_CONTEXT_MODEL=jev-1.13.0
WIKI_ANSWERER_MODEL=claude-sonnet-5-5
```

Bring your own API keys and models. `WIKI_CONTEXT_MODEL` sets the page picker;
`WIKI_ANSWERER_MODEL` sets the answerer. For example, set
`WIKI_CONTEXT_MODEL=claude-sonnet-5` and provide `ANTHROPIC_API_KEY` to use
Sonnet for page selection. Existing Anthropic, OpenAI, Gemini and LM Studio
overrides remain supported. Model resolution uses the endpoint setting, then
`WIKI_LIBRARIAN_MODEL`, then the built-in default; the explicit context setting
in `.env.example` selects Jev independently of the shared librarian model.
Jev requires `TYPESAFE_API_KEY`; missing credentials or invalid provider responses
return an actionable error. It only selects pages.

Model APIs with optional output budgets use their own defaults. Anthropic requires a positive allowance. Set `WIKI_ANTHROPIC_MAX_TOKENS` to specify it across the service and maintenance tools. An explicit allowance is never doubled.
By default Sonnet 5.5 answers allow 8,192 output tokens for thinking plus the final JSON.
A token-limited response is retried once with up to 16,384 tokens; request
usage and timing include both attempts. A second truncation returns a clear
service error. `/wiki/ask` forwards `answerer_reasoning_effort` to Anthropic
as well as supported OpenAI and LM Studio models. Omitting it retains the
provider default.

The [page-picker decision](docs/jev-page-picker.md) records the speed and quality
comparison behind this default.

Start the API:

```bash
uvicorn wiki_api.app:app --reload --port 8010
```

Then open:

- Health: `http://127.0.0.1:8010/health`
- OpenAPI: `http://127.0.0.1:8010/docs`
- Wiki viewer: `http://127.0.0.1:8010/wiki/view`
- Graph viewer: `http://127.0.0.1:8010/wiki/graph-view`

Example guidance request:

```bash
curl -s http://127.0.0.1:8010/wiki/ask \
  -H 'Content-Type: application/json' \
  -d '{
    "question": "What should I consider when reporting sheep urine?",
    "include_page_content": false
  }'
```

The canonical request and response contracts are published at `GET /openapi.json`.

## Local MCP Pilot

The optional read-only MCP adapter exposes search, page retrieval, coding context,
and cited guidance to stdio-capable AI assistants. It forwards requests to the
existing local API and preserves its evidence, page limits, and model settings.

```bash
.venv/bin/python -m pip install -r requirements-mcp.txt
.venv/bin/python scripts/check_wiki_mcp.py
```

The check requires the API running on port 8010 and makes no model calls. See
[the MCP pilot guide](docs/mcp-pilot.md) for host configuration, tool contracts,
revision metadata, and the optional live check with model calls.

## Choosing an Endpoint

Read the wiki directly when the reader, a person or an agent, can decide what it needs. `GET /wiki/index` returns `index.md`, which says what each page covers. `GET /wiki/pages/{page_name}` returns a whole page, and its `[[links]]` name the related pages. No model call is made and nothing is selected on the reader's behalf.

The remaining endpoints select pages for the caller.

Use `/wiki/ask` when a compact strategy brief should guide candidate search or downstream reasoning. It selects curated pages, synthesizes an answer, and returns direct citations.

Use `/wiki/ask-rag` to compare vector retrieval with page selection. Set `retrieval_mode` to:

- `wiki` for the curated Markdown collection
- `source` for immutable source-document chunks

For wiki retrieval, `retrieval_strategy: "diverse_pages"` treats `limit` as a unique-page budget. The compatibility default remains `legacy_topk`.

Use `/wiki/context-pack` when another model will do the principal reasoning. It returns `RUNTIME_RULES.md`, selected guidance pages, and trace metadata without synthesizing a final answer.

Page selection, literal search and context delivery have no default result cap. Optional `max_pages` or search `limit` values set a budget. A coding pack needs at least four slots for runtime, base, facet and validation. Graph expansion is opt-in. Selected coding pages include the complete body, with worked examples, source references and appendices. Larger contexts can cost more. Model context windows and caller-side tool limits still apply.

The experimental vector route uses `limit` for nearest results (default seven). Required pages are added separately, so a required backfill cannot evict the only domain evidence.

## Source and rule tracking

Wiki pages are prose with the source stated in the sentence. There is no rule register and no structured policy contract: both were retired in API version 0.4.0. The [publication monitor](docs/publication-monitor.md) links changed evidence back to the pages that cite it. The [December review](reports/guidance-repair/2026-12-28/review.md) records corrections and outstanding disagreements. Controlled terminology stays in the catalogue service.

## Qdrant RAG

`/wiki/ask-rag` requires Qdrant and a Voyage embedding key:

```bash
VOYAGE_API_KEY=...
QDRANT_URL=http://127.0.0.1:6333
```

Build or refresh the curated wiki collection:

```bash
.venv/bin/python scripts/index_wiki_qdrant.py \
  --collection foodex2_wiki_markdown_v2 \
  --delete-orphans
```

Build the separate raw-source collection when source-level comparison is needed:

```bash
.venv/bin/python scripts/index_source_qdrant.py \
  --collection foodex2_source_docs_v2 \
  --recreate
```

Check whether the live wiki index matches the current Markdown:

```bash
.venv/bin/python scripts/wiki_rag_status.py
# or
.venv/bin/python -m wiki_api.doctor --check-rag-index
```

The same deterministic status is exposed at `GET /wiki/rag/status`.

## Model and RAG Evaluation

Compare answer models while holding the question constant:

```bash
.venv/bin/python scripts/wiki_ask_model_sweep.py \
  --question "What should I think about when reporting chicken plasma in VMPR?" \
  --selector-model jev-1.13.0 \
  --answerer-models claude-sonnet-5,claude-haiku-4-5,gpt-5.6-terra,gpt-5.6-luna \
  --max-pages 7
```

Compare `/wiki/ask` with `/wiki/ask-rag` on reviewed DMT questions:

```bash
.venv/bin/python scripts/wiki_ragas_eval.py \
  --cases evals/wiki-rag/dmt_end_to_end_cases.json \
  --label dmt-comparison \
  --answerer-models claude-sonnet-5,claude-haiku-4-5,gpt-5.6-terra,gpt-5.6-luna \
  --only-reviewed \
  --dry-run
```

Always inspect the dry run before removing `--dry-run`; endpoint calls and judge-model calls multiply across cases, endpoints, and models. See [evals/wiki-rag/README.md](evals/wiki-rag/README.md) for dataset rules, scoring, and result interpretation.

Source-driven coverage evaluation is separate from these witness tests. It generates
versioned questions from authoritative EFSA documents, treats gaps as the output rather
than a merge failure, and defaults to local LM Studio models. See
[evals/coverage/README.md](evals/coverage/README.md).

## Local Models

The API can route LLM work through an OpenAI-compatible LM Studio server:

```bash
WIKI_LLM_PROVIDER=lmstudio
WIKI_LMSTUDIO_BASE_URL=http://127.0.0.1:1234/v1
WIKI_LMSTUDIO_MODEL=your-local-model-id
```

When this provider is enabled, the local model replaces endpoint-specific hosted model defaults. Page-selection and policy-pack flows require reliable tool calling.

## Repository Layout

```text
foodex2_docs/          Immutable source documents
raw/efsa-guidance/     Curated topic and validation pages
wiki_api/              FastAPI retrieval service
evals/                 Reviewed evaluation datasets and methodology
scripts/               Indexing, evaluation, and maintenance utilities
reports/               Generated audit and evaluation output
index.md               Content catalogue: where a reader starts
RUNTIME_RULES.md       Compact summary of the decision order and common rules
log.md                 Chronological knowledge-base changes
```

## Updating the Wiki

1. Preserve new source documents under `foodex2_docs/`.
2. Register accepted editions, then update the relevant pages in plain Markdown, with the source in the sentence.
3. Update `index.md` when pages are added, removed, renamed, or re-scoped.
4. Record material semantic changes in `log.md`.
5. Rebuild the Qdrant wiki index if prompt-facing Markdown changed.
6. Run the doctor and tests.

```bash
.venv/bin/python -m wiki_api.doctor
.venv/bin/pytest -q
```

The doctor checks catalogue registration, links, page categories, prompt projections,
graph connectivity, source references, and source-coverage review status. Every run
reports specific findings from the saved semantic audit and flags stale evidence.
Missing reviews and citation/page counts do not produce coverage warnings. See
[Maintenance Workflow](MAINTENANCE_WORKFLOW.md) for the explicit deeper-audit workflow
and [the initial scoped audit](reports/source-coverage/2026-09-30.md) for concrete gaps;
`--format json` includes the recorded findings and source roles. Semantic changes should remain
human-reviewed; maintenance automation reports drift but does not rewrite or merge knowledge.

## Operations

Install the versioned macOS LaunchAgent for a persistent local service:

```bash
./deploy/launchd/install-foodex2-wiki-launchagent.sh
```

The installer prints the reload commands. Service output is written to:

```text
/tmp/foodex2_wiki_8010.out.log
/tmp/foodex2_wiki_8010.err.log
```

## Documentation

- [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md): project rationale
- [KNOWLEDGE_ARCHITECTURE.md](KNOWLEDGE_ARCHITECTURE.md): knowledge and retrieval architecture
- [WIKI_ARCHITECTURE_FOR_MODELS.md](WIKI_ARCHITECTURE_FOR_MODELS.md): model-facing system map
- [INGEST_WORKFLOW.md](INGEST_WORKFLOW.md): source-ingest procedure
- [MAINTENANCE_WORKFLOW.md](MAINTENANCE_WORKFLOW.md): deterministic and LLM-assisted maintenance
- [SCHEMA.md](SCHEMA.md): page metadata and linking conventions
- [log.md](log.md): chronological changes and historical operational notes

## Related Projects

- [DMT](https://github.com/Chili36/DMT): downstream application consuming wiki guidance and context
- [automatic-couscous](https://github.com/Chili36/automatic-couscous): FoodEx2 validator supplying operational rule context
- [Chemmon_Wiki](https://github.com/Chili36/Chemmon_Wiki): companion Chemical Monitoring guidance wiki

## Scope

The beta focuses on FoodEx2 coding guidance and validation logic. It does not cover the full EFSA data-submission workflow, and the discontinued Smart Coding App is intentionally excluded.

## License

Copyright (c) 2026 David Foster. The code is licensed under the [EUPL-1.2](LICENSE) and the wiki content under [CC BY-SA 4.0](LICENSE-CONTENT). EFSA source documents and other third-party material keep their own terms. See [NOTICE](NOTICE) for which files fall under which licence.
