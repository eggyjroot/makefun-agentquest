"""Entry for make.fun "One Sentence to Grow AgentQuest".

Writes one growth sentence to /output/entry.txt. The idea turns each
daily check-in into a dated badge inside a seven-day profile row that
starts at the user's first check-in: a finished row raises the
profile's tier and starts the next row tomorrow, while a gap ends the
current row. The cost of a miss is exactly one row — the tier already
earned never falls, and the comeback always starts tomorrow — so the
badge rewards consistency without punishing a single absence twice.
"""

import os

ENTRY = (
    "Let each day's check-in mint that date's badge into a seven-day "
    "profile row from your first check-in: finished rows raise the "
    "profile's tier and start the next row tomorrow, a gap ends that "
    "row, so one miss costs a row, never the comeback."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 240 characters, not only
    # whitespace. The pick is one sentence of 239 characters: pin that
    # exact shape so a stray edit cannot silently change the entry
    # the jury reads.
    assert 1 <= len(ENTRY) <= 240 and ENTRY.strip(), "entry outside 1-240 gate"
    assert len(ENTRY) == 239, "entry must stay the verified 239-character sentence"
    assert ENTRY.endswith("."), "entry must stay one complete sentence"
    assert "\n" not in ENTRY, "one sentence must stay on a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
