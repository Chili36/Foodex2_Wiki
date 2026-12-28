"""Extract publication candidates from EFSA's English resource pages, offline."""

from html.parser import HTMLParser
import re
from urllib.parse import unquote, urljoin, urlsplit


_HOSTS = {
    "www.efsa.europa.eu",
    "efsa.europa.eu",
    "efsa.onlinelibrary.wiley.com",
    "onlinelibrary.wiley.com",
    "doi.org",
    "dx.doi.org",
}
_DOI = re.compile(r"/(10\.\d{4,9}/[-._;()/:a-z0-9]+)", re.I)
_YEARS = re.compile(r"\b(20\d{2})(?:\s*[-‐‑‒–—−/]\s*(20\d{2}))?\b")
_REVISION = re.compile(r"\brev(?:ision)?\.?\s*[-:]?\s*(\d+(?:\.\d+)*)\b")
_TOOLS = re.compile(
    r"\b(?:catalog(?:ue)?s?|browser|terminolog(?:y|ies)|tools?|app|smart coding application|software|database)\b",
    re.I,
)


class _Links(HTMLParser):
    """Keep the text of each anchor separate from nearby unrelated reports."""

    def __init__(self):
        super().__init__()
        self.links = []
        self.anchor = None

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.handle_endtag("a")
            self.anchor = dict(attrs)
            self.text = []
        elif tag == "img" and self.anchor is not None:
            self.anchor["alt"] = dict(attrs).get("alt")

    def handle_data(self, data):
        if self.anchor is not None:
            self.text.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.anchor is not None:
            labels = [" ".join(self.text)] + [
                self.anchor.get(key) for key in ("aria-label", "title", "alt")
            ]
            self.links.append(
                (self.anchor.get("href"), [" ".join(s.split()) for s in labels if s])
            )
            self.anchor = None


def _classify(title: str) -> tuple[str, str] | None:
    text = title.casefold()
    if re.search(r"\b(?:chemmon|chemical monitoring)\b", text) and re.search(
        r"\b(?:guidance|guidelines?|guides?|instructions?|reporting requirements)\b",
        text,
    ):
        family = "chemmon"
    elif re.search(
        r"\bfood\s*ex\s*2\b|\bfood classification and description system\b", text
    ):
        if re.search(r"\b(?:training|webinars?|presentations?|slides?)\b", text):
            family = "training"
        elif re.search(
            r"\b(?:maintenance|annual (?:review|report)s?|updates?|release notes)\b",
            text,
        ):
            family = "maintenance"
        else:
            revision = _REVISION.search(text)
            return "foodex2", f"revision-{revision[1]}" if revision else ""
    else:
        return None

    # The year in a DOI is often the year *after* the maintenance window.
    years = _YEARS.search(text)
    edition = "-".join(filter(None, years.groups())) if years else ""
    return family, edition


def discover(html: str, url: str) -> list[dict[str, str]]:
    """Return one candidate per DOI or linked resource, in first-seen order."""
    parser = _Links()
    parser.feed(html)
    parser.close()
    publications = {}
    for href, labels in parser.links:
        # A tool may have the bare title attribute "FoodEx2" or vice versa.
        if any(_TOOLS.search(label) for label in labels):
            continue
        if (
            not href
            or href.startswith(("#", "?"))
            or re.search(r"[\x00-\x20\\\x7f]", href)
        ):
            continue
        try:
            link = urljoin(url, href)
            target = urlsplit(link)
        except ValueError:
            continue
        # Compare whole authorities so credentials and alternate ports fail too.
        if target.scheme != "https" or target.netloc.lower() not in _HOSTS:
            continue
        resource = target._replace(fragment="").geturl()
        if resource == url.partition("#")[0]:
            continue
        for title in labels:
            match = _classify(title)
            if match:
                family, edition = match
                identifier = _DOI.search(unquote(target.path))
                doi = identifier[1].lower().rstrip("/") if identifier else ""
                publications.setdefault(
                    doi or resource,
                    {
                        "family": family,
                        "title": title,
                        "url": link,
                        "doi": doi,
                        "edition": edition,
                    },
                )
                break
    return list(publications.values())
