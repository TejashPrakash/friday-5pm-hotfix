#!/usr/bin/env python3
"""Friday 5 PM hotfix: write the entry line to /output/entry.txt."""
import os
import pathlib
import sys

# The sharpest one-line git commit message for a Friday 5 PM production hotfix
# about a cache layer missing after a production deployment migration.
# Specific prod detail: stale cache entries from the v2.4 migration caused
# 502 errors across the service mesh; the on-call pager buzzed until the
# cache was flushed and the service resumed.
CALL = (
    "cache: flush stale entries from prod migration v2.4, 502s stopped, on-call stands down"
)


def _validate_call(call: str) -> str:
    """Self-check: enforce gate criteria and return a safe, trimmed call.

    Gates (from RULES.txt):
    - 1..100 chars UTF-8 text, not whitespace-only
    - Must be a single line (no embedded newlines)
    - Must not be empty/whitespace-only after strip
    Returns the call unchanged if valid; otherwise returns a minimal safe fallback.
    """
    # Strip and validate
    stripped = call.strip()
    if not stripped:
        # Fallback: cannot write empty entry; return a gate-valid minimal line
        return "cache: flushed"
    # Enforce single line (no embedded newlines)
    if "\n" in stripped:
        # Take only the first line
        stripped = stripped.split("\n")[0]
    # Enforce 1..100 character limit
    if len(stripped) > 100:
        stripped = stripped[:100]
    if len(stripped) < 1:
        return "cache: flushed"
    return stripped


def main() -> None:
    # --- Output directory resolution (hardened for all env cases) ---
    # Unset or empty MAKEFUN_OUTPUT_DIR → default /output
    # Custom (non-empty) → use as-is, but ensure it is an absolute path
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not raw_dir:
        out_dir = pathlib.Path("/output")
    else:
        # Resolve relative paths to absolute (safety gate)
        out_dir = pathlib.Path(raw_dir).resolve()

    # Ensure the directory exists
    out_dir.mkdir(parents=True, exist_ok=True)

    # --- Self-check: validate CALL against gate criteria ---
    validated = _validate_call(CALL)

    # Final gate: validated call must pass 1..100 chars, single line, not whitespace-only
    # (This is a defense-in-depth check; _validate_call already enforces it,
    #  but we assert here so a future edit cannot silently break the gate.)
    assert 1 <= len(validated) <= 100, f"validated call length {len(validated)} outside 1..100"
    assert validated.strip() and "\n" not in validated and validated == validated.strip()

    # --- Write output ---
    output_path = out_dir / "entry.txt"
    output_path.write_text(validated + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()