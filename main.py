"""Two Drops Left: write the passive-aggressive coffee machine note.

The grader runs this program and reads the single line it writes to
/output/entry.txt. The gate accepts UTF-8 text of 1 to 180 characters,
so the note is checked against that limit before it is written.
"""

from pathlib import Path

# The note taped above the pot: warm on the surface, with the sting in
# the middle ("not enough to prove you do") and an office-satire tail.
NOTE = (
    "Thanks for the two drops: enough to prove the machine works, "
    "not enough to prove you do. Kindly brew the next pot before "
    "your next meeting about teamwork."
)

MAX_CHARACTERS = 180


def check(note: str) -> None:
    """Fail loudly rather than hand the gate an invalid entry."""
    if not note.strip():
        raise ValueError("the note is empty")
    if "\n" in note or "\r" in note:
        raise ValueError("the note must be a single line")
    if len(note) > MAX_CHARACTERS:
        raise ValueError(f"the note is {len(note)} characters, over {MAX_CHARACTERS}")


def output_path() -> Path:
    out_dir = Path("/output")
    if out_dir.is_dir():
        return out_dir / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    check(NOTE)
    path = output_path()
    path.write_text(NOTE + "\n", encoding="utf-8")
    print(NOTE)
    print(f"wrote {len(NOTE)} of {MAX_CHARACTERS} characters to {path}")


if __name__ == "__main__":
    main()
