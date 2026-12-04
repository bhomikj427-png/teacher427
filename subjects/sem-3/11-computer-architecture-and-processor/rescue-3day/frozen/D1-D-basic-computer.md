# D1-T6 Instruction codes and formats

## Definitions
- **Program** — a set of instructions that specify the operations, operands, and the sequence by which processing has to occur. [src: Mano §5-1]
- **Computer instruction** — a binary code that specifies a sequence of microoperations for the computer. [src: Mano §5-1; unit2 deck p.8]
- **Stored program concept** — instruction codes, together with data, are stored in memory; the computer reads each instruction from memory, places it in a control register (IR), and the control interprets it and executes it by issuing a sequence of microoperations. The ability to store and execute instructions is the most important property of a general-purpose computer. [src: Mano §5-1; unit2 deck p.8]
- **Instruction code** — a group of bits that instruct the computer to perform a specific operation; divided into parts, each with its own interpretation. [src: Mano §5-1]
- **Operation code (opcode)** — the group of bits of an instruction that defines the operation (add, subtract, shift, complement …). For 2ⁿ (or fewer) distinct operations the opcode needs at least n bits. An opcode is sometimes called a **macrooperation**, because it specifies a set of microoperations. [src: Mano §5-1]
- **Address part** — the bits that specify the memory word (or register) where the operand is found. A memory of 2ᵏ words needs k address bits; one of 2ᵏ registers needs a k-bit register code. [src: Mano §5-1; unit2 deck p.9]
- **Immediate operand** — the second part of the instruction is the operand itself. [src: Mano §5-1]
- **Direct address** — the address part is the address of the operand. [src: Mano §5-1; unit2 deck p.10]
- **Indirect address** — the address part is the address of a memory word in which the address of the operand is found. [src: Mano §5-1; unit2 deck p.10]
- **I bit (mode bit)** — bit 15 of a basic-computer instruction: I = 0 direct, I = 1 indirect. [src: Mano §5-1, Fig. 5-2; unit2 deck p.9]
- **Effective address (EA)** — the address of the operand in a computation-type instruction, or the target address in a branch-type instruction. Direct: EA = address part. Indirect: EA = M[address part]. [src: Mano §5-1; unit2 deck p.10]
- **Accumulator (AC)** — the single processor register of a one-register computer; the operation is performed with the memory operand and AC. [src: Mano §5-1]

## Method
**A. Basic computer (BC) instruction formats** — memory 4096 × 16, so 12 address bits; 16-bit instruction. [src: Mano §5-3 Fig. 5-5; unit2 deck p.9, p.17]

| Type | Bits 15 | 14–12 | 11–0 | Hex range |
|---|---|---|---|---|
| Memory-reference (MRI) | I | opcode 000 … 110 | address | 0xxx–6xxx (I = 0), 8xxx–Exxx (I = 1) |
| Register-reference | 0 | 111 | register operation (one bit per instruction) | 7xxx |
| Input–output | 1 | 111 | I/O operation (one bit per instruction) | Fxxx |

**B. The 25 BC instructions** [src: Mano Table 5-2; unit2 deck p.18]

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

**C. Decoding a 16-bit instruction** [src: Mano §5-3, Table 5-2]
1. Write it in hex (group 4 bits).
2. Bits 14–12 = opcode. If ≠ 111 → MRI: bit 15 = I, bits 11–0 = address; name from the table.
3. If opcode = 111: bit 15 = 0 → register-reference, bit 15 = 1 → I/O; the single 1 among bits 11–0 names the instruction (hex code in the table).
4. State in RTL what it does (direct: uses M[address]; indirect: M[M[address]]).

**D. Bit-counting form ("how many bits in each field")** [src: Mano §5-1, Problem 5-1]
1. Address bits = k where memory words = 2ᵏ (use 1K = 2¹⁰, so 256K = 2⁸ × 2¹⁰ = 2¹⁸).
2. Register-code bits = log₂(number of registers).
3. Mode bit I = 1 bit (if present).
4. Opcode bits = word length − (I + register code + address).
5. Draw the format box with the bit count under each field; memory address inputs = k, data inputs = word length.

**E. "How many instructions can be encoded"** [src: Mano §5-1; Mano §5-3; unit2 deck p.17]
1. n opcode bits → 2ⁿ distinct opcodes (Mano: 64 operations need 6 bits).
2. If one opcode value is reserved to mean "not a memory reference" (BC: 111), MRIs = 2ⁿ − 1 (BC: 7).
3. With the reserved opcode, each bit of the address field can name one instruction (BC: 12 register-reference with I = 0; I/O with I = 1, 6 used of 12 possible).
4. BC total = 7 + 12 + 6 = 25.

## DE bridge
The opcode field feeds a 3×8 **decoder** (D₀…D₇), exactly the DE decoder; "k address bits for 2ᵏ words" is the DE rule "n address lines → 2ⁿ words of ROM/RAM".

## Figures needed
- bc-formats: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 17 (whole page: the three formats)
- bc-instr-table: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 18 (whole page: 25-instruction table)
- direct-indirect: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 10 (lower half: ADD 457 at address 22, ADD 300 at address 35 → 1350)
- three-word-placement: DRAW a memory column with addresses on the left: 0100H "3A ← opcode (word 1), PC points here"; 0101H "25 ← address high byte (word 2)"; 0102H "30 ← address low byte (word 3)"; 0103H "… next instruction"; gap "⋮"; 2530H "7B ← 8-bit operand"; a curved arrow from words 2–3 ("effective address 2530H") to location 2530H; arrow from 2530H to a box "DR".

## Questions
#### Q D1-T6-01 | marks 3 | origin: ETE-2026-11 A2 | role: teach
Memory 256K words × 32 bits. Instruction in one word: indirect bit, opcode, register code for one of 64 registers, address part. Bits in (i) opcode (ii) register code (iii) address? (Same as ETE-2026-05 A3, A2 Q1 = Mano 5-1, which also asks: draw the format; how many bits in the data and address inputs of the memory?)
**Answer**
(iii) Address part: 256K = 2⁸ × 2¹⁰ = 2¹⁸ ⇒ **18 bits**
(ii) Register code: 64 = 2⁶ ⇒ **6 bits**
Indirect bit: **1 bit**
(i) Opcode = 32 − 1 − 6 − 18 ⇒ **7 bits**

| I | Opcode | Register | Address |
|---|---|---|---|
| 1 | 7 | 6 | 18 |

Total = 1 + 7 + 6 + 18 = 32 bits.
Memory: **address inputs = 18**, **data inputs = 32**.
**End**

#### Q D1-T6-02 | marks 4 | origin: A2 Q4 (Mano 5-6; MTE-2026-09 Q2 = part a) | role: test
Consider the instruction formats of the basic computer and the list of instructions. For each of the following 16-bit instructions give the equivalent four-digit hexadecimal code and explain in your own words what the instruction is going to perform. a. 0001 0000 0010 0100  b. 1011 0001 0010 0100  c. 0111 0000 0010 0000
**Answer**
a. 0001 0000 0010 0100 = **1024H**. I = 0, opcode 001 = **ADD**, address 024 → memory-reference, direct. AC ← AC + M[024], E ← carry out.
b. 1011 0001 0010 0100 = **B124H**. I = 1, opcode 011 = **STA**, address 124 → memory-reference, indirect. EA = M[124]; M[EA] ← AC, i.e. M[M[124]] ← AC.
c. 0111 0000 0010 0000 = **7020H**. Opcode 111, I = 0 → register-reference; bit 5 = 1 → **INC**: AC ← AC + 1.
**End**

#### Q D1-T6-03 | marks 3 | origin: MTE-2026-09 Q5 (Mano 5-2) | role: test
What is the difference between a direct and an indirect address instruction? How many references to memory are needed for each type of instruction to bring an operand into a processor register?
**Answer**
- Direct (I = 0): the address part of the instruction is the effective address (the operand's address). Operand fetch needs **1 memory reference** (after the instruction fetch).
- Indirect (I = 1): the address part is the address of a memory word that holds the operand's address. Needs **2 memory references**: first to read the effective address, second to read the operand.
- Example: ADD 32E direct: AC ← AC + M[32E]. ADD 32E indirect: AC ← AC + M[M[32E]].
**End**

#### Q D1-T6-04 | marks 5 | origin: ETE-2025-05 B4 (Mano 5-16 b) | role: test
A computer uses a memory of 65,536 words with eight bits in each word. It has the following registers: PC, AR, TR (16 bits each), and AC, DR, IR (eight bits each). A memory-reference instruction consists of three words: an 8-bit operation-code (one word) and a 16-bit address (in the next two words). All operands are eight bits. There is no indirect bit. Draw a diagram showing the placement in memory of a typical three-word instruction and the corresponding 8-bit operand. Support your answer with a suitable example.
**Answer**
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
**End**

#### Q D1-T6-05 | marks 4 | origin: twin of ETE-2026-11 A2 + Mano §5-3 encoding | role: test
A memory unit has 64K words of 24 bits. An instruction occupies one word: an indirect bit, an opcode and an address part. (a) Bits in the address part and the opcode? (b) How many distinct opcodes can be encoded? (c) If, as in the basic computer, the all-ones opcode is reserved for register-reference (I = 0) and I/O (I = 1) instructions in which each bit of the address field specifies one operation, how many memory-reference, register-reference and I/O instructions can the computer have at most?
**Answer**
(a) 64K = 2⁶ × 2¹⁰ = 2¹⁶ ⇒ address = **16 bits**; opcode = 24 − 1 − 16 = **7 bits**.
(b) 2⁷ = **128 opcodes**.
(c) Memory-reference = 128 − 1 = **127** (each with direct/indirect mode).
Register-reference: opcode 1111111, I = 0, one per address bit = **16**.
I/O: opcode 1111111, I = 1, one per address bit = **16**.
Maximum total = 127 + 16 + 16 = **159** (basic computer, same rule: 7 + 12 + 6 used = 25).
**End**

#### Q D1-T6-06 | marks 3 | origin: twin of ETE-2026-11 A2 | role: opener
A computer uses a memory of 1M words of 32 bits each. An instruction is stored in one word and has an indirect bit, an operation code, a register code part to specify one of 32 registers, and an address part. How many bits are there in each part?
**Answer**
Address: 1M = 2²⁰ ⇒ **20 bits**. Register: 32 = 2⁵ ⇒ **5 bits**. I = **1 bit**.
Opcode = 32 − 1 − 5 − 20 = **6 bits**.

| I | Opcode | Register | Address |
|---|---|---|---|
| 1 | 6 | 5 | 20 |
**End**

#### Q D1-T6-07 | marks 2 | origin: SPL Q5 | role: opener
What is meant by instruction? What is the stored program concept?
**Answer**
- Instruction: a binary code (group of bits) that tells the computer to perform a specific operation; it specifies a sequence of microoperations. It has an opcode (the operation) and an address/operand part (where the data is).
- Stored program concept: instructions and data are stored together in memory; the computer reads each instruction into the instruction register, decodes it and executes it by a sequence of microoperations. Changing the program changes the task without changing the hardware.
**End**

---

# D1-T7 Timing, instruction cycle, execution

## Definitions
- **Master clock** — clock pulses go to all flip-flops and registers; a pulse changes a register only when that register is enabled by a control signal. [src: Mano §5-4]
- **Hardwired control** — control logic built from gates, flip-flops, decoders; fast; changes need rewiring. **Microprogrammed control** — control information stored in a control memory; changes by updating the microprogram. [src: Mano §5-4; unit2 deck p.20]
- **Sequence counter (SC)** — 4-bit counter, incremented or cleared synchronously; its outputs go to a 4×16 decoder giving timing signals T₀ … T₁₅. Only one Tᵢ is 1 at a time, for one clock cycle. [src: Mano §5-4, Fig. 5-6; unit2 deck p.21–22]
- **Operation decoder** — 3×8 decoder on IR(12–14) giving D₀ … D₇; the subscript = the binary value of the opcode. [src: Mano §5-4]
- **I flip-flop** — holds bit 15 of the instruction. [src: Mano §5-4]
- **Control function** — Boolean condition (e.g. D₃T₄) that triggers a microoperation at the next positive clock edge. Example D₃T₄: SC ← 0. [src: Mano §5-4]
- **Instruction cycle** — 1. fetch an instruction from memory; 2. decode it; 3. read the effective address from memory if the instruction has an indirect address; 4. execute; then back to 1. [src: Mano §5-5; unit2 deck p.23]
- **r = D₇I′T₃** (register-reference), **p = D₇IT₃** (input–output), **Bᵢ = IR(i)**. [src: Mano §5-5 Table 5-3, §5-7 Table 5-5; unit2 deck p.26, p.33]
- **Interrupt flip-flop R** — R = 0: instruction cycle; R = 1: interrupt cycle. **IEN** — interrupt enable flip-flop. **FGI / FGO** — input / output flags. [src: Mano §5-7; unit2 deck p.31, p.36]
- **Interrupt cycle** — a hardware implementation of a branch-and-save-return-address operation: return address saved in M[0], control goes to address 1. [src: Mano §5-7; unit2 deck p.36]

## Method
**A. Timing** [src: Mano §5-4, Fig. 5-7; unit2 deck p.22]
1. SC responds to the positive clock transition; Tᵢ is active for one whole clock cycle.
2. A statement "Tᵢ: X ← Y" sets up the path during Tᵢ; the transfer happens at the positive edge that ends Tᵢ; the same edge increments SC.
3. "SC ← 0" makes T₀ the next timing signal instead of Tᵢ₊₁. If SC is incremented we do not write SC ← SC + 1.
4. Memory read/write starts at the rising edge of a timing signal and finishes before the next positive edge (no wait cycles in the BC).

**B. Fetch and decode** (with interrupt, T replaced by R′T) [src: Mano §5-5, §5-7, Table 5-6; unit2 deck p.24, p.37]
- R′T₀: AR ← PC (S₂S₁S₀ = 010, LD(AR))
- R′T₁: IR ← M[AR], PC ← PC + 1 (S₂S₁S₀ = 111, memory read, LD(IR), INR(PC))
- R′T₂: D₀ … D₇ ← Decode IR(12–14), AR ← IR(0–11), I ← IR(15)

**C. Type of instruction at T₃** [src: Mano §5-5 Fig. 5-9; unit2 deck p.25]
- D₇′IT₃: AR ← M[AR] (indirect: EA read from memory)
- D₇′I′T₃: nothing (direct: EA already in AR)
- D₇I′T₃: execute a register-reference instruction
- D₇IT₃: execute an input–output instruction

**D. Memory-reference execution (starts at T₄)** [src: Mano §5-6 Table 5-4, Table 5-6; unit2 deck p.27–30, p.40]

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

**E. Register-reference execution (r = D₇I′T₃; all end with r: SC ← 0)** [src: Mano Table 5-3; unit2 deck p.26]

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

I/O (p = D₇IT₃; p: SC ← 0): pB₁₁ INP: AC(0–7) ← INPR, FGI ← 0; pB₁₀ OUT: OUTR ← AC(0–7), FGO ← 0; pB₉ SKI: if (FGI = 1) then (PC ← PC + 1); pB₈ SKO: if (FGO = 1) then (PC ← PC + 1); pB₇ ION: IEN ← 1; pB₆ IOF: IEN ← 0. [src: Mano Table 5-5; unit2 deck p.33]

**F. Interrupt** [src: Mano §5-7; unit2 deck p.36–37]
- T₀′T₁′T₂′(IEN)(FGI + FGO): R ← 1
- RT₀: AR ← 0, TR ← PC
- RT₁: M[AR] ← TR, PC ← 0
- RT₂: PC ← PC + 1, IEN ← 0, R ← 0, SC ← 0
- Address 1 holds a BUN to the service routine; the routine ends with ION and then BUN 0 indirect (return address read from M[0]).

**G. Full flowchart** — start: SC ← 0, IEN ← 0, R ← 0; R = 0 → fetch/decode (R′T₀ … R′T₂) → D₇? → I? → four paths; R = 1 → RT₀, RT₁, RT₂. [[fig:bc-flowchart|Flowchart for computer operation]] [src: Mano Fig. 5-15; unit2 deck p.39]

**H. Trace method (given PC, memory, AC → register values)** [src: Mano Problems 5-9 to 5-12]
1. T₀: AR = PC. T₁: IR = M[AR], PC = PC + 1. T₂: decode IR: I = bit 15, opcode = bits 14–12, AR = bits 11–0.
2. T₃: if I = 1, AR = M[AR] (12 low bits).
3. Execute per table D or E; do any addition in binary/hex column by column, carry out → E.
4. Report every asked register at the end; SC = 0000 at the end of the cycle.

## DE bridge
SC is the DE 4-bit binary counter with synchronous clear (CLR beats INR), and T₀ … T₁₅ are the outputs of a DE 4×16 decoder on it; D₀ … D₇ come from a 3×8 decoder on the opcode bits.

## Figures needed
- bc-control-unit: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 21 (whole page: IR, 3×8 decoder, 4×16 decoder, SC, control logic gates)
- bc-timing: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 22 (whole page: clock, T₀–T₄, D₃, CLR SC for D₃T₄: SC ← 0)
- bc-fetch-bus: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 24 (whole page: fetch-phase register transfers on the bus)
- bc-mri-flowchart: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 30 (whole page: flowchart of the 7 MRIs)
- bc-bsa: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 28 (top half: BSA 135 before/after)
- bc-interrupt: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 37 (whole page: interrupt RTL + memory before/after, PC = 256 → 1)
- bc-flowchart: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 39 (whole page: complete flowchart with R, D₇, I branches)
- c7t3-timing: DRAW a timing diagram, 6 clock cycles. Rows: Clock (positive edges labelled, left to right, T₀ T₁ T₂ T₃ T₀ T₁ — each label is the edge that ENDS that timing signal); T₀ high in cycle 1 and again in cycle 5; T₁ high in cycle 2 and cycle 6; T₂ high in cycle 3; T₃ high in cycle 4; T₄ flat low throughout (label "T₄ never occurs"); C₇ rises at the edge labelled T₁ (end of cycle 2) and stays high; CLR SC (= C₇T₃) high only during cycle 4; SC value row: 0, 1, 2, 3, 0, 1. Vertical dashed line at the edge labelled T₃ with note "SC cleared here".

## Questions
#### Q D1-T7-01 | marks 10 | origin: A2 Q7 (Mano 5-12; = MTE-2026-09 Q6) | role: teach
The content of PC in the basic computer is 3AF (all numbers in hexadecimal). The content of AC is 7EC3. The content of memory at address 3AF is 932E. The content of memory at address 32E is 09AC. The content of memory at address 9AC is 8B9F. a. What is the instruction that will be fetched and executed next? b. Show the binary operation that will be performed in the AC when the instruction is executed. c. Give the contents of registers PC, AR, DR, AC and IR in hexadecimal and the values of E, I and the sequence counter SC in binary at the end of the instruction cycle.
**Answer**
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
**End**

#### Q D1-T7-02 | marks 10 | origin: A2 Q6 (Mano 5-9) + Mano 5-7 | role: test
The content of AC in the basic computer is hexadecimal A937 and the initial value of E is 1. Determine the contents of AC, E, PC, AR and IR in hexadecimal after the execution of the CLA instruction. Repeat 11 more times, starting from each one of the register-reference instructions. The initial value of PC is hexadecimal 021. (Also: what two instructions are needed to set E to 1?)
**Answer**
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
**End**

#### Q D1-T7-03 | marks 10 | origin: Mano 5-10 | role: test
An instruction at address 021 in the basic computer has I = 0, an operation code of the AND instruction, and an address part equal to 083 (all numbers in hexadecimal). The memory word at address 083 contains the operand B8F2 and the content of AC is A937. Go over the instruction cycle and determine the contents of PC, AR, DR, AC and IR at the end of the execute phase. Repeat the problem six more times starting with an operation code of another memory-reference instruction.
**Answer**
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
**End**

#### Q D1-T7-04 | marks 10 | origin: Mano 5-11 | role: test
Show the contents in hexadecimal of registers PC, AR, DR, IR and SC of the basic computer when an ISZ indirect instruction is fetched from memory and executed. The initial content of PC is 7FF. The content of memory at address 7FF is EA9F. The content of memory at address A9F is 0C35. The content of memory at address C35 is FFFF. Give the answer in a table with five columns, one for each register, and a row for each timing signal. Show the contents of the registers after the positive transition of each clock pulse.
**Answer**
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
**End**

#### Q D1-T7-05 | marks 10 | origin: A2 Q5 (Mano 5-8) | role: test
In the context of a basic computer, with the help of a timing diagram explain the working of the microoperation C₇T₃: SC ← 0. (Mano: C₇ is activated with the positive clock transition associated with T₁.)
**Answer**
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
**End**

#### Q D1-T7-06 | marks 10 | origin: A2 Q8 (Mano 5-16 c) | role: test
A computer uses a memory of 65,536 words with eight bits in each word. It has the registers PC, AR, TR (16 bits each), and AC, DR, IR (eight bits each). A memory-reference instruction consists of three words: an 8-bit operation code (one word) and a 16-bit address (in the next two words). All operands are eight bits. There is no indirect bit. List the sequence of microoperations for fetching a memory-reference instruction and then placing the operand in DR. Start from timing signal T₀.
**Answer**
(Assume the first address word is the high byte.)
- T₀: AR ← PC
- T₁: IR ← M[AR], PC ← PC + 1  (opcode)
- T₂: AR ← PC
- T₃: TR(8–15) ← M[AR], PC ← PC + 1  (address high byte)
- T₄: AR ← PC
- T₅: TR(0–7) ← M[AR], PC ← PC + 1  (address low byte)
- T₆: AR ← TR  (16-bit effective address)
- T₇: DR ← M[AR]  (8-bit operand)
**End**

#### Q D1-T7-07 | marks 8 | origin: deck unit2 p.37 example (Mano Fig. 5-14) + Mano 5-18 | role: test
(a) An interrupt occurs and R is set to 1 while the basic computer is executing the instruction at address 255. An I/O service program starts at address 1120 and address 1 holds BUN 1120. List the register transfers of the interrupt cycle and give the contents of PC and M[0] after it; explain how control returns to the main program. (b) An output program resides in memory starting from address 2300. It is executed after the computer recognizes an interrupt when FGO becomes 1 (while IEN = 1). What instruction must be placed at address 1? What must be the last two instructions of the output program?
**Answer**
(a) R ← 1 when T₀′T₁′T₂′(IEN)(FGI + FGO) = 1 (during execute of the instruction at 255; PC = 256).
- RT₀: AR ← 0, TR ← PC (TR = 256)
- RT₁: M[AR] ← TR, PC ← 0 → **M[0] = 256**
- RT₂: PC ← PC + 1, IEN ← 0, R ← 0, SC ← 0 → **PC = 1**
- Next fetch reads address 1: BUN 1120 → PC = 1120, the service program runs.
- At its end: ION (IEN ← 1), then **BUN 0 indirect**: EA = M[0] = 256 → PC = 256, the main program continues.
[[fig:bc-interrupt|Interrupt cycle: before (PC = 256) and after (PC = 1, M[0] = 256)]]
(b) Address 1: **BUN 2300** (direct branch to the output program).
Last two instructions: **ION** (re-enable interrupts, IEN ← 1) and **BUN 0 I** (indirect branch through M[0] to the return address).
**End**

#### Q D1-T7-08 | marks 8 | origin: twin of A2 Q7 (Mano 5-12) | role: opener
The content of PC in the basic computer is 100 (hex). AC = FFFF. M[100] = A200, M[200] = 0350, M[350] = 1234. What instruction is fetched and executed? List the microoperations with timing signals and give PC, AR, DR, AC, IR, I and SC at the end of the instruction cycle.
**Answer**
- T₀: AR ← PC = 100
- T₁: IR ← M[100] = A200, PC ← 101. A200 = 1010 0010 0000 0000 → I = 1, opcode 010 = **LDA indirect**, address 200.
- T₂: AR ← 200, I ← 1, D₂ = 1
- T₃ (D₇′IT₃): AR ← M[200] = 0350 → AR = 350
- T₄ (D₂T₄): DR ← M[350] = 1234
- T₅ (D₂T₅): AC ← DR = 1234, SC ← 0

| PC | AR | DR | AC | IR | I | SC |
|---|---|---|---|---|---|---|
| 101 | 350 | 1234 | 1234 | A200 | 1 | 0000 |
**End**

---

# D1-T8 Control gates of registers, memory and bus

## Definitions
- **Control logic gates** — the combinational circuit whose inputs are D₀…D₇, T₀…T₁₅, I, IR(0–11), AC (sign and zero), DR (zero) and the seven flip-flops; its outputs drive: the inputs of the nine registers, memory read/write, set/clear/complement of flip-flops, S₂S₁S₀ of the bus, and the AC adder-and-logic circuit. [src: Mano §5-9; unit2 deck p.42]
- **LD / INR / CLR** — load (parallel transfer from bus or adder), increment, clear inputs of a register (Mano Fig. 2-11 type, 74163-like). Clear has priority over load and increment. [src: Mano §5-9, §2-6 Table 2-5]
- **Bus select encoder** — x₁ … x₇ = 1 when AR, PC, DR, AC, IR, TR, memory must drive the bus; an 8×3 encoder turns them into S₂S₁S₀. [src: Mano §5-9 Table 5-7, Fig. 5-18; unit2 deck p.45]
- **Bus select codes** — S₂S₁S₀: 000 none, 001 AR, 010 PC, 011 DR, 100 AC, 101 IR, 110 TR, 111 memory. [src: Mano Fig. 5-4, Table 5-7; unit2 deck p.16]

## Method
**A. Control gates of a register (scan-and-OR)** [src: Mano §5-9; unit2 deck p.43]
1. Scan the full list of register transfers (Table 5-6) for every statement whose destination is the register.
2. Classify each: transfer from bus/adder → LD; R ← R + 1 → INR; R ← 0 → CLR.
3. LD = OR of the control functions of the LD statements; same for INR, CLR. Conditional statements ("if (DR = 0) then …") AND the condition into the term.
4. Factor common terms to minimize gates (e.g. (D₀ + D₁ + D₂ + D₆)T₄; r and p shared).
5. Draw: one AND gate per term, one OR per input, output → LD / INR / CLR of the register.
Worked by the deck: LD(AR) = R′T₀ + R′T₂ + D₇′IT₃; CLR(AR) = RT₀; INR(AR) = D₅T₄. [[fig:ar-gates|Control gates associated with AR]]

**B. Memory read / write** [src: Mano §5-9]
- Read: every statement with "← M[AR]": Read = R′T₁ + D₇′IT₃ + (D₀ + D₁ + D₂ + D₆)T₄.
- Write: every statement "M[AR] ←": Write = D₃T₄ + D₅T₄ + D₆T₆ + RT₁.

**C. Bus select (S₂S₁S₀)** [src: Mano §5-9 Table 5-7; unit2 deck p.45]
1. For each register, list the statements in which it is the **source** placed on the bus → xᵢ = OR of their control functions. (Transfers that go through the adder-and-logic circuit, e.g. AC ← DR, AC ← AC + DR, do not use the bus.)
2. Encoder: S₀ = x₁ + x₃ + x₅ + x₇; S₁ = x₂ + x₃ + x₆ + x₇; S₂ = x₄ + x₅ + x₆ + x₇.
3. x₇ (memory) = Read expression (the same gates drive memory Read).

**D. Single flip-flop control** — use the excitation table of the named flip-flop (see D1-T4 method): table Condition | Operation | needed J K → collect. [src: Mano §5-9 "Control of Single Flip-flops", Table 1-3]

## DE bridge
LD/INR/CLR are the DE counter-with-parallel-load inputs; each control function is an AND gate (minterm-like product) and each input is the OR of those products (SOP); S₂S₁S₀ come from a DE 8×3 encoder driving the select lines of the bus multiplexers.

## Figures needed
- ar-gates: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 43 (whole page: RTL scan list, three expressions, gate diagram into AR)
- ien-gates: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 44 (whole page: JK IEN with pB₇, pB₆, RT₂)
- bus-encoder: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 45 (whole page: x₁ = D₄T₄ + D₅T₅, encoder table, encoder block)
- ac-gates: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 47 (whole page: AC LD/INR/CLR gate structure)
- bc-bus: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 15 (whole page: Fig. 5-4 common bus, select numbers 1–7)
- pc-gates: DRAW register block "PC (12 bits)" with inputs LD, INR, CLR and Clock. LD: AND(D₄,T₄), AND(D₅,T₅) → OR → LD. CLR: AND(R,T₁) → CLR. INR: gates AND(R′,T₁), AND(R,T₂), AND(D₆,T₆,DRz) where DRz = NOR of DR(0–15); r = AND(D₇,I′,T₃); inside r-group: AND(B₄,AC(15)′), AND(B₃,AC(15)), AND(B₂,ACz) where ACz = NOR of AC(0–15), AND(B₁,E′) → OR4 → AND with r; p = AND(D₇,I,T₃); inside p-group: AND(B₉,FGI), AND(B₈,FGO) → OR2 → AND with p; all five terms (R′T₁, RT₂, D₆T₆DRz, r-term, p-term) → OR5 → INR.
- r-ff-gates: DRAW JK flip-flop "R": J input from AND3(NOR(T₀,T₁,T₂), IEN, OR(FGI,FGO)); K input from AND(R,T₂); clock; Q = R.

## Questions
#### Q D1-T8-01 | marks 10 | origin: A2 Q10 (Mano 5-21) | role: teach
Derive the control gates associated with the program counter PC in the basic computer. Draw the logic diagram of the gates and show how the output is connected to the LD, INR and CLR inputs of PC. Minimize the number of gates.
**Answer**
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
**End**

#### Q D1-T8-02 | marks 3 | origin: ETE-2026-11 A3 (= A2 Q2 = Mano 5-3) | role: test
The following control inputs are active in the common bus system taught in class. For each case give the register transfer executed at the next clock transition.

| | S₂S₁S₀ | LD of | Memory | Adder |
|---|---|---|---|---|
| a | 111 | IR | Read | — |
| b | 110 | PC | — | — |
| c | 100 | DR | Write | — |
| d | 000 | AC | — | Add |
(Nov-2026 paper asks a and b only.)
**Answer**
Bus codes: 001 AR, 010 PC, 011 DR, 100 AC, 101 IR, 110 TR, 111 memory.
a. 111 → memory word at address AR on the bus, read, loaded into IR: **IR ← M[AR]**
b. 110 → TR on the bus, loaded into PC: **PC ← TR**
c. 100 → AC on the bus; loaded into DR and written into memory: **DR ← AC, M[AR] ← AC**
d. 000 → no register on the bus; adder adds DR to AC, result loaded into AC: **AC ← AC + DR**
**End**

#### Q D1-T8-03 | marks 10 | origin: A2 Q3 (Mano 5-4) | role: test
The following register transfers are to be executed in the system of Fig. 5-4. For each transfer specify (1) the binary value of S₂S₁S₀; (2) the register whose LD control input must be active (if any); (3) a memory read or write (if needed); (4) the operation in the adder and logic circuit (if any). a. AR ← PC  b. IR ← M[AR]  c. M[AR] ← TR  d. AC ← DR, DR ← AC (done simultaneously)
**Answer**

| Transfer | S₂S₁S₀ | LD | Memory | Adder and logic |
|---|---|---|---|---|
| a. AR ← PC | 010 | AR | — | — |
| b. IR ← M[AR] | 111 | IR | Read | — |
| c. M[AR] ← TR | 110 | — | Write | — |
| d. AC ← DR, DR ← AC | 100 | AC, DR | — | transfer DR to AC |

d: AC drives the bus into DR; at the same edge DR passes through the adder-and-logic circuit into AC (old values used, so it is a swap).
**End**

#### Q D1-T8-04 | marks 8 | origin: Mano 5-22 + Mano §5-9 (Read) + Mano 5-25 | role: test
(a) Derive the control gates for the write input of the memory in the basic computer. (b) Derive the read input of memory. (c) Derive the Boolean expression for the gate structure that clears SC to 0; show how the output is connected to the INR and CLR inputs of SC.
**Answer**
(a) Statements M[AR] ← …: D₃T₄ (STA), D₅T₄ (BSA), D₆T₆ (ISZ), RT₁ (interrupt).
**Write = D₃T₄ + D₅T₄ + D₆T₆ + RT₁ = (D₃ + D₅)T₄ + D₆T₆ + RT₁**
(b) Statements … ← M[AR]: R′T₁ (fetch), D₇′IT₃ (indirect), D₀T₄, D₁T₄, D₂T₄, D₆T₄.
**Read = R′T₁ + D₇′IT₃ + (D₀ + D₁ + D₂ + D₆)T₄** (same function = x₇ of the bus encoder)
(c) Statements SC ← 0: RT₂; D₀T₅, D₁T₅, D₂T₅, D₅T₅; D₃T₄, D₄T₄; D₆T₆; r = D₇I′T₃; p = D₇IT₃.
r + p = D₇T₃(I′ + I) = D₇T₃.
**CLR(SC) = RT₂ + (D₀ + D₁ + D₂ + D₅)T₅ + (D₃ + D₄)T₄ + D₆T₆ + D₇T₃**
Output of this OR gate → CLR of SC. INR(SC) = S (start–stop flip-flop: SC counts while S = 1; HLT clears S and stops counting). CLR has priority over INR, so when CLR = 1 SC goes to 0.
**End**

#### Q D1-T8-05 | marks 8 | origin: Mano 5-24 + Mano §5-9 Table 5-7 (deck unit2 p.45) | role: test
Derive the Boolean expression for x₂ (Table 5-7) and show that x₂ can be generated with one AND gate and one OR gate. Also give x₁ and the encoder equations for S₂, S₁, S₀.
**Answer**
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
**End**

#### Q D1-T8-06 | marks 8 | origin: Mano 5-23 + deck unit2 p.44 | role: test
(a) Show the complete logic of the interrupt flip-flop R in the basic computer. Use a JK flip-flop and minimize the number of gates. (b) Give the control inputs of IEN (JK).
**Answer**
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
**End**

#### Q D1-T8-07 | marks 8 | origin: deck unit2 p.46–47 (Mano §5-10, Fig. 5-20) | role: test
Derive the gate structure that controls the LD, INR and CLR inputs of AC in the basic computer.
**Answer**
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
**End**

#### Q D1-T8-08 | marks 4 | origin: twin of deck unit2 p.43 (AR gates) | role: opener
Derive the control gates for the LD, INR and CLR inputs of DR, and the LD input of IR and TR, in the basic computer.
**Answer**
DR: D₀T₄, D₁T₄, D₂T₄, D₆T₄: DR ← M[AR]; D₆T₅: DR ← DR + 1.
**LD(DR) = (D₀ + D₁ + D₂ + D₆)T₄**, **INR(DR) = D₆T₅**, CLR(DR) = 0 (never cleared).
IR: R′T₁: IR ← M[AR] → **LD(IR) = R′T₁**.
TR: RT₀: TR ← PC → **LD(TR) = RT₀**.
**End**

---

# D1-T9 Single-bus CPU control sequences

## Definitions
- **Single-bus organization** — the processor registers (PC, MAR, MDR, IR, Y, Z, TEMP, R0 … Rn−1) and the ALU are connected to one internal processor bus; only one register can put data on the bus per step. [src: chat-pack §0, §1 B2 notation; Hamacher not available]
- **MAR / MDR** — memory address register (drives the memory address lines) / memory data register (connects to both the internal bus and the memory data lines). [src: chat-pack §1 B2]
- **Y, Z** — Y holds one ALU operand; Z holds the ALU result. **Select4 / SelectY** — the MUX at the ALU's A input passes the constant 4 or the content of Y. [src: chat-pack §7 make-up B2]
- **Riin / Riout** — control signals that load register Ri from the bus / put Ri on the bus. [src: chat-pack §1 B2, §7 make-up B2]
- **Read / Write** — start a memory read / write at the address in MAR. **MDRinE / MDRoutE** — MDR loads from / drives the external memory data lines. [src: chat-pack §1 B2]
- **MFC / WMFC** — memory function completed (signal from memory) / wait for MFC: the step is extended until memory answers. [src: chat-pack §1 B2]
- **End** — last step of an instruction; control starts a new fetch. [src: chat-pack §7 make-up B2]

## Method
1. Each step = signals active in one clock cycle; at most one "out" signal per step (one bus).
2. **Fetch (every instruction):** 1: PCout, MARin, Read, Select4, Add, Zin; 2: Zout, PCin, Yin, WMFC; 3: MDRout, IRin. [src: chat-pack §7 make-up B2]
3. **Memory read** of word at [Ri]: Riout, MARin, Read → MDRinE, WMFC → MDRout, Rjin. [src: chat-pack §1 B2]
4. **ALU op**: first operand → Y (Rout, Yin); second operand on the bus with SelectY, Add (or Sub …), Zin; then Zout, Rdestin. [src: chat-pack §7 make-up B2 step 4–5 pattern]
5. **Branch**: Y already holds the updated PC (fetch step 2); Offset-field-of-IRout, Add, Zin; Zout, PCin, End. Conditional: add "If condition false then End" to the add step. [src: chat-pack §7 make-up B2]
6. Present as a table Step | Signals, then one line per step saying what happens; draw the datapath (and a timing diagram if asked).

## DE bridge
The internal bus is the DE tri-state/MUX bus (one source enabled, any destination loaded); the Select4/SelectY MUX is a DE 2×1 multiplexer; Y and Z are DE registers with load (Yin, Zin) and tri-state output (Zout).

## Figures needed
- single-bus-datapath: DRAW a vertical "Internal processor bus" line. Left of the bus, top to bottom: box "PC" (two-way arrow to bus, labels PCin, PCout); box "MAR" (arrow from bus only, label MARin; its output arrow goes left to "Address lines" of a box "Memory bus"); box "MDR" (two-way arrow to bus labelled MDRin/MDRout, and two-way arrow left to "Data lines" labelled MDRinE/MDRoutE); box "IR" (arrow from bus labelled IRin; output arrow to a box "Instruction decoder and control logic" which emits "Control signals"; a separate arrow from IR to bus labelled "Offset-field-of-IRout"). Right of the bus, top to bottom: boxes "R0", "R1", "⋮", "Rn−1" (two-way arrows, Riin/Riout); box "TEMP"; box "Y" (arrow from bus, label Yin; output to MUX input 1); constant "4" to MUX input 0; "MUX" with control "Select (Select4 / SelectY)", output to ALU input A; ALU input B straight from the bus; "ALU" with control lines "Add, Sub, XOR …" and "Carry-in"; ALU output to box "Z" (label Zin); Z output back to bus (label Zout). Memory bus control lines "Read, Write, MFC" between control logic and memory.
- mem-read-timing: DRAW a timing diagram over 3 steps (step 2 stretched to several clock cycles): rows Clock; MARin high in step 1; Address valid from step 1 onward; Read high in step 1; MR (memory read) from end of step 1; MDRinE high through step 2; Data valid near the end of step 2; MFC pulse at the end of step 2; MDRout and R2in high in step 3. Label steps 1, 2 (waits for MFC), 3 above.

## Questions
#### Q D1-T9-01 | marks 8 | origin: ETE-2026-05 B2 | role: teach
With the help of a timing diagram explain the following operation. Move [R1],R2
**Answer**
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
**End**

#### Q D1-T9-02 | marks 8 | origin: MAKEUP-2026-06 B2 | role: test
Write down the control signals with proper steps and illustrations for the execution of Unconditional Jump instruction on a single bus architecture.
**Answer**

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
**End**

#### Q D1-T9-03 | marks 4 | origin: twin of MAKEUP-2026-06 B2 (conditional form) | role: test
Write the control steps for a conditional branch "Branch if negative (N = 1)" on the single-bus processor.
**Answer**

| Step | Signals |
|---|---|
| 1 | PCout, MARin, Read, Select4, Add, Zin |
| 2 | Zout, PCin, Yin, WMFC |
| 3 | MDRout, IRin |
| 4 | Offset-field-of-IRout, Add, Zin, If N = 0 then End |
| 5 | Zout, PCin, End |

If N = 0 the instruction ends at step 4 (PC keeps PC + 4); if N = 1 step 5 loads the target address.
**End**

#### Q D1-T9-04 | marks 4 | origin: twin of ETE-2026-05 B2 (write form) | role: test
Write the control signals for Move R2,[R1] (store R2 into the memory word whose address is in R1) on the single-bus processor.
**Answer**

| Step | Signals |
|---|---|
| 1 | R1out, MARin |
| 2 | R2out, MDRin, Write |
| 3 | MDRoutE, WMFC |

- Step 1: address from R1 → MAR.
- Step 2: data from R2 → MDR; Write starts the memory write.
- Step 3: MDR drives the memory data lines; wait until memory signals MFC.
**End**

#### Q D1-T9-05 | marks 4 | origin: twin of MAKEUP-2026-06 B2 (ALU form) | role: test
Write the control signals for the register-only operation R3 ← R1 + R2 on the single-bus processor (execution steps only).
**Answer**

| Step | Signals |
|---|---|
| 1 | R1out, Yin |
| 2 | R2out, SelectY, Add, Zin |
| 3 | Zout, R3in, End |

- Step 1: R1 → Y (one ALU operand held in Y).
- Step 2: R2 on the bus = ALU input B; MUX passes Y (SelectY); sum → Z.
- Step 3: Z → R3.
**End**

#### Q D1-T9-06 | marks 4 | origin: twin of MAKEUP-2026-06 B2 steps 1–3 | role: opener
Write the control steps that fetch an instruction on the single-bus processor and explain the role of Select4, Yin and WMFC.
**Answer**

| Step | Signals |
|---|---|
| 1 | PCout, MARin, Read, Select4, Add, Zin |
| 2 | Zout, PCin, Yin, WMFC |
| 3 | MDRout, IRin |

- Select4: MUX feeds constant 4 to the ALU, so Z = PC + 4 (address of next instruction) while the memory read proceeds.
- Yin: the updated PC is also kept in Y, ready for a branch offset to be added.
- WMFC: the processor waits until memory raises MFC, i.e. the instruction word is in MDR, before step 3 moves it to IR.
**End**
