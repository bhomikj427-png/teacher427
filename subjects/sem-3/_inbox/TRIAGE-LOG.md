# Inbox triage log (append-only)

> One line per file routed out of `_inbox/`. Never edited, only appended — the audit trail of what
> went where (mirrors the system's live-logging / no-drift discipline).
>
> Format: `[YYYY-MM-DD] <original filename> → <NN-subject>/exam-pack/<new name> — <type> — <note>`
> Unclassifiable: `[YYYY-MM-DD] <filename> → _unsorted/ — UNSURE — <why; what you need to confirm>`

## Routings

- `[2026-09-11]` `1_Digital Logic.ppt.pdf` → `04-digital-electronics/exam-pack/slides-01-intro-syllabus-boolean.pdf` — PPT — prof deck 1; carries the **full course syllabus verbatim** (5 topic blocks). Header code reads **ECE 2105**, not ECE2102 — flagged.
- `[2026-09-11]` `2_K-MAP.pdf` → `.../exam-pack/slides-02-kmap.pdf` — PPT — deck 2, K-map minimization (MSP/MPS).
- `[2026-09-11]` `3_Adders.pdf` → `.../exam-pack/slides-03-adders.pdf` — PPT — deck 3, combinational logic + adders.
- `[2026-09-11]` `4_MUX_Demux.pdf` → `.../exam-pack/slides-04-mux-demux.pdf` — PPT — deck 4, multiplexer/demultiplexer.
- `[2026-09-11]` `5_Decoder_Encoder.pdf` → `.../exam-pack/slides-05-decoder-encoder.pdf` — PPT — deck 5, decoders/encoders.
- `[2026-09-11]` `6_Comparator_parity.pdf` → `.../exam-pack/slides-06-comparator-parity.pdf` — PPT — deck 6, magnitude comparator + parity.
- `[2026-09-11]` `7_Shifter_ALU.pdf` → `.../exam-pack/slides-07-shifter-alu.pdf` — PPT — deck 7, shift microoperations/barrel shifter + ALU.
- `[2026-09-11]` `8_Sequential_logic & flip flop.pdf` → `.../exam-pack/slides-08-sequential-logic-flipflops.pdf` — PPT — deck 8, sequential circuits + flip-flops.
- `[2026-09-11]` `Merged from 1_Digital Logic.ppt.pdf` → `.../exam-pack/slides-merged-01-05.pdf` — PPT — **partial merge of decks 1–5 only** (verified: no comparator/shifter/sequential content). Redundant with the individual decks; kept as a convenience copy, individual decks are canonical.
- `[2026-09-11]` `MTE PPR.pdf` → `.../exam-pack/PYQ-MTE-2025-09-25.pdf` — **PYQ** — MUJ Odd-Sem **Mid Term Exam, 25-Sep-2025**, Digital Electronics [ECE2102], 30 marks / 90 min, Sections A(3×2) / B(4×4) / C(1×8). **First real MUJ evidence in the whole batch** — resolves the MTE structure + MTE-vs-ETE scope question for this subject.
- `[2026-09-11]` `Practice questions set 1.png` → `.../exam-pack/practice-set-01-combinational.png` — practice set — 10 questions, all combinational (K-map w/ don't-cares → universal gates, MUX implementation, decoder implementation, parity generator, BCD→7-segment). Image, text-legible.

### Open question raised by this batch
- **Course code mismatch** — prof slide deck 1 header says `Digital Electronics ECE 2105`; the MTE
  paper and the KB/queue say `ECE2102`. Syllabus text matches the ECE2102 syllabus. Working
  assumption: stale code on a reused deck. `uncertain` — learner to confirm the code on their
  registration/handout.

- `[2026-09-12]` `3rd_sem_ECE2108_CPA_Course_Handout_Jan_2027.pdf` → `11-computer-architecture-and-processor/exam-pack/HANDOUT-ECE2108-course-handout.pdf` — **HANDOUT** — official MUJ ECE Course Hand-out, **Computer Architecture & Processor [ECE2108]**, L-T-P-C 3-0-0-3. **Triggered creation of a new subject folder** (`11-…`): ECE2108 was absent from the sem-3 registry, which was seeded from the 2023-onwards scheme PDF. Carries syllabus verbatim, 5 references, 5 COs, the assessment split (MTE 30 / CWS 30 / ETE 40) and a **36-lecture plan with the MTE divider explicitly printed after L19** — the richest scope evidence in the batch to date.
- `[2026-09-12]` `Unit 1. Register Transfer and Microoperations.pdf` → `.../exam-pack/slides-unit1-register-transfer-microoperations.pdf` — PPT — prof deck, Unit 1 (33 pp). Curated by Dr. Rohit Mathur. Arch-vs-organization, functional units, RTL, bus/memory transfers, arithmetic/logic/shift microoperations, ALSU. Slide footer dates read **8/6/2026** → real session is **Jul–Dec 2026**, not the handout's "July-Dec 2027".
- `[2026-09-12]` `Unit 2. Basic Computer Organization & Design.pdf` → `.../exam-pack/slides-unit2-basic-computer-organization-design.pdf` — PPT — prof deck, Unit 2 (48 pp). Mano's Basic Computer end-to-end: instruction codes, BC registers, common bus, instruction set, timing/control, instruction cycle, MRI, I/O & interrupt, complete computer description, design of BC + accumulator logic.
- `[2026-09-12]` `Unit 3. Parallel Processing & Pipelining.pdf` → `.../exam-pack/slides-unit3-parallel-processing-pipelining.pdf` — PPT — prof deck, Unit 3 (36 pp). Throughput, Flynn's taxonomy, SISD/SIMD/MISD/MIMD, shared-memory vs message-passing, pipeline speedup, instruction pipeline, the three hazard classes + cures.

### Open questions raised by this batch
- **ECE2108 is missing from the sem-3 scheme table** (`../README.md`), which was pulled from the
  *2023-onwards* curriculum PDF on 2026-06-16. The learner reports the reverse too — subjects listed
  there that they are **not** enrolled in. Working hypothesis: the learner's batch follows a **later
  scheme revision** than the one seeded. `uncertain` — needs the learner's own registration list or
  the current scheme PDF to reconcile. Folder numbered `11-` (append order), **not** a scheme position.
- **Session/year mismatch inside the handout itself** — header says `Session: July-Dec 2027`, filename
  says `Jan_2027`, slide footers say `8/6/2026`. Slide footers are machine-stamped and win: the live
  session is **Jul–Dec 2026**. Handout header treated as stale template text (`likely`).
- **No deck yet for L12–L15** (microprogrammed control, control memory, control unit design, program
  control) **or for anything post-MTE** (I/O organization, memory organization, 8086, RISC-V). Those
  units are researched **textbook + NPTEL-primary** per the protocol, not deck-driven.
- **No PYQ for this subject** — neither MTE nor ETE. Exam *structure* comes from the handout's marks
  table; question *forms* are `uncertain` until a paper arrives.

- `[2026-09-15]` `A1. ECE2108-CAP - Assignment 1 v2.pdf` → `11-computer-architecture-and-processor/exam-pack/ASSIGNMENT-A1-ECE2108-2026-08.pdf` — **ASSIGNMENT** (CWS) — Assignment 1, 20 Q, 200 marks, due 18-08-2026 extended to 24-08-2026; "one mark = 20 words". Covers U1 end-to-end + DE prerequisites (flip-flop, decoder, MUX, registers, shift register) + generations/types of computers + bus standards + RISC/CISC. **First professor-set question evidence for ECE2108.**
- `[2026-09-15]` `2. ECE2108 Assignment 2.pdf` → `.../exam-pack/ASSIGNMENT-A2-ECE2108-2026-09.pdf` — **ASSIGNMENT** (CWS) — Assignment 2, 15 Q, 150 marks, due 16-09-2026 16:30. Covers U2 (instruction format, bus control, CLA/ADD-indirect traces, 3-word fetch, JK control gates, PC control gates) + U4 (pipeline register table, k+n−1, speedup numerical, branch-handling hardware, FI-DA-FO-EX step). **12 of 15 items are verbatim Mano 3e end-of-chapter problems** (ch. 5 and ch. 9) — signals the professor draws exam-style items from Mano's exercises.

### Findings raised by this batch
- **ALSU select codes:** the professor's ALSU slide (deck 1 p. 32) uses Mano Table 4-8's ordering, which differs from the arithmetic-circuit table on deck 1 p. 25. The KB and study-pack v1 had used the p. 25 ordering for the ALSU — corrected 2026-09-15.
- **A2 Q5 `C₇T₃`** is not a BC signal name; most likely `D₇T₃`. `uncertain`.

- `[2026-09-24]` `WhatsApp Image 2026-09-23 at 11.46.47 AM.jpeg` → `11-computer-architecture-and-processor/exam-pack/PYQ-MTE-ECE2108-2026-09.jpeg` — **PYQ** — the learner's own **ECE2108 Odd-Sem MTE, Sept 2026** (photo), 30 marks / 1.5 h, A (2+2+3) / B (3×5) / C (1×8). **First ECE2108 exam paper.** 5 of 7 items trace to the assignments or the Mano problem next to one. No U3 question. Analysis: `exam-map.md` §4b. Contains the learner's name + reg. no. (private repo).
- `[2026-09-24]` `1.pptx` → `12-data-structures-and-algorithms/exam-pack/slides-01-cpp-overview.pptx` — PPT — header "Data Structure and Algorithms, **ECE/VDT 2104**". **Triggered creation of `12-data-structures-and-algorithms/`** (same precedent as ECE2108: in the learner's 2025-26 scheme, absent from the seeded 2023 scheme).
- `[2026-09-24]` `2.pptx` → `.../exam-pack/slides-02-cpp-basic-terms-operations.pptx` — PPT — C++ paradigm, C++ vs C abstractions.
- `[2026-09-24]` `3.pptx` → `.../exam-pack/slides-03-conditionals-loops-functions.pptx` — PPT — if/else, loops, functions + 6 beyond-class programs.
- `[2026-09-24]` `4.pptx` → `.../exam-pack/slides-04-class-objects-access-specifiers.pptx` — PPT — classes/objects/access specifiers + 5 programs.
- `[2026-09-24]` `5.pptx` → `.../exam-pack/slides-05-class-constructor-destructor.pptx` — PPT — constructors/destructors + 10 short-answer Qs.
- `[2026-09-24]` `6.pptx` → `.../exam-pack/slides-06-arrays.pptx` — PPT — linear arrays, memory representation, traversal, insert/delete.
- `[2026-09-24]` `7.pptx` → `.../exam-pack/slides-07-stack.pptx` — PPT — stack ADT, PUSH/POP algorithms, expression notations.
- `[2026-09-24]` `8.pptx` → `.../exam-pack/slides-08-queue-pointers.pptx` — PPT — queue, circular queue, pointers + 6 activity items.
- `[2026-09-24]` `9.pptx` → `.../exam-pack/slides-08-queue-pointers-COPY.pptx` — PPT — **duplicate of 8.pptx** (identical slide text, 27 slides, 101-byte size difference = metadata). Kept, not deleted. Safe to remove.
- `[2026-09-24]` `DSA Assignment.pdf` (arrived during this sort) → `12-data-structures-and-algorithms/exam-pack/ASSIGNMENT-A1-ECE2104-2026-08.pdf` — **ASSIGNMENT** (CWS) — Assignment 1, 50 marks, due 27-08-2026, 23 Q (A 9×1 / B 5×2 / C 5×3 / D 4×4). Covers **linked lists**, which no deck covers.

### Open questions raised by this batch
- **ECE2104 has no hand-out yet**, so no syllabus, prescribed textbook, marks split or MTE/ETE boundary. Decks cite Kanetkar, *Data Structures Through C++* (BPB 2023), and Shukla (Wiley). Neither is confirmed as the prescribed text.
- **ECE2104 is registered but not researched.** Research waits on the learner confirming the batch re-map (`../research-engine/research-queue.md`).
- **The MTE window has passed** for at least ECE2108 (sat on or before 2026-09-23). Recorded in `../research-engine/exam-calendar.md`.
- `[2026-09-24]` `Course Handout ECE2104VDT2104_26.pdf` → `12-data-structures-and-algorithms/exam-pack/HANDOUT-ECE2104-course-handout.pdf` — **HANDOUT** — MTE 30 / CWS 30 / ETE 40. Textbook [1] = Kanetkar. **MTE divider printed after L16 (Recursion).** Closes the "no hand-out" open question above. (The learner mentioned two uploads; only this one was in the inbox.)

- `[2026-09-25]` `_unsorted/Adobe Scan 12 Sept 2026.pdf` → `13-circuits-and-systems/exam-pack/NOTES-handwritten-2026-09.pdf` — **NOTES** (learner's own handwriting, 23 pp., titled "Circuits & Systems"). **Triggered creation of `13-circuits-and-systems/`** for **ECE2107** (2025-26 scheme; same precedent as 11 and 12). Scanned PDF with no text layer: rendered to images with PyMuPDF and read visually. Typed + verified transcription: `.../exam-pack/NOTES-class-notes-transcribed.md` (5 errors, 3 gaps flagged). Content overlaps `06-circuits-and-network-theory/` (ECE2120, old scheme, `stage-1✓`).
- `[2026-09-25]` Correction to the entry above: after a high-zoom re-read + circuit simulation, the "5 errors" are revised to **4 pen/unit slips + 1 wording point + 1 question to clarify**. None of the teacher's methods is wrong. Details: `13-circuits-and-systems/progress-log.md`.

- `[2026-09-25]` **17 files in `_unsorted/`, all Engineering Economics (MEE2003)** → **new `14-engineering-economics/exam-pack/`**. MEE2003 is the "Principles of Management / Engineering Economics" slot of the learner's 2025-26 scheme (same precedent as 11, 12, 13). **13 filed:** hand-out (`HANDOUT-MEE2003-course-handout-2026.pdf`, MTE 30 / CWS 30 / ETE 40, MTE after L24) · 10 decks, renamed `slides-L01…` to `slides-L14-19…` · `PRACTICE-L13-EOQ-questions.docx` · `NOTES-L14-19-handwritten-scan.pdf` (scanned notebook, no text layer, read visually). **4 deleted as duplicates, at the learner's request "remove duplicates".** Each one's text is a strict subset of a newer kept file: `Estimation and its types_L10-12.pdf` (older L10-12), `EOQ_L13.ppt` (older L13), `Engg. Economics_Lecture_Payback.pptx` (older L14-19), and `Engg. Economics_Lecture_13_EOQ practice Ques.docx` (the same sheet minus the ROP line). Evidence: `14-engineering-economics/progress-log.md`. **No assignment and no PYQ** in this drop.

- `[2026-09-25]` `_unsorted/33652e6a-….jpg` → `13-circuits-and-systems/exam-pack/SYLLABUS-MTE-2026-09.jpg` — **SYLLABUS** (professor's handwritten MTE syllabus, dated 10/9/26, in the learner's notebook). `_unsorted/WhatsApp Unknown 2026-09-25 at 4.26.41 AM.zip` → unzipped to `13-circuits-and-systems/exam-pack/NOTES-set2-2026-09/p01–p22.jpeg` (+ `MANIFEST.md` mapping original names) — **NOTES** set 2, same lectures as set 1 with more content; zip removed after extraction. Used to extend the study pack (see `13-circuits-and-systems/progress-log.md`).

- `[2026-10-05]` `_unsorted/Screenshot 2026-10-05 180237.png` → `03-electronic-devices-1/exam-pack/TIP-JFET-parameters-8marks-2026-10-05.md` — **EXAM TIP** (WhatsApp screenshot from a classmate, 4:40 pm): photo of the professor's slide "Characteristics parameters of JFET" (g_m, r_d, g_d, μ, each with its held-constant variable), captioned "Yelo 8 marks" (Hindi for "here, 8 marks"). **First professor-side evidence for Electronic Devices.** It is a classmate relaying a hint, not a paper, so the 8-mark claim is `likely`. Saved as a text transcription of the slide only. The screenshot was dropped because it showed the sender's personal details.

- `[2026-10-31]` `_unsorted/ECE-VDT2130-Lab  Manual.pdf` → `08-electronic-devices-lab-1/exam-pack/MANUAL-ECE2130-ED-lab-2025-26.pdf` — **LAB MANUAL** — Electronic Devices Lab-I, session 2025-26, 39 pp.: Exp 0 (instruments) + Exp 1–12 + one additional experiment (two-stage RC-coupled amplifier) + a design problem. Delivery mode per experiment: hands-on (0, 1, 3, 6, 7) or LTspice/Virtual Lab (2, 4, 5, 8–12). Assessment: viva-voce + ETE. Defines the lab's scope.
- `[2026-10-31]` `_unsorted/ECE2131_DE_Lab_Manual_III_Sem_2025 (1).pdf` → `09-digital-electronics-lab/exam-pack/MANUAL-ECE2131-DE-lab-2025.pdf` — **LAB MANUAL** — Digital Electronics Lab, 55 pp.: 14 experiments on the IC trainer kit (74-series TTL). Marks: 100 = internal 60 + external 40, 3-hour exam. Defines the lab's scope.

- `[2026-11-13]` `_unsorted/file_17265317748jBDU.pdf` → `13-circuits-and-systems/books/Alexander-Sadiku-Fundamentals-of-Electric-Circuits-5e.pdf` — **TEXTBOOK** (Alexander & Sadiku, 5e). `_unsorted/circuit-theory-and-networks-fourth-edition-wbut-2014-9789339214265-9339214269_compress.pdf` → `13-circuits-and-systems/books/Ghosh-Chakraborty-Circuit-Theory-and-Networks-4e-WBUT-2014.pdf` — **TEXTBOOK** (Ghosh & Chakraborty, McGraw Hill). Both had sat in `_unsorted/` since the 2026-10-17 theorems assignment; moved at the learner's request. `_unsorted/` is now empty.

- `[2026-11-13]` **22 files in `_unsorted/`, all Electronic Devices** → `03-electronic-devices-1/exam-pack/`. **21 filed**, renamed `slides-U<unit>-[L<n>-]<topic>` / `NUMERICALS-…` so they list in syllabus order. Full index with slide counts and coverage: `03-electronic-devices-1/exam-pack/README.md`. Original → new:
  `Introduction to Semiconductor Materials.pptx` → `slides-U1-U2-semiconductor-physics-to-pn-junction.pptx` · `8-Application of diode.pptx` → `slides-U2-L08-diode-load-line-and-series-parallel.pptx` · `9-Application of diode-2.pptx` → `slides-U2-L09-diode-rectifiers.pptx` · `10-Application of diode-33.pptx` → `slides-U2-L10-diode-clippers-clampers-multipliers.pptx` · `LED, TUNNEL, PHOTO.pptx` → `slides-U2-special-diodes-LED-tunnel-photodiode.pptx` · `jfet.pptx` → `slides-U3-jfet.pptx` · `jfet numericals.pdf` → `NUMERICALS-U3-U4-jfet-dmosfet-emosfet-solved.pdf` · `mosfet.pptx` → `slides-U4-mosfet-types-and-characteristics.pptx` · `Mosfet biasing and digital circuit.pptx` → `slides-U4-mosfet-biasing-and-digital-circuits.pptx` · `04-Logic_Design.pdf` → `slides-U4-logic-design-with-mosfets-WSU.pdf` · `finfet.pptx` → `slides-U4-finfet-structure-vs-mosfet.pptx` · `finfet-1.pptx` → `slides-U4-finfet-types-and-fabrication.pptx` · `Lecture 20.pptx` → `slides-U5-L20-bjt-construction.pptx` · `Lecture 21.pptx` → `slides-U5-L21-bjt-operation.pptx` · `Lecture 22.pptx` → `slides-U5-L22-common-base.pptx` · `Lecture 23 - 25.pptx` → `slides-U5-L23-25-common-emitter-and-load-line.pptx` · `Lecture 26 - 27.pptx` → `slides-U5-L26-27-biasing-stability-h-parameters.pptx` · `Multi-Stage-Amplifier-l-1.pptx` → `slides-U5-multistage-amplifier-and-darlington.pptx` · `hpara numerical.pdf` → `NUMERICALS-U5-h-parameter-book-pp131-145.pdf` · `feedback.pptx` → `slides-U6-feedback-amplifiers.pptx` · `oscillator.ppt` → `slides-U7-oscillators-RC-LC.ppt` · `crystal.pptx` → `slides-U7-crystal-oscillators.pptx`.
  **1 deleted as a duplicate:** `jfet numericals (1).pdf` (same MD5 as `jfet numericals.pdf`). The other files were compared by text overlap: max 30%, the CB/CE decks sharing a template, so no other duplicates. Scans and the image-only crystal deck were read visually. **Finding:** the syllabus slide is **ECE2106 Electronic Devices & Circuits**, which adds U6 Feedback + U7 Oscillators to the ECE2101 KB scope. Logged in `03-…/progress-log.md`, `course-info.md`, `knowledge-base/exam-map.md` (evidence block) and `../research-engine/research-queue.md`. **No PYQ and no hand-out in this drop.** `_unsorted/` is empty.

- `[2026-11-13]` **Second drop, 6 files, mixed subjects.** **4 filed:**
  `WhatsApp Image 2026-11-12 at 3.53.24 PM.jpeg` → `01-statistics-and-probability/exam-pack/BLUEPRINT-MAS2001-July-Nov-2026.jpeg` (+ `.md` transcription) — **BLUEPRINT**: official MAS2001 question blueprint, 80 marks, 5 rows × Parts A–D. **First exam evidence for `01`**; its `exam-map.md` was rewritten from it. No personal details in the image, so it was kept. ·
  `8086 Microprocessor - Architecture, Addressing Modes and Instructions.pdf` → `11-computer-architecture-and-processor/exam-pack/slides-unit7-8086-architecture-addressing-modes-instructions.pdf` — **PPT** (85 pp., image-only) ·
  `8086 Microprocessor - Assembler Directive and Programming.pdf` → `11-…/exam-pack/slides-unit7-8086-assembler-directives-and-programming.pdf` — **PPT** (36 pp.). These two fill `11`'s top missing item (8086 = U7, ETE). ·
  `Complete_DSA_Practice_Question_Booklet.pdf` → `12-data-structures-and-algorithms/exam-pack/PRACTICE-DSA-question-booklet.pdf` — **PRACTICE** (26 pp.).
  **2 deleted as duplicates of files filed earlier today:** `crystal.pptx` (same MD5 as `03-…/slides-U7-crystal-oscillators.pptx`) and `Mosfet biasing and digital circuit.pptx` (same text as `03-…/slides-U4-mosfet-biasing-and-digital-circuits.pptx`; 6 of 21 images differ, but only as re-renders of the same equations, checked side by side). `_unsorted/` is empty.

- `[2026-11-13]` `_unsorted/OneDrive_1_11-13-2026.zip` (9 files, all Digital Electronics), unzipped and the zip removed. **8 filed** → `04-digital-electronics/exam-pack/`:
  `9_Register.pdf` → `slides-09-registers-shift-registers.pdf` · `10_Counters.pdf` → `slides-10-counters.pdf` · `11_FSM.pdf` → `slides-11-fsm-sequential-circuit-design.pdf` · `12_State_Reduction.pdf` → `slides-12-state-reduction.pdf` · `13_ASM.pdf` → `slides-13-asm-charts.pdf` · `14_Logic_family.pdf` → `slides-14-logic-families.pdf` · `15_PLDs.pdf` → `slides-15-plds.pdf` · `Practice questions set 2.png` → `practice-set-02-flipflops-counters.png` (PRACTICE).
  **1 dropped:** `MTE PPR.pdf`, same MD5 as the filed `PYQ-MTE-2025-09-25.pdf`. **Also removed:** `slides-merged-01-05.pdf` (filed 2026-09-11 as a convenience copy), identical to decks 01–05 on all 232 pages, deleted under the learner's "exact same page for page" rule. Index: `04-…/exam-pack/README.md`. `_unsorted/` is empty.

- `[2026-11-15]` **10 files, all MAS2001 Statistics & Probability** → `01-statistics-and-probability/`. Original → new:
  `mte_qp_MAS2001-Statistics and Probability.pdf` → `exam-pack/PYQ-MTE-2026-question-paper.pdf` (PYQ, 30 marks) ·
  `MAS2001-MTE Solution and Marking Scheme.pdf` → `exam-pack/PYQ-MTE-2026-solution-and-marking-scheme.pdf` (handwritten key, read visually) ·
  `MAS2001-Assignment 1 (1).pdf` → `exam-pack/ASSIGNMENT-1-random-variables-chebyshev.pdf` · `Assignment 2_MAS2001-2.pdf` → `exam-pack/ASSIGNMENT-2-distributions.pdf` ·
  `Assignment 4_MAS2001.pdf` → `exam-pack/ASSIGNMENT-4-CI-and-hypothesis-errors.pdf` · `Assignment -5 MAS2001.pdf` → `exam-pack/ASSIGNMENT-5-t-F-chisq-ANOVA.pdf` ·
  `LMS -Standard Error & Central Limit Theorem.pdf` → `exam-pack/slides-LMS-standard-error-and-CLT.pdf` · `LMS -MLE Bayesian (1).pdf` → `exam-pack/slides-LMS-MLE-and-Bayesian.pdf` ·
  `ppt 8_LMS_Hypothesis _o.pptx` → `exam-pack/slides-08-hypothesis-testing.pptx` ·
  `Fundamentals-of-Mathematical-Statistics_Gupta-Kapoor.pdf` → `books/Gupta-Kapoor-Fundamentals-of-Mathematical-Statistics.pdf` (textbook, 1303 pp.).
  No duplicates. `_unsorted/` is empty.

- `[2026-11-25]` **8 files.** **3 → `11-computer-architecture-and-processor/exam-pack/`** (PPT, ECE2108 "Unit 6 8086"):
  `Unit 6 - 8086 Microprocessor - Part 1.pdf` → `slides-U6-8086-part1-intro-architecture-addressing-modes.pdf` (87 pp.) ·
  `… Part 2.pdf` → `slides-U6-8086-part2-instruction-set-programming.pdf` (46 pp.) ·
  `… Part 3.pdf` → `slides-U6-8086-part3-pins-min-max-mode-memory-interfacing.pdf` (34 pp.). Not duplicates of the 2026-11-13 8086 decks (different deck / 172 of 1048 words shared); all kept.
  **5 → `03-electronic-devices-1/exam-pack/`** (ASSIGNMENTS; logged as moved on 2026-11-24 but had stayed in `_unsorted/`):
  `ASSGN1-EDC.pdf` → `ASSIGNMENT-1.pdf` · `ASSIGN2-EDC.pdf` → `ASSIGNMENT-2.pdf` · `ASSIGNMENT4EDC.pdf` → `ASSIGNMENT-4.pdf` ·
  `SPECIAL ASSIGNMENT-I.odt` → `SPECIAL-ASSIGNMENT-I.odt` · `special assignment-ii.docx` → `SPECIAL-ASSIGNMENT-II-is-A4.docx`.
  No duplicates by MD5. `_unsorted/` is empty.

- `[2026-11-25]` **2 files, both ECE2108** → `11-computer-architecture-and-processor/exam-pack/`: `3. ECE2108 Assignment 3.pdf` → `ASSIGNMENT-A3-ECE2108-2026-10.pdf` (ASSIGNMENT, 10 Q / 100 marks; 8086 + memory interfacing) · `4. ECE2108 Spl. Practice Assignment.pdf` → `ASSIGNMENT-SPL-PRACTICE-ECE2108-2026-11.pdf` (ASSIGNMENT, 20 Q / 50 marks). No duplicates. `_unsorted/` is empty.

- `[2026-11-27]` **2 files, neither exam material.** `instcV2.md` → `11-computer-architecture-and-processor/chat-pack/instructions-chat-v2.md` (CAP chat file v2; v1 kept) ·
  `dsa_generator_prompt.md` → `12-data-structures-and-algorithms/chat-pack/BRIEF.md` (task brief for the DSA chat file). `_unsorted/` is empty.

- `[2026-11-27]` **Learner upload, 24 files.** 17 exact duplicates (MD5) deleted: decks `1.pptx`–`9.pptx` + `(1)` copies (= DSA `slides-01…08`), `4. ECE2108 Spl. Practice Assignment.pdf` (= CAP exam-pack), `Assignment 4_MAS2001.pdf`, `Assignment -5 MAS2001.pdf` (= Stats exam-pack).
  **6 → `12-data-structures-and-algorithms/exam-pack/`:** `DSA-CPP_ETE_Sem-4_2024-25.pdf` → `PYQ-ETE-2025-AprMay-ECE2240.pdf` · `DSA-CPP_ETE_Sem-4_2025-26(with Solns).pdf` → `PYQ-ETE-2026-JanMay-ECE2240-with-solutions.pdf` ·
  `DSA-CPP_MTE_Sem-4_2023-24.pdf` → `PYQ-MTE-2024-Mar-EC2240.pdf` · `DSA_Assignment.pdf` → `ASSIGNMENT-DSA-50Q-question-set.pdf` · `Assignment 2.docx` → `ASSIGNMENT-A2-ECE2104-2026-10-queue-simulations.docx` ·
  `Data Structure II.pptx` → `slides-09-data-structure-II-trees-sorting-graphs.pptx`. Also removed the old `slides-08-queue-pointers-COPY.pptx` (copy of deck 8).
  **1 → `14-engineering-economics/exam-pack/`:** `Assignment 3.pdf` → `ASSIGNMENT-A3-MEE2003-2026-10.pdf`. Chat-file templates moved to root `chat-pack-template/`. `_inbox/` is empty.

- `[2026-11-30]` **2 files.** `WhatsApp Image 2026-11-29 at 10.56.37 AM.jpeg` → `13-circuits-and-systems/exam-pack/SYLLABUS-ETE-2026-12.jpeg` (ECE2107 ETE syllabus, 6 units) ·
  `chat-file-template.md` → root `chat-pack-template/TEMPLATE.md` (now the only chat-file template; the older generator prompt + CAP reference moved to `chat-pack-template/_superseded/`). `_inbox/` is empty.
- [2026-12-04] CAP: Nov-2026 ETE (2 photos) → 11-…/exam-pack/PYQ-ETE-ECE2108-2026-11-p1/p2.jpg + .md transcription (candidate details omitted); CAP_EndTerm_Solutions.pdf → exam-pack/SOLUTION-ETE-ECE2108-2026-11.pdf
