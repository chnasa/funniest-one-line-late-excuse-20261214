"""Write the one-line late excuse to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late \u2014 my left shoe squeaked in Morse code, and I "
    "stopped twice in case it was warning me about you."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
