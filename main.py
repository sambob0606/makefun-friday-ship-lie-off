"""The Friday Ship Lie-Off entry.

Writes one line of at most 140 characters to /output/entry.txt:
the lie a tired developer tells right before pushing on a Friday.
"""

from pathlib import Path

LINE = (
    "Shipping Friday at 4:59 because Monday-me is a stranger "
    "with fresh eyes and a pager he hasn't met yet."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry must be 1..140 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
