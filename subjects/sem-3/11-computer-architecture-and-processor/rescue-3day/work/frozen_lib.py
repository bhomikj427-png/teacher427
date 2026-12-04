"""Parse frozen content files: questions with **Answer** ... **End** blocks."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
Q = re.compile(r"^#### Q (\S+)[^\n]*\n(.*?)^\*\*Answer\*\*[ \t]*\n(.*?)^\*\*End\*\*[ \t]*$", re.S | re.M)

def questions(path):
    t = Path(path).read_text(encoding="utf-8")
    out = []
    for m in Q.finditer(t):
        head = t[m.start():t.index("\n", m.start())]
        out.append(dict(id=m.group(1), head=head, q=m.group(2).strip(), a=m.group(3).strip()))
    return out

def norm(s):
    return re.sub(r"\s+", " ", s).strip()

LIST = re.compile(r"^\s*(?:[-*]|\d+\.)\s")
def present(text):
    """Display transform applied identically by assembler and leak check:
    blank line before a list that follows a non-list line (outside code fences); [src: …] in small grey."""
    out, fence, prev = [], False, ""
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            fence = not fence
        if not fence and LIST.match(line) and prev.strip() and not LIST.match(prev) and not prev.startswith((" ", "\t")):
            out.append("")
        out.append(line); prev = line
    t = "\n".join(out)
    return re.sub(r"\[src:([^\]]*)\]", r'<span class="src">[\1]</span>', t)
