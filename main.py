"""Grandpa's Funniest One-Liner -- make.fun entry generator.

The joke is built as a tiny domestic standoff told in Grandpa's own
voice:

1. Setup / conflict: Grandma hides the cookies "for my health" --
   care expressed as control, a dynamic anyone with grandparents
   recognises instantly.
2. Reversal: Grandpa finds them "for my happiness". The parallel
   phrasing (health vs. happiness) makes his snack raid sound just
   as principled as her hiding them, so neither side is the villain.
3. Truce: "We are both doing our part" reframes the whole cookie
   war as teamwork -- the marriage, not the cookie, is the point.
4. Sign-off: "Love, Grandpa" lands it as a note left on the counter
   (probably next to an empty cookie jar), which is warmer and
   funnier than a bare punchline.

Competition gate: the entry must be UTF-8 text of 1-200 characters.
This script validates the line against that gate before writing it
to /output/entry.txt (with a trailing newline) and printing it.
"""

from pathlib import Path

# Keep the entry on one logical line; string concatenation only
# wraps the source, it does not add characters to the entry.
LINE = (
    "Your grandma hid the cookies for my health, so I found them "
    "for my happiness. We are both doing our part. Love, Grandpa"
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the stripped line, or raise if it breaks the gate."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry line must not be blank")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(stripped)} chars, over the {MAX_CHARS}-char gate"
        )
    # Fail loudly here rather than at submission time if the text
    # ever picks up a character that is not valid UTF-8.
    stripped.encode("utf-8")
    return stripped


def main() -> None:
    line = validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
