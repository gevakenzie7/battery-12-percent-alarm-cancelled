#!/usr/bin/env python3
"""Battery at 12 Percent: one-line excuse entry for make.fun.

The battery does not plead passively; it confesses to two finished acts
of sabotage (the cancelled 6:00 alarm, the hidden message from the ex)
and ends on the sting the owner will feel tomorrow morning.
"""

import os

ENTRY = (
    "At 12% I cancelled your 6:00 alarm, hid your ex's "
    "'we need to talk' under 40 photos, and chose this exact "
    "moment to die \u2014 good morning."
)

MAX_CHARS = 140


def validate(entry: str) -> None:
    """Hard gate: cap, causal numbers, active sabotage, sting last."""
    assert 1 <= len(entry) <= MAX_CHARS, f"{len(entry)} chars, cap {MAX_CHARS}"
    assert "\n" not in entry, "entry must be one line"
    for key in ("12%", "6:00", "40 photos"):
        assert key in entry, f"missing causal number: {key}"
    for act in ("cancelled your 6:00 alarm", "hid your ex's"):
        assert act in entry, f"missing active sabotage: {act}"
    assert entry.endswith("good morning."), "sting must be the last words"
    assert entry.index("12%") < entry.index("6:00"), "12% must trigger first"


def main() -> None:
    validate(ENTRY)
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"{len(ENTRY)}/{MAX_CHARS} characters -> {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
