"""Generate or search the rule register offline from the current Markdown."""

import argparse
import json
from pathlib import Path

from .rules import read_register, select


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--format", choices=("text", "json", "html"), default="text")
    for k in (
        "q",
        "source",
        "scope",
        "family",
        "status",
        "kind",
        "collection",
        "severity",
        "review",
        "topic",
        "id",
    ):
        parser.add_argument("--" + k, default="")
    args = vars(parser.parse_args(argv))
    output, root = args.pop("format"), args.pop("root")
    try:
        definitions, rules = read_register(root, verify=True)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    rows = list(select(rules, **args))
    if output == "text":
        for row in rows:
            print(
                row["id"],
                row["page"],
                row["line"],
                row["kind"],
                row["scope"],
                row["status"],
            )
            print(
                "  "
                + " + ".join(
                    definitions[e["source"]]["label"]
                    + (" p" + e["pages"] if e["pages"] else "")
                    for e in row["evidence"]
                )
            )
            print(row["text"], "\n")
        return
    data = json.dumps(
        dict(sources=definitions, rules=rows), ensure_ascii=False, indent=2
    )
    if output == "html":
        template = (
            Path(__file__).with_name("rule_register.html").read_text(encoding="utf-8")
        )
        data = template.replace("{{DATA}}", data.replace("<", r"\u003c"))
    print(data)


if __name__ == "__main__":
    main()
