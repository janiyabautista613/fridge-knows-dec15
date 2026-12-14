# SPDX-License-Identifier: MIT
import os
from pathlib import Path

ENTRY = (
    "For the record: the kale bought March 3 for 'the new you' is now "
    "green soup on the top shelf. Below it, five meal-prep boxes became "
    "four on Tuesday; by Thursday, takeout dumplings were wearing their "
    "lids. The two protein yogurts expired Sunday, unopened, still facing "
    "front like alibis. Door, second row: the oat milk 'for guests,' "
    "finished by you, alone, in three coffees. Behind the salad drawer, "
    "the cheesecake marked MUM \u2014 DO NOT TOUCH has lost exactly one "
    "spoonful a night since Friday, eaten standing in my light. You "
    "didn't abandon the diet. You put the cake in witness protection "
    "and left the kale to testify."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
