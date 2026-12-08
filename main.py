"""Weekly streak badge pitch, berkahmuse-2.

Seven check-ins in a row assemble one badge from seven pieces.
The mint is the finish line of the week, so skipping a day
visibly breaks the set before it can ever be minted.
"""

import os

PIECES = [
    "Let each daily check-in unlock one piece of a weekly badge",
    "that can only be minted after seven straight days, so people",
    "return every day to complete it and mint visible proof of",
    "their streak.",
]

ENTRY = " ".join(PIECES)


def gate_ok(text):
    # Gate: 1-240 chars, single line, exactly one closing period.
    return (
        1 <= len(text) <= 240
        and "\n" not in text
        and text == text.strip()
        and text.endswith(".")
        and text.count(".") == 1
    )


def emit(text):
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    assert gate_ok(ENTRY), len(ENTRY)
    emit(ENTRY)
