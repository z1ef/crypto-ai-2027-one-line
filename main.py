"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for 2027 to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line commits to a concrete, checkable outcome: AI agents settling more
value in stablecoins than all human retail crypto payments combined, with
the largest on-chain wallet belonging to a model rather than a person.
Pure stdlib, no network, deterministic output.
"""

import os
import stat

LINE = (
    "In 2027, AI agents will settle more value in stablecoins than all "
    "human retail crypto payments combined \u2014 and the largest wallet "
    "on-chain will belong to a model, not a person."
)


def main() -> None:
    # The gate requires 1 to 200 characters of non-whitespace text.
    stripped = LINE.strip()
    if not 1 <= len(stripped) <= 200:
        raise ValueError(f"entry line is {len(stripped)} chars, must be 1-200")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
