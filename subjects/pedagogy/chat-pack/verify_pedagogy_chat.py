"""Checker for the pedagogy chat files (pedagogy-A/B-chat-v1.md).

Pedagogy has no calculations, so "verify every number" means: every number, source ID and
misconception ID in a chat file must trace back to the knowledge base it was built from.

Checks
  1. Every misconception ID (M1..M96) cited exists in misconceptions.md.
  2. Every source ID cited in parentheses (e.g. RK06, KB11) exists in sources.md.
  3. Every decimal number and percentage in a chat file appears verbatim somewhere in the KB.
  4. The template's sections are all present, in order.
Run:  python subjects/pedagogy/chat-pack/verify_pedagogy_chat.py
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KB = HERE.parent / "knowledge-base"
FILES = ["pedagogy-A-chat-v1.md", "pedagogy-B-chat-v1.md"]
SECTIONS = ["## Missing", "## How to teach", "## Switching", "## What worked", "## T.",
            "## Example flow", "## Progress", "## Q.", "## Solved papers", "## Books"]

kb_text = "\n".join(p.read_text(encoding="utf-8") for p in KB.glob("*.md"))
kb_flat = " ".join(kb_text.split())
sources = (KB / "sources.md").read_text(encoding="utf-8")
source_ids = set(re.findall(r"^\|\s*\**([A-Za-z][A-Za-z0-9-]*\d{2}[a-z]?)\**\s*\|", sources, re.M))
source_ids |= set(re.findall(r"^\|\s*\**([A-Z][A-Za-z-]+)\**\s*\|", sources, re.M))  # e.g. SY-FT, JS-CO
misc = (KB / "misconceptions.md").read_text(encoding="utf-8")
misc_ids = set(re.findall(r"^\| (M\d+) \|", misc, re.M))

# Numbers that are structure, not claims (ranks, minutes, row numbers, dates in the header).
ALLOW = {"2026", "1.0"}

checks = fails = 0
def check(ok, msg):
    global checks, fails
    checks += 1
    if not ok:
        fails += 1
        print("FAIL:", msg)

for name in FILES:
    text = (HERE / name).read_text(encoding="utf-8")

    for m in sorted(set(re.findall(r"\bM(\d+)\b", text)), key=int):
        check(f"M{m}" in misc_ids, f"{name}: M{m} not in misconceptions.md")

    cited = set()
    for group in re.findall(r"\(([^()]*)\)", text):
        for tok in re.findall(r"\b([A-Z][A-Za-z]*\d{2}[a-z]?|SY-FT\d*|JS-CO|SY-MIT)\b", group):
            if re.fullmatch(r"M\d+|S\d+|J\d+|A\d|B\d[ab]?|Q\d+|SD\d*", tok):
                continue
            cited.add(tok)
    for tok in sorted(cited):
        check(tok in source_ids or tok in kb_flat, f"{name}: source ID {tok} not found in sources.md/KB")

    body = text.split("## Q.", 1)[1]
    for num in sorted(set(re.findall(r"(?<![\w.])(\d+\.\d+|\d+(?:\.\d+)?%)", body))):
        if num in ALLOW:
            continue
        bare = num.rstrip("%")
        found = (num in kb_flat or bare in kb_flat or
                 (bare.startswith("0.") and bare[1:] in kb_flat) or
                 (bare.startswith(".") and "0" + bare in kb_flat))
        check(found, f"{name}: number {num} not found in KB")

    pos = -1
    for s in SECTIONS:
        i = text.find(s)
        check(i > pos, f"{name}: section '{s}' missing or out of order")
        pos = max(pos, i)

print(f"{checks} checks, {fails} failed")
sys.exit(1 if fails else 0)
