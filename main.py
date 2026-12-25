"""One-line review of my own life in 2026.

Writes the single entry sentence to entry.txt inside the output
directory the grader provides (MAKEFUN_OUTPUT_DIR), falling back to
/output/entry.txt as the competition rules name it.
"""

import os
from pathlib import Path

# The review: a year of ignoring a warning light, priced at the end.
# Setup first (the neglect), turn last (what the light actually wanted),
# with the two bills doing the arithmetic of the joke.
REVIEW = (
    "★★☆☆☆ — I ignored my car's check-engine light through 2026, "
    "then paid $480 to learn it had been begging for a $12 gas cap."
)

# Gate from the kit: UTF-8 text of 1 to 200 characters, not only
# whitespace, and the brief asks for one sentence in one breath.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> str:
    """Return the cleaned line, or raise if it would fail the gate."""
    line = text.strip()
    if not line:
        raise ValueError("entry is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-200")
    # One sentence: exactly one full stop, and it closes the line.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be one sentence ending in a full stop")
    # The joke needs both prices on stage for the turn to land.
    for price in ("$480", "$12"):
        if price not in line:
            raise ValueError(f"entry lost its {price} punchline detail")
    line.encode("utf-8")  # gate reads UTF-8; fail here, not there
    return line


def output_path() -> Path:
    """Resolve where entry.txt belongs without touching the repo."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    base = Path(configured) if configured else Path("/output")
    return base / "entry.txt"


def main() -> None:
    line = validate(REVIEW)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} chars to {target}")


if __name__ == "__main__":
    main()
