"""Write a question-only copy of frozen files (answers stripped) for blind verifiers.
usage: python qonly.py OUT.md FROZEN1.md [FROZEN2.md ...]"""
import sys
from frozen_lib import questions
out = []
for f in sys.argv[2:]:
    for q in questions(f):
        out.append(f"{q['head']}\n{q['q']}\n")
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(out))
print(len(out), "questions ->", sys.argv[1])
