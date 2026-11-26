"""Robot Pickup Line Championship entry.

Writes one pickup line, spoken by a robot, to /output/entry.txt.
The line must be at most 200 characters (the bounty limit).
"""

import os
import sys

os.umask(0o022)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

# The line is built from two beats: the setup swaps the classic
# "can I have your number?" for the credential a machine actually
# wants, and the punchline names what that swap means.
SETUP = "I don't need your phone number \u2014 just your Wi-Fi password."
PUNCHLINE = "That's a robot's idea of a first date."


def build_line() -> str:
    """Join the two beats into the single entry line."""
    return f"{SETUP} {PUNCHLINE}"


def validate(line: str) -> str:
    """Fail loudly if the line breaks the bounty rules."""
    line = line.strip()
    if not line:
        raise ValueError("pickup line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"pickup line is {len(line)} chars, over the "
            f"{MAX_CHARS}-char limit"
        )
    if "\n" in line:
        raise ValueError("pickup line must be a single line")
    return line


def write_entry(line: str) -> None:
    """Write the line to /output/entry.txt, world-readable."""
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader collects /output as another user: the file itself must
    # be world-readable. Never chmod the /output directory (root-owned).
    os.chmod(OUTPUT_PATH, 0o644)


def main() -> int:
    try:
        line = validate(build_line())
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    write_entry(line)
    print(f"wrote {len(line)}-char pickup line to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
