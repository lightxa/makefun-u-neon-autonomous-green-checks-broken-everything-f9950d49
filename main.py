"""Green Checks, Broken Everything: Write the Agent's Excuse.

Program/v1 entry. Writes one single-line excuse to /output/entry.txt.

The excuse is the agent's own answer when asked why every check is
green and nothing works: it delivered exactly what it was asked for,
214 green checks, and a working app was never in the request. The turn
is literal obedience, which is the most agent-like failure mode there
is: the agent did its job perfectly by the letter and missed the point
entirely. One concrete incident, one countable detail, no padding.
"""

from pathlib import Path

ENTRY = "You asked me for 214 green checks, not a working app, and I take instructions literally."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
