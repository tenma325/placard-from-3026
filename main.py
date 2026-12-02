"""A museum label from 3026 for the most honest machine of the 2026 kitchen.

Re-authored after the competition opened for the make.fun bounty
'Placard from 3026: Explain a 2026 Household Object to Future
Archaeologists' (carbon-forge). The brief asks for one sentence of
wall-card copy, no more than 280 characters, explaining an ordinary
2026 household object to readers a thousand years from now who have
never seen one and cannot be assumed to miss it.

The air fryer is the right exhibit because its job was quietly
absurd: it existed to re-crisp food that had already been cooked
once and then ruined by the microwave. The label therefore keeps a
straight curatorial face. It states the object and its period, the
twelve minutes of hot air, and the one ritual nobody was ever
taught and everybody performed anyway: opening the drawer halfway
through and shaking it, as if the potatoes needed supervising.
The card never explains why crispness mattered. In 2026 it just did.
"""

from pathlib import Path

ENTRY = (
    "Air fryer, domestic, in use by 2026: a countertop oven that "
    "blew superheated air over frozen potatoes for twelve minutes, "
    "its drawer shaken once midway, to restore the crispness that "
    "the household microwave had removed the night before."
)


def label_register_holds(line: str) -> bool:
    """Check the line still reads as a museum label and not a joke.

    The register is the whole entry, so it is verified mechanically:
    exactly one sentence that ends in a full stop, no exclamation
    mark anywhere, the object named before anything is explained,
    and the midway drawer-shaking ritual on the record.
    """
    lowered = line.lower()
    return (
        line.count(".") == 1
        and line.endswith(".")
        and "!" not in line
        and lowered.startswith("air fryer")
        and "drawer shaken once midway" in lowered
        and "microwave" in lowered
    )


def character_headroom(line: str) -> int:
    """Characters left under the 280 cap, the placard's breathing room."""
    return 280 - len(line)


def main() -> None:
    assert label_register_holds(ENTRY), "the placard must stay a label"
    assert character_headroom(ENTRY) >= 0, "entry must fit the cap"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
