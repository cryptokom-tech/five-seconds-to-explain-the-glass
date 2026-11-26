"""Five Seconds to Explain the Glass — make.fun entry.

Writes the house cat's one-sentence defence to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). Deterministic, stdlib
only, no network.
"""

import os

ENTRY = "You said everything on the table was mine except the glass, and I heard that as a schedule."


def check_gate(text: str) -> None:
    """Gate: UTF-8 text of 1-200 characters, not whitespace-only.

    The judge brief also requires exactly one sentence, so guard that too:
    a single full stop, at the end, and no apology markers.
    """
    assert 1 <= len(text) <= 200
    assert text.strip()
    assert text.count(".") == 1 and text.endswith(".")
    lowered = text.lower()
    for banned in ("sorry", "apolog", "my fault", "i didn't mean"):
        assert banned not in lowered


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY
    check_gate(written)


if __name__ == "__main__":
    main()
