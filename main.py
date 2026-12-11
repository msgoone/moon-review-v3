"""Write the Moon's one-line review of Earth to /output/entry.txt."""

import os

LINE = (
    "Twelve of you walked on me, left 96 bags of waste, and stayed away "
    "for 54 years. Lovely planet. Terrible guests."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
