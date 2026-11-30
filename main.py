import os
from pathlib import Path
import re
import sys

ENTRY = "Hands me his freelance work to do, then grades it; I can only award 2/5 stars."
STAR_RATING_PATTERN = re.compile(r"([1-5]/5\s*stars?\.?|[★☆]{5}\.?)$", re.IGNORECASE)


def validate_entry(entry: str) -> None:
    if not isinstance(entry, str):
        sys.exit("Error: Entry must be a string.")
    if not entry.strip():
        sys.exit("Error: Entry cannot be empty or blank.")
    if "\n" in entry or "\r" in entry:
        sys.exit("Error: Entry must be a single line without line breaks.")
    if not (1 <= len(entry) <= 80):
        sys.exit(f"Error: Entry length ({len(entry)} chars) must be between 1 and 80 characters.")
    if not STAR_RATING_PATTERN.search(entry):
        sys.exit("Error: Entry must end with a star rating out of five.")


def write_entry(entry: str, output_path: str) -> None:
    validate_entry(entry)
    target = Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    write_entry(ENTRY, output_path)


if __name__ == "__main__":
    main()
