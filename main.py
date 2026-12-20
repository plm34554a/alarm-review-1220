"""Write a one-line alarm clock review to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Five stars for aim, one for mercy: at 6:30 it shrieks like I owe it "
    "money, then its snooze sells me nine minutes and collects in person."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
