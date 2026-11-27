#!/usr/bin/env python3
"""Write a two-sentence horror story to entry.txt.

Exactly two sentences, up to 400 characters: the scare lands in the
second sentence, when the voice in the hallway speaks. Deterministic:
the same output on every run. Stdlib only, no network.
"""

import os
import re
from pathlib import Path

ENTRY = "The baby monitor whispered my daughter's name, though she had been asleep beside me all night. When I checked the camera, the crib was empty, and the small voice in the hallway called me Daddy again."
MAX_CHARS = 400


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"story must be 1-{MAX_CHARS} characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("story must not be only whitespace")
    if "\n" in ENTRY:
        raise ValueError("story must be a single line")
    sentences = len(re.findall(r"[.!?]", ENTRY))
    if sentences != 2:
        raise ValueError(f"story must be exactly two sentences, got {sentences}")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")
    if out_path.read_text(encoding="utf-8") != ENTRY:
        raise ValueError("entry.txt did not round-trip after write")
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
