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


def _validate(text: str) -> None:
    """Gate guards: 1-180 chars, exactly one line, exactly one sentence."""
    assert 1 <= len(text) <= 180, len(text)
    assert "\n" not in text and "\r" not in text
    assert text == text.strip(), "no leading/trailing whitespace"
    assert text.endswith("."), "one sentence, closed with a full stop"
    assert text.count(". ") == 0, "no second sentence"


def main() -> None:
    _validate(ROAST)
    os.makedirs("/output", exist_ok=True)
    # Write the bare line: no trailing newline, so the file holds
    # exactly the 154 judged characters and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ROAST)


if __name__ == "__main__":
    main()
