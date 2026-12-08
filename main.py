#!/usr/bin/env python3
"""Best AI Shorts formula — lock hook, caption and retention.

The entry is a single formula text for a 30-second AI-themed Short:
the opening hook, the caption system, the second-by-second retention
map, the tool stack and the series rule, all in one block of at most
280 characters. Running this program writes that text to the entry
file (/output/entry.txt unless OUTPUT_DIR is set), with no trailing
newline. Pure Python 3 standard library; deterministic.
"""

import os
import sys

# The formula is assembled from its five labelled parts so the
# structure stays readable; the joined text is what gets judged.
SEGMENTS = [
    "HOOK: 06:00 alarm, $120\u2192$486, VO 'My agent traded while I slept.'",
    "CAPS: word-by-word bold white, $ yellow, low third.",
    "MAP: 0-2 hook, 3-11 three log stamps, 12-18 red trade, 19-25 balance, 26-30 'Hold or sell?'",
    "TOOLS: LLM+TTS+CapCut 9:16.",
    "SERIES: same frame, new coin daily.",
]

FORMULA = " ".join(SEGMENTS)

LIMIT = 280


def check(text: str) -> None:
    if not text.strip():
        raise ValueError("formula text is empty")
    if len(text) > LIMIT:
        raise ValueError(f"formula is {len(text)} chars, limit is {LIMIT}")
    if text != text.strip() or "\n" in text:
        raise ValueError("formula must be one clean line")


def write_entry(text: str) -> str:
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


def main() -> int:
    check(FORMULA)
    target = write_entry(FORMULA)
    print(f"entry written to {target} ({len(FORMULA)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
