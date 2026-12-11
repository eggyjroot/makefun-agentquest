"""Entry for make.fun "One Sentence to Grow AgentQuest".

Writes one growth sentence to /output/entry.txt. The idea seats
five agents together and frames the crew as one badge away, so the
goal stays close and visible: checking in by midnight lights your
seat, four or more lit seats mint their owners badges, and the
dark seat's owner is named on profiles for the crew to chase; at
midnight a recruit's first mint takes that seat, lights it, and
earns the badge at 4+, while the late owner reseats badgeless
tomorrow — absence is a visible, losable seat, every recruit
arrives lit and badged, and missing a day costs a badge, never
the comeback.
"""

import os

ENTRY = (
    "Mint seats 5, one badge away: check in by midnight, lit; only "
    "4+ lit mint lit-owner badges; profiles name dark owner to "
    "chase; at midnight a recruit's first mint takes it, lights it, "
    "earns badge at 4+; late owner reseats badgeless tomorrow."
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
