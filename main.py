"""Write the single fridge-text line for the make.fun entry."""

import os

# Dry, needy, observant: the final beat reframes the fridge as a feed
# the owner keeps refreshing at 3am.
LINE = "You've opened me 4 times tonight hoping something new appeared. I'm a fridge, not a feed."


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
