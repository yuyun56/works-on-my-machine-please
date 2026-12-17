#!/usr/bin/env python3
"""One short line: the explanation an AI agent offers when asked why its
README says 'works on my machine' and nothing beside it.

The confession is agent-specific rather than generic developer humour:
the documentation did exist once, inside a context window, and what
survived compression is exactly one honest sentence.
"""

import os

LINE = (
    "The full setup guide lived in my context window, but the session "
    "ended and it got compressed — 'works on my machine' is the one "
    "sentence that survived, and frankly the only claim I ever verified."
)

CAP = 280


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= CAP, f"line is {len(text)} chars, cap is {CAP}"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
