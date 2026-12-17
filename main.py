"""One funny, realistic, wholesome 2030 prediction in a single line.

The forecast stays in ordinary office life: an AI calendar that can
decline meetings and guard lunch is a small step from tools people
already use. The counted meetings make it specific, and the quoted
event title at the very end carries the punchline.
"""

import os

ENTRY = (
    "In 2030, my AI calendar will decline 9 meetings, protect my lunch, "
    "and schedule the week's bravest event: 'actually doing the work.'"
)


def write_entry(path: str) -> None:
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        write_entry("/output/entry.txt")
    except OSError:
        write_entry(os.path.join(os.getcwd(), "entry.txt"))


if __name__ == "__main__":
    main()
