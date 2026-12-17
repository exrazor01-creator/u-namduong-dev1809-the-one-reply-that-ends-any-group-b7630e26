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
   Chosen. It keeps draft 5's deterrent and escalates it: three
   holiday chores everyone has dodged, then the real sentence,
   explaining the screenshot to Grandma, which makes the whole
   thread's pettiness visible in one image. "Screenshot" pins it to
   a group chat rather than any argument anywhere, and the flat
   "Choose wisely" is the referee leaving the room. Anyone who
   replies after it has volunteered, so the argument ends itself.
"""

import os

LINE = (
    "Whoever replies next hosts, cooks, cleans, and explains "
    "this screenshot to Grandma. Choose wisely."
)

MAX_CHARS = 280
MAX_WORDS = 25


def validate(text):
    """Enforce the gate (1-280 UTF-8 chars, not only whitespace)
    and the brief's tighter limit of one message, 25 words or fewer."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.strip():
        raise ValueError("entry must be a single message on one line")
    words = text.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"entry must be 1-{MAX_WORDS} words")
    return text


def main():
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
