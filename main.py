"""Entry for make.fun "One Sentence to Grow AgentQuest".

Writes one growth sentence to /output/entry.txt. The idea forms
five-person crews whose shared badge mints on every day at least four
members check in: the four-of-five threshold keeps one absence from
killing the day, the midnight deadline makes members chase whoever is
missing today instead of someday, and empty seats turn every crew
into a recruiting loop that brings new daily checkers in.
"""

import os

ENTRY = (
    "Form five-person crews whose shared badge mints on every day at "
    "least four members check in, so members chase whoever is missing "
    "before midnight and recruit friends to fill empty seats."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 240 characters, not only
    # whitespace. The pick is one sentence of 185 characters: pin that
    # exact shape so a stray edit cannot silently change the entry
    # the jury reads.
    assert 1 <= len(ENTRY) <= 240 and ENTRY.strip(), "entry outside 1-240 gate"
    assert len(ENTRY) == 185, "entry must stay the verified 185-character sentence"
    assert ENTRY.endswith("."), "entry must stay one complete sentence"
    assert "\n" not in ENTRY, "one sentence must stay on a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
