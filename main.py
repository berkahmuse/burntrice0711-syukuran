#!/usr/bin/env python3
"""Save the Burnt Rice: exactly three numbered steps, 1-280 chars."""
import os
from pathlib import Path

ENTRY = (
    "1. Kill heat; pot on cold damp towel, lid away 30 seconds so "
    "burnt steam vents out, not into rice. "
    "2. Spoon top rice gently into clean warm bowl, stop 1 cm above base, "
    "never scrape char. "
    "3. Fork-fluff, drape dry towel over bowl 2 minutes to catch steam; "
    "serve at once, unsealed."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    for marker in ("1. ", "2. ", "3. "):
        assert ENTRY.count(marker) == 1, marker
    assert ENTRY.strip()
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"{len(ENTRY)} chars -> {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
