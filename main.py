"""Broccoli Says Sorry — a toddler's one-line negotiation."""

import os

LINE = "Okay, I eat ONE broccoli, but it gotta say sorry first for being a yucky little tree."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
