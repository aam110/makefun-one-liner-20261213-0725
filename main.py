"""One-line Yelp review from a game character who has seen some things.

The player bunny-hops everywhere. Everywhere. The character has stopped
asking why and started reviewing.
"""

import os

REVIEW = (
    "★☆☆☆☆ You bunny-hopped 4,000 times — through my wedding, "
    "my father's funeral, and one hostage negotiation. "
    "The hostages now hop when they're nervous."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
