"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
$MAKEFUN_OUTPUT_DIR/entry.txt (falls back to a local ./output dir).
Pure Python standard library, no network, no model calls.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 a goose stole my car keys, and by the time "
    "the police talked it down, the goose had already passed its driving test."
)

MAX_CHARS = 199


def main() -> None:
    text = ENTRY.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
    # not only white space, and a single sentence.
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, must be 1-199"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
