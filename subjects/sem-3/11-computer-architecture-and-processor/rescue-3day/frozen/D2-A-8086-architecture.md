# D2-A 8086 architecture, flags, addressing modes, pins

Source keys used in tags (all under `subjects/sem-3/11-computer-architecture-and-processor/exam-pack/`):
- **U6-1** = `slides-U6-8086-part1-intro-architecture-addressing-modes.pdf` (page numbers = PDF pages)
- **U6-3** = `slides-U6-8086-part3-pins-min-max-mode-memory-interfacing.pdf`
- **U7** = `slides-unit7-8086-architecture-addressing-modes-instructions.pdf` (scanned slides, stored rotated 90°)
- **SOL-N26** = Nov-2026 ETE solution (`tmp/cap-rescue/ete-2026-11-solutions.txt`)
- **Mano** = Mano, Computer System Architecture 3e (`tmp/cap-rescue/mano3e.txt`)

---

# D2-T1 8086 architecture

## Definitions
- **Microprocessor** — an electronic chip that functions as the central processing unit (CPU) of a computer; it needs external memory and I/O ports. [src: U6-1 p.7, p.18]
- **Microcontroller** — a microprocessor designed for control applications that contains memory units and I/O ports inside the chip in addition to the CPU ("computer on a chip"); also called an embedded controller. [src: U6-1 p.19, p.21]
- **Microcomputer system** — the microprocessor together with memory, input interfacing and output interfacing circuits. [src: U6-1 p.13–14]
- **Bus** — a group of common lines connecting the processor to memory and I/O. A microprocessor system uses three: **address bus, data bus, control bus**. [src: U6-1 p.22]
- **Address bus** — lines on which the processor sends the binary address that identifies one memory location or I/O port; n lines → 2ⁿ locations (16 lines → 2¹⁶, 0000H–FFFFH). [src: U6-1 p.23–24]
- **Control bus** — signals that select memory or I/O, give the direction of data transfer, and synchronise transfer with slow devices. [src: U6-1 p.25]
- **8086 features** — 16-bit processor; 16-bit data bus; 20-bit address bus; direct addressing capability 1 MB (2²⁰); fourteen 16-bit registers; 24 operand addressing modes; 40-pin package. [src: U7 p.5]
- **BIU (Bus Interface Unit)** — fetches instructions, reads data from memory and ports, writes data to memory and I/O ports; does the physical address calculation; holds the 6-byte instruction queue. Contains: segment registers (CS, DS, SS, ES), instruction pointer (IP), address adder, instruction queue, bus control logic. [src: U7 p.7–8, U6-1 p.50, p.55]
- **EU (Execution Unit)** — receives instruction codes and data from the BIU, decodes and executes them, and stores results in the general registers or outputs them through the BIU. **The EU has no connection to the system buses.** Contains: 16-bit ALU, general-purpose registers AX BX CX DX, pointer registers SP BP, index registers SI DI, flag register, decoder, timing & control unit. [src: U7 p.7–8, U6-1 p.51–52]
- **Instruction queue** — a 6-byte first-in-first-out (FIFO) group of registers in the BIU into which instruction bytes are pre-fetched from memory ahead of time, so that instruction fetch overlaps execution. This mechanism is called **pipelining**. [src: U7 p.15, U6-1 p.55]
- **Segment** — a 64 KB block of the 1 MB memory; a segment always begins at an address divisible by 16. [src: U6-1 p.58]
- **Offset (Effective Address, EA)** — the distance of the required location from the start of its segment (0000H–FFFFH). [src: U6-1 p.58, p.61; U7 p.19]
- **Physical address (PA)** — the 20-bit address put on the address bus: segment register shifted left by 4 bits (= × 10H) plus the offset. [src: U6-1 p.61]

## Method
**Physical address by hand (no calculator)** [src: U6-1 p.61–62]
1. Write the 16-bit segment value and append one hex 0 (shifting left 4 bits = × 10H): 2010H → 20100H.
2. Write the 16-bit offset under it, right-aligned: 03535H.
3. Add hex columns right to left; a column sum ≥ 16 → write (sum − 16), carry 1. (Hex digit values A=10 … F=15.)
4. Result is 5 hex digits = 20 bits.

**Default segment–offset pairs** [src: U6-1 p.54, p.69, p.71, p.79–80, p.82; U7 p.10–11, p.23]

| Reference | Segment : offset |
|---|---|
| instruction fetch | CS : IP |
| stack (top of stack) | SS : SP |
| data via direct / BX / SI / DI | DS : EA |
| data via BP | SS : EA |
| string source | DS : SI |
| string destination | ES : DI |

For a data reference the deck states DS is the default but any of the four segment registers can be used (segment override). [src: U6-1 p.69]

**Address lines → memory size**: n address lines → 2ⁿ bytes. 8086: 20 lines → 2²⁰ = 1,048,576 bytes = 1 MB, addresses 00000H–FFFFFH. [src: U6-1 p.24, p.58; U7 p.5]

## DE bridge
Every 8086 register is a 16-bit register with parallel load (flip-flops + load), split into two 8-bit halves for AX–DX. The instruction queue is a 6-word FIFO of 8-bit registers. The physical-address adder is a 20-bit binary adder fed by "segment shifted left 4" — the same shift-left you know from shift registers. 20 address lines into a decoder select 2²⁰ locations, exactly the DE rule n lines → 2ⁿ words.

## Figures needed
- fig-8086-architecture: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part1-intro-architecture-addressing-modes.pdf page 49 (whole slide below the title bar: EU left, BIU right, 6-byte queue)
- fig-biu-eu-queue: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part1-intro-architecture-addressing-modes.pdf page 55 (left diagram: EU and BIU with instruction queue 1–6)
- fig-register-set: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit7-8086-architecture-addressing-modes-instructions.pdf page 14 (rotate 90° clockwise first; register table AH/AL … IP + flag row)
- fig-segmentation: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part1-intro-architecture-addressing-modes.pdf page 57 (whole slide: EU/BIU registers + overlapping/disjoint segments over physical memory 00000H–80000H)
- fig-pa-generation: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part1-intro-architecture-addressing-modes.pdf page 62 (whole slide: 2010H : 3535H worked in binary with the adder sketch)
- fig-mp-vs-mc: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part1-intro-architecture-addressing-modes.pdf page 21 (comparison table)

## Questions
#### Q D2-T1-01 | marks 8 | origin: deck U6-1 p.48–55 (architecture) | role: teach
Draw a neat block diagram of the 8086 microprocessor architecture. Explain the functions of the Bus Interface Unit and the Execution Unit.
**Answer**
[[fig:fig-8086-architecture|8086 architecture: Execution Unit (left), Bus Interface Unit (right)]]

The 8086 is a 16-bit processor with a 16-bit data bus and a 20-bit address bus (1 MB). It is partitioned logically into two units that work at the same time: the **BIU** and the **EU**.

**1. Bus Interface Unit (BIU)**
Contains: segment registers CS, DS, SS, ES; instruction pointer IP; the address adder (Σ); the 6-byte instruction queue; bus control logic.
Functions:
- Fetches instructions from memory; reads data from memory and ports; writes data to memory and I/O ports.
- Calculates the 20-bit physical address: PA = segment × 10H + offset.
- Pre-fetches up to 6 instruction bytes into the FIFO instruction queue while the EU is executing.
- Makes the system bus signals available to external devices.

**2. Execution Unit (EU)**
Contains: 16-bit ALU; general-purpose registers AX, BX, CX, DX (each usable as two 8-bit halves AH/AL, BH/BL, CH/CL, DH/DL); pointer registers SP, BP; index registers SI, DI; 16-bit flag register; instruction decoder; timing and control unit.
Functions:
- Takes instruction bytes from the queue, decodes and executes them.
- ALU performs arithmetic and logic operations; flag register reflects the result.
- Stores results in registers, or passes them to the BIU to be stored in memory.
- The EU has no connection to the system buses; all memory/I/O traffic goes through the BIU.

**3. Pipelining (overlap)**
While the EU executes the current instruction, the BIU fetches the next instruction bytes into the queue. Fetch and execute overlap, so the EU rarely waits for memory. This is the 8086's 2-stage pipeline.

*[src: U7 p.5–8, U6-1 p.48–52, p.55]*
**End**

#### Q D2-T1-02 | marks 4 | origin: SPL Q17 | role: test
Explain the operations of instructions queue of 8086.
**Answer**
[[fig:fig-biu-eu-queue|Instruction queue (bytes 1–6) inside the BIU]]
1. The instruction queue is a 6-byte group of registers in the BIU that works on the first-in-first-out (FIFO) policy.
2. While the EU is executing an instruction, the external bus is free, so the BIU pre-fetches the next instruction bytes from memory (at CS : IP) and places them in the queue ahead of time.
3. The EU takes the next instruction bytes from the front of the queue (first in, first out), decodes and executes them, without waiting for a memory fetch.
4. Fetch and execution therefore overlap; this speeds up execution and is known as **pipelining**.
5. When a branch (jump) is taken, the bytes already fetched after it are not needed: the queue is emptied and refilled from the new address.

*[src: U7 p.15; U6-1 p.50, p.55; point 5: Mano §9-4]*
**End**

#### Q D2-T1-03 | marks 3 | origin: deck U6-1 p.62 example (parts b, c: twin of it) | role: test
Calculate the 20-bit physical address (no calculator):
(a) segment address 2010H, offset address 3535H;
(b) CS = 0100H, IP = 0000H (address of the next instruction);
(c) segment 1A2BH, offset F5C6H.
**Answer**
Rule: PA = segment × 10H + offset (segment shifted left by 4 bits, then offset added).

(a) Segment × 10H = 20100H
```
  2 0 1 0 0
+   3 5 3 5
-----------
  2 3 6 3 5
```
In binary: 0010 0000 0001 0000 0000 + 0011 0101 0011 0101 = 0010 0011 0110 0011 0101. **PA = 23635H**

(b) CS × 10H = 01000H; PA = 01000H + 0000H = **01000H**

(c) Segment × 10H = 1A2B0H
```
  1 A 2 B 0
+   F 5 C 6
-----------
  2 9 8 7 6
```
Columns (right to left): 0 + 6 = 6; B + C = 11 + 12 = 23 = 16 + 7 → 7, carry 1; 2 + 5 + 1 = 8; A + F = 10 + 15 = 25 = 16 + 9 → 9, carry 1; 1 + 0 + 1 = 2. **PA = 29876H**

*[src: U6-1 p.61–62]*
**End**

#### Q D2-T1-04 | marks 6 | origin: deck U6-1 p.58–60 | role: test
What is memory segmentation in 8086? Why is it used? How can the 1 MB memory be divided into segments starting at 0000H to F000H? List the advantages of segmented memory.
**Answer**
[[fig:fig-segmentation|Non-overlapping, overlapping and disjoint segments in the 1 MB physical memory]]

**Segmentation:** the 8086 addresses 1 MB of byte-organised memory. This memory is divided into logical segments of 64 KB each. A segment always begins at an address divisible by 16 (lowest hex digit 0). Four segment registers CS, DS, SS, ES hold the starting (base) addresses of the code, data, stack and extra segments; the offset (0000H–FFFFH) locates a byte inside a segment.

**Why:** a 20-bit physical address is needed for 1 MB, but all 8086 registers are 16-bit. Instead of keeping a 20-bit register, the processor keeps two 16-bit values (segment and offset) and forms PA = segment × 10H + offset.

**0000H to F000H:** 1 MB ÷ 64 KB = 2²⁰ ÷ 2¹⁶ = 16 non-overlapping segments. Segment k starts at physical address k × 10000H, so its segment register value is k000H:
0000H → 00000H, 1000H → 10000H, 2000H → 20000H, … F000H → F0000H (last one ends at FFFFFH).
If a segment starts before the 64 KB end of the previous one, the two are **overlapping** segments.

**Advantages:**
a) Allows a memory capacity of 1 MB although the actual addresses handled are 16-bit.
b) Allows code, data and stack of the same program to be placed in different segments, for data and code protection.
c) Permits a program and/or its data to be put in different areas of memory each time it is executed (relocation).

*[src: U6-1 p.58–60]*
**End**

#### Q D2-T1-05 | marks 6 | origin: deck U6-1 p.53–54 / U7 p.9–14 | role: test
List the registers of 8086 in their groups and state the special function of each.
**Answer**
[[fig:fig-register-set|8086 register set]]
The 8086 has fourteen 16-bit registers.

| Group | Register | Special function |
|---|---|---|
| General purpose | AX (AH, AL) — Accumulator | holds 16-bit (AX) / 8-bit (AL) results of arithmetic and logic operations; used for I/O and string operations |
| | BX (BH, BL) — Base | holds the base value (data pointer) in based, based-indexed and register-indirect addressing |
| | CX (CH, CL) — Count | holds the count in SHIFT, ROTATE, LOOP and string instructions |
| | DX (DH, DL) — Data | holds data in multiplication and division; holds the port number in I/O operations |
| Pointer | SP — Stack Pointer | offset of the top of the stack (in SS) |
| | BP — Base Pointer | base value for accessing data in the stack segment (SS) |
| Index | SI — Source Index | index of the source operand in string instructions; also used in indexed addressing (DS) |
| | DI — Destination Index | index of the destination operand in string instructions (ES); also used in indexed addressing |
| Instruction pointer | IP | offset of the next instruction in the code segment (like a program counter); updated by the BIU |
| Segment | CS, DS, SS, ES | start addresses of the code, data, stack and extra segments |
| Flag | Flag register (PSW) | 9 flags: 6 status + 3 control |

*[src: U6-1 p.53–54; U7 p.9–14]*
**End**

#### Q D2-T1-06 | marks 4 | origin: deck U6-1 p.21 | role: test
Differentiate between a microprocessor and a microcontroller.
**Answer**

| Microprocessor | Microcontroller |
|---|---|
| CPU on a chip | Computer on a chip |
| Does not contain RAM, ROM, I/O ports, timers, serial COM port | RAM, ROM, I/O ports, timers, serial COM port are embedded on the chip itself |
| Bulkier | Compact |
| Costly | Cheaper |
| Complex design | Simple design |
| Flexible: memory and I/O ports can be added externally | No versatility: on-chip memory and I/O ports are fixed |
| Preferred for general-purpose applications (personal computers) | Preferred for dedicated control applications (washing machines, microwave ovens, printers) |

*[src: U6-1 p.19, p.21]*
**End**

#### Q D2-T1-07 | marks 4 | origin: deck U6-1 p.26–32 | role: test
Briefly explain the evolution (generations) of microprocessors with the technology and an example processor of each.
**Answer**

| Generation | Period | Technology | Word size | Examples / features |
|---|---|---|---|---|
| First | 1971–73 | PMOS | 4-bit, 8-bit | Intel 4004 (4-bit, 1971, first microprocessor, with Busicom), 8008, 8080 |
| Second | 1974–78 | NMOS (faster, denser, TTL compatible) | 8-bit | Intel 8085, Zilog Z80, Motorola 6800/6809 |
| Third | 1978–80 | HMOS | 16-bit | Intel 8086, Zilog Z8000; multiply/divide hardware, pipelined instruction processing |
| Fourth | 1981–95 | HCMOS (low-power HMOS) | 32-bit | Intel 80386, Motorola 68020/68030; over a million transistors |
| Fifth | 1995 on | — | 64-bit | Pentium, Celeron, dual/quad core; superscalar, over 10 million transistors |

*[src: U6-1 p.26–32]*
**End**

#### Q D2-T1-08 | marks 4 | origin: SPL Q12 | role: test
What is a bus? What are the different buses and what jobs they do in a microprocessor?
**Answer**
A **bus** is a group of common lines that connects the microprocessor with memory and I/O ports; information moves between them over these lines. A microprocessor system uses three buses:

1. **Address bus** — carries the binary address sent by the processor that identifies one memory location or I/O port. More lines → more locations: n lines address 2ⁿ locations. 8086: 20 lines → 2²⁰ = 1 MB (00000H–FFFFFH).
2. **Data bus** — carries the data being read from or written to memory/I/O, in both directions. 8086: 16 lines (D0–D15).
3. **Control bus** — carries signals that select memory or I/O, give the direction of data transfer, and synchronise transfer with slow devices. 8086 examples: M/IO̅, RD̅, WR̅, ALE, READY.

*[src: U6-1 p.22–25; U7 p.5; U6-3 p.15, p.19, p.22]*
**End**

#### Q D2-T1-09 | marks 3 | origin: twin of deck U6-1 p.48–62 | role: opener
(a) State whether each is in the BIU or the EU: IP, ALU, instruction queue, flag register, DS, SI.
(b) How many bytes can the 8086 address directly, and why?
(c) SS = 2000H, SP = 6000H. Find the physical address of the top of the stack.
**Answer**
(a) BIU: IP, instruction queue, DS. EU: ALU, flag register, SI.
(b) 20 address lines → 2²⁰ = 1,048,576 bytes = 1 MB (00000H–FFFFFH).
(c) Stack top = SS : SP. SS × 10H = 20000H; PA = 20000H + 6000H = **26000H**.

*[src: U7 p.5, p.8; U6-1 p.54, p.61]*
**End**

---

# D2-T2 Flags / PSW

## Definitions
- **Flag register (PSW, Program Status Word)** — a 16-bit register of the 8086 containing nine 1-bit flags: six status (condition) flags OF, SF, ZF, AF, PF, CF and three control flags TF, DF, IF. Bits 1, 3, 5, 12–15 are unused. It is in the EU and reflects the results of the ALU. [src: U7 p.12, p.14; U6-1 p.52, p.56]
- **Status flags** — set/reset by the ALU after an arithmetic or logic operation. **Control flags** — set by the programmer to control the processor. [src: SOL-N26 B4]
- **CF (Carry, bit 0)** — set when there is a carry out of the MSB in addition, or a borrow in subtraction. [src: U6-1 p.56; U7 p.13]
- **PF (Parity, bit 2)** — set to 1 if the lower byte of the result contains an even number of 1s; reset for an odd number. [src: U6-1 p.56]
- **AF (Auxiliary carry, bit 4)** — set if there is a carry from the lowest nibble (bit 3 to bit 4) in addition, or a borrow for the lowest nibble in subtraction; used by BCD instructions (DAA). [src: U6-1 p.56; U7 p.13; SOL-N26 B4]
- **ZF (Zero, bit 6)** — set if the result of a computation or comparison is zero. [src: U6-1 p.56]
- **SF (Sign, bit 7)** — set if the most significant bit of the result is 1 (result negative). [src: U7 p.13; U6-1 p.56]
- **TF (Trap / single-step, bit 8)** — if set, the processor enters single-step mode: an internal interrupt after each instruction (debugging). [src: U6-1 p.56; U7 p.13]
- **IF (Interrupt enable, bit 9)** — if set, the 8086 recognises external maskable interrupts (INTR); clearing IF disables them. [src: U6-1 p.56; U6-3 p.11]
- **DF (Direction, bit 10)** — for string instructions: DF = 0 → index registers SI/DI auto-increment (lowest to highest address); DF = 1 → auto-decrement. [src: U7 p.13; U6-1 p.56]
- **OF (Overflow, bit 11)** — set if a signed result is too large positive or too small negative to fit into the destination operand. [src: U7 p.13]

## Method
**Flags after an 8-bit ADD/SUB (done by hand)** [src: U6-1 p.56; U7 p.13; overflow test by carries: Mano §3-3]
1. Write both operands in binary; add (or subtract) column by column, noting the carry out of bit 3 and the carries into and out of bit 7.
2. CF = carry out of bit 7 (addition) / borrow into bit 7 (subtraction).
3. AF = carry from bit 3 into bit 4 (addition) / borrow from bit 4 (subtraction).
4. ZF = 1 if the 8-bit result is 00H.
5. SF = bit 7 of the result.
6. PF = 1 if the result byte has an even number of 1s (zero 1s counts as even).
7. OF = 1 if the carry into bit 7 ≠ carry out of bit 7, i.e. the signed result does not fit (check with signed values: −128 … +127).

## DE bridge
The flag register is just nine D flip-flops loaded from the adder: CF is the adder's final carry C₈, AF the internal carry C₄, SF the MSB, ZF a NOR of all result bits, PF an XNOR (even-parity) tree of the low byte, and OF = C₈ ⊕ C₇ — the overflow detector you built from a full adder.

## Figures needed
- fig-flag-register: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part1-intro-architecture-addressing-modes.pdf page 56 (whole slide: bits 15–0 with OF DF IF TF SF ZF AF PF CF and the call-out boxes)

## Questions
#### Q D2-T2-01 | marks 8 | origin: ETE-2026-11 B4 (also = SPL Q13 "Describe the status register of 8086") | role: teach
What is the Program Status Word (PSW)? Discuss its significance in 8086 operation, with diagrams.
**Answer**
**PSW (Flag register):** a 16-bit register of the 8086 (in the Execution Unit) holding 9 flags — 6 status flags set by the ALU after each arithmetic/logic operation and 3 control flags set by the programmer. The other 7 bits are unused.

[[fig:fig-flag-register|8086 flag register (PSW)]]

| Bit | 15–12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flag | — | OF | DF | IF | TF | SF | ZF | — | AF | — | PF | — | CF |

| Flag | Type | Set (= 1) when / function |
|---|---|---|
| CF (Carry) | status | carry out of MSB (or borrow) |
| PF (Parity) | status | low byte of result has even number of 1s |
| AF (Aux. carry) | status | carry from bit 3 to bit 4 (used in BCD/DAA) |
| ZF (Zero) | status | result = 0 |
| SF (Sign) | status | MSB of result = 1 (negative) |
| OF (Overflow) | status | signed result out of range |
| TF (Trap) | control | 1 ⇒ single-step mode (debugging) |
| IF (Interrupt) | control | 1 ⇒ INTR (maskable) interrupts enabled (STI/CLI) |
| DF (Direction) | control | 0 ⇒ SI/DI increment, 1 ⇒ decrement in string ops (CLD/STD) |

**Significance:**
1. Decision making: conditional jumps (JZ, JC, JS, JO, JP …) test status flags — loops and if-else depend on it.
2. Multi-byte/BCD arithmetic: CF used by ADC/SBB; AF used by DAA/DAS.
3. Processor control: IF enables/disables interrupts, TF enables single stepping, DF sets string direction.
4. Context saving: PUSHF/POPF and interrupts save/restore PSW so the program resumes correctly.

**Example:** MOV AL, 7FH; ADD AL, 01H

```
  0111 1111   (7FH = +127)
+ 0000 0001   (01H = +1)
-----------
  1000 0000   (80H)
```
AL = 80H: CF = 0 (no carry out of bit 7), ZF = 0, SF = 1 (bit 7 = 1), OF = 1 (+127 + 1 = +128 does not fit in 8 signed bits), AF = 1 (carry from bit 3), PF = 0 (one 1-bit → odd).

*[src: SOL-N26 B4; U6-1 p.56; U7 p.12–14]*
**End**

#### Q D2-T2-02 | marks 2 | origin: MAKEUP-2026-06 A1 | role: test
The 16-bit flag register of 8086 consists of ________.
(a) 16 flags (b) 8 flags (c) 9 flags (d) 7 flags
**Answer**
**(c) 9 flags** — 6 status flags (OF, SF, ZF, AF, PF, CF) + 3 control flags (TF, DF, IF).

*[src: U7 p.12]*
**End**

#### Q D2-T2-03 | marks 4 | origin: twin of ETE-2026-11 B4 example | role: test
Find the result and the status flags CF, PF, AF, ZF, SF, OF after:
(a) MOV AL, 0F8H ; ADD AL, 08H
(b) MOV AL, 05H ; SUB AL, 07H
**Answer**
(a)
```
  1111 1000   (F8H = −8)
+ 0000 1000   (08H = +8)
-----------
1 0000 0000
```
AL = **00H**. CF = 1 (carry out of bit 7); PF = 1 (zero 1s → even); AF = 1 (1000 + 1000 in the low nibble carries from bit 3); ZF = 1 (result 0); SF = 0 (bit 7 = 0); OF = 0 (carry into bit 7 = 1, carry out = 1, equal; −8 + 8 = 0 fits).

(b)
```
  0000 0101   (05H = +5)
− 0000 0111   (07H = +7)
-----------
  1111 1110   (FEH = −2)
```
AL = **FEH**. CF = 1 (borrow, 5 < 7); PF = 0 (seven 1s → odd); AF = 1 (borrow for the low nibble, 5 < 7); ZF = 0; SF = 1 (bit 7 = 1); OF = 0 (+5 − 7 = −2 fits in −128 … +127).

*[src: U6-1 p.56; U7 p.13]*
**End**

#### Q D2-T2-04 | marks 2 | origin: twin of ETE-2026-11 B4 | role: test
Name the flag that: (i) is tested by JZ; (ii) decides whether SI/DI increment or decrement in string instructions; (iii) must be 1 for the INTR pin to interrupt the 8086; (iv) makes the 8086 single-step; (v) is used by DAA for BCD correction.
**Answer**
(i) ZF (ii) DF (iii) IF (iv) TF (v) AF

*[src: SOL-N26 B4; U6-1 p.56; U6-3 p.11]*
**End**

#### Q D2-T2-05 | marks 3 | origin: twin of ETE-2026-11 B4 | role: opener
Draw the 8086 flag register showing the bit position of every flag, and mark which flags are status flags and which are control flags.
**Answer**

| Bit | 15–12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flag | — | OF | DF | IF | TF | SF | ZF | — | AF | — | PF | — | CF |

Status (6): CF (0), PF (2), AF (4), ZF (6), SF (7), OF (11).
Control (3): TF (8), IF (9), DF (10).
Bits 1, 3, 5, 12–15 unused.

*[src: U6-1 p.56; U7 p.12, p.14]*
**End**

---

# D2-T3 Addressing modes

## Definitions
- **Addressing mode** — the way the 8086 identifies (locates) the operand of an instruction: in the instruction itself, in a register, or in memory, and how its address is formed. [src: U7 p.19; SOL-N26 A4]
- **Effective address (EA)** — the offset of the operand within its segment, obtained in a way that depends on the addressing mode. [src: U6-1 p.67; U7 p.19]
- **General memory-operand formula** — PA = {CS / SS / DS / ES} × 10H + {BX / BP} + {SI / DI} + {8-bit / 16-bit displacement}; any part not used by the mode is left out. A signed 8-bit displacement is sign-extended to 16 bits before adding. [src: U6-1 p.67–68]
- **Deck grouping (U6-1 p.64):** Register · Immediate · Memory → Direct, Indirect (Register indirect, Based with displacement, Indexed with displacement, Based Indexed, Based Indexed with displacement) · I/O Port → Fixed port, Variable port. Plus control-transfer modes (p.79–81), string mode (p.82), relative mode (p.85), implied mode (p.86). [src: U6-1 p.64, p.79–86]

| Mode | Example | Operand / EA | Default segment |
|---|---|---|---|
| Register | MOV CX, BX | operand in a register (any except IP) | — |
| Immediate | MOV AL, 50H | operand is part of the instruction (source only) | — |
| Direct | MOV CX, [1234H] | EA = 16-bit displacement in the instruction | DS |
| Register indirect | MOV AX, [BX] | EA = BX / SI / DI | DS |
| Based (register relative) | MOV AX, [BP+200] | EA = BX / BP + disp | DS (BX), SS (BP) |
| Indexed | MOV AX, [SI]; MOV AH, [DI] | EA = SI / DI (+ disp) | DS |
| Based indexed | MOV AX, [BX+SI] | EA = BX / BP + SI / DI | DS (BX), SS (BP) |
| Relative based indexed (based indexed with displacement) | MOV AH, [BX][SI]+1234H | EA = BX / BP + SI / DI + disp | DS (BX), SS (BP) |
| String | MOVSB | source DS : SI, destination ES : DI; SI, DI ±1 (byte) by DF | DS and ES |
| I/O port | IN AL, 09H (fixed/direct); OUT DX, AX (variable/indirect) | 8-bit port address in instruction, or port address in DX | — |
| Relative | JZ 0AH; JNC START | EA = IP + 8-bit signed displacement | CS |
| Implied | CLC, STC, CMC | no operand | — |

[src: U6-1 p.65–86; U7 p.17, p.20–26]

## Method
**"Given register values, find EA and PA for mode X"** [src: U6-1 p.61, p.67–77; SOL-N26 A5]
1. Name the mode from the operand form (table above).
2. Pick the segment: BP in the address → SS; otherwise DS (strings: source DS, destination ES; code: CS; stack: SS).
3. EA = sum of the registers/displacement the mode uses (hex addition by hand, carry when a column ≥ 16).
4. BA = segment × 10H (append a 0).
5. PA = BA + EA (5 hex digits).
6. For a before/after diagram: code PA = CS × 10H + IP; list the instruction bytes; IP(after) = IP + instruction length; a word operand takes the low byte from PA and the high byte from PA + 1 (e.g. CL ← [PA], CH ← [PA+1]); an 8-bit operand takes one byte only. [src: U6-1 p.70, p.73, p.77]

## DE bridge
EA formation is a small adder tree: BX/BP + SI/DI + displacement, then the BIU's 20-bit adder adds segment × 10H. Choosing BX vs BP vs SI vs DI is a 4-to-1 multiplexer selection by the instruction's mode bits; the result drives the address bus into the memory decoder.

## Figures needed
- fig-addr-mode-tree: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part1-intro-architecture-addressing-modes.pdf page 64 (whole slide: mode classification tree)
- fig-direct-before-after: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part1-intro-architecture-addressing-modes.pdf page 70 (whole slide: MOV CX,[1234H] before / program / after)
- fig-indexed-before-after: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part1-intro-architecture-addressing-modes.pdf page 73 (whole slide: MOV AX,[SI] before / program / after)
- fig-rbi-before-after: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part1-intro-architecture-addressing-modes.pdf page 77 (whole slide: MOV AH,[BX][SI]+1234H before / program / after)

## Questions
#### Q D2-T3-01 | marks 4 | origin: ETE-2026-11 A5 | role: teach
[AX]=1000H [BX]=2000H [CS]=0000H [DS]=1000H [ES]=9000H [SS]=2000H [IP]=7000H [SI]=3000H [DI]=4000H [BP]=5000H [SP]=6000H, displacement = 5000H. Form effective addresses: (a) Direct, (b) Relative Based Indexed.
**Answer**
Given DS = 1000H, BX = 2000H, SI = 3000H, disp = 5000H.
Neither mode uses BP, so the segment is DS: BA = DS × 10H = 1000H × 10H = 10000H.

(a) **Direct** (e.g. MOV AX, [5000H]): EA = disp = **5000H** ;
PA = 10000H + 5000H = **15000H**

(b) **Relative based indexed** (e.g. MOV AX, [BX+SI+5000H]; taking BX + SI, segment DS):
EA = BX + SI + disp = 2000 + 3000 + 5000 = **A000H** ;
PA = 10000H + A000H = **1A000H**
(With BP + DI, segment SS: EA = 5000 + 4000 + 5000 = E000H, PA = 20000 + E000 = 2E000H.)

*[src: SOL-N26 A5; U6-1 p.69, p.76]*
**End**

#### Q D2-T3-02 | marks 4 | origin: ETE-2026-11 A4 | role: test
What is meant by addressing mode? Explain Based Indexed addressing mode with example.
**Answer**
1. **Addressing mode:** the way the processor locates the operand of an instruction — in the instruction itself, in a register, or in memory (and how its address is formed).
2. **Based indexed mode:** effective address = base register (BX or BP) + index register (SI or DI).
EA = {BX or BP} + {SI or DI},
PA = Segment × 10H + EA
3. Default segment: DS if BX is base; SS if BP is base.
4. Use: accessing 2-D arrays/tables — base points to start of array, index steps through elements.

Example: MOV AX,[BX+SI] with DS = 1000H, BX = 2000H, SI = 3000H:
EA = 2000H + 3000H = 5000H,
PA = 10000H + 5000H = 15000H ; the word at 15000H is copied into AX (AL ← [15000H], AH ← [15001H]).

*[src: SOL-N26 A4; U6-1 p.75; U7 p.17, p.19]*
**End**

#### Q D2-T3-03 | marks 4 | origin: SPL Q15 | role: test
Determine the addressing modes of the following instructions. Also, determine effective & physical addresses for different addressing modes. Use the contents of different registers given below. Offset (displacement) = 5000H
[AX]-1000H, [BX]-2000H, [SI]-3000H, [DI]-4000H, [BP]-5000H, [SP]-6000H, [CS]-0000H, [DS]-1000H, [SS]-2000H, [IP]-7000H.
(i) MOV AX, [BX]
(ii) MOV AX, 5000[BX] [SI]
**Answer**
Both use BX (not BP) → segment DS: BA = 1000H × 10H = 10000H.

(i) MOV AX, [BX] — **register indirect** addressing.
EA = BX = **2000H**; PA = 10000H + 2000H = **12000H**. AL ← [12000H], AH ← [12001H].

(ii) MOV AX, 5000[BX][SI] — **relative based indexed** (based indexed with displacement).
EA = 5000H + 2000H + 3000H = **A000H**; PA = 10000H + A000H = **1A000H**. AL ← [1A000H], AH ← [1A001H].

*[src: U6-1 p.71, p.76]*
**End**

#### Q D2-T3-04 | marks 4 | origin: SPL Q10 | role: test
Explain the following Addressing mode with suitable examples.
(a) Immediate Addressing mode, (b) Based Indexed with displacement
**Answer**
(a) **Immediate addressing:** the operand (data) is given directly as part of the instruction, in the bytes following the opcode. No memory address is formed for the operand. The immediate operand can only be the source.
Examples: MOV AL, 50H ; AL ← 50H
MOV DX, 0C1A5H ; DX ← C1A5H

(b) **Based indexed with displacement (relative based indexed):** EA = base register (BX or BP) + index register (SI or DI) + 8-bit or 16-bit displacement; PA = segment × 10H + EA. Default segment DS (SS if BP is the base). Used for 2-D arrays: displacement = start of the array, base register = row, index register = element.
Example: MOV AX, [BX+SI+1234H] with DS = 1000H, BX = 2000H, SI = 3000H:
EA = 2000H + 3000H + 1234H = 6234H
PA = 10000H + 6234H = 16234H ; AL ← [16234H], AH ← [16235H].

*[src: U6-1 p.66, p.76; U7 p.21, p.24]*
**End**

#### Q D2-T3-05 | marks 10 | origin: A3 Q1 | role: test
Determine the addressing mode of the following 8086 instruction. Explain the working of the instruction with the help of a before-after diagram.
MOV CX, [1234H]
Assume:
CS = 0100H, DS = 0200H, IP = 0000H, SI = 2000H, AX = 1234H, BX=1000H
**Answer**
**Mode: direct addressing** — the 16-bit offset (EA) 1234H of the source operand is given directly in the instruction; default segment DS.

**Step 1 — instruction fetch.** Code PA = CS × 10H + IP = 01000H + 0000H = **01000H**. The instruction occupies 4 bytes: 8BH, 0EH (opcode), 34H, 12H (displacement, low byte first) at 01000H–01003H. After fetch IP = 0000H + 4 = **0004H**.

**Step 2 — operand address.** EA = 1234H; BA = DS × 10H = 02000H; PA = 02000H + 1234H = **03234H**.

**Step 3 — transfer (word).** CL ← [03234H], CH ← [03235H]. Assume [03234H] = EDH, [03235H] = BEH → **CX = BEEDH**. Memory is unchanged; SI, AX, BX unchanged.

[[fig:fig-direct-before-after|MOV CX,[1234H]: before execution, program in memory, after execution]]

**Before-after diagram**

| Register | Before | After |
|---|---|---|
| IP | 0000H | 0004H |
| CS | 0100H | 0100H |
| DS | 0200H | 0200H |
| CX | XXXXH | BEEDH |
| AX | 1234H | 1234H |
| BX | 1000H | 1000H |
| SI | 2000H | 2000H |

| PA | Memory content | Meaning |
|---|---|---|
| 01000H | 8BH | MOV CX, [1234H] |
| 01001H | 0EH | |
| 01002H | 34H | displacement low |
| 01003H | 12H | displacement high |
| 01004H | XX | next instruction (IP = 0004H) |
| 03234H | EDH | source operand low byte → CL |
| 03235H | BEH | source operand high byte → CH |

*[src: U6-1 p.69–70]*
**End**

#### Q D2-T3-06 | marks 5 | origin: ETE-2025-05 B3 | role: test
Determine the addressing mode of the following 8086 instruction. Explain the working of the instruction with the help of a diagram.
MOV AX, [SI]
Assume: CS = 0100H, DS = 0200H, IP = 0000H, SI = 1234H, AX = 1234H, BX=1000H
**Answer**
**Mode: indexed addressing** (register indirect through the index register SI) — EA is the content of SI; default segment DS.

1. Code PA = CS × 10H + IP = 01000H + 0000H = 01000H. Instruction bytes 8BH, 04H at 01000H–01001H; IP after = **0002H**.
2. EA = SI = 1234H; BA = DS × 10H = 02000H; PA = 02000H + 1234H = **03234H**.
3. Word transfer: AL ← [03234H], AH ← [03235H]. Assume [03234H] = EDH, [03235H] = BEH → AX changes from 1234H to **BEEDH**. SI, BX, memory unchanged.

[[fig:fig-indexed-before-after|MOV AX,[SI]: before execution, program in memory, after execution]]

| Register | Before | After |
|---|---|---|
| IP | 0000H | 0002H |
| CS / DS | 0100H / 0200H | 0100H / 0200H |
| AX | 1234H | BEEDH |
| SI | 1234H | 1234H |
| BX | 1000H | 1000H |

| PA | Content | Meaning |
|---|---|---|
| 01000H | 8BH | MOV AX, [SI] |
| 01001H | 04H | |
| 01002H | XX | next instruction |
| 03234H | EDH | → AL |
| 03235H | BEH | → AH |

*[src: U6-1 p.72–73]*
**End**

#### Q D2-T3-07 | marks 5 | origin: deck U6-1 p.77 example | role: test
Explain the working of MOV AH, [BX][SI] + 1234H with a before-after diagram. Assume CS = 0100H, DS = 0200H, IP = 0000H, BX = 1000H, SI = 2000H.
**Answer**
**Mode: relative based indexed** — EA = BX + SI + 16-bit displacement; segment DS.

1. Code PA = 01000H + 0000H = 01000H. Bytes 8AH, A0H, 34H, 12H at 01000H–01003H; IP after = **0004H**.
2. EA = 1000H + 2000H + 1234H = **4234H**; BA = 02000H; PA = 02000H + 4234H = **06234H**.
3. Byte transfer (AH is 8-bit): AH ← [06234H]. Assume [06234H] = BEH → **AH = BEH**; AL unchanged; BX, SI unchanged.

[[fig:fig-rbi-before-after|MOV AH,[BX][SI]+1234H: before execution, program in memory, after execution]]

| Register | Before | After |
|---|---|---|
| IP | 0000H | 0004H |
| AX | XX XX | BE XX |
| BX | 1000H | 1000H |
| SI | 2000H | 2000H |

| PA | Content | Meaning |
|---|---|---|
| 01000H | 8AH | MOV AH, [BX][SI]+1234H |
| 01001H | A0H | |
| 01002H | 34H | displacement low |
| 01003H | 12H | displacement high |
| 06234H | BEH | source operand → AH |

*[src: U6-1 p.76–77]*
**End**

#### Q D2-T3-08 | marks 6 | origin: twin of ETE-2026-11 A5 | role: test
[AX]=1000H [BX]=2000H [CS]=0000H [DS]=1000H [ES]=9000H [SS]=2000H [IP]=7000H [SI]=3000H [DI]=4000H [BP]=5000H [SP]=6000H, displacement = 5000H. Name the mode and find EA and PA for:
(i) MOV AX, [BP+5000H] (ii) MOV AX, [SI+5000H] (iii) MOV AX, [BX][DI] (iv) MOV AX, [BP][SI]
(v) MOVSB — source and destination addresses
(vi) the next instruction to be fetched (vii) the top of the stack
**Answer**
BA values: DS → 10000H, SS → 20000H, ES → 90000H, CS → 00000H.

| | Mode | Segment | EA | PA |
|---|---|---|---|---|
| (i) | based (BP + disp) | SS | 5000 + 5000 = A000H | 20000 + A000 = **2A000H** |
| (ii) | indexed (SI + disp) | DS | 3000 + 5000 = 8000H | 10000 + 8000 = **18000H** |
| (iii) | based indexed (BX + DI) | DS | 2000 + 4000 = 6000H | 10000 + 6000 = **16000H** |
| (iv) | based indexed (BP + SI) | SS | 5000 + 3000 = 8000H | 20000 + 8000 = **28000H** |
| (v) source | string | DS : SI | 3000H | 10000 + 3000 = **13000H** |
| (v) destination | string | ES : DI | 4000H | 90000 + 4000 = **94000H** |
| (vi) | code fetch | CS : IP | 7000H | 00000 + 7000 = **07000H** |
| (vii) | stack top | SS : SP | 6000H | 20000 + 6000 = **26000H** |

Trap: whenever BP is in the address the segment is SS, not DS.

*[src: U6-1 p.54, p.67, p.74–76, p.79, p.82; U7 p.23]*
**End**

#### Q D2-T3-09 | marks 4 | origin: twin of deck U7 p.20–26 examples | role: test
Classify the addressing modes of 8086. Identify the addressing mode of each instruction:
(1) MOV CX, BX (2) MOV CH, 3AH (3) MOV DL, [3BD2H] (4) MOV DL, [BX] (5) MOV AX, [BP+200] (6) MOV AH, [DI] (7) MOV CX, [BP][SI]+4 (8) MOVSB (9) IN AX, 50H (10) OUT DX, AL (11) JNC START (12) CLC
**Answer**
Classification: Register · Immediate · Memory [Direct; Indirect: register indirect, based with displacement, indexed with displacement, based indexed, based indexed with displacement] · I/O port [fixed (direct), variable (indirect)] · String · Relative (control transfer) · Implied.

| # | Mode |
|---|---|
| 1 | register |
| 2 | immediate |
| 3 | direct |
| 4 | register indirect |
| 5 | based (BP + displacement; segment SS) |
| 6 | indexed |
| 7 | based indexed with displacement (relative based indexed; segment SS) |
| 8 | string |
| 9 | direct (fixed) I/O port |
| 10 | indirect (variable) I/O port — port address in DX |
| 11 | relative |
| 12 | implied |

*[src: U6-1 p.64; U7 p.20–26]*
**End**

#### Q D2-T3-10 | marks 5 | origin: deck U6-1 p.79–81, p.85 (numbers: twin) | role: test
(a) Explain the control-transfer addressing modes of 8086 with examples.
(b) CS = 0000H and IP = 7000H (IP already points to the next instruction). JZ 0AH is executed. Find the physical address of the next instruction executed when ZF = 1 and when ZF = 0.
(c) Find the physical address the processor jumps to for JMP 5000H : 2000H.
**Answer**
(a) The mode depends on whether the destination is in the same code segment and on how the destination address is given. The target is specified relative to CS : IP.
1. **Intra-segment direct:** destination in the same segment; a displacement appears in the instruction and is added to IP. 8-bit displacement = short jump (−128 to +127), 16-bit = near jump. E.g. JMP SHORT LABEL, JZ 0AH.
2. **Intra-segment indirect:** destination in the same segment; the new IP is the content of a register or memory location. E.g. JMP [BX].
3. **Inter-segment direct:** destination in another segment; new CS and IP are given in the instruction. E.g. JMP 5000H : 2000H.
4. **Inter-segment indirect:** destination in another segment; new IP (LSB, MSB) and CS (LSB, MSB) are read from four consecutive memory bytes. E.g. JMP [2000H] (memory at DS : 2000H).

(b) Displacement 0AH sign-extended → 000AH. BA = CS × 10H = 00000H.
ZF = 1: EA = IP + 000AH = 7000H + 000AH = 700AH; PA = 00000H + 700AH = **0700AH**.
ZF = 0: no jump; next sequential instruction at PA = 00000H + 7000H = **07000H**.

(c) CS ← 5000H, IP ← 2000H; PA = 5000H × 10H + 2000H = 50000H + 2000H = **52000H**.

*[src: U6-1 p.79–81, p.85; signed 8-bit range: Mano §3-3]*
**End**

#### Q D2-T3-11 | marks 4 | origin: deck U6-1 p.82–84 (numbers: twin) | role: test
(a) Explain the string addressing mode. With DS = 1000H, ES = 9000H, SI = 3000H, DI = 4000H and DF = 0, find the source and destination physical addresses of MOVSB and the values of SI and DI after it.
(b) Explain the I/O port addressing modes with examples.
**Answer**
(a) **String mode:** used by string instructions. The EA of the source is in SI (segment DS); the EA of the destination is in DI (segment ES). After each byte operation SI and DI are incremented by 1 if DF = 0 or decremented by 1 if DF = 1.
Source: PA = DS × 10H + SI = 10000H + 3000H = **13000H**.
Destination: PA = ES × 10H + DI = 90000H + 4000H = **94000H**.
Operation: [94000H] ← [13000H]. DF = 0 → **SI = 3001H, DI = 4001H**.

(b) **I/O port addressing:** the source or destination of the data is an I/O port.
- **Direct (fixed) port:** an 8-bit port address is given in the instruction. IN AL, 09H ; AL ← content of port 09H.
- **Indirect (variable) port:** the port address is held in DX. OUT DX, AX ; port [DX] ← AX.

*[src: U6-1 p.82, p.84; U7 p.25]*
**End**

#### Q D2-T3-12 | marks 3 | origin: twin of ETE-2026-11 A5 | role: opener
DS = 3000H, SS = 4000H, BX = 0100H, BP = 0200H, SI = 0010H. Name the mode and find EA and PA: (i) MOV AL, [BX+SI+05H] (ii) MOV AL, [BP+SI]
**Answer**
(i) Relative based indexed, segment DS. EA = 0100H + 0010H + 0005H = **0115H**; PA = 30000H + 0115H = **30115H**.
(ii) Based indexed with BP → segment SS. EA = 0200H + 0010H = **0210H**; PA = 40000H + 0210H = **40210H**.

*[src: U6-1 p.75–76; U7 p.23]*
**End**

---

# D2-T4 Pins, minimum and maximum mode

## Definitions
- **AD15–AD0** — multiplexed address/data bus: when ALE = 1 they carry the address, when ALE = 0 they carry data. Two external octal latches (74373 / 8282) strobed by ALE split them into A15–A0 and D15–D0. [src: U6-3 p.9; SOL-N26 D1]
- **A19/S6–A16/S3** — multiplexed address/status: A19–A16 when ALE = 1, status S6–S3 when ALE = 0 (split by one octal latch). S4 S3 = 00 extra (alternate data), 01 stack, 10 code or none, 11 data segment; S5 = IF; S6 = 0 always. [src: U6-3 p.10, p.13]
- **ALE (Address Latch Enable)** — high when AD15–AD0 and A19/S6–A16/S3 carry an address (memory or I/O port); used to latch the address. [src: U6-3 p.22]
- **BHE̅/S7 (Bus High Enable)** — memory is split into an even bank (D0–D7, selected by A0 = 0) and an odd bank (D8–D15, selected by BHE̅ = 0). [src: SOL-N26 D1; U6-3 p.7, p.30]
- **M/IO̅** — 1 = memory read/write, 0 = I/O read/write. [src: U6-3 p.19]
- **RD̅** — 0 → the 8086 reads data from memory or I/O through the data bus. **WR̅** — 0 → the 8086 is writing; the data bus holds valid data for memory or I/O. [src: U6-3 p.19]
- **DT/R̅ (Data Transmit/Receive)** — 1 = 8086 transmitting (writing), 0 = receiving (reading); sets the direction of the external data-bus buffers (transceivers). [src: U6-3 p.21]
- **DEN̅ (Data Enable)** — activates the external data-bus buffers; 0 while data is transferred on the data bus; when 1 no data flows. [src: U6-3 p.22]
- **READY** — input to insert wait states: 1 → no effect; 0 → the 8086 waits idle; used for slow peripherals. [src: U6-3 p.15]
- **INTR** — level-triggered hardware interrupt request; recognised only when IF = 1. **INTA̅** — acknowledge for INTR; the device then places the interrupt type number on the data bus. [src: U6-3 p.11–12]
- **NMI** — non-maskable interrupt: positive-edge triggered, cannot be disabled by software, causes a type-2 interrupt. [src: U6-3 p.11]
- **MN/MX̅** — selects minimum mode (pin tied to +5 V) or maximum mode (tied to ground). [src: U6-3 p.17]
- **RESET** — held at 1 for at least 4 clock periods resets the 8086: CS = FFFFH, IP = 0000H, other registers 0000H, so execution begins at FFFF0H. [src: U6-3 p.16]
- **Others:** Vcc +5 V ± 10 %; two GND pins; CLK 33 % duty cycle, 5/8/10 MHz (8086/8086-2/8086-1); TEST̅ tested by WAIT (connected to 8087 BUSY); HOLD/HLDA for DMA in minimum mode. [src: U6-3 p.8, p.14, p.18]
- **Maximum-mode pins (24–31):** S̄2 S̄1 S̄0 (bus-cycle status, decoded by the 8288 bus controller), LOCK̅ (locks other bus masters out; LOCK prefix), RQ̅/GT̅0 and RQ̅/GT̅1 (bidirectional DMA request/grant), QS1 QS0 (queue status, for the 8087 coprocessor). [src: U6-3 p.23]

## Method
**Which pins memory interfacing (Day 2 block C) uses** [src: U6-3 p.9, p.19–22, p.30; SOL-N26 D1]
1. ALE → strobe of the address latches (AD0–AD15, A16–A19, BHE̅ → A0–A19, BHE̅).
2. DT/R̅ and DEN̅ → direction and enable of the data transceivers (8286).
3. A0 → selects the even bank (D0–D7); BHE̅ → selects the odd bank (D8–D15).
4. M/IO̅ = 1 is part of every memory chip-select; RD̅ → OE̅ of all chips; WR̅ → WE̅ of RAM only.
5. RESET → FFFF0H start address ⇒ the EPROM must cover FFFF0H (top of memory).

## DE bridge
ALE + octal latch = a register of D flip-flops whose load is ALE; the 8286 transceivers are tri-state buffers whose direction is DT/R̅ and enable is DEN̅; BHE̅ and A0 are two chip-enable lines exactly like the enables of a decoder; M/IO̅·RD̅·WR̅ decoding is a small truth-table (SOP) circuit.

## Figures needed
- fig-pin-diagram: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part3-pins-min-max-mode-memory-interfacing.pdf page 7 (whole slide: 40-pin diagram with maximum-mode and (minimum-mode) names for pins 24–31)
- fig-min-mode-control: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part3-pins-min-max-mode-memory-interfacing.pdf page 20 (M/IO̅, RD̅, WR̅ operation table)
- fig-s4s3-table: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part3-pins-min-max-mode-memory-interfacing.pdf page 13 (left region: S4 S3 status table)

## Questions
#### Q D2-T4-01 | marks 8 | origin: deck U6-3 p.7–23 (pin-function form, as SPL Q14) | role: teach
Draw the pin diagram of 8086 and explain the functions of the following pins: AD15–AD0, A19/S6–A16/S3, ALE, BHE̅, M/IO̅, RD̅, WR̅, DT/R̅, DEN̅, READY, INTR, NMI, MN/MX̅, RESET.
**Answer**
[[fig:fig-pin-diagram|8086 pin configuration (minimum-mode names in brackets for pins 24–31)]]

| Pin(s) | No. | Function | Used in memory interfacing |
|---|---|---|---|
| AD15–AD0 | 39, 2–16 | multiplexed address/data: address when ALE = 1, data when ALE = 0; split with latches (74373/8282) | yes |
| A19/S6–A16/S3 | 35–38 | address A19–A16 when ALE = 1, status S6–S3 when ALE = 0 (S4 S3 = segment in use, S5 = IF, S6 = 0) | yes (A16–A19) |
| ALE | 25 | Address Latch Enable: 1 when the bus carries an address; strobes the address latches | yes |
| BHE̅/S7 | 34 | Bus High Enable: 0 selects the odd bank (D8–D15); A0 = 0 selects the even bank (D0–D7) | yes |
| M/IO̅ | 28 | 1 = memory operation, 0 = I/O operation | yes |
| RD̅ | 32 | 0 = 8086 reads from memory/I/O | yes (→ OE̅) |
| WR̅ | 29 | 0 = 8086 writes; data bus holds valid data | yes (→ WE̅ of RAM) |
| DT/R̅ | 27 | 1 = transmit (write), 0 = receive (read); direction of data buffers | yes |
| DEN̅ | 26 | 0 = enables the external data buffers during a transfer | yes |
| READY | 22 | 0 inserts wait states for slow devices; 1 = no effect | — |
| INTR | 18 | level-triggered maskable interrupt request, works only if IF = 1 | — |
| NMI | 17 | non-maskable, positive-edge triggered, type-2 interrupt | — |
| MN/MX̅ | 33 | +5 V → minimum mode, GND → maximum mode | — |
| RESET | 21 | 1 for ≥ 4 clocks: CS = FFFFH, IP = 0000H → execution starts at FFFF0H | yes (EPROM must hold FFFF0H) |

Minimum-mode control decoding:

| M/IO̅ | RD̅ | WR̅ | Operation |
|---|---|---|---|
| 0 | 0 | 1 | I/O read |
| 0 | 1 | 0 | I/O write |
| 1 | 0 | 1 | Memory read |
| 1 | 1 | 0 | Memory write |

BHE̅ and A0 together:

| BHE̅ | A0 | Bank(s) selected |
|---|---|---|
| 0 | 0 | both banks — 16-bit word on D0–D15 |
| 0 | 1 | odd bank only — byte on D8–D15 |
| 1 | 0 | even bank only — byte on D0–D7 |
| 1 | 1 | none |

*[src: U6-3 p.7, p.9–11, p.13, p.15–17, p.19–22; BHE̅/A0: SOL-N26 D1 point 1]*
**End**

#### Q D2-T4-02 | marks 4 | origin: SPL Q14 | role: test
Discuss the two pins (a) DT/R̅ and (b) DEN̅.
**Answer**
(a) **DT/R̅ (Data Transmit/Receive), pin 27, minimum mode:** shows whether the 8086 data bus is transmitting (DT/R̅ = 1, write) or receiving (DT/R̅ = 0, read) data. It controls the direction of data flow in the external data-bus buffers (8286 transceivers).

(b) **DEN̅ (Data Enable), pin 26, minimum mode, active low:** activates the external data-bus buffers. It is 0 while data is being transferred through the data bus; when it is 1 no data flows through the buffers.

Together: DEN̅ switches the transceivers on, DT/R̅ sets which way they pass data.

*[src: U6-3 p.21–22; SOL-N26 D1]*
**End**

#### Q D2-T4-03 | marks 3 | origin: twin of deck U6-3 p.20 | role: test
In minimum mode, state the operation for each combination: (a) M/IO̅ = 1, RD̅ = 0, WR̅ = 1 (b) M/IO̅ = 0, RD̅ = 1, WR̅ = 0 (c) M/IO̅ = 1, RD̅ = 1, WR̅ = 0 (d) M/IO̅ = 0, RD̅ = 0, WR̅ = 1
**Answer**
(a) Memory read (b) I/O write (c) Memory write (d) I/O read

Rule: M/IO̅ picks memory (1) or I/O (0); the active-low strobe (RD̅ or WR̅ = 0) picks read or write.

*[src: U6-3 p.19–20]*
**End**

#### Q D2-T4-04 | marks 4 | origin: deck U6-3 p.17, p.23 | role: test
How is minimum or maximum mode of the 8086 selected? List the signals of pins 24–31 in each mode and explain the maximum-mode signals.
**Answer**
**Selection:** MN/MX̅ (pin 33) tied to +5 V → minimum mode; tied to ground → maximum mode.

| Pin | Minimum mode | Maximum mode |
|---|---|---|
| 24 | INTA̅ | QS1 |
| 25 | ALE | QS0 |
| 26 | DEN̅ | S̄0 |
| 27 | DT/R̅ | S̄1 |
| 28 | M/IO̅ | S̄2 |
| 29 | WR̅ | LOCK̅ |
| 30 | HLDA | RQ̅/GT̅1 |
| 31 | HOLD | RQ̅/GT̅0 |

In minimum mode the 8086 itself produces the bus control signals. In maximum mode:
- **S̄2 S̄1 S̄0:** status of the current bus cycle; decoded by the 8288 bus controller to produce the control signals.
- **LOCK̅:** locks other devices off the system bus; activated by the LOCK prefix on an instruction.
- **RQ̅/GT̅0, RQ̅/GT̅1:** bidirectional request/grant lines for DMA in maximum mode.
- **QS1, QS0:** status of the internal instruction queue, provided for the 8087 numeric coprocessor.

*[src: U6-3 p.7, p.17, p.23]*
**End**

#### Q D2-T4-05 | marks 3 | origin: deck U6-3 p.13, p.16 (+ papers' D1 "ensure FFFF0H lies in EPROM") | role: test
(a) What happens when the RESET pin of 8086 is activated? Why must the address FFFF0H lie in EPROM?
(b) During a bus cycle the status lines show S4 S3 = 01. Which segment is being used?
**Answer**
(a) RESET held at 1 for at least four clock periods resets the 8086: CS = FFFFH, IP = 0000H, all other registers 0000H. The first instruction is fetched from PA = FFFFH × 10H + 0000H = **FFFF0H**. The start-up program must already be there when power is applied, so FFFF0H must lie in non-volatile EPROM (at the top of memory), not in RAM.

(b) S4 S3 = 01 → **stack segment** (00 extra/alternate data, 01 stack, 10 code or none, 11 data).

*[src: U6-3 p.13, p.16, p.28]*
**End**

#### Q D2-T4-06 | marks 3 | origin: twin of deck U6-3 p.9, p.22 + ETE-2026-11 D1 | role: opener
(a) Why does the 8086 need ALE and external latches?
(b) Which two signals select the even and odd memory banks, and what combination is used for a 16-bit word transfer?
**Answer**
(a) AD15–AD0 (and A19/S6–A16/S3) are multiplexed: they carry the address only at the start of the bus cycle (ALE = 1) and then carry data (or status). ALE strobes octal latches (74373/8282) that hold the address for the rest of the cycle, giving a separate address bus A0–A19 and data bus D0–D15.
(b) A0 = 0 selects the even bank (D0–D7); BHE̅ = 0 selects the odd bank (D8–D15). Word transfer: **BHE̅ = 0 and A0 = 0** (both banks).

*[src: U6-3 p.9–10, p.22; SOL-N26 D1]*
**End**
