import os

REVIEW = "Day 47 without water. I have dropped three leaves in protest and kept one, purely so he has something to apologise to."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(REVIEW)
