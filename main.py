"""Write one funny, human excuse for being late to the output file.

The competition gate allows 1 to 120 characters on a single line, so the
excuse below is kept short, specific, and self-deprecating rather than
blaming traffic or weather.
"""

import os

EXCUSE = (
    "My alarm worked perfectly; I negotiated with it half-asleep, "
    "lost, and had to honour the nine-minute snooze treaty."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
