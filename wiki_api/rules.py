"""Small Markdown convention shared by serving, the register and the doctor.

The comments identify authored statements. No model or classification heuristic
runs at read time. Scope and authority are independent of page selection.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from graphlib import TopologicalSorter
import hashlib
import json
from pathlib import Path
import re


SOURCES = Path("docs/rule-sources.json")
FAMILIES = {
    "foodex2",
    "maintenance",
    "reporting",
    "business",
    "clarification",
    "supporting",
    "wiki",
}
SCOPES = set(
    "general consumption reporting exposure chemmon vmpr contaminants pesticides additives feed animals sigma microbiology sampling validation dataset retrieval history".split()
)
KINDS = set(
    "guidance definition requirement recommendation example interpretation observation change policy constraint check mapping forecast conflict".split()
)
STATES = {"active", "historical", "superseded", "pending"}
SEVERITIES = {"warning", "error", "high", "low", "none"}
MARK = re.compile(r"<!-- rule: (\S+) (\S+) (\S+) (\S+)((?: [\w-]+=[^ <>]+)*) -->")
REF = re.compile(r"([a-z0-9-]+)(?::(\d+(?:-\d+)?(?:,\d+(?:-\d+)?)*))?")
KEYS = re.compile(r"\b(?:(?:CHEMON|GBR|BR)\d+(?:_\w+)?|R-[A-Z0-9-]+-\d+)\b")
# Navigation and generated cross-references are outside the authored rule body.
NAVIGATION = {
    "Relevant Business Rules",
    "Relevant Policy",
    "Authority",
    "Relevant Pages",
    "Supporting Pages By Signal",
    "Ingest Use",
    "How To Use This Page During Ingest",
    "Reading Order",
    "Policy Version",
    "Read These Pages With",
    "Policy Block",
    "Why This Exists",
    "Bright Line",
    "Selector Guidance",
    "Retrieval Signals",
}


@lru_cache(maxsize=8)
def _load(raw: bytes) -> dict:
    data = json.loads(raw)
    if not isinstance(data, dict) or not data:
        raise ValueError("Missing source definitions")
    for key, source in data.items():
        if (
            not isinstance(source, dict)
            or source.get("family") not in FAMILIES
            or not source.get("label")
            or not source.get("edition")
            or (key not in {"wiki", "observed"} and not source.get("path"))
        ):
            raise ValueError(f"{key}: incomplete source definition")
    return data


def sources(root: Path) -> dict:
    return _load((root / SOURCES).read_bytes())


def check_files(root, definitions):
    """Check all primaries against accepted versions, even for uncovered pages."""
    pinned = {
        v["path"]: v
        for v in json.loads((root / "docs/monitored-publications.json").read_text())
    }
    paths = set()
    for key, d in definitions.items():
        if "path" not in d:
            continue
        path = d["path"]
        if path in paths or Path(path).parent != Path("foodex2_docs"):
            raise ValueError(f"{key}: unexpected or repeated source path {path}")
        paths.add(path)
        doc = pinned.get(path, d)
        if path.endswith(".pdf") and (
            path not in pinned or d["edition"] != doc["edition"] or not d.get("pages")
        ):
            raise ValueError(f"{key}: review PDF identity, edition and page count")
        if hashlib.sha256((root / path).read_bytes()).hexdigest() != doc.get("sha256"):
            raise ValueError(
                f"{key}: source changed, review before accepting a new fingerprint"
            )
    files = {
        f.relative_to(root).as_posix()
        for f in (root / "foodex2_docs").iterdir()
        if f.is_file() and not f.name.startswith(".")
    }
    if files != paths or pinned.keys() - paths:
        raise ValueError(
            f"Unregistered or missing source: {sorted((files ^ paths) | (pinned.keys() - paths))}"
        )


@dataclass(frozen=True)
class Unit:
    line: int
    end: int
    section: str
    text: str


def units(body: str):
    """One paragraph, list item, comparison table, or numbered BR definition.

    Line numbers are one-based relative to the supplied Markdown, including frontmatter. In a BR entry
    severity, conditions and exceptions are inseparable. Ignore navigation.
    """
    lines = body.splitlines()
    section = ""
    i = 0
    fenced = False
    while i < len(lines):
        start = i
        line = lines[i]
        i += 1
        if line.startswith("```"):
            fenced = not fenced
        if fenced or not line.strip() or line.startswith(("<!--", "```")):
            continue
        if line.startswith("#"):
            section = line.lstrip("# ").strip() if line.startswith("##") else ""
            continue
        if not section or section in NAVIGATION:
            continue
        table = line.startswith("|")
        group = re.match(r"BR\d+:", section)
        while i < len(lines):
            nxt = lines[i]
            if not nxt.strip() or nxt.startswith(("#", "<!--", "```")):
                break
            if table != nxt.startswith("|"):
                break
            if not group and re.match(r"^(?:[-*]|\d+\.) ", nxt):
                break
            i += 1
        yield Unit(start + 1, i, section, "\n".join(lines[start:i]))


def pages_in(locator, *, page_count=None):
    numbers = set()
    for part in locator.split(",") if locator else ():
        endpoints = part.split("-")
        a, b = int(endpoints[0]), int(endpoints[-1])
        if not 1 <= a <= b or (page_count is not None and b > page_count):
            raise ValueError(f"Invalid page range {part}")
        numbers.update(range(a, b + 1))
    return numbers


def parse(marker, definitions):
    match = MARK.fullmatch(marker)
    if not match:
        raise ValueError("Expected <!-- rule: ID source[:pages] scope kind ... -->")
    rid, refs, scope, kind, opts = match.groups()
    if (
        not re.fullmatch(r"[A-Z][A-Z0-9_-]+", rid)
        or scope not in SCOPES
        or kind not in KINDS
    ):
        raise ValueError(f"Invalid ID, scope or kind in {marker}")
    flags = {}
    for pair in opts.split():
        name, value = pair.split("=", 1)
        if not re.fullmatch(r"[a-zA-Z0-9_,.-]+", value):
            raise ValueError(f"Invalid value in {pair}")
        if name in flags or name not in {
            "status",
            "severity",
            "review",
            "collection",
            "replaces",
            "topic",
            "depends",
        }:
            raise ValueError(f"Unexpected or repeated field {name}")
        flags[name] = value
    evidence = []
    for token in refs.split("+"):
        ref = REF.fullmatch(token)
        if not ref or ref[1] not in definitions:
            raise ValueError(f"Unknown source reference {token}")
        source, locator = ref.groups()
        d = definitions[source]
        if not evidence and d.get("pages") and not locator:
            raise ValueError(f"{source}: cite the primary PDF page or range")
        pages_in(locator, page_count=d.get("pages", 0))
        evidence.append({"source": source, "pages": locator})
    primary = definitions[evidence[0]["source"]]
    state = flags.pop("status", "active")
    if state not in STATES or flags.get("severity", "none") not in SEVERITIES:
        raise ValueError("Invalid status or severity")
    if kind == "forecast" and (
        state not in {"pending", "superseded"} or "review" not in flags
    ):
        raise ValueError(
            "Forecasts need a review year and pending or superseded status"
        )
    if kind in {"policy", "interpretation"} and primary["family"] != "wiki":
        raise ValueError("Wiki decisions require wiki as primary source")
    if primary["family"] == "reporting" and scope in {"general", "consumption"}:
        raise ValueError(
            "Specify the reporting scope or identify a local interpretation"
        )
    if kind == "requirement" and primary["family"] != "reporting":
        raise ValueError(
            "A reporting requirement must cite the applicable reporting guidance"
        )
    collections = {
        definitions[e["source"]]["edition"]
        for e in evidence
        if e["source"].startswith("cm")
    }
    if "collection" in flags and flags["collection"] not in collections:
        raise ValueError("Collection requires matching ChemMon evidence")
    if len(collections) == 1 and scope in {
        "chemmon",
        "contaminants",
        "vmpr",
        "pesticides",
        "additives",
    }:
        flags.setdefault("collection", next(iter(collections)))
    if "review" in flags and not re.fullmatch(r"20\d\d", flags["review"]):
        raise ValueError("Expected a four-digit review year")
    return dict(
        id=rid,
        evidence=evidence,
        family=primary["family"],
        scope=scope,
        kind=kind,
        status=state,
        **flags,
    )


def label(rule, definitions):
    primary = rule["evidence"][0]
    source = definitions[primary["source"]]["label"]
    if primary["pages"]:
        source += " p" + primary["pages"]
    parts = [rule["id"], source, rule["scope"], rule["kind"]]
    if rule["status"] != "active":
        parts.append(rule["status"])
    if "collection" in rule and rule["collection"] not in source:
        parts.append("collection " + rule["collection"])
    if "severity" in rule:
        parts.append(rule["severity"])
    if "review" in rule:
        parts.append("review " + rule["review"])
    return "[" + " · ".join(parts) + "]"


def render(body, definitions):
    """Keep provenance in the text, even when a client drops page metadata."""
    lines = body.splitlines()
    for i, line in enumerate(lines):
        if not line.startswith("<!-- rule:"):
            continue
        rule = parse(line, definitions)
        note = label(rule, definitions)
        if i + 1 < len(lines) and not lines[i + 1].startswith("|"):
            lines[i + 1] += " " + note
            lines[i] = ""
        else:
            lines[i] = note + "\n"
    return "\n".join(lines)


def register(wiki: dict[str, str], definitions: dict) -> list[dict]:
    """Build from Markdown in memory. Refuse incomplete or ambiguous records."""
    records = {}
    for page, data in sorted(wiki.items()):
        lines = data.splitlines()
        markers = {
            i: line for i, line in enumerate(lines, 1) if line.startswith("<!-- rule:")
        }
        if not markers:
            continue  # a page written as plain prose carries its sources in the text
        for unit in units(data):
            at = f"{page}:{unit.line}"
            try:
                rule = parse(markers.pop(unit.line - 1, ""), definitions)
            except ValueError as exc:
                raise ValueError(f"{at}: {exc}") from exc
            rid = rule["id"]
            if rid in records:
                raise ValueError(f"{at}: duplicate rule ID {rid}")
            if (
                "Wiki interpretation, not EFSA text:" in unit.text
                and rule["family"] != "wiki"
            ):
                raise ValueError(f"{at}: interpretation must be labelled wiki")
            if "EFSA rule:" in unit.text and rule["family"] in {
                "wiki",
                "supporting",
                "business",
            }:
                raise ValueError(f"{at}: unsupported attribution to EFSA")
            keys = KEYS.findall(unit.section + " " + unit.text)
            records[rid] = dict(
                rule,
                page=page,
                line=unit.line,
                end=unit.end,
                section=unit.section,
                text=unit.text,
                identifiers=sorted(set(keys)),
            )
        if markers:
            raise ValueError(
                f"{page}: missing or unattached rule markers {list(markers)}"
            )
    for record in records.values():
        for key in ("replaces", "depends"):
            for rid in record.get(key, "").split(","):
                if not rid:
                    continue
                if rid not in records or rid == record["id"]:
                    raise ValueError(f"{record['id']}: invalid {key} link {rid}")
                if key == "replaces" and records[rid]["status"] != "superseded":
                    raise ValueError(f"{rid} must be marked superseded")
    TopologicalSorter(
        {
            rid: [item for item in rule.get("depends", "").split(",") if item]
            for rid, rule in records.items()
        }
    ).prepare()
    return list(records.values())


def read_register(root: Path, *, verify=False):
    definitions = sources(root)
    if verify:
        check_files(root, definitions)
    files = [root / "RUNTIME_RULES.md", *(root / "raw/efsa-guidance").glob("*.md")]
    return definitions, register(
        {f.name: f.read_text(encoding="utf-8") for f in files}, definitions
    )


def select(records, q="", source="", **filters):
    for record in records:
        if any(value and record.get(key) != value for key, value in filters.items()):
            continue
        if source and not any(e["source"] == source for e in record["evidence"]):
            continue
        if (
            q
            and q.casefold() not in " ".join(str(v) for v in record.values()).casefold()
        ):
            continue
        yield record
