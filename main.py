"""Entry program: one joke about a phone dying at 1% battery.

The comedy is the pleading. At the last percent everyone starts
negotiating with the phone as if it could hear, promise, or relent —
and the line lets that drama build, then reminds the reader what is
actually being begged: a rectangle.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). Fixed string, identical bytes on every run;
standard library only, no network, reads nothing outside the repo.
"""

import os

LINE = (
    "1% battery turns me into a hostage negotiator: 'Just stay with me "
    "until my stop, that's all I ask,' I whisper to a rectangle."
)


def main() -> None:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
