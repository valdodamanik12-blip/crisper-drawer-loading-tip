"""Write one loading screen tip for surviving everyday adult life.

The tip is a single sentence of at most 25 words, written to
``entry.txt`` in the output directory (``MAKEFUN_OUTPUT_DIR`` when set,
otherwise ``/output``).
"""

import os

TIP = (
    "Tip: Congratulations on buying vegetables; they will now watch "
    "you order takeout from the crisper drawer."
)


def main() -> None:
    # Guard the competition limits: one sentence, at most 25 words,
    # and the gate's 1..160 characters of UTF-8 text.
    assert 1 <= len(TIP) <= 160
    assert len(TIP.split()) <= 25
    assert TIP.endswith(".") and TIP.count(".") == 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TIP)


if __name__ == "__main__":
    main()
