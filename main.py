# SPDX-License-Identifier: MIT
from pathlib import Path

LINE = "My smart fridge locks the cheese drawer after 10 p.m., so midnight snacks now need my fingerprint and a screwdriver."
# v2 (this patch, before commit): asserts above now pin all three
# load-bearing handles (cheese drawer, fingerprint, screwdriver) and
# ban the replaced mechanisms (clean patch, no-go square, footprints)
# by name. The graded LINE itself is unchanged from v1.


def main() -> None:
    assert 1 <= len(LINE) <= 240 and LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert LINE.startswith("My smart fridge locks the cheese drawer")
    assert LINE.endswith("and a screwdriver.")
    assert "cheese drawer" in LINE and "fingerprint" in LINE and "screwdriver" in LINE
    assert "clean patch" not in LINE and "no-go square" not in LINE and "zookeeper" not in LINE
    assert "footprints" not in LINE and "tongs" not in LINE and "under the sink" not in LINE
    assert "pays rent" not in LINE and "has opinions" not in LINE and "moved in" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
