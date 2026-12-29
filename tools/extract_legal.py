#!/usr/bin/env python3
"""Extract Modii's in-app legal documents into tools/legal/legal.json.

Usage:
    python3 tools/extract_legal.py /path/to/Modii/Quiet/Paywall/QuietLegalView.swift

The website build only reads legal.json; this helper documents how the copy was
obtained and lets us refresh it when the in-app documents change.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

LOCALE_TO_DOC = {
    "en": ("enTerms", "enPrivacy"),
    "zh-hans": ("zhHansTerms", "zhHansPrivacy"),
    "zh-hant": ("zhHantTerms", "zhHantPrivacy"),
    "ja": ("jaTerms", "jaPrivacy"),
}


def clean(block: str) -> list[str]:
    lines = [line.strip() for line in block.strip().splitlines()]
    return [line for line in lines if line]


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: extract_legal.py PATH_TO_QuietLegalView.swift")
    source = Path(sys.argv[1])
    text = source.read_text(encoding="utf-8")
    pattern = re.compile(
        r'private static let (\w+) = QuietLegalCopy\(\s*'
        r'title:\s*"([^"]+)",\s*updated:\s*"([^"]+)",\s*body:\s*"""(.*?)"""\s*\)',
        re.S,
    )
    docs = {}
    for name, title, updated, body in pattern.findall(text):
        blocks = []
        for raw in body.split("\n\n"):
            lines = clean(raw)
            if not lines:
                continue
            if len(lines) == 1 and lines[0].startswith("## "):
                blocks.append({"type": "heading", "text": lines[0][3:].strip()})
            else:
                blocks.append({"type": "paragraph", "text": " ".join(lines)})
        docs[name] = {"title": title, "updated": updated, "blocks": blocks}

    out = {"source": "Modii/Quiet/Paywall/QuietLegalView.swift", "locales": {}}
    for locale, (terms_key, privacy_key) in LOCALE_TO_DOC.items():
        for key in (terms_key, privacy_key):
            if key not in docs:
                raise SystemExit(f"missing legal document: {key}")
        out["locales"][locale] = {
            "terms": docs[terms_key],
            "privacy": docs[privacy_key],
        }

    target = Path(__file__).resolve().parent / "legal" / "legal.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {target}")
    for locale, docs_by_kind in out["locales"].items():
        for kind, doc in docs_by_kind.items():
            print(f"{locale:8s} {kind:7s} {len(doc['blocks']):2d} blocks  {doc['title']}")


if __name__ == "__main__":
    main()
