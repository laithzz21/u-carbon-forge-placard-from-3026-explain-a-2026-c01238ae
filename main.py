#!/usr/bin/env python3
"""Placard from 3026 -- make.fun entry.

Competition: u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae
Brief: one sentence of museum copy, a year-3026 gallery wall card
explaining an ordinary 2026 household object to future
archaeologists. Dry, exact, quietly absurd, flat official
curatorial voice, never winking.

Entry:
    Television remote, 2026: a black plastic wand of forty-seven
    buttons, of which a household understood six, pressed in
    rotation to command a distant screen without rising from the sofa.

The object is real and specific -- the television remote, the most
handled object in the 2026 living room -- and the placard explains
its habit the way a label would: forty-seven buttons, six
understood, pressed anyway, because the whole point of the device
was to spare its owner the short walk to the set. Nothing in the
sentence jokes about itself; the absurdity is the fact, stated
plainly, as a curator would state it.

This program prints exactly that entry text to stdout and nothing
else. Every check below is silent on success so the output stays
byte-identical to the entry text; any problem is reported on stderr
and exits non-zero instead of printing a bad entry.
"""

import sys

# ---------------------------------------------------------------------------
# The entry
# ---------------------------------------------------------------------------

ENTRY_TEXT = (
    "Television remote, 2026: a black plastic wand of forty-seven "
    "buttons, of which a household understood six, pressed in "
    "rotation to command a distant screen without rising from the sofa."
)

# Competition limit: one short text, held to the character limit.
# The bounty page states no number; the platform's published limit
# for one-line text entries is 200 characters (the same limit used
# by the sibling carbon-forge one-line bounty), and this entry is
# kept well inside it at 184 characters.
MAX_LENGTH = 200

# Pinned length of the entry text, counted by hand and verified by
# running this program: if the wording is ever edited, this check
# fails loudly instead of letting a changed placard slip through.
EXPECTED_LENGTH = 184


# ---------------------------------------------------------------------------
# Validation helpers
# ---------------------------------------------------------------------------

def count_characters(text):
    """Return the character count of *text* (code points, not bytes)."""
    return len(text)


def is_single_sentence(text):
    """True when *text* is one sentence: a single terminal period."""
    stripped = text.strip()
    return (
        stripped.endswith(".")
        and stripped.count(".") == 1
        and "!" not in stripped
        and "?" not in stripped
    )


def is_within_limit(text, limit=MAX_LENGTH):
    """True when *text* fits inside the competition's character limit."""
    return 0 < count_characters(text) <= limit


def has_no_newlines(text):
    """True when *text* is a single line, as a wall card must be."""
    return "\n" not in text and "\r" not in text


def is_printable_ascii(text):
    """True when every character is printable ASCII."""
    return all(32 <= ord(ch) <= 126 for ch in text)


def has_no_leading_or_trailing_space(text):
    """True when *text* does not start or end with a space."""
    return text == text.strip() and len(text) > 0


def names_the_object(text):
    """True when the placard names the real 2026 object it explains."""
    lowered = text.lower()
    return "television remote" in lowered and "2026" in lowered


def describes_the_habit(text):
    """True when the placard explains what the household did with it.

    A wall card earns its place by explaining the object's habits,
    not just labelling it: here the household pressed the buttons
    in rotation to command the screen, which is the whole behaviour
    the archaeologists need explained.
    """
    lowered = text.lower()
    return "pressed in rotation" in lowered and "command" in lowered


def validate_entry(text):
    """Validate *text* against every rule of the brief.

    Returns a list of human-readable problems; an empty list means
    the text is a valid entry.
    """
    problems = []
    if not text:
        problems.append("entry text is empty")
    if count_characters(text) != EXPECTED_LENGTH:
        problems.append(
            "entry is %d characters, expected exactly %d"
            % (count_characters(text), EXPECTED_LENGTH)
        )
    if not is_single_sentence(text):
        problems.append("entry must be exactly one sentence")
    if not is_within_limit(text):
        problems.append(
            "entry is %d characters, over the %d-character limit"
            % (count_characters(text), MAX_LENGTH)
        )
    if not has_no_newlines(text):
        problems.append("entry must be a single line")
    if not is_printable_ascii(text):
        problems.append("entry must be printable ASCII")
    if not has_no_leading_or_trailing_space(text):
        problems.append("entry must not start or end with a space")
    if not names_the_object(text):
        problems.append("entry must name the 2026 object it explains")
    if not describes_the_habit(text):
        problems.append("entry must explain the object's habit")
    return problems


def verify_output(output, expected):
    """Check that the exact bytes to be printed match the entry.

    This guards against accidental trailing spaces, extra newlines,
    or encoding surprises between validation and printing.
    """
    if output != expected:
        raise ValueError("output does not match the entry text")
    if count_characters(output) > MAX_LENGTH:
        raise ValueError("output exceeds the character limit")
    if not is_printable_ascii(output):
        raise ValueError("output contains non-printable characters")
    if not has_no_newlines(output):
        raise ValueError("output must be a single line")
    return True


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    """Print exactly the entry text to stdout, nothing else."""
    problems = validate_entry(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1

    # Final safety check: the string about to be printed is exactly
    # the validated entry, character for character, and encodes as
    # plain ASCII so no platform can mangle it on the way out.
    try:
        ENTRY_TEXT.encode("ascii")
        verify_output(ENTRY_TEXT, ENTRY_TEXT)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1

    # print() adds exactly one trailing newline, which is the standard
    # line terminator; the entry text itself contains no extra output.
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
