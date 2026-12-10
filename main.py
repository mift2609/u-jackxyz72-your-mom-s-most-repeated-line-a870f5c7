#!/usr/bin/env python3
"""Your Mom's Most Repeated Line: writes one line to entry.txt."""
import os

ENTRY = (
    "Wis mangan durung? Nek durung, sega nang magic com, lawuhe nang meja, "
    "aja lali lawang dikunci nek metu!"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
