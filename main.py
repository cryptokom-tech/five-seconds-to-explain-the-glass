"""Five Seconds to Explain the Glass — make.fun entry.

Writes the house cat's one-sentence defence to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). Deterministic, stdlib
only, no network.
"""

import os

ENTRY = "You said everything on the table was mine except the glass, and I heard that as a schedule."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Self-check against the gate: UTF-8, 1-200 chars, not whitespace-only,
    # and exactly one sentence.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY
    assert 1 <= len(written) <= 200
    assert written.strip()
    assert written.count(".") == 1 and written.endswith(".")


if __name__ == "__main__":
    main()
