# HANDOFF

Task: finish the CAP 3-day rescue PDFs (`subjects/sem-3/11-computer-architecture-and-processor/rescue-3day/`).
Read first: `rescue-3day/SPEC.md`, `WRITER-SPEC.md`, the CAP progress-log entry of 2026-12-04.
State: Day 1 PDF built (`pdf/day1.pdf`, leak check 0 problems); its DRAW figures may still be text boxes — re-run
`python src/build.py day1` once `src/svg/*.svg` exist (figure agent `work/draw_day1.py`). Frozen content done: D1-A/B/C/D,
D3-A, D3-B, D3-TEST; D2-A/B/C were in progress at cut-off (check `frozen/`).
Next: (1) verify Day-1 page layout; (2) finish/verify D2 frozen files, `python work/crops.py`, assemble day2 with
`--openers frozen/D1-*.md`; (3) day3 with `--openers frozen/D2-*.md --test frozen/D3-TEST.md`; leak-check each
(`leak_check.py` and `leak_check.py --openers`); (4) learner wanted to review Day 1 before Days 2–3 continue.
