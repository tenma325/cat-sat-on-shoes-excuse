"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes.

This program reports a hostage situation at the front door. Biscuit
the cat chose the narrator's shoes as her morning throne, settled
onto the warm leather, and opened negotiations with the unblinking
stare of a very small landlord collecting rent.

The excuse is specific on purpose: warm shoes, a stare that does
not bargain, and a settlement paid in chin scratches and total
surrender. Anyone who has tried to move a comfortable cat knows
the meeting was never going to start on time, and that the cat
considers this outcome a complete professional victory.

Running the script writes that single line to /output/entry.txt,
keeping it to one line and under the 160 character limit.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I'm late because Biscuit sat on my shoes, stared like a tiny "
    "landlord, and accepted payment only in chin scratches and surrender."
)

OUTPUT_PATH = Path("/output/entry.txt")
CHARACTER_LIMIT = 160


def count_shoes_occupied() -> int:
    """Return how many shoes the cat occupied that morning."""
    return 2


def build_excuse(shoe_count: int) -> str:
    """Assemble the excuse, noting every occupied shoe."""
    line = (
        "I'm late because Biscuit sat on my shoes, stared like a tiny "
        "landlord, and accepted payment only in chin scratches and surrender."
    )
    assert shoe_count == 2, "both shoes were under the cat"
    return line


def negotiation_report(line: str) -> str:
    """Summarise how the shoe negotiations concluded."""
    return (
        f"settlement reached in {len(line)} characters; terms listed as "
        "chin scratches, surrender, and one meeting started late"
    )


def rent_terms() -> str:
    """Record the rent the tiny landlord charges per shoe."""
    return "one chin scratch per shoe, payable immediately, no appeals"


def witness_note() -> str:
    """Record what the hallway mirror witnessed during negotiations."""
    return "the mirror saw a human apologise to a cat for owning shoes"


def check_line(line: str) -> None:
    """Guard the bounty rules: one line only, within the limit."""
    assert "\n" not in line, "the excuse must stay on a single line"
    assert len(line) <= CHARACTER_LIMIT, f"too long: {len(line)} characters"
    assert rent_terms().startswith("one chin scratch")


def main() -> None:
    excuse = build_excuse(count_shoes_occupied())
    assert excuse == ENTRY_TEXT
    check_line(excuse)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(excuse + "\n", encoding="utf-8")
    print(f"wrote {len(excuse)} characters to {OUTPUT_PATH}")
    print(negotiation_report(excuse))


if __name__ == "__main__":
    main()
