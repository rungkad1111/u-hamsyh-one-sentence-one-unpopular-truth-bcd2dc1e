#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest, slightly unpopular truth about everyday
life to /output/entry.txt. Deterministic, no network, no input read: the
line is a fixed string baked into this file.

Chosen line (one sentence, 95 characters):
    Most people do not want advice, they want someone to agree with the
    decision they already made.
"""

import os

TEXT = (
    "Most people do not want advice, they want someone to agree with "
    "the decision they already made."
)

# Gate the kit enforces on /output/entry.txt: 1-200 UTF-8 characters,
# not only white space; one sentence.
assert 1 <= len(TEXT) <= 200, f"text is {len(TEXT)} chars, gate allows 1-200"
assert TEXT.strip() == TEXT and TEXT.strip(), "entry must not be only whitespace"
assert "\n" not in TEXT and "\r" not in TEXT, "entry must be a single line"
assert TEXT.count(".") == 1 and TEXT.endswith("."), "entry must be exactly one sentence"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts characters, and the entry
    # must be exactly one line of plain text.
    with open("/output/entry.txt", "wb") as f:
        f.write(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
