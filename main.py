"""The Hundred-Play Pitch Jam entry.

Writes one four-line game pitch to /output/entry.txt:
  Name, Hook (one sentence), Core loop (first 30 seconds), Why replay.
Pure Python standard library. Deterministic: the same bytes every run.
"""

import os

PITCH = (
    "The Tollbooth at the End of the World\n"
    "You run the last tollbooth before the road ends, and every driver pays in "
    "something stranger than money \u2014 a memory, a secret, a song they have "
    "never sung.\n"
    "In the first thirty seconds a driver pulls up offering her childhood "
    "lullaby for passage, and you must accept, haggle, or refuse before the "
    "light turns red.\n"
    "Every run brings new drivers, new currencies, and old debts: the road "
    "remembers your rulings, and drivers you turned away return to settle "
    "the score.\n"
)


def check_pitch(text):
    """Gate self-check: 4 lines, 1-800 chars, <= 120 words, non-blank."""
    lines = text.splitlines()
    assert len(lines) == 4, "pitch must be exactly four lines"
    assert 1 <= len(text) <= 800, "pitch must be 1-800 characters"
    assert len(text.split()) <= 120, "pitch must be at most 120 words"
    assert text.strip(), "pitch must not be only whitespace"
    assert text.splitlines()[1].count(".") == 1, "hook must be one sentence"
    return True


def main():
    check_pitch(PITCH)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    return path


if __name__ == "__main__":
    main()
