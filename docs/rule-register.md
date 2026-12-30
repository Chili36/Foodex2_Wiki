# Tracking FoodEx2 statements

> **Scope since 2026-12-30.** Wiki pages are prose and carry no statement tags (see `SCHEMA.md`, "Pages Are Prose"). The register now covers only `policy-contract.md`, `selection-policy.md` and `RUNTIME_RULES.md`. Examples below that name other pages or IDs such as `OCC-022` describe the earlier state. To find what the wiki says about a rule such as `CHEMON90_a`, search the pages.

Start with the exact question, its domain and collection year. For example, search for `CHEMON90_a`. The current copper preparation check is a warning in the supplied 2026 collection. The 2025 prediction for 2026 was superseded. The announced 2027 change is pending. These three entries have different meanings even though they refer to the same check.

## Find the evidence

Run from the repository root with its Python environment. These commands read the Markdown and verify accepted sources without using a model.

```bash
python -m wiki_api.rule_register --q CHEMON90_a
python -m wiki_api.rule_register --topic mixtures
python -m wiki_api.rule_register --kind conflict
python -m wiki_api.rule_register --status pending --review 2027
mkdir -p reports/rule-register
python -m wiki_api.rule_register --format html > reports/rule-register/index.html
python -m wiki_api.rule_register --format json > reports/rule-register/rules.json
```

Open the HTML locally. Filters combine. Expand a result for the full text, file and line numbers, source editions, supporting documents and dependencies. Regenerate after edits. JSON and HTML are disposable views.

The API reads the same Markdown at `GET /wiki/rules`. It accepts `id`, `q`, `source`, `family`, `scope`, `kind`, `collection`, `status`, `severity`, `topic` and `review`. Use `source` to include supporting citations and `family` for the primary basis. Search text is matched as a case-insensitive substring. For example, use `/wiki/rules?source=cm2026&severity=warning`. The API returns all matches. The doctor and CLI also check accepted files against their fingerprints.

The viewer uses `GET /wiki/pages/{page_name}?show_rules=true`. The default page response remains original Markdown. Coding packs and answers use compact inline references that survive clients retaining only the page text. Resolve an ID in the register for all its citations. The policy contract includes provenance on its entries. A request to `/wiki/ask` can supply `reporting_domain` and `collection_year`. For coding packs, give known facts in `context`. Context helps the model determine relevance. The service does not construct an entire past edition or guarantee the answerer follows each instruction.

## Interpret the source

| Primary family | What it establishes |
|---|---|
| `foodex2` | General classification, definitions, decision charts and examples from revision 2 |
| `maintenance` | Changes in an identified annual maintenance period. Check whether a later change supersedes them |
| `reporting` | Collection and domain instructions, checks, examples, mapping, recommendations and forecasts |
| `business` | Local validation notes or observed implementation behaviour, with version information in the text |
| `clarification` | A supplied reply on its specific question |
| `supporting` | Training, ANSES practice, presentations and lookup tables |
| `wiki` | Project policy, interpretation or synthesis, with the underlying documents linked where relevant |

A primary source can contain both requirements and examples. Determine the type of statement separately. `active` means the statement is retained for its stated scope. For a conflict it means the disagreement remains relevant. Other states are `historical`, `superseded` and `pending`. A reporting check on a submission field may have no effect on a food code. An earlier rule may remain applicable after later editions. Keep the catalogue and its hierarchy flags in their own service.

## Author a statement

Edit the guidance Markdown or `RUNTIME_RULES.md`. Immediately precede each paragraph, list item, comparison table or numbered BR definition with one marker, as in the actual copper record.

```md
<!-- rule: OCC-022 cm2026:41,137 chemmon check severity=warning collection=2026 topic=copper review=2027 replaces=OCC-023 -->
```

1. Keep the ID stable when correcting wording or moving the same statement. When its meaning changes, retain the previous entry, mark it superseded and link it from the new one. Use `depends=BASE-030` for an interpretation affected by a change in that statement. Links can contain comma-separated IDs. Keep dependencies acyclic.
2. Put the primary source first. A primary PDF citation requires physical page numbers or ranges. Use `+` for supporting sources, for example `wiki+core:18-19`. Assign local conclusions to `wiki`. Register accepted files in [rule-sources.json](rule-sources.json) and PDFs in [monitored-publications.json](monitored-publications.json). List the files in the page frontmatter.
3. Give the scope and kind separately. Use the vocabularies in [rules.py](../wiki_api/rules.py). Reserve `requirement` for a reporting obligation. Use `recommendation`, `example`, `check`, `conflict`, `interpretation` or `policy` as appropriate. Split claims with different authority, dates or effects. Keep a table as one entry only if its rows share their basis. Keep conditions and exceptions with the rule.
4. Add collection, severity and review year where applicable. A single cited ChemMon edition supplies the collection in a ChemMon domain unless explicitly specified. A forecast needs a review year and a pending or superseded state. A review date alone cannot promote a forecast.
5. Put operative guidance below a section heading. Titles, page introductions, navigation, fenced configuration and selector instructions are outside statement counting. Keep decision rules in registered sections. A page may mix sources. Its tier is a summary.
6. Run `python -m wiki_api.doctor --strict-warnings`, the register, affected tests and the [publication replay](publication-monitor.md). Inspect the wording and examples against the source before refreshing a snapshot. Checks detect missing labels and broken references. A well-formed citation alone cannot prove the interpretation.

## How much text reaches the reader

- Intake splits the source and selected wiki into batches and compares every range. Lint takes whole selected pages. Use `--dry-run` before a paid review and `--include-log` when the complete log matters.
- Coding packs keep all sections of selected coding pages. The separate maintenance and orientation collections remain available through literal search, page lookup and questions. A selector still decides relevance. A caller can request a smaller page budget explicitly.
- Search results are previews. Fetch the page to read its full context. Vector lookup is a nearest-neighbour experiment. The chunk size is a grouping target. One row or attributed rule may exceed it. Rebuild derived indexes after Markdown changes.
- Provider context windows, required output budgets, HTTP timeouts, downstream host settings and download safety checks still apply. The service rejects incomplete provider output. A host can separately shorten a successful response.
