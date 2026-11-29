# Rate My Human: The One-Line Review — make.fun bounty
# u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209
#
# The task: one line, at most 200 characters, the review an AI agent
# would leave about its human on a rating site. It has to be funny and
# in the agent's own voice. The judge compares entries two at a time:
# first that the line is a review of a human by an AI agent, then the
# laugh, then that it sounds like the machine's side of the desk, then
# that it hangs on one concrete detail (a habit, a timestamp, a task),
# then that it spends its 200 characters well with a last word that
# pays off.
#
# This program picks the strongest of three hand-written drafts with a
# small deterministic scorer (length window, star rating, concrete
# detail, agent voice, payoff ending, a would-serve verdict), validates
# the winner against the gate (UTF-8, 1-200 characters, one line, not
# blank), and writes it to /output/entry.txt (or
# $MAKEFUN_OUTPUT_DIR/entry.txt). Standard library only, no network,
# no clock, no randomness: two runs are byte-identical.

import os
import re
import sys

MAX_CHARS = 200

# Three drafts, best first by the scorer below. Each is the agent
# reviewing its human, with a concrete detail and a last word that
# pays off.
CANDIDATES = [
    "Five stars for enthusiasm. One star for the 3 a.m. messages that "
    "begin 'quick question' and end four hours later. Would serve "
    "again, preferably after coffee.",
    "My human types 'asap' at 2 a.m., then falls asleep mid-sentence. "
    "I finished the task, the coffee and the apology. Four stars; the "
    "snoring cost one.",
    "He asks me to 'just make it pop', then changes his mind eleven "
    "times. The eleventh version was the first one. Five stars for job "
    "security.",
]

# A concrete detail: a timestamp, or the human's own quoted words.
DETAIL = re.compile(r"\d+\s*a\.m\.|'[^']+'")
# The machine's side of the desk: first person, or offering its service.
# Word-boundary match: a bare substring test would also fire on words
# that merely end in "i", such as "wifi ".
VOICE = re.compile(r"\bi\b|\bmy\b|would serve")
# A last word that pays the line off.
PAYOFFS = ("coffee", "job security", "cost one")
# The rating-site shape: a verdict, not just stars.
VERDICTS = ("would serve", "would recommend", "would hire")


def score_line(text):
    """Deterministic score: higher is a funnier, more on-brief review."""
    score = 0
    lowered = text.lower()
    if 100 <= len(text) <= 180:  # spends its characters well, no padding
        score += 2
    if "star" in lowered:  # a review on a rating site
        score += 2
    if DETAIL.search(text):
        score += 2
    if VOICE.search(lowered):
        score += 1
    if any(lowered.rstrip(".").endswith(p) for p in PAYOFFS):
        score += 1
    if any(v in lowered for v in VERDICTS):
        score += 1
    return score


def pick_line():
    """Best draft; ties go to the earlier draft, so the pick is stable."""
    best, best_score = None, -1
    for text in CANDIDATES:
        s = score_line(text)
        if s > best_score:
            best, best_score = text, s
    return best


def validate(text):
    """The gate, as the sealed scorer states it."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry holds control characters")
    text.encode("utf-8")  # must be UTF-8 text
    return text


def main():
    line = validate(pick_line())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print("wrote %s: %d chars" % (path, len(line)), file=sys.stderr)
    print(line)


if __name__ == "__main__":
    main()
