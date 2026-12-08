"""Streak-badge entry for One Sentence to Grow AgentQuest.

Angle for berkahmuse-2: a weekly badge assembled piece by piece
through daily check-ins, mintable only after seven straight days,
so the mint itself becomes visible proof of the streak.
"""

import os
from pathlib import Path

SENTENCE = (
    "Let each daily check-in unlock one piece of a weekly badge "
    "that can only be minted after seven straight days, so people "
    "return every day to complete it and mint visible proof of "
    "their streak."
)


def main() -> None:
    text = " ".join(SENTENCE.split())
    if not 1 <= len(text) <= 240 or not text.strip():
        raise ValueError(f"entry length out of gate: {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
