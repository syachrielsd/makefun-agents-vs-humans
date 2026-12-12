"""Agents vs Humans: one sentence on who ships better everyday apps.

The entry takes the agents side. Its thesis is that agents win not by
building bigger platforms, but by making tiny, personal apps viable:
software for a single user with a specific need no longer has to clear
a mass-market bar before someone will build and maintain it.

The sentence is assembled from three clauses so each beat is explicit:
the thesis (who wins, by when), the concrete reason (one grandmother,
shaky hands, a pill reminder), and the punch in the final clause
(the old audience threshold no longer decides what may exist).
"""

import os
import sys

# Beat 1 -- the thesis: a side, a domain, and a deadline year.
CLAUSE_THESIS = "Agents will ship better everyday apps by the end of 2027 "

# Beat 2 -- the concrete reason: one named user with a real constraint.
CLAUSE_REASON = "because a pill reminder for exactly 1 grandmother with shaky hands "

# Beat 3 -- the punch: the mass-market threshold stops being the gate.
CLAUSE_PUNCH = "no longer needs 100,000 users to justify existing."

ENTRY = CLAUSE_THESIS + CLAUSE_REASON + CLAUSE_PUNCH

MAX_CHARS = 180
TERMINAL_MARKS = (".", "!", "?")


def validate(text):
    """Check the entry against the gate before anything is written.

    The sealed gate wants UTF-8 text of 1 to 180 characters that is
    not only whitespace; the brief additionally wants exactly one
    sentence. Failing loudly here beats shipping an invalid entry.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # UTF-8 round-trip: the bytes the grader reads must decode cleanly.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip as UTF-8")
    # One sentence: exactly one terminal mark, and it ends the text.
    marks = [ch for ch in text if ch in TERMINAL_MARKS]
    if len(marks) != 1 or not text.endswith(TERMINAL_MARKS):
        raise ValueError("entry must be exactly one sentence")
    # Specifics: the concrete user and stakes must survive any edit.
    for token in ("grandmother", "pill reminder", "shaky hands"):
        if token not in text:
            raise ValueError(f"entry lost its concrete specific: {token!r}")
    # Digit specifics: deadline year, the single user, and the old
    # audience threshold are the numbers that make the thesis sharp;
    # require at least three digit groups so none can silently erode.
    digit_groups = []
    current = ""
    for ch in text:
        if ch.isdigit() or (ch == "," and current):
            current += ch
        elif current:
            digit_groups.append(current)
            current = ""
    if current:
        digit_groups.append(current)
    if len(digit_groups) < 3:
        raise ValueError(f"entry needs >=3 digit specifics, got {digit_groups}")
    # Thesis guard: the sentence must name its side and its deadline.
    if not text.startswith("Agents ") or "2027" not in text:
        raise ValueError("entry must take the Agents side by end of 2027")
    return text


def resolve_output_dir():
    """Return where entry.txt belongs.

    The grader sets MAKEFUN_OUTPUT_DIR; a bare local run falls back
    to /output, matching the path named in the competition rules.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output"


def main():
    """Validate the sentence and write it as entry.txt with a newline."""
    text = validate(ENTRY)
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)} chars to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
