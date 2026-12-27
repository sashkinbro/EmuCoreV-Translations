# EmuCoreV project / Copyright (C) 2026 EmuCoreV team
"""Checks catalog.json by the rules of the README. Run: python tools/check.py"""
import json
import pathlib
import re
import sys

PARTS = {"text", "images", "voice", "partial"}
FIELDS = {"id", "game", "language", "titles", "version", "authors", "page", "source", "content", "notes", "file"}


def problems(entry):
    if set(entry) - FIELDS:
        yield f"unknown fields {sorted(set(entry) - FIELDS)}"
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,95}", entry.get("id", "")):
        yield "a wrong id"
    if not entry.get("game", "").strip():
        yield "no game"
    if not re.fullmatch(r"[a-z]{2,3}(-[A-Z][a-z]{3})?(-[A-Z]{2})?", entry.get("language", "")):
        yield f"a wrong language {entry.get('language')!r}"
    for title in entry.get("titles", []):
        if not re.fullmatch(r"PC[A-Z]{2}\d{5}", title.get("id", "")):
            yield f"a wrong title id {title}"
        if not re.fullmatch(r"(\d{1,2}\.\d\d)?", title.get("version", "")):
            yield f"a wrong game version {title}"
    for url in [entry.get("page", "")] + ([entry["file"].get("url", "")] if "file" in entry else []):
        if not re.fullmatch(r"https://[^\s/@]+\.[^\s/@]+(/\S*)?", url):
            yield f"a wrong address {url!r}"
    if not set(entry.get("content", [])) <= PARTS:
        yield f"unknown content {entry['content']}"
    if entry.get("notes") and not entry["notes"].get("en"):
        yield "notes without English"
    if "file" in entry and not (re.fullmatch(r"[0-9a-f]{64}", entry["file"].get("sha256", "")) and entry["file"].get("size", 0) > 0):
        yield "a file without its size and SHA-256"


def main():
    catalog = json.loads((pathlib.Path(__file__).parent.parent / "catalog.json").read_text(encoding="utf-8"))
    found = [] if catalog.get("format") == 1 else ["format has to be 1"]
    ids = set()
    for entry in catalog["translations"]:
        found += [f"{entry.get('id')}: {text}" for text in problems(entry)]
        if entry.get("id") in ids:
            found.append(f"{entry['id']}: twice in the list")
        ids.add(entry.get("id"))
    print("\n".join(found) or f"{len(ids)} translations, no problems")
    return bool(found)


if __name__ == "__main__":
    sys.exit(main())
