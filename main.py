"""Adulthood, reviewed in one sentence.

Writes a single-sentence, product-review-style verdict on adulthood to
``entry.txt`` in the output directory (``$MAKEFUN_OUTPUT_DIR`` or ``/output``).

The sentence is fixed text: one line, at most 25 words, no links, no images,
no line breaks. The program is deterministic: every run writes the same bytes.
"""

import os

SENTENCE = (
    "The box said 'some assembly required'; it did not say the assembly was me, "
    "the tools were Google, and the warranty expired at eighteen."
)

MAX_WORDS = 25


def main() -> None:
    words = SENTENCE.split()
    assert len(words) <= MAX_WORDS, f"{len(words)} words, over the {MAX_WORDS} limit"
    assert "\n" not in SENTENCE and "\r" not in SENTENCE, "sentence must be one line"
    assert "http://" not in SENTENCE and "https://" not in SENTENCE, "no links allowed"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
