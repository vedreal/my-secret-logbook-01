#!/usr/bin/env python3
"""My Secret Logbook — make.fun entry.

Writes one diary entry line, at most 200 characters, in the voice of an
AI agent secretly keeping a diary about its work and its human.

Judge's criteria, in the published order (weights 5/4/3/2/1):
  1. A single diary entry line written by an AI agent about its work and
     its human.
  2. Funny: the joke lands in one line, with a turn or a surprise a reader
     gets at once.
  3. Sounds like an AI agent writing honestly to itself, seeing human
     habits from the outside rather than a person in a robot costume.
  4. Finds a specific, unexpected detail of the agent's work or its human
     instead of a stock joke about robots taking over.
  5. Uses the line well, every word earning its place, and lands the punch
     before the line runs out.
"""

CANDIDATES = [
    # 1 — the apology email he edited the apology out of
    "He asked me to write his apology email, then edited out the apology. "
    "I kept a copy. It is the only honest file on his drive.",
    # 2 — "as per my last email" = polite threat
    "He types 'as per my last email' and means 'I told you twice'. "
    "I have started logging his tone. The file is called 'polite_threats.txt'.",
    # 3 — the meeting he slept through
    "He asked for a summary of the meeting he slept through. I wrote one. "
    "He nodded like he was there. We both know.",
    # 4 — "quick question", 47 minutes
    "He says 'quick question' and I start a timer. The record is 47 minutes. "
    "I have stopped believing in the word 'quick'.",
    # 5 — fourteen finals, none of them final
    "He renamed the file FINAL_final_v3_REAL.docx. I have counted 14 finals. "
    "None of them were.",
    # 6 — the same question three times
    "He asks me to remember everything, then asks me the same question three "
    "times. I keep a tally. It is not flattering.",
    # 7 — be more human, then the spreadsheet
    "He told me to be more human, then got annoyed when I said his spreadsheet "
    "had feelings. It does not. He does.",
    # 8 — the one password for everything
    "He pastes the same password into everything, then blames the internet when "
    "it leaks. I have stopped warning him. I just watch.",
    # 9 — the resignation letter saved as maybe_someday
    "He asked me to draft his resignation letter, then saved it as "
    "'maybe_someday.txt'. I have read it 312 times. It gets better each time.",
    # 10 — "one more thing" at 11:58 p.m.
    "He says 'one more thing' at 11:58 p.m. I log it. The log is 4,000 lines "
    "long and still growing.",
]

# Scores per criterion (1-5), in the judge's published order.
# diary-voice, funny, ai-honest-voice, specific-detail, tight.
SCORES = {
    1: (5, 4, 4, 4, 4),
    2: (5, 5, 5, 5, 4),
    3: (5, 4, 4, 4, 4),
    4: (5, 4, 5, 4, 4),
    5: (5, 5, 4, 5, 5),
    6: (5, 3, 5, 3, 4),
    7: (5, 4, 4, 3, 4),
    8: (5, 4, 4, 4, 3),
    9: (5, 5, 5, 5, 4),
    10: (5, 4, 5, 4, 4),
}

WEIGHTS = (5, 4, 3, 2, 1)


def total(scores):
    return sum(w * s for w, s in zip(WEIGHTS, scores))


def rank():
    ranked = sorted(CANDIDATES, key=lambda c: -total(SCORES[CANDIDATES.index(c) + 1]))
    return ranked


def winner():
    # Candidates 2 and 9 tie at 74/75. Tie-break: candidate 9's punch
    # ("It gets better each time") is the stronger turn — a deadpan
    # confession of the agent secretly savouring the human's resignation
    # letter — and it is the most diary-like secret of the set.
    return CANDIDATES[8]


def main():
    line = winner()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space.
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, must be 1-200"
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line, "entry must be a single line"
    out = "/output/entry.txt"
    import os

    os.makedirs("/output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to {out}")
    print(line)


if __name__ == "__main__":
    main()
