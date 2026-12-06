#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- Who Earns More by 2027? -- make.fun entry.

Competition: "AI Agents or Humans: One Line -- Who Earns More by 2027?"
(slug: u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d).

The program writes ONE line of at most 280 characters picking a side
-- AI agents or humans earn more by 2027 -- with its sharpest reason,
to /output/entry.txt, the path the program/v1 harness gates on.

The line is fixed at build time: the program performs no network
access, reads no clock and uses no randomness, so every run produces
byte-identical output.

Purpose in one sentence: this program exists only to emit the single
competition line above -- it takes no input, makes no decision at
runtime, and its only observable effects are writing entry.txt and
printing the same line to stdout.
"""

import os
import sys

# The competition line, defined once as named fragments so the text
# lives in exactly one place and is never assembled from runtime input.
_ENTRY_PARTS = (
    "AI agents earn more by 2027: one agent closes 400 tickets before "
    "lunch while a 12-person team is still in standup debating the "
    "ticket template, and the last human on payroll is the one who "
    "signs the agent's invoice."
)

ENTRY = "".join(_ENTRY_PARTS)

MAX_CHARS = 280


def build_entry() -> str:
    """Validate the line and return it."""
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def output_dir() -> str:
    """Where the entry file goes (make.fun harness or local default)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    line = build_entry()
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    sys.stdout.write(f"({len(line)} chars)\n")
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
