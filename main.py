"""One Line, No Mercy: Roast Your Codebase — entry program.

Writes a single one-line roast (154 characters, one sentence) to
/output/entry.txt. The line targets a specific, recognizable mess:
a git history of desperate fix commits ending in a 3am commit that
deletes the failing tests instead of fixing the bug they caught.
"""

import os

ROAST = (
    "Your git history reads like a hostage note \u2014 fix, fix2, please work, "
    "FINAL \u2014 ending in a 3am commit that deletes the tests instead of the "
    "bug they caught."
)


def main() -> None:
    assert 1 <= len(ROAST) <= 180, len(ROAST)
    assert "\n" not in ROAST
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ROAST)


if __name__ == "__main__":
    main()
