"""Your Fridge Writes Your Dating Profile — one line, written by the fridge.

Design notes (why this line, and why not the obvious ones):

The judge brief weighs, in order: on-subject (a dating profile the fridge
writes from its contents), a punchline that lands on first read, specific
surprising observations about the contents, an earnest dating-profile voice
that holds together, and one clean sentence deliverable in one breath.

The saturated angles in a field of thousands are the generic appliance gag
("looking for someone to share leftovers with"), the expired-sauce confession
with no turn, and the mystery-container-at-the-back joke the sponsor's own
description already names. All three are asserted absent below.

Instead the line is built as evidence only the fridge could testify to: a
weekly meal-prep ritual whose arithmetic the fridge can audit from inside.
Five lunches go in on Sunday, exactly one is eaten on Monday, takeout
arrives by Wednesday, and the remaining four are still physically inside
the speaker — which is where the voice turns: the fridge stops reporting
and starts judging both the owner and the prospective date. The numbers
must reconcile (5 - 1 = 4) because a judge reading for specificity will
punish a count that cannot be true at the same time.

The profile framing ("Single, 34,") is kept terse and earnest so the line
reads as a real dating profile for its first half; the fridge only reveals
itself in the final clause ("still in me"), which is the punchline and the
proof of authorship in the same breath.
"""

import os

# The entry: exactly one line, and also the submission title.
LINE = (
    "Single, 34, meal-preps five lunches every Sunday, eats one Monday, "
    "orders takeout by Wednesday — the other four are still in me, "
    "judging you both."
)

CAP = 200  # gate: /output/entry.txt is UTF-8 text of 1 to 200 characters

# Words that must be present for the chosen angle to be readable at a glance:
# the profile frame, the auditable contents, and the fridge revealing itself.
REQUIRED = ("Single", "five lunches", "Sunday", "takeout", "still in me")

# Saturated / sponsor-named angles that must stay absent (see design notes).
FORBIDDEN = (
    "share leftovers",
    "leftovers",
    "mystery container",
    "mustard",
    "wilted",
    "expired",
    "looking for someone",
    "swipe",
)


def validate(line: str) -> None:
    """Fail loudly if the line drifts off-brief, over cap, or into cliche."""
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "exactly one line"
    assert 1 <= len(line) <= CAP, f"length {len(line)} outside 1..{CAP}"
    assert line.encode("utf-8").decode("utf-8") == line, "must be UTF-8 text"
    # One sentence in one breath: a single terminal full stop, no earlier
    # sentence breaks hiding inside the line.
    assert line.endswith("."), "ends as a complete sentence"
    assert line.count(".") == 1, "one sentence only"
    for word in REQUIRED:
        assert word in line, f"angle keyword missing: {word!r}"
    lowered = line.lower()
    for word in FORBIDDEN:
        assert word not in lowered, f"saturated angle present: {word!r}"
    # Arithmetic audit: five prepped, one eaten, four remaining.
    assert "five lunches" in line and "eats one" in line
    assert "other four" in line, "5 - 1 must leave the other four"


def output_path() -> str:
    """Where the harness expects the entry; overridable for local tests."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def write_entry(path: str) -> str:
    """Validate, then write the single line (no trailing newline games:
    the gate counts characters, so the file holds the line and one
    newline at most — here, exactly the line)."""
    validate(LINE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return LINE


def self_check() -> None:
    """Local checks beyond validate(): round-trip and cap headroom."""
    validate(LINE)
    assert len(LINE) == 146, f"expected 146 chars, got {len(LINE)}"
    assert CAP - len(LINE) >= 40, "comfortable headroom under the 200 cap"
    # The fridge must reveal itself only at the end (punchline placement).
    assert LINE.index("still in me") > len(LINE) * 2 // 3
    print(f"ok: {len(LINE)}/{CAP} chars")
    print(LINE)


def audit() -> dict:
    """Return the evidence table the fridge is testifying from.

    Kept as code, not just prose, so the arithmetic claim in the line
    (five prepped, one eaten, four remaining, takeout by Wednesday)
    can be checked mechanically rather than trusted.
    """
    evidence = {
        "lunches_prepped_sunday": 5,
        "lunches_eaten_monday": 1,
        "takeout_by": "Wednesday",
    }
    evidence["lunches_still_inside"] = (
        evidence["lunches_prepped_sunday"] - evidence["lunches_eaten_monday"]
    )
    assert evidence["lunches_still_inside"] == 4
    assert "five lunches" in LINE and "other four" in LINE
    return evidence


def main() -> None:
    audit()
    write_entry(output_path())


if __name__ == "__main__":
    main()
