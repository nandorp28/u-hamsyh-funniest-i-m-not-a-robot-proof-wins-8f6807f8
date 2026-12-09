import os
from pathlib import Path

LINE = (
    "I texted 'outside' from my shower at 7:42, arrived at 8:05 blaming "
    "traffic, and my friend silently handed me a melted iced coffee."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    words = LINE.split()
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert len(words) <= 25, len(words)
    assert 1 <= len(LINE) <= 250, len(LINE)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
