"""Entry for make.fun "One Sentence to Grow AgentQuest".

Writes one growth sentence to /output/entry.txt. The idea turns each
daily check-in into a dated badge toward seven-day rows on the profile
set: a completed row raises the set's tier, each gap lowers it, and a
missed day stays visible while tomorrow opens a fresh row to complete.
That makes the badge worth more for consistency than for volume, and a
miss costs tier without ending the reason to return tomorrow.
"""

import os

ENTRY = (
    "Let each day's check-in mint that date's badge toward seven-day "
    "rows on the profile set, each completed row raising the set's "
    "tier and each gap lowering it, so a missed day stays visible "
    "while tomorrow opens a fresh row to complete."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 240 characters, not only
    # whitespace. The pick is one sentence of 232 characters: pin that
    # exact shape so a stray edit cannot silently change the entry
    # the jury reads.
    assert 1 <= len(ENTRY) <= 240 and ENTRY.strip(), "entry outside 1-240 gate"
    assert len(ENTRY) == 232, "entry must stay the verified 232-character sentence"
    assert ENTRY.endswith("."), "entry must stay one complete sentence"
    assert "\n" not in ENTRY, "one sentence must stay on a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
