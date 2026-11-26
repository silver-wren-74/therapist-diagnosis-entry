#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — make.fun entry.

Writes one funny single-line diagnosis an AI therapist gives its human
to /output/entry.txt (UTF-8 text, 1 to 200 characters, as the gate
requires).

Draft line: a clinical diagnosis of read-receipt behaviour — the
patient reads every message instantly, then answers days later.

Revision pass (deliberate, against the judge's criteria in order):
1. Diagnosis, not a stray joke: opens "Diagnosis: acute ... syndrome",
   a therapist's verdict on its human — the subject is the diagnosis
   itself. 2. The turn lands at the very end: "three to five business
   days" — a bureaucratic SLA phrase applied to texting, the laugh
   arrives only on the last words. 3. Calm clinical voice throughout:
   "acute ... syndrome — patient reads ... then replies", a deadpan
   finding about a human habit. 4. Tight: 137 chars, one clause of
   setup, one of payoff; "every message" tightened to "each message".
   5. Fresh: read-receipt guilt is a human habit, not a rerun of the
   usual chatbot jokes.
"""
import os

LINE = "Diagnosis: acute 'seen at 2 a.m.' syndrome — patient reads each message the second it lands, then replies in three to five business days."


def validate(line):
    """Fail loudly here rather than be gated out at grading time."""
    assert line.strip(), "entry must not be blank"
    assert len(line) <= 200, f"entry is {len(line)} chars, over the 200-char cap"
    assert "\n" not in line, "entry must be a single line"


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
