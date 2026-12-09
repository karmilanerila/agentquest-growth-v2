"""AgentQuest growth pitch entry (V2).

Writes one sentence proposing a single way to grow AgentQuest:
paired check-ins where both partners must check in on the same day
to earn a shared bonus badge mint, so each check-in nudges the
partner back the next day.

Mechanism family: duo/paired check-in with a shared bonus mint.
Deliberately NOT the V1 family (streak-gated limited mint): no
scarcity, no streak gate — the reward is earned jointly, every day,
by two partners showing up together.
"""

import os

ENTRY = (
    "Let two users pair up so both earn a shared bonus badge mint only "
    "when both check in the same day, turning each check-in into a nudge "
    "that pulls a partner back daily."
)


def main() -> None:
    # Local gate mirror of the competition gate: UTF-8, 1-240 chars,
    # one sentence, not only whitespace.
    text = ENTRY.strip()
    assert 1 <= len(text.encode("utf-8")) <= 240, "entry out of gate range"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
