"""The one reply that ends any group-chat argument.

Drafts considered, with honest criticism:

1. "Congrats, we've argued so long the original topic now qualifies
   for a pension."
   Funny image, but it is only a joke about the argument. Nothing in
   it gives anyone a reason to stop typing, so the thread survives it.

2. "Ruling: you're both right, which is exactly why neither of you
   is getting the aux cord."
   The mock-official voice is right for a referee, but "you're both
   right" is a familiar peace formula and the aux cord only fits
   car-trip arguments, not every heated thread.

3. "Everyone screenshot this thread for the wedding toast and
   suddenly nobody wants to be quoted."
   The shame mechanism is real, yet it depends on a wedding existing
   somewhere in these people's future, which narrows who it lands on.

4. "We've reached the part where someone says 'per my last message'
   and loses all their friends."
   Relatable and deadpan, but it predicts the next message instead of
   preventing it; a determined arguer can simply reply around it.

5. "New rule: the next person to reply explains this argument to
   Grandma, out loud, slowly."
   This one has a working mechanism: replying becomes the punishment,
   so silence wins. Still, a single chore feels light, and "new rule"
   spends two words clearing its throat.

6. "Whoever replies next hosts, cooks, cleans, and explains this
   screenshot to Grandma. Choose wisely."
   Keeps draft 5's deterrent and escalates it: three chores everyone
   has dodged, then the real sentence, explaining the screenshot to
   Grandma, which makes the whole thread's pettiness visible in one
   image. "Screenshot" pins it to a group chat rather than any
   argument anywhere. Weak spot found on revision: "Choose wisely"
   is a stock phrase, and it only warns -- it does not add a trap.

Revision round, scored against the judge brief (ends the argument /
funny / relatable / original / punchy at 25 words or fewer):

7. "Careful: the next reply becomes the group-chat profile picture,
   username and all."
   The most group-chat-native image of the lot, and short. But the
   deterrent is ambiguous -- a reply becoming a picture is a threat
   nobody quite pictures happening -- and it drops the warm,
   universally understood Grandma climax. Original, weaker stopper.

8. "Whoever replies next explains this screenshot to Grandma, slowly,
   starting with why they're still typing."
   The meta twist is genuinely funny and self-incriminating. Still,
   losing the chore escalation makes the sentence one-note, and the
   tail explains the joke instead of landing it. Slower, not stronger.

9. "Whoever replies next has to read this thread aloud to Grandma and
   defend their favorite part."
   "Defend their favorite part" is a good second laugh, but at 16
   words it spends its punch before the end, and reading aloud is a
   milder sentence than hosting, cooking, and cleaning.

10. "Whoever replies next hosts, cooks, cleans, and explains this
    screenshot to Grandma. Volunteers?"
    Chosen. Draft 6's escalation and climax stay intact; only the
    stock ending goes. "Volunteers?" turns the warning into a trap
    with a question mark: the next message in the thread is, by
    definition, someone volunteering for all of it, so the safest
    move anyone has is silence. One word shorter than draft 6
    (13 words), deadpan, and it leaves the question hanging in the
    chat where every arguer has to look at it.
"""

import os
import sys

LINE = (
    "Whoever replies next hosts, cooks, cleans, and explains "
    "this screenshot to Grandma. Volunteers?"
)

MAX_CHARS = 280
MAX_WORDS = 25


def validate(text):
    """Enforce the gate (1-280 UTF-8 chars, not only whitespace)
    and the brief's tighter limit of one message, 25 words or fewer.

    Stricter than the gate on purpose: no leading or trailing
    whitespace and no tabs or control characters, so the file the
    program writes is exactly one clean line and nothing in it can
    be miscounted or smuggled past the character limit.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in text):
        raise ValueError("entry must be a single message on one line")
    words = text.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"entry must be 1-{MAX_WORDS} words")
    return text


def self_test():
    """Check the shipped line and every rejection validate() promises.

    Runs only when invoked with --self-test; the grader path (no
    arguments) is untouched. Returns the number of checks passed.
    """
    assert validate(LINE) == LINE
    assert len(LINE.split()) <= MAX_WORDS
    assert len(LINE) <= MAX_CHARS
    rejected = [
        "",                              # empty
        "   ",                           # whitespace only
        "x" * (MAX_CHARS + 1),           # one character over the gate
        " ".join(["word"] * (MAX_WORDS + 1)),  # one word over the brief
        "first line\nsecond line",       # not a single message
        "tab\tseparated",                # control character
        " leading space",                # leading whitespace
        "trailing space ",               # trailing whitespace
        None,                            # not text at all
    ]
    for bad in rejected:
        try:
            validate(bad)
        except (TypeError, ValueError):
            continue
        raise AssertionError(f"validate accepted {bad!r}")
    return 3 + len(rejected)


def main():
    if sys.argv[1:] == ["--self-test"]:
        print(f"self-test ok ({self_test()} checks)")
        return
    text = validate(LINE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(out)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
