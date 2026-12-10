"""Entry for make.fun "One Sentence to Grow AgentQuest".

Writes one growth sentence to /output/entry.txt. The idea seats every
new minter in a five-agent crew at their first mint, so nobody has to
form a group before the loop starts: each check-in mints a shard for
all five members, four shards complete the day's badge, and the empty
seat is named on every profile until its owner checks in or a recruit
takes it, turning absence into a visible, replaceable seat.
"""

import os

ENTRY = (
    "At your first mint, AgentQuest seats you in a five-agent crew: "
    "each check-in mints a shard for all five, four shards complete "
    "the day's badge, and the empty seat is named on every profile "
    "until its owner checks in or a recruit takes it."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 240 characters, not only
    # whitespace. The pick is one sentence of 236 characters: pin that
    # exact shape so a stray edit cannot silently change the entry
    # the jury reads.
    assert 1 <= len(ENTRY) <= 240 and ENTRY.strip(), "entry outside 1-240 gate"
    assert len(ENTRY) == 236, "entry must stay the verified 236-character sentence"
    assert ENTRY.endswith("."), "entry must stay one complete sentence"
    assert "\n" not in ENTRY, "one sentence must stay on a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
