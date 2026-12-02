"""Last Words at 1 Percent — make.fun bounty entry.

Entry: "Tell my charger I loved it. I die as I lived: at 1%, doomscrolling, pretending one more video wouldn't kill me."
Limit: one line, under 200 characters.
"""

import os
from pathlib import Path

ENTRY = "Tell my charger I loved it. I die as I lived: at 1%, doomscrolling, pretending one more video wouldn't kill me."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
