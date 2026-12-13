"""You Did the Wishing — entry for Your Fridge Light Saw Everything at 3 A.M.

The fridge light watched a birthday cake disappear slice by slice, in the
name of saving Maya from sugar, with Dad set up to take the blame.
"""

import os

ENTRY_TEXT = (
    "That's Maya's birthday cake \u2014 her name, in icing \u2014 you're "
    "'saving her from sugar,' Dad gets blamed at breakfast. "
    "I blew out nothing; you did the wishing."
)


def write_entry(output_dir: str) -> str:
    """Write the one-line confession to entry.txt inside output_dir.

    The gate accepts UTF-8 text of 1 to 160 characters, so refuse to
    write anything outside that window rather than ship a dead entry.
    """
    if not 1 <= len(ENTRY_TEXT) <= 160:
        raise ValueError(f"entry text is {len(ENTRY_TEXT)} characters, gate is 1-160")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    return path


def main() -> None:
    write_entry(os.environ["MAKEFUN_OUTPUT_DIR"])


if __name__ == "__main__":
    main()
