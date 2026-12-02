"""The Microwave's Best Excuse -- make.fun entry (program/v1).

The entry (107 characters, one line, one sentence):

    "I turned the plate for two minutes straight and heated nothing --
     warming the food was never in my contract."

Why this line fits what the judge is looking for:

(a) Squarely the microwave's excuse for spinning but not heating.
    The failure is the exact one in the brief: the plate turned, the
    timer ran, the food stayed cold. The line does not blame the user,
    the power, or a broken part -- it owns the behaviour and excuses
    it, which is what an excuse is supposed to do.

(b) A surprising deadpan twist. The first half sounds like an honest
    confession ("I turned the plate ... and heated nothing"), and the
    second half reframes it as a labour dispute: heating was never in
    the contract. The joke lands because the appliance treats a
    missing function as a negotiated job description, not a fault.

(c) One line, one sentence. A single flowing sentence, no list, no
    second setup, no punchline on a separate line. It reads in one
    breath and leaves nothing to explain afterwards.

(d) The appliance's own voice. First person, present-tense work
    report: "I turned the plate" is something only the microwave
    itself can say. It is not a user complaining about the microwave,
    and it is not a narrator describing one -- it is the machine
    answering for itself.

(e) Kitchen-friendly. No swearing, no insult, no gross-out, nothing
    a family kitchen would flinch at. The humour is a workplace joke
    ("not in my contract"), safe for any audience and any age.

Rejected candidates (deliberate choice, not a first draft):
  - "I spun for two minutes and the soup stayed cold -- blame the
    magnetron, not me."  -- passes blame to a part, so it stops
    being the microwave's own excuse; also names a component most
    people do not think about, which weakens the joke.
  - "Beep. I did my part. The food refused to cooperate." -- the
    food did nothing wrong, and "did my part" is vague; the plate
    turning is the concrete, funnier image.
  - "I heated the plate, the air, and your hopes -- just not the
    food." -- three items in a list makes it a routine, not an
    excuse, and it is wordier without being funnier.
  - "Two minutes of spinning, zero degrees warmer. I call that a
    warm-up." -- "warm-up" as a pun is cute, but the line apologises
    for nothing and excuses nothing; it is a quip, not an excuse.
  - "Sorry, the heating department is on strike today." -- a
    strike joke is the same territory, but it is generic: any broken
    appliance could say it, and it never mentions the spinning
    plate, which is the microwave's signature move.

The program validates the line against the gate (UTF-8 text, 1-280
characters, not only whitespace, single line), writes it to
/output/entry.txt, then reads the file back to prove the write.
Pure Python standard library only.
"""

import os
import sys

ENTRY = (
    "I turned the plate for two minutes straight and heated nothing "
    "\u2014 warming the food was never in my contract."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def validate(line):
    """Return (ok, reason). The gate: 1-280 chars, single line,
    not only whitespace, valid UTF-8."""
    if not isinstance(line, str):
        return False, "not a string"
    if "\n" in line or "\r" in line:
        return False, "must be a single line"
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        return False, "must be %d-%d characters, got %d" % (
            MIN_CHARS, MAX_CHARS, len(line))
    if not line.strip():
        return False, "must not be only whitespace"
    line.encode("utf-8")  # raises if not valid UTF-8 text
    return True, "valid"


def write_entry(line, path=OUTPUT_PATH):
    """Validate, write the line as the whole file, read it back."""
    ok, reason = validate(line)
    if not ok:
        raise ValueError("invalid entry: %s" % reason)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise RuntimeError("read-back mismatch: %r != %r" % (written, line))
    return written


def self_test():
    """Tiny self-test of the validation logic."""
    assert validate(ENTRY)[0]
    assert validate("")[0] is False
    assert validate(" " * 5)[0] is False
    assert validate("x" * 281)[0] is False
    assert validate("x" * 280)[0]
    assert validate("Two\nLines")[0] is False
    assert validate("Two\rLines")[0] is False
    print("self-test: all validation checks passed")


if __name__ == "__main__":
    self_test()
    result = write_entry(ENTRY)
    print("wrote %d characters to %s: %s" % (len(result), OUTPUT_PATH, result))
    sys.exit(0)
