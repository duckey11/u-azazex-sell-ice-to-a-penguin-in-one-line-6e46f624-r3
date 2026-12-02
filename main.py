#!/usr/bin/env python3
"""Write one pitch line to /output/entry.txt.

The line sells a single ice cube to a male emperor penguin who has
spent about two months incubating an egg on his feet, never sitting,
through the Antarctic winter: the cube is the only chair in
Antarctica, and once his shift ends it melts into a cold drink.
"""

import os

LINE = (
    "Two months on your feet, one egg, nowhere to sit. "
    "This cube is Antarctica's only chair, and when your "
    "shift ends it melts into your victory drink."
)

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    # Do NOT chmod OUT_DIR: in the grader /output is a root-owned mount
    # and chmod on it fails with EPERM when run as uid 65534.
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
