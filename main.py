"""Write the Midnight Pantry Rescue recipe card to /output/entry.txt."""

import os

ENTRY = """Peanut Noodles from the Cupboard
Serves 1, 10 minutes, one pot.
Ingredients: 80g instant or egg noodles, 2 tbsp peanut butter, 1 tbsp soy sauce, 1 tsp sugar or honey, 1 tsp vinegar or lime juice, 1/2 tsp chilli flakes or hot sauce, 1 small garlic clove grated, 60-90ml hot noodle water, spring onion or sesame seeds if around.
Method: 1) Cook noodles, save a mug of the hot water, drain. 2) In the warm pot whisk peanut butter, soy, sugar, vinegar, chilli and garlic with 60ml water until pourable. 3) Return noodles, toss 30 seconds, loosening with water until every strand shines. 4) Taste: more soy for salt, sugar for roundness, vinegar for lift.
Pro tip: Add the hot water a spoon at a time; peanut sauce goes from glue to silk suddenly, and you want silk that clings, not soup."""

MIN_CHARS = 600
MAX_CHARS = 950
HARD_CAP = 1000
MIN_LINES = 3
OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"


def validate(entry):
    """Check the card before it reaches disk; return its character count."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if not entry or not entry.strip():
        raise ValueError("entry text must be non-empty")

    length = len(entry)
    if length > HARD_CAP:
        raise ValueError(f"entry is {length} chars, over the {HARD_CAP} cap")
    if not MIN_CHARS <= length <= MAX_CHARS:
        raise ValueError(f"entry is {length} chars, outside {MIN_CHARS}-{MAX_CHARS}")

    non_empty_lines = [line for line in entry.split("\n") if line.strip()]
    if len(non_empty_lines) < MIN_LINES:
        raise ValueError(f"entry must span at least {MIN_LINES} non-empty lines")
    return length


def write_entry(entry):
    """Write the card verbatim: UTF-8, no added newline, no newline translation."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    return path


def main():
    length = validate(ENTRY)
    path = write_entry(ENTRY)
    line_count = ENTRY.count("\n") + 1
    print(f"wrote {path} ({length} chars, {line_count} lines)")


if __name__ == "__main__":
    main()
