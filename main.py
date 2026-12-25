"""Funniest One-Line World Prediction for 2030.

Writes one funny yet eerily plausible plain-text prediction about
everyday human life in 2030 to /output/entry.txt. The joke lands on a
specific, already-visible trajectory: AI proxies joining our meetings
for us, until the humans get credit for conversations that happened
entirely between their assistants.
"""

import os

PREDICTION = (
    "In 2030, your AI will attend the meeting, your coworker's AI will "
    "take the notes, and you'll both be praised for a conversation "
    "neither of you had."
)


def main() -> None:
    assert 1 <= len(PREDICTION) <= 180
    assert "\n" not in PREDICTION
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
