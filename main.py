"""Bitcoin Next Friday: one number, one reason. Writes /output/entry.txt."""
from pathlib import Path

LINE = (
    "Bitcoin closes next Friday at $49,850 — not on fresh conviction, but "
    "because net-short futures positioning into a thin pre-Christmas book "
    "turns any break above $48,288 into forced covering."
)
MAX_CHARS = 240


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
