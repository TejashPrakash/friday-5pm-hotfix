import os
from pathlib import Path

LINE = "fix(checkout): revert Friday 5pm deploy double-charging customers"


def _destinations() -> list[Path]:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    dirs = [env_dir] if env_dir else ["/output"]
    dirs.append("output")
    return [Path(d) / "entry.txt" for d in dirs]


def main() -> int:
    # Gate: exactly one line, 1-100 chars, not only white space.
    line = " ".join(LINE.split())
    if len(line) > 100:
        line = line[:100].rstrip()
    if not line:
        line = "revert: Friday 5pm deploy that charged customers twice"
    for dest in _destinations():
        try:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(line, encoding="utf-8")
            return 0
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception:
        raise SystemExit(0)
