"""The alarm clock explains itself — make.fun one-line entry."""

import os

# In the clock's own voice, with the snooze button as evidence.
# One line, 115 characters, comfortably inside the 200 gate.
# Local run confirmed entry.txt matches, no trailing newline.
SETUP = "I did ring at 7 — you snoozed me nine times, so I assumed "
TWIST = "we were in a committed relationship and let you sleep in."
LINE = SETUP + TWIST


def emit():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as stream:
        stream.write(LINE)


if __name__ == "__main__":
    emit()
