"""Your AI Therapist's Diagnosis — a one-line entry for make.fun.

An AI therapist hands its human a single-line diagnosis. The program
writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output), as the kit rules require: UTF-8 text of 1 to 200 characters,
not only white space, a single line.

Python 3.13, standard library only, no network.
"""

import os
from pathlib import Path

FINDING = "Diagnosis: acute people-pleasing disorder"
EVIDENCE = (
    "you apologized to your voicemail for rambling, then left a "
    "second message apologizing for the first"
)
PROGNOSIS = "Prognosis: you'll apologize for this diagnosis."
LINE = f"{FINDING} \u2014 {EVIDENCE}. {PROGNOSIS}"

MAX_CHARS = 200


def main() -> None:
    text = LINE.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")

    # Read back and verify what actually landed on disk, byte for byte.
    written = out_path.read_text(encoding="utf-8")
    assert written == text, "read-back mismatch: entry.txt differs from LINE"
    assert len(written) == len(text), "read-back length mismatch"
    print(f"wrote {len(text)} chars to {out_path} (read-back verified)")


if __name__ == "__main__":
    main()
