"""Offline publication comparison. Findings are review leads, never wiki edits.

Compare the whole document independently of pagination. Keep the complete lexical
delta separate from the smaller list of likely coding impacts. Annual maintenance
records describe independent releases, so missing text is historical evidence.
"""

from __future__ import annotations

from bisect import bisect_right
from collections import Counter, defaultdict, deque
from dataclasses import asdict, dataclass
from difflib import SequenceMatcher
import re
import unicodedata


@dataclass(frozen=True)
class _Unit:
    page: int
    end_page: int
    text: str


# Restrict boilerplate removal to known layout furniture. Keep dates in body
# text, including forecasts, even when both editions print the same rule ID.
_FURNITURE = re.compile(
    r"\d+,\s*\d{4},.*Downloaded from https?://.*Wiley Online Library.*"
    r"|www\.efsa\.europa\.eu(?:/publications)?\s+.*Supporting publication.*"
    r"|www\.efsa\.europa\.eu/publications"
    r"|\d+\s+(?:EFSA )?Supporting publication \d{4}:EN-\d+"
    r"|Chemical Monitoring Reporting Guidance|FoodEx2 revision 2"
    r"|FoodEx2 maintenance 20\d\d|Page \d+(?: of \d+)?",
    re.I,
)
_RULE = re.compile(r"\b(?:CHEMM?ON|GBR|BR)\d+(?:_\w+)?\b", re.I)
_CODE = re.compile(r"\bA\d\w{3}#F\d\d\.A\d\w{3}(?:\$F\d\d\.A\d\w{3})*\b", re.I)
_TERM = re.compile(r"\b(?:A\d[A-Z0-9]{3}|RF-[\w-]+|F\d\d)\b", re.I)
_TABLE = ("Description", "Error Message", "Type of", "Status", "Comment")


def _words(text: str) -> tuple[str, ...]:
    # Keep operators, numeric thresholds, and identifier components. Ignore
    # punctuation, typographic changes, soft hyphens and line-wrapped words.
    text = unicodedata.normalize("NFKC", text).replace("\u00ad", "")
    text = re.sub(r"(?<=[a-zA-Z])[-‐‑](?=[a-zA-Z])", "", text)
    tokens = re.findall(r"\w+(?:\.\d+)*|[<>=≤≥%#$+−]", text)
    return tuple(w if len(w) == 1 else w.casefold() for w in tokens)


def _prose(block: list[tuple[int, str]]) -> list[_Unit]:
    """Split wrapped prose and examples while retaining exact source page spans."""
    starts, pages, body = [], [], ""
    for number, line in block:
        starts.append(len(body))
        pages.append(number)
        body += line + "\n"
    cuts = re.compile(
        r"\n[ \t]*\n+|(?<!F\d\d\.)(?<!FA-\d\.)(?<=[.!?])\s+(?=[A-Z0-9])"
        r"|\n(?=\s*(?:[•]|\d+\)|[A-Z]\d\d\w\w\b|(?:CHEMM?ON|BR)\d+|"
        r"Food additives and food flavourings samples coding|.*<sampMatCode>|.+?\S[ \t]{3,}\S))",
    )
    units = []
    start = 0
    for end in [*cuts.finditer(body), None]:
        stop = end.start() if end else len(body)
        chunk = body[start:stop]
        if chunk.strip():
            a = start + len(chunk) - len(chunk.lstrip())
            b = start + len(chunk.rstrip()) - 1
            text = " ".join(chunk.split())
            text = re.sub(r"(?<=\w)[‐‑-] (?=\w)", "-", text)
            text = re.sub(r"(?<=F\d\d\.) (?=A\d)", "", text)
            text = re.sub(r"([#$]) (?=F\d\d\.)", r"\1", text)
            first = pages[bisect_right(starts, a) - 1]
            last = pages[bisect_right(starts, b) - 1]
            if units and re.match(
                r"(?:Except|Exceptions?|Exemptions?|Unless|This (?:exception|rule)|It (?:might|will|becomes?)|"
                r"From warning to error|However,|This (?:does not|only) appl(?:y|ies))\b",
                text,
                re.I,
            ):
                previous = units.pop()
                first, text = previous.page, previous.text + " " + text
            units.append(_Unit(first, last, text))
        start = end.end() if end else stop
    return units


def _units(pages: list[str]) -> list[_Unit]:
    # ChemMon business-rule tables have fixed-width columns on each page.
    # Read each column downwards and join wrapped rows across page boundaries.
    result, prose = [], []
    cells = [[] for _ in range(len(_TABLE) + 1)]
    first = last = 0

    def flush_row():
        if any(cells):
            fields = [re.sub(r"(?<=\w)- (?=\w)", "-", " ".join(col)) for col in cells]
            fields[0] = fields[0].replace("_ ", "_")
            result.append(_Unit(first, last, " | ".join(x for x in fields if x)))
            for col in cells:
                col.clear()

    for number, page in enumerate(pages, 1):
        page = re.sub(
            r"(Supporting publication \d{4}[:.]EN-)\s*\n\s*(\d+)", r"\1\2", page
        )
        lines = [
            line.rstrip()
            for line in page.splitlines()
            if not _FURNITURE.fullmatch(line.strip())
            or (number == 1 and line.strip().lower().startswith("foodex2"))
        ]
        while lines and not lines[0]:
            lines.pop(0)
        while lines and not lines[-1]:
            lines.pop()
        if not lines:
            continue
        header = next(
            (
                i
                for i, line in enumerate(lines)
                if "Business" in line and all(label in line for label in _TABLE)
            ),
            None,
        )
        if header is None:
            flush_row()
            prose.extend((number, line) for line in lines)
            continue
        prose.extend((number, line) for line in lines[:header])
        result.extend(_prose(prose))
        prose.clear()
        edges = [0] + [lines[header].index(label) for label in _TABLE]
        for line in lines[header + 1 :]:
            if not line or re.fullmatch(r"\s*(?:Rule )?Code\s+Error", line):
                continue
            row = [line[a:b].strip() for a, b in zip(edges, edges[1:] + [None])]
            if row[0] and not (
                cells[0] and (cells[0][-1].endswith("_") or row[0].startswith("_"))
            ):
                flush_row()
            if not any(cells):
                first = number
            last = number
            for col, value in zip(cells, row):
                if value:
                    col.append(value)
    flush_row()
    result.extend(_prose(prose))
    return result


def _comparison_key(text: str):
    def canonical_code(match):
        base, facets = match[0].split("#", 1)
        return base + "#" + "$".join(sorted(facets.split("$")))

    return _words(_CODE.sub(canonical_code, text))


def _compare(old: list[_Unit], new: list[_Unit], cumulative: bool):
    """Consume exact occurrences first, then align similar revisions one-to-one."""
    exact, previous = defaultdict(deque), {}
    for i, unit in enumerate(old):
        key = _comparison_key(unit.text)
        exact[key].append(i)
        previous[i] = key
    pairs, unmatched = {}, {}
    for j, unit in enumerate(new):
        key = _comparison_key(unit.text)
        if exact[key]:
            i = exact[key].popleft()
            pairs[j] = ("unchanged", old[i])
            del previous[i]
        else:
            unmatched[j] = key
    if not cumulative:
        # A rule ID anchors a rewritten table row. Other pairings require
        # substantial textual overlap, even when the pages have moved.
        index, choices = defaultdict(set), []
        for i, key in previous.items():
            for word in key:
                index[word].add(i)
        for j, key in unmatched.items():
            candidates = Counter(i for word in set(key) for i in index[word])
            for i, common in candidates.items():
                prior = previous[i]
                rule = _RULE.match(new[j].text)
                before = _RULE.match(old[i].text)
                if rule and before:
                    if rule[0] != before[0]:
                        continue
                    score = 2
                elif len(prior) >= 3 and (
                    prior == key[: len(prior)] or key == prior[: len(key)]
                ):
                    score = 0.9
                else:
                    if common < 0.45 * max(len(set(key)), len(set(prior))):
                        continue
                    score = SequenceMatcher(None, prior, key).ratio()
                if score >= 0.58:
                    choices.append((-score, abs(i - j), i, j))
        for _, _, i, j in sorted(choices):
            if i in previous and j not in pairs:
                pairs[j] = ("changed", old[i])
                del previous[i]
    for j, unit in enumerate(new):
        status, before = pairs.get(j, ("added", None))
        yield status, before, unit
    for i in previous:
        yield "prior_only" if cumulative else "removed", old[i], None


_OBLIGATION = re.compile(
    r"\b(?:must(?: not)?|shall(?: not)?|mandatory|optional|prohibited|forbidden|"
    r"required|recommended|should(?: not)?|may(?: not)?|needed|necessary|not allowed|"
    r"warning|error|inactive|active|always|never|cannot|no longer|not required)\b",
    re.I,
)
_SCOPE = re.compile(
    r"\b(?:except|exceptions?|exemptions?|unless|only|instead|implicitly|explicitly|applies|excludes?|"
    r"applicable|from 20\d\d|as of|effective|until|when|if|without)\b",
    re.I,
)
_CODING = re.compile(
    r"\b(?:sampMatCode|anMatCode|FoodEx2|F\d\d|facets?|base terms?|reportable|"
    r"term type|descriptor|implicit|explicit|composite|hierarch(?:y|ies))\b",
    re.I,
)
_CATALOGUE = re.compile(
    r"\b(?:dismiss\w*|deprecat\w*|reportab\w*|reclassifi\w*|added|removed|"
    r"replaced|moved|updated|renamed|revised|introduc\w*|new terms?)\b",
    re.I,
)
_FUTURE = re.compile(
    r"\b(?:might|could|will|may|planned|proposed|expected|forecast|becomes?|"
    r"from warning to error)\b[^.]*?\b(?:20\d\d|next year)\b|"
    r"\b(?:from|starting|effective|as of) (?:in )?20\d\d\b",
    re.I,
)
_DOMAINS = re.compile(
    r"\b(?:VMPR|Plan 3|additives?|flavourings?|pesticides?|contaminants?|copper|"
    r"organic|feed|water|mixed|natural sources?|non[- ]specific|sampMatText)\b",
    re.I,
)
_COMMON = set(
    "against according already also always analysis applies based been both "
    "categories category code codes coding data details description different "
    "during each efsa example facet facets food foodex2 from have including "
    "level matrix mandatory monitoring must only other present product products "
    "provided report reported reporting required result results sample samples "
    "should specific system term terms that their these this under used which "
    "when were with year".split()
)


def _features(text: str) -> set[str]:
    words = {w for w in _words(text) if len(w) >= 4 and not w.isnumeric()} - _COMMON
    return words | {w.lower() for w in _TERM.findall(text) + _RULE.findall(text)}


class _WikiIndex:
    """Return strong lexical leads, including the original lines for inspection."""

    def __init__(self, wiki: dict[str, str]):
        self.lines = {}
        self.index = defaultdict(set)
        for name, body in sorted(wiki.items()):
            frontmatter = False
            for number, line in enumerate(body.splitlines(), 1):
                if line.strip() == "---" and (number == 1 or frontmatter):
                    frontmatter = not frontmatter
                    continue
                if frontmatter or not line.strip() or line.lstrip().startswith("<!--"):
                    continue
                self.lines[name, number] = line
                for word in _features(line):
                    self.index[word].add((name, number))

    def matches(self, text: str) -> list[dict]:
        scores = Counter()
        for word in sorted(_features(text)):
            hits = self.index.get(word, ())
            if _RULE.fullmatch(word):
                weight = 100
            elif _TERM.fullmatch(word):
                weight = 3 if word.startswith("f") and len(hits) > 1 else 12
            else:
                weight = 2 if len(hits) < 12 else 1
            for pos in hits:
                scores[pos] += weight
        # A relevance floor rather than a fixed result count. Keep equivalent
        # citations on every wiki page. A shared facet alone is too weak.
        threshold = max(4, min(max(scores.values(), default=0) * 0.9, 100))
        shared = _features(text)
        return [
            {
                "page": pos[0],
                "line": pos[1],
                "text": self.lines[pos],
                "match": ", ".join(sorted(shared & _features(self.lines[pos]))),
            }
            for pos in sorted(scores, key=lambda k: (-scores[k], k))
            if scores[pos] >= threshold
        ]


def _forecast(text: str, edition: str) -> bool:
    for match in _FUTURE.finditer(text):
        phrase = match[0].lower()
        if not edition or "next year" in phrase or phrase[-4:] > edition:
            return True
    return False


def _kind(text: str, family: str, edition: str) -> str | None:
    """Filter the human queue. All other changes remain in the lexical delta."""
    if "...." in text or re.search(r"https?://|\bdoi:|Webinar:", text, re.I):
        return None
    rule = _RULE.match(text)
    if "sampMatText" in text:
        return "applicability"
    if _CODE.search(text):
        return "example"
    coding = _CODING.search(text)
    if family == "chemmon" and not coding and not rule:
        return None
    if _forecast(text, edition):
        return "forecast"
    if family == "maintenance":
        if re.search(r"\bA\d\w{3}\b", text) and re.search(
            r"reportab\w*|dismiss\w*|deprecat\w*|reclassifi\w*", text, re.I
        ):
            return "release detail"
        if _TERM.search(text) and (_CATALOGUE.search(text) or _TERM.match(text)):
            # Bulk taxonomic and renaming rows stay in the delta. Surface
            # operational changes and rows identifying the affected hierarchy.
            if _TERM.match(text) and not re.search(
                r"\bF\d\d\b|hierarchy|core term", text, re.I
            ):
                return None
            if re.search(
                r"\bA\d\w{3}\b|implicit|reportab|dismiss|deprecat", text, re.I
            ):
                return "release detail"
        if _CATALOGUE.search(text) and not re.search(
            r"must|shall|cannot|prohibit", text, re.I
        ):
            return None
    if (
        family == "chemmon"
        and not rule
        and not _TERM.search(text)
        and not _DOMAINS.search(text)
    ):
        return None
    if _OBLIGATION.search(text) and (coding or rule or _TERM.search(text)):
        return "obligation"
    if coding and (_SCOPE.search(text) or re.search(r"F\d\d\.A\d", text)):
        return "applicability"
    if family != "chemmon" and _TERM.search(text) and _CATALOGUE.search(text):
        return "release detail"
    if coding and re.search(r"\b(?:example|e\.g\.)", text, re.I) and _TERM.search(text):
        return "example"
    if coding and re.search(
        r"\b(?:use|choose|select|add|avoid|assign|remove)\b", text, re.I
    ):
        return "guidance"
    return None


def _examples(text: str):
    """Compare code strings independently of facet order, preserving multiplicity."""
    for code in _CODE.findall(text.upper()):
        base, facets = code.split("#")
        yield base, tuple(sorted(facets.split("$")))


def _replay(text: str, index: _WikiIndex, plan: bool):
    """Recheck persistent scope risks even when editions share the passage.

    These are conditional comparisons against current wiki text. No example
    establishes a general exception or the present state of a catalogue.
    """
    if plan and _CODE.search(text) and "#F33." in text and "F01." not in text:
        lines = [
            {"page": name, "line": i, "text": line, "match": "processed products, F01"}
            for (name, i), line in index.lines.items()
            if "F01" in line
            and re.search(r"derivative|processed products?", line, re.I)
            and ("vmpr" in name.lower() or "VMPR" in line)
        ]
        if lines:
            return (
                "example",
                "VMPR Plan 3 · " + text.split("<")[0].strip(),
                "Compare this F33 example without explicit F01 with the processed-product "
                "rule. Verify its scope before assuming a general exception.",
                lines,
            )
    if re.search(r"non[- ]?negligible|substantial minority", text, re.I):
        lines = index.matches(
            "mixed natures balanced minority mixture composite ingredients"
        )
        if lines:
            return (
                "applicability",
                "Mixed foods · minority components",
                "Check how the mixed-food guidance handles a substantial minority of "
                "another nature, including when one ingredient predominates.",
                lines,
            )
    if re.search(r"non[- ]specific term|natural source", text, re.I) and re.search(
        r"\b[Pn]\b", text
    ):
        lines = [
            {"page": name, "line": i, "text": line, "match": "term type"}
            for (name, i), line in index.lines.items()
            if re.search(r"non[- ]specific|natural source", line, re.I)
            and re.search(r"\b[Pn]\b", line)
        ]
        if lines:
            return (
                "guidance",
                "Term type · non-specific and natural sources",
                "Check term-type labels and letter case against the cited edition. "
                "Keep historical definitions separate from current catalogue usage.",
                lines,
            )
    if match := _CODE.search(text):
        examples = set(_examples(text))
        label = text[: match.start()].replace("<sampMatCode>", "")
        subject = set(_words(label)) - {
            "example",
            "worked",
            "sample",
            "the",
            "code",
            "before",
            "after",
        }
        lines = []
        if len(subject) >= 2:
            for (name, i), line in index.lines.items():
                if _CODE.search(line) and subject <= set(_words(line)):
                    cited = set(_examples(line))
                    if cited.isdisjoint(examples):
                        lines.append(
                            {
                                "page": name,
                                "line": i,
                                "text": line,
                                "match": ", ".join(sorted(subject)),
                            }
                        )
        if lines:
            return (
                "example",
                "Worked example · " + match[0],
                "Compare the base and descriptors for the same named example. "
                "Check sample differences and later corrections before editing.",
                lines,
            )
    return None


def _summary_pages(pages: list[str]) -> set[int]:
    # Prefer the complete business rule over the short annual change table.
    # Keep the latter in changes, and only de-duplicate when both tables exist.
    if not any("Error Message" in page and "Business" in page for page in pages):
        return set()
    start = None
    for i, page in enumerate(pages, 1):
        if re.search(r"Table 1:\s+Main changes introduced", page):
            start = i
        if start and re.search(r"^\s*2\s+SSD2 data model elements", page, re.M):
            return set(range(start, i))
    return set()


def _finding(change, family, index, edition, plan):
    status, old, new = change["change"], change["old"], change["new"]
    text = (new or old)["text"]
    before = old["text"] if old else ""
    replay = _replay(text, index, plan) if new else None
    if replay:
        kind, topic, action, lines = replay
        priority = "P1"
    else:
        if status in ("prior_only", "unchanged"):
            return None
        kind = _kind(text, family, edition) or _kind(before, family, edition)
        if not kind:
            return None
        if (
            status == "changed"
            and kind == "example"
            and (_OBLIGATION.findall(text) != _OBLIGATION.findall(before))
        ):
            kind = "obligation"
        lines = index.matches(text + " " + before)
        rule = _RULE.search(text)
        if (
            family == "chemmon"
            and rule
            and not _CODING.search(text)
            and not any(rule[0].lower() in line["match"].split(", ") for line in lines)
            and "sampMatText" not in text
        ):
            return None
        topic = (
            " · ".join(
                dict.fromkeys(
                    _RULE.findall(text) + _DOMAINS.findall(text) + _TERM.findall(text)
                )
            )
            or kind.capitalize()
        )
        actions = {
            "obligation": "Check the required action, exceptions and current severity.",
            "applicability": "Check affected domains, conditions and effective dates.",
            "example": "Replay the worked example against the wiki, preserving its stated scope.",
            "forecast": "Separate the current rule from the forecast. Verify the effective date before changing severity.",
            "release detail": "Check hierarchy and release scope. Preserve earlier release history.",
            "guidance": "Check the operational guidance against this passage.",
        }
        action = actions[kind]
        if status == "removed":
            action = "Trace the omitted passage to a replacement or withdrawal before retiring guidance."
        old_force = {m.lower() for m in _OBLIGATION.findall(before)}
        new_force = {m.lower() for m in _OBLIGATION.findall(text)}
        priority = "P2"
        if kind == "obligation" and old_force != new_force:
            if (old and new) or new_force & {
                "must",
                "must not",
                "shall",
                "mandatory",
                "prohibited",
            }:
                priority = "P1"
            if old and new and old_force and new_force:
                action = (
                    f"Compare {', '.join(sorted(old_force))} with {', '.join(sorted(new_force))}. "
                    + action
                )
        if kind == "forecast":
            previous = [m[0][-4:] for m in _FUTURE.finditer(before)]
            current = [m[0][-4:] for m in _FUTURE.finditer(text)]
            if previous and current and previous != current:
                priority = "P1"
                action = (
                    f"Check the forecast change from {', '.join(previous)} to {', '.join(current)}. "
                    + action
                )
        if "sampMatText" in text or re.search(
            r"pig housing|purpose.of.raising|farrow.to.finish|weaner.to.finish",
            text,
            re.I,
        ):
            priority = "P3"
        if family == "training" or (rule and not _CODING.search(text)):
            priority = "P3"
    signals = list(
        dict.fromkeys(
            _RULE.findall(text)
            + _TERM.findall(text)
            + _OBLIGATION.findall(text)
            + re.findall(r"\b20\d\d\b", text)
        )
    )
    confidence = "medium" if lines else "low"
    if not replay and any(_RULE.search(item["match"]) for item in lines):
        confidence = "high"
    return {
        **change,
        "kind": kind,
        "priority": priority,
        "confidence": confidence,
        "topic": topic,
        "action": action,
        "wiki": lines,
        "signals": signals,
    }


def assess(
    old_pages: list[str], new_pages: list[str], wiki: dict[str, str], family: str
) -> dict:
    """Assess one publication pair, or pass [] for a new publication."""
    mode = (
        "standalone"
        if not old_pages
        else "cumulative"
        if family == "maintenance"
        else "revision"
    )
    old, new = _units(old_pages), _units(new_pages)
    index = _WikiIndex(wiki)
    year = re.search(r"\b(20\d\d) data collection\b", " ".join(new_pages), re.I)
    edition = year[1] if year else ""
    changes, findings, counts = [], [], Counter()
    old_summary, new_summary = _summary_pages(old_pages), _summary_pages(new_pages)
    plan = False
    for number, (status, before, after) in enumerate(
        _compare(old, new, mode == "cumulative"), 1
    ):
        counts[status] += 1
        change = {
            "id": f"D{number:04d}",
            "change": status,
            "old": asdict(before) if before else None,
            "new": asdict(after) if after else None,
        }
        if status != "unchanged":
            changes.append(change)
        if (after and after.page in new_summary) or (
            not after and before.page in old_summary
        ):
            continue
        if after and re.search(
            r"processed product samples for VMPR|\bPlan 3\b", after.text, re.I
        ):
            plan = True
        if after and re.search(
            r"food additives and food flavourings samples coding", after.text, re.I
        ):
            plan = False
        finding = _finding(change, family, index, edition, plan)
        if finding:
            findings.append(finding)
    findings.sort(key=lambda f: f["priority"])
    priorities = Counter(f["priority"] for f in findings)
    summary = {
        "old_pages": len(old_pages),
        "new_pages": len(new_pages),
        "old_units": len(old),
        "new_units": len(new),
        "findings": len(findings),
        **{
            k: counts[k]
            for k in ("unchanged", "changed", "added", "removed", "prior_only")
        },
        "by_priority": {p: priorities[p] for p in ("P1", "P2", "P3")},
    }
    notes = [
        "Text comparison uses normalized prose and table rows. Inspect PDF layout, figures and supplements separately.",
        "Wiki references are lexical leads. Confidence describes the match, not a verified contradiction.",
        "Unchanged examples and scope checks are replay leads. Missing passages do not prove withdrawal.",
    ]
    if mode == "cumulative":
        notes.append(
            "Annual maintenance is cumulative. Prior-only passages remain release history."
        )
    return {
        "family": family,
        "mode": mode,
        "summary": summary,
        "findings": findings,
        "changes": changes,
        "notes": notes,
    }
