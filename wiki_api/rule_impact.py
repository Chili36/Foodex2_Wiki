"""Trace publication differences back to Markdown, without promoting a new rule."""

from collections import defaultdict
import json

from . import rules


class Dependencies:
    def __init__(self, root, wiki, *, separate=False):
        self.by_digest = {}
        self.by_source = defaultdict(set)
        self.by_location = defaultdict(set)
        self.by_number = defaultdict(set)
        self.by_line = defaultdict(set)
        self.dependants = defaultdict(set)
        self.rows = {}
        definitions = rules.sources(root)
        paths = {v.get("path"): key for key, v in definitions.items()}
        for paper in json.loads(
            (root / "docs/monitored-publications.json").read_text()
        ):
            self.by_digest[paper["sha256"]] = paths[paper["path"]]
        for rule in rules.register(wiki, definitions):
            rid = rule["id"]
            self.rows[rid] = {
                key: rule[key]
                for key in (
                    "id",
                    "page",
                    "line",
                    "scope",
                    "kind",
                    "status",
                    "review",
                    "severity",
                    "collection",
                )
                if key in rule
            }
            for ref in rule["evidence"]:
                self.by_source[ref["source"]].add(rid)
                for page in rules.pages_in(ref["pages"]):
                    self.by_location[ref["source"], page].add(rid)
            for key in rule["identifiers"]:
                self.by_number[key].add(rid)
            if not separate:  # Never join draft line numbers to a different live file.
                for n in range(rule["line"], rule["end"] + 1):
                    self.by_line[rule["page"], n].add(rid)
            for parent in rule.get("depends", "").split(","):
                if parent:
                    self.dependants[parent].add(rid)

    def citing(self, sha):
        return [
            self.rows[key]
            for key in sorted(self.by_source.get(self.by_digest.get(sha), ()))
        ]

    def _links(self, entry, old, new):
        links = defaultdict(set)
        for side, digest in (("old", old), ("new", new)):
            value = entry[side]
            if not value:
                continue
            for number in rules.KEYS.findall(value["text"]):
                for key in self.by_number.get(number, ()):
                    links[key].add(number)
            source = self.by_digest.get(digest)
            if source:
                for p in range(value["page"], value["end_page"] + 1):
                    for key in self.by_location.get((source, p), ()):
                        links[key].add(f"{source} p{p}")
        for match in entry.get("wiki", []):
            for key in self.by_line.get((match["page"], match["line"]), ()):
                links[key].add("text match")
        queue = list(links)
        while queue:
            parent = queue.pop()
            for key in sorted(self.dependants.get(parent, ())):
                if key not in links:
                    queue.append(key)
                links[key].add("depends on " + parent)
        return {key: sorted(links[key]) for key in sorted(links)}

    def trace(self, result, old, new):
        # Include the unranked delta. A citation still matters if no topical
        # keyword survives, or an earlier annual detail disappears from view.
        used = set()
        for entry in result["changes"] + result["findings"]:
            entry["rule_links"] = self._links(entry, old, new)
            used.update(entry["rule_links"])
        result["affected_rules"] = [self.rows[key] for key in sorted(used)]
        result["notes"].append(
            "Rule links are review candidates. Page matches use the exact registered document checksum. "
            "Rule numbers, linked dependencies and text matches are additional leads."
        )
