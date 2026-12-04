"""Assemble a day file mechanically from frozen content (no rewriting => no leakage).
usage: python assemble.py DAY OUT.md --intro intro.md --topics f1 f2 ... [--openers prevfiles...] [--test D3-TEST.md]"""
import argparse, re, json
from pathlib import Path
from frozen_lib import questions, present as P

ap = argparse.ArgumentParser()
ap.add_argument("day"); ap.add_argument("out")
ap.add_argument("--intro"); ap.add_argument("--title", default="")
ap.add_argument("--topics", nargs="+", default=[]); ap.add_argument("--openers", nargs="*", default=[])
ap.add_argument("--test")
a = ap.parse_args()
EXAM = re.compile(r"origin:\s*(ETE|MAKEUP|MTE|A1|A2|A3|SPL|Nov)", re.I)

def sections(text):
    """split a frozen file into topics: list of (title, {section: body}, raw)"""
    tops = re.split(r"^# (?=D\d-T\d+)", text, flags=re.M)[1:]
    out = []
    for t in tops:
        title = t.splitlines()[0].strip()
        secs = dict(re.findall(r"^## ([^\n]+)\n(.*?)(?=^## |\Z)", t, flags=re.S | re.M))
        out.append((title, secs, t))
    return out

def qbox(q, label):
    return f":::q {label}\n{P(q['q'])}\n:::\n"

def label(q):
    h = q["head"]
    marks = re.search(r"marks\s*(\d+)", h); org = re.search(r"origin:\s*([^|]+)", h)
    return f"{q['id']} · {marks.group(1) if marks else '?'} marks · {org.group(1).strip() if org else ''}"

body, answers, figspecs = [], [], {}
title = a.title or f"Day {a.day}"
body.append(f"# {title}\n")
if a.intro:
    body.append(Path(a.intro).read_text(encoding="utf-8"))

if a.openers:
    oq = [q for f in a.openers for q in questions(f) if "role: opener" in q["head"]]
    m = sum(int(re.search(r"marks\s*(\d+)", q["head"]).group(1)) for q in oq)
    body.append(f'<div style="page-break-before:always"></div>\n\n## Opening test — yesterday\'s topics\n\n'
                f":::note Rules\nClosed book, on paper, before reading anything else today. Time limit: **{max(10, m*2)} min** "
                f"({m} marks). Then check with the answers at the back. Every miss: redo it from the worked solution, "
                f"then once more from memory before tonight.\n:::\n")
    answers.append("## Opening test — answers\n")
    for q in oq:
        body.append(qbox(q, "Opening test " + label(q)))
        answers.append(f"### {label(q)}\n\n{P(q['a'])}\n")

for f in a.topics:
    text = Path(f).read_text(encoding="utf-8")
    qs = {q["id"]: q for q in questions(f)}
    for ttitle, secs, raw in sections(text):
        tid = ttitle.split()[0]
        mine = [q for q in qs.values() if q["id"].startswith(tid + "-")]
        for line in secs.get("Figures needed", "").splitlines():
            m = re.match(r"-\s*([\w-]+):\s*(CROP|DRAW)\s+(.*)", line.strip())
            if m: figspecs[m.group(1)] = {"kind": m.group(2), "spec": m.group(3)}
        teach = [q for q in mine if "role: teach" in q["head"]]
        test = [q for q in mine if "role: test" in q["head"]]
        exam = [q for q in test if EXAM.search(q["head"])]
        extra = [q for q in test if not EXAM.search(q["head"])]
        body.append(f'<div style="page-break-before:always"></div>\n\n## {ttitle}\n')
        if "DE bridge" in secs:
            body.append(f":::note From Digital Electronics — what you already know\n{P(secs['DE bridge'].strip())}\n:::\n")
        if "Definitions" in secs:
            body.append(f"### Words you need\n\n{P(secs['Definitions'].strip())}\n")
        if "Method" in secs:
            body.append(f":::key Method — write it this way in the exam\n{P(secs['Method'].strip())}\n:::\n")
        for q in teach:
            body.append("### Worked example\n\nCover the solution. Try it on paper first (even a wrong attempt helps), then read the solution line by line.\n")
            body.append(qbox(q, label(q)))
            body.append(f"**Solution**\n\n{P(q['a'])}\n")
        if exam:
            body.append("### Test yourself — real exam / assignment questions (must do)\n\nOn paper, book closed. Answers at the back of this PDF.\n")
            for q in exam: body.append(qbox(q, "Test " + label(q)))
        if extra:
            body.append("### Extra practice — same question types from the textbook (do if time allows)\n")
            for q in extra: body.append(qbox(q, "Extra " + label(q)))
        if exam or extra:
            answers.append(f"## {ttitle}\n")
            for q in exam + extra:
                answers.append(f"### {label(q)}\n\n{P(q['a'])}\n")

if answers:
    body.append("<!--ANSWERS-->\n# Answers\n\nCheck each answer step by step, not just the final line: the examiner marks the method.\n")
    body.extend(answers); body.append("<!--/ANSWERS-->\n")

if a.test:
    tq = questions(a.test)
    pre = Path(a.test).read_text(encoding="utf-8").split("#### Q")[0]
    body.append('<div style="page-break-before:always"></div>\n\n# Final test — unseen paper\n\n'
                ":::note Rules\n3 hours, one sitting, closed book, no calculator. All questions compulsory. "
                "Answer exactly as the worked solutions do. Mark it only after the 3 hours, with the answers at the back.\n:::\n")
    for q in tq: body.append(qbox(q, label(q)))
    body.append("<!--ANSWERS-->\n# Final test — answers and marking guide\n\n" + pre.split("\n",1)[1] + "\n")
    for q in tq: body.append(f"### {label(q)}\n\n{P(q['a'])}\n")
    body.append("<!--/ANSWERS-->\n")

Path(a.out).write_text("\n".join(body), encoding="utf-8")
fs = Path(a.out).with_suffix(".figs.json"); fs.write_text(json.dumps(figspecs, indent=1, ensure_ascii=False), encoding="utf-8")
print(a.out, "written;", len(figspecs), "figure specs")
