"""Public EFSA index and publisher checks. Only public URLs are sent over HTTPS."""

from __future__ import annotations

import hashlib
from pathlib import Path
from html import unescape
import json
import re
import subprocess
import tempfile
import time
from urllib.parse import quote, urlsplit

from .publication_discovery import discover


FEEDS = {
    "foodex2": "https://www.efsa.europa.eu/en/data/data-standardisation",
    "chemmon": "https://www.efsa.europa.eu/en/resources/data-collection-chemicals",
}
HOSTS = {
    "www.efsa.europa.eu",
    "efsa.europa.eu",
    "api.crossref.org",
    "efsa.onlinelibrary.wiley.com",
    "onlinelibrary.wiley.com",
    "doi.org",
    "dx.doi.org",
    "zenodo.org",
}
FETCH_ERRORS = (OSError, ValueError)


def digest(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def validate_url(url: str) -> None:
    target = urlsplit(url)
    if target.scheme != "https" or target.netloc.lower() not in HOSTS:
        raise ValueError(f"Unapproved publication URL {url!r}")


class PublicReader:
    """Use system curl with its default TLS verification. Validate every hop."""

    def __init__(self):
        self.blocked = set()
        self.last = {}

    def __call__(self, url: str) -> bytes:
        for _ in range(6):
            validate_url(url)
            host = urlsplit(url).hostname
            if host in self.blocked:
                raise OSError(f"{host} declined requests earlier in this run")
            interval = 20 if host.endswith("efsa.europa.eu") else 1
            if host in self.last:
                time.sleep(max(0, interval - (time.monotonic() - self.last[host])))
            self.last[host] = time.monotonic()
            status, target, content = self._download(url)
            if status in {301, 302, 303, 307, 308}:
                url = target
                continue
            if status in {401, 403, 429}:
                self.blocked.add(host)
            if status != 200 or not content:
                raise OSError(f"{host} returned HTTP {status} or an empty response")
            return content
        raise ValueError("Too many redirects for publication")

    @staticmethod
    def _download(url):
        # Keep binary data out of the status channel. No user curl config,
        # cookies, credentials, automatic redirects or silent partial files.
        limit = 64 * 1024 * 1024
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "download"
            result = subprocess.run(
                [
                    "curl",
                    "--disable",
                    "--silent",
                    "--show-error",
                    "--globoff",
                    "--proto",
                    "=https",
                    "--max-time",
                    "40",
                    "--max-filesize",
                    str(limit),
                    "--retry",
                    "1",
                    "--retry-delay",
                    "60",
                    "--retry-max-time",
                    "105",
                    "--output",
                    str(path),
                    "--write-out",
                    "%{http_code}\\n%{redirect_url}",
                    "--url",
                    url,
                ],
                capture_output=True,
                text=True,
            )
            if result.returncode:
                raise OSError(f"Download failed ({result.stderr.strip()})")
            code, _, target = result.stdout.partition("\n")
            if path.exists() and path.stat().st_size > limit:
                raise ValueError("File exceeds 64 MiB. Supply a verified local copy.")
            return int(code), target, path.read_bytes() if path.exists() else b""


def metadata(doi: str, fetch, *, include_abstract=False) -> dict:
    """Ignore fluctuating citation counts and reindexing dates."""
    data = json.loads(fetch("https://api.crossref.org/works/" + quote(doi, safe="/")))
    work = data.get("message") if isinstance(data, dict) else None
    if (
        not isinstance(work, dict)
        or str(work.get("DOI")).lower() != doi
        or not isinstance(work.get("title"), list)
        or not work["title"]
    ):
        raise ValueError(f"Missing or mismatched DOI metadata for {doi}")
    notices = {
        key: work[key]
        for key in ("update-to", "updated-by", "relation")
        if work.get(key)
    }
    content = {
        key: work.get(key) for key in ("title", "subtitle", "abstract", "published")
    }
    result = {
        "title": work["title"][0],
        "deposited": work.get("deposited", {}).get("date-time"),
        "description_sha256": digest(json.dumps(content, sort_keys=True).encode()),
        "notices": notices,
    }
    if include_abstract:
        result["abstract"] = unescape(
            re.sub("<[^>]+>", " ", work.get("abstract") or "")
        )
    return result


def identity(record: dict) -> str:
    if record.get("local_only"):
        return record["path"]
    return record.get("doi") or record["url"].split("#")[0]


def scan_indexes(fetch, save) -> tuple[dict, list[str]]:
    records = {}
    errors = []
    for name, url in FEEDS.items():
        try:
            raw = fetch(url)
            save(raw, "html")
            entries = discover(raw.decode("utf-8"), url)
            found = {item["family"] for item in entries}
            required = {"chemmon"} if name == "chemmon" else {"foodex2", "maintenance"}
            missing = required - found
            if missing:
                errors.append(
                    f"{name} index did not list {', '.join(sorted(missing))}. Check the layout."
                )
            for entry in entries:
                records[identity(entry)] = entry
        except FETCH_ERRORS as exc:
            errors.append(f"Could not inspect {url} ({exc})")
    return records, errors


def publication_pdf(item: dict, fetch) -> bytes:
    """Try the public publisher PDF only. Never accept a landing page as a PDF."""
    url = item.get("url")
    doi = item.get("doi", "")
    if doi and re.fullmatch(r"10\.2903/sp\.efsa\.\d{4}\.en-\d+", doi):
        url = "https://efsa.onlinelibrary.wiley.com/doi/pdf/" + doi.replace(
            ".en-", ".EN-"
        )
    if not url:
        raise ValueError("No direct publication link")
    raw = fetch(url)
    if not raw.startswith(b"%PDF-") or b"%%EOF" not in raw[-4096:]:
        raise ValueError("No complete public PDF at the publication link")
    return raw


def zenodo_release(item: dict, fetch) -> tuple[dict, str]:
    """Follow the version chain of a specific guide. Never search arbitrary deposits."""
    result = json.loads(fetch(item["latest"]))
    if (
        str(result.get("conceptrecid")) != item["concept"]
        or result.get("status") != "published"
        or result.get("metadata", {}).get("access_right") != "open"
    ):
        raise ValueError("Unrecognised or non-public Zenodo version")
    files = [f for f in result.get("files", []) if f["key"].lower().endswith(".pdf")]
    if len(files) != 1:
        raise ValueError(
            "Expected one guide PDF. Review the new release and supplements."
        )
    pdf = files[0]
    info = {
        "record": result["id"],
        "version": result["metadata"].get("version"),
        "revision": result.get("revision"),
        "size": pdf["size"],
        "checksum": pdf["checksum"],
    }
    return info, pdf["links"]["self"]
