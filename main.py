"""Write the final boss name entry for the make.fun bounty
'u-shino-name-the-final-boss-bba81f6d'.

The entry is a single short original boss name, nothing else.
Deterministic: the same bytes are written on every run.
"""

import os

# The name: a threnody is a song of mourning - the last song a world
# hears before it ends. Spoken aloud it lands like a final encounter.
BOSS_NAME = "The Hollow Threnody"


def main() -> None:
    # Gate check: entry must be 1-60 UTF-8 characters, not only whitespace.
    assert 1 <= len(BOSS_NAME) <= 60, "boss name out of gate range"
    assert BOSS_NAME.strip(), "boss name must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(BOSS_NAME)


if __name__ == "__main__":
    main()
