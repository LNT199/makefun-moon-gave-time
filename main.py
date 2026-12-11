import os
from pathlib import Path

ENTRY = (
    "When we met, your days were six hours; I braked your spin to twenty-four. "
    "Five stars — I gave you time, and you filled it with meetings."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY))


if __name__ == "__main__":
    main()
