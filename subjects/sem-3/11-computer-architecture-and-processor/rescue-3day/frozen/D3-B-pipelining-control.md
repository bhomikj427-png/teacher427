# D3-T3 Parallel processing and pipelining

## Definitions
- **Throughput** — the amount of processing that can be accomplished during a given interval of time (instructions per second, transactions per second, bits per second). [src: deck unit3 p.5; Mano §9-1]
- **Parallel processing** — a large class of techniques used to provide simultaneous data-processing tasks for the purpose of increasing the computational speed of a computer system; its purpose is to speed up processing and increase throughput. Hardware (and cost) increase with it. [src: Mano §9-1; deck unit3 p.7]
- **Levels of parallel processing** — job or program level; task or procedure level; inter-instruction level; intra-instruction level. [src: deck unit3 p.8]
- **Instruction stream** — the sequence of instructions read from memory. **Data stream** — the operations performed on the data in the processor. [src: Mano §9-1; deck unit3 p.9]
- **Flynn's classification** — divides computers by the number of instruction streams and data streams handled simultaneously: [src: Mano §9-1; deck unit3 p.9–18]
  - **SISD** (single instruction, single data) — a single computer with a control unit, a processor unit and a memory unit; instructions executed sequentially; parallelism only by multiple functional units or pipelining. Standard von Neumann machine; limited by memory bandwidth (von Neumann bottleneck).
  - **SIMD** (single instruction, multiple data) — many processing units under one common control unit; all receive the same instruction but operate on different data; shared memory has multiple modules. Types: array processors, systolic arrays, associative processors.
  - **MISD** (multiple instruction, single data) — only of theoretical interest; no practical system has been built.
  - **MIMD** (multiple instruction, multiple data) — processes several programs at the same time; most multiprocessors and multicomputers. Types: shared-memory multiprocessors, message-passing multicomputers.
  - **Pipelining does not fit Flynn's classification.** [src: Mano §9-1 "One type of parallel processing that does not fit Flynn's classification is pipelining."]
- **Pipelining** — a technique of decomposing a sequential process into suboperations, with each subprocess being executed in a special dedicated segment that operates concurrently with all other segments. [src: Mano §9-2; deck unit3 p.19]
- **Segment** — an input register followed by a combinational circuit; the register holds the data, the circuit performs the suboperation. The registers isolate the segments so each can work on different data at the same time. [src: Mano §9-2; deck unit3 p.19]
- **Task** — the total operation performed going through all the segments of the pipeline. [src: Mano §9-2]
- **Space-time diagram** — a diagram showing segment utilization as a function of time: horizontal axis = clock cycles, vertical axis = segment number. [src: Mano §9-2; deck unit3 p.22]
- **Arithmetic pipeline** — divides an arithmetic operation into suboperations executed in the pipeline segments. **Instruction pipeline** — operates on a stream of instructions by overlapping the fetch, decode and execute phases of the instruction cycle. [src: Mano §9-2; deck unit3 p.25]
- **Pipeline conflicts (hazards)** — difficulties that make the instruction pipeline deviate from normal operation: [src: Mano §9-4; deck unit3 p.29]
  1. **Resource conflict (structural hazard)** — caused by access to memory by two segments at the same time; mostly resolved by separate instruction and data memories.
  2. **Data dependency conflict (data hazard)** — an instruction depends on the result of a previous instruction, but this result is not yet available.
  3. **Branch difficulty (control hazard)** — arises from branch and other instructions that change the value of PC.
- **Hardware interlock** — a circuit that detects instructions whose source operands are destinations of instructions farther up in the pipeline, and delays the dependent instruction by enough clock cycles to resolve the conflict. [src: Mano §9-4; deck unit3 p.31]
- **Operand forwarding** (bypassing) — special hardware detects the conflict and routes the ALU result directly to the ALU input through special paths, bypassing the register file. [src: Mano §9-4; deck unit3 p.31–32]
- **Delayed load** — the compiler detects the data conflict and reorders instructions / inserts no-operation instructions so that the instruction after a load does not use the loaded data. [src: Mano §9-4, §9-5; deck unit3 p.33]
- **Branch remedies** [src: Mano §9-4; deck unit3 p.34–35]:
  - **Prefetch target instruction** — fetch the target instruction in addition to the next sequential one; both saved until the branch executes; the right stream is kept.
  - **Branch target buffer (BTB)** — an associative memory in the fetch segment; each entry = address of a previously executed branch + its target instruction + next few instructions. A hit gives the target at once.
  - **Loop buffer** — a small, very high-speed register file in the fetch segment holding an entire program loop, so the loop runs without accessing memory.
  - **Branch prediction** — extra logic guesses the outcome of a conditional branch and prefetches from the predicted path; a correct guess removes the branch penalty.
  - **Delayed branch** — (compiler, used in most RISC processors) the compiler rearranges the code, inserting useful instructions (or no-ops) after the branch to keep the pipeline busy.
- **RISC pipeline** — fixed-length instructions, register-to-register operations, so a 3-segment pipeline: **I** instruction fetch, **A** ALU operation (decode + ALU op / effective address / branch address), **E** execute (result to register, EA to data memory, or branch address to PC). [src: Mano §9-5]

## Method
**Speedup numericals** [src: Mano §9-2; deck unit3 p.23–24]
1. Write the given values with symbols: k = segments, n = tasks, tp = pipeline clock cycle, tn = time for one task without pipeline.
2. Pipeline time for n tasks = (k + n − 1)·tp. Non-pipeline time = n·tn. Number of clock cycles = k + n − 1.
3. Speedup:
$$S = \frac{n\,t_n}{(k+n-1)\,t_p}$$
4. Maximum speedup (n → ∞): S_max = tn / tp; it equals k when tn = k·tp.
5. If tn is not given, take tn = k·tp (deck p.24, Mano §9-2).
6. No calculator: cancel common factors first, then long-divide to 2 decimal places (show remainders).

**Unequal segments — clock cycle and tn** [src: Mano §9-2 "The clock cycle must be chosen to equal the time delay of the segment with the maximum propagation time"; Mano §9-3; Mano 9-5]
- tp = delay of the slowest segment (including its register delay).
- **Two delay conventions — read which one the question uses:**
  - **Convention A (register delay given separately, tr)** — Mano §9-3 FP adder and Mano 9-7: tp = largest segment delay + tr; tn = sum of all segment delays + tr (one register). Mano: 60, 70, 100, 80 ns, tr = 10 ns → tp = 100 + 10 = 110 ns, tn = 60 + 70 + 100 + 80 + 10 = 320 ns, S = 320/110 = 2.9. [src: Mano §9-3]
  - **Convention B (a register transfer delay belongs to one segment's path)** — Mano 9-5 / A2 Q13 / MTE Q7: the "5 ns transfer into R3" is added only to segment 2 (45 + 5 = 50 ns). The non-pipeline circuit removes R3 and R4, so tn = 40 + 45 + 15 = 100 ns (the 5 ns disappears). [src: Mano 9-5(b)]
  - If a question is ambiguous, state the assumption in one line and use it (paper rule: "Missing data, if any, may be assumed suitably").

**Pipeline configuration + register table** [src: Mano §9-2 Table 9-1; Mano 9-1]
1. Segment 1 loads the inputs into registers; each later segment = one combinational operation + its output register(s).
2. Write each segment as RTL (e.g. R3 ← R1 ∗ R2, R4 ← Ci).
3. Table: one row per clock, one column per register; data moves one segment per clock. For n data items and k segments the table has k + n − 1 rows.

**Conflict questions** [src: Mano §9-4; deck unit3 p.29–35]
1. Define instruction pipeline (FI DA FO EX).
2. List the three conflicts (resource, data dependency, branch).
3. For a given diagram: locate where the needed information is produced vs. where it is needed → name the conflict → give the penalty in cycles.
4. Give the remedies from the deck list with one line each.

## DE bridge
Each segment is a parallel-load register (D flip-flops + load) feeding a combinational circuit (adder, multiplier, comparator, shifter) — exactly the register + combinational logic pairs of DE; the common clock is the same clock that loads every register of a synchronous circuit. The space-time diagram is a timing diagram with one row per register stage.

## Figures needed
- pipe-ai-bi-ci: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit3-parallel-processing-pipelining.pdf page 20 (whole page) — Ai∗Bi + Ci pipeline, R1–R5, multiplier, adder, three segments.
- space-time-4seg: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit3-parallel-processing-pipelining.pdf page 22 (whole page) — 4-segment pipeline and space-time diagram T1–T6.
- conv-vs-pipelined: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit3-parallel-processing-pipelining.pdf page 27 (whole page).
- instr-pipe-branch: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit3-parallel-processing-pipelining.pdf page 28 (whole page) — flowchart of 4-segment pipeline + timing with branch at instruction 3.
- forwarding: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit3-parallel-processing-pipelining.pdf page 32 (whole page).
- control-hazard: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit3-parallel-processing-pipelining.pdf page 34 (region: the Branch Instruction / Next Instruction boxes with the "Target address available" arrow) — the same diagram as Nov-2026 B3.
- fp-adder-pipe: DRAW Four segments top to bottom, inputs exponents a, b and mantissas A, B into registers R at top. Segment 1 "Compare exponents by subtraction" (exponents a, b → difference); segment 2 "Choose exponent" (larger exponent) and "Align mantissas" (shift the mantissa with the smaller exponent right by the difference); segment 3 "Add or subtract mantissas"; segment 4 "Normalize result" with "Adjust exponent" beside it. A row of registers R between every pair of segments; outputs at the bottom: exponent and mantissa of the result. [src: Mano Fig. 9-6]
- risc-delayed-load: DRAW Two space-time tables, columns clock 1–7, rows instructions; (a) 1 LOAD R1, 2 LOAD R2, 3 ADD R1+R2, 4 STORE R3 with I A E staggered one clock each (1: I1; 2: A1 I2; 3: E1 A2 I3; 4: E2 A3 I4; 5: E3 A4; 6: E4), cell "A" of ADD at clock 4 marked "conflict"; (b) same with 3 = No-operation inserted, ADD becomes 4 and STORE 5, ending at clock 7. [src: Mano Fig. 9-9]
- risc-delayed-branch: DRAW Two tables, columns clock 1–10. (a) 1 Load, 2 Increment, 3 Add R3 to R4, 4 Subtract R5 from R6, 5 Branch to X, 6 No-op, 7 No-op, 8 Instruction in X; each row I A E starting one clock later; note "PC ← X at clock 7". (b) 1 Load, 2 Increment, 3 Branch to X, 4 Add, 5 Subtract, 6 Instruction in X, rows starting clocks 1–6, ending clock 8; note "PC ← X at clock 5". [src: Mano Fig. 9-10]

## Questions

#### Q D3-T3-01 | marks 5 | origin: ETE-2025-05 B6 | role: teach
A nonpipeline system takes 80 ns to process a task. The same task can be processed in a four-segment pipeline with a clock cycle of 20 ns. Determine the speedup ratio of the pipeline for 100 tasks. What is the maximum speedup that can be achieved?
**Answer**
Given: tn = 80 ns, k = 4, tp = 20 ns, n = 100. [src: Mano §9-2 example; deck unit3 p.24]

Pipeline time = (k + n − 1)·tp = (4 + 99) × 20 = 103 × 20 = 2060 ns.
Non-pipeline time = n·tn = 100 × 80 = 8000 ns.

$$S = \frac{n\,t_n}{(k+n-1)\,t_p} = \frac{100 × 80}{103 × 20} = \frac{8000}{2060} = \frac{400}{103}$$

400 ÷ 103: 3 × 103 = 309, remainder 91 → 910 ÷ 103 = 8 (824), remainder 86 → 860 ÷ 103 = 8 (824).
**S = 3.88**

$$S_{max} = \frac{t_n}{t_p} = \frac{80}{20} = 4$$

**Maximum speedup = 4** (= k, since tn = k·tp = 4 × 20 = 80 ns). As n grows, S approaches 4.
**End**

#### Q D3-T3-02 | marks 3 | origin: MTE-2026-09 Q3 | role: test
A non-pipeline system takes 50 ns to process a task. The same task can be processed in a six-segment pipeline with a clock cycle of 10 ns. Determine the speedup ratio of the pipeline for 100 tasks. What is the maximum speedup that can be achieved?
**Answer**
Given: tn = 50 ns, k = 6, tp = 10 ns, n = 100. [src: Mano 9-4; Mano §9-2]

Pipeline time = (6 + 99) × 10 = 1050 ns. Non-pipeline time = 100 × 50 = 5000 ns.

$$S = \frac{100 × 50}{(6 + 99) × 10} = \frac{5000}{1050} = \frac{100}{21}$$

100 ÷ 21: 4 (84), remainder 16 → 160 ÷ 21 = 7 (147), remainder 13 → 130 ÷ 21 = 6 (126).
**S = 4.76**

$$S_{max} = \frac{t_n}{t_p} = \frac{50}{10} = 5$$

**Maximum speedup = 5.** (Here tn = 50 ns < k·tp = 60 ns, so the maximum is tn/tp = 5, not k = 6.)
**End**

#### Q D3-T3-03 | marks 3 | origin: MAKEUP-2026-06 A5 | role: test
It would take ______ number of clock cycles to process 100 tasks in a seven-segment pipeline.
**Answer**
Clock cycles = k + n − 1 = 7 + 100 − 1 = **106 clock cycles**. [src: Mano §9-2]
(Same form: A2 Q12 = Mano 9-3, 200 tasks in a six-segment pipeline → 6 + 200 − 1 = 205 cycles.)
**End**

#### Q D3-T3-04 | marks 4 | origin: Mano 9-2 | role: test
Draw a space-time diagram for a six-segment pipeline showing the time it takes to process eight tasks.
**Answer**
Total clock cycles = k + n − 1 = 6 + 8 − 1 = **13 cycles**. [src: Mano §9-2, Fig. 9-4 shape]

| Segment \ Clock | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | | | | | |
| 2 | | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | | | | |
| 3 | | | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | | | |
| 4 | | | | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | | |
| 5 | | | | | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | |
| 6 | | | | | | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 |

T1 finishes after 6 cycles (fill time k = 6); after that one task completes every cycle; T8 completes at cycle 13.
**End**

#### Q D3-T3-05 | marks 10 | origin: A2 Q13 | role: test
A three segment pipeline structure is used to perform the arithmetic operation (Ai ∗ Bi) + Ci for i = 1 through 6 with a stream of numbers. R1 through R5 are registers that receive new data with every clock pulse. The pipeline configuration has the following propagation times: 40 ns for the operands to be read from memory into registers R1 and R2, 45 ns for the signal to propagate through the multiplier, 5 ns for the transfer into R3, and 15 ns to add the two numbers into R5.
a. What is the minimum clock cycle time that can be used?
b. A non-pipeline system can perform the same operation by removing R3 and R4. How long will it take to multiply and add the operands without using the pipeline?
c. Calculate the speedup of the pipeline for 10 tasks and again for 100 tasks.
d. What is the maximum speedup that can be achieved?
**Answer**
Configuration (Mano Fig. 9-2): [src: Mano §9-2]
- Segment 1: R1 ← Ai, R2 ← Bi — 40 ns
- Segment 2: R3 ← R1 ∗ R2, R4 ← Ci — 45 + 5 = 50 ns
- Segment 3: R5 ← R3 + R4 — 15 ns

a. Clock = slowest segment: **tp = 50 ns** (segment 2). [src: Mano §9-2]
b. Without R3, R4 the 5 ns transfer is gone: **tn = 40 + 45 + 15 = 100 ns**. [src: Mano 9-5(b)]
c. k = 3.

$$S_{10} = \frac{10 × 100}{(3 + 9) × 50} = \frac{1000}{600} = \frac{5}{3}$$

5 ÷ 3 = 1.666… → **S₁₀ = 1.67**

$$S_{100} = \frac{100 × 100}{(3 + 99) × 50} = \frac{10000}{5100} = \frac{100}{51}$$

100 ÷ 51: 1 (51), remainder 49 → 490 ÷ 51 = 9 (459), remainder 31 → 310 ÷ 51 = 6 (306) → **S₁₀₀ = 1.96**

d.
$$S_{max} = \frac{t_n}{t_p} = \frac{100}{50} = 2$$

**Maximum speedup = 2** (less than k = 3 because the segments are unequal).
**End**

#### Q D3-T3-06 | marks 8 | origin: MTE-2026-09 Q7 | role: test
In certain scientific computations it is necessary to perform the arithmetic operation (Ai ∗ Bi) + Ci with a stream of numbers. Specify a pipeline configuration to carry out this task. List the contents of all registers in the pipeline for i = 1 through 6. Let the following be the respective propagation times: operands to be read from memory into registers propagation time = 40 ns, signal to propagate through the multiplier propagation time = 45 ns, internal register transfer propagation time = 5 ns, and signal to propagate through the adder propagation time = 15 ns. Calculate the speedup of the pipeline for 10 tasks.
**Answer**
Configuration: [src: Mano §9-2, Fig. 9-2]
- Segment 1: R1 ← Ai, R2 ← Bi (input Ai and Bi)
- Segment 2: R3 ← R1 ∗ R2, R4 ← Ci (multiply and input Ci)
- Segment 3: R5 ← R3 + R4 (add Ci to product)

[[fig:pipe-ai-bi-ci|Pipeline for Ai∗Bi + Ci]]

Register contents (Mano Table 9-1, i = 1 to 6, k + n − 1 = 3 + 6 − 1 = 8 clocks): [src: Mano Table 9-1]

| Clock | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| 1 | A1 | B1 | — | — | — |
| 2 | A2 | B2 | A1∗B1 | C1 | — |
| 3 | A3 | B3 | A2∗B2 | C2 | A1∗B1 + C1 |
| 4 | A4 | B4 | A3∗B3 | C3 | A2∗B2 + C2 |
| 5 | A5 | B5 | A4∗B4 | C4 | A3∗B3 + C3 |
| 6 | A6 | B6 | A5∗B5 | C5 | A4∗B4 + C4 |
| 7 | — | — | A6∗B6 | C6 | A5∗B5 + C5 |
| 8 | — | — | — | — | A6∗B6 + C6 |

Timing (Convention B, as Mano 9-5): segment times 40, 45 + 5 = 50, 15 ns → tp = 50 ns. Non-pipeline (R3, R4 removed): tn = 40 + 45 + 15 = 100 ns. [src: Mano 9-5]

$$S_{10} = \frac{10 × 100}{(3 + 10 − 1) × 50} = \frac{1000}{600} = \frac{5}{3} = 1.67$$

**Speedup for 10 tasks = 1.67.**
Assumption line to write: "Non-pipeline system removes R3 and R4, so the 5 ns transfer is not counted (Mano 9-5)." (If the examiner keeps the 5 ns in tn: tn = 105 ns → 1050/600 = 7/4 = 1.75.)
**End**

#### Q D3-T3-07 | marks 10 | origin: A2 Q11 | role: test
In certain scientific computations it is necessary to perform the arithmetic operation (Ai + Bi)(Ci + Di) with a stream of numbers. Specify a pipeline configuration to carry out this task. List the contents of all registers in the pipeline for i = 1 through 6.
**Answer**
Configuration (three segments): [src: Mano 9-1; method Mano §9-2]
- Segment 1: R1 ← Ai, R2 ← Bi, R3 ← Ci, R4 ← Di (input operands)
- Segment 2: R5 ← R1 + R2, R6 ← R3 + R4 (two adders working in parallel)
- Segment 3: R7 ← R5 ∗ R6 (multiply)

Block diagram: memory → R1, R2, R3, R4 → Adder 1 (R1, R2) → R5; Adder 2 (R3, R4) → R6 → Multiplier → R7. Common clock to all registers.

Register contents (3 + 6 − 1 = 8 clocks):

| Clock | R1 | R2 | R3 | R4 | R5 | R6 | R7 |
|---|---|---|---|---|---|---|---|
| 1 | A1 | B1 | C1 | D1 | — | — | — |
| 2 | A2 | B2 | C2 | D2 | A1+B1 | C1+D1 | — |
| 3 | A3 | B3 | C3 | D3 | A2+B2 | C2+D2 | (A1+B1)(C1+D1) |
| 4 | A4 | B4 | C4 | D4 | A3+B3 | C3+D3 | (A2+B2)(C2+D2) |
| 5 | A5 | B5 | C5 | D5 | A4+B4 | C4+D4 | (A3+B3)(C3+D3) |
| 6 | A6 | B6 | C6 | D6 | A5+B5 | C5+D5 | (A4+B4)(C4+D4) |
| 7 | — | — | — | — | A6+B6 | C6+D6 | (A5+B5)(C5+D5) |
| 8 | — | — | — | — | — | — | (A6+B6)(C6+D6) |
**End**

#### Q D3-T3-08 | marks 8 | origin: Mano 9-7 | role: test
(a) Explain the four-segment floating-point adder pipeline with the example X = 0.9504 × 10³, Y = 0.8200 × 10². (b) The time delays of the four segments in this pipeline are t1 = 50 ns, t2 = 30 ns, t3 = 95 ns and t4 = 45 ns. The interface registers delay time tr = 5 ns. How long would it take to add 100 pairs of numbers in the pipeline? How can we reduce the total time to about one-half of the time calculated?
**Answer**
(a) Inputs: X = A × 2ᵃ, Y = B × 2ᵇ (normalized; A, B mantissas, a, b exponents). Segments, with registers R between them: [src: Mano §9-3, Fig. 9-6]
1. Compare the exponents (by subtraction): 3 − 2 = 1; larger exponent 3 is the result's exponent.
2. Align the mantissas: shift the mantissa of the smaller-exponent number right by the difference: Y = 0.0820 × 10³.
3. Add or subtract the mantissas: Z = 0.9504 + 0.0820 = 1.0324 × 10³.
4. Normalize the result: overflow → shift mantissa right once, increment exponent: Z = 0.10324 × 10⁴.

[[fig:fp-adder-pipe|Floating-point adder pipeline]]

(b) Convention A (separate register delay): [src: Mano §9-3 delay rule]
tp = largest segment + tr = 95 + 5 = **100 ns**.
Time for n = 100 pairs, k = 4: (k + n − 1)·tp = (4 + 99) × 100 = **10,300 ns**.

Halving: segment 3 (95 ns) is the bottleneck. Split it into two segments of about 47.5 ns each → k = 5, largest segment = 50 ns (segment 1) → tp = 50 + 5 = 55 ns.
Time = (5 + 99) × 55 = 104 × 55 = **5,720 ns** ≈ one-half of 10,300 ns.
**End**

#### Q D3-T3-09 | marks 2 | origin: ETE-2025-05 A3 | role: test
State whether the given statement is true or false. One type of parallel processing that does not fit Flynn's classification is pipelining.
**Answer**
**True.** Flynn's classification counts instruction streams and data streams; a pipeline overlaps the suboperations of a process in time, so it fits none of SISD/SIMD/MISD/MIMD. [src: Mano §9-1]
**End**

#### Q D3-T3-10 | marks 8 | origin: twin of ETE-2025-05 A3 | role: test
What is parallel processing? Explain Flynn's classification of computers with a block diagram of each class.
**Answer**
**Parallel processing**: techniques that provide simultaneous data-processing tasks to increase the computational speed and throughput of a computer (e.g. reading the next instruction while the current one executes in the ALU; multiple ALUs; multiple processors). [src: Mano §9-1]

Flynn's classification — by number of instruction streams (sequence of instructions read from memory) and data streams (operations on data in the processor): [src: Mano §9-1; deck unit3 p.9–18]

| | Single data stream | Multiple data streams |
|---|---|---|
| **Single instruction stream** | SISD | SIMD |
| **Multiple instruction streams** | MISD | MIMD |

- **SISD**: one control unit (CU) → one processor unit (PU) ↔ memory. Instructions executed sequentially; standard von Neumann machine; speed limited by memory bandwidth. Parallelism only via multiple functional units or pipelining. Block: CU —instruction stream→ PU —data stream↔ Memory.
- **SIMD**: one CU broadcasts the same instruction to many processing elements PE1…PEn; each works on its own data from memory modules M1…Mn. Only one copy of the program. Examples: array processors, systolic arrays, associative processors.
- **MISD**: several CUs, each sending a different instruction stream to its own PU, all on one data stream. Only theoretical; no practical machine.
- **MIMD**: several CU–PU pairs, each with its own instruction and data stream, connected to shared memory or by message passing. Multiprocessors (shared memory) and multicomputers (message passing).

Note: pipelining does not fit Flynn's classification.
**End**

#### Q D3-T3-11 | marks 10 | origin: ETE-2025-05 C1 | role: test
What do you understand by the term 'Pipeline Conflicts'? Explain major hazards in pipelined execution in detail. Suggest one appropriate technique to mitigate major hazards in pipelined execution. Support your answer with a suitable example.
**Answer**
**Pipeline conflicts**: difficulties that cause the instruction pipeline to deviate from its normal operation (one instruction completed per clock); the pipeline must stall. [src: Mano §9-4; deck unit3 p.29]

| Hazard | Cause | Example | Remedy |
|---|---|---|---|
| **Resource (structural)** | two segments need the same hardware (memory) at the same time | FI of instruction i+2 and FO of instruction i both access a one-port memory | separate instruction and data memories (two-port memory) |
| **Data dependency (data)** | an instruction needs the result of a previous instruction that is not yet available | ADD R1, R2, R3 then SUB R4, R1, R5 (SUB needs R1) | hardware interlock, **operand forwarding**, delayed load (compiler) |
| **Branch (control)** | branch / other instructions change PC; target not known until the branch completes | JMP or conditional branch | prefetch target, BTB, loop buffer, branch prediction, delayed branch |

[src: Mano §9-4; deck unit3 p.29–35]

**Technique — operand forwarding (for data hazards)**, example (3-stage pipeline I: fetch, A: decode/read registers/ALU, E: write result): [src: deck unit3 p.32; Mano §9-4]
```
ADD R1, R2, R3      ; R1 ← R2 + R3
SUB R4, R1, R5      ; R4 ← R1 − R5  (needs new R1)
```
Without bypassing, SUB's A stage must wait until ADD's E stage has written R1 (stall). With forwarding, the ALU result of ADD is held in the ALU result buffer and routed through a bypass path and MUX straight to the ALU input for SUB, bypassing the register file → no stall.

[[fig:forwarding|Forwarding hardware]]
**End**

#### Q D3-T3-12 | marks 8 | origin: ETE-2026-11 B3 | role: test
What do you understand by the term instruction pipeline. List the possible conflicts associated with it. Analyze the following diagram and determine which type of conflict can occur. Also, after evaluation suggest two possible remedies.
Branch Instruction: FI DA FO EX
Next Instruction: (one clock later) FI DA FO EX — arrow "Target address available" at the end of the branch's EX.
[[fig:control-hazard|Nov-2026 B3 diagram (same as deck p.34)]]
**Answer**
**Instruction pipeline**: reads consecutive instructions from memory while previous instructions are being executed in other segments, so fetch and execute phases overlap. Mano's 4 segments: **FI** fetch instruction, **DA** decode and calculate effective address, **FO** fetch operand, **EX** execute. [src: Mano §9-4; deck unit3 p.26]

**Possible conflicts**: [src: Mano §9-4]
1. Resource conflict — two segments access memory at the same time.
2. Data dependency conflict — an instruction needs a result not yet available.
3. Branch difficulty — branch and other instructions change PC.

**Analysis**: the branch's target address is available only at the end of its EX (clock 4). The next instruction was already fetched in clock 2 from the sequential address. If the branch is taken, that instruction is wrong and is discarded; the target is fetched in clock 5. → **Branch difficulty (control hazard)**; 3 clocks lost. [src: deck unit3 p.34 "Branch target address is not known until the branch instruction is completed"; ETE-2026-11 solution]

| Clock → | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Branch | FI | DA | FO | EX | | | | |
| Next (sequential) | | FI | DA | FO | ← discarded | | | |
| Target | | | | | FI | DA | FO | EX |

**Two remedies** (any two): [src: deck unit3 p.35; Mano §9-4]
1. **Branch prediction** — extra logic guesses the branch outcome and prefetches from the predicted path; a correct guess removes the penalty.
2. **Delayed branch** — the compiler places useful instructions (or no-ops) after the branch, so the pipeline keeps working while the branch completes.
(Others: prefetch target instruction, branch target buffer, loop buffer.)
**End**

#### Q D3-T3-13 | marks 10 | origin: A2 Q14 | role: test
Explain four possible hardware schemes that can be used in an instruction pipeline in order to minimize the performance degradation caused by instruction branching.
**Answer**
[src: Mano §9-4; deck unit3 p.35; Mano 9-10]
1. **Prefetch target instruction** — on a conditional branch, fetch the target instruction in addition to the instruction following the branch; both are saved until the branch is executed. If the branch is taken, the pipeline continues from the target; extension: keep fetching both streams until the decision, then discard the wrong one.
2. **Branch target buffer (BTB)** — an associative memory in the fetch segment. Each entry: address of a previously executed branch + its target instruction + the next few instructions. On decoding a branch, the BTB is searched: hit → the target instruction is available at once and prefetch continues from the new path; miss → the pipeline shifts to the new stream and stores the target in the BTB.
3. **Loop buffer** — a small, very high-speed register file in the fetch segment. A detected program loop is stored in it in its entirety (including branches) and executed without accessing memory until the final branch out.
4. **Branch prediction** — additional logic guesses the outcome of a conditional branch before it is executed and prefetches from the predicted path. A correct prediction eliminates the branch penalty.

(Delayed branch is a **compiler** (software) method, not a hardware scheme: the compiler inserts useful instructions or no-ops after the branch.)
**End**

#### Q D3-T3-14 | marks 10 | origin: A2 Q15 | role: test
Consider the four instructions in the following program. Suppose that the first instruction starts from step 1 in the four-segment pipeline. Specify what operations are performed in the four segments during step 4.
Load R1 ← M[312]
ADD R2 ← R2 + M[313]
INC R3 ← R3 + 1
STORE M[314] ← R3
**Answer**
[src: Mano §9-4, Fig. 9-8; Mano 9-11]

| Step | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Load | FI | DA | FO | **EX** |
| ADD | | FI | DA | **FO** |
| INC | | | FI | **DA** |
| STORE | | | | **FI** |

During step 4:
- **EX (Load)**: R1 ← M[312] completed — the operand word read in step 3 is transferred into R1.
- **FO (ADD)**: the operand M[313] is fetched from memory.
- **DA (INC)**: INC is decoded (register instruction, no effective address to compute).
- **FI (STORE)**: the STORE instruction is fetched from memory.

Note: FI (STORE) and FO (ADD) both access memory in step 4 — a resource conflict unless separate instruction and data memories are used (Mano Fig. 9-8 assumes separate memories). [src: Mano §9-4]
**End**

#### Q D3-T3-15 | marks 5 | origin: deck unit3 p.28 example | role: test
In the four-segment instruction pipeline (FI, DA, FO, EX), seven instructions are executed and instruction 3 is a branch that is taken. Draw the timing, and state how many steps are needed, compared with the case of no branch.
**Answer**
[src: Mano §9-4, Fig. 9-8; deck unit3 p.28]
Instruction 3 is decoded in DA at step 4; the transfer from FI to DA of the other instructions is halted until the branch is executed in step 6. The branch is taken, so a new instruction is fetched in step 7.

| Instr \ Step | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | FI | DA | FO | EX | | | | | | | | | |
| 2 | | FI | DA | FO | EX | | | | | | | | |
| 3 (Branch) | | | FI | DA | FO | EX | | | | | | | |
| 4 | | | | FI | – | – | FI | DA | FO | EX | | | |
| 5 | | | | | – | – | – | FI | DA | FO | EX | | |
| 6 | | | | | | | | | FI | DA | FO | EX | |
| 7 | | | | | | | | | | FI | DA | FO | EX |

With the branch: **13 steps**. Without a branch: k + n − 1 = 4 + 7 − 1 = **10 steps**. Branch penalty = 13 − 10 = **3 steps**. (If the branch is not taken, the instruction fetched in step 4 is used.)
**End**

#### Q D3-T3-16 | marks 4 | origin: Mano 9-9 | role: test
Formulate a six-segment instruction pipeline for a computer. Specify the operations to be performed in each segment.
**Answer**
One segment per phase of the instruction cycle: [src: Mano §9-4 six steps; deck unit3 p.26]
1. **FI** — fetch the instruction from memory.
2. **DI** — decode the instruction.
3. **CA** — calculate the effective address.
4. **FO** — fetch the operands from memory.
5. **EX** — execute the instruction.
6. **WO** — store (write) the result in the proper place.
Ideally six instructions are in progress at once; separate instruction and data memories avoid FI/FO/WO memory conflicts.
**End**

#### Q D3-T3-17 | marks 8 | origin: Mano 9-12 + 9-13 | role: test
Give an example of a program that will cause data conflict in the three-segment pipeline of Sec. 9-5, and show how delayed load removes it.
**Answer**
Three segments: I (instruction fetch), A (ALU operation), E (execute: result to register / EA to memory / address to PC). [src: Mano §9-5]
Program:
```
1. LOAD:  R1 ← M[address 1]
2. LOAD:  R2 ← M[address 2]
3. ADD:   R3 ← R1 + R2
4. STORE: M[address 3] ← R3
```
(a) Without delay:

| Clock | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 1. Load R1 | I | A | E | | | |
| 2. Load R2 | | I | A | E | | |
| 3. Add R1+R2 | | | I | **A** | E | |
| 4. Store R3 | | | | I | A | E |

Conflict: in clock 4 the E segment of instruction 2 is still placing the memory data into R2, while the A segment of ADD uses R2 → wrong value. [src: Mano §9-5, Fig. 9-9(a)]

(b) Delayed load — the compiler inserts a no-op after the load to R2:

| Clock | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| 1. Load R1 | I | A | E | | | | |
| 2. Load R2 | | I | A | E | | | |
| 3. No-operation | | | I | A | E | | |
| 4. Add R1+R2 | | | | I | A | E | |
| 5. Store R3 | | | | | I | A | E |

R2 is loaded in clock 4; ADD uses it in clock 5. The no-op costs one clock; the dependency is handled by the compiler, so the hardware does not need to check register validity. [src: Mano §9-5, Fig. 9-9(b)]
[[fig:risc-delayed-load|Three-segment pipeline timing, delayed load]]
**End**

#### Q D3-T3-18 | marks 8 | origin: Mano 9-14 + 9-15 | role: test
Give an example of a program that will cause a branch penalty in the three-segment pipeline of Sec. 9-5, and show how delayed branch is used.
**Answer**
Program: 1 Load from memory to R1, 2 Increment R2, 3 Add R3 to R4, 4 Subtract R5 from R6, 5 Branch to address X. The branch address X reaches PC only in the E segment of the branch, so instructions fetched after it would be wrong → branch penalty. [src: Mano §9-5, Fig. 9-10]

(a) Compiler inserts two no-ops after the branch:

| Clock | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1. Load | I | A | E | | | | | | | |
| 2. Increment | | I | A | E | | | | | | |
| 3. Add | | | I | A | E | | | | | |
| 4. Subtract | | | | I | A | E | | | | |
| 5. Branch to X | | | | | I | A | E | | | |
| 6. No-op | | | | | | I | A | E | | |
| 7. No-op | | | | | | | I | A | E | |
| 8. Instr. in X | | | | | | | | I | A | E |

PC ← X in clock 7; X is fetched in clock 8; two clocks wasted on no-ops.

(b) Delayed branch — rearranged: Add and Subtract are moved after the branch:

| Clock | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 1. Load | I | A | E | | | | | |
| 2. Increment | | I | A | E | | | | |
| 3. Branch to X | | | I | A | E | | | |
| 4. Add | | | | I | A | E | | |
| 5. Subtract | | | | | I | A | E | |
| 6. Instr. in X | | | | | | I | A | E |

PC ← X in clock 5; Add and Subtract are fetched and executed in the delay steps (clocks 6 and 7); X is fetched in clock 6. Same result as the original order, no wasted clocks (8 clocks instead of 10). [src: Mano §9-5]
[[fig:risc-delayed-branch|Delayed branch example]]
**End**

#### Q D3-T3-19 | marks 5 | origin: deck unit3 p.33 example | role: test
For a = b + c; d = e − f; the unscheduled code is:
```
LW  Rb, b
LW  Rc, c
ADD Ra, Rb, Rc
SW  a, Ra
LW  Re, e
LW  Rf, f
SUB Rd, Re, Rf
SW  d, Rd
```
With delayed load (a load requires that the following instruction not use its result), find the conflicts and give the scheduled code.
**Answer**
[src: deck unit3 p.33; Mano §9-4 delayed load]
Conflicts in the unscheduled code:
1. `ADD Ra, Rb, Rc` immediately after `LW Rc, c` uses Rc.
2. `SUB Rd, Re, Rf` immediately after `LW Rf, f` uses Rf.
Each would need a no-op (stall). Scheduled code (compiler reorders):
```
LW  Rb, b
LW  Rc, c
LW  Re, e        ; independent load fills the slot after LW Rc
ADD Ra, Rb, Rc
LW  Rf, f
SW  a, Ra        ; independent store fills the slot after LW Rf
SUB Rd, Re, Rf
SW  d, Rd
```
Check: no instruction uses the register loaded by the instruction just before it → no stalls, no no-ops.
**End**

# D3-T4 Microprogrammed control

## Definitions
- **Control word** — the control variables at any given time, represented by a string of 1's and 0's. [src: Mano §7-1]
- **Microprogrammed control unit** — a control unit whose binary control variables are stored in memory. [src: Mano §7-1]
- **Control memory** — the memory that is part of a control unit; usually a ROM holding the microprogram (writable control memory = dynamic microprogramming). [src: Mano §7-1]
- **Microinstruction** — a word in control memory; specifies one or more microoperations for the system (plus next-address information). [src: Mano §7-1]
- **Microprogram** — a sequence of microinstructions. [src: Mano §7-1]
- **Microoperation** — an elementary operation performed on the information stored in one or more registers (one clock). [src: Mano §4-1 (OCR line missing); chat-pack A1 Q1]
- **Microcode** — the microinstructions of the microprogram (the code generated for control memory; "microprogramming" = generating it). [src: Mano §7-3]
- **Routine** — a group of microinstructions in control memory; each computer instruction has its own microprogram routine. [src: Mano §7-2]
- **Control address register (CAR)** — specifies the address of the microinstruction. [src: Mano §7-1]
- **Control data register (CDR)** — holds the microinstruction read from memory; also called the **pipeline register**: lets the microoperations of the present microinstruction execute while the next microinstruction is generated. Needs a two-phase clock. Control can run without it (single-phase clock). [src: Mano §7-1]
- **Next-address generator / microprogram sequencer** — determines the address sequence read from control memory: increment CAR, load an address from control memory, transfer an external address, or load an initial address. [src: Mano §7-1, §7-4]
- **Mapping** — a rule that transforms the instruction code (opcode) into a control memory address. [src: Mano §7-2]
- **Subroutine register (SBR)** — stores the return address for a microprogram subroutine call. [src: Mano §7-2, §7-3]
- **Hardwired control** — control logic implemented with gates, flip-flops, decoders and other digital circuits (Basic Computer, Mano §5-4); most RISC computers use it. [src: Mano §7-1, §8-8]

## Method
**Address sequencing capabilities** (what the sequencer must do) [src: Mano §7-2]
1. Incrementing of the control address register.
2. Unconditional branch or conditional branch, depending on status bit conditions.
3. A mapping process from the bits of the instruction to an address for control memory.
4. A facility for subroutine call and return.

**Field-width numericals** [src: Mano §7-3, §7-4]
1. Control memory of 2ᵐ words → address (CAR, branch address field AD) = m bits.
2. A field of k bits encodes **2ᵏ** microoperations (Mano §7-4: "encoding the k bits in each field to provide 2ᵏ microoperations"). If one code is kept for no-operation (as Mano's F1/F2/F3 use 000 = NOP), it gives 2ᵏ − 1 microoperations.
3. Bits needed for N items = smallest k with 2ᵏ ≥ N.
4. Fields add up to the word length: leftover bits = word − (other fields).
5. One microoperation per field per microinstruction: two microoperations from the same field cannot be in one microinstruction.

**Mano's microprogrammed computer (§7-3)** [src: Mano §7-3, Fig. 7-5, 7-6, Table 7-1]
- Control memory 128 × 20 → 7-bit address. Instruction: I (1) | opcode (4) | address (11). Registers PC, AR, DR, AC; control CAR, SBR.
- Microinstruction (20 bits): **F1 (3) | F2 (3) | F3 (3) | CD (2) | BR (2) | AD (7)**; AD = 7 bits because 128 = 2⁷. Each F field encodes 7 microoperations + NOP → 21 microoperations.
- Table 7-1:

| Code | F1 | F2 | F3 |
|---|---|---|---|
| 000 | NOP | NOP | NOP |
| 001 | ADD: AC ← AC + DR | SUB: AC ← AC − DR | XOR: AC ← AC ⊕ DR |
| 010 | CLRAC: AC ← 0 | OR: AC ← AC ∨ DR | COM: AC ← AC′ |
| 011 | INCAC: AC ← AC + 1 | AND: AC ← AC ∧ DR | SHL: AC ← shl AC |
| 100 | DRTAC: AC ← DR | READ: DR ← M[AR] | SHR: AC ← shr AC |
| 101 | DRTAR: AR ← DR(0–10) | ACTDR: DR ← AC | INCPC: PC ← PC + 1 |
| 110 | PCTAR: AR ← PC | INCDR: DR ← DR + 1 | ARTPC: PC ← AR |
| 111 | WRITE: M[AR] ← DR | PCTDR: DR(0–10) ← PC | Reserved |

| CD | Condition | Symbol | | BR | Symbol | Function |
|---|---|---|---|---|---|---|
| 00 | Always = 1 | U | | 00 | JMP | CAR ← AD if condition = 1; CAR ← CAR + 1 if 0 |
| 01 | DR(15) | I | | 01 | CALL | CAR ← AD, SBR ← CAR + 1 if condition = 1; CAR ← CAR + 1 if 0 |
| 10 | AC(15) | S | | 10 | RET | CAR ← SBR |
| 11 | AC = 0 | Z | | 11 | MAP | CAR(2–5) ← DR(11–14), CAR(0, 1, 6) ← 0 |

- Mapping (Fig. 7-3): opcode xxxx → address **0 xxxx 00** (each routine gets 4 words; routines at 0, 4, 8, …, 60).

**Mano Table 7-4 sequencer input logic** [src: Mano §7-4]
MUX 1 inputs: 0 = CAR + 1 (increment), 1 = AD (branch), 2 = SBR (return), 3 = external (mapping). I1 I0 = BR bits; T = selected status bit (MUX 2 by CD).
S1 = I1; S0 = I1·I0 + I1′·T; L (load SBR) = I1′·I0·T.

## DE bridge
Control memory = a ROM (n address lines → 2ⁿ words); CAR = a register with an incrementer (half-adder chain); the next-address selector = a 4 × 1 MUX bank; F-field decoding = 3 × 8 decoders; the input logic = SOP minimization from a truth table — all DE parts.

## Figures needed
- micro-org: DRAW Fig. 7-1: left to right: "External input" → "Next-address generator (sequencer)" → "Control address register" → "Control memory (ROM)" → "Control data register" → "Control word" output; a feedback line "Next-address information" from the control data register back to the next-address generator. [src: Mano Fig. 7-1]
- addr-select: DRAW Fig. 7-2: Control memory at the bottom with output split into "Microoperations" and fields "Select a status bit" and "Branch address". "Control address register (CAR)" above the control memory. A multiplexer feeding CAR with four inputs: from "Incrementer" (CAR + 1), from "Branch address", from "Mapping logic" (input: instruction code), and from "Subroutine register (SBR)" (loaded from incrementer = return address). "Status bits" go into a status-select MUX whose output goes to "Branch logic", which drives the select lines of the address MUX ("Clock" to CAR). [src: Mano Fig. 7-2]
- micro-format: DRAW a 20-bit box split 3 | 3 | 3 | 2 | 2 | 7 labelled F1 | F2 | F3 | CD | BR | AD; under it "F1, F2, F3: microoperation fields; CD: condition for branching; BR: branch field; AD: address field". [src: Mano Fig. 7-6]
- sequencer: DRAW Fig. 7-8: Control memory (output fields: microops, CD, BR, AD) → CD selects MUX 2 (inputs: 1, I, S, Z) → output T (test) → "Input logic" with inputs I0, I1 (from BR) and T; outputs S1, S0 → MUX 1 select, and L → load of SBR. MUX 1 has four 7-bit inputs: 0 from Incrementer, 1 from AD, 2 from SBR, 3 from External (MAP); MUX 1 output → CAR (clock) → control memory address; CAR → Incrementer → MUX 1 input 0 and SBR input. [src: Mano Fig. 7-8]

## Questions

#### Q D3-T4-01 | marks 5 | origin: Mano 7-5 | role: teach
The system shown in Fig. 7-2 uses a control memory of 1024 words of 32 bits each. The microinstruction has three fields as shown in the diagram. The microoperations field has 16 bits.
a. How many bits are there in the branch address field and the select field?
b. If there are 16 status bits in the system, how many bits of the branch logic are used to select a status bit?
c. How many bits are left to select an input for the multiplexers?
**Answer**
Microinstruction (32 bits) = microoperations | select | branch address. [src: Mano §7-2, Fig. 7-2]

a. 1024 = 2¹⁰ words → branch address field = **10 bits**.
Select field = 32 − 16 − 10 = **6 bits**.
b. 16 status bits = 2⁴ → **4 bits** select a status bit.
c. 6 − 4 = **2 bits** left → select one of the 4 multiplexer inputs (increment, branch, mapping, subroutine return; 2² = 4).

| Microoperations | Select (status 4 + MUX 2) | Branch address |
|---|---|---|
| 16 | 6 | 10 |
**End**

#### Q D3-T4-02 | marks 3 | origin: ETE-2026-05 A4 | role: test
A field of ______ bits can specify 30 microoperations.
**Answer**
2⁴ = 16 < 30 ≤ 2⁵ = 32 → **5 bits**. (Even with one code kept for no-operation, 2⁵ − 1 = 31 ≥ 30.) [src: Mano §7-4]
**End**

#### Q D3-T4-03 | marks 2 | origin: MAKEUP-2026-06 A4 | role: test
A field of 5 bits can specify ______ microoperations.
**Answer**
2⁵ = **32 microoperations** (Mano §7-4: k bits → 2ᵏ). If one code is used for no-operation, 31 + NOP. [src: Mano §7-4]
**End**

#### Q D3-T4-04 | marks 8 | origin: Mano 7-2 | role: test
Explain the difference between hardwired control and microprogrammed control. Is it possible to have a hardwired control associated with a control memory?
**Answer**
| Hardwired control | Microprogrammed control |
|---|---|
| control signals generated by logic gates, flip-flops, decoders (Basic Computer, Mano §5-4) | control variables stored as microinstructions in a control memory (ROM) |
| change = redesign / rewire the hardware | change = write a new microprogram; no hardware or wiring change |
| faster ("for faster operations, a hardwired control is preferable") | slower (a control memory read every step; decoders add delay) |
| used in RISC | used with complex (CISC) instruction sets |
| no CAR / control memory / sequencer | CAR, control memory, CDR, sequencer |
[src: Mano §7-1; §7-4 decoding delay; §8-8]

Second part: **Yes.** A ROM operates as a combinational circuit (address in → word out). A hardwired control unit may use a ROM simply to implement its combinational logic (a look-up table of control signals) while the sequencing is still done by fixed hardware (e.g. sequence counter and decoder); it is not microprogrammed because no microprogram sequence is read from the memory. [src: Mano §7-1 "a ROM operates as a combinational circuit"]
**End**

#### Q D3-T4-05 | marks 4 | origin: Mano 7-3 | role: test
Define the following: (a) microoperation; (b) microinstruction; (c) microprogram; (d) microcode.
**Answer**
(a) **Microoperation** — an elementary operation performed on information stored in one or more registers during one clock pulse (e.g. AC ← AC + DR). [src: Mano §4-1 (OCR line missing); chat-pack A1 Q1]
(b) **Microinstruction** — a word in control memory; specifies one or more microoperations and next-address information. [src: Mano §7-1]
(c) **Microprogram** — a sequence of microinstructions (one routine per computer instruction), stored in control memory. [src: Mano §7-1]
(d) **Microcode** — the binary content of the microinstructions stored in control memory; generating it is called microprogramming. [src: Mano §7-3]
**End**

#### Q D3-T4-06 | marks 4 | origin: Mano 7-4 | role: test
The microprogrammed control organization shown in Fig. 7-1 has the following propagation delay times: 40 ns to generate the next address, 10 ns to transfer the address into the control address register, 40 ns to access the control memory ROM, 10 ns to transfer the microinstruction into the control data register, and 40 ns to perform the required microoperations specified by the control word. What is the maximum clock frequency that the control can use? What would the clock frequency be if the control data register is not used?
**Answer**
With CDR (pipeline register), the microoperations (40 ns) run in parallel with generating and reading the next microinstruction, so the period = the longer path: [src: Mano §7-1 CDR]
next address + CAR + ROM + CDR = 40 + 10 + 40 + 10 = **100 ns** (> 40 ns).

$$f = \frac{1}{100\ \text{ns}} = 10\ \text{MHz}$$

Without CDR, nothing overlaps: 40 + 10 + 40 + 40 = **130 ns**.

$$f = \frac{1}{130\ \text{ns}} = \frac{1000}{130}\ \text{MHz} = \frac{100}{13}\ \text{MHz} = 7.69\ \text{MHz}$$

(100 ÷ 13: 7 (91), rem 9 → 90 ÷ 13 = 6 (78), rem 12 → 120 ÷ 13 = 9.) Removing the CDR makes the control slower.
**End**

#### Q D3-T4-07 | marks 4 | origin: Mano 7-6 | role: test
The control memory in Fig. 7-2 has 4096 words of 24 bits each.
a. How many bits are there in the control address register?
b. How many bits are there in each of the four inputs shown going into the multiplexers?
c. What are the number of inputs in each multiplexer and how many multiplexers are needed?
**Answer**
a. 4096 = 2¹² → CAR = **12 bits**. [src: Mano §7-2]
b. Each input carries a control memory address → **12 bits** each.
c. Four sources (incrementer, branch address, mapping, SBR) → each multiplexer is **4 × 1** (4 inputs, 2 select lines); one per address bit → **12 multiplexers**. (Same rule as the bus: n-bit, k sources → n MUXes of k × 1.) [src: Mano §4-3 bus MUX rule]
**End**

#### Q D3-T4-08 | marks 3 | origin: Mano 7-7 | role: test
Using the mapping procedure described in Fig. 7-3, give the first microinstruction address for the following operation code: (a) 0010; (b) 1011; (c) 1111.
**Answer**
Mapping: 0 | opcode | 00 (7-bit address). [src: Mano §7-2, Fig. 7-3]
(a) 0010 → 0 0010 00 = 0001000 = **8**
(b) 1011 → 0 1011 00 = 0101100 = **44**
(c) 1111 → 0 1111 00 = 0111100 = **60**
**End**

#### Q D3-T4-09 | marks 3 | origin: Mano 7-8 | role: test
Formulate a mapping procedure that provides eight consecutive microinstructions for each routine. The operation code has six bits and the control memory has 2048 words.
**Answer**
2048 = 2¹¹ → 11-bit control address. Eight words per routine → 3 low-order bits = 000 (2³ = 8). Remaining 11 − 6 − 3 = 2 high-order bits = 00. [src: Mano §7-2 method]
**Address = 00 xxxxxx 000** (xxxxxx = opcode). Routine for opcode n starts at 8n; routines use addresses 0 to 511 (64 × 8); addresses 512 to 2047 are free for longer routines.
**End**

#### Q D3-T4-10 | marks 6 | origin: Mano 7-12 | role: test
Using Table 7-1, convert the following symbolic microoperations to register transfer statements and to binary.
a. READ, INCPC  b. ACTDR, DRTAC  c. ARTPC, DRTAC, WRITE
**Answer**
[src: Mano Table 7-1]
a. READ (F2 = 100): DR ← M[AR]; INCPC (F3 = 101): PC ← PC + 1 → **F1 F2 F3 = 000 100 101**
b. ACTDR (F2 = 101): DR ← AC; DRTAC (F1 = 100): AC ← DR → **100 101 000** (an exchange of AC and DR in one clock)
c. ARTPC (F3 = 110): PC ← AR; DRTAC (F1 = 100): AC ← DR; WRITE (F1 = 111): M[AR] ← DR. DRTAC and WRITE are **both F1 field** → only one microoperation per field per microinstruction → **cannot be written as one microinstruction**. It needs two, e.g. DRTAC, ARTPC = 100 000 110, then WRITE = 111 000 000.
(Same method: Mano 7-11, e.g. AC ← AC + 1, DR ← DR + 1 = INCAC, INCDR = 011 110 000.)
**End**

#### Q D3-T4-11 | marks 4 | origin: Mano 7-20 | role: test
Show how a 9-bit microoperation field in a microinstruction can be divided into subfields to specify 46 microoperations. How many microoperations can be specified in one microinstruction?
**Answer**
Each subfield keeps one code (all 0s) for no-operation, so a k-bit subfield gives 2ᵏ − 1 microoperations. [src: Mano §7-3 NOP = 000; §7-4]
Split 9 = **5 + 4**: 2⁵ − 1 = 31 and 2⁴ − 1 = 15 → 31 + 15 = **46 microoperations**.
Two subfields → **2 microoperations** per microinstruction (one from each).
(Three 3-bit fields would give only 3 × 7 = 21.)
**End**

#### Q D3-T4-12 | marks 8 | origin: Mano §7-3 fetch routine | role: test
For the microprogrammed computer of Mano Sec. 7-3 (control memory 128 × 20), explain the microinstruction format and write the fetch routine in register-transfer, symbolic and binary form.
**Answer**
Format (20 bits): F1 (3) | F2 (3) | F3 (3) | CD (2) | BR (2) | AD (7). [src: Mano §7-3, Fig. 7-6]
- F1, F2, F3: microoperation fields, 7 microoperations each + NOP (000); at most three microoperations, one from each field.
- CD: condition — 00 U (always 1), 01 I (DR15), 10 S (AC15), 11 Z (AC = 0).
- BR: branch type — 00 JMP, 01 CALL, 10 RET, 11 MAP.
- AD: branch address, 7 bits since 128 = 2⁷.

[[fig:micro-format|Microinstruction format]]

Fetch routine at ORG 64 (addresses 64, 65, 66): [src: Mano §7-3]

| RTL | Symbolic | Address | F1 | F2 | F3 | CD | BR | AD |
|---|---|---|---|---|---|---|---|---|
| AR ← PC | FETCH: PCTAR U JMP NEXT | 1000000 | 110 | 000 | 000 | 00 | 00 | 1000001 |
| DR ← M[AR], PC ← PC + 1 | READ, INCPC U JMP NEXT | 1000001 | 000 | 100 | 101 | 00 | 00 | 1000010 |
| AR ← DR(0–10), CAR(2–5) ← DR(11–14), CAR(0,1,6) ← 0 | DRTAR U MAP | 1000010 | 101 | 000 | 000 | 00 | 11 | 0000000 |

The MAP branches to 0xxxx00 (the routine of the opcode). No IR: the instruction stays in DR.
**End**

#### Q D3-T4-13 | marks 8 | origin: Mano §7-4 sequencer | role: test
Explain the microprogram sequencer for the control memory (Mano Fig. 7-8) and derive its input logic.
**Answer**
[src: Mano §7-4, Fig. 7-8, Table 7-4]
- **MUX 1** selects the next address for **CAR** from four 7-bit sources: 0 = CAR + 1 (incrementer), 1 = AD field (branch), 2 = SBR (return), 3 = external mapping of opcode.
- **MUX 2** selects one status bit (1, I, S, Z) by the CD field; its output is the test bit **T**.
- **Input logic**: inputs I1 I0 (the BR field) and T; outputs S1 S0 (select of MUX 1) and L (load SBR).
- The incrementer is a combinational half-adder chain; CAR output also goes to SBR (return address = CAR + 1).

[[fig:sequencer|Microprogram sequencer]]

Truth table:

| BR | I1 I0 T | MUX 1: S1 S0 | L (load SBR) | Operation |
|---|---|---|---|---|
| 00 JMP | 0 0 0 | 0 0 | 0 | CAR ← CAR + 1 |
| 00 JMP | 0 0 1 | 0 1 | 0 | CAR ← AD |
| 01 CALL | 0 1 0 | 0 0 | 0 | CAR ← CAR + 1 |
| 01 CALL | 0 1 1 | 0 1 | 1 | CAR ← AD, SBR ← CAR + 1 |
| 10 RET | 1 0 x | 1 0 | 0 | CAR ← SBR |
| 11 MAP | 1 1 x | 1 1 | 0 | CAR ← external (mapped) address |

Simplified: **S1 = I1**, **S0 = I1·I0 + I1′·T**, **L = I1′·I0·T** (three AND gates, one OR gate, one inverter).
**End**

# D3-T5 RISC-V in brief

## Definitions
- **RISC characteristics** (Mano §8-8): relatively few instructions; relatively few addressing modes; memory access limited to load and store instructions; all operations done within the registers of the CPU; fixed-length, easily decoded instruction format; single-cycle instruction execution; hardwired rather than microprogrammed control. [src: Mano §8-8]
- **CISC characteristics** (Mano §8-8): a large number of instructions (100–250); some specialized, infrequently used instructions; a large variety of addressing modes (5–20); variable-length instruction formats; instructions that manipulate operands in memory. [src: Mano §8-8]
- **RISC-V** — open, royalty-free ISA from UC Berkeley; small base + optional extensions; **RV32I** = 32-bit integer base ISA. [src: chat-pack §8.8 (P&H RISC-V Ed. / ratified spec; primary text not on disk)]
- **Registers** — 32 registers x0–x31, **x0 hardwired to 0**, XLEN = 32 in RV32I, plus pc. [src: chat-pack §8.8]
- **Instruction formats** — fixed 32-bit instructions; formats **R, I, S, U** plus variants **B, J** (six); rs1, rs2, rd at the same bit positions in every format, so they can be decoded in parallel. [src: chat-pack §8.8]

## Method
Short definitional answers only; for RISC vs CISC write a two-column table (Mano §8-8 lists). No RISC-V question has appeared in any paper yet.

## DE bridge
x0 hardwired 0 = a register whose D inputs are tied to ground (reads always give 0); fixed-length decode = a fixed decoder on fixed bit positions.

## Figures needed
- none

## Questions

#### Q D3-T5-01 | marks 10 | origin: A1 Q20 | role: teach
Write short note on the following: i) RISC architecture and ii) CISC architecture.
**Answer**
**CISC** (complex instruction set computer): aims to provide a single machine instruction for each high-level language statement, simplifying compilation. Examples VAX, IBM 370, 8086. [src: Mano §8-8]
**RISC** (reduced instruction set computer): reduces execution time by simplifying the instruction set; uses an efficient instruction pipeline to execute about one instruction per clock cycle; relies on the compiler (delayed load, delayed branch). Examples RISC-V, ARM. [src: Mano §8-8, §9-5]

| CISC | RISC |
|---|---|
| large number of instructions (100–250) | relatively few instructions |
| many addressing modes (5–20) | relatively few addressing modes |
| variable-length instruction formats | fixed-length, easily decoded format |
| instructions manipulate operands in memory | memory access only by load and store; all operations in CPU registers |
| multi-cycle instructions | single-cycle instruction execution (pipelined) |
| microprogrammed control | hardwired control |
| complexity in hardware | complexity in compiler |
[src: Mano §8-8; chat-pack A1 Q20]
**End**

#### Q D3-T5-02 | marks 2 | origin: twin of A1 Q20 (RISC-V syllabus line, deck unit3 p.2) | role: test
How many general-purpose registers does RV32I have, and what is special about x0?
**Answer**
**32 registers, x0–x31**, each 32 bits (XLEN = 32), plus pc. **x0 is hardwired to 0**: reads always give 0, writes are ignored (e.g. ADDI x0, x0, 0 is a NOP). [src: chat-pack §8.8]
**End**

#### Q D3-T5-03 | marks 2 | origin: twin of A1 Q20 (RISC-V syllabus line, deck unit3 p.2) | role: test
Name the RISC-V base instruction formats. Why are rs1, rs2 and rd kept at the same positions in every format?
**Answer**
Fixed 32-bit instructions in **R, I, S, U** formats plus the variants **B** and **J** (six formats). Keeping rs1, rs2, rd at the same bit positions lets the registers be read while the instruction is still being decoded (decode in parallel) — simple hardwired decoding, suited to pipelining. [src: chat-pack §8.8; Mano §8-8 "the operation code and register fields of the instruction code can be accessed simultaneously by the control"]
**End**
