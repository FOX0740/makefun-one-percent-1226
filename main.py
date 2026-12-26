"""One Percent, One Last Line entry.

Writes one dramatic final line from a phone at 1% battery (under 160
characters, so at most 159) to /output/entry.txt, with a fallback
beside this script. Last words, with the punch saved for the end.
"""

import os

ENTRY = (
    "Tell my charger I loved her, delete my search history, and if I "
    "don't make it, that 6 a.m. alarm dies with me — you're welcome."
)
LIMIT = 159


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    assert ENTRY.strip(), "entry must not be only white space"
    here = os.path.dirname(os.path.abspath(__file__))
    for target in ("/output/entry.txt", os.path.join(here, "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            print(f"wrote {len(ENTRY)} chars to {target}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
