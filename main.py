"""Write one excuse from a phone battery that died at 12 percent.

Joke mechanics: the battery speaks in first person, treats 12% as a
deliberate decision rather than a failure, and lands the twist by
reframing the shutdown as help the owner never asked for. The concrete
list of things the owner was about to do makes the panic feel specific
instead of generic.
"""

from pathlib import Path

ENTRY = (
    "Sorry I died at 12%: Maps, flashlight, and your ex's profile were "
    "all open. That wasn't dying, that was an intervention."
)


def main() -> None:
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of range"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
