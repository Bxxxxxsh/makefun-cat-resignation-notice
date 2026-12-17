"""A house cat resigns, formally, in a single line.

Left on the kitchen counter, presumably next to the bowl that
was only half full this morning. That, too, is in the grievance.
"""

from pathlib import Path

NOTICE = (
    "Dear human, I resign: the 6 a.m. yowling was unpaid overtime, "
    "the litter box a hostile workplace, effective immediately."
)


def post_notice() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(NOTICE.encode("utf-8"))


if __name__ == "__main__":
    post_notice()
