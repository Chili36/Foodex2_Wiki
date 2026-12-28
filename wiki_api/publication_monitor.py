"""Discover EFSA publications and prepare evidence for a read-only wiki review."""

from __future__ import annotations

import argparse
import hashlib
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from . import rules
from .rule_impact import Dependencies
from .publication_impact import assess
from .publication_sources import (
    FETCH_ERRORS,
    PublicReader,
    digest,
    identity,
    metadata,
    publication_pdf,
    scan_indexes,
    zenodo_release,
)

REGISTER = Path(__file__).resolve().parents[1] / "docs/monitored-publications.json"
FAMILIES = ("maintenance", "foodex2", "chemmon", "training")


def _json(data) -> bytes:
    return (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()


def _write(path: Path, content: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        handle.write(content)
    Path(handle.name).replace(path)


def _pages(path: Path) -> list[str]:
    """Cross-check physical pages. Keep empty segments so citations remain stable."""

    def run(*cmd):
        return subprocess.run(
            cmd, check=True, timeout=120, capture_output=True, encoding="utf-8"
        ).stdout

    info = run("pdfinfo", str(path.resolve()))
    count = re.search(r"^Pages:\s+(\d+)", info, re.M)
    text = run("pdftotext", "-layout", str(path.resolve()), "-")
    pages = text.removesuffix("\f").split("\f")
    if not count or len(pages) != int(count[1]) or not text.strip():
        raise ValueError(
            f"PDF text or page count is incomplete for {path.name}. Check visually."
        )
    return pages


def _wiki(root: Path) -> dict[str, str]:
    files = sorted((root / "raw/efsa-guidance").glob("*.md"))
    if not files:
        raise ValueError(f"No guidance pages found under {root}")
    return {
        p.name: p.read_text(encoding="utf-8")
        for p in [*files, root / "RUNTIME_RULES.md"]
    }


def predecessor(record: dict, baseline: list[dict]) -> dict | None:
    """Compare like editions first. Publication year can differ from reporting year."""
    for item in baseline:
        if identity(item) == identity(record):
            return item
    if record["family"] == "training":
        return None  # The report and the two slide decks are independent works.
    matches = [
        r
        for r in baseline
        if r["family"] == record["family"] and not r.get("local_only")
    ]
    if record["edition"]:

        def version(edition):
            return tuple(map(int, re.findall(r"\d+", edition)))

        matches = [
            r for r in matches if version(r["edition"]) <= version(record["edition"])
        ]
        return max(matches, key=lambda r: version(r["edition"]), default=None)
    return matches[-1] if matches else None


class Review:
    """A check never advances the reviewed baseline or rewrites any source."""

    def __init__(self, root: Path, state: Path, reference_rules: Path | None = None):
        self.root, self.state = root, state
        self.wiki = _wiki(root)
        self.wiki_hash = digest(_json(self.wiki))
        # A proposed register can be reviewed alongside an older live checkout.
        # Prefer the live register as soon as the wiki has one.
        self.dependencies = None
        self.rule_context = None
        current = (root / rules.SOURCES).exists()
        if current or reference_rules is not None or any("<!-- rule:" in s for s in self.wiki.values()):
            location = root if current or reference_rules is None else reference_rules
            separate = location.resolve() != root.resolve()
            files = _wiki(location) if separate else self.wiki
            self.dependencies = Dependencies(location, files, separate=separate)
            self.rule_context = {
                "checkout": "separate proposal" if separate else "inspected wiki",
                "wiki_sha256": digest(_json(files)),
                "rules": len(self.dependencies.rows),
                "sources_sha256": digest((location / rules.SOURCES).read_bytes()),
            }
        self.issues = []
        self.rows = []
        self.sources = []

    def archive(self, data: bytes, suffix: str) -> Path:
        path = self.state / "evidence" / f"{digest(data)}.{suffix}"
        if not path.exists():
            _write(path, data)
        elif digest(path.read_bytes()) != digest(data):
            raise ValueError(f"Damaged cached evidence {path.name}")
        return path

    def _baseline_file(self, record: dict) -> Path:
        """Always compare to the pinned original, even if a local PDF was replaced."""
        key = record["sha256"]
        path = self.state / "evidence" / f"{key}.pdf"
        if path.is_file() and digest(path.read_bytes()) == key:
            return path
        content = (self.root / record["path"]).read_bytes()
        if digest(content) != key:
            raise ValueError(
                f"Original with checksum {key} required for {record['path']}"
            )
        return self.archive(content, "pdf")

    def compare(self, row: dict, previous: Path | None, candidate: Path) -> None:
        before = _pages(previous) if previous else []
        after = _pages(candidate)
        expected = row.get("source", {}).get("doi")
        if expected:
            # Reject a different document before assigning findings to this DOI.
            first_page = "".join(after[0].lower().split())
            printed = re.findall(
                r"10[.]2903/sp[.]efsa[.]20[0-9]{2}[.]en-[0-9]+", first_page
            )
            if printed and expected not in printed:
                raise ValueError(f"PDF cover lists {printed[0]} instead of {expected}")
            if not printed:
                row["identity_check"] = (
                    "No supporting publication DOI found on the cover. Verify file identity."
                )
        short = {
            label: [i for i, p in enumerate(pages, 1) if len(" ".join(p.split())) < 250]
            for label, pages in (("old", before), ("new", after))
        }
        row["short_pages"] = short
        if any(short.values()):
            row["visual_check"] = (
                "Check short or empty pages, screenshots and tables against the PDF."
            )
        result = assess(before, after, self.wiki, row["family"])
        if self.dependencies:
            self.dependencies.trace(result, previous.stem if previous else None, candidate.stem)
            row["linked_rule_count"] = len(result["affected_rules"])
            result["rule_context"] = self.rule_context
        if row.get("identity_check"):
            self.issues.append(row["identity_check"] + " " + row["title"])
        row["summary"] = result["summary"]
        row["review_notes"] = self.archive(_notes(row, result), "md").name
        row["assessment"] = self.archive(_json(result), "json").name
        row["baseline_sha256"] = previous.stem if previous else None
        row["candidate_sha256"] = candidate.stem
        row["status"] = "review"

    def _check(self, item, original, baseline, fetch, row):
        key = identity(item)
        signals = row["signals"]
        if not original:
            signals.append("New publication")
        elif item.get("title") and original.get("listing_title") != item["title"]:
            signals.append("EFSA listing title changed")
        if item.get("doi"):
            try:
                current = metadata(item["doi"], fetch, include_abstract=True)
                abstract = current.pop("abstract")
                row["metadata"] = current
                if original:
                    prior = original["metadata"]
                    for field in ("description_sha256", "deposited", "notices"):
                        if prior[field] != current[field]:
                            signals.append(f"Crossref {field} changed")
                            row["previous_metadata"] = prior
                if current["notices"]:
                    signals.append("Publisher notice or relationship requires review")
                if signals and abstract:
                    # An abstract may suggest a subject. It cannot establish a changed rule.
                    row["abstract_evidence"] = self.archive(
                        abstract.encode(), "txt"
                    ).name
            except FETCH_ERRORS as exc:
                row["status"] = "pending"
                self.issues.append(f"Could not verify metadata for {key} ({exc})")

        prior = original or predecessor(item, baseline)
        if prior:
            row["against"] = prior["path"]
            if self.dependencies:
                row["citing_rules"] = self.dependencies.citing(prior["sha256"])
            citation = " ".join(Path(prior["path"]).name.casefold().split())
            row["citing_pages"] = [
                page
                for page, text in self.wiki.items()
                if citation in " ".join(text.casefold().split())
            ]
        if original:
            local = self.root / original["path"]
            if not local.exists():
                row["status"] = "pending"
                self.issues.append(f"Missing registered document {local.name}")
            elif digest(local.read_bytes()) != original["sha256"]:
                row["access"] = "local PDF"
                signals.append("Local source replaced")
                self.compare(
                    row,
                    self._baseline_file(original),
                    self.archive(local.read_bytes(), "pdf"),
                )
                return
            else:
                self._baseline_file(original)

        # A supplied file can complete a pending publisher check. Its name is
        # derived from the DOI or URL, never from untrusted remote path text.
        incoming = self.state / "inbox" / (digest(key.encode()) + ".pdf")
        if item.get("local_only") and not incoming.is_file():
            row["access"] = "local file only"
            if not (self.root / item["path"]).is_file():
                row["status"] = "pending"
            return
        if incoming.is_file():
            content = incoming.read_bytes()
            row["access"] = "local inbox"
        else:
            try:
                if item.get("concept"):
                    release, url = zenodo_release(item, fetch)
                    row["metadata"] = release
                    if release == item["metadata"]:
                        row["access"] = "Zenodo version and file checksum"
                        return
                    signals.append("Zenodo version or metadata changed")
                    row["previous_metadata"] = item["metadata"]
                    content = publication_pdf({"url": url}, fetch)
                    actual = hashlib.md5(content, usedforsecurity=False).hexdigest()
                    if (
                        len(content) != release["size"]
                        or release["checksum"] != "md5:" + actual
                    ):
                        raise ValueError("Zenodo file length or checksum mismatch")
                else:
                    content = publication_pdf(item, fetch)
                row["access"] = "public PDF"
            except FETCH_ERRORS as exc:
                row["access"] = "metadata only" if row.get("metadata") else "unverified"
                row["pdf_problem"] = str(exc)
                row["inbox"] = incoming.name
                if signals or not row.get("metadata"):
                    row["status"] = "pending"
                    self.issues.append(f"Full document unavailable for {key} ({exc})")
                return

        candidate = self.archive(content, "pdf")
        row["candidate_sha256"] = candidate.stem
        if original and original["sha256"] == candidate.stem:
            if signals:
                row["status"] = "notice"
            return
        if original:
            signals.append("PDF bytes changed")
        self.compare(row, self._baseline_file(prior) if prior else None, candidate)

    def scan(self, baseline: list[dict], fetch) -> None:
        def save(body, suffix):
            self.sources.append(self.archive(body, suffix).name)

        listed, errors = scan_indexes(fetch, save)
        self.issues.extend(errors)
        registered = {identity(item): item for item in baseline}
        if len(registered) != len(baseline) or not baseline:
            raise ValueError("Invalid or duplicate publication identity in register")
        # A removed listing can reflect index rotation. Continue to verify its
        # DOI, and retain unresolved discoveries even after a link disappears.
        last = self.state / "latest.json"
        pending = {}
        if last.exists():
            for old in json.loads(last.read_text(encoding="utf-8"))["publications"]:
                if old["id"] not in registered:
                    pending[old["id"]] = old["source"]
        for key in dict.fromkeys([*listed, *registered, *pending]):
            original = registered.get(key)
            item = listed.get(key) or original or pending[key]
            row = {
                "id": key,
                "family": item["family"],
                "source": item,
                "edition": item.get("edition") or (original or {}).get("edition", ""),
                "title": item.get("title")
                or item.get("listing_title")
                or item.get("path"),
                "listed": key in listed,
                "status": "unchanged",
                "signals": [],
            }
            if key not in listed and item.get("listing_title") and not errors:
                row["signals"].append(
                    "Previously listed publication absent from EFSA index"
                )
            self.rows.append(row)
            try:
                self._check(item, original, baseline, fetch, row)
            except (
                OSError,
                ValueError,
                KeyError,
                TypeError,
                subprocess.SubprocessError,
            ) as exc:
                row["status"] = "pending"
                self.issues.append(f"Could not assess {key} ({exc})")

    def offline(self, old: Path | None, new: Path, family: str) -> None:
        row = {
            "family": family,
            "title": new.name,
            "against": old.name if old else None,
            "status": "pending",
            "signals": ["Local comparison"],
            "access": "local PDF",
        }
        self.rows.append(row)
        before = self.archive(old.read_bytes(), "pdf") if old else None
        self.compare(row, before, self.archive(new.read_bytes(), "pdf"))

    def finish(self, mode: str) -> Path:
        stamp = datetime.now(timezone.utc)
        record = {
            "checked_at": stamp.isoformat(),
            "mode": mode,
            "wiki_sha256": self.wiki_hash,
            "rule_context": self.rule_context,
            "wiki_files": sorted(self.wiki),
            "index_snapshots": self.sources,
            "issues": self.issues,
            "publications": self.rows,
        }
        label = "latest" if mode == "scan" else mode
        report = render(record, self.state).encode()
        # The scan checkpoint is separate from tests and local comparisons.
        path = self.state / "runs" / (stamp.strftime("%Y%m%dT%H%M%S.%fZ") + "-" + mode)
        _write(path / "report.json", _json(record))
        _write(path / "report.md", report.replace(b"](evidence/", b"](../../evidence/"))
        _write(self.state / (label + ".md"), report)
        _write(self.state / (label + ".json"), _json(record))
        return self.state / (label + ".md")


def _plain(text):
    # Source text is evidence. Do not render HTML, images or links from it.
    return re.sub(r"([\\`*{}\[\]<>|_])", r"\\\1", " ".join(str(text).split()))


def _notes(row, data):
    lines = [f"# Review leads · {_plain(row['title'])}", "", *data["notes"], ""]
    if data.get("rule_context"):
        lines += [f"Rule references use the **{data['rule_context']['checkout']}**.", ""]
    for finding in data["findings"]:
        lines += [
            f"### {finding['priority']} · {finding['id']} · {_plain(finding['topic'])}",
            "",
            f"{finding['change'].capitalize()} · {finding['kind']} · {finding['confidence']} match. "
            + finding["action"],
            "",
        ]
        for side in ("old", "new"):
            evidence = finding[side]
            if not evidence or (side == "old" and finding["change"] == "unchanged"):
                continue
            span = str(evidence["page"])
            if evidence["end_page"] != evidence["page"]:
                span += f"–{evidence['end_page']}"
            lines += [f"- {side.title()} p. {span} — {_plain(evidence['text'])}"]
        if finding.get("rule_links"):
            lines.append("- Linked rules — " + ", ".join(
                f"`{key}` ({_plain(', '.join(why))})" for key, why in finding["rule_links"].items()))
        matches = ", ".join(f"`{m['page']}:{m['line']}`" for m in finding["wiki"])
        lines += [
            f"- Inspect {matches}"
            if matches
            else "- No direct wiki match. Check for an omission.",
            "",
        ]
    return ("\n".join(lines).rstrip() + "\n").encode()


def render(record: dict, state: Path) -> str:
    rows = record["publications"]
    issues = record["issues"]
    meta = sum(r.get("access") == "metadata only" for r in rows)
    lines = [
        f"# Publication {record['mode']} · {record['checked_at'][:10]}",
        "",
        f"{len(rows)} publications checked against {len(record['wiki_files'])} wiki files. "
        f"{sum(r['status'] != 'unchanged' for r in rows)} require attention. "
        f"{len(issues)} unresolved errors.",
        "",
        "Review only. The original evidence and earlier decisions are preserved.",
        "",
    ]
    if meta:
        lines += [
            f"**{meta} metadata-only checks.** A silent PDF replacement can go undetected "
            "where the publisher does not provide the full document.",
            "",
        ]
    if issues:
        lines += [
            "## Incomplete checks",
            "",
            *(f"- {_plain(issue)}" for issue in issues),
            "",
        ]
    lines += [
        "## Publications",
        "",
        "| Publication | Evidence checked | Result |",
        "|---|---|---|",
    ]
    for row in rows:
        result = " · ".join(row["signals"]) or "No change detected"
        if row["status"] == "pending":
            result = "Pending full check" + (
                " · " + " · ".join(row["signals"]) if row["signals"] else ""
            )
        title = _plain(row["title"])
        source = row.get("source", {})
        url = source.get("url") or (
            "https://doi.org/" + source["doi"] if source.get("doi") else None
        )
        if url:
            title = f"[{title}](<{url}>)"
        lines.append(
            f"| {title} | {row.get('access', 'unverified')} | {_plain(result)} |"
        )
    for row in rows:
        if row["status"] == "unchanged":
            continue
        lines += ["", f"## {_plain(row['title'])}", ""]
        if row.get("against"):
            lines += [f"Reference edition — {_plain(row['against'])}", ""]
        if row.get("previous_metadata"):
            old, new = row["previous_metadata"], row["metadata"]
            for field in (
                "title",
                "deposited",
                "notices",
                "version",
                "revision",
                "record",
            ):
                if old.get(field) != new.get(field):
                    lines += [
                        f"- {field.capitalize()} changed from {_plain(old.get(field))} to {_plain(new.get(field))}"
                    ]
            lines += [""]
        if row.get("citing_pages"):
            lines += [
                "Pages citing the reference edition — "
                + ", ".join(row["citing_pages"]),
                "",
            ]
        if record.get("rule_context"):
            context = record["rule_context"]["checkout"]
            if "linked_rule_count" in row:
                lines += [f"Review **{row['linked_rule_count']}** linked rules in the {context}. "
                          "The changes file includes all links, including unranked differences.", ""]
            elif row.get("citing_rules"):
                links = row["citing_rules"]
                lines += [f"The {context} has **{len(links)}** references to this edition. "
                          "Check the full list in the scan JSON when the text becomes available.", ""]
                for r in links:
                    if r.get("review"):
                        lines += [f"- Review `{r['id']}` in `{r['page']}` for {r['review']} ({r['status']})."]
                lines += [""]
        if row.get("abstract_evidence"):
            lines += [
                f"[Publisher abstract](evidence/{row['abstract_evidence']}) for provisional routing only.",
                "",
            ]
        if row.get("identity_check"):
            lines += [row["identity_check"], ""]
        if row.get("inbox"):
            lines += [
                f"Pending full-text review. Expected local copy in `inbox/{row['inbox']}`.",
                "",
            ]
        if "assessment" not in row:
            continue
        detail = row["assessment"]
        data = json.loads((state / "evidence" / detail).read_text(encoding="utf-8"))
        s = data["summary"]
        lines += [
            f"{s['old_pages']} → {s['new_pages']} pages. {s['changed']} passages changed, "
            f"{s['added']} added, {s['removed']} removed and {s['prior_only']} retained as prior history.",
            "",
            f"[Full text differences and wiki matches](evidence/{detail})",
            "",
            *data["notes"],
            "",
        ]
        if row.get("visual_check"):
            lines += [
                row["visual_check"]
                + " "
                + " ".join(
                    f"{side} pp. {', '.join(map(str, pages))}."
                    for side, pages in row["short_pages"].items()
                    if pages
                ),
                "",
            ]
        lines += [
            f"**{s['findings']} review leads.** Priority reflects likely coding relevance. "
            "Full excerpts and all line matches are in the linked JSON.",
            "",
        ]
        counts = s["by_priority"]
        lines += [
            f"{counts['P1']} high priority, {counts['P2']} medium and {counts['P3']} lower priority.",
            "",
        ]
        lines += [
            f"[Review all passages and wiki lines](evidence/{row['review_notes']})",
            "",
        ]
        for replay, heading in (
            (True, "Existing guidance to recheck"),
            (False, "Publication changes to review first"),
        ):
            selected = [
                f
                for f in data["findings"]
                if (f["change"] == "unchanged") == replay and f["priority"] == "P1"
            ]
            if not selected:
                continue
            lines += [f"### {heading}", ""]
            for f in selected:
                passage = f["new"] or f["old"]
                side = "earlier " if not f["new"] else ""
                lines += [
                    f"- {f['id']} · {side}p. {passage['page']} · **{_plain(f['topic'])}** — {f['action']}"
                ]
            lines += [""]
    return "\n".join(lines).rstrip() + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root", type=Path, default=Path.cwd(), help="Wiki snapshot to inspect"
    )
    parser.add_argument("--reference-rules", type=Path, help="Proposed wiki checkout, used only if the inspected wiki lacks a rule register")
    parser.add_argument("--state-dir", type=Path, help="Local evidence and run history")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--scan",
        action="store_true",
        help="Check public indexes and publication metadata",
    )
    mode.add_argument("--candidate", type=Path, help="Assess a local PDF offline")
    mode.add_argument(
        "--replay",
        action="store_true",
        help="Compare past annual editions and recheck core guidance offline",
    )
    parser.add_argument("--against", type=Path, help="Earlier PDF for a candidate")
    parser.add_argument("--family", choices=FAMILIES, help="Required for a candidate")
    args = parser.parse_args(argv)
    if bool(args.candidate) != bool(args.family) or (
        args.against and not args.candidate
    ):
        parser.error(
            "Use --candidate and --family together. --against is optional for that comparison."
        )
    root = args.root.resolve()
    state = (args.state_dir or root / "reports/publication-monitor").resolve()
    if any(
        state.is_relative_to(root / part) for part in ("raw", "foodex2_docs", ".git")
    ):
        parser.error(
            "Choose a separate evidence directory outside source and wiki directories."
        )
    try:
        job = Review(root, state, args.reference_rules)
        baseline = json.loads(REGISTER.read_text(encoding="utf-8"))
        if args.scan:
            job.scan(baseline, PublicReader())
            name = "scan"
        elif args.replay:
            for family in ("chemmon", "maintenance"):
                earlier, later = sorted(
                    (
                        r
                        for r in baseline
                        if r["family"] == family and not r.get("local_only")
                    ),
                    key=lambda r: r["edition"],
                )[-2:]
                job.offline(
                    job._baseline_file(earlier), job._baseline_file(later), family
                )
                job.rows[-1].update(title=later["path"], against=earlier["path"])
            # Recheck established high-impact examples without presenting
            # old guidance as a new document.
            core = next(r for r in baseline if r["family"] == "foodex2")
            original = job._baseline_file(core)
            job.offline(original, original, "foodex2")
            job.rows[-1].update(
                title=core["path"],
                against=core["path"],
                signals=["Existing guidance checks only"],
            )
            name = "replay"
        else:
            job.offline(args.against, args.candidate, args.family)
            name = "candidate"
        report = job.finish(name)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        print(f"Publication check failed. {exc}", file=sys.stderr)
        return 2
    print(report)
    for problem in job.issues:
        print(problem, file=sys.stderr)
    return 1 if job.issues else 0


if __name__ == "__main__":
    sys.exit(main())
