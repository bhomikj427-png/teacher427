# CAP 3-day rescue — build spec (read fully before doing anything)

## Goal
A friend of the learner FAILED the ECE2108 Computer Architecture & Processor (CAP) ETE and re-sits it in ~3 days.
He studies alone from **three PDFs (Day 1 / Day 2 / Day 3), 4–5 h each**. Goal = maximum marks: he must be able to
SOLVE every question type this professor can set, **using the professor's / reference book's method** (the professor
cuts marks for a correct answer reached by a different method). His **Digital Electronics is strong** — every CAP idea
is built on the DE part he already knows (register = flip-flops + load; bus = MUX / tri-state; decoder; counter;
adder; SOP logic; ROM/RAM, n address lines → 2ⁿ words). He is a CAP **novice**: define every term before using it.

## Two layers, kept separate (the core rule)
1. **FROZEN CONTENT** (`frozen/*.md`) — definitions, methods, questions, exam-ready answers. Every fact and every
   method step carries a source tag. Independently re-solved by a verifier. Once frozen, nobody edits it except the captain.
2. **TEACHING LAYER** (`src/content/dayN.md`) — explanation written around the frozen content. Writers **copy answers
   verbatim** and may NOT alter any fact, number, step or method. A script checks the copy byte-for-byte.

## Sources — ONLY these (truth + method)
All paths relative to the project root `C:/Users/bhomi/OneDrive/Desktop/claude/ece'/`. `S = subjects/sem-3/11-computer-architecture-and-processor`.
- Professor decks: `S/exam-pack/slides-*.pdf` (unit1 RTL+microops, unit2 Basic Computer, unit3 parallel+pipelining,
  U6-8086 part1/2/3, unit7 8086 ×2). Read with python pymupdf (`import pymupdf`); render a page to PNG and look at it when a figure matters.
- Real papers: `S/exam-pack/PYQ-ETE-ECE2202-2025-05.pdf`, `PYQ-ETE-ECE2202-2026-05.pdf`, `PYQ-MAKEUP-ECE2202-2026-06.pdf`,
  `PYQ-MTE-ECE2108-2026-09.jpeg` (scans — render/view), and the newest paper **`tmp/cap-rescue/ete-2026-11-paper.md`** (Nov 2026 ETE, the one he failed)
  with its solution **`tmp/cap-rescue/ete-2026-11-solutions.txt`** (+ page images `tmp/cap-rescue/sol-p*.png`).
- Assignments: `S/exam-pack/ASSIGNMENT-A1…`, `A2…`, `A3…`, `SPL-PRACTICE…` (PDF).
- **Mano, Computer System Architecture 3e** — full OCR text `tmp/cap-rescue/mano3e.txt` (grep it; ch.1 = DE basics incl.
  excitation tables, ch.4 RTL/microops, ch.5 Basic Computer, ch.7 microprogrammed control, ch.9 pipelining, ch.11 I/O,
  ch.12 memory). The professor's favourite book; he copies Mano problems and sentences.
- `S/chat-pack/instructions-chat.md` — solutions of all past papers + assignments, **already verified** (numbers by script,
  ALPs run on an 8086 emulator). You may reuse its answers, BUT check each one's METHOD against deck/Mano/the Nov-2026 solution.
- **Do NOT use** the knowledge base (`S/knowledge-base/`) as a source of wording or method — at most as a locator ("where is X").
  No internet, no memory-only facts. Hamacher / Bhurchandi PDFs are not available: for 8086 the decks are the method source;
  for single-bus control sequences follow the notation used in the papers / chat-pack (MAR, MDR, PC, IR, Y, Z, TEMP; Rout/Rin, WMFC).
- **HELD BACK — never use:** `S/exam-pack/PYQ-SUMMER-ECE2202-2026-07.pdf` and chat-pack items from that paper (it is the
  Day-3 unseen test). Only the test-builder agent reads it.

## Method rules (non-negotiable)
- **Conditional flip-flop statements** (e.g. `xT3: F ← 1`, `yT1: F ← 0`, `zT2: F ← F′`, `wT5: F ← G`, "use a JK/SR/D/T flip-flop"):
  ALWAYS start from the **excitation table of the named flip-flop** (Mano Table 1-3), then a table Condition | Operation |
  Needed | inputs, then collect the 1s into J = …, K = … (or S/R, D, T), share common gates, draw the gates. The professor
  explicitly cuts marks if the excitation table is not the starting point. The Nov-2026 C1 solution shows the expected shape.
- Every other type: use the exact procedure/notation the deck or Mano uses (Mano's RTL notation, D·T control functions,
  Mano's bus select table, deck's memory-interfacing procedure, deck's ALP layout with ASSUME/SEGMENT/ENDS, etc.).
- Answers are **exam-ready**: what he writes in the paper, at the marks' length, every intermediate value shown. No calculator in the exam — arithmetic must be doable by hand.
- Use real symbols (←, ′, ⊕, ∧, ∨, ×, ₀₁₂), not ASCII substitutes. Stacked fractions as `$$\frac{a}{b}$$` on their own line. No other TeX.

## Exam layout (Nov 2026 — train to this)
3 h, 80 marks. A: 6 questions, 2–4 marks (MCQ, short numerical, define/explain, short ALP). B: 4 × 8. C: 2 × 8.
D: 1 × 12, **always 8086 memory interfacing**. Older papers: C was 2 × 10.

## Frozen-content file format (`frozen/D<day>-<letter>-<slug>.md`)
```
# D1-T4 Excitation-table control of flip-flops
## Definitions
- **Term** — definition in the source's words. [src: Mano §1-? / unit2 deck p.12]
## Method
1. step … [src: …]
## DE bridge
1–3 lines: which DE part this reuses and how.
## Figures needed
- fig-name: CROP <pdf path> page N (whole page or region) | DRAW <precise description: blocks, labels, every connection>
## Questions
#### Q D1-T4-01 | marks 8 | origin: ETE-2026-11 C1 | role: teach
<question text, verbatim from origin when it has one>
**Answer**
<exam-ready answer; tables/code blocks allowed; figures as [[fig:fig-name|caption]]>
**End**
```
- `role`: `teach` (worked in the body, 1 per topic), `test` (he solves; answer at the back), `opener` (held for the next
  day's opening test; 1–2 per topic; Day-3 content needs no openers).
- `origin`: paper+question (e.g. `ETE-2026-05 B2`, `MAKEUP-2026-06 C1`, `MTE-2026-09 Q3`, `A2 Q7`, `SPL Q12`), `Mano 4-10`,
  or `deck unit2 p.30 example`. Invented twins allowed only to cover a form with no real question: `origin: twin of <x>`.
- **Coverage rule:** include one question for EVERY distinct question form that appears in any paper, assignment, the MTE,
  the decks' worked examples, or the Mano end-of-chapter problems the professor draws from, for your topics. Drop a
  question only if it is practically identical (same structure, method and traps, numbers changed) to one already in.
  When in doubt, keep. The Nov-2026 ETE questions in your scope MUST be included (role test or teach).
- Budget: he has ~4.5 h/day. Day total ≈ 25–40 questions incl. short Section-A ones. Prefer marks-heavy and frequent forms.

## Output discipline
Write only your own files. Final report to the captain: ≤ 150 words — files written, question count, any source conflict,
anything you could not verify. Temporary files → `tmp/cap-rescue/`.
