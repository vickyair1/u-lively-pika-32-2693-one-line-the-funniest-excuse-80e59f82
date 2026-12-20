"""Write the one-line excuse entry to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENTRY = (
    "Calling in sick: the pharmacy cashier took one look at me, "
    "slid the tissues over like a bartender, and whispered, "
    "'Tell work I said no.'"
)


def write_entry(destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    write_entry(OUTPUT_PATH)
