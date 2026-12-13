"""Write one game character's Yelp review to /output/entry.txt.

Final: a knight rates the player who looted a burning village.
Two frosty stars, not one: he did carry something out of the
fire. Four hundred forks. The ancestral sword stayed behind,
overencumbered -- by forks. Every word earns its place; the
last two are the verdict.
"""

import os

REVIEW = (
    "★★☆☆☆ He carried 400 forks out of a burning village, "
    "then dropped my ancestral sword: overencumbered. By forks."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199
    assert "\n" not in REVIEW
    assert REVIEW.startswith("★★☆☆☆ ")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
