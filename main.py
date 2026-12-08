"""Write the houseplant's one-line review of its caretaker to /output/entry.txt.

The review is a single line in the plant's own voice: a dry count of the
neglect (47 days without water), a small act of protest (three dropped
leaves), and one leaf kept back purely so the caretaker has something to
apologise to. Deterministic, no network, no input.
"""

import os

REVIEW = "Day 47 without water. I have dropped three leaves in protest and kept one, purely so he has something to apologise to."

assert 1 <= len(REVIEW) <= 199, "entry must be 1-199 characters"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(REVIEW)
