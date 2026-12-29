# FoodEx2 publication monitoring

This is a maintenance job for guidance and annual reports. It produces evidence and an assessment for review. It has no write path to the wiki, validator, terminology database, saved doctor audit or accepted source register. It does not import the coding agent or invoke a language model. A separate scheduled Codex review can interpret the results. It uses a Codex run each time it executes.

## Scope

The [register](monitored-publications.json) pins the original PDFs by SHA-256. It separates reporting year or revision from publication and deposit dates.

| Source | Detection |
|---|---|
| [EFSA data standardisation](https://www.efsa.europa.eu/en/data/data-standardisation) | Discover new core guidance, maintenance reports, training and webinar slide links. The initial register includes the 2015 revision, nine maintenance reports, the training report and two slide decks. |
| [EFSA chemical monitoring](https://www.efsa.europa.eu/en/resources/data-collection-chemicals) | Check for the current ChemMon guide. Keep checking the registered earlier edition by DOI when it leaves the index. |
| [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) and public publisher links | Check registered and new DOIs for title, description, deposit and update metadata. Ignore reindexing and citation counts. Try the full public PDF and distinguish unavailable text from identical content. |
| [ANSES FoodEx2 guidance](https://doi.org/10.5281/zenodo.15193352) | Resolve the latest record in this guide's Zenodo version history. Verify collection, version, revision and file checksum. Check a replacement download against the published size and checksum. |
| VMPR mapping guidance | Local PDF only. No public release index was established for this document. |

This list covers the 17 PDF sources in the audited revision. The other four files are local correspondence, validation documentation and two formats of a scallop lookup. Controlled terminology releases and validator updates have their own owners. The job can flag a coding instruction in an annual report even when no code is mentioned.

## Run

Use Python 3.11 or later, curl and Poppler's `pdfinfo` and `pdftotext`. Run from the checkout containing this module. The register follows the module. `--root` selects the checkout holding the live wiki and its approved PDFs. Supply an explicit state directory when reading a different checkout.

```sh
python3 -m wiki_api.publication_monitor --scan
python3 -m wiki_api.publication_monitor --replay
python3 -m wiki_api.publication_monitor --candidate /path/to/updated.pdf \
  --family chemmon --against /path/to/earlier.pdf
```

The first command performs public HTTPS reads. The other two work offline. For a first edition, omit `--against`. The available families are `chemmon`, `foodex2`, `maintenance` and `training`. A candidate comparison cannot advance the scan checkpoint. The historical replay compares the last two annual editions in each series and rechecks the core guide against the wiki without treating it as new.

The default output is `reports/publication-monitor/`, ignored by Git. Each run keeps its dated report under `runs/`. Files in `evidence/` are named by content digest and shared across runs. Keep this directory private. It holds original publications and full local evidence. The latest summaries are `latest.md`, `replay.md` and `candidate.md`, with corresponding JSON. Never publish the cache as a repository artifact.

A scan with no outstanding retrieval or extraction errors exits 0, even when it identifies a change. Exit 1 means an incomplete check with a report. Exit 2 indicates a setup or execution failure. Check the report timestamp before using it. Source failures are recorded independently so a single failed index cannot clear another publication's pending review.

## Interpreting a report

1. Inspect the evidence column. **Metadata only** means a silent PDF replacement at the same DOI may escape detection. A changed deposit can be a bibliographic correction. A new or changed notice without a readable PDF stays pending. Any accessible publisher abstract and the pages citing the prior edition help locate the subject. Neither establishes the new rule.
2. Follow the links to the old and new passages, page numbers and matched wiki lines. Review all priority levels and the complete normalized text differences if the subject warrants it. The ranking is a heuristic. It is not a measurement of agent accuracy. Existing examples that conflict with an operational instruction are listed separately from changed passages.
3. Check when a statement applies. An annual maintenance report records a set of changes. Omitting an earlier rule from the next report does not repeal it. For ChemMon, distinguish active rule severity from a proposed change in a future collection. Preserve effective dates and unresolved source conflicts.
4. Verify tables, images and short pages visually. Physical page counts are checked even for blank pages. The comparison normalizes layout and facet order, and maps text and likely coding implications to the current guidance. Reflow can still create misleading differences. A missing lexical match cannot prove an omission.
5. For a pending download, place an authorised PDF at the exact `inbox/` filename printed in the report. The next scan checks that file. Keep the approved original in place. Remove a stale inbox override after review. The download guard rejects files over 64 MiB in full. Offline candidate comparisons can use a larger complete local file.

## Baselines and review

The publication register is independent of the smaller test coverage manifest. A newly discovered item remains under review across scans until an accepted source update records it. When a later, separately authorised ingest is complete, retain the previous edition, add the new source path, digest, family, applicable edition and identity, and copy the verified metadata and listing title from the scan. For an in-place revision with the same DOI, replace its active pointer while retaining the historic file and audit record. Update registered listing expectations for retired links. Rerun the scan and test the affected examples. An annual maintenance report may change general guidance without mentioning an existing page or code by name.

No source content is sent to a paid model by the command. No wiki edit, pull request or merge is part of this job.

## Trace a change to coding guidance

The [rule register](rule-register.md) connects changes to PDF locations using the exact accepted document hash. The monitor also checks rule numbers and same-checkout text matches, then follows explicit dependencies. Review the reasons under `rule_links` and the page, scope and status under `affected_rules` in the assessment JSON. Unranked differences are retained. The absence of a match leaves the new text to review. A match identifies a possible effect, without changing a rule or promoting a forecast.

To review an older running wiki alongside a proposed register, run the new monitor from the proposal's checkout and supply `--root /path/to/running-wiki --reference-rules /path/to/proposal --state-dir /path/to/existing-state`. Append `--replay` for an offline comparison or `--scan` for the regular check. The report labels the separate proposal and keeps its line numbers separate. Once the inspected wiki has its own register, it takes precedence. Keep the same state directory to preserve the history of the weekly scan.
