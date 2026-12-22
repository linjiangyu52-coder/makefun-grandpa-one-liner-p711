"""Grandpa's Funniest One-Liner entry.

Writes one short line of comedy -- the funniest text a grandpa would
send to the family group chat -- to /output/entry.txt, where the
competition's gate checks it (UTF-8, 1 to 200 characters) and the
judge compares it against the other entries.
"""

from pathlib import Path

# The line itself: a tiny scene (grandma, a hidden cookie jar), a
# small act of grandpa defiance, and a warm sign-off. Every word
# earns its place; nothing is padded out to fill the 200 characters.
LINE = (
    "Your grandma hid the cookies for my health, so I found them "
    "for my happiness. We are both doing our part. Love, Grandpa"
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def check_line(line: str) -> str:
    """Hold the line to the gate's rules before writing it out."""
    text = line.strip()
    if not text:
        raise ValueError("the line must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"the line is {len(text)} characters, over {MAX_CHARS}")
    text.encode("utf-8")  # must be valid UTF-8 for the gate
    return text


def main() -> None:
    text = check_line(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}:")
    print(text)


if __name__ == "__main__":
    main()
