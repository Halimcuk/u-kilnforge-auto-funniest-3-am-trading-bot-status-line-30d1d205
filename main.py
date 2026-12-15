"""Write the 3 AM trading bot status line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "03:22. ETH -2.1%, your $312 long is now $289. "
    "I set 14 alarms in case it moves, then snoozed all 14 like you do."
)


def output_dir() -> Path:
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    target_dir = output_dir()
    if target_dir != Path("/output"):
        target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
