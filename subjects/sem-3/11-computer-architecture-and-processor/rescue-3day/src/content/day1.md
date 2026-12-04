# Day 1 — The trunk: registers, buses, control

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

<div style="page-break-before:always"></div>

## D1-T1 The trunk: what a computer is

:::note From Digital Electronics — what you already know
Every register here is a DE register: D flip-flops sharing a clock, with LD (parallel load), INR (counter enable) and CLR (synchronous clear) — PC, AR, DR, AC, TR are "binary counters with parallel load", IR and OUTR are plain load registers. SC is a 4-bit counter + 4 × 16 decoder; E, I, S, R, IEN, FGI, FGO are single flip-flops.
:::

### Words you need

- **Digital computer** — a digital system that performs various computational tasks; "digital" means the information is represented by variables that take a limited number of discrete values (in practice two: binary). <span class="src">[ Mano §1-1]</span>
- **Computer architecture** — concerned with the structure and behaviour of the computer as seen by the user: information formats, instruction set, techniques for addressing memory. Describes *what* the computer does; deals with functional behaviour; high-level design; comes first; also called instruction set architecture; comprises instruction sets, registers, data types, addressing modes. <span class="src">[ Mano §1-1; deck unit1 p.5–6]</span>
- **Computer organization** — concerned with the way the hardware components operate and are connected together to form the computer system. Describes *how* it does it; deals with structural relationship; low-level design; comes after the architecture; frequently called microarchitecture; consists of physical units such as circuit designs, peripherals, adders. <span class="src">[ Mano §1-1; deck unit1 p.5–6]</span>
- **Microarchitecture** — the organization that implements a given architecture (the deck: "Computer Organization is frequently called as micro architecture"). <span class="src">[ deck unit1 p.6]</span>
- **Microoperation** — an elementary operation performed on the data stored in registers (shift, load, clear, increment …), executed in one clock pulse. Four types: register transfer, arithmetic, logic, shift. <span class="src">[ deck unit1 p.11, p.22; Mano §4-1]</span>
- **Register transfer language (RTL)** — a symbolic notation used to describe the microoperation transfers among registers; a tool for describing the internal organization of digital computers and for design. <span class="src">[ deck unit1 p.13; Mano §4-1]</span>
- **Instruction (instruction code)** — a group of bits that instruct the computer to perform a specific operation; divided into an operation code (opcode) and an address/operand part. <span class="src">[ Mano §5-1; deck unit2 p.8–9]</span>
- **Program** — a sequence of (machine) instructions; instructions and needed data are stored in memory. <span class="src">[ deck unit2 p.8; Mano §1-1]</span>
- **Stored program concept** — the ability to store and execute instructions; the most important property of a general-purpose computer. <span class="src">[ Mano §5-1]</span>
- **Functional units** — a computer has 5 functionally independent main parts: input, memory, arithmetic & logic (ALU), output, control. Processor = ALU + control. <span class="src">[ deck unit1 p.8–10]</span>
- **Register** — a group of flip-flops, each holding one bit, with a common clock; bits numbered 0 (right) to n − 1 (left). <span class="src">[ Mano §4-2]</span>
- **Basic Computer** — Mano's model processor: memory 4096 × 16 (12-bit address, 16-bit word), registers below, one 16-bit common bus. <span class="src">[ deck unit2 p.7; Mano §5-2]</span>
- **Basic Computer registers** (Mano Table 5-1 = deck unit2 p.13):

| Register | Bits | Name | Function |
|---|---|---|---|
| DR | 16 | Data register | holds memory operand |
| AR | 12 | Address register | holds address for memory |
| AC | 16 | Accumulator | processor register |
| IR | 16 | Instruction register | holds instruction code |
| PC | 12 | Program counter | holds address of (next) instruction |
| TR | 16 | Temporary register | holds temporary data |
| INPR | 8 | Input register | holds input character |
| OUTR | 8 | Output register | holds output character |

  <span class="src">[ Mano Table 5-1; deck unit2 p.13]</span>

- **AR and PC are 12 bits** because 4096 = 2¹² words need a 12-bit address. <span class="src">[ Mano §5-2; deck unit2 p.11]</span>
- **SC** — 4-bit sequence counter; counts 0–15, decoded by a 4 × 16 decoder into timing signals T0–T15; can be incremented or cleared synchronously (e.g. D3T4: SC ← 0). <span class="src">[ Mano §5-4; deck unit2 p.21–22]</span>
- **E** — 1-bit flip-flop, extended AC bit: receives the end carry-out of an addition in AC. <span class="src">[ Mano §5-2]</span>
- **I** — 1-bit flip-flop that receives bit 15 of IR (the indirect bit: 0 direct, 1 indirect) at T2. <span class="src">[ Mano §5-4, §5-5; deck unit2 p.9, p.24]</span>
- **S** — start-stop flip-flop; HLT clears it and stops SC from counting. <span class="src">[ Mano §5-5 (Table 5-3); deck unit2 p.26]</span>
- **R** — interrupt flip-flop; set to 1 if IEN = 1 and FGI or FGO = 1 while not in T0, T1, T2. <span class="src">[ Mano §5-7; deck unit2 p.36–37]</span>
- **IEN** — 1-bit interrupt enable flip-flop; ION sets it (computer can be interrupted), IOF clears it (flags cannot interrupt). <span class="src">[ Mano §5-7; deck unit2 p.31, p.35]</span>
- **FGI** — 1-bit input flag (control flip-flop): set to 1 when new information is available in the input device (INPR), cleared to 0 when the computer accepts it. <span class="src">[ Mano §5-7; deck unit2 p.31]</span>
- **FGO** — 1-bit output flag: initially 1; cleared to 0 when the computer loads OUTR; set to 1 by the output device when it has finished printing. <span class="src">[ Mano §5-7; deck unit2 p.31]</span>
- The flags "are needed to synchronize the timing difference between I/O device and the computer". <span class="src">[ deck unit2 p.31]</span>
- Status flip-flops of the Basic Computer: I, S, E, R, IEN, FGI, FGO. <span class="src">[ deck unit2 p.42]</span>
- **Single-bus CPU registers** (notation of the past papers' control-sequence questions): **PC** — address of next instruction; **IR** — holds the fetched instruction; **MAR** — memory address register, its output drives the memory address lines (`R1out, MARin, Read`); **MDR** — memory data register, holds the word read from or written to memory, connects to both the bus and the memory data lines (`MDRinE`, `MDRout`); **Y** — holds one ALU operand while the other comes from the bus (`Yin`, `SelectY`); **Z** — holds the ALU result until it is placed on the bus (`Zin`, `Zout`); **TEMP** — temporary register for intermediate data. <span class="src">[ chat-pack §1 B2, §7 make-up B2 (register list + signal names); TEMP role not shown in any source sequence — see report]</span>
- **von Neumann architecture** — one memory for program and data, one shared bus; fetch and data access take turns (von Neumann bottleneck); features: stored-program concept, sequential execution, CPU + memory + I/O. **Harvard** — separate program and data memories and buses, so fetch and data access happen together. <span class="src">[ chat-pack §6 Q6, SPL Q1; syllabus topic deck unit1 p.2]</span>
- **CISC** (Mano): large number of instructions (100–250), some specialised and rarely used, many addressing modes (5–20), variable-length formats, instructions that manipulate operands in memory. **RISC** (Mano): relatively few instructions, few addressing modes, memory access limited to load and store, all operations within CPU registers, fixed-length easily decoded format, single-cycle execution, hardwired rather than microprogrammed control. <span class="src">[ Mano §8-8]</span>

:::key Method — write it this way in the exam
1. "Define X": write the source sentence (Mano/deck), then one example. <span class="src">[ Mano §1-1; deck unit1 p.5]</span>
2. "Compare X and Y": a two-column table, one property per row, same property on both sides. <span class="src">[ deck unit1 p.6 (table layout)]</span>
3. "How do the registers interact" (Basic Computer): every register output goes onto the 16-bit common bus through its select code S2S1S0; the bus feeds every register input; the register whose LD = 1 takes the bus value at the clock edge; memory address always comes from AR; AC's inputs come only from the adder and logic circuit (inputs AC, DR, INPR). <span class="src">[ Mano §5-2; deck unit2 p.15–16]</span>
4. Trace an instruction one timing signal at a time: write the RTL statement, then which register is put on the bus (S2S1S0), which LD/INR/CLR is active, memory read/write. <span class="src">[ Mano §5-5; deck unit2 p.24]</span>
:::

### Worked example

Cover the solution. Try it on paper first (even a wrong attempt helps), then read the solution line by line.

:::q D1-T1-01 · 8 marks · twin of deck unit2 p.13 + p.24 example
List the registers of the basic computer with their size and function. Explain how they are connected, and trace the fetch phase of an instruction register by register. Take PC = 3AF and M[3AF] = 932E.
:::

**Solution**

Registers (memory 4096 × 16, so an address needs 12 bits):

| Register | Bits | Name | Function |
|---|---|---|---|
| DR | 16 | Data register | holds memory operand |
| AR | 12 | Address register | holds address for memory |
| AC | 16 | Accumulator | processor register |
| IR | 16 | Instruction register | holds instruction code |
| PC | 12 | Program counter | holds address of instruction |
| TR | 16 | Temporary register | holds temporary data |
| INPR | 8 | Input register | holds input character |
| OUTR | 8 | Output register | holds output character |

Flip-flops: I (indirect bit), E (carry of AC), S (start-stop), R (interrupt), IEN (interrupt enable), FGI (input flag), FGO (output flag). SC = 4-bit sequence counter → T0–T15.

[[fig:fig-common-bus|Basic computer registers connected to a 16-bit common bus (Mano Fig. 5-4)]]

Connection:

- The outputs of AR(1), PC(2), DR(3), AC(4), IR(5), TR(6) and memory(7) go to the bus; S2S1S0 selects which one is on the bus.
- The bus goes to the inputs of all registers and the memory data input; the register whose LD = 1 loads it at the next clock transition.
- Memory address comes only from AR. AC is loaded only from the adder and logic circuit (inputs AC, DR, INPR); its carry goes to E.
- AR, PC (12-bit) put 0s on the 4 high bus lines; INPR/OUTR use the low 8 lines.

Fetch (PC = 3AF, M[3AF] = 932E):

| Timing | RTL | Bus (S2S1S0) | Control | After the clock edge |
|---|---|---|---|---|
| T0 | AR ← PC | PC = 010 | LD(AR) | AR = 3AF |
| T1 | IR ← M[AR], PC ← PC + 1 | memory = 111 | Read, LD(IR), INR(PC) | IR = 932E, PC = 3B0 |
| T2 | D0…D7 ← decode IR(12–14), AR ← IR(0–11), I ← IR(15) | IR = 101 | LD(AR) | AR = 32E, I = 1, D1 = 1 (opcode 001) |

932E = 1001 0011 0010 1110 → I = 1, opcode = 001, address = 32E.

[[fig:fig-fetch-bus|Fetch: T0 and T1 drive the bus select, Read, LD and INR]]

### Test yourself — real exam / assignment questions (must do)

On paper, book closed. Answers at the back of this PDF.

:::q Test D1-T1-02 · 12 marks · A1 Q1
Define: (i) Digital computer (ii) Computer architecture (iii) Computer organization (iv) Microarchitecture (v) Microoperations (vi) Register transfer language.
:::

:::q Test D1-T1-03 · 4 marks · A1 Q2
What distinguishes computer organization from computer architecture?
:::

:::q Test D1-T1-04 · 10 marks · A1 Q4
List the various elements that constitute a computer. Explain the roles and responsibility of each element.
:::

:::q Test D1-T1-05 · 10 marks · A1 Q6
Describe the features of the von Neumann architecture. Compare and contrast von Neumann and Harvard architecture.
:::

:::q Test D1-T1-06 · 10 marks · A1 Q20
Write short notes on (i) RISC architecture and (ii) CISC architecture.
:::

:::q Test D1-T1-07 · 10 marks · A1 Q3
Briefly explain the different generations of computers. Tabulate the significant technological contributions and human contributors of each generation.
:::

:::q Test D1-T1-08 · 2 marks · ETE-2026-05 A1
The first electronic computer was (a) Difference Engine (b) EDVAC (c) EDSAC (d) ENIAC
:::

:::q Test D1-T1-09 · 10 marks · A1 Q5
In how many ways are computers divided? Distinguish between each type of computers.
:::

:::q Test D1-T1-10 · 5 marks · SPL Q1–Q5
(1) The basic architecture of a digital computer is based on which model? (2) What are the three main units of a digital computer? (3) What is meant by "word length"? (4) What is a mnemonic? (5) What is meant by instruction?
:::

:::q Test D1-T1-11 · 4 marks · SPL Q11
Differentiate between a compiler and an interpreter.
:::

### Extra practice — same question types from the textbook (do if time allows)

:::q Extra D1-T1-12 · 4 marks · twin of ETE-2026-05 B2 (register part)
In a single-bus processor, state the role of MAR, MDR, PC, IR, Y, Z and TEMP. Which of them take part in the fetch of an instruction?
:::

:::q Extra D1-T1-13 · 4 marks · twin of deck unit2 p.31 + p.42
State the size and function of SC, E, I, S, R, IEN, FGI and FGO in the basic computer.
:::

<div style="page-break-before:always"></div>

## D1-T2 Register transfer and buses

:::note From Digital Electronics — what you already know
A register with Load is DE's "register with parallel load" (each D flip-flop fed by a 2 × 1 MUX: Load = 1 → new input, Load = 0 → own output). A MUX bus is just n DE multiplexers sharing select lines; a tri-state bus is DE's three-state buffer + a decoder (one-hot output, so only one buffer drives). Memory read/write is DE's RAM with address lines from AR.
:::

### Words you need

- **Register transfer** — copying the content of one register into another: R2 ← R1. The source R1 does not change. It implies a path from the outputs of R1 to the inputs of R2 and that R2 has parallel load. <span class="src">[ Mano §4-2; deck unit1 p.14]</span>
- **Control function** — a Boolean variable (1 or 0) written before the transfer and terminated by a colon: P: R2 ← R1 means "if (P = 1) then (R2 ← R1)". <span class="src">[ Mano §4-2; deck unit1 p.14]</span>
- **Basic symbols** (Mano Table 4-1): letters (and numerals) — a register, e.g. MAR, R2; parentheses ( ) — part of a register, e.g. R2(0–7), R2(L); arrow ← — transfer of information, e.g. R2 ← R1; colon : — terminates a control function, e.g. P:; comma , — separates two microoperations done at the same time, e.g. A ← B, B ← A. <span class="src">[ Mano Table 4-1; deck unit1 p.15]</span>
- In a control function "+" means OR; in a microoperation "+" means arithmetic plus. <span class="src">[ Mano problem 4-8]</span>
- **Clock** — not written in the statement; every transfer happens at a clock edge: P becomes 1 after edge t, the load happens at edge t + 1. <span class="src">[ Mano §4-2 Fig. 4-2]</span>
- **T: R2 ← R1, R1 ← R2** — exchange in one common clock pulse; possible with edge-triggered flip-flops. <span class="src">[ Mano §4-2]</span>
- **Connecting registers directly** — to completely connect n registers needs n(n − 1) lines: O(n²) cost, not realistic. <span class="src">[ deck unit1 p.15]</span>
- **Bus** — a path (a group of wires) over which information is transferred from any of several sources to any of several destinations; a set of common lines, one for each bit of a register, through which binary information is transferred one at a time. <span class="src">[ deck unit1 p.16; Mano §4-3]</span>
- **Bus with multiplexers** — k registers of n bits → n multiplexers, each k × 1, with log₂k common select lines; MUX i takes bit i of every register. <span class="src">[ Mano §4-3]</span>
- **Three-state gate** — a gate with three states: 1, 0, and high impedance (behaves like an open circuit, output disconnected). Three-state buffer: control C = 1 → output Y = input A; C = 0 → high impedance. <span class="src">[ Mano §4-3 Fig. 4-4; deck unit1 p.16]</span>
- **Bus with three-state buffers** — the outputs of k buffers (one per register) are wired together to form one bus line; a decoder makes sure only one buffer is active; decoder enable 0 → all buffers off, bus line high-impedance. n-bit bus → n groups of k buffers, one decoder. <span class="src">[ Mano §4-3 Fig. 4-5]</span>
- **Bus transfer** — BUS ← C, R1 ← BUS: C placed on the bus, bus loaded into R1 (load control of R1 active); written simply R1 ← C when the bus is known to exist. <span class="src">[ Mano §4-3; deck unit1 p.21]</span>
- **Memory read** — DR ← M[AR]: transfer into DR from the memory word M selected by the address in AR. **Memory write** — M[AR] ← R1: content of R1 into the memory word selected by AR. M alone means M[AR]. <span class="src">[ Mano §4-3; deck unit1 p.21]</span>
- **Basic Computer bus select** (Mano Fig. 5-4, deck unit2 p.16): S2S1S0 = 000 none, 001 AR, 010 PC, 011 DR, 100 AC, 101 IR, 110 TR, 111 memory (memory also needs Read). <span class="src">[ Mano §5-2, Table 5-7; deck unit2 p.16]</span>

:::key Method — write it this way in the exam
1. **Hardware of P: R2 ← R1**: n lines from R1 outputs to R2 inputs; P → Load of R2; common clock to both. Control function with several variables → build it with AND/OR gates first, its output → Load. <span class="src">[ Mano §4-2 Fig. 4-2; Mano problem 4-8]</span>
2. **MUX count form**: n bits per register → **n MUXes**; k registers → each MUX **k × 1**; select lines = **log₂k** (shared by all MUXes). <span class="src">[ Mano §4-3]</span>
3. **MUX bus drawing**: MUX i gets bit i of R0…R(k−1) on inputs 0…k−1; same S1S0 to all MUXes; MUX outputs = bus lines; bus lines → inputs of all registers; destination chosen by its Load. Write the select table. <span class="src">[ Mano Fig. 4-3, Table 4-2]</span>
4. **Tri-state bus drawing**: per register a group of n buffers (one per bit); bus line i = joined outputs of bit i of every register; a log₂k × k decoder with enable E drives the buffer controls (Di → buffers of Ri); write the E S1 S0 table. <span class="src">[ Mano §4-3 Fig. 4-5; Nov-2026 solution B1]</span>
5. **"Given S2S1S0, LD, memory, adder — which transfer?"** (Mano 5-3 form): (a) read S2S1S0 → the source on the bus (111 = memory, needs Read); (b) the register with LD = 1 is the destination; (c) Write → M[AR] ← bus; (d) AC is loaded only through the adder: "Add" → AC ← AC + DR, "transfer" → AC ← DR; S2S1S0 = 000 means the bus is not used. Write the transfer in RTL; list both transfers with a comma if two happen. <span class="src">[ Mano §5-2; A2 Q2 = Mano 5-3]</span>
6. **Reverse form** ("given the transfer, give S2S1S0, LD, memory, adder" — Mano 5-4): source → S2S1S0; destination → LD; M on either side → Read/Write; AC destination → adder operation. <span class="src">[ Mano 5-4]</span>
7. Bus select signals are generated by an 8 × 3 encoder: S0 = x1 + x3 + x5 + x7, S1 = x2 + x3 + x6 + x7, S2 = x4 + x5 + x6 + x7 (xi = 1 selects source i). <span class="src">[ Mano §5-9 Table 5-7]</span>
:::

### Worked example

Cover the solution. Try it on paper first (even a wrong attempt helps), then read the solution line by line.

:::q D1-T2-01 · 8 marks · ETE-2026-11 B1
What is a BUS? Draw a neatly labelled common bus system for four registers of 4 bits each using tri-state buffers and a decoder. Explain working.
:::

**Solution**

**Bus**: a group of common wires shared by all registers to carry data, one wire per bit. Only one source may drive the bus at a time; a select circuit decides which.

[[fig:fig-tsb-4reg|Common bus for four 4-bit registers with tri-state buffers and a 2 × 4 decoder]]

Each triangle = four tri-state buffers (one per bit, 16 in total).
Tri-state buffer: control = 1 → output = input; control = 0 → high impedance (disconnected from bus).

| E | S1 | S0 | Register on bus |
|---|---|---|---|
| 0 | × | × | none (all buffers high-Z) |
| 1 | 0 | 0 | R0 |
| 1 | 0 | 1 | R1 |
| 1 | 1 | 0 | R2 |
| 1 | 1 | 1 | R3 |

Working:

1. S1S0 go to the decoder; with E = 1 exactly one output Di becomes 1.
2. Di enables the four buffers of register Ri; all other buffers stay high-Z, so only Ri drives the bus (no conflict).
3. The bus feeds the inputs of all registers; the register whose LD = 1 copies the bus value at the next clock edge. E.g. S1S0 = 10, LD of R0 = 1 ⇒ R0 ← R2.
4. E = 0 disconnects every register from the bus.

### Test yourself — real exam / assignment questions (must do)

On paper, book closed. Answers at the back of this PDF.

:::q Test D1-T2-02 · 10 marks · ETE-2026-05 C2 (= A1 Q14)
In how many ways can you design a bus system for connecting four registers where each register can store only four bits? Support your answer with neatly labelled diagrams and explanation of working.
:::

:::q Test D1-T2-06 · 4 marks · A1 Q10
Categorise the following statements as register or memory transfer statements and explain the operation: (i) A ← B (ii) A(L) ← B(H) (iii) R1 ← M[AR] (iv) M ← R2
:::

:::q Test D1-T2-07 · 4 marks · A1 Q11
Represent the conditional control statement as a register transfer statement: If (S = 1) then (AL ← BH). Explain the operation being performed.
:::

:::q Test D1-T2-08 · 8 marks · A1 Q12 (= Mano 4-1)
Represent as a register transfer statement: If (y = 1 && T2 = 1) then (R2 ← R1) and (R1 ← R2). Create a block diagram of the hardware that implements it. Explain the working of the circuit.
:::

:::q Test D1-T2-12 · 5 marks · MTE-2026-09 Q4 (= Mano 4-8)
Create the block diagram of the hardware that implements the register transfer statement x + yT2: AR ← AR + BR, where AR and BR are two n-bit registers and x, y and T2 are control variables. Explain the working with a suitable example and include the logic gates for the control function.
:::

:::q Test D1-T2-13 · 3 marks · ETE-2026-11 A3
Common bus system taught in class. For each case give the register transfer at the next clock transition: (a) S2S1S0 = 111, LD of IR, Memory Read, Adder – (b) S2S1S0 = 110, LD of PC, Memory –, Adder –
:::

:::q Test D1-T2-14 · 10 marks · A2 Q2 (= Mano 5-3)
The following control inputs are active in the common bus system taught in class. For each case, specify the register transfer that will be executed during the next clock transition.

| | S2 S1 S0 | LD of register | Memory | Adder |
|---|---|---|---|---|
| a | 1 1 1 | IR | Read | – |
| b | 1 1 0 | PC | – | – |
| c | 1 0 0 | DR | Write | – |
| d | 0 0 0 | AC | – | Add |
:::

:::q Test D1-T2-15 · 10 marks · A2 Q3 (= Mano 5-4)
The following register transfers are to be executed in the system of Fig. 5-4. For each, specify (1) S2S1S0, (2) the register whose LD must be active, (3) memory read or write, (4) the operation in the adder and logic circuit. (a) AR ← PC (b) IR ← M[AR] (c) M[AR] ← TR (d) AC ← DR, DR ← AC (simultaneously)
:::

:::q Test D1-T2-16 · 8 marks · A1 Q13
What specifically is a bus in the context of computer architecture? What is its role? List the names of five most popular such structures.
:::

:::q Test D1-T2-17 · 4 marks · SPL Q12
What is a bus? What are the different buses and what jobs do they do in a microprocessor?
:::

:::q Test D1-T2-18 · 4 marks · A1 Q7(v)
Explain the working of a 4-bit register with parallel load. Support your answer with a circuit formed with basic gates.
:::

### Extra practice — same question types from the textbook (do if time allows)

:::q Extra D1-T2-03 · 3 marks · Mano 4-6 (= ETE-2025-05 A1)
A digital computer has a common bus system for 16 registers of 32 bits each. The bus is constructed with multiplexers. (a) How many selection inputs are there in each multiplexer? (b) What size of multiplexers are needed? (c) How many multiplexers are there in the bus?
:::

:::q Extra D1-T2-04 · 3 marks · Mano 8-1 (ETE-2026-05 A6 is part a)
A bus-organized CPU has 16 registers with 32 bits in each, an ALU, and a destination decoder. (a) How many multiplexers are there in the A bus, and what is the size of each? (b) How many selection inputs are needed for MUX A and MUX B? (c) How many inputs and outputs are there in the decoder? (d) How many inputs and outputs are there in the ALU for data, including input and output carries? (e) Formulate a control word assuming the ALU has 35 operations.
:::

:::q Extra D1-T2-05 · 8 marks · Mano 4-2
The outputs of four registers R0, R1, R2, R3 are connected through 4-to-1-line multiplexers to the inputs of a fifth register R5. Each register is eight bits long. The required transfers are: T0: R5 ← R0, T1: R5 ← R1, T2: R5 ← R2, T3: R5 ← R3. The timing variables are mutually exclusive. Draw a block diagram showing the hardware, including the connections from the four timing variables to the selection inputs of the multiplexers and to the load input of R5.
:::

:::q Extra D1-T2-09 · 2 marks · Mano 4-3
Represent the following conditional control statement by two register transfer statements with control functions: If (P = 1) then (R1 ← R2) else if (Q = 1) then (R1 ← R3).
:::

:::q Extra D1-T2-10 · 3 marks · Mano 4-4
What has to be done to the bus system of Fig. 4-3 to be able to transfer information from any register to any other register? Specifically, show the connections needed for a path from the outputs of register C to the inputs of register A.
:::

:::q Extra D1-T2-11 · 3 marks · Mano 4-7 (part b = ETE-2025-05 A2)
The following transfer statements specify a memory. Explain the memory operation in each case. (a) R2 ← M[AR] (b) M[AR] ← R3 (c) R5 ← M[R5]
:::

<div style="page-break-before:always"></div>

## D1-T3 Microoperations

:::note From Digital Electronics — what you already know
Full-adder, half-adder, 4×1 and 2×1 MUX, XOR gate and shift register are DE parts you already know: the adder-subtractor is a ripple adder with XOR-controlled B; the arithmetic circuit is the same adder with a MUX choosing what goes into Y; the ALSU adds one more MUX on the output. Logic microoperations are just truth tables applied bit by bit.
:::

### Words you need

- **Microoperation** — an elementary operation performed with the data (stored in registers), done in one clock pulse. Four categories: register transfer, arithmetic, logic, shift. <span class="src">[ deck unit1 p.22; Mano §4-1]</span>
- **Arithmetic microoperations** (Mano Table 4-3): R3 ← R1 + R2 (add); R3 ← R1 − R2 (subtract); R2 ← R2′ (1's complement); R2 ← R2′ + 1 (2's complement, negate); R3 ← R1 + R2′ + 1 (R1 plus 2's complement of R2 = subtraction); R1 ← R1 + 1 (increment); R1 ← R1 − 1 (decrement). Multiply and divide are not in the basic set (done by sequences of add/subtract and shift). <span class="src">[ Mano §4-4, Table 4-3]</span>
- **Binary adder** — n full-adders (FA) in cascade; the output carry of each FA goes to the input carry of the next higher FA; input carry C0, output carry C4 (4-bit). A bits from one register, B bits from another. <span class="src">[ Mano §4-4 Fig. 4-6; deck unit1 p.24]</span>
- **Binary adder-subtractor** — the 4-bit adder with one XOR gate on each B input; each XOR gets Bᵢ and the mode input M; M also goes to C0. M = 0: B ⊕ 0 = B, C0 = 0 → A + B. M = 1: B ⊕ 1 = B′, C0 = 1 → A + B′ + 1 = A − B. For unsigned numbers this gives A − B if A ≥ B, or the 2's complement of (B − A) if A < B; for signed numbers the result is A − B provided there is no overflow. <span class="src">[ Mano §4-4 Fig. 4-7; deck unit1 p.24]</span>
- **Binary incrementer** — 4 half-adders (HA) in cascade; the least significant HA has one input at logic-1 and the other at A0; each carry goes to the next HA. C4 = 1 only after incrementing 1111 (outputs then 0000). <span class="src">[ Mano §4-4 Fig. 4-8; deck unit1 p.24]</span>
- **Arithmetic circuit** — 4 FAs + 4 multiplexers (4×1). A goes straight to the X inputs of the adder; each MUX feeds a Y input and has data inputs B, B′, 0, 1, selected by S1 S0; Cin goes to the carry input of the least significant FA. Output **D = A + Y + Cin** (arithmetic plus). <span class="src">[ Mano §4-4 Fig. 4-9; deck unit1 p.25]</span>
- **Arithmetic circuit function table** (Mano Table 4-4 = deck p.25) — 7 distinct microoperations (D = A appears twice):

| S1 | S0 | Cin | Y | D = A + Y + Cin | Microoperation |
|---|---|---|---|---|---|
| 0 | 0 | 0 | B | D = A + B | Add |
| 0 | 0 | 1 | B | D = A + B + 1 | Add with carry |
| 0 | 1 | 0 | B′ | D = A + B′ | Subtract with borrow |
| 0 | 1 | 1 | B′ | D = A + B′ + 1 | Subtract |
| 1 | 0 | 0 | 0 | D = A | Transfer A |
| 1 | 0 | 1 | 0 | D = A + 1 | Increment A |
| 1 | 1 | 0 | 1 | D = A − 1 | Decrement A |
| 1 | 1 | 1 | 1 | D = A | Transfer A |
<span class="src">[ Mano Table 4-4; deck unit1 p.25]</span>
  (Y = 1 means all 1s = 1111 = 2's complement of 1, so A + 1111 = A − 1.) <span class="src">[ Mano §4-4]</span>

- **Logic microoperations** — bit-wise operations on non-numeric data in registers; each bit treated as a binary variable. Symbols: ∨ = OR microoperation, ∧ = AND microoperation, bar/′ = complement; "+" in a microoperation = arithmetic plus, "+" in a control function = OR. <span class="src">[ Mano §4-5; deck unit1 p.26]</span>
- **16 logic microoperations** (Mano Table 4-6), x → A, y → B: F0 = 0 (clear) · F1 = A ∧ B (AND) · F2 = A ∧ B′ · F3 = A (transfer A) · F4 = A′ ∧ B · F5 = B (transfer B) · F6 = A ⊕ B (XOR) · F7 = A ∨ B (OR) · F8 = (A ∨ B)′ (NOR) · F9 = (A ⊕ B)′ (XNOR) · F10 = B′ (complement B) · F11 = A ∨ B′ · F12 = A′ (complement A) · F13 = A′ ∨ B · F14 = (A ∧ B)′ (NAND) · F15 = all 1's (set). Most computers use only four — AND, OR, XOR, complement. <span class="src">[ Mano Tables 4-5, 4-6, §4-5]</span>
- **One stage of logic circuit** — four gates (AND, OR, XOR, NOT on Aᵢ) into a 4×1 MUX, select S1 S0: 00 AND (E = A ∧ B), 01 OR (A ∨ B), 10 XOR (A ⊕ B), 11 complement (A′); repeated n times, select common to all stages. <span class="src">[ Mano Fig. 4-10]</span>
- **Applications** (A = processor register, B = logic operand) <span class="src">[ deck unit1 p.27–28 table; Mano §4-5]</span>:

| Operation | RTL | Effect |
|---|---|---|
| Selective-set | A ← A ∨ B | sets A's bits where B has 1s |
| Selective-complement | A ← A ⊕ B | complements A's bits where B has 1s |
| Selective-clear | A ← A ∧ B′ | clears A's bits where B has 1s |
| Mask (delete) | A ← A ∧ B | clears A's bits where B has 0s |
| Clear | A ← A ⊕ B | all 0s if A and B are equal (compare) |
| Insert | A ← (A ∧ B) ∨ C | mask the field (AND), then OR the new value |
  Mano's truth-table example for each: A = 1010, B = 1100 → set 1110, complement 0110, selective-clear 0010, mask 1000. <span class="src">[ Mano §4-5]</span>

- **Shift microoperations** — used for serial transfer and with arithmetic/logic operations. Shift-left: serial input enters the rightmost position; shift-right: it enters the leftmost position. What enters the serial input decides the type. <span class="src">[ Mano §4-6; deck unit1 p.29]</span>
  - **Logical shift** — 0 enters: R ← shl R, R ← shr R. <span class="src">[ Mano §4-6; deck unit1 p.30]</span>
  - **Circular shift (rotate)** — the bit shifted out re-enters at the other end: R ← cil R, R ← cir R. <span class="src">[ Mano §4-6; deck unit1 p.31]</span>
  - **Arithmetic shift** — shifts a signed (2's complement) number; ashl multiplies by 2, ashr divides by 2; the sign bit Rₙ₋₁ must stay. **ashr**: sign bit unchanged and copied right, R₀ lost. **ashl**: 0 into R₀, Rₙ₋₁ lost and replaced by Rₙ₋₂. **Overflow** after ashl if before the shift Rₙ₋₁ ≠ Rₙ₋₂: **Vₛ = Rₙ₋₁ ⊕ Rₙ₋₂** (Vₛ = 1 → overflow and sign reversal), loaded into the overflow flip-flop with the same clock pulse. <span class="src">[ Mano §4-6 Fig. 4-11, Table 4-7]</span>
- **4-bit combinational shifter** — 4 MUXes (2×1), data inputs A0–A3, outputs H0–H3, serial inputs I_R and I_L, select S: S = 0 shift right (down): H0 = I_R, H1 = A0, H2 = A1, H3 = A2; S = 1 shift left (up): H0 = A1, H1 = A2, H2 = A3, H3 = I_L. n data bits → n MUXes; the shifted value is loaded back in one clock. <span class="src">[ Mano §4-6 Fig. 4-12]</span>
- **ALU / ALSU** — a common combinational operational unit: source registers → ALU → destination register in one clock period. One ALSU stage = arithmetic-circuit stage (output Dᵢ) + logic-circuit stage (output Eᵢ) + two shift inputs, into a 4×1 MUX selected by S3 S2: 0 ← Dᵢ, 1 ← Eᵢ, 2 ← A₍ᵢ₋₁₎ (shr), 3 ← A₍ᵢ₊₁₎ (shl). Cᵢ₊₁ of each stage → Cᵢ of the next; Cin of the first stage is a select variable for arithmetic only. 8 arithmetic + 4 logic + 2 shift = **14 operations**, selected by S3 S2 S1 S0 Cin. <span class="src">[ Mano §4-7 Fig. 4-13; deck unit1 p.32 figure]</span>
- **ALSU function table — use THIS one** (deck unit1 p.32 = Mano Table 4-8):

| S3 | S2 | S1 | S0 | Cin | Operation | Function |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | F = A | Transfer A |
| 0 | 0 | 0 | 0 | 1 | F = A + 1 | Increment A |
| 0 | 0 | 0 | 1 | 0 | F = A + B | Addition |
| 0 | 0 | 0 | 1 | 1 | F = A + B + 1 | Add with carry |
| 0 | 0 | 1 | 0 | 0 | F = A + B′ | Subtract with borrow |
| 0 | 0 | 1 | 0 | 1 | F = A + B′ + 1 | Subtraction |
| 0 | 0 | 1 | 1 | 0 | F = A − 1 | Decrement A |
| 0 | 0 | 1 | 1 | 1 | F = A | Transfer A |
| 0 | 1 | 0 | 0 | × | F = A ∧ B | AND |
| 0 | 1 | 0 | 1 | × | F = A ∨ B | OR |
| 0 | 1 | 1 | 0 | × | F = A ⊕ B | XOR |
| 0 | 1 | 1 | 1 | × | F = A′ | Complement A |
| 1 | 0 | × | × | × | F = shr A | Shift right A into F |
| 1 | 1 | × | × | × | F = shl A | Shift left A into F |
<span class="src">[ deck unit1 p.32 (image read); Mano Table 4-8]</span>
  Note: this ordering differs from the stand-alone arithmetic circuit (Table 4-4 / deck p.25). The ALSU's arithmetic rows hold if its Y-MUX passes 0, B, B′, 1 for S1 S0 = 00, 01, 10, 11. Learn both tables as printed; for any ALSU question use the p.32 table. <span class="src">[ derived from deck p.32 rows, Y = F − A − Cin; recorded in progress log 2026-11]</span>

- **Signed numbers (8 bits)**: signed-magnitude = sign bit + magnitude; 1's complement of a negative = invert all bits of the positive; 2's complement = 1's complement + 1. Range of n-bit 2's complement: −2ⁿ⁻¹ … +2ⁿ⁻¹ − 1 (8 bits: −128 … +127; 7 bits: −64 … +63). <span class="src">[ Mano §3-3]</span>
- **2's complement add / subtract** — add the two numbers including sign bits, discard the carry out of the sign position; to subtract, take the 2's complement of the subtrahend and add. <span class="src">[ Mano §3-3]</span>
- **Overflow (signed)** — can occur only when both numbers have the same sign. Detected when the **carry into the sign bit ≠ carry out of the sign bit** (XOR of the two carries = 1). For unsigned numbers the end carry shows overflow. <span class="src">[ Mano §3-3]</span>

:::key Method — write it this way in the exam
1. **"Which logic microoperation changes A into A_new?"** Write A and A_new bit by bit, mark the changed positions. Only 0 → 1 changes → selective-set, B = 1s at those positions, A ← A ∨ B. Only 1 → 0 changes → mask, B = 0s at those positions and 1s elsewhere, A ← A ∧ B (or selective-clear with B = 1s there, A ← A ∧ B′). Mixed changes → selective-complement, B = 1s at every changed position, A ← A ⊕ B. Always end with the check line (compute A op B). <span class="src">[ Mano §4-5; Mano 4-18; chat-pack §1 A2]</span>
2. **Insert**: mask with 0s over the field to replace and 1s elsewhere (AND), then OR with the new value placed in that field. <span class="src">[ Mano §4-5; deck unit1 p.28]</span>
3. **Adder-subtractor numericals**: if M = 1 write B′ and C0 = 1, then add column by column showing carries; give S3–S0 and C4. Unsigned: C4 = 1 ↔ A ≥ B. <span class="src">[ Mano §4-4]</span>
4. **Signed add/sub**: convert each number to n-bit 2's complement (positive binary → invert → +1), add, write the carry into and out of the sign bit; unequal → overflow; then decode the result. <span class="src">[ Mano §3-3]</span>
5. **Sequence of microoperations** (Mano 4-19 type): do each line on the values left by the previous line; comma = same clock, both use the old values; subtraction = add 2's complement and drop the end carry. <span class="src">[ Mano §4-2, §4-4]</span>
6. **Shifts**: each shift acts on the previous result; state what entered the serial input. Arithmetic shift-left: check Rₙ₋₁ ⊕ Rₙ₋₂ before shifting. <span class="src">[ Mano §4-6]</span>
7. **ALSU / arithmetic circuit questions**: draw the stage, give the function table, then for each asked operation state the select inputs, what the MUX passes, and F with a numerical example. <span class="src">[ deck unit1 p.25, p.32; Mano §4-7]</span>
:::

### Worked example

Cover the solution. Try it on paper first (even a wrong attempt helps), then read the solution line by line.

:::q D1-T3-01 · 10 marks · MAKEUP-2026-06 C2
Design a digital circuit that performs the 8-bit binary logic operations of exclusive OR, exclusive NOR, NOR, and NAND on 8-bit binary data from register A and register B. Show the logic diagram of one typical stage. Explain the working of the circuit with the help of supporting truth tables and examples. Assume that register A holds the 8-bit binary 11011001. Determine the B operand and the logic microoperation to be performed in order to change the value in A to 01101101. Explain the working of the circuit and mention the values assigned to the select lines for the required operation.
:::

**Solution**

**Circuit (one typical stage i)** — Aᵢ and Bᵢ feed four gates; their outputs go to a 4×1 MUX; two select lines S1 S0 pick one; output Eᵢ. The stage is repeated 8 times (i = 0 … 7), S1 S0 common to all stages, so all 8 bits get the same operation in one clock.

[[fig:fig-logic-stage4|One stage of the XOR / XNOR / NOR / NAND logic circuit]]

| S1 | S0 | MUX input | Output Eᵢ | Microoperation |
|---|---|---|---|---|
| 0 | 0 | 0 | Aᵢ ⊕ Bᵢ | XOR: E ← A ⊕ B |
| 0 | 1 | 1 | (Aᵢ ⊕ Bᵢ)′ | XNOR |
| 1 | 0 | 2 | (Aᵢ + Bᵢ)′ | NOR |
| 1 | 1 | 3 | (AᵢBᵢ)′ | NAND |

**Truth tables of the four gates**

| Aᵢ | Bᵢ | XOR | XNOR | NOR | NAND |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 0 | 0 | 1 |
| 1 | 1 | 0 | 1 | 0 | 0 |

**Example (A = 1010, B = 1100):** XOR 0110 · XNOR 1001 · NOR 0001 · NAND 0111.

**Required operation:**
```
A before   1 1 0 1 1 0 0 1
A after    0 1 1 0 1 1 0 1
changed?   ✓ . ✓ ✓ . ✓ . .   (bits 7, 5, 4, 2 change; 0→1 and 1→0 both occur)
```
Bits change in both directions → **selective-complement** = XOR. B has 1s exactly where A must change: **B = 10110100**, microoperation **A ← A ⊕ B**.
Check: 11011001 ⊕ 10110100 = **01101101** ✓.
**Select lines: S1 S0 = 00** (MUX input 0, the XOR gate) in all 8 stages.

### Test yourself — real exam / assignment questions (must do)

On paper, book closed. Answers at the back of this PDF.

:::q Test D1-T3-03 · 2 marks · MTE-2026-09 Q1
Bits in register R1 have the value of 1000 after a masking operation is performed using register bits in R2 with value 1100. Determine the original binary value present in register R1. Also, explain which bit positions were masked?
:::

:::q Test D1-T3-07 · 8 marks · A1 Q16
Design a 4-bit adder-subtractor combinational circuit using four full-adder circuits. Explain its working using the following combination. i) M = 0, A = 0111, B = 0110 ii) M = 1, A = 0101, B = 1010
:::

:::q Test D1-T3-09 · 5 marks · ETE-2025-05 B1
Design a 4-bit combinational decrementer circuit using four full-adder circuits. Explain its working with the help of a suitable example.
:::

:::q Test D1-T3-10 · 4 marks · A1 Q8
How are the +64 and −64 signed numbers represented in the signed-magnitude, 1's complement, and 2's complement number systems? (8 bits)
:::

:::q Test D1-T3-11 · 4 marks · A1 Q9
Perform the addition of two signed numbers R1 = +64 and R2 = +84 using 2's complement number systems. The size of each register is 8-bit.
:::

:::q Test D1-T3-12 · 5 marks · ETE-2025-05 B2
Perform the arithmetic operation (−35) + (−40) with binary numbers and with negative numbers in signed-2's complement representation. Use seven bits to accommodate each number together with its sign. Determine if there is an overflow by checking the carry into and out of the sign bit position.
:::

:::q Test D1-T3-13 · 8 marks · A1 Q18 (= Mano 4-19, new names)
The initial values of the 8-bit registers R1, R2, R3, and R4 are as follows. Determine the results in each register once the following sequence of micro-operations has been performed. i) R1 ← R1 + R2 ii) R3 ← R3 ∧ R4, R2 ← R2 + 1 iii) R1 ← R1 − R3. Given: R1 = 11110010, R2 = 11111111, R3 = 10111001, and R4 = 11101010.
:::

:::q Test D1-T3-14 · 8 marks · A1 Q19
Find the sequence of binary values in register R following a logical shift-right, a circular shift right, a logical shift left, and a circular shift left, starting from R = 11111111.
:::

:::q Test D1-T3-18 · 16 marks · A1 Q17
Design a 4-bit arithmetic-logic-shift circuit. Explain the working of the circuit for the following functions. i) Transfer A ii) Add with carry iii) XOR iv) Shift right A
:::

### Extra practice — same question types from the textbook (do if time allows)

:::q Extra D1-T3-02 · 6 marks · Mano 4-18
Register A holds the 8-bit binary 11011001. Determine the B operand and the logic microoperation to be performed in order to change the value in A to: a. 01101101 b. 11111101
:::

:::q Extra D1-T3-04 · 4 marks · twin of deck unit1 p.28 example
Register A holds 1011 0110. Using logic microoperations, replace the four rightmost bits of A by the value 0101. Show each step and name the microoperations.
:::

:::q Extra D1-T3-05 · 4 marks · deck unit1 p.27 table
What are logic microoperations? Write the register transfer statement for selective-set, selective-complement, selective-clear, mask, clear and insert, with a 4-bit example of each.
:::

:::q Extra D1-T3-15 · 4 marks · Mano 4-20
An 8-bit register contains the binary value 10011100. What is the register value after an arithmetic shift right? Starting from the initial number 10011100, determine the register value after an arithmetic shift left, and state whether there is an overflow.
:::

:::q Extra D1-T3-16 · 2 marks · Mano 4-22
What is the value of output H in the 4-bit combinational shifter (Fig. 4-12) if input A is 1001, S = 1, I_R = 1, and I_L = 0?
:::

:::q Extra D1-T3-17 · 8 marks · deck unit1 p.25 (figure + function table)
Draw the 4-bit arithmetic circuit and give its function table. For A = 0110 and B = 0011 find D and Cout when S1 S0 Cin = 011 and when S1 S0 Cin = 110.
:::

<div style="page-break-before:always"></div>

## D1-T4 Hardware for conditional register transfers

:::note From Digital Electronics — what you already know
Register with load = D flip-flops with a 2×1 MUX feedback (Load picks new data or old Q); quadruple 2×1 MUX, 4-bit adder and counter are DE blocks. The only new thing is reading the control function as an SOP expression and building it with gates.
:::

### Words you need

- **Control function** — a Boolean variable (or function) that is 1 or 0; `P: R2 ← R1` means the transfer is executed only if P = 1. "If (P = 1) then (R2 ← R1)" is written P: R2 ← R1. <span class="src">[ Mano §4-2; deck unit1 p.14]</span>
- **Hardware of `P: R2 ← R1`** — the n outputs of R1 go to the n inputs of R2; P drives the **Load** input of R2; the clock is applied to R2. P becomes 1 after the clock edge at t; the transfer happens at the next clock edge t + 1. The clock is not written in the statement. <span class="src">[ Mano §4-2 Fig. 4-2]</span>
- **"+" in a control function = OR**, "+" in a microoperation = arithmetic plus. <span class="src">[ Mano §4-5]</span>
- **Comma** — separates microoperations done in the same clock; `T: R2 ← R1, R1 ← R2` exchanges the two registers in one clock pulse if T = 1, possible with edge-triggered flip-flops. <span class="src">[ Mano §4-2, Table 4-1]</span>
- **Register with load** — n D flip-flops; Load = 1 → inputs copied at the clock edge; Load = 0 → no change. **Counter with parallel load** (Mano Fig. 2-11): inputs Clear, Load, Increment; Load = 1 → load inputs (Increment ignored); Load = 0, Increment = 1 → count up by 1. **Counter with count enable** (Fig. 2-10): increments at each clock while enable = 1. <span class="src">[ Mano §2-6, Table 2-5]</span>
- **Quadruple 2-to-1-line MUX** — four 2×1 MUXes with one common select: select = 0 passes input I0 (4 lines), select = 1 passes I1. <span class="src">[ Mano §2-3; A1 Q7(iv)]</span>

:::key Method — write it this way in the exam
1. Write each statement as `control function: microoperation`. <span class="src">[ Mano §4-2]</span>
2. **Source of the destination's inputs**: one source → wire it directly; two or more sources → a MUX in front of the destination, select = the variable that tells the cases apart; arithmetic source → adder (inputs = the two registers, output → MUX/destination). <span class="src">[ Mano 4-10, 4-2]</span>
3. **Load (or Increment) of the destination = OR of all control functions that write it**; simplify (e.g. xT + x′T = T). Draw the AND/OR/NOT gates that form it. <span class="src">[ Mano 4-8, 4-10]</span>
4. Clock to every register; draw every block, label every select and load line, and write the bus widths (n or 4). <span class="src">[ Mano Fig. 4-2]</span>
5. Finish with a table: control inputs → action at the clock edge. <span class="src">[ ETE-2026-11 solution QB2]</span>
:::

### Worked example

Cover the solution. Try it on paper first (even a wrong attempt helps), then read the solution line by line.

:::q D1-T4-01 · 8 marks · ETE-2026-11 B2 (= ETE-2026-05 B1 = Mano 4-10)
Consider the following register transfer statements for two 4-bit registers R1 and R2. xT: R1 ← R1 + R2 ; x′T: R1 ← R2. Every time that variable T = 1, either the content of R2 is added to the content of R1 if x = 1, or the content of R2 is transferred to R1 if x = 0. Draw a diagram showing the hardware implementation of the two statements. Use block diagrams for the two 4-bit registers, a 4-bit adder, and a quadruple 2-to-1-line multiplexer that selects the inputs to R1. In the diagram, show how the control variables x and T select the inputs of the multiplexer and the load input of register R1.
:::

**Solution**

xT: R1 ← R1 + R2,  x′T: R1 ← R2.

1. R1 has two possible sources (R1 + R2 and R2) → a quadruple 2×1 MUX in front of R1; the adder forms R1 + R2 (A = R1, B = R2).
2. x picks what is loaded ⇒ **MUX select = x**: x = 1 → I1 = adder sum, x = 0 → I0 = R2.
3. R1 changes only when T = 1 ⇒ **Load of R1 = xT + x′T = T(x + x′) = T**.

[[fig:fig-410|Hardware for xT: R1 ← R1 + R2, x′T: R1 ← R2]]

| T | x | Action at clock edge |
|---|---|---|
| 0 | × | no load, R1 unchanged |
| 1 | 1 | R1 ← R1 + R2 (MUX passes sum) |
| 1 | 0 | R1 ← R2 (MUX passes R2) |

### Test yourself — real exam / assignment questions (must do)

On paper, book closed. Answers at the back of this PDF.

:::q Test D1-T4-02 · 8 marks · MAKEUP-2026-06 B1 (= Mano 4-11)
Draw a block diagram that shows how to implement the following statements: x: R1 ← R1 + R2 ; x′y: R1 ← R1 + 1, where R1 is a counter with parallel load and R2 is a 4-bit register. Support your answer with suitable explanation.
:::

:::q Test D1-T4-03 · 5 marks · MTE-2026-09 Q4 (= Mano 4-8 with z = T2)
Create the block diagram of the hardware that implements the following register transfer statement: x + yT2: AR ← AR + BR, where AR and BR are two n-bit registers and x, y, and T2 are control variables. Explain the working of the block diagram with a suitable example and include the logic gates for the control function in both design and explanation.
:::

:::q Test D1-T4-04 · 8 marks · A1 Q12 (= Mano 4-1)
Represent the following conditional control statement as a register transfer statement. If (y = 1 && T2 = 1) then (R2 ← R1) and (R1 ← R2). Create a block diagram of the hardware that implements the register transfer statement. Explain the working of the circuit.
:::

### Extra practice — same question types from the textbook (do if time allows)

:::q Extra D1-T4-05 · 5 marks · Mano 4-9
Show the hardware that implements the following statement. Include the logic gates for the control function and a block diagram for the binary counter with a count enable input. xyT0 + T1 + y′T2: AR ← AR + 1
:::

<div style="page-break-before:always"></div>

## D1-T5 Flip-flop control from conditional statements (excitation-table method)

:::note From Digital Electronics — what you already know
This is DE sequential-circuit design done for one flip-flop: excitation table → input equations → SOP gates. The Tᵢ come from a DE counter (SC) feeding a 4 × 16 decoder, which is why only one Tᵢ is 1 at a time.
:::

### Words you need

- **Characteristic table** — gives the **next state** Q(t+1) when the inputs and the present state Q(t) are known. JK: JK = 00 → Q(t) (no change), 01 → 0 (clear), 10 → 1 (set), 11 → Q′(t) (complement). SR: 00 → Q(t), 01 → 0, 10 → 1, 11 → ? (not allowed). D: Q(t+1) = D. T: T = 0 → Q(t), T = 1 → Q′(t). <span class="src">[ Mano §1-6, Figs. 1-19 to 1-22]</span>
- **Excitation table** — the reverse: for a **required transition** Q(t) → Q(t+1) it lists the input values that cause it. "During the design of sequential circuits we usually know the required transition from present state to next state and wish to find the flip-flop input conditions that will cause the required transition." <span class="src">[ Mano §1-6 "Excitation Tables", p.28]</span>
- **Don't-care (X)** — "it does not matter whether the input to the flip-flop is 0 or 1"; it appears because two input combinations give the same transition (JK 0 → 0: J = 0, K = 0 holds; J = 0, K = 1 clears — both leave 0, so K = X). <span class="src">[ Mano §1-6, p.28]</span>
- **Table 1-3 — excitation tables of the four flip-flops** <span class="src">[ Mano Table 1-3; values checked against the characteristic tables by `work/verify_excitation.py`]</span>

| Q(t) | Q(t+1) | S | R |   | J | K |   | D |   | T |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | X |   | 0 | X |   | 0 |   | 0 |
| 0 | 1 | 1 | 0 |   | 1 | X |   | 1 |   | 1 |
| 1 | 0 | 0 | 1 |   | X | 1 |   | 0 |   | 1 |
| 1 | 1 | X | 0 |   | X | 0 |   | 1 |   | 0 |

- **Control function** — "a Boolean variable that is equal to 1 or 0", written before a colon: `P: R2 ← R1` means the transfer is done by the hardware only if P = 1. <span class="src">[ Mano §4-1, Fig. 4-2]</span>
- **Timing signal Tᵢ** — the 4-bit sequence counter SC counts 0 → 15; its outputs are decoded by a 4 × 16 decoder into T₀ … T₁₅. **Exactly one Tᵢ is 1 in any clock period**, so two statements with different Tᵢ can never act together. <span class="src">[ Mano §5-4, Fig. 5-6, p.137]</span>
- **Statement `xT₃: F ← 1`** — "when x = 1 during timing signal T₃, set F at the next clock edge". The AND gate x·T₃ is the hardware of the control function. **Otherwise F must not change** (hold). <span class="src">[ Mano 5-20; ETE-2026-11 C1]</span>
- **Gate sharing** — a product term (e.g. zT₂, or wT₅) needed by two inputs is formed **once** by one AND gate and its output wired to both OR gates. <span class="src">[ ETE-2026-11 solution QC1; Mano 5-20 "minimize the number of gates"]</span>

:::key Method — write it this way in the exam
(The professor cuts marks if step 1 is not the start. Write all six steps.)

1. **Write the excitation table of the named flip-flop** (the 4-row block from Table 1-3 for JK / SR / D / T). <span class="src">[ Mano Table 1-3; SPEC method rule]</span>
2. **Make the condition table**: one row per statement + a last row "none → hold". Columns: **Condition | Operation | Needed | flip-flop inputs**. "Needed" = set / clear / complement / transfer / hold. <span class="src">[ ETE-2026-11 solution QC1 table]</span>
3. **Fill the inputs for each row from the excitation table.** Because the present state F is not known, a row must work for **both** F = 0 and F = 1: read both excitation rows and merge.
   - JK: set → J = 1, K = 0 (row 0→1 gives K = X, row 1→1 forces K = 0); clear → J = 0, K = 1; complement → J = 1, K = 1; transfer F ← G → J = G, K = G′; hold → J = 0, K = 0. The Nov-2026 solution makes exactly these choices (K = 0 for set, J = 0 for clear — **no X left in the table**). <span class="src">[ Mano Table 1-3; ETE-2026-11 solution QC1; merge checked by script]</span>
   - SR: set → S = 1, R = 0; clear → S = 0, R = 1; complement → S = F′, R = F; transfer → S = G, R = G′; hold → S = 0, R = 0 (S = R = 1 never). <span class="src">[ Mano Table 1-3]</span>
   - D: D = the required next value: set → 1; clear → 0; complement → F′; transfer → G; **hold → F** (a D flip-flop has no "no change" input, so hold needs a feedback term). <span class="src">[ Mano Table 1-3, Q(t+1) = D]</span>
   - T: T = F ⊕ (required next value): set → F′; clear → F; complement → 1; transfer → F ⊕ G; hold → 0. <span class="src">[ Mano Table 1-3]</span>
4. **Collect the 1s per input**: input = OR of (control function · value) over every row where it is not 0. The hold row gives 0 for JK/SR/T, so it adds nothing. <span class="src">[ ETE-2026-11 solution QC1 "Collecting the 1s"]</span>
5. **Minimize / share**: one AND gate per control function (xT₃, yT₁, zT₂, wT₅); a term used in both inputs is formed once and fanned out; G′ from an inverter (or the Q′ output of flip-flop G). Absorb when possible (a + a′b = a + b). <span class="src">[ ETE-2026-11 solution QC1; Mano 5-20]</span>
6. **Draw** the AND gates → OR gates → J, K (S, R / D / T) pins, clock to C, output F; then **state**: "when no control function is 1, J = K = 0 ⇒ F holds its value." <span class="src">[ ETE-2026-11 solution QC1 p.5]</span>
:::

### Worked example

Cover the solution. Try it on paper first (even a wrong attempt helps), then read the solution line by line.

:::q D1-T5-01 · 8 marks · ETE-2026-11 C1 (= Mano 5-20 = A2 Q9)
Flip-flop F: xT3: F ← 1 ; yT1: F ← 0 ; zT2: F ← F' ; wT5: F ← G. Otherwise F unchanged. Draw the logic diagram of the gates forming the control functions and inputs of F. Use a JK flip-flop, minimize gates.
:::

**Solution**

Step 1 — JK excitation table (Mano Table 1-3):

| Q(t) | Q(t+1) | J | K |
|---|---|---|---|
| 0 | 0 | 0 | X |
| 0 | 1 | 1 | X |
| 1 | 0 | X | 1 |
| 1 | 1 | X | 0 |

(JK = 00 hold, 10 set, 01 reset, 11 complement.)

Step 2 — condition table (F may be 0 or 1, so each row must work for both):

| Condition | Operation | Needed | J | K |
|---|---|---|---|---|
| xT₃ | F ← 1 | set | 1 | 0 |
| yT₁ | F ← 0 | reset | 0 | 1 |
| zT₂ | F ← F′ | complement | 1 | 1 |
| wT₅ | F ← G | set if G = 1, reset if G = 0 | G | G′ |
| none | no change | hold | 0 | 0 |

Step 3 — collect the 1s (T₁, T₂, T₃, T₅ are timing signals, only one active at a time):
J = xT₃ + zT₂ + wT₅G
K = yT₁ + zT₂ + wT₅G′

Step 4 — gate minimization: zT₂ and wT₅ are each formed once and shared by J and K.
Gates: AND(x,T₃), AND(y,T₁), AND(z,T₂), AND(w,T₅) = P, AND(P,G), AND(P,G′), NOT(G), OR3 → J, OR3 → K.
Total: 6 AND + 1 NOT + 2 OR gates.

[[fig:fig-c1-jk|Control gates and JK flip-flop F (ETE-2026-11 C1)]]

When no condition is true, J = K = 0 ⇒ F holds its value.

### Extra practice — same question types from the textbook (do if time allows)

:::q Extra D1-T5-02 · 8 marks · twin of ETE-2026-11 C1 (SR flip-flop)
Same statements as C1 (xT3: F ← 1; yT1: F ← 0; zT2: F ← F′; wT5: F ← G; otherwise F unchanged). Use an SR flip-flop and minimize the number of gates.
:::

:::q Extra D1-T5-03 · 8 marks · twin of ETE-2026-11 C1 (D flip-flop)
Same statements as C1 (xT3: F ← 1; yT1: F ← 0; zT2: F ← F′; wT5: F ← G; otherwise F unchanged). Use a D flip-flop.
:::

:::q Extra D1-T5-06 · 8 marks · Mano 5-23
Show the complete logic of the interrupt flip-flop R in the basic computer. Use a JK flip-flop and minimize the number of gates.
:::

:::q Extra D1-T5-07 · 8 marks · twin of ETE-2026-11 C1 (overlapping conditions in one Tᵢ)
A flip-flop F is controlled by: aT1: F ← 1 ; bT1: F ← F′ ; cT4: F ← 0. If a = b = 1 during T1, the set has priority. Otherwise F does not change. Use a JK flip-flop and minimize the number of gates.
:::

:::q Extra D1-T5-08 · 8 marks · twin of Mano 5-20 using the E statements of Mano Table 5-6
In the basic computer the flip-flop E is changed by: D1T5: E ← Cout (ADD); rB10: E ← 0 (CLE); rB8: E ← E′ (CME); rB7: E ← AC(0) (CIR); rB6: E ← AC(15) (CIL), where r = D7I′T3. Derive the control gates for E using a JK flip-flop; minimize the number of gates.
:::

:::q Extra D1-T5-09 · 4 marks · Mano ch.1 problem "derive the excitation table for the JK flip-flop and compare with Table 1-3" (number illegible in OCR, between 1-17 and 1-20)
Differentiate between the characteristic table and the excitation table of a flip-flop. Using the characteristic table of the JK flip-flop, derive its excitation table.
:::

<div style="page-break-before:always"></div>

## D1-T6 Instruction codes and formats

:::note From Digital Electronics — what you already know
The opcode field feeds a 3×8 **decoder** (D₀…D₇), exactly the DE decoder; "k address bits for 2ᵏ words" is the DE rule "n address lines → 2ⁿ words of ROM/RAM".
:::

### Words you need

- **Program** — a set of instructions that specify the operations, operands, and the sequence by which processing has to occur. <span class="src">[ Mano §5-1]</span>
- **Computer instruction** — a binary code that specifies a sequence of microoperations for the computer. <span class="src">[ Mano §5-1; unit2 deck p.8]</span>
- **Stored program concept** — instruction codes, together with data, are stored in memory; the computer reads each instruction from memory, places it in a control register (IR), and the control interprets it and executes it by issuing a sequence of microoperations. The ability to store and execute instructions is the most important property of a general-purpose computer. <span class="src">[ Mano §5-1; unit2 deck p.8]</span>
- **Instruction code** — a group of bits that instruct the computer to perform a specific operation; divided into parts, each with its own interpretation. <span class="src">[ Mano §5-1]</span>
- **Operation code (opcode)** — the group of bits of an instruction that defines the operation (add, subtract, shift, complement …). For 2ⁿ (or fewer) distinct operations the opcode needs at least n bits. An opcode is sometimes called a **macrooperation**, because it specifies a set of microoperations. <span class="src">[ Mano §5-1]</span>
- **Address part** — the bits that specify the memory word (or register) where the operand is found. A memory of 2ᵏ words needs k address bits; one of 2ᵏ registers needs a k-bit register code. <span class="src">[ Mano §5-1; unit2 deck p.9]</span>
- **Immediate operand** — the second part of the instruction is the operand itself. <span class="src">[ Mano §5-1]</span>
- **Direct address** — the address part is the address of the operand. <span class="src">[ Mano §5-1; unit2 deck p.10]</span>
- **Indirect address** — the address part is the address of a memory word in which the address of the operand is found. <span class="src">[ Mano §5-1; unit2 deck p.10]</span>
- **I bit (mode bit)** — bit 15 of a basic-computer instruction: I = 0 direct, I = 1 indirect. <span class="src">[ Mano §5-1, Fig. 5-2; unit2 deck p.9]</span>
- **Effective address (EA)** — the address of the operand in a computation-type instruction, or the target address in a branch-type instruction. Direct: EA = address part. Indirect: EA = M[address part]. <span class="src">[ Mano §5-1; unit2 deck p.10]</span>
- **Accumulator (AC)** — the single processor register of a one-register computer; the operation is performed with the memory operand and AC. <span class="src">[ Mano §5-1]</span>

:::key Method — write it this way in the exam
**A. Basic computer (BC) instruction formats** — memory 4096 × 16, so 12 address bits; 16-bit instruction. <span class="src">[ Mano §5-3 Fig. 5-5; unit2 deck p.9, p.17]</span>

| Type | Bits 15 | 14–12 | 11–0 | Hex range |
|---|---|---|---|---|
| Memory-reference (MRI) | I | opcode 000 … 110 | address | 0xxx–6xxx (I = 0), 8xxx–Exxx (I = 1) |
| Register-reference | 0 | 111 | register operation (one bit per instruction) | 7xxx |
| Input–output | 1 | 111 | I/O operation (one bit per instruction) | Fxxx |

**B. The 25 BC instructions** <span class="src">[ Mano Table 5-2; unit2 deck p.18]</span>

| Symbol | I = 0 | I = 1 | Description |
|---|---|---|---|
| AND | 0xxx | 8xxx | AND memory word to AC |
| ADD | 1xxx | 9xxx | Add memory word to AC |
| LDA | 2xxx | Axxx | Load AC from memory |
| STA | 3xxx | Bxxx | Store content of AC into memory |
| BUN | 4xxx | Cxxx | Branch unconditionally |
| BSA | 5xxx | Dxxx | Branch and save return address |
| ISZ | 6xxx | Exxx | Increment and skip if zero |
| CLA | 7800 | | Clear AC |
| CLE | 7400 | | Clear E |
| CMA | 7200 | | Complement AC |
| CME | 7100 | | Complement E |
| CIR | 7080 | | Circulate right AC and E |
| CIL | 7040 | | Circulate left AC and E |
| INC | 7020 | | Increment AC |
| SPA | 7010 | | Skip next instruction if AC positive |
| SNA | 7008 | | Skip next instruction if AC negative |
| SZA | 7004 | | Skip next instruction if AC zero |
| SZE | 7002 | | Skip next instruction if E is 0 |
| HLT | 7001 | | Halt computer |
| INP | F800 | | Input character to AC |
| OUT | F400 | | Output character from AC |
| SKI | F200 | | Skip on input flag |
| SKO | F100 | | Skip on output flag |
| ION | F080 | | Interrupt on |
| IOF | F040 | | Interrupt off |

**C. Decoding a 16-bit instruction** <span class="src">[ Mano §5-3, Table 5-2]</span>

1. Write it in hex (group 4 bits).
2. Bits 14–12 = opcode. If ≠ 111 → MRI: bit 15 = I, bits 11–0 = address; name from the table.
3. If opcode = 111: bit 15 = 0 → register-reference, bit 15 = 1 → I/O; the single 1 among bits 11–0 names the instruction (hex code in the table).
4. State in RTL what it does (direct: uses M[address]; indirect: M[M[address]]).

**D. Bit-counting form ("how many bits in each field")** <span class="src">[ Mano §5-1, Problem 5-1]</span>

1. Address bits = k where memory words = 2ᵏ (use 1K = 2¹⁰, so 256K = 2⁸ × 2¹⁰ = 2¹⁸).
2. Register-code bits = log₂(number of registers).
3. Mode bit I = 1 bit (if present).
4. Opcode bits = word length − (I + register code + address).
5. Draw the format box with the bit count under each field; memory address inputs = k, data inputs = word length.

**E. "How many instructions can be encoded"** <span class="src">[ Mano §5-1; Mano §5-3; unit2 deck p.17]</span>

1. n opcode bits → 2ⁿ distinct opcodes (Mano: 64 operations need 6 bits).
2. If one opcode value is reserved to mean "not a memory reference" (BC: 111), MRIs = 2ⁿ − 1 (BC: 7).
3. With the reserved opcode, each bit of the address field can name one instruction (BC: 12 register-reference with I = 0; I/O with I = 1, 6 used of 12 possible).
4. BC total = 7 + 12 + 6 = 25.
:::

### Worked example

Cover the solution. Try it on paper first (even a wrong attempt helps), then read the solution line by line.

:::q D1-T6-01 · 3 marks · ETE-2026-11 A2
Memory 256K words × 32 bits. Instruction in one word: indirect bit, opcode, register code for one of 64 registers, address part. Bits in (i) opcode (ii) register code (iii) address? (Same as ETE-2026-05 A3, A2 Q1 = Mano 5-1, which also asks: draw the format; how many bits in the data and address inputs of the memory?)
:::

**Solution**

(iii) Address part: 256K = 2⁸ × 2¹⁰ = 2¹⁸ ⇒ **18 bits**
(ii) Register code: 64 = 2⁶ ⇒ **6 bits**
Indirect bit: **1 bit**
(i) Opcode = 32 − 1 − 6 − 18 ⇒ **7 bits**

| I | Opcode | Register | Address |
|---|---|---|---|
| 1 | 7 | 6 | 18 |

Total = 1 + 7 + 6 + 18 = 32 bits.
Memory: **address inputs = 18**, **data inputs = 32**.

### Test yourself — real exam / assignment questions (must do)

On paper, book closed. Answers at the back of this PDF.

:::q Test D1-T6-02 · 4 marks · A2 Q4 (Mano 5-6; MTE-2026-09 Q2 = part a)
Consider the instruction formats of the basic computer and the list of instructions. For each of the following 16-bit instructions give the equivalent four-digit hexadecimal code and explain in your own words what the instruction is going to perform. a. 0001 0000 0010 0100  b. 1011 0001 0010 0100  c. 0111 0000 0010 0000
:::

:::q Test D1-T6-03 · 3 marks · MTE-2026-09 Q5 (Mano 5-2)
What is the difference between a direct and an indirect address instruction? How many references to memory are needed for each type of instruction to bring an operand into a processor register?
:::

:::q Test D1-T6-04 · 5 marks · ETE-2025-05 B4 (Mano 5-16 b)
A computer uses a memory of 65,536 words with eight bits in each word. It has the following registers: PC, AR, TR (16 bits each), and AC, DR, IR (eight bits each). A memory-reference instruction consists of three words: an 8-bit operation-code (one word) and a 16-bit address (in the next two words). All operands are eight bits. There is no indirect bit. Draw a diagram showing the placement in memory of a typical three-word instruction and the corresponding 8-bit operand. Support your answer with a suitable example.
:::

### Extra practice — same question types from the textbook (do if time allows)

:::q Extra D1-T6-05 · 4 marks · twin of ETE-2026-11 A2 + Mano §5-3 encoding
A memory unit has 64K words of 24 bits. An instruction occupies one word: an indirect bit, an opcode and an address part. (a) Bits in the address part and the opcode? (b) How many distinct opcodes can be encoded? (c) If, as in the basic computer, the all-ones opcode is reserved for register-reference (I = 0) and I/O (I = 1) instructions in which each bit of the address field specifies one operation, how many memory-reference, register-reference and I/O instructions can the computer have at most?
:::

<div style="page-break-before:always"></div>

## D1-T7 Timing, instruction cycle, execution

:::note From Digital Electronics — what you already know
SC is the DE 4-bit binary counter with synchronous clear (CLR beats INR), and T₀ … T₁₅ are the outputs of a DE 4×16 decoder on it; D₀ … D₇ come from a 3×8 decoder on the opcode bits.
:::

### Words you need

- **Master clock** — clock pulses go to all flip-flops and registers; a pulse changes a register only when that register is enabled by a control signal. <span class="src">[ Mano §5-4]</span>
- **Hardwired control** — control logic built from gates, flip-flops, decoders; fast; changes need rewiring. **Microprogrammed control** — control information stored in a control memory; changes by updating the microprogram. <span class="src">[ Mano §5-4; unit2 deck p.20]</span>
- **Sequence counter (SC)** — 4-bit counter, incremented or cleared synchronously; its outputs go to a 4×16 decoder giving timing signals T₀ … T₁₅. Only one Tᵢ is 1 at a time, for one clock cycle. <span class="src">[ Mano §5-4, Fig. 5-6; unit2 deck p.21–22]</span>
- **Operation decoder** — 3×8 decoder on IR(12–14) giving D₀ … D₇; the subscript = the binary value of the opcode. <span class="src">[ Mano §5-4]</span>
- **I flip-flop** — holds bit 15 of the instruction. <span class="src">[ Mano §5-4]</span>
- **Control function** — Boolean condition (e.g. D₃T₄) that triggers a microoperation at the next positive clock edge. Example D₃T₄: SC ← 0. <span class="src">[ Mano §5-4]</span>
- **Instruction cycle** — 1. fetch an instruction from memory; 2. decode it; 3. read the effective address from memory if the instruction has an indirect address; 4. execute; then back to 1. <span class="src">[ Mano §5-5; unit2 deck p.23]</span>
- **r = D₇I′T₃** (register-reference), **p = D₇IT₃** (input–output), **Bᵢ = IR(i)**. <span class="src">[ Mano §5-5 Table 5-3, §5-7 Table 5-5; unit2 deck p.26, p.33]</span>
- **Interrupt flip-flop R** — R = 0: instruction cycle; R = 1: interrupt cycle. **IEN** — interrupt enable flip-flop. **FGI / FGO** — input / output flags. <span class="src">[ Mano §5-7; unit2 deck p.31, p.36]</span>
- **Interrupt cycle** — a hardware implementation of a branch-and-save-return-address operation: return address saved in M[0], control goes to address 1. <span class="src">[ Mano §5-7; unit2 deck p.36]</span>

:::key Method — write it this way in the exam
**A. Timing** <span class="src">[ Mano §5-4, Fig. 5-7; unit2 deck p.22]</span>

1. SC responds to the positive clock transition; Tᵢ is active for one whole clock cycle.
2. A statement "Tᵢ: X ← Y" sets up the path during Tᵢ; the transfer happens at the positive edge that ends Tᵢ; the same edge increments SC.
3. "SC ← 0" makes T₀ the next timing signal instead of Tᵢ₊₁. If SC is incremented we do not write SC ← SC + 1.
4. Memory read/write starts at the rising edge of a timing signal and finishes before the next positive edge (no wait cycles in the BC).

**B. Fetch and decode** (with interrupt, T replaced by R′T) <span class="src">[ Mano §5-5, §5-7, Table 5-6; unit2 deck p.24, p.37]</span>

- R′T₀: AR ← PC (S₂S₁S₀ = 010, LD(AR))
- R′T₁: IR ← M[AR], PC ← PC + 1 (S₂S₁S₀ = 111, memory read, LD(IR), INR(PC))
- R′T₂: D₀ … D₇ ← Decode IR(12–14), AR ← IR(0–11), I ← IR(15)

**C. Type of instruction at T₃** <span class="src">[ Mano §5-5 Fig. 5-9; unit2 deck p.25]</span>

- D₇′IT₃: AR ← M[AR] (indirect: EA read from memory)
- D₇′I′T₃: nothing (direct: EA already in AR)
- D₇I′T₃: execute a register-reference instruction
- D₇IT₃: execute an input–output instruction

**D. Memory-reference execution (starts at T₄)** <span class="src">[ Mano §5-6 Table 5-4, Table 5-6; unit2 deck p.27–30, p.40]</span>

| Instr | Microoperations |
|---|---|
| AND | D₀T₄: DR ← M[AR]; D₀T₅: AC ← AC ∧ DR, SC ← 0 |
| ADD | D₁T₄: DR ← M[AR]; D₁T₅: AC ← AC + DR, E ← Cout, SC ← 0 |
| LDA | D₂T₄: DR ← M[AR]; D₂T₅: AC ← DR, SC ← 0 |
| STA | D₃T₄: M[AR] ← AC, SC ← 0 |
| BUN | D₄T₄: PC ← AR, SC ← 0 |
| BSA | D₅T₄: M[AR] ← PC, AR ← AR + 1; D₅T₅: PC ← AR, SC ← 0 |
| ISZ | D₆T₄: DR ← M[AR]; D₆T₅: DR ← DR + 1; D₆T₆: M[AR] ← DR, if (DR = 0) then (PC ← PC + 1), SC ← 0 |

Deck erratum: unit2 deck p.29 prints ISZ's last step as "D₆T₄"; it must be **D₆T₆** (deck's own flowchart p.30 and p.40, Mano Table 5-6).

**E. Register-reference execution (r = D₇I′T₃; all end with r: SC ← 0)** <span class="src">[ Mano Table 5-3; unit2 deck p.26]</span>

| Instr | Control | Microoperation |
|---|---|---|
| CLA | rB₁₁ | AC ← 0 |
| CLE | rB₁₀ | E ← 0 |
| CMA | rB₉ | AC ← AC′ |
| CME | rB₈ | E ← E′ |
| CIR | rB₇ | AC ← shr AC, AC(15) ← E, E ← AC(0) |
| CIL | rB₆ | AC ← shl AC, AC(0) ← E, E ← AC(15) |
| INC | rB₅ | AC ← AC + 1 |
| SPA | rB₄ | if (AC(15) = 0) then (PC ← PC + 1) |
| SNA | rB₃ | if (AC(15) = 1) then (PC ← PC + 1) |
| SZA | rB₂ | if (AC = 0) then (PC ← PC + 1) |
| SZE | rB₁ | if (E = 0) then (PC ← PC + 1) |
| HLT | rB₀ | S ← 0 (S = start–stop flip-flop) |

I/O (p = D₇IT₃; p: SC ← 0): pB₁₁ INP: AC(0–7) ← INPR, FGI ← 0; pB₁₀ OUT: OUTR ← AC(0–7), FGO ← 0; pB₉ SKI: if (FGI = 1) then (PC ← PC + 1); pB₈ SKO: if (FGO = 1) then (PC ← PC + 1); pB₇ ION: IEN ← 1; pB₆ IOF: IEN ← 0. <span class="src">[ Mano Table 5-5; unit2 deck p.33]</span>

**F. Interrupt** <span class="src">[ Mano §5-7; unit2 deck p.36–37]</span>

- T₀′T₁′T₂′(IEN)(FGI + FGO): R ← 1
- RT₀: AR ← 0, TR ← PC
- RT₁: M[AR] ← TR, PC ← 0
- RT₂: PC ← PC + 1, IEN ← 0, R ← 0, SC ← 0
- Address 1 holds a BUN to the service routine; the routine ends with ION and then BUN 0 indirect (return address read from M[0]).

**G. Full flowchart** — start: SC ← 0, IEN ← 0, R ← 0; R = 0 → fetch/decode (R′T₀ … R′T₂) → D₇? → I? → four paths; R = 1 → RT₀, RT₁, RT₂. [[fig:bc-flowchart|Flowchart for computer operation]] <span class="src">[ Mano Fig. 5-15; unit2 deck p.39]</span>

**H. Trace method (given PC, memory, AC → register values)** <span class="src">[ Mano Problems 5-9 to 5-12]</span>

1. T₀: AR = PC. T₁: IR = M[AR], PC = PC + 1. T₂: decode IR: I = bit 15, opcode = bits 14–12, AR = bits 11–0.
2. T₃: if I = 1, AR = M[AR] (12 low bits).
3. Execute per table D or E; do any addition in binary/hex column by column, carry out → E.
4. Report every asked register at the end; SC = 0000 at the end of the cycle.
:::

### Worked example

Cover the solution. Try it on paper first (even a wrong attempt helps), then read the solution line by line.

:::q D1-T7-01 · 10 marks · A2 Q7 (Mano 5-12; = MTE-2026-09 Q6)
The content of PC in the basic computer is 3AF (all numbers in hexadecimal). The content of AC is 7EC3. The content of memory at address 3AF is 932E. The content of memory at address 32E is 09AC. The content of memory at address 9AC is 8B9F. a. What is the instruction that will be fetched and executed next? b. Show the binary operation that will be performed in the AC when the instruction is executed. c. Give the contents of registers PC, AR, DR, AC and IR in hexadecimal and the values of E, I and the sequence counter SC in binary at the end of the instruction cycle.
:::

**Solution**

a. T₀: AR ← PC = 3AF. T₁: IR ← M[3AF] = 932E, PC ← 3B0.
932E = **1**001 0011 0010 1110 → I = 1, opcode 001 = **ADD**, address 32E → **ADD indirect** (AC ← AC + M[M[32E]]).
T₂: AR ← 32E, I ← 1. T₃ (D₇′IT₃): AR ← M[32E] = 09AC → AR = 9AC (effective address).
T₄ (D₁T₄): DR ← M[9AC] = 8B9F.
b. T₅ (D₁T₅): AC ← AC + DR, E ← Cout
```
  0111 1110 1100 0011   AC = 7EC3
+ 1000 1011 1001 1111   DR = 8B9F
─────────────────────
1 0000 1010 0110 0010   AC = 0A62, E = 1
```
c.

| PC | AR | DR | AC | IR | E | I | SC |
|---|---|---|---|---|---|---|---|
| 3B0 | 9AC | 8B9F | 0A62 | 932E | 1 | 1 | 0000 |

### Test yourself — real exam / assignment questions (must do)

On paper, book closed. Answers at the back of this PDF.

:::q Test D1-T7-02 · 10 marks · A2 Q6 (Mano 5-9) + Mano 5-7
The content of AC in the basic computer is hexadecimal A937 and the initial value of E is 1. Determine the contents of AC, E, PC, AR and IR in hexadecimal after the execution of the CLA instruction. Repeat 11 more times, starting from each one of the register-reference instructions. The initial value of PC is hexadecimal 021. (Also: what two instructions are needed to set E to 1?)
:::

:::q Test D1-T7-05 · 10 marks · A2 Q5 (Mano 5-8)
In the context of a basic computer, with the help of a timing diagram explain the working of the microoperation C₇T₃: SC ← 0. (Mano: C₇ is activated with the positive clock transition associated with T₁.)
:::

:::q Test D1-T7-06 · 10 marks · A2 Q8 (Mano 5-16 c)
A computer uses a memory of 65,536 words with eight bits in each word. It has the registers PC, AR, TR (16 bits each), and AC, DR, IR (eight bits each). A memory-reference instruction consists of three words: an 8-bit operation code (one word) and a 16-bit address (in the next two words). All operands are eight bits. There is no indirect bit. List the sequence of microoperations for fetching a memory-reference instruction and then placing the operand in DR. Start from timing signal T₀.
:::

### Extra practice — same question types from the textbook (do if time allows)

:::q Extra D1-T7-03 · 10 marks · Mano 5-10
An instruction at address 021 in the basic computer has I = 0, an operation code of the AND instruction, and an address part equal to 083 (all numbers in hexadecimal). The memory word at address 083 contains the operand B8F2 and the content of AC is A937. Go over the instruction cycle and determine the contents of PC, AR, DR, AC and IR at the end of the execute phase. Repeat the problem six more times starting with an operation code of another memory-reference instruction.
:::

:::q Extra D1-T7-04 · 10 marks · Mano 5-11
Show the contents in hexadecimal of registers PC, AR, DR, IR and SC of the basic computer when an ISZ indirect instruction is fetched from memory and executed. The initial content of PC is 7FF. The content of memory at address 7FF is EA9F. The content of memory at address A9F is 0C35. The content of memory at address C35 is FFFF. Give the answer in a table with five columns, one for each register, and a row for each timing signal. Show the contents of the registers after the positive transition of each clock pulse.
:::

:::q Extra D1-T7-07 · 8 marks · deck unit2 p.37 example (Mano Fig. 5-14) + Mano 5-18
(a) An interrupt occurs and R is set to 1 while the basic computer is executing the instruction at address 255. An I/O service program starts at address 1120 and address 1 holds BUN 1120. List the register transfers of the interrupt cycle and give the contents of PC and M[0] after it; explain how control returns to the main program. (b) An output program resides in memory starting from address 2300. It is executed after the computer recognizes an interrupt when FGO becomes 1 (while IEN = 1). What instruction must be placed at address 1? What must be the last two instructions of the output program?
:::

<div style="page-break-before:always"></div>

## D1-T8 Control gates of registers, memory and bus

:::note From Digital Electronics — what you already know
LD/INR/CLR are the DE counter-with-parallel-load inputs; each control function is an AND gate (minterm-like product) and each input is the OR of those products (SOP); S₂S₁S₀ come from a DE 8×3 encoder driving the select lines of the bus multiplexers.
:::

### Words you need

- **Control logic gates** — the combinational circuit whose inputs are D₀…D₇, T₀…T₁₅, I, IR(0–11), AC (sign and zero), DR (zero) and the seven flip-flops; its outputs drive: the inputs of the nine registers, memory read/write, set/clear/complement of flip-flops, S₂S₁S₀ of the bus, and the AC adder-and-logic circuit. <span class="src">[ Mano §5-9; unit2 deck p.42]</span>
- **LD / INR / CLR** — load (parallel transfer from bus or adder), increment, clear inputs of a register (Mano Fig. 2-11 type, 74163-like). Clear has priority over load and increment. <span class="src">[ Mano §5-9, §2-6 Table 2-5]</span>
- **Bus select encoder** — x₁ … x₇ = 1 when AR, PC, DR, AC, IR, TR, memory must drive the bus; an 8×3 encoder turns them into S₂S₁S₀. <span class="src">[ Mano §5-9 Table 5-7, Fig. 5-18; unit2 deck p.45]</span>
- **Bus select codes** — S₂S₁S₀: 000 none, 001 AR, 010 PC, 011 DR, 100 AC, 101 IR, 110 TR, 111 memory. <span class="src">[ Mano Fig. 5-4, Table 5-7; unit2 deck p.16]</span>

:::key Method — write it this way in the exam
**A. Control gates of a register (scan-and-OR)** <span class="src">[ Mano §5-9; unit2 deck p.43]</span>

1. Scan the full list of register transfers (Table 5-6) for every statement whose destination is the register.
2. Classify each: transfer from bus/adder → LD; R ← R + 1 → INR; R ← 0 → CLR.
3. LD = OR of the control functions of the LD statements; same for INR, CLR. Conditional statements ("if (DR = 0) then …") AND the condition into the term.
4. Factor common terms to minimize gates (e.g. (D₀ + D₁ + D₂ + D₆)T₄; r and p shared).
5. Draw: one AND gate per term, one OR per input, output → LD / INR / CLR of the register.
Worked by the deck: LD(AR) = R′T₀ + R′T₂ + D₇′IT₃; CLR(AR) = RT₀; INR(AR) = D₅T₄. [[fig:ar-gates|Control gates associated with AR]]

**B. Memory read / write** <span class="src">[ Mano §5-9]</span>

- Read: every statement with "← M[AR]": Read = R′T₁ + D₇′IT₃ + (D₀ + D₁ + D₂ + D₆)T₄.
- Write: every statement "M[AR] ←": Write = D₃T₄ + D₅T₄ + D₆T₆ + RT₁.

**C. Bus select (S₂S₁S₀)** <span class="src">[ Mano §5-9 Table 5-7; unit2 deck p.45]</span>

1. For each register, list the statements in which it is the **source** placed on the bus → xᵢ = OR of their control functions. (Transfers that go through the adder-and-logic circuit, e.g. AC ← DR, AC ← AC + DR, do not use the bus.)
2. Encoder: S₀ = x₁ + x₃ + x₅ + x₇; S₁ = x₂ + x₃ + x₆ + x₇; S₂ = x₄ + x₅ + x₆ + x₇.
3. x₇ (memory) = Read expression (the same gates drive memory Read).

**D. Single flip-flop control** — use the excitation table of the named flip-flop (see D1-T4 method): table Condition | Operation | needed J K → collect. <span class="src">[ Mano §5-9 "Control of Single Flip-flops", Table 1-3]</span>
:::

### Worked example

Cover the solution. Try it on paper first (even a wrong attempt helps), then read the solution line by line.

:::q D1-T8-01 · 10 marks · A2 Q10 (Mano 5-21)
Derive the control gates associated with the program counter PC in the basic computer. Draw the logic diagram of the gates and show how the output is connected to the LD, INR and CLR inputs of PC. Minimize the number of gates.
:::

**Solution**

Statements that change PC (Table 5-6):

| Control function | Microoperation | Input |
|---|---|---|
| R′T₁ | PC ← PC + 1 (fetch) | INR |
| RT₁ | PC ← 0 | CLR |
| RT₂ | PC ← PC + 1 | INR |
| D₄T₄ | PC ← AR (BUN) | LD |
| D₅T₅ | PC ← AR (BSA) | LD |
| D₆T₆ | if (DR = 0) then PC ← PC + 1 (ISZ) | INR |
| rB₄ | if (AC(15) = 0) then PC ← PC + 1 (SPA) | INR |
| rB₃ | if (AC(15) = 1) then PC ← PC + 1 (SNA) | INR |
| rB₂ | if (AC = 0) then PC ← PC + 1 (SZA) | INR |
| rB₁ | if (E = 0) then PC ← PC + 1 (SZE) | INR |
| pB₉ | if (FGI = 1) then PC ← PC + 1 (SKI) | INR |
| pB₈ | if (FGO = 1) then PC ← PC + 1 (SKO) | INR |

r = D₇I′T₃, p = D₇IT₃.

- **LD(PC) = D₄T₄ + D₅T₅**
- **CLR(PC) = RT₁**
- **INR(PC) = R′T₁ + RT₂ + D₆T₆(DR = 0) + r[B₄AC(15)′ + B₃AC(15) + B₂(AC = 0) + B₁E′] + p[B₉FGI + B₈FGO]**
(DR = 0) and (AC = 0) are 16-input NOR gates on DR and AC. Minimization: r and p are factored out, so each is used once.
[[fig:pc-gates|Control gates associated with PC]]
Warning: the solutions manual prints "RT₇" and "rB₄ + (AC15)′"; correct terms are **RT₂** and **rB₄AC(15)′**.

### Test yourself — real exam / assignment questions (must do)

On paper, book closed. Answers at the back of this PDF.

:::q Test D1-T8-02 · 3 marks · ETE-2026-11 A3 (= A2 Q2 = Mano 5-3)
The following control inputs are active in the common bus system taught in class. For each case give the register transfer executed at the next clock transition.

| | S₂S₁S₀ | LD of | Memory | Adder |
|---|---|---|---|---|
| a | 111 | IR | Read | — |
| b | 110 | PC | — | — |
| c | 100 | DR | Write | — |
| d | 000 | AC | — | Add |
(Nov-2026 paper asks a and b only.)
:::

:::q Test D1-T8-03 · 10 marks · A2 Q3 (Mano 5-4)
The following register transfers are to be executed in the system of Fig. 5-4. For each transfer specify (1) the binary value of S₂S₁S₀; (2) the register whose LD control input must be active (if any); (3) a memory read or write (if needed); (4) the operation in the adder and logic circuit (if any). a. AR ← PC  b. IR ← M[AR]  c. M[AR] ← TR  d. AC ← DR, DR ← AC (done simultaneously)
:::

### Extra practice — same question types from the textbook (do if time allows)

:::q Extra D1-T8-04 · 8 marks · Mano 5-22 + Mano §5-9 (Read) + Mano 5-25
(a) Derive the control gates for the write input of the memory in the basic computer. (b) Derive the read input of memory. (c) Derive the Boolean expression for the gate structure that clears SC to 0; show how the output is connected to the INR and CLR inputs of SC.
:::

:::q Extra D1-T8-05 · 8 marks · Mano 5-24 + Mano §5-9 Table 5-7 (deck unit2 p.45)
Derive the Boolean expression for x₂ (Table 5-7) and show that x₂ can be generated with one AND gate and one OR gate. Also give x₁ and the encoder equations for S₂, S₁, S₀.
:::

:::q Extra D1-T8-06 · 8 marks · Mano 5-23 + deck unit2 p.44
(a) Show the complete logic of the interrupt flip-flop R in the basic computer. Use a JK flip-flop and minimize the number of gates. (b) Give the control inputs of IEN (JK).
:::

:::q Extra D1-T8-07 · 8 marks · deck unit2 p.46–47 (Mano §5-10, Fig. 5-20)
Derive the gate structure that controls the LD, INR and CLR inputs of AC in the basic computer.
:::

<div style="page-break-before:always"></div>

## D1-T9 Single-bus CPU control sequences

:::note From Digital Electronics — what you already know
The internal bus is the DE tri-state/MUX bus (one source enabled, any destination loaded); the Select4/SelectY MUX is a DE 2×1 multiplexer; Y and Z are DE registers with load (Yin, Zin) and tri-state output (Zout).
:::

### Words you need

- **Single-bus organization** — the processor registers (PC, MAR, MDR, IR, Y, Z, TEMP, R0 … Rn−1) and the ALU are connected to one internal processor bus; only one register can put data on the bus per step. <span class="src">[ chat-pack §0, §1 B2 notation; Hamacher not available]</span>
- **MAR / MDR** — memory address register (drives the memory address lines) / memory data register (connects to both the internal bus and the memory data lines). <span class="src">[ chat-pack §1 B2]</span>
- **Y, Z** — Y holds one ALU operand; Z holds the ALU result. **Select4 / SelectY** — the MUX at the ALU's A input passes the constant 4 or the content of Y. <span class="src">[ chat-pack §7 make-up B2]</span>
- **Riin / Riout** — control signals that load register Ri from the bus / put Ri on the bus. <span class="src">[ chat-pack §1 B2, §7 make-up B2]</span>
- **Read / Write** — start a memory read / write at the address in MAR. **MDRinE / MDRoutE** — MDR loads from / drives the external memory data lines. <span class="src">[ chat-pack §1 B2]</span>
- **MFC / WMFC** — memory function completed (signal from memory) / wait for MFC: the step is extended until memory answers. <span class="src">[ chat-pack §1 B2]</span>
- **End** — last step of an instruction; control starts a new fetch. <span class="src">[ chat-pack §7 make-up B2]</span>

:::key Method — write it this way in the exam
1. Each step = signals active in one clock cycle; at most one "out" signal per step (one bus).
2. **Fetch (every instruction):** 1: PCout, MARin, Read, Select4, Add, Zin; 2: Zout, PCin, Yin, WMFC; 3: MDRout, IRin. <span class="src">[ chat-pack §7 make-up B2]</span>
3. **Memory read** of word at [Ri]: Riout, MARin, Read → MDRinE, WMFC → MDRout, Rjin. <span class="src">[ chat-pack §1 B2]</span>
4. **ALU op**: first operand → Y (Rout, Yin); second operand on the bus with SelectY, Add (or Sub …), Zin; then Zout, Rdestin. <span class="src">[ chat-pack §7 make-up B2 step 4–5 pattern]</span>
5. **Branch**: Y already holds the updated PC (fetch step 2); Offset-field-of-IRout, Add, Zin; Zout, PCin, End. Conditional: add "If condition false then End" to the add step. <span class="src">[ chat-pack §7 make-up B2]</span>
6. Present as a table Step | Signals, then one line per step saying what happens; draw the datapath (and a timing diagram if asked).
:::

### Worked example

Cover the solution. Try it on paper first (even a wrong attempt helps), then read the solution line by line.

:::q D1-T9-01 · 8 marks · ETE-2026-05 B2
With the help of a timing diagram explain the following operation. Move [R1],R2
:::

**Solution**

Move [R1],R2: read the memory word whose address is in R1 and load it into R2 (R2 ← [[R1]]). Single-bus datapath with MAR, MDR, PC, IR, Y, Z, TEMP.
[[fig:single-bus-datapath|Single-bus organization of the processor]]

| Step | Signals |
|---|---|
| 1 | R1out, MARin, Read |
| 2 | MDRinE, WMFC |
| 3 | MDRout, R2in |

- Step 1: R1 drives the bus, MAR loads the address; Read starts a memory read.
- Step 2: MDR loads from the memory data lines (MDRinE); the processor waits (WMFC) until memory raises MFC.
- Step 3: MDR drives the bus, R2 loads the word.
[[fig:mem-read-timing|Timing of the memory read for Move [R1],R2]]
If asked as a complete instruction: first the fetch steps (1: PCout, MARin, Read, Select4, Add, Zin; 2: Zout, PCin, Yin, WMFC; 3: MDRout, IRin), then steps 4–6 = steps 1–3 above, with End in step 6.

### Test yourself — real exam / assignment questions (must do)

On paper, book closed. Answers at the back of this PDF.

:::q Test D1-T9-02 · 8 marks · MAKEUP-2026-06 B2
Write down the control signals with proper steps and illustrations for the execution of Unconditional Jump instruction on a single bus architecture.
:::

### Extra practice — same question types from the textbook (do if time allows)

:::q Extra D1-T9-03 · 4 marks · twin of MAKEUP-2026-06 B2 (conditional form)
Write the control steps for a conditional branch "Branch if negative (N = 1)" on the single-bus processor.
:::

:::q Extra D1-T9-04 · 4 marks · twin of ETE-2026-05 B2 (write form)
Write the control signals for Move R2,[R1] (store R2 into the memory word whose address is in R1) on the single-bus processor.
:::

:::q Extra D1-T9-05 · 4 marks · twin of MAKEUP-2026-06 B2 (ALU form)
Write the control signals for the register-only operation R3 ← R1 + R2 on the single-bus processor (execution steps only).
:::

<!--ANSWERS-->
# Answers

Check each answer step by step, not just the final line: the examiner marks the method.

## D1-T1 The trunk: what a computer is

### D1-T1-02 · 12 marks · A1 Q1

- (i) **Digital computer**: a digital system that performs various computational tasks, with information represented by variables that take a limited number of discrete values (binary 0, 1).
- (ii) **Computer architecture**: the structure and behaviour of the computer as seen by the user — information formats, instruction set, registers, data types, addressing modes. It describes *what* the computer does.
- (iii) **Computer organization**: the way the hardware components operate and are connected together to realise the architecture — circuits, control signals, adders, peripherals. It describes *how* it does it.
- (iv) **Microarchitecture**: another name for the organization — the specific implementation of an instruction set architecture (datapath, control).
- (v) **Microoperation**: an elementary operation performed on data stored in registers in one clock pulse, e.g. shift, load, clear, increment.
- (vi) **RTL**: a symbolic notation for describing the microoperation transfers among registers, e.g. P: R2 ← R1.

### D1-T1-03 · 4 marks · A1 Q2

| Computer architecture | Computer organization |
|---|---|
| what the computer does | how it does it |
| functional behaviour | structural relationship |
| high-level design issue | low-level design issue |
| also called instruction set architecture | also called microarchitecture |
| instruction set, registers, data types, addressing modes | circuit designs, peripherals, adders, control signals |
| decided first | comes after the architecture |

### D1-T1-04 · 10 marks · A1 Q4

A computer has 5 functionally independent main parts:

[[fig:fig-functional-units|Functional units of a computer]]

1. **Input unit** — accepts program and data, e.g. keyboard; a key press is translated into its binary code and sent to memory or processor.
2. **Memory unit** — stores programs and data. Primary storage: fast, electronic speed, holds the program while it runs (RAM: any location reached in a short fixed time). Secondary storage: large amounts, e.g. magnetic and optical disks.
3. **ALU** — performs arithmetic and logic operations on operands brought into processor registers.
4. **Output unit** — sends processed results to the outside world, e.g. printer, display.
5. **Control unit** — controls the other units: sends control signals (read/write) and timing signals that decide when each action takes place, and senses their states.

Processor (CPU) = ALU + control unit.

### D1-T1-05 · 10 marks · A1 Q6

Features of von Neumann: stored-program concept (program kept in memory in binary, like data); instructions executed sequentially; CPU + memory + I/O; one shared path between CPU and memory.

| von Neumann | Harvard |
|---|---|
| one memory for program and data | separate program and data memories |
| one shared bus | separate buses |
| fetch and data access take turns (von Neumann bottleneck) | fetch and data access at the same time |
| simpler, cheaper | faster, more hardware |
| general-purpose PCs | DSPs, microcontrollers, split L1 caches |

### D1-T1-06 · 10 marks · A1 Q20

(i) **RISC** (reduced instruction set computer) reduces execution time by simplifying the instruction set:

1. relatively few instructions
2. relatively few addressing modes
3. memory access limited to load and store instructions
4. all operations done within the registers of the CPU
5. fixed-length, easily decoded instruction format
6. single-cycle instruction execution
7. hardwired rather than microprogrammed control
Example: Berkeley RISC I, RISC-V, ARM.

(ii) **CISC** (complex instruction set computer) tries to provide one machine instruction for each high-level-language statement:

1. a large number of instructions (typically 100–250)
2. some instructions that perform specialised tasks and are used infrequently
3. a large variety of addressing modes (typically 5–20)
4. variable-length instruction formats
5. instructions that manipulate operands in memory
Example: VAX, IBM 370, 8086 (x86).

### D1-T1-07 · 10 marks · A1 Q3

| Gen | Period (approx.) | Technology | Machines | People |
|---|---|---|---|---|
| 1 | 1945–56 | vacuum tubes, machine language | ENIAC, EDVAC, UNIVAC I | Eckert & Mauchly, von Neumann |
| 2 | 1956–64 | transistors, magnetic core, assembly + FORTRAN | IBM 7090, TX-0 | Bardeen, Brattain, Shockley; Backus |
| 3 | 1964–71 | ICs (SSI/MSI), operating systems | IBM System/360 | Kilby, Noyce |
| 4 | 1971–80s | LSI/VLSI, microprocessor, PCs | Intel 4004, IBM PC | Hoff, Faggin |
| 5 | 1980s– | ULSI, parallel processing, AI | Japan FGCS project | — |

### D1-T1-08 · 2 marks · ETE-2026-05 A1

**(d) ENIAC.**

### D1-T1-09 · 10 marks · A1 Q5

Three ways:

1. **By size**: personal computer, notebook, workstation, mainframe/enterprise system, server, supercomputer (increasing size, speed, cost).
2. **By data handled**: analog (continuous quantities), digital (discrete/binary values), hybrid (both).
3. **By purpose**: general-purpose (any program can be loaded) and special-purpose / embedded (one fixed task, e.g. a washing-machine controller).

### D1-T1-10 · 5 marks · SPL Q1–Q5

1. The **von Neumann** (stored-program) model.
2. CPU (ALU + control unit), memory, input/output.
3. Word length = number of bits the CPU processes as one unit (register / data-bus width); basic computer 16 bits, 8086 16 bits.
4. Mnemonic = short symbolic name for an opcode, e.g. MOV, ADD.
5. Instruction = a group of bits that tells the computer to perform a specific operation: opcode + address/operand.

### D1-T1-11 · 4 marks · SPL Q11

| Compiler | Interpreter |
|---|---|
| translates the whole program to object code first | translates and executes line by line |
| errors listed after full compilation | stops at the first error |
| fast execution, object file kept | slower, no object file |
| C, C++ | Python, BASIC |

### D1-T1-12 · 4 marks · twin of ETE-2026-05 B2 (register part)

[[fig:fig-single-bus|Single-bus processor datapath]]

- PC: address of the next instruction.
- IR: holds the instruction being executed (to the decoder).
- MAR: holds the address; its output drives the memory address lines.
- MDR: holds the word read from / written to memory; connected to the bus and to the memory data lines.
- Y: holds one ALU operand; the other operand comes from the bus.
- Z: holds the ALU result until it is put on the bus.
- TEMP: temporary storage of intermediate data.

Fetch uses PC, MAR, MDR, IR, Y, Z:

| Step | Signals |
|---|---|
| 1 | PCout, MARin, Read, Select4, Add, Zin |
| 2 | Zout, PCin, Yin, WMFC |
| 3 | MDRout, IRin |

### D1-T1-13 · 4 marks · twin of deck unit2 p.31 + p.42

- SC — 4-bit sequence counter; its 4 × 16 decoder gives timing signals T0–T15; incremented or cleared (SC ← 0).
- E — 1 bit; extended AC bit, takes the end carry of an addition.
- I — 1 bit; takes IR(15), the indirect bit (0 direct, 1 indirect).
- S — 1 bit; start-stop flip-flop, cleared by HLT.
- R — 1 bit; interrupt flip-flop, set when IEN = 1 and (FGI + FGO) = 1 outside T0–T2.
- IEN — 1 bit; interrupt enable, set by ION, cleared by IOF.
- FGI — 1 bit; input flag: 1 when INPR holds a new character, cleared when it is taken into AC.
- FGO — 1 bit; output flag: 1 when the output device is ready, cleared when OUTR is loaded.
FGI and FGO synchronize the timing difference between the I/O device and the computer.

## D1-T2 Register transfer and buses

### D1-T2-02 · 10 marks · ETE-2026-05 C2 (= A1 Q14)

Two ways: (1) multiplexers, (2) three-state buffers + decoder.

**(1) Multiplexers** — four 4 × 1 MUXes (n = 4 bits → 4 MUXes; k = 4 registers → 4 × 1; select lines log₂4 = 2).
[[fig:fig-mux-bus|Bus system for four registers with four 4 × 1 multiplexers]]

- MUX i takes bit i of R0, R1, R2, R3 on its inputs 0, 1, 2, 3.
- The same S1S0 goes to all four MUXes; the four MUX outputs form the 4-line bus.
- The bus is wired to the inputs of every register; the destination's Load decides who receives.

**(2) Three-state buffers + decoder** — one group of 4 buffers per register (16 buffers); bus line i = joined outputs of bit i of every register; a 2 × 4 decoder (with enable) on S1S0 enables exactly one group, the rest are high-impedance; enable = 0 → bus floats.
[[fig:fig-tsb-4reg|Same bus with tri-state buffers and a 2 × 4 decoder]]

Selection table (both designs):

| S1 S0 | Register on bus |
|---|---|
| 00 | R0 |
| 01 | R1 |
| 10 | R2 |
| 11 | R3 |
Example: S1S0 = 11 and Load(R1) = 1 ⇒ R1 ← R3 at the clock edge.

### D1-T2-06 · 4 marks · A1 Q10

- (i) **Register transfer**: content of B copied into A; B unchanged.
- (ii) **Register transfer** (of part of a register): high byte of B, B(8–15), copied into the low byte of A, A(0–7).
- (iii) **Memory transfer – read**: the memory word whose address is in AR is transferred into R1.
- (iv) **Memory transfer – write**: M stands for M[AR]; content of R2 written into the memory word whose address is in AR.

### D1-T2-07 · 4 marks · A1 Q11

**S: AL ← BH**
S is the control function (terminated by a colon). When S = 1, at the next clock edge the high half of register B is copied into the low half of register A; the rest of A and all of B are unchanged. If S = 0 nothing happens.

### D1-T2-08 · 8 marks · A1 Q12 (= Mano 4-1)

**yT2: R2 ← R1, R1 ← R2** (comma = both in the same clock pulse — an exchange).

[[fig:fig-exchange|Hardware for yT2: R2 ← R1, R1 ← R2]]

- AND gate: inputs y, T2; output yT2 → Load of R1 **and** Load of R2.
- n lines R1 outputs → R2 inputs; n lines R2 outputs → R1 inputs; common clock.
- Working: when y = 1 and T2 = 1, both Loads are 1; at the next clock edge each register loads the other's old value (edge-triggered flip-flops read the old outputs before they change), so the contents are exchanged. Otherwise both registers keep their contents.
- Example: R1 = 0101, R2 = 1100, yT2 = 1 → after the edge R1 = 1100, R2 = 0101.

### D1-T2-12 · 5 marks · MTE-2026-09 Q4 (= Mano 4-8)

Control function: x + yT2 ("+" here = OR) → AND gate (y, T2), then OR gate with x; output → Load of AR.
Microoperation: AR + BR ("+" here = arithmetic add) → n-bit adder with inputs AR and BR; sum → AR inputs.

[[fig:fig-x-yT2|Hardware for x + yT2: AR ← AR + BR]]

Working: Load(AR) = 1 when x = 1, or when y = 1 and T2 = 1. Then at the clock edge AR takes AR + BR; otherwise AR is unchanged; BR never changes.
Example (n = 4): AR = 0101, BR = 0011, x = 0, y = 1, T2 = 1 → Load = 0 + 1·1 = 1 → AR = 0101 + 0011 = **1000**. With x = 0, y = 1, T2 = 0 → Load = 0 → AR stays 0101.

### D1-T2-13 · 3 marks · ETE-2026-11 A3

Bus select codes: S2S1S0 = 001 AR, 010 PC, 011 DR, 100 AC, 101 IR, 110 TR, 111 Memory.

- (a) 111 ⇒ memory word (at address in AR) on bus, read, loaded into IR: **IR ← M[AR]**
- (b) 110 ⇒ TR on bus, loaded into PC: **PC ← TR**

### D1-T2-14 · 10 marks · A2 Q2 (= Mano 5-3)

- (a) 111 = memory on bus, Read, LD(IR): **IR ← M[AR]**
- (b) 110 = TR on bus, LD(PC): **PC ← TR**
- (c) 100 = AC on bus; LD(DR) and Write both take the bus value: **DR ← AC, M[AR] ← AC**
- (d) 000 = nothing on the bus; AC loads the adder output, Add uses AC and DR: **AC ← AC + DR** (carry → E)

### D1-T2-15 · 10 marks · A2 Q3 (= Mano 5-4)

| Transfer | S2S1S0 | LD | Memory | Adder/logic |
|---|---|---|---|---|
| a. AR ← PC | 010 | AR | — | — |
| b. IR ← M[AR] | 111 | IR | Read | — |
| c. M[AR] ← TR | 110 | — | Write | — |
| d. AC ← DR, DR ← AC | 100 | AC, DR | — | transfer DR to AC |
(d): AC is on the bus → DR loads it; at the same time DR passes through the adder and logic circuit into AC; both load at the same clock edge.

### D1-T2-16 · 8 marks · A1 Q13

- **Bus**: a path (group of common wires, one per bit) over which information is transferred from any of several sources to any of several destinations, one source at a time.
- **Role**: replaces direct connections — completely connecting n registers needs n(n − 1) sets of lines (O(n²)); with a bus all sources and destinations share one set of n lines; select lines (MUX or decoder + tri-state) choose the source, Load chooses the destination.
- Example: n = 8 registers → 8 × 7 = 56 direct paths, but one common bus.
- Five bus structures: ISA, EISA, PCI, PCI Express, USB (also SCSI, VESA Local Bus).

### D1-T2-17 · 4 marks · SPL Q12

Bus = shared group of lines between CPU, memory and I/O.

- **Address bus**: unidirectional, CPU → memory/I/O, selects the location (8086: 20 lines, 1 MB).
- **Data bus**: bidirectional, carries the data (8086: 16 lines).
- **Control bus**: control and timing signals that set the direction and type of transfer (RD̅, WR̅, M/IO̅, ALE, INTR …).

### D1-T2-18 · 4 marks · A1 Q7(v)

[[fig:fig-reg-load|4-bit register with parallel load]]

- Four D flip-flops A0–A3 with a common clock (and clear).
- In front of each flip-flop a 2 × 1 MUX (two ANDs + OR): Di = Load·Ii + Load′·Ai.
- Load = 1: at the clock edge the inputs I0–I3 are loaded in parallel (this is the "Load" used by every register transfer).
- Load = 0: each flip-flop gets back its own output → contents unchanged even though the clock keeps running.

### D1-T2-03 · 3 marks · Mano 4-6 (= ETE-2025-05 A1)

k = 16 registers, n = 32 bits.

- (a) log₂16 = **4 selection inputs**.
- (b) each MUX selects 1 of 16 → **16 × 1**.
- (c) one MUX per bit → **32 multiplexers**.

### D1-T2-04 · 3 marks · Mano 8-1 (ETE-2026-05 A6 is part a)

- (a) **32 multiplexers, each 16 × 1** (one per bit). (Bus B has another 32.)
- (b) log₂16 = **4** for MUX A and **4** for MUX B.
- (c) decoder **4 inputs, 16 outputs** (4 × 16, one Load per register).
- (d) ALU inputs = 32 + 32 + 1 (carry in) = **65**; outputs = 32 + 1 (carry out) = **33**.
- (e) 35 operations → 2⁶ = 64 ≥ 35 → OPR = 6 bits.

| SELA | SELB | SELD | OPR |
|---|---|---|---|
| 4 | 4 | 4 | 6 |
Control word = 4 + 4 + 4 + 6 = **18 bits**.

### D1-T2-05 · 8 marks · Mano 4-2

- 8-bit registers → **8 MUXes of 4 × 1**; MUX i takes bit i of R0, R1, R2, R3 on inputs 0, 1, 2, 3; MUX outputs → R5 inputs.
- Select lines from the timing variables (encoder, only one Ti = 1 at a time):

| Active | S1 | S0 | R5 ← |
|---|---|---|---|
| T0 | 0 | 0 | R0 |
| T1 | 0 | 1 | R1 |
| T2 | 1 | 0 | R2 |
| T3 | 1 | 1 | R3 |
**S1 = T2 + T3**, **S0 = T1 + T3** (two OR gates).

- **Load(R5) = T0 + T1 + T2 + T3** (one 4-input OR gate); clock to R5.

[[fig:fig-r5-mux|R5 loaded from R0–R3 through 4 × 1 MUXes]]

### D1-T2-09 · 2 marks · Mano 4-3

P: R1 ← R2
P′Q: R1 ← R3

### D1-T2-10 · 3 marks · Mano 4-4

- Connect the 4 bus lines (MUX outputs) to the parallel inputs of every register (A, B, C, D), and give each register a Load control input; the destination is chosen by its Load.
- Path C → A: S1S0 = 10 (C's bits on the bus through inputs 2 of the MUXes); bus line i → input i of A; Load(A) = 1. At the clock edge: A ← C.

### D1-T2-11 · 3 marks · Mano 4-7 (part b = ETE-2025-05 A2)

- (a) **Memory read**: the word at the address held in AR is transferred into R2.
- (b) **Memory write**: the content of R3 is written into the memory word whose address is in AR.
- (c) **Memory read** using R5 as the address register: the word at the address held in R5 is read and loaded into R5 (the address in R5 is replaced by the data).

## D1-T3 Microoperations

### D1-T3-03 · 2 marks · MTE-2026-09 Q1

Masking = AND: R1 ← R1 ∧ R2 clears R1's bits where R2 has 0s and keeps the bits where R2 has 1s.

- R2 = 1100 → bits 3, 2 kept: original R1₃ R1₂ = 1 0.
- R2 bits 1, 0 = 0 → R1₁ R1₀ were cleared (masked); their original values cannot be known.
**Original R1 = 10xx** (1000, 1001, 1010 or 1011). **Bits 1 and 0 (the two rightmost) were masked.**

### D1-T3-07 · 8 marks · A1 Q16

**Circuit:** four full-adders in cascade (C1, C2, C3 ripple right to left, C4 out). Each Bᵢ passes through an XOR gate whose other input is the mode M; M is also connected to C0.

[[fig:fig-adders|Binary adder, adder-subtractor (middle) and incrementer — deck unit1 p.24]]

- M = 0: Bᵢ ⊕ 0 = Bᵢ, C0 = 0 → S = A + B (adder).
- M = 1: Bᵢ ⊕ 1 = Bᵢ′, C0 = 1 → S = A + B′ + 1 = A − B (subtractor, 2's complement of B added).

**i) M = 0:**
```
A        0 1 1 1
B        0 1 1 0
S        1 1 0 1      carries C4 C3 C2 C1 C0 = 0 1 1 0 0
```
**S3S2S1S0 = 1101, C4 = 0** (7 + 6 = 13).

**ii) M = 1:** B′ = 0101, C0 = 1.
```
A            0 1 0 1
B′           0 1 0 1
C0                 1
S            1 0 1 1     C4 = 0
```
**S3S2S1S0 = 1011, C4 = 0.** Unsigned: 5 − 10, A < B, so the result is the 2's complement of (B − A) = 2's complement of 0101 = 1011 (i.e. −5); C4 = 0 shows A < B.
(As signed numbers B = 1010 = −6: 5 − (−6) = +11 is outside −8 … +7; carry into sign C3 = 1, carry out C4 = 0 → overflow.)

### D1-T3-09 · 5 marks · ETE-2025-05 B1

A − 1 = A + (2's complement of 0001) = **A + 1111**. So each full-adder gets Aᵢ and a constant **1** on its B input; C0 = 0; carries ripple C1 → C4; outputs D3–D0.

[[fig:fig-decrementer|4-bit decrementer with four full-adders (Mano 4-13)]]

Example A = 0110 (6):
```
A          0 1 1 0
+          1 1 1 1
         1 0 1 0 1   → D = 0101 (5), end carry C4 = 1 discarded
```
A = 0000: 0000 + 1111 = 1111 (−1, or 15 unsigned), C4 = 0.

### D1-T3-10 · 4 marks · A1 Q8

+64 = 0100 0000 (sign 0, magnitude 64 = 2⁶).

| System | +64 | −64 |
|---|---|---|
| Signed-magnitude | 01000000 | 11000000 (sign 1 + magnitude) |
| Signed-1's complement | 01000000 | 10111111 (invert all bits of +64) |
| Signed-2's complement | 01000000 | 11000000 (1's complement + 1) |

### D1-T3-11 · 4 marks · A1 Q9

+64 = 01000000, +84 = 01010100.
```
carries:  0 1   (carry out of sign, carry into sign)
  +64    0 1000000
  +84    0 1010100
         1 0010100   = 10010100
```
Result **10010100**. Carry into the sign bit = **1**, carry out of the sign bit = **0** → unequal → **overflow**. (+148 > +127; the 8-bit result has a negative sign bit and reads −108.)

### D1-T3-12 · 5 marks · ETE-2025-05 B2

+35 = 0100011 → 1's complement 1011100 → **−35 = 1011101**.
+40 = 0101000 → 1's complement 1010111 → **−40 = 1011000**.
```
carries:  1 0   (carry out of sign, carry into sign)
  −35    1 011101
  −40    1 011000
       1 0 110101   7-bit result = 0110101 (+53, wrong sign)
```
Carry into the sign bit = **0**, carry out = **1** → unequal → **overflow**. (−75 is outside the 7-bit range −64 … +63.)

### D1-T3-13 · 8 marks · A1 Q18 (= Mano 4-19, new names)

i) R1 ← R1 + R2:
```
  11110010
+ 11111111
1 11110001   → R1 = 11110001 (end carry 1 lost)
```
ii) Same clock, both on old values:
R3 ← R3 ∧ R4: 10111001 ∧ 11101010 = **10101000**.
R2 ← R2 + 1: 11111111 + 1 = 1 00000000 → **R2 = 00000000**.

iii) R1 ← R1 − R3 = R1 + (2's complement of R3). R3 = 10101000 → R3′ = 01010111 → +1 = 01011000.
```
  11110001
+ 01011000
1 01001001   → R1 = 01001001 (end carry discarded)
```
(Check: 241 − 168 = 73 = 01001001.)
**Final: R1 = 01001001, R2 = 00000000, R3 = 10101000, R4 = 11101010.**

### D1-T3-14 · 8 marks · A1 Q19

Each shift acts on the previous result.

| Microoperation | Serial input | R |
|---|---|---|
| start | — | 11111111 |
| R ← shr R | 0 enters MSB | **01111111** |
| R ← cir R | LSB 1 re-enters MSB | **10111111** |
| R ← shl R | 0 enters LSB | **01111110** |
| R ← cil R | MSB 0 re-enters LSB | **11111100** |

### D1-T3-18 · 16 marks · A1 Q17

**One stage (i = 0 … 3, repeated 4 times):**

- Arithmetic circuit stage: FA with Xᵢ = Aᵢ, Yᵢ from a 4×1 MUX selected by S1 S0, carry in Cᵢ, carry out Cᵢ₊₁ → output **Dᵢ**.
- Logic circuit stage: AND, OR, XOR, NOT gates into a 4×1 MUX selected by S1 S0 → output **Eᵢ**.
- Output 4×1 MUX selected by **S3 S2**: input 0 = Dᵢ, 1 = Eᵢ, 2 = A₍ᵢ₋₁₎ (shr), 3 = A₍ᵢ₊₁₎ (shl) → **Fᵢ**.
- Cᵢ₊₁ of each stage → Cᵢ of the next; Cin of stage 0 is a select input (arithmetic only).

[[fig:fig-alsu|One stage of the ALSU and its function table — deck unit1 p.32]]

Function table (deck p.32 = Mano Table 4-8): 0000 0 transfer A · 0000 1 increment A · 0001 0 add · 0001 1 add with carry · 0010 0 subtract with borrow · 0010 1 subtract · 0011 0 decrement A · 0011 1 transfer A · 0100 × AND · 0101 × OR · 0110 × XOR · 0111 × complement A · 10×× × shr A · 11×× × shl A — 14 operations.

Working (example A = 1010, B = 0110):

| Function | S3 S2 S1 S0 Cin | Path | F | Example |
|---|---|---|---|---|
| i) Transfer A | 0 0 0 0 0 | S3S2 = 00 → arithmetic output D; Y = 0, Cin = 0 → D = A + 0 + 0 | F = A | F = 1010 |
| ii) Add with carry | 0 0 0 1 1 | S3S2 = 00 → D; Y = B, Cin = 1 | F = A + B + 1 | 1010 + 0110 + 1 = 1 0001 → F = 0001, Cout = 1 |
| iii) XOR | 0 1 1 0 × | S3S2 = 01 → logic output E; S1S0 = 10 picks the XOR gate; Cin has no effect | F = A ⊕ B | 1010 ⊕ 0110 = 1100 |
| iv) Shift right A | 1 0 × × × | S3S2 = 10 → MUX input 2 (shr line); S1 S0 Cin have no effect | F = shr A | 1010 → 0101 (0 into the leftmost bit) |

### D1-T3-02 · 6 marks · Mano 4-18

a. A = 11011001 → 01101101: bits 7, 5, 4, 2 change, in both directions → selective-complement.
**B = 10110100, A ← A ⊕ B.** Check: 11011001 ⊕ 10110100 = 01101101 ✓.

b. A = 11011001 → 11111101: only bits 5 and 2 change, both 0 → 1 → selective-set.
**B = 00100100, A ← A ∨ B.** Check: 11011001 ∨ 00100100 = 11111101 ✓.

### D1-T3-04 · 4 marks · twin of deck unit1 p.28 example

Insert = mask (AND) then OR.
```
1011 0110   A before
1111 0000   B (mask)
1011 0000   A after masking     A ← A ∧ B

1011 0000   A before
0000 0101   B (insert)
1011 0101   A after insertion   A ← A ∨ B
```
**A = 1011 0101.** Mask = AND microoperation; insert = OR microoperation.

### D1-T3-05 · 4 marks · deck unit1 p.27 table

Logic microoperations are bit-wise operations on non-numeric data in registers; each bit is treated as a binary variable; used to change bit values, delete a group of bits, or insert new bit values.

| Operation | RTL | Example (A before, B, A after) |
|---|---|---|
| Selective-set | A ← A ∨ B | 1010, 1100 → 1110 |
| Selective-complement | A ← A ⊕ B | 1010, 1100 → 0110 |
| Selective-clear | A ← A ∧ B′ | 1010, 1100 → 0010 |
| Mask (delete) | A ← A ∧ B | 1010, 1100 → 1000 |
| Clear | A ← A ⊕ B | 1010, 1010 → 0000 (equal words) |
| Insert | A ← (A ∧ B) ∨ C | 0110 1010, mask 0000 1111 → 0000 1010; OR 1001 0000 → 1001 1010 |

### D1-T3-15 · 4 marks · Mano 4-20

10011100 = −100 (signed 2's complement).

- **ashr**: sign bit R₇ = 1 stays and is copied right, R₀ lost → **11001110** (−50 = −100 ÷ 2).
- **ashl**: 0 into R₀, R₇ replaced by R₆ → **00111000**.
  Before the shift R₇ = 1, R₆ = 0 → Vₛ = R₇ ⊕ R₆ = 1 ⊕ 0 = **1 → overflow** (sign changes 1 → 0; −200 is outside −128 … +127).

### D1-T3-16 · 2 marks · Mano 4-22

[[fig:fig-shifter|4-bit combinational shifter (Mano Fig. 4-12)]]
A3A2A1A0 = 1001. S = 1 → shift left (up): H0 = A1, H1 = A2, H2 = A3, H3 = I_L.
H0 = 0, H1 = 0, H2 = 1, H3 = 0 → **H3H2H1H0 = 0100** (I_R is not used when S = 1).

### D1-T3-17 · 8 marks · deck unit1 p.25 (figure + function table)

**Circuit:** 4 full-adders (X inputs = A0–A3, carries C0 = Cin … C4 = Cout, outputs D0–D3) and 4 multiplexers (4×1), one per Y input. Each MUX i has data inputs 0 = Bᵢ, 1 = Bᵢ′, 2 = logic-0, 3 = logic-1, selected by S1 S0 (common). **D = A + Y + Cin.**

[[fig:fig-arith-circuit|4-bit arithmetic circuit and function table — deck unit1 p.25]]

| S1 S0 Cin | Y | D | Microoperation |
|---|---|---|---|
| 000 | B | A + B | Add |
| 001 | B | A + B + 1 | Add with carry |
| 010 | B′ | A + B′ | Subtract with borrow |
| 011 | B′ | A + B′ + 1 | Subtract |
| 100 | 0 | A | Transfer A |
| 101 | 0 | A + 1 | Increment A |
| 110 | 1 | A − 1 | Decrement A |
| 111 | 1 | A | Transfer A |

**S1 S0 Cin = 011 (subtract):** Y = B′ = 1100, Cin = 1.
```
  0110
+ 1100
+    1
1 0011   → D = 0011, Cout = 1   (6 − 3 = 3)
```
**S1 S0 Cin = 110 (decrement):** Y = 1111, Cin = 0.
```
  0110
+ 1111
1 0101   → D = 0101, Cout = 1   (6 − 1 = 5)
```

## D1-T4 Hardware for conditional register transfers

### D1-T4-02 · 8 marks · MAKEUP-2026-06 B1 (= Mano 4-11)

- R1 ← R1 + R2 needs a 4-bit adder: A = R1, B = R2, Cin = 0; adder outputs → R1's parallel inputs I0–I3. Done by R1's **Load**: **Load = x**.
- R1 ← R1 + 1 is the counter's own increment: **Increment = x′y** (NOT gate on x, AND gate with y).
- R2 is never written (no load needed). Clock to R1.

[[fig:fig-411|Hardware for x: R1 ← R1 + R2, x′y: R1 ← R1 + 1]]

| x | y | Load | Increment | Action at clock edge |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | R1 unchanged |
| 0 | 1 | 0 | 1 | R1 ← R1 + 1 |
| 1 | × | 1 | 0 | R1 ← R1 + R2 (adder output loaded) |
Example: R1 = 0101, R2 = 0011: x = 1 → R1 = 1000; x = 0, y = 1 → R1 = 0110.

### D1-T4-03 · 5 marks · MTE-2026-09 Q4 (= Mano 4-8 with z = T2)

- Control function x + yT2 ("+" = OR): AND gate (y, T2) → yT2; OR gate (x, yT2) → **Load of AR = x + yT2**.
- Microoperation AR + BR ("+" = add): n-bit adder, A = AR, B = BR; adder output (n lines) → AR inputs. BR is only read.

[[fig:fig-mte4|Hardware for x + yT2: AR ← AR + BR]]

Working: the adder always forms AR + BR; AR takes it only at a clock edge when Load = 1, i.e. when x = 1, or when y = 1 and T2 = 1.
Example (n = 4): AR = 0101, BR = 0011.

- x = 0, y = 1, T2 = 1 → Load = 0 + 1·1 = 1 → AR = 0101 + 0011 = **1000**.
- x = 0, y = 1, T2 = 0 → Load = 0 + 0 = 0 → AR stays 0101.
- x = 1 (any y, T2) → Load = 1 → AR = 1000.

### D1-T4-04 · 8 marks · A1 Q12 (= Mano 4-1)

**yT2: R2 ← R1, R1 ← R2** (control function = AND of y and T2; comma = both in the same clock → exchange).

[[fig:fig-exchange|Hardware for yT2: R2 ← R1, R1 ← R2]]

- AND gate y·T2 drives the **Load of R1 and the Load of R2**.
- R1 outputs → R2 inputs; R2 outputs → R1 inputs (n lines each); common clock.
- Working: when y = 1 and T2 = 1, both loads are 1; at the clock edge each register takes the other's **old** value, so the contents are exchanged in one clock pulse with no temporary register. This works because the registers use edge-triggered flip-flops (the outputs change only after the edge). If yT2 = 0, both keep their values.

### D1-T4-05 · 5 marks · Mano 4-9

- AR ← AR + 1 = increment → AR is a binary counter; the control function drives its **count enable (Increment)**.
- Control function (SOP, "+" = OR): 3-input AND (x, y, T0) → xyT0; NOT gate on y → y′; 2-input AND (y′, T2) → y′T2; 3-input OR (xyT0, T1, y′T2) → **Increment = xyT0 + T1 + y′T2**.

[[fig:fig-49|Hardware for xyT0 + T1 + y′T2: AR ← AR + 1]]

AR increments at the clock edge whenever T1 = 1, or x = y = 1 during T0, or y = 0 during T2; otherwise AR is unchanged.

## D1-T5 Flip-flop control from conditional statements (excitation-table method)

### D1-T5-02 · 8 marks · twin of ETE-2026-11 C1 (SR flip-flop)

SR excitation table (Mano Table 1-3):

| Q(t) | Q(t+1) | S | R |
|---|---|---|---|
| 0 | 0 | 0 | X |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | X | 0 |

Condition table:

| Condition | Operation | Needed | S | R |
|---|---|---|---|---|
| xT₃ | F ← 1 | set | 1 | 0 |
| yT₁ | F ← 0 | clear | 0 | 1 |
| zT₂ | F ← F′ | complement: if F = 0 set, if F = 1 clear | F′ | F |
| wT₅ | F ← G | set if G = 1, clear if G = 0 | G | G′ |
| none | no change | hold | 0 | 0 |

(SR has no complement input, so the complement row uses the flip-flop's own outputs F′, F as feedback.)
Collect the 1s:
S = xT₃ + zT₂F′ + wT₅G
R = yT₁ + zT₂F + wT₅G′
S = R = 1 never occurs: the S and R terms use different Tᵢ, or F′ and F, or G and G′.
Gates: AND(x,T₃), AND(y,T₁), AND(z,T₂) = B, AND(w,T₅) = P (B and P shared), AND(B,F′), AND(B,F), AND(P,G), AND(P,G′), NOT(G), OR3 → S, OR3 → R. Total: 8 AND + 1 NOT + 2 OR.

[[fig:fig-c1-sr|Control gates for SR flip-flop F]]

When no condition is true, S = R = 0 ⇒ F holds its value.

### D1-T5-03 · 8 marks · twin of ETE-2026-11 C1 (D flip-flop)

D excitation table (Mano Table 1-3):

| Q(t) | Q(t+1) | D |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

(D = Q(t+1): D must always equal the wanted next value.)
Condition table:

| Condition | Operation | Needed | D |
|---|---|---|---|
| xT₃ | F ← 1 | set | 1 |
| yT₁ | F ← 0 | clear | 0 |
| zT₂ | F ← F′ | complement | F′ |
| wT₅ | F ← G | transfer | G |
| none of xT₃, yT₁, zT₂, wT₅ | no change | hold | F |

Collect the 1s:
D = xT₃ + zT₂F′ + wT₅G + F·(xT₃ + yT₁ + zT₂ + wT₅)′
Minimize: xT₃ + F·(xT₃)′(…)′ = xT₃ + F·(…)′ (absorption), so
D = xT₃ + zT₂F′ + wT₅G + F·(yT₁ + zT₂ + wT₅)′
Gates: AND(x,T₃), AND(y,T₁), AND(z,T₂) = B, AND(w,T₅) = P, AND(B,F′), AND(P,G), NOR3(yT₁, B, P) = N, AND(F,N), OR4 → D. Total: 7 AND + 1 NOR + 1 OR.

[[fig:fig-c1-d|Control gates for D flip-flop F]]

The hold term F·N is needed because a D flip-flop loads D at every clock edge; with no condition true, D = F ⇒ F holds.

### D1-T5-06 · 8 marks · Mano 5-23

Statements that change R (Mano §5-7, deck unit2 p.37):
T₀′T₁′T₂′(IEN)(FGI + FGO): R ← 1
RT₂: R ← 0
JK excitation table (Mano Table 1-3):

| Q(t) | Q(t+1) | J | K |
|---|---|---|---|
| 0 | 0 | 0 | X |
| 0 | 1 | 1 | X |
| 1 | 0 | X | 1 |
| 1 | 1 | X | 0 |

Condition table:

| Condition | Operation | Needed | J | K |
|---|---|---|---|---|
| T₀′T₁′T₂′(IEN)(FGI + FGO) | R ← 1 | set | 1 | 0 |
| RT₂ | R ← 0 | clear | 0 | 1 |
| none | no change | hold | 0 | 0 |

The two conditions never clash: the set condition needs T₂ = 0, the clear condition needs T₂ = 1.
Collect the 1s:
J = T₀′T₁′T₂′·IEN·(FGI + FGO)
K = RT₂
Minimize: T₀′T₁′T₂′ = (T₀ + T₁ + T₂)′ → one NOR gate.
Gates: NOR3(T₀,T₁,T₂), OR2(FGI,FGO), AND3(NOR, IEN, OR) → J, AND2(R,T₂) → K (R from the flip-flop's own output). Total: 1 NOR + 1 OR + 2 AND.

[[fig:fig-r|Control gates for the interrupt flip-flop R]]

When no condition is true, J = K = 0 ⇒ R holds its value.

### D1-T5-07 · 8 marks · twin of ETE-2026-11 C1 (overlapping conditions in one Tᵢ)

JK excitation table (Mano Table 1-3):

| Q(t) | Q(t+1) | J | K |
|---|---|---|---|
| 0 | 0 | 0 | X |
| 0 | 1 | 1 | X |
| 1 | 0 | X | 1 |
| 1 | 1 | X | 0 |

aT₁ and bT₁ share T₁, so they can both be 1. With set priority, the complement acts only when a = 0: its condition is a′bT₁.
Condition table:

| Condition | Operation | Needed | J | K |
|---|---|---|---|---|
| aT₁ | F ← 1 | set | 1 | 0 |
| a′bT₁ | F ← F′ | complement | 1 | 1 |
| cT₄ | F ← 0 | clear | 0 | 1 |
| none | no change | hold | 0 | 0 |

Collect the 1s:
J = aT₁ + a′bT₁ = T₁(a + a′b) = T₁(a + b)
K = a′bT₁ + cT₄
Gates: OR2(a,b), AND2(T₁, a+b) → J; NOT(a), AND3(a′,b,T₁), AND2(c,T₄), OR2 → K. Total: 3 AND + 2 OR + 1 NOT.
Check a = b = 1 at T₁: J = 1, K = 0 ⇒ F = 1 (set wins, as required).

[[fig:fig-overlap|Control gates for F with overlapping conditions]]

When no condition is true, J = K = 0 ⇒ F holds its value.

### D1-T5-08 · 8 marks · twin of Mano 5-20 using the E statements of Mano Table 5-6

JK excitation table (Mano Table 1-3):

| Q(t) | Q(t+1) | J | K |
|---|---|---|---|
| 0 | 0 | 0 | X |
| 0 | 1 | 1 | X |
| 1 | 0 | X | 1 |
| 1 | 1 | X | 0 |

Condition table (r = D₇I′T₃, where D₇ is output 7 of the opcode decoder, I′ is the Q′ output of flip-flop I and T₃ is timing signal 3; only one Bᵢ is 1 in a register-reference instruction, and D₁T₅ never coincides with r):

| Condition | Operation | Needed | J | K |
|---|---|---|---|---|
| D₁T₅ | E ← Cout | transfer | Cout | Cout′ |
| rB₁₀ | E ← 0 | clear | 0 | 1 |
| rB₈ | E ← E′ | complement | 1 | 1 |
| rB₇ | E ← AC(0) | transfer | AC(0) | AC(0)′ |
| rB₆ | E ← AC(15) | transfer | AC(15) | AC(15)′ |
| none | no change | hold | 0 | 0 |

Collect the 1s:
J = D₁T₅Cout + rB₈ + rB₇AC(0) + rB₆AC(15)
K = D₁T₅Cout′ + rB₁₀ + rB₈ + rB₇AC(0)′ + rB₆AC(15)′
Sharing: r, D₁T₅, rB₈, rB₇, rB₆ each formed once and used by both J and K.
Gates: AND3(D₇,I′,T₃) = r; AND2(D₁,T₅); AND2(r,B₁₀); AND2(r,B₈); AND2(r,B₇); AND2(r,B₆); 6 AND2 for the ·Cout, ·Cout′, ·AC(0), ·AC(0)′, ·AC(15), ·AC(15)′ terms; 3 NOT (Cout′, AC(0)′, AC(15)′); OR4 → J; OR5 → K.

[[fig:fig-e|Control gates for flip-flop E]]

When no condition is true, J = K = 0 ⇒ E holds its value.

### D1-T5-09 · 4 marks · Mano ch.1 problem "derive the excitation table for the JK flip-flop and compare with Table 1-3" (number illegible in OCR, between 1-17 and 1-20)

Characteristic table: gives Q(t+1) for given inputs and Q(t) (used in analysis). Excitation table: gives the inputs needed for a given transition Q(t) → Q(t+1) (used in design).
JK characteristic table:

| J | K | Q(t+1) |
|---|---|---|
| 0 | 0 | Q(t) (no change) |
| 0 | 1 | 0 (clear) |
| 1 | 0 | 1 (set) |
| 1 | 1 | Q′(t) (complement) |

Derivation, row by row:

- 0 → 0: JK = 00 (no change) or 01 (clear) ⇒ J = 0, K = X.
- 0 → 1: JK = 10 (set) or 11 (complement) ⇒ J = 1, K = X.
- 1 → 0: JK = 01 (clear) or 11 (complement) ⇒ J = X, K = 1.
- 1 → 1: JK = 00 (no change) or 10 (set) ⇒ J = X, K = 0.

| Q(t) | Q(t+1) | J | K |
|---|---|---|---|
| 0 | 0 | 0 | X |
| 0 | 1 | 1 | X |
| 1 | 0 | X | 1 |
| 1 | 1 | X | 0 |

Same as Mano Table 1-3. X = don't-care: either value gives the transition.

## D1-T6 Instruction codes and formats

### D1-T6-02 · 4 marks · A2 Q4 (Mano 5-6; MTE-2026-09 Q2 = part a)

a. 0001 0000 0010 0100 = **1024H**. I = 0, opcode 001 = **ADD**, address 024 → memory-reference, direct. AC ← AC + M[024], E ← carry out.
b. 1011 0001 0010 0100 = **B124H**. I = 1, opcode 011 = **STA**, address 124 → memory-reference, indirect. EA = M[124]; M[EA] ← AC, i.e. M[M[124]] ← AC.
c. 0111 0000 0010 0000 = **7020H**. Opcode 111, I = 0 → register-reference; bit 5 = 1 → **INC**: AC ← AC + 1.

### D1-T6-03 · 3 marks · MTE-2026-09 Q5 (Mano 5-2)

- Direct (I = 0): the address part of the instruction is the effective address (the operand's address). Operand fetch needs **1 memory reference** (after the instruction fetch).
- Indirect (I = 1): the address part is the address of a memory word that holds the operand's address. Needs **2 memory references**: first to read the effective address, second to read the operand.
- Example: ADD 32E direct: AC ← AC + M[32E]. ADD 32E indirect: AC ← AC + M[M[32E]].

### D1-T6-04 · 5 marks · ETE-2025-05 B4 (Mano 5-16 b)

65,536 = 2¹⁶ words → 16-bit address, held in two 8-bit words (assume high byte first).
[[fig:three-word-placement|Three-word instruction at 0100H–0102H and its operand at 2530H]]

| Address | Content | Meaning |
|---|---|---|
| 0100H | 3A | opcode (word 1) — PC points here |
| 0101H | 25 | address high byte (word 2) |
| 0102H | 30 | address low byte (word 3) → effective address 2530H |
| 0103H | … | next instruction |
| 2530H | 7B | 8-bit operand → DR |

Use: AR ← PC, IR ← M[AR], PC ← PC + 1 (opcode); two more reads put 25 and 30 into TR; AR ← TR = 2530H; DR ← M[AR] = 7BH. PC ends at 0103H.

### D1-T6-05 · 4 marks · twin of ETE-2026-11 A2 + Mano §5-3 encoding

(a) 64K = 2⁶ × 2¹⁰ = 2¹⁶ ⇒ address = **16 bits**; opcode = 24 − 1 − 16 = **7 bits**.
(b) 2⁷ = **128 opcodes**.
(c) Memory-reference = 128 − 1 = **127** (each with direct/indirect mode).
Register-reference: opcode 1111111, I = 0, one per address bit = **16**.
I/O: opcode 1111111, I = 1, one per address bit = **16**.
Maximum total = 127 + 16 + 16 = **159** (basic computer, same rule: 7 + 12 + 6 used = 25).

## D1-T7 Timing, instruction cycle, execution

### D1-T7-02 · 10 marks · A2 Q6 (Mano 5-9) + Mano 5-7

Fetch: IR = instruction code; PC = 022; T₂: AR = IR(0–11). A937 = 1010 1001 0011 0111 (AC(15) = 1, AC ≠ 0).

| Instr | IR | AR | AC | E | PC |
|---|---|---|---|---|---|
| CLA | 7800 | 800 | 0000 | 1 | 022 |
| CLE | 7400 | 400 | A937 | 0 | 022 |
| CMA | 7200 | 200 | 56C8 | 1 | 022 |
| CME | 7100 | 100 | A937 | 0 | 022 |
| CIR | 7080 | 080 | D49B | 1 | 022 |
| CIL | 7040 | 040 | 526F | 1 | 022 |
| INC | 7020 | 020 | A938 | 1 | 022 |
| SPA | 7010 | 010 | A937 | 1 | 022 (AC(15) = 1, no skip) |
| SNA | 7008 | 008 | A937 | 1 | 023 (skip) |
| SZA | 7004 | 004 | A937 | 1 | 022 |
| SZE | 7002 | 002 | A937 | 1 | 022 |
| HLT | 7001 | 001 | A937 | 1 | 022 (S ← 0) |

CIR: shr 1010 1001 0011 0111 → 0101 0100 1001 1011, AC(15) ← E = 1 → 1101 0100 1001 1011 = D49B; E ← AC(0) = 1.
CIL: shl → 0101 0010 0110 1110, AC(0) ← E = 1 → 0101 0010 0110 1111 = 526F; E ← AC(15) = 1.
Set E to 1: **CLE** (E ← 0) then **CME** (E ← E′ = 1).

### D1-T7-05 · 10 marks · A2 Q5 (Mano 5-8)

- SC (4-bit counter) + 4×16 decoder give T₀, T₁, T₂, … ; SC is incremented at every positive clock edge unless its CLR input is 1.
- C₇ becomes 1 at the edge that ends T₁ and stays 1.
- During T₃ both C₇ and T₃ are 1, so the AND gate output C₇T₃ = 1 is applied to CLR of SC.
- At the positive edge that ends T₃, SC is cleared to 0000 instead of being incremented to 0100: the next timing signal is **T₀, not T₄** (T₄ never occurs).
[[fig:c7t3-timing|Timing diagram for C₇T₃: SC ← 0]]

| Clock cycle | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Active Tᵢ | T₀ | T₁ | T₂ | T₃ | T₀ |
| C₇ | 0 | 0 | 1 | 1 | 1 |
| CLR SC = C₇T₃ | 0 | 0 | 0 | 1 | 0 |
| SC | 0000 | 0001 | 0010 | 0011 | 0000 |

### D1-T7-06 · 10 marks · A2 Q8 (Mano 5-16 c)

(Assume the first address word is the high byte.)

- T₀: AR ← PC
- T₁: IR ← M[AR], PC ← PC + 1  (opcode)
- T₂: AR ← PC
- T₃: TR(8–15) ← M[AR], PC ← PC + 1  (address high byte)
- T₄: AR ← PC
- T₅: TR(0–7) ← M[AR], PC ← PC + 1  (address low byte)
- T₆: AR ← TR  (16-bit effective address)
- T₇: DR ← M[AR]  (8-bit operand)

### D1-T7-03 · 10 marks · Mano 5-10

Common: T₀: AR ← 021; T₁: IR ← M[021], PC ← 022; T₂: AR ← 083; T₃: nothing (I = 0).
AND: A937 ∧ B8F2 = 1010 1001 0011 0111 ∧ 1011 1000 1111 0010 = 1010 1000 0011 0010 = A832.
ADD: A937 + B8F2 = 1 6229 → AC = 6229, E = 1.

| Instr | PC | AR | DR | AC | IR | Note |
|---|---|---|---|---|---|---|
| AND | 022 | 083 | B8F2 | A832 | 0083 | |
| ADD | 022 | 083 | B8F2 | 6229 | 1083 | E = 1 |
| LDA | 022 | 083 | B8F2 | B8F2 | 2083 | |
| STA | 022 | 083 | unchanged | A937 | 3083 | M[083] = A937 |
| BUN | 083 | 083 | unchanged | A937 | 4083 | |
| BSA | 084 | 084 | unchanged | A937 | 5083 | M[083] = 022 |
| ISZ | 022 | 083 | B8F3 | A937 | 6083 | M[083] = B8F3, ≠ 0 → no skip |

### D1-T7-04 · 10 marks · Mano 5-11

EA9F = 1110 1010 1001 1111 → I = 1, opcode 110 = ISZ, address A9F.

| Timing | Microoperation | PC | AR | DR | IR | SC |
|---|---|---|---|---|---|---|
| initial | | 7FF | — | — | — | 0 |
| T₀ | AR ← PC | 7FF | 7FF | — | — | 1 |
| T₁ | IR ← M[AR], PC ← PC + 1 | 800 | 7FF | — | EA9F | 2 |
| T₂ | AR ← IR(0–11), I ← 1, decode → D₆ | 800 | A9F | — | EA9F | 3 |
| T₃ | AR ← M[AR] (indirect) | 800 | C35 | — | EA9F | 4 |
| T₄ | DR ← M[AR] | 800 | C35 | FFFF | EA9F | 5 |
| T₅ | DR ← DR + 1 | 800 | C35 | 0000 | EA9F | 6 |
| T₆ | M[AR] ← DR, DR = 0 → PC ← PC + 1, SC ← 0 | 801 | C35 | 0000 | EA9F | 0 |

M[C35] = 0000; the instruction at 800 is skipped.

### D1-T7-07 · 8 marks · deck unit2 p.37 example (Mano Fig. 5-14) + Mano 5-18

(a) R ← 1 when T₀′T₁′T₂′(IEN)(FGI + FGO) = 1 (during execute of the instruction at 255; PC = 256).

- RT₀: AR ← 0, TR ← PC (TR = 256)
- RT₁: M[AR] ← TR, PC ← 0 → **M[0] = 256**
- RT₂: PC ← PC + 1, IEN ← 0, R ← 0, SC ← 0 → **PC = 1**
- Next fetch reads address 1: BUN 1120 → PC = 1120, the service program runs.
- At its end: ION (IEN ← 1), then **BUN 0 indirect**: EA = M[0] = 256 → PC = 256, the main program continues.
[[fig:bc-interrupt|Interrupt cycle: before (PC = 256) and after (PC = 1, M[0] = 256)]]
(b) Address 1: **BUN 2300** (direct branch to the output program).
Last two instructions: **ION** (re-enable interrupts, IEN ← 1) and **BUN 0 I** (indirect branch through M[0] to the return address).

## D1-T8 Control gates of registers, memory and bus

### D1-T8-02 · 3 marks · ETE-2026-11 A3 (= A2 Q2 = Mano 5-3)

Bus codes: 001 AR, 010 PC, 011 DR, 100 AC, 101 IR, 110 TR, 111 memory.
a. 111 → memory word at address AR on the bus, read, loaded into IR: **IR ← M[AR]**
b. 110 → TR on the bus, loaded into PC: **PC ← TR**
c. 100 → AC on the bus; loaded into DR and written into memory: **DR ← AC, M[AR] ← AC**
d. 000 → no register on the bus; adder adds DR to AC, result loaded into AC: **AC ← AC + DR**

### D1-T8-03 · 10 marks · A2 Q3 (Mano 5-4)

| Transfer | S₂S₁S₀ | LD | Memory | Adder and logic |
|---|---|---|---|---|
| a. AR ← PC | 010 | AR | — | — |
| b. IR ← M[AR] | 111 | IR | Read | — |
| c. M[AR] ← TR | 110 | — | Write | — |
| d. AC ← DR, DR ← AC | 100 | AC, DR | — | transfer DR to AC |

d: AC drives the bus into DR; at the same edge DR passes through the adder-and-logic circuit into AC (old values used, so it is a swap).

### D1-T8-04 · 8 marks · Mano 5-22 + Mano §5-9 (Read) + Mano 5-25

(a) Statements M[AR] ← …: D₃T₄ (STA), D₅T₄ (BSA), D₆T₆ (ISZ), RT₁ (interrupt).
**Write = D₃T₄ + D₅T₄ + D₆T₆ + RT₁ = (D₃ + D₅)T₄ + D₆T₆ + RT₁**
(b) Statements … ← M[AR]: R′T₁ (fetch), D₇′IT₃ (indirect), D₀T₄, D₁T₄, D₂T₄, D₆T₄.
**Read = R′T₁ + D₇′IT₃ + (D₀ + D₁ + D₂ + D₆)T₄** (same function = x₇ of the bus encoder)
(c) Statements SC ← 0: RT₂; D₀T₅, D₁T₅, D₂T₅, D₅T₅; D₃T₄, D₄T₄; D₆T₆; r = D₇I′T₃; p = D₇IT₃.
r + p = D₇T₃(I′ + I) = D₇T₃.
**CLR(SC) = RT₂ + (D₀ + D₁ + D₂ + D₅)T₅ + (D₃ + D₄)T₄ + D₆T₆ + D₇T₃**
Output of this OR gate → CLR of SC. INR(SC) = S (start–stop flip-flop: SC counts while S = 1; HLT clears S and stops counting). CLR has priority over INR, so when CLR = 1 SC goes to 0.

### D1-T8-05 · 8 marks · Mano 5-24 + Mano §5-9 Table 5-7 (deck unit2 p.45)

x₂ = 1 when PC is the source on the bus. Statements with PC as source:

- R′T₀: AR ← PC
- RT₀: TR ← PC
- D₅T₄: M[AR] ← PC
x₂ = R′T₀ + RT₀ + D₅T₄ = T₀(R′ + R) + D₅T₄ = **T₀ + D₅T₄** → one AND (D₅, T₄) and one OR (with T₀).
x₁ (AR source): D₄T₄: PC ← AR; D₅T₅: PC ← AR → **x₁ = D₄T₄ + D₅T₅**.
Encoder: **S₀ = x₁ + x₃ + x₅ + x₇; S₁ = x₂ + x₃ + x₆ + x₇; S₂ = x₄ + x₅ + x₆ + x₇.**

| x₁ … x₇ (one is 1) | S₂S₁S₀ | Bus |
|---|---|---|
| none | 000 | none |
| x₁ | 001 | AR |
| x₂ | 010 | PC |
| x₃ | 011 | DR |
| x₄ | 100 | AC |
| x₅ | 101 | IR |
| x₆ | 110 | TR |
| x₇ | 111 | memory |
[[fig:bus-encoder|Encoder for bus selection inputs]]

### D1-T8-06 · 8 marks · Mano 5-23 + deck unit2 p.44

JK excitation table: Q → Q⁺: 0 → 0: J = 0, K = x; 0 → 1: J = 1, K = x; 1 → 0: J = x, K = 1; 1 → 1: J = x, K = 0.
(a)

| Condition | Operation | Needed | J | K |
|---|---|---|---|---|
| T₀′T₁′T₂′(IEN)(FGI + FGO) | R ← 1 | set | 1 | 0 |
| RT₂ | R ← 0 | clear | 0 | 1 |
| otherwise | no change | hold | 0 | 0 |

**J = T₀′T₁′T₂′·IEN·(FGI + FGO)**, **K = RT₂**.
T₀′T₁′T₂′ = (T₀ + T₁ + T₂)′ → one 3-input NOR; FGI + FGO → one OR; 3-input AND → J; 2-input AND(R, T₂) → K.
[[fig:r-ff-gates|JK flip-flop R and its gates]]
(b) pB₇: IEN ← 1; pB₆: IEN ← 0; RT₂: IEN ← 0 (p = D₇IT₃).

| Condition | Operation | J | K |
|---|---|---|---|
| pB₇ | set | 1 | 0 |
| pB₆ | clear | 0 | 1 |
| RT₂ | clear | 0 | 1 |

**J(IEN) = pB₇**, **K(IEN) = pB₆ + RT₂**. [[fig:ien-gates|Control inputs for IEN]]

### D1-T8-07 · 8 marks · deck unit2 p.46–47 (Mano §5-10, Fig. 5-20)

Statements that change AC:

| Control | Microoperation | Input |
|---|---|---|
| D₀T₅ | AC ← AC ∧ DR | LD |
| D₁T₅ | AC ← AC + DR | LD |
| D₂T₅ | AC ← DR | LD |
| pB₁₁ | AC(0–7) ← INPR | LD |
| rB₉ | AC ← AC′ | LD |
| rB₇ | AC ← shr AC, AC(15) ← E | LD |
| rB₆ | AC ← shl AC, AC(0) ← E | LD |
| rB₁₁ | AC ← 0 | CLR |
| rB₅ | AC ← AC + 1 | INR |

**LD(AC) = D₀T₅ + D₁T₅ + D₂T₅ + pB₁₁ + rB₉ + rB₇ + rB₆**
**INR(AC) = rB₅**, **CLR(AC) = rB₁₁**
Each AND output is named (AND, ADD, DR, INPR, COM, SHR, SHL, INC, CLR) and also selects the operation in the adder and logic circuit. [[fig:ac-gates|Gate structure for LD, INR, CLR of AC]]

## D1-T9 Single-bus CPU control sequences

### D1-T9-02 · 8 marks · MAKEUP-2026-06 B2

| Step | Signals |
|---|---|
| 1 | PCout, MARin, Read, Select4, Add, Zin |
| 2 | Zout, PCin, Yin, WMFC |
| 3 | MDRout, IRin |
| 4 | Offset-field-of-IRout, Add, Zin |
| 5 | Zout, PCin, End |

- Step 1: PC → MAR, memory read starts; ALU computes PC + 4 (Select4) into Z.
- Step 2: updated PC → PC and also into Y; wait for memory.
- Step 3: instruction word MDR → IR.
- Step 4: branch offset from IR on the bus; ALU adds it to Y (updated PC) → Z.
- Step 5: Z → PC (branch target); End.
[[fig:single-bus-datapath|Single-bus organization of the processor]]

### D1-T9-03 · 4 marks · twin of MAKEUP-2026-06 B2 (conditional form)

| Step | Signals |
|---|---|
| 1 | PCout, MARin, Read, Select4, Add, Zin |
| 2 | Zout, PCin, Yin, WMFC |
| 3 | MDRout, IRin |
| 4 | Offset-field-of-IRout, Add, Zin, If N = 0 then End |
| 5 | Zout, PCin, End |

If N = 0 the instruction ends at step 4 (PC keeps PC + 4); if N = 1 step 5 loads the target address.

### D1-T9-04 · 4 marks · twin of ETE-2026-05 B2 (write form)

| Step | Signals |
|---|---|
| 1 | R1out, MARin |
| 2 | R2out, MDRin, Write |
| 3 | MDRoutE, WMFC |

- Step 1: address from R1 → MAR.
- Step 2: data from R2 → MDR; Write starts the memory write.
- Step 3: MDR drives the memory data lines; wait until memory signals MFC.

### D1-T9-05 · 4 marks · twin of MAKEUP-2026-06 B2 (ALU form)

| Step | Signals |
|---|---|
| 1 | R1out, Yin |
| 2 | R2out, SelectY, Add, Zin |
| 3 | Zout, R3in, End |

- Step 1: R1 → Y (one ALU operand held in Y).
- Step 2: R2 on the bus = ALU input B; MUX passes Y (SelectY); sum → Z.
- Step 3: Z → R3.

<!--/ANSWERS-->
