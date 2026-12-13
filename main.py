"""Entry for 'Funniest One-Line Review of Being Human Wins'.

Writes a single-sentence product review of being human, closing with a
star rating, to /output/entry.txt. The joke pairs concrete receipts:
two nostrils supplied, only one on duty at a time, and the shift
change lands at 2am -- hence one star.
"""

import os
import sys

# The review itself: one sentence, well under the 25-word cap, closed
# by a one-star rating that the complaint has earned.
REVIEW = (
    "Includes two nostrils, but only one works at a time, "
    "and it switches shifts at 2am. \u2605\u2606\u2606\u2606\u2606"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 25
MAX_CHARS = 180
STAR_CHARS = "\u2605\u2606"


def word_count(text):
    """Count words conservatively: every whitespace token counts,
    including the star-rating token, so the cap holds either way."""
    return len(text.split())


def validate(text):
    """Refuse to ship anything the gate or the brief would reject."""
    if not text.strip():
        raise ValueError("review is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"review is {len(text)} chars, cap is {MAX_CHARS}")
    words = word_count(text)
    if words > MAX_WORDS:
        raise ValueError(f"review is {words} words, cap is {MAX_WORDS}")
    rating = text.rsplit(" ", 1)[-1]
    if len(rating) != 5 or any(ch not in STAR_CHARS for ch in rating):
        raise ValueError("review must close with a five-symbol star rating")
    filled = rating.count("\u2605")
    if not 1 <= filled <= 5:
        raise ValueError("star rating must be between one and five stars")
    body = text[: -len(rating)].strip()
    if body.count(".") != 1 or not body.endswith("."):
        raise ValueError("review body must be exactly one sentence")
    text.encode("utf-8")  # gate requires UTF-8; fail here, not there
    return text


def main():
    review = validate(REVIEW)
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    # Write only the file inside /output; never chmod or remove the
    # directory itself, which belongs to the grader.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(review + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
