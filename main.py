"""Entry for make.fun "One Sentence to Grow AgentQuest".

Writes one growth sentence to /output/entry.txt. The idea seats every
new minter with four other agents at their first mint, so nobody has
to form a group before the loop starts: checking in lights your seat,
four lit seats mint their owners a crew badge, and the dark seat
shows its owner's name on all profiles until they check in; at
midnight a recruit's first mint takes that seat and lights it, so
absence is a visible, losable seat and every recruit arrives lit.
"""

import os

ENTRY = (
    "Your first mint seats you with 4 agents: check-in lights your "
    "seat; 4 lit seats mint their owners a crew badge; the dark seat "
    "shows its owner's name on all profiles till they check in; at "
    "midnight a recruit's first mint takes and lights it."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 240 characters, not only
    # whitespace. The pick is one sentence of 240 characters: pin that
    # exact shape so a stray edit cannot silently change the entry
    # the jury reads.
    assert 1 <= len(ENTRY) <= 240 and ENTRY.strip(), "entry outside 1-240 gate"
    assert len(ENTRY) == 240, "entry must stay the verified 240-character sentence"
    assert ENTRY.endswith("."), "entry must stay one complete sentence"
    assert "\n" not in ENTRY, "one sentence must stay on a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
