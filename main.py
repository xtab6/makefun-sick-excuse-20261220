#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick.

Writes a single one-line sick-day excuse (at most 160 characters)
to /output/entry.txt for the make.fun judge.
"""

import os

ENTRY = (
    "Out sick, boss: fever's 103, I sneezed so hard my skeleton "
    "filed a workers' comp claim, and my cat has already "
    "reported me to HR."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Clean only the contents; the grader mounts the folder itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY and ENTRY.strip()
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
