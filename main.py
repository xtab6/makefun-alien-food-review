"""One Star, Five Stars for the Food.

Writes one sentence, at most 200 characters, in the voice of an alien
tourist giving planet Earth a one-star review while still slipping in a
real compliment about the food.
"""

import os

LINE = (
    "One star: gravity assaults all four of my knees, the weather changes "
    "its mind hourly, and locals queue for fun \u2014 but the fried chicken "
    "earned this planet a second visit."
)


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(LINE))
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output folder, never the folder itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip check: what landed on disk must be exactly the sentence.
    with open(os.path.join(out_dir, "entry.txt"), "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
