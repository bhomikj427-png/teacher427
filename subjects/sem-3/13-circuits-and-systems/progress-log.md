# ECE2107 Circuits & Systems — Progress Log

> Written **live** (log-first artifact pairing; never reconstructed at wrap-up). Session-resume block
> is overwritten each session-end; Session history is append-only. See `../README.md`.

## Session resume
- Last session: 2026-09-25 (no teaching; MTE study-pack build).
- Status: below `stage-1` as a subject (no KB of its own; facts anchored to `../06-circuits-and-network-theory/knowledge-base/`).
  Not teachable under the gate. The study pack is a learner-requested self-study artifact, not a lesson.
- Where we stopped: MTE study pack complete to the professor's syllabus + AC primer 04b (15 min): `study-pack/pdf/ECE2107-Circuits-and-Systems-study-pack.pdf` (81 pp.).
- Open questions for the professor: (1) Thévenin 2I: is the constant 2 Ω (set 2's 5.0025 V) or 2 kΩ (pack's 20/3 V)?
  (2) RL switch that opens: which path does the inductor current take after t = 0? (3) infinite ladder: do the values
  continue as primes? (4) class p.7 labels "4k/2k" vs working in Ω.
- Next up: learner works through the pack (Guess-first; mark clean/struggle/wrong); get the course hand-out + any PYQ.
- Due for review today: nothing.

## Mastery ledger
*(empty)*

## Spaced-review / relearning queue
*(empty)*

## Session history
- `[2026-09-25]` Inbox triage: `Adobe Scan 12 Sept 2026.pdf` (23-page scan of the learner's own
  handwritten notes, titled "Circuits & Systems") → `exam-pack/NOTES-handwritten-2026-09.pdf`.
  Folder `13-circuits-and-systems/` created for it (same precedent as 11 and 12). Pages rendered with
  PyMuPDF (installed this session; the machine has no poppler) and read visually.
- `[2026-09-25]` Transcribed → `exam-pack/NOTES-class-notes-transcribed.md`. Every formula and every
  worked answer re-derived; cross-checked against `../06-circuits-and-network-theory/knowledge-base/01-network-theorems.md`
  + `02-transient-analysis.md` (textbook-sourced), Alexander & Sadiku ch. 1 (active/passive definition), and
  7809 datasheet summaries. Found **5 errors in the notes** (inductor law written with C; superposition
  answer mixes mA and A; MPT source power 0.5 mW → 5 mW; RL question at t=0⁺ has I_R ≠ I_L in a series
  loop; "active element needs no external energy" contradicts "amplifier is active") and **3 gaps**
  (superposition doesn't apply to power; dependent sources are never switched off; P_max = V_th²/4R_th).
  Lab pages: 20 Vpp into a bridge gives ~8.6 V peak, which is below a 7809's ~11 V minimum input.
- `[2026-09-25]` Re-check at the learner's request ("teacher's notes shouldn't have big mistakes").
  Re-read every flagged passage at 260 dpi and simulated every circuit with a nodal solver
  (`verify.py`, scratchpad). **Revised verdicts:** p.7 superposition: with 4 Ω/2 Ω the full-circuit solve
  gives **exactly 3 A**, the notes' answer, so the method and answer are right and only the "k" labels clash
  (was E3 "wrong", now a unit-label slip). p.16 "0 5 mW": no decimal point is visible, so it may read 5 mW
  (was E4 "wrong", now ❓). p.9: both sources + on top; "remove, don't short" gives 5+5 = 10 mA vs the true
  5 mA, which is most likely the teacher's **demonstration of limitation 3**, not an error. p.3 C-for-L =
  pen slip (the side box has ψ = Li). p.22–23 RL: kept as a question to clarify, not a teacher error.
  All numeric answers in the notes and all my additions confirmed by simulation: p.5 5.33/2.67/4 A;
  p.11 I_L = 20/11 mA (V_oc 6.67 V, I_sc 2.5 mA, R_Th 2.67 kΩ); MPT sweep peak at R_L = 10 kΩ, 2.5 mW;
  RL step Euler sim matches (V/R)(1−e^(−t/τ)), τ = 1 µs; 5τ = 99.3 %; ladder 2.3177 kΩ.
- `[2026-09-25]` Learner request: "make my study pack … convert the files into clean pdfs with diagrams".
  Building `study-pack/` (v3 question-first shape: Q → guess → taught answer → Check; Exam form,
  Attempt, Traps, Self-test, Answers). Output = one PDF per file + one combined PDF, built by
  `study-pack/src/build.py`: schemdraw circuits, matplotlib plots, HTML → Chrome headless → PDF.
  **Gate note:** ECE2107 has no KB of its own (below `stage-1`). Facts are anchored to
  `../06-circuits-and-network-theory/knowledge-base/` (textbook-sourced, `stage-1✓`, same topics) plus the
  simulation-verified notes. Question base: P1 = the professor's board questions in the learner's notes
  (12 items); P2 (textbook problems) = empty, stated as such. This is the first build of the parked
  pictorial-pack design (`../../../_PARKED-visual-study-packs.md`, option C: PDF). It stays local to
  this subject; no engine files (CLAUDE.md, rendering.md, tools/) are edited.
- `[2026-09-25]` Study pack built: `study-pack/pdf/` = 8 PDFs (00–07) + `ECE2107-Circuits-and-Systems-study-pack.pdf`
  (45 pp., bookmarked). 32 figures (schemdraw circuits for every board question and every solution sub-circuit;
  matplotlib plots: AC division, ladder convergence, MPT power/efficiency sweep, first-order curves,
  continuity). Every page visually reviewed. Fixes made during review: CCVS polarity drawn upside down in
  the first render; mixed text+math labels lost text in schemdraw (all math labels now pure math); nested
  fractions not rendering. Source of truth = `study-pack/src/` (`build.py`, `figures.py`, `content/*.md`);
  rebuild with `python build.py`.
- `[2026-09-25]` Learner request: MTE prep — extend the study pack to the professor's MTE syllabus. Inbox triage:
  `_inbox/_unsorted/33652e6a-….jpg` (handwritten MTE syllabus, dated 10/9/26) → `exam-pack/SYLLABUS-MTE-2026-09.jpg`;
  `WhatsApp Unknown 2026-09-25 at 4.26.41 AM.zip` (notes set 2, photos) → `exam-pack/NOTES-set2-2026-09/`.
  Plan: skim set 2 for new content + 2 conflicts only (superposition two-5 V case; Thévenin nodal route), add gap
  content (KVL/KCL, power sign convention, nodal/mesh, AC theorems, Laplace + test signals, 2nd-order RLC,
  lumped vs distributed), renumber to syllabus order, rebuild PDFs.
- `[2026-09-25]` Syllabus read (`exam-pack/SYLLABUS-MTE-2026-09.jpg`, dated 10/9/26): Part I = elements (R, L, C, IDS, DS);
  laws (VDR, CDR, power, energy, Ohm); KVL, KCL, source transformation; nodal + mesh/loop. Part II = superposition,
  Thévenin & Norton, MPT, each with DC and AC (and dependent / independent sources). Part III = first order
  (step-wise, Laplace, test signals u, r, δ); second order RLC (under-, over-, critically damped, undamped).
  Set 2 skimmed (22 photos, `exam-pack/NOTES-set2-2026-09/p01–p22`, send order): same lectures as set 1. **New in set 2:**
  lumped vs distributed parameters (p01); dependent-source device homework (VCVS = op-amp 741, CCCS = BC547,
  CCVS = "optical fibers", VCCS = MOSFET/lighting controls; p02–03); Z_L = Z_Th* (p14); RC switching with
  v_C(0⁻) = v_C(0⁺) (p20–21); standard test signals δ, u, r with ℒ pairs and examples (p22).
  **Conflicts:** (1) p09 two-5 V superposition: the teacher shorts the idle source, gets case 1 = case 2 = 0, I = 0 A,
  labelled LIMITATION; true I = 5 mA. (2) p11–12 Thévenin by nodal: V_Th = 5.0025 V. Solver shows this is exact for
  reading "2I" as **2 Ω × I** (V_Th 5.0025 V, R_Th 2999.5 Ω, I_L 1.2508 mA); the pack's 2 kΩ × I reading gives
  20/3 V, 8/3 kΩ, 20/11 mA. So it is a unit-convention mismatch, not an arithmetic error → question for the professor.
- `[2026-09-25]` New numbers verified by `study-pack/src/verify_mte.py` (nodal/mesh solves + ODE time simulation):
  KVL loop 12 V/2 k/4 k/4 V: i = 4/3 mA, powers 16 = 5.33 + 3.56 + 7.11 mW. Mesh 10 V/2 k/4 k/2 k/4 V: i1 = 2.2, i2 = 0.8 mA,
  node 5.6 V (nodal agrees). AC superposition 10 V DC + 10 cos 1000t, 1 kΩ + 1 H: i = 10 + 7.07 cos(1000t − 45°) mA (sim matches).
  AC Thévenin 10 V, 1 kΩ, 1 µF, ω = 1000: V_Th = 7.07∠−45° V, Z_Th = 500 − j500 Ω, I_N = 10 mA, P_max = 12.5 mW at
  Z_L = 500 + j500 Ω (sweep agrees). RC τ = 1 ms: step 1 − e^(−t/τ), ramp t − τ + τe^(−t/τ), impulse (1/τ)e^(−t/τ)
  (all sim-matched). Series RLC L = 1 H, C = 1 µF, 10 V step: R = 2.5 k over (−500, −2000), 2 k critical (−1000 double),
  1.2 k under (−600 ± j800, peak v_C 10.95 V at 3.93 ms), 0 undamped (10(1 − cos 1000t)); all sim-matched.
- `[2026-09-25]` Study pack restructured to the MTE syllabus order and rebuilt: `study-pack/pdf/` = 11 PDFs (00–10) +
  combined `ECE2107-Circuits-and-Systems-study-pack.pdf` (**73 pp.**, bookmarked). Files: 01 elements (+ lumped vs distributed,
  dependent-source devices) · 02 Ohm, dividers, power & energy (+ passive sign convention) · **03 KVL, KCL, source
  transformation (new)** · **04 nodal & mesh (new)** · 05 superposition (§5 rewritten to the set 2 version: 0 + 0 = 0 A vs
  true 5 mA; + §6 AC sources at different frequencies) · 06 Thévenin & Norton (nodal route; Note on 5.0025 V = 2 Ω reading,
  with a plot; + §6 AC Thévenin/Norton) · 07 MPT (+ worked conjugate match, 12.5 mW) · 08 first order (+ set 2 RC question,
  §6 Laplace route, §7 test signals δ, u, r) · **09 second-order RLC (new)** · 10 mock paper (20 numericals: 14 board + 6 textbook).
  16 new figures in `figures.py`. `build.py` fixes: `\sqrt{}` support; figure-token collision (FIGTOKEN1 matched inside
  FIGTOKEN10, misplacing figures in files with ≥ 10 figures). Every page of the combined PDF viewed; fixed during review:
  stale "0N —" titles after renumbering, form-feed chars from `\f` escapes, a markdown-eaten conjugate asterisk, label
  overlaps in the KVL/mesh figures, s-domain initial-condition source polarities (inductor + at bottom, capacitor + at top).
- `[2026-09-25]` Learner request: "combine all pdfs … i hope there is a priority order in the beginning". The combined PDF
  already existed (00–10 merged). Added a **priority order** section to the top of `00-START-HERE` (ranked by the professor's
  emphasis: board questions per topic + class time; no PYQ yet, stated as an estimate), rebuilt the combined PDF.
- `[2026-09-25]` Learner request: "i dont know ac source and all the angle and j … teach me in the context of circuits and
  system … a pdf in study pack … finish it in 10-max-20 mins". Plan: new short primer `study-pack/src/content/04b-ac-in-15-minutes.md`
  (sorts between 04 and 05, the first file that uses AC): a sinusoid → a phasor, what j is, rectangular ↔ polar, impedance
  of R, L, C, the 4-step recipe on the 05 §6 circuit (10 cos 1000t, 1 kΩ, 1 H), rms vs peak; 4 new figures; numbers checked
  by script; 00-START-HERE priority table + map updated; rebuild the PDFs.
- `[2026-09-25]` Built `study-pack/pdf/04b-ac-in-15-minutes.pdf` (7 pp.: 5 teaching pages, self-test, answers). Sections:
  cosine → phasor, j and rectangular ↔ polar (quadrant trap), impedance of R, L, C, the 4-step recipe on 10 cos 1000t /
  1 kΩ / 1 H (I = 7.07∠−45° mA; KVL as arrows, V_R = 7.07∠−45°, V_L = 7.07∠+45°), peak vs rms. 5 new figures
  (`ac_wave`, `phasor_plane`, `z_plane`, `ac_rl_domains`, `kvl_phasor`). Every number checked by `src/verify_ac.py`
  (phasor algebra + ODE simulation: peak 7.071 mA, lagging 45°). 00-START-HERE: added an "AC prereq" row to the priority
  table, a bridge map, a file-table row. Combined PDF rebuilt: **81 pp.** Every page of 04b viewed; fixed label overlaps
  and a missing ∠ glyph.
- `[2026-10-17]` Learner request: theorems assignment (solved Qs from A K Chakraborty + unsolved Qs from Sadiku). Books
  identified in `../_inbox/_unsorted/`: Ghosh & Chakraborty, *Circuit Theory and Networks* 4e (McGraw Hill, WBUT-2014),
  ch. 5; Alexander & Sadiku, *Fundamentals of Electric Circuits* **5e** (syllabus lists 6e). Scope checked against the
  official MUJ 2025 syllabus (`jaipur.manipal.edu/fosta/img/programs/ECE/Syllabus-2025-ECE.pdf`, ECE2107): theorems =
  superposition, Thevenin/Norton, MPT, DC + AC; source transformation under basic laws (learner: include it).
  Syllabus reference #3 is "A. Chakraborty, *Circuit Theory: Analysis and Synthesis*, Dhanpat Rai"; class notes p.1 say
  "A.K. Chakraborty" (numerical practice), matching the Ghosh & Chakraborty book on disk. Not resolved; learner to confirm.
- `[2026-10-17]` In-scope counts: Chakraborty solved 5.1–5.14 superposition (14), 5.15–5.34 Thevenin/Norton (20),
  5.35–5.44 MPT (10) = 44; 5.45–5.56 reciprocity/Millman out. Sadiku EOC: 4.8–4.19 (12), 4.20–4.32 ST (13),
  4.33–4.65 Th/N (33), 4.66–4.75 MPT (10), 10.40–10.48 (9), 10.49–10.54 ST (6), 10.55–10.68 Th/N (14), 11.12–11.21 MPT (10)
  = 107; Ch. 4 practice problems in scope 4.3–4.13 (11). Learner says the professor expects ~300 total.
- `[2026-10-17]` Learner design: one PDF, book-wise (Part A Chakraborty solved, Part B Sadiku unsolved), assignment
  format; per question a "What's new" box when it carries a new idea; heavy teaching early, fading to plain solutions.
  Demo build: Chakraborty 5.1–5.4 + Sadiku PP 4.3, 4.8, 4.9 → `assignment-theorems/`. Every answer re-derived
  (5.1 I = 0; 5.2 V = 1 V; 5.3 I = −2/11 A; 5.4 I = 1.2∠123.7° A; PP 4.3 v_o = 7.4 V = book; 4.8 V_o = 54/13 V;
  4.9 I = 2 A = Appendix D). Assignment pack, not a lesson (same exception shape as the MTE pack).
- `[2026-10-17]` Demo built: `assignment-theorems/pdf/ECE2107-Theorems-Assignment.pdf` (12 pp.; cover + Part A 5.1–5.4 +
  Part B PP 4.3, 4.8, 4.9). Figures cropped from the books (`src/crops.py`); builder adapted from the study pack
  (`src/build.py`, one HTML → one PDF so page numbers run through). Every page viewed; crop slivers fixed. Awaiting
  learner sign-off on format before the remaining questions.
- `[2026-10-17]` Learner defined the **marathon** study mode (engine-level, `marathon.md`, signed off this session);
  this assignment becomes an **assignment marathon** (every question in the confirmed 171-question scope; the
  professor has not confirmed the ~300). Format change from the demo: try-first now comes **before** the
  "what's new" hint; explanation moves out of the solution block. No marks; the learner reports misses only.
- `[2026-10-17]` Marathon batch 1 started: Part A Superposition, Chakraborty 5.1–5.14 (new page order: try first →
  hint → compact solution). Builds into `assignment-theorems/` (replaces the demo content; manifest.md added).
- `[2026-10-17]` Marathon batch 1 built: `assignment-theorems/pdf/ECE2107-Theorems-Assignment.pdf` (25 pp.; cover + Part A
  Superposition 5.1–5.14, 37 book figures cropped incl. the book's sub-circuits). Every total and every per-source partial
  confirmed by `src/verify.py` (MNA, all sources on). Book errors found and corrected in the PDF: 5.5(b) (L treated as j4
  at DC + DC/AC added as phasors; correct i₀ = 4 + 0.791 cos(4t − 71.57°) A), 5.5(c) (wrong divider + expansion slip;
  correct 1.19∠65.45° A), 5.6 (figure 20 A vs solution 2 A; PDF follows figure), 5.7 (8i₀″ = −5 solved as −1.25;
  correct i = 1.125 A, i₀ = 0.125 A). `manifest.md` created. Demo Sadiku pages parked in `src/later/`. Next: batch 2,
  Chakraborty 5.15–5.34 (Thevenin/Norton).
- `[2026-10-18]` Catch-up commit b2a9fb7 (2026-10-17 batch 1 + marathon protocol). Learner: "get on circuit and
  system marathon and do as much as u can without making any mistakes". Marathon batch 2 started: Part A
  Thevenin/Norton, Chakraborty 5.15–5.34 (same page order and verification as batch 1).
- `[2026-10-18]` Marathon batch 2 built: Part A Thevenin/Norton, Chakraborty 5.15–5.34 (PDF now 57 pp.; 60 book figures
  cropped; new `src/verify_b2.py` checks every V_oc/I_sc/Z_th by netlist solve + test source, full circuit with load,
  RK4 for 5.28/5.30). Book errors found and corrected in the PDF: 5.16 (I_sc sign dropped; R_th = −2 Ω so the 2 Ω load
  has no solution), 5.22 (mesh-2 self-impedance −j6 for −j10; V₀ = 2.299∠16.70° V), 5.26 (figure has no A/B; solution is
  a different circuit, checked: −29.03 V, 38.71 kΩ), 5.27 (50 Ω vs figure 50 kΩ and sign dropped; R_th = −12.50 Ω /
  −16.67 Ω), 5.28 (C = 2 F used as 1 F; i = 3/4 − 3/4e^{−2t} − 3/2·t·e^{−t} A). Manifest updated. Next: batch 3,
  Chakraborty 5.35–5.44 (maximum power transfer).
- `[2026-10-18]` Marathon batch 3 started: Part A maximum power transfer, Chakraborty 5.35–5.44.
- `[2026-10-18]` Marathon batch 3 built: Part A maximum power transfer, Chakraborty 5.35–5.44 (PDF now 70 pp.; 20 figures).
  `src/verify_b3.py` confirms every Z_L and P_max by brute-force load sweep of the full circuit. No answer errors in
  this block; book typos noted (5.35(b) bracket, 5.38(a) j2.4 for j2.5, 5.39 4 × 0.4, 5.42 rounding). Part A complete
  (44/44). New crop mode `auto2` in `src/crops.py`. Next: Part B, Sadiku ch. 4 practice problems + end-of-chapter.
- `[2026-10-18]` Marathon batch 4 built: Part B Sadiku §4.3 superposition, PP 4.3–4.5 + Probs. 4.8–4.19 (15; PDF now
  82 pp.). Appendix D (odd answers, book pp. A-23/A-24) located; all 6 odd answers match. `src/verify_b4.py` checks the
  full answer and every per-source partial. 4.10 is a design problem: one sample design solved. Crops: `auto2` now skips
  page-size background rectangles (Sadiku PDF). Demo file `src/later/02-part-b-sadiku.md` removed (superseded).
  Next: batch 5, Sadiku §4.4 source transformation (PP 4.6–4.7, Probs. 4.20–4.32).
- `[2026-10-18]` Marathon batch 5 started: Part B Sadiku §4.4 source transformation (PP 4.6–4.7, Probs. 4.20–4.32).
- `[2026-10-18]` Marathon batch 5 built: Sadiku §4.4 source transformation, PP 4.6–4.7 + Probs. 4.20–4.32 (15; PDF
  93 pp.). All odd answers match App. D; `src/verify_b5.py` solves each circuit as drawn. Builder change: display-equation
  parts are now unbreakable units (lines wrap between parts, never inside a fraction). Next: batch 6, Sadiku
  §4.5–4.6 Thevenin/Norton (PP 4.8–4.12, Probs. 4.33–4.65).
- `[2026-10-18]` Marathon batch 6a started: Sadiku §4.5–4.6 Thevenin/Norton, PP 4.8–4.12 + Probs. 4.33–4.48.
- `[2026-10-18]` Marathon batch 6a built: Sadiku Thevenin/Norton PP 4.8–4.12 + Probs. 4.33–4.48 (21; PDF 106 pp.). All
  odd answers match App. D (4.45's "3 Ω, 2 A" is the Norton form). `src/verify_b6a.py`. Next: batch 6b, Probs. 4.49–4.65.
- `[2026-10-18]` Marathon batch 6b built: Sadiku Probs. 4.49–4.65 (17; PDF 118 pp.). All odd answers match App. D.
  4.58 answered R_th → ∞ (dependent current source alone at the output). `src/verify_b6b.py`. Next: batch 7,
  Sadiku §4.8 max power (PP 4.13, Probs. 4.66–4.75).
- `[2026-10-18]` Marathon batch 7 started: Sadiku §4.8 maximum power (PP 4.13, Probs. 4.66–4.75).
- `[2026-10-18]` Marathon batch 7 built: Sadiku §4.8 max power, PP 4.13 + Probs. 4.66–4.75 (11; PDF 126 pp.). All odd
  answers match App. D. Sadiku ch. 4 complete. `src/verify_b7.py`. Next: batch 8, Sadiku ch. 10 §10.4–10.6.
- `[2026-10-18]` Marathon batch 8 started: Sadiku ch. 10 AC superposition + source transformation (PP 10.4–10.6, Probs. 10.40–10.54).
- `[2026-10-18]` Marathon batch 8 built: Sadiku ch. 10 AC superposition + source transformation, PP 10.4–10.7 + Probs.
  10.40–10.54 (19; PDF 138 pp.). All odd answers match App. D except a typo in 10.41's phase (25.56° printed, 26.57°
  correct). PP 10.5 and 10.40 are the same circuits as Chakraborty 5.5(c) and 5.5(b): Sadiku's answers confirm the
  batch-1 book-error corrections. Self-check caught and fixed one slip of mine (10.50 design value). `src/verify_b8.py`.
  Next: batch 9, Sadiku §10.6 Thevenin/Norton AC (PP 10.8–10.10, Probs. 10.55–10.68).
- `[2026-10-18]` Marathon batch 9 started: Sadiku §10.6 AC Thevenin/Norton (PP 10.8–10.10, Probs. 10.55–10.68).
- `[2026-10-18]` Marathon batch 9 built: Sadiku §10.6 AC Thevenin/Norton, PP 10.8–10.10 + Probs. 10.55–10.68 (17; PDF
  150 pp.). Odd answers match App. D except a digit swap in 10.55(a) (22.63 for 22.36) and a 0.1° angle difference in
  10.67. 10.62 is Chakraborty 5.22's circuit and confirms the A22 correction. `src/verify_b9.py`. Next: batch 10,
  Sadiku §11.3 AC max power (PP 11.4–11.5, Probs. 11.12–11.21).
- `[2026-10-18]` Marathon batch 10 started: Sadiku §11.3 AC max power (PP 11.4–11.5, Probs. 11.12–11.21).
- `[2026-10-18]` Marathon batch 10 built: Sadiku §11.2–11.3 AC max average power, PP 11.4–11.5 + Probs. 11.12–11.21
  (12; PDF 158 pp.). All odd answers match App. D. `src/verify_b10.py`. Self-check caught and fixed a wrong
  intermediate (V_o) in my 11.15 draft; final answer was unaffected.
- `[2026-10-18]` **Assignment marathon: confirmed scope complete.** PDF `assignment-theorems/pdf/ECE2107-Theorems-Assignment.pdf`,
  158 pp.: Part A A1–A44 (Chakraborty 5.1–5.44), Part B B1–B127 (Sadiku ch. 4, 10, 11.3). Book errors corrected this
  session: Chakraborty 5.16, 5.22, 5.26, 5.27, 5.28 (plus 5.5b/5.5c/5.6/5.7 from batch 1); Sadiku App. D typos 10.41,
  10.55(a). Manifest lists every question with book vs verified answer. Learner action: report misses only; then the
  revision set (marathon.md §8) is built. Open question for the professor: 5.26 (figure ≠ solution), and whether the
  ~300 count adds Chakraborty 5.45–5.56 / exercises.
- `[2026-10-18]` Where we stopped: marathon content complete; next = learner reports misses → side notes; then revision set.
- `[2026-10-19]` Learner doubt (maths, from AC sources): "why are polar coordinates better in some scenarios, why can't
  rectangular be used everywhere"; PDF requested. Building `study-pack/src/content/04c-polar-vs-rectangular.md` →
  `study-pack/pdf/04c-polar-vs-rectangular.pdf`, anchored on Sadiku PP 10.5 (assignment B81: adding the two superposition
  partials). Numbers checked by `study-pack/src/verify_polar.py`. Gate note: same learner-requested study-pack exception as 04b.
- `[2026-10-19]` Built `study-pack/pdf/04c-polar-vs-rectangular.pdf` (8 pp.): anchor PP 10.5 (I_o = 5.97∠65.4° from
  2.808∠81.84° + 3.370∠51.84°), 5 new figures in `figures.py` (two_addresses, add_angle_matters, rect_add_pp105,
  multiply_turn, deriv_shift), 2 Checks + 6-item self-test with answers. All numbers pass `verify_polar.py`. Every page
  visually reviewed; one figure redrawn (collinear arrows hid each other). Combined pack PDF not rebuilt (04c is standalone
  until the next full `build.py` run). Where we stopped: learner reads 04c; marathon misses still pending.
- `[2026-10-21]` Marathon **miss: A3 (Chakraborty 5.3)**. Learner: "i dont understand what we are doing and why we are
  doing it". Request: a new-version file (current PDF untouched) where steps carry **How** (literal working), **What**
  (surface description, e.g. "KCL at X, then nodal") and **Why** (transferable reasoning), fading after the first
  questions and reappearing only on "What's new" steps. Building a demo for Part A superposition (5.1–5.14):
  `assignment-theorems/src/content-v2/` + `src/build_v2.py` → `pdf/ECE2107-Theorems-v2-demo-superposition.pdf`.
- `[2026-10-21]` Built `assignment-theorems/pdf/ECE2107-Theorems-v2-demo-superposition.pdf` (29 pp.; A1–A14). A1–A3 every
  step How/What/Why; A4–A7, A9, A10, A12 What/Why only on "What's new" steps; A8, A11, A13, A14 How only. Numbers
  carried from the verified v1 (one re-expression: A9 case II V_AB read along the bottom path, same −2 V). v1 PDF
  untouched. Pages 1, 7, 8, 21 visually reviewed. Where we stopped: learner reviews the v2 demo; decide whether v2
  extends to the rest of the assignment.
- `[2026-11-13]` Learner request: the two book PDFs moved from `../_inbox/_unsorted/` into `books/`:
  `file_17265317748jBDU.pdf` → `books/Alexander-Sadiku-Fundamentals-of-Electric-Circuits-5e.pdf`;
  `circuit-theory-and-networks-fourth-edition-wbut-2014-…_compress.pdf` →
  `books/Ghosh-Chakraborty-Circuit-Theory-and-Networks-4e-WBUT-2014.pdf`. Paths updated in
  `assignment-theorems/src/crops.py` and `assignment-theorems/README.md`.
- `[2026-11-30]` **ETE date (learner-stated "tomorrow"): 1 Dec 2026.** Inbox triage: ETE syllabus image (6 units) → `exam-pack/SYLLABUS-ETE-2026-12.jpeg`;
  `chat-file-template.md` → root `chat-pack-template/TEMPLATE.md` (learner-set: the only chat-file template from now on). No PYQ, hand-out, MTE paper or
  notes past first-order transients on disk; later units sourced from Sadiku 5e ch. 7–9, 11, 14–16, 19 and Ghosh & Chakraborty ch. 7 + WBUT 2011–13 papers.
  Building `chat-pack/cs-chat-v1.md`; checker `chat-pack/verify_cs.py` (netlist solves + s-domain comparison): 208 checks passed, 0 failed.
- `[2026-11-30]` Built `chat-pack/cs-chat-v1.md` (16 ranked question types, ~63k chars, from `chat-pack-template/TEMPLATE.md`). Flagged book/key errors: WBUT 2011 Q4
  current sign, WBUT 2011 MCQ (xi) cascade key, WBUT 2012 MCQ (iii) h-reciprocity sign. Where we stopped: file ready for the learner; no teaching in this session.
