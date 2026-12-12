"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI
agents in 2027 to /output/entry.txt. The line is a fixed constant:
no network, no randomness, no input, so every run writes the same
143 characters.
"""

import os

LINE = (
    "60% likely: by December 2027, at least one AI-agent marketplace "
    "will require agents to stake Bitcoin as a bond, forfeited if a "
    "paid task fails."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
