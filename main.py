"""Last Words at 1 Percent — make.fun bounty entry.

Entry: "So this is how it ends. Not with a bang, but with a buffering wheel. Tell my charger I loved it — and my group chats I read everything."
Limit: one line, under 200 characters.
"""

import os
from pathlib import Path

ENTRY = "So this is how it ends. Not with a bang, but with a buffering wheel. Tell my charger I loved it — and my group chats I read everything."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
