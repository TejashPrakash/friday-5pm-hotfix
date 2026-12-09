#!/usr/bin/env python3
"""Friday 5 PM hotfix: write the entry line to /output/entry.txt."""
import os
import pathlib

# The sharpest one-line git commit message for a Friday 5 PM production hotfix
# about a cache layer missing after a production deployment migration.
# Specific prod detail: stale cache entries from the v2.4 migration caused
# 502 errors across the service mesh; the on-call pager buzzed until the
# cache was flushed and the service resumed.
CALL = (
    "cache: flush stale entries from prod migration v2.4, 502s stopped, on-call stands down"
)


def main() -> None:
    # Gate: 1..100 chars, one line, not whitespace-only (RULES.txt).
    assert 1 <= len(CALL) <= 100, f"call length {len(CALL)} outside 1..100"
    assert CALL.strip() and "\n" not in CALL and CALL == CALL.strip()
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()