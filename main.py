#!/usr/bin/env python3
"""make.fun entry: one sharp call on AI stocks versus Bitcoin over 12 months.

Writes entry.txt to MAKEFUN_OUTPUT_DIR (or /output), prints the line and its
character count, and asserts the 180 character limit and the no hedging rule.
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

MAX_CHARS = 180
HEDGES = ("maybe", "might", "could", "perhaps", "probably", "possibly", "arguably", "i think")

ENTRY = "AI stocks win the next twelve months: the capex is already committed, the earnings land every quarter, and Bitcoin still needs a buyer."


def target_dirs() -> list[Path]:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return [Path(override)]
    return [Path("/output"), Path("output")]


def write_entry(text: str) -> Path:
    errors: list[str] = []
    for directory in target_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            path = directory / "entry.txt"
            path.write_text(text, encoding="utf-8")
            return path
        except OSError as exc:
            errors.append(f"{directory}: {exc}")
    raise SystemExit("could not write entry.txt (" + "; ".join(errors) + ")")


def check(text: str) -> list[str]:
    problems: list[str] = []
    if len(text) > MAX_CHARS:
        problems.append(f"{len(text)} characters, over the {MAX_CHARS} limit")
    if not re.search(r"\b(AI stocks|Bitcoin)\b", text):
        problems.append("expected a side: AI stocks or Bitcoin")
    if "twelve months" not in text.lower() and "12 months" not in text.lower():
        problems.append("expected the twelve month horizon")
    found = [word for word in HEDGES if re.search(rf"\b{word}\b", text.lower())]
    if found:
        problems.append("hedging language: " + ", ".join(found))
    if "-" in text:
        problems.append("contains a dash used as punctuation")
    if not text.isascii():
        problems.append("contains non ASCII characters such as emoji")
    if "http" in text.lower() or "www." in text.lower():
        problems.append("contains a link")
    return problems


def main() -> int:
    text = ENTRY.strip()
    problems = check(text)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1

    out_file = write_entry(text)
    print(text)
    print()
    print(f"characters: {len(text)} / {MAX_CHARS}")
    print(f"bytes: {len(text.encode('utf-8'))}")
    print(f"written: {out_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
