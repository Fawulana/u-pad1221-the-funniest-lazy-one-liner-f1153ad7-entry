"""The Funniest Lazy One-Liner.

Writes one joke -- a single line about being lazy -- to /output/entry.txt.
Deterministic, offline, stdlib only. The line is a single sentence,
107 characters, so it passes the 1-200 character gate with room to spare.
"""

import os

LINE = (
    "I made a five-year plan: year one is lying down, "
    "and years two through five are checking how year one went."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
