#!/usr/bin/env python3
"""Write the entry letter to entry.txt in the output directory.

Gate: UTF-8 text of 1 to 700 characters, not only white space.
The letter below is 692 characters.
"""

import argparse
import os
from pathlib import Path

ENTRY = """Hey,

I know that silence after you hit send, when the number becomes a verdict. I once sent $180 to the wrong network, then sat on the kitchen floor refreshing a page that would never apologize. I was mourning the me who was supposed to be smarter.

Here's the one thing I kept: slow is not the opposite of brave. Before anything irreversible, I send a tiny test and read the address out loud, like a pilot with a checklist. It feels silly. That silliness has saved me more than confidence did.

A beginner's mistake is survivable, and it doesn't get the final word on you. Make tea. Let the kettle be the loudest thing tonight. Tomorrow we'll look at it together, with steadier hands.

— Me"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default=None)
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    output_dir = Path(
        args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY
    assert 1 <= len(written) <= 700
    assert written.strip()


if __name__ == "__main__":
    main()
