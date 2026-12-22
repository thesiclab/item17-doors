"""Check the public catalog with Item 17's v2 parser and publication rules."""

import ipaddress
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

from common import doors

WRITE_METHODS = {"POST", "PUT", "PATCH", "DELETE"}
JUSTIFICATION = re.compile(r"^free-writes:[ \t]+([a-z0-9-]+)[ \t]+-[ \t]+(\S.*)$", re.MULTILINE)
PRIVATE_TEXT = {
    "private hostname": re.compile(r"\.ts\.net\b", re.IGNORECASE),
    "home path": re.compile(r"/(?:home|root|Users)/\S|~[/\\]\S|[A-Z]:\\Users\\\S", re.IGNORECASE),
    "email address": re.compile(r"[\w.%+\-]+@[\w.\-]+\.[A-Za-z]{2,}\b"),
}
IP_LITERAL = re.compile(r"(?<![\d.])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?!\d)|(?<![\da-f:])(?:[\da-f]*:){2,}[\da-f:.]*", re.IGNORECASE)
LOCAL_SUFFIXES = (".localhost", ".local", ".internal", ".test", ".invalid", ".example", ".onion", ".home.arpa")


def private_shape(text):
    for label, pattern in PRIVATE_TEXT.items():
        if pattern.search(text):
            return label
    for match in IP_LITERAL.finditer(text):
        try:
            addr = ipaddress.ip_address(match.group().rstrip("."))
        except ValueError:
            continue
        if not addr.is_global or addr.is_multicast:
            return "non-public IP address"
    return None


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for key, child in value.items():
            yield key
            yield from strings(child)
    elif isinstance(value, list):
        for child in value:
            yield from strings(child)


def scrub(values):
    for value in values:
        if label := private_shape(value):
            raise ValueError(f"contains a {label}; remove it before publishing")


def validate_template(manifest):
    readme = manifest.with_name("README.md")
    if manifest.is_symlink() or readme.is_symlink() or not readme.is_file():
        raise ValueError("expected regular door.json and README.md files")
    doc = json.loads(manifest.read_bytes())
    scrub(strings(doc))
    if "api_mode" in doc:
        if doc.pop("api_mode") not in ("chat_completions", "anthropic_messages"):
            raise ValueError("unsupported provider API mode")
    if doc.get("account") == "{{account}}":
        doc["account"] = "Provider account"
    if doc.get("upstream") == "https://{{host}}":
        doc["upstream"] = "https://api.example.org"
    auth = doc.get("auth")
    if isinstance(auth, dict) and auth.get("credential") == "{{seal}}":
        auth["credential"] = "provider-seal"
    door = doors.parse(doc)
    if manifest.parent.name != door.name:
        raise ValueError("door name must match its directory")
    host = urlsplit(door.upstream).hostname or ""
    if not door.upstream.startswith("https://") or host == "home.arpa" or host.endswith(LOCAL_SUFFIXES):
        raise ValueError("upstream must be a public HTTPS origin; adapters are not accepted here")
    if "." not in host and ":" not in host:
        raise ValueError("upstream must use a fully qualified hostname or a public IP address")
    text = readme.read_text(encoding="utf-8")
    scrub((text,))
    justified = {row_id for row_id, _ in JUSTIFICATION.findall(text)}
    for row in door.rows:
        if row.tier == "free" and not WRITE_METHODS.isdisjoint(row.methods) and row.id not in justified:
            raise ValueError(f"README.md needs a nonempty 'free-writes: {row.id} - reason' line")


def main():
    root = Path(__file__).resolve().parents[1]
    catalog = root / "doors"
    entries = sorted(catalog.iterdir())
    manifests = sorted(catalog.rglob("door.json"))
    if not manifests:
        print("No door templates found", file=sys.stderr)
        return 1

    failed = False
    try:
        summaries = json.loads((root / "catalog.json").read_bytes())
        if not isinstance(summaries, dict) or set(summaries) != {p.parent.name for p in manifests} or not all(
                isinstance(text, str) and text.strip() == text and text and "\n" not in text and "\r" not in text
                for text in summaries.values()):
            raise ValueError("expected one single-line description per door")
        scrub(summaries.values())
    except (OSError, ValueError) as error:
        print(f"catalog.json: {error}", file=sys.stderr)
        failed = True
    for file in (root / "README.md", root / "CONTRIBUTING.md"):
        try:
            scrub((file.read_text(encoding="utf-8"),))
        except (OSError, ValueError) as error:
            print(f"{file.relative_to(root)}: {error}", file=sys.stderr)
            failed = True
    for entry in entries:
        if entry.is_symlink() or not entry.is_dir() or {p.name for p in entry.iterdir()} != {"door.json", "README.md"}:
            print(f"{entry.relative_to(root)}: expected one directory with only door.json and README.md", file=sys.stderr)
            failed = True
    for manifest in manifests:
        label = manifest.relative_to(root)
        if manifest.parent.parent != catalog:
            print(f"{label}: expected doors/<name>/door.json", file=sys.stderr)
            failed = True
            continue
        try:
            validate_template(manifest)
        except (OSError, TypeError, ValueError) as error:
            print(f"{label}: {error}", file=sys.stderr)
            failed = True
        else:
            print(f"OK {label}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
