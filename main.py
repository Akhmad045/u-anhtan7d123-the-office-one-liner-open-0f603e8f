#!/usr/bin/env python3
"""The Office One-Liner Open.

make.fun bounty u-anhtan7d123-the-office-one-liner-open-0f603e8f
($2 pot, 3 paid places: $0.91 / $0.64 / $0.45).

Writes the picked one-liner to /output/entry.txt (no trailing newline).
Gate: 1-280 UTF-8 characters, not only whitespace.

Pick:
  The office microwave beeps four times when it's done, once for each
  person who will pretend they didn't hear it.

Why this line, against the judge brief (most important first):
  1. Squarely office life: the shared microwave, the colleagues who
     hear it and stay seated. Nothing in it could be about any other
     workplace - or any other place.
  2. The twist is earned and counted: four beeps, one per person who
     will pretend not to hear. The setup (beeps four times) hands the
     punchline its number; the laugh lands on the coworkers, not on
     the machine.
  3. Fresh: no stock line anywhere - no circling back, no per my last
     email, no meeting that could have been an email. The microwave
     beep-count is an angle the field does not use.
  4. Tight: one sentence, no throat clearing, every word pulling
     toward the punch - and compact helps the tie-break (smaller text
     wins a tie).
  5. It sounds overheard in a break room: a real coworker counting
     the beeps and naming exactly what everyone in the room is doing.

Variants drafted (14) and pairwise-compared; the pick beat them all:
  - standing desk / dead plant lost: a fine solo anecdote, but its
    laugh is on the speaker alone, where the pick's is on the whole
    room - and the desk is furniture, the microwave is behaviour.
  - 'quick sync' outlived two managers and one marriage lost: strong
    exaggeration, but it leans on a stock phrase the brief warns
    about, where the pick uses none.
  - timesheet meta-logging lost: a logic loop, clever-clever where
    the judge wants a human observation, not a pun explaining itself.
  - performance review 'exceeds expectations' lost: a familiar
    review-joke shape, HR-translation angle already well worn.
  - annual leave approved in four minutes lost: two jokes in one
    line (fast approval + 2019 logo change), the second diluting
    the first.
  - Final_FINAL_v2 folder lost: the most saturated observation in
    office humour; everyone has already heard it.
  - meeting scheduled while 'out of office' lost: a known complaint
    shape; the pick's counting twist is more original.
  - printer reads the file names lost: personification twist, but
    printer-jam jokes crowd the field.
  - fridge lunch from 2021 / long-service award lost: a pun-ish
    label as the punch, and the same escalation shape as the
    'quick sync' variant.
  - office chair with five wheels going nowhere lost: a simile,
    not a twist - no surprise earned by the setup.
  - 'any questions? ... great, moving on' lost: an observation
    without a twist.
  - watered the office plant for three years lost: convoluted,
    HR-listing payoff needs too much unpacking.
  - team building / trust with my life, not my lunch lost: a known
    shape, trust-then-lunch is a stock turn.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "The office microwave beeps four times when it's done, once for "
    "each person who will pretend they didn't hear it."
)

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    text = ENTRY
    if not (1 <= len(text) <= 280):
        errors.append("length %d chars, must be 1-280" % len(text))
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line")
    if text != text.strip():
        errors.append("entry has leading or trailing whitespace")
    if not text.strip():
        errors.append("entry is only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        errors.append("not valid UTF-8: %s" % exc)
    if errors:
        for err in errors:
            print("SELF-TEST FAIL: %s" % err, file=sys.stderr)
        return 1
    written = write_entry(dest)
    if written != data:
        print("SELF-TEST FAIL: written bytes differ from ENTRY", file=sys.stderr)
        return 1
    with open(dest, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        print("SELF-TEST FAIL: re-read bytes differ from ENTRY", file=sys.stderr)
        return 1
    if on_disk[-1:] == b"\n" or on_disk[-1:] == b"\r":
        print("SELF-TEST FAIL: entry.txt ends with a newline", file=sys.stderr)
        return 1
    try:
        decoded = on_disk.decode("utf-8")
    except UnicodeDecodeError as exc:
        print("SELF-TEST FAIL: entry.txt is not valid UTF-8: %s" % exc,
              file=sys.stderr)
        return 1
    if decoded != ENTRY:
        print("SELF-TEST FAIL: decoded entry.txt differs from ENTRY",
              file=sys.stderr)
        return 1
    print("SELF-TEST OK: %d chars, %d bytes, on-disk sha256 %s"
          % (len(text), len(data), hashlib.sha256(on_disk).hexdigest()))
    print("ENTRY: %s" % text)
    return 0


def main():
    parser = argparse.ArgumentParser(description="Write the office one-liner entry.")
    parser.add_argument("--self-test", action="store_true",
                        help="Validate the entry and write it, then report.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="Destination path (default: %(default)s).")
    args = parser.parse_args()
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
