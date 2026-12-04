#!/bin/sh
cd "$(dirname "$0")/.." && F=frozen
python work/assemble.py 1 src/content/day1.md --title "Day 1 — The trunk: registers, buses, control" --intro src/intro-day1.md --topics $F/D1-A-registers-bus.md $F/D1-B-microoperations.md $F/D1-C-excitation-control.md $F/D1-D-basic-computer.md
(cd work && PYTHONIOENCODING=utf-8 python leak_check.py ../src/content/day1.md ../frozen/D1-*.md | tail -1)
python work/crops.py src/content/day1.figs.json | grep -v '^ok'
(cd src && timeout 300 python build.py day1 2>&1 | head -1)
