"""Funniest CAPTCHA One-Liner — make.fun entry.
Competition: u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15
The program writes one CAPTCHA-voice line into entry.txt.
"""

from os import environ
from pathlib import Path

# The machine speaks: polite, suspicious, and holding a refresh
# button it is not afraid to use.
ENTRY_TEXT = "'Select all squares with traffic lights.' Take your time. I have all day, three failed attempts, and a refresh button I'm not afraid to use.\n"


# Fixed text only: the output never changes between runs.

def write_entry() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
