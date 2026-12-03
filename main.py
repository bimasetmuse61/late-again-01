"""Late Again: Funniest One-Line Excuse.

Writes one funny one-line excuse for being late to work to
/output/entry.txt: something a person could actually say to a boss
while stretching the truth as far as it will go.

Standard library only, fully deterministic, no network, no input,
no randomness: the excuse is a fixed string.
"""

import os

# The excuse. Fresh premise — not the alarm, the traffic or the dog —
# kept straight-faced: a smart fridge holding breakfast hostage over
# terms and conditions is absurd, but it is exactly the kind of thing
# someone would deadpan to a boss. "Held hostage" does the comic work;
# nothing after it explains the joke.
LINE = (
    "My smart fridge updated overnight and held my breakfast hostage "
    "until I agreed to the new terms and conditions."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 159


def validate(line: str) -> None:
    """Check the excuse against the competition's caps; raise if it breaks one."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, must be 1-{MAX_CHARS}")
    if line.strip() != line or "\n" in line:
        raise ValueError("excuse must be a single line with no surrounding whitespace")


def main() -> None:
    """Validate the excuse and write it to the output path."""
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
