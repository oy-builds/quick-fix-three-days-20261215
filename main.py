"""Write one status line about a quick fix that became a rewrite."""

from pathlib import Path

LINE = (
    "Quick-fix update, day 3: I came in to fix a typo, rewrote the "
    "backend twice, and the typo now has tenure — but wait until you "
    "see the new login page! \U0001f680"
)

assert 1 <= len(LINE) <= 280 and LINE.strip()


def main() -> None:
    out = Path("/output/entry.txt")
    if not out.parent.exists():
        out = Path("output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
