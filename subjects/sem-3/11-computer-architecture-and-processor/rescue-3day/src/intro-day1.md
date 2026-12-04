## How to use these three PDFs

You have 3 days, about 4–5 hours a day. Each day is one PDF. Every topic is taught and then tested straight away with real exam questions. You only know a topic when you can solve its questions on paper with the book closed.

| Day | Topics | Exam marks they cover (Nov 2026 paper) |
|---|---|---|
| **1** | The trunk · registers · buses · microoperations · hardware for register transfers · flip-flop control (excitation table) · the Basic Computer · control signals | A2, A3 (6) · B1, B2 (16) · C1 (8) = **30 of 80** |
| **2** | 8086: architecture, registers, flags (PSW), addressing modes · instructions and programs · memory interfacing | A1, A4, A5, A6 (14) · B4 (8) · C2 (8) · D1 (12) = **42 of 80** |
| **3** | I/O organization · memory and cache · pipelining · microprogrammed control · **full 3-hour unseen test** | B3 (8) + the I/O and memory questions of older papers |

**The routine for every topic**

1. Read "From Digital Electronics" and "Words you need". Most of this course is DE parts under new names.
2. Read the **Method** box. This professor marks the *method*: a correct answer written a different way loses marks. Write your answers the way the solutions in this PDF write them.
3. **Worked example**: cover the solution, try it on paper, then read the solution line by line.
4. **Test yourself**: solve every "must do" question on paper, book closed. Then check with the answers at the back of the PDF, step by step.
5. Every question you got wrong goes on a **misses list**. Redo each miss from the solution, then again from memory before you sleep.
6. "Extra practice" questions are the same types from the textbook. Do them if you have time.

Day 2 and Day 3 start with a **closed-book opening test** on the previous day. Don't skip it: it shows you what you've actually kept. Day 3 ends with a full 3-hour paper under exam conditions.

**The exam:** 3 hours, 80 marks, **no calculator**. Section A: 6 short questions (20 marks). Section B: 4 × 8. Section C: 2 × 8. Section D: 12 marks, **always 8086 memory interfacing**.

:::key The one rule from the professor
Questions that give conditional statements for a flip-flop at different timing signals (like `xT₃: F ← 1`, `yT₁: F ← 0`) are solved **starting from the excitation table of the flip-flop named in the question**. Marks are cut if you don't start there. Day 1 teaches exactly this.
:::

<div style="page-break-before:always"></div>

## The trunk — one sentence the whole course hangs on

:::key
A computer is **registers and memory joined by a bus**. A **control unit** runs every instruction as a sequence of **register transfers**, one clock step at a time.
:::

- **Day 1** is the trunk itself: the registers, the bus that joins them, the operations done on them (microoperations), the control signals that decide *which* transfer happens at *which* clock step, and the Basic Computer that puts it all together.
- **Day 2** is one real processor built on the same trunk: the **8086**. It has its own registers, flags, addressing modes and programs, and it connects to memory chips through a decoder.
- **Day 3** is what sits around the trunk: how the processor talks to devices (I/O), how memory is organized (cache), and how instructions overlap to run faster (pipelining).

## From Digital Electronics to this course

| DE part you know | What it becomes here | Questions it unlocks |
|---|---|---|
| Register = flip-flops sharing a clock, with a **load** input | AC, PC, AR, IR, DR, R1, R2; the notation `R2 ← R1` | A3, B1, B2 |
| Multiplexer (MUX) | A **bus**: n-bit registers, k of them → n MUXes of size k × 1 | Section A counts, B1 |
| Tri-state buffer + decoder | A **bus with three-state buffers**; the decoder picks which register drives it | B1 |
| Binary adder, 2's complement, adder–subtractor | **Arithmetic microoperations**, overflow | A, B, C |
| AND/OR/XOR on bits | **Logic microoperations** (selective set / complement / clear, mask) | A, C |
| Shift register | **Shift microoperations** (logical, circular, arithmetic) | A |
| Flip-flop excitation tables (SR, D, JK, T) | **Flip-flop control** from conditional statements | **C1 (8 marks)** |
| Counter + decoder | **Sequence counter → timing signals T₀ … T₁₅** | B, C |
| Sum-of-products logic | **Control gates**: each control signal = OR of (decoded opcode · timing signal) terms | B |
| ROM/RAM, n address lines → 2ⁿ words | **Memory chips, chip counts, 8086 memory interfacing** | A, **D (12 marks)** |
