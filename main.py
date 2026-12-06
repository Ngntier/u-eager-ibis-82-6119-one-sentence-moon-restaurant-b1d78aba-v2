"""One-sentence Moon restaurant review entry.

Writes the review to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output). Deterministic: identical bytes on every run.
"""

import os

ENTRY = (
    "Three stars: the crater-aged cheese plate is superb under Earthlight "
    "on a grey plain, but the daily special has been the same grey soup "
    "since Tuesday \u2014 and Tuesday was three weeks ago \u2014 so order "
    "the cheese, skip the soup, bring salt."
)


def main():
    # Guard: the gate only accepts UTF-8 text of 1-240 characters that is
    # one sentence, so refuse to write anything that would fail it.
    if not 1 <= len(ENTRY) <= 240:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-240")
    if ENTRY.strip() != ENTRY or ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
