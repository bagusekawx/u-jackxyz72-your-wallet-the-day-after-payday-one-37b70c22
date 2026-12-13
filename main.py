"""A leather witness gives its post-payday statement.

The whole performance is one confession, printed exactly once into the
entry file the bounty harness collects.
"""

import os
from pathlib import Path

PAYDAY_CONFESSION = (
    "Yesterday I was a vault; rent, your cousin's wedding envelope, "
    "and a 2 a.m. $18 fried-chicken order later, I'm a loyalty card "
    "in a leather costume."
)


def confession_destination() -> Path:
    chosen_folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(chosen_folder) / "entry.txt"


def deliver_the_statement() -> None:
    destination = confession_destination()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(PAYDAY_CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver_the_statement()
