"""Your Dog's One-Line Yelp Review of Living With You."""
import os
from pathlib import Path

LINE = (
    "★★★★☆ Rent-free, meals on time, belly rubs unlimited — "
    "deducted one star for vacuuming during my nap "
    "and calling it 'cleaning.'"
)


def main() -> None:
    if not LINE.strip() or len(LINE) > 140 or "\n" in LINE or "  " in LINE:
        raise ValueError("line must be one clean line of 1-140 characters")
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
