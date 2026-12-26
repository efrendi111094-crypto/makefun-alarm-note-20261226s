"""The alarm clock writes the excuse note: one line, <=200 chars."""

import os

TEXT = (
    "Dear boss, I rang at 6:30, 6:40 and 6:50 like a professional, "
    "but he negotiated with me in his sleep and won all three rounds "
    "— blame the snooze button, not me."
)

OUT = "/output/entry.txt"


def main() -> None:
    # Gate guard: single line, at most 200 characters, clock's own voice.
    assert "\n" not in TEXT and 1 <= len(TEXT) <= 200, len(TEXT)
    assert TEXT.startswith("Dear boss, I rang")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
