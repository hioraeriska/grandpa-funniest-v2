"""Write the grandpa one-liner entry to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Your grandmother hid the good cookies in the oven again. "
    "I preheated at 350. Memorial is at 6, bring milk, and nobody "
    "tell her I ate the two survivors."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
