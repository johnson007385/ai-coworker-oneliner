"""Write the AI coworker one-liner to /output/entry.txt.

Deterministic, stdlib only. Gate: UTF-8 text of 1 to 120 characters,
not only white space.
"""

import os

LINE = "Trained on my emails, my AI coworker now ignores me in my own tone."


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    print(len(LINE), "chars,", len(LINE.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main()
