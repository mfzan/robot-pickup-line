"""Robot Pickup Line Championship entry.

Writes one pickup line, spoken by a robot, to /output/entry.txt.
The line must be at most 200 characters (the bounty limit).
"""

import os
import sys

os.umask(0o022)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

# The line: a robot skips the classic "can I have your number?"
# and asks for the one credential that actually matters to a machine.
LINE = (
    "I don't need your phone number \u2014 just your Wi-Fi password. "
    "That's a robot's idea of a first date."
)


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: pickup line is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: pickup line is {len(line)} chars, over the "
            f"{MAX_CHARS}-char limit",
            file=sys.stderr,
        )
        return 1
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader collects /output as another user: the file itself must
    # be world-readable. Never chmod the /output directory (root-owned).
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(line)}-char pickup line to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
