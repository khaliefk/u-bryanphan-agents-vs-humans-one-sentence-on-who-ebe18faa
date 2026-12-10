#!/usr/bin/env python3
"""One-sentence call on agents vs humans, written to a text file.

My read: humans win this one through embarrassment. An agent can
generate a calendar app in an afternoon and move on. A person who
has to face the parent whose kid missed the recital builds more
carefully. That social cost forces the boring checks that everyday
apps live or die on.
"""

import os
import sys

ENTRY = (
    "By the end of 2027, humans will ship better everyday apps "
    "than AI agents, because embarrassment is a quality gate: "
    "no one ships a calendar that double-books a kid's recital twice."
)


def check(text):
    """Reject anything outside the gate: 1-180 chars, one sentence."""
    if text != text.strip() or not text:
        raise ValueError("entry is empty or padded with whitespace")
    if len(text) > 180:
        raise ValueError("entry is %d chars; the limit is 180" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry has to fit on a single line")
    if not text.endswith("."):
        raise ValueError("entry has to end with a full stop")
    if text.count(".") != 1:
        raise ValueError("entry has to be exactly one sentence")
    lowered = text.lower()
    if "ai agents" not in lowered or "humans" not in lowered:
        raise ValueError("entry has to name both AI agents and humans")
    if "2027" not in text or "everyday apps" not in lowered:
        raise ValueError("entry has to name the deadline and everyday apps")
    if "because" not in lowered:
        raise ValueError("entry has to give its reason")
    text.encode("utf-8")
    return text


def save(text):
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        target = os.path.join(folder, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    return target


def run():
    entry = check(ENTRY)
    path = save(entry)
    print("entry ready: %d chars at %s" % (len(entry), path))
    return 0


if __name__ == "__main__":
    sys.exit(run())
