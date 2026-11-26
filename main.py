"""Entry for "The Battery's Last Text to Its Charger".

The bounty asks for one line, at most 200 characters: the phone
battery's final message to the charger it waited for all day.

The line below is written as a last text from a battery that spent the
whole day at 1%, kept alive only by its owner's late-night scrolling,
and now gives up with a final, petty instruction: make sure the charger
knows it waited. The comedy is a dying battery treating the charger
like an absent partner who never came home.
"""

ENTRY = (
    "You left me at 1% all day. I survived your 2 a.m. doomscroll, "
    "but I'm done. Tell the charger I waited. Tell it I waited so "
    "long I died."
)


def get_entry():
    """Return the entry line exactly as it should be judged."""
    return ENTRY


def write_entry():
    """Write the entry to the output directory and return its path."""
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(get_entry())
    return path


def main():
    path = write_entry()
    print(f"Wrote entry to {path}")


if __name__ == "__main__":
    main()
