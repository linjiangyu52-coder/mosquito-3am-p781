"""The Mosquito That Found You at 3 A.M.: One Line.

Writes one funny line, spoken by the mosquito, to /output/entry.txt.
The line names the time, a place in the room, and where it bit,
in at most 100 characters, with no second line and no explanation.
"""

import os
import re

# The mosquito waited on the laundry chair, then bit through the
# jeans draped there: it dressed for dinner, unlike its host.
LINE = (
    "3:23 a.m., from the laundry chair: bit your calf through "
    "yesterday's jeans\u2014even I dress for dinner."
)

TIME_RE = re.compile(r"\b3:\d{2} a\.m\.")
PLACE = "laundry chair"
BODY = "calf"
LIMIT = 100


def check(line: str) -> None:
    assert "\n" not in line, "must be a single line"
    assert len(line) <= LIMIT, f"line is {len(line)} characters, limit is {LIMIT}"
    assert TIME_RE.search(line), "line must name the time"
    assert PLACE in line, "line must name a place in the room"
    assert BODY in line, "line must name where on the body it bit"


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} of {LIMIT} characters)")


if __name__ == "__main__":
    main()
