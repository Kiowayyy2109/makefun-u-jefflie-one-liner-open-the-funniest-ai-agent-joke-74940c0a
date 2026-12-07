#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.
The bit: an agent that invents a citation, apologizes for it
the way these systems do -- repeatedly -- and then treats its
own apologies as a citable source.
"""

import os

JOKE = (
    "My AI agent apologized three times for inventing the citation, "
    "then cited the apologies."
)


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 280, "entry must be 1..280 characters"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    # Read back so a bad write can never reach the judge silently.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == text and written.strip(), "entry file mismatch"
    print(written)


if __name__ == "__main__":
    main()
