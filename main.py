"""Sugar, Then Dinner: one funny sentence for when the Wi-Fi dies.

The backup plan is a neighbourly sugar errand that quietly becomes a
diagnosis and, if their connection survived, dinner. Deterministic, no
network, one sentence inside the 1-240 character gate.
"""

import os

# Two beats: the sugar-cup pretext, then the cold second punch at the end.
_PARTS = (
    "When the Wi-Fi dies, I knock next door with an empty cup for sugar, ",
    "ask if theirs died too, and stay for dinner if it didn't.",
)
ENTRY = "".join(_PARTS)


def _check(entry: str) -> str:
    assert 1 <= len(entry) <= 240, "entry must fit the 1-240 character gate"
    assert entry.count(".") == 1 and entry.endswith("."), "one sentence only"
    assert "  " not in entry, "no double spaces"
    assert "http" not in entry and "@" not in entry, "no links or account names"
    for part in _PARTS:
        assert part in entry, "every planned beat must survive into the entry"
    return entry


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(_check(ENTRY))


if __name__ == "__main__":
    main()
