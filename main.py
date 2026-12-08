#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes one system-prompt sentence to /output/entry.txt. The sentence
targets the hallucinated-API failure mode: coding agents routinely call
functions, APIs, and flags that do not exist, then build on the fiction.
The fix names a concrete verification step (grep the codebase or read
its docs), a stop condition (cannot confirm), and the forbidden fallback
(inventing it) — precise enough to paste into a system prompt unchanged.
"""

from pathlib import Path

SENTENCE = (
    "Before calling any function, API, or flag, grep this codebase or "
    "read its docs to confirm it exists; if you cannot confirm it, say "
    "so and stop instead of inventing it."
)

MAX_CHARS = 200


def validate(sentence: str) -> None:
    if not isinstance(sentence, str):
        raise TypeError("sentence must be a string")
    if not sentence.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(sentence) > MAX_CHARS:
        raise ValueError("entry must be at most 200 characters")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    sentence.encode("utf-8")  # the gate requires UTF-8 text


def main() -> None:
    validate(SENTENCE)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
