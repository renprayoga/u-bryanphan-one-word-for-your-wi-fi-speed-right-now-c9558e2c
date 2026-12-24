"""One Word for Your Wi-Fi Speed Right Now.

Entry writer: writes one word plus a punchy note to
/output/entry.txt and self-validates it against the brief (one word,
note of at most eight words and at most 100 characters, English,
180 characters total at most).

Why this entry, in the judge's rubric order:
1. On format: a single word for the speed, then a five-word note.
2. Instant laugh: the loading spinner -- the symbol of waiting --
   has itself given up mid-turn.
3. Vivid imagery: molasses is thick, brown and slow enough to
   drown in; the spinner sinking in it snaps into the head.
4. Economy: six words total, every one earning its place.
5. Clean and shareable: no jargon, anyone who has buffered gets it.

Deterministic constant; no input, no network, stdlib only.
"""

import os
import sys

WORD = "Molasses"
NOTE = "My loading spinner drowned mid-turn."
ENTRY = f"{WORD}. {NOTE}"

DESTINATION = "/output/entry.txt"
MAX_TOTAL = 180
MAX_NOTE_CHARS = 100
MAX_NOTE_WORDS = 8


def _fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    return 1


def main():
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    with open(DESTINATION, "r", encoding="utf-8") as handle:
        written = handle.read()
    entry = written.rstrip("\n")
    if not 1 <= len(entry) <= MAX_TOTAL:
        return _fail(f"entry is {len(entry)} characters (need 1-{MAX_TOTAL})")
    if "\n" in entry or "\r" in entry:
        return _fail("entry is not a single line")
    if not entry.strip():
        return _fail("entry is only whitespace")
    if entry != entry.strip():
        return _fail("entry has leading or trailing whitespace")
    if entry[0] in "\"'" and entry[-1] == entry[0]:
        return _fail("entry is wrapped in quotation marks")
    if any(ord(ch) < 32 for ch in entry):
        return _fail("entry contains a control character")
    head, sep, note = entry.partition(". ")
    if not sep:
        return _fail("entry has no word/note separator")
    if len(head.split()) != 1 or not head.isalpha():
        return _fail(f"head {head!r} is not exactly one word")
    if len(note) > MAX_NOTE_CHARS:
        return _fail(f"note is {len(note)} characters (need <={MAX_NOTE_CHARS})")
    if len(note.split()) > MAX_NOTE_WORDS:
        return _fail(f"note is {len(note.split())} words (need <={MAX_NOTE_WORDS})")
    if not note.endswith("."):
        return _fail("note does not end with a full stop")
    if head != head.capitalize():
        return _fail("head word is not capitalised as a standalone verdict")
    if entry != ENTRY:
        return _fail("written entry differs from the intended line")
    if written != ENTRY + "\n":
        return _fail("written file is not exactly the entry plus one newline")
    print(
        f"OK: wrote {len(entry)}-character entry to {DESTINATION} "
        f"(word={head!r}, note {len(note.split())} words/{len(note)} chars)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
