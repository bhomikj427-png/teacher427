"""Leak check: every frozen answer must appear verbatim (whitespace-normalised) in the day file,
and every question id must appear. usage: python leak_check.py DAY.md FROZEN1.md [...]"""
import sys
from frozen_lib import questions, norm, present
OPEN = sys.argv[1] == "--openers"
args = sys.argv[2:] if OPEN else sys.argv[1:]
day = norm(open(args[0], encoding="utf-8").read())
bad = 0; n = 0
for f in args[1:]:
    for q in questions(f):
        if ("role: opener" in q["head"]) != OPEN: continue
        n += 1
        if norm(present(q["a"])) not in day:
            bad += 1; print("ANSWER ALTERED/MISSING:", q["id"])
        if norm(present(q["q"])) not in day:
            bad += 1; print("QUESTION ALTERED/MISSING:", q["id"])
print(f"{n} questions checked, {bad} problems")
sys.exit(1 if bad else 0)
