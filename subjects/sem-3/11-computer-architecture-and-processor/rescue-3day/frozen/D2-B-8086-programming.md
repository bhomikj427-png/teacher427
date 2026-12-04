# D2-B 8086 programming (instruction set · assembler directives · writing programs · tracing)

Source keys used in tags:
- `unit7-instr deck` = `S/exam-pack/slides-unit7-8086-architecture-addressing-modes-instructions.pdf` (image-only; page = PDF page, rotated).
- `unit7-dir deck` = `S/exam-pack/slides-unit7-8086-assembler-directives-and-programming.pdf` (p.33–36 are Bhurchandi Examples 3.1–3.3 and Program 3.1).
- `U6p2 deck` = `S/exam-pack/slides-U6-8086-part2-instruction-set-programming.pdf`.
- `U6p1 deck` = `S/exam-pack/slides-U6-8086-part1-intro-architecture-addressing-modes.pdf`.
- `chat-pack` = `S/chat-pack/instructions-chat.md` (verified answers; method checked against the decks).
- `ETE-2026-11 sol` = `tmp/cap-rescue/ete-2026-11-solutions.txt`.
- `emulator` = every program below was assembled and run on an 8086 emulator (keystone + unicorn) by `rescue-3day/work/verify_d2_alps.py`; the values quoted as "verified" are what that run produced.

**Program layout used everywhere (the professor's layout, unit7-dir deck p.36 Program 3.1):**
`ASSUME CS:CODE, DS:DATA` → `DATA SEGMENT … DATA ENDS` → `CODE SEGMENT` → `START: MOV AX, DATA` / `MOV DS, AX` → body → `MOV AH, 4CH` / `INT 21H` → `CODE ENDS` → `END START`. One comment per line. When the question fixes the segment (e.g. "segment 2000H"), DS is loaded with that number instead of `DATA` and the DATA segment is left out. [src: unit7-dir deck p.36; ETE-2026-11 sol QA6]

---

# D2-T5 Instruction set

## Definitions
- **Instruction set** — the list of instructions a microprocessor supports; 8086 has about 117 instructions, classified into six groups: 1 Data transfer, 2 Arithmetic, 3 Bit manipulation, 4 String, 5 Program execution transfer, 6 Processor control. Memory-to-memory operations are not permitted. [src: unit7-instr deck p.27]
- **Operand** — the data (or the address of the data) an instruction works on: register, memory location, immediate data or I/O port. [src: unit7-instr deck p.83]
- **Destination / source** — `MOV destination, source`: (DEST) ← (SRC); the result always goes to the destination (first) operand. [src: unit7-instr deck p.28]
- **Flags affected** — the status flags (CF, PF, AF, ZF, SF, OF) an instruction changes after it executes; control flags (TF, IF, DF) change only by flag-control instructions. [src: U6p1 deck p.56; chat-pack §8.7]
- **String** — a series of bytes or words in consecutive memory locations; the source string is addressed by DS:SI, the destination string by ES:DI; after each element SI/DI change by 1 (byte) or 2 (word): increment if DF = 0, decrement if DF = 1. [src: U6p1 deck p.82; unit7-instr deck p.56]
- **REP prefix** — converts a string primitive instruction into a re-executing loop that runs until a termination condition (CX = 0, or a ZF condition) is met. [src: unit7-instr deck p.55]

## Method
Answering "list and explain the instructions of group X, the allowed operands and the flags affected":
1. One line: what the group does and where it sits in the six-group classification. [src: unit7-instr deck p.27]
2. A table, one row per instruction: **Instruction | Operation (RTL with ←) | Allowed operands | Flags affected**. [src: chat-pack §1 B3, §7 B3]
3. State the operand rules once: reg,reg · reg,mem · mem,reg · reg,imm · mem,imm; 8-bit or 16-bit, both operands the same size; **never mem,mem**, never a segment register as destination of arithmetic, never immediate into a segment register. [src: unit7-instr deck p.27, p.21 (register mode: sizes must match); chat-pack §1 B3]
4. One worked example with the result and every flag value. [src: chat-pack §1 B3]

Group contents (the deck's grouping) [src: unit7-instr deck p.27–63; chat-pack §8.7]:

| Group | Instructions |
|---|---|
| 1 Data transfer | MOV, PUSH, POP, XCHG, XLAT, LEA, LDS, LES, IN, OUT, LAHF, SAHF (PUSHF, POPF) |
| 2 Arithmetic | addition: ADD, ADC, INC, AAA, DAA · subtraction: SUB, SBB, DEC, NEG, CMP, AAS, DAS · multiplication: MUL, IMUL, AAM · division: DIV, IDIV, AAD, CBW, CWD |
| 3 Bit manipulation | logical: AND, OR, XOR, NOT, TEST · shift: SHL, SAL, SHR, SAR · rotate: ROL, ROR, RCL, RCR |
| 4 String | MOVS, CMPS, SCAS, LODS, STOS (B = byte, W = word) + prefixes REP, REPE/REPZ, REPNE/REPNZ |
| 5 Program execution transfer | unconditional: CALL, RET, JMP · conditional: JC, JNC, JZ, JNZ, JS, JNS, JA, JB, JG, JL … · iteration: LOOP, LOOPE/LOOPZ, LOOPNE/LOOPNZ, JCXZ · interrupt: INT, INTO, IRET |
| 6 Processor control | flag operations: CLC, CMC, STC, CLD, STD, CLI, STI · machine control: HLT, WAIT, ESC, LOCK, NOP |

Flag rules to remember [src: chat-pack §1 B3, §7 B3, §8.7]:
- ADD, ADC, SUB, SBB, CMP, NEG → all six status flags (OF SF ZF AF PF CF).
- INC, DEC → OF SF ZF AF PF; **CF unchanged**.
- AND, OR, XOR, TEST → CF = OF = 0; SF ZF PF set by result; AF undefined. NOT → no flags.
- MUL, IMUL → CF = OF = 1 if the upper half (AH, or DX) of the product is significant, else 0; SF ZF AF PF undefined. DIV, IDIV → all flags undefined.
- MOV, XCHG, LEA, PUSH, POP, string moves (MOVS, LODS, STOS), LOOP, JMP, CALL, RET → no flags. CMPS, SCAS → all six (like CMP).

MUL / DIV operand rules [src: unit7-instr deck p.41–44; unit7-dir deck p.29–31; chat-pack §7 B3]:
- One operand only (the source); the accumulator is implied. Source = 8- or 16-bit register or memory, **never immediate** (the deck's examples `MUL 25`, `DIV 321`, `IMUL 250` are not valid 8086 operands — write `MUL BL`, `MUL BYTE PTR [SI]`).
- Byte: AX ← AL × src; AL ← quotient of AX ÷ src, AH ← remainder.
- Word: DX:AX ← AX × src; AX ← quotient of DX:AX ÷ src, DX ← remainder.
- Divisor 0 or quotient too large for AL/AX → type 0 interrupt (divide error).

## DE bridge
The arithmetic group is the ALU you built in DE: a parallel adder (SUB = add the 2's complement, CF = carry/borrow out of the MSB) whose extra outputs are latched into flip-flops — the flag register. Shift/rotate = a shift register with serial input 0 (shift), the bit shifted out (rotate) or CF (rotate through carry).

## Figures needed
- fig-shift-rotate: CROP `S/exam-pack/slides-unit7-8086-architecture-addressing-modes-instructions.pdf` pages 50–54 (rotate page −90°; crop the CF/register arrow diagrams of SHL, SHR, SAR, ROL, ROR, RCL, RCR).
- fig-six-groups: CROP same PDF page 27 (the "INSTRUCTION SET … six groups" slide).

## Questions

#### Q D2-T5-01 | marks 8 | origin: ETE-2026-05 B3 | role: teach
List and explain the different subtraction arithmetic instructions. Also, show the allowed operands for each. Highlight the flags affected by each instruction.
**Answer**
The 8086 instruction set has six groups (data transfer, arithmetic, bit manipulation, string, program execution transfer, processor control). The subtraction instructions belong to the **arithmetic group**.

Allowed operands for SUB, SBB, CMP (8-bit or 16-bit, both the same size):

| Destination, Source | Example |
|---|---|
| register, register | SUB BX, AX |
| register, memory | SUB AL, [SI] |
| memory, register | SUB [BX], CL |
| register, immediate | SUB AX, 6541H |
| memory, immediate | SUB BYTE PTR [SI], 05H |

Not allowed: memory, memory · segment register as operand · immediate as destination.

| Instruction | Operation | Allowed operands | Flags affected |
|---|---|---|---|
| SUB dest, src | (DEST) ← (DEST) − (SRC) | as table above | OF SF ZF AF PF CF |
| SBB dest, src | (DEST) ← (DEST) − (SRC) − CF | as table above | OF SF ZF AF PF CF |
| DEC dest | (DEST) ← (DEST) − 1 | register or memory (8/16-bit) | OF SF ZF AF PF — **CF not affected** |
| NEG dest | (DEST) ← 0 − (DEST) (2's complement) | register or memory | OF SF ZF AF PF CF (CF = 1 unless dest = 0) |
| CMP dest, src | (DEST) − (SRC); result not stored, only flags | as SUB | OF SF ZF AF PF CF |
| DAS | decimal adjust AL after SUB/SBB of packed BCD | AL implied | SF ZF AF PF CF (OF undefined) |
| AAS | ASCII adjust AL after subtraction: if D₃–D₀ of AL > 9 (or AF = 1): AL ← AL − 6, AH ← AH − 1, AF ← 1, CF ← 1; AL high nibble cleared | AL (and AH) implied | AF CF (others undefined) |

Uses: SBB subtracts the borrow of a lower word (multi-word subtraction); CMP sets flags for a following conditional jump (JZ, JC …); NEG changes the sign of a number.

Example: AL = 05H, BL = 07H, `SUB AL, BL`
05H − 07H = FEH (−2) ⇒ AL = FEH, CF = 1 (borrow), SF = 1, ZF = 0, AF = 1 (borrow from bit 4), PF = 0 (FEH = 1111 1110 has seven 1s), OF = 0. (verified)
`CMP AL, BL` with the same values gives the same flags but AL stays 05H. (verified)
**End**

#### Q D2-T5-02 | marks 8 | origin: MAKEUP-2026-06 B3 | role: test
List and explain the different multiplication and division instructions relevant to 8086 microprocessor. Also, show the allowed operands for each. Highlight the flags affected by each instruction.
**Answer**
Multiplication and division are in the arithmetic group. Each has **one operand, the source**; the accumulator (AL/AX, with AH/DX) is implied. Allowed source: 8-bit or 16-bit **register or memory** (e.g. `MUL BL`, `MUL CX`, `DIV BYTE PTR [SI]`); **an immediate operand is not allowed**.

| Instruction | 8-bit source | 16-bit source | Flags affected |
|---|---|---|---|
| MUL src (unsigned) | AX ← AL × src | DX:AX ← AX × src | CF = OF = 1 if upper half (AH / DX) ≠ 0, else 0; SF ZF AF PF undefined |
| IMUL src (signed) | AX ← AL × src | DX:AX ← AX × src | CF = OF = 1 if upper half is not just the sign extension; others undefined |
| DIV src (unsigned) | AL ← quotient of AX ÷ src, AH ← remainder | AX ← quotient of DX:AX ÷ src, DX ← remainder | all undefined |
| IDIV src (signed) | as DIV, signed | as DIV, signed | all undefined |
| AAM | after MUL of two unpacked BCD digits: AH ← AL ÷ 0AH, AL ← remainder | — | SF ZF PF (OF AF CF undefined) |
| AAD | before DIV of unpacked BCD: AL ← AH × 0AH + AL, AH ← 0 | — | SF ZF PF (OF AF CF undefined) |
| CBW | sign of AL copied into all bits of AH (AL bit 7 = 1 → AH = FFH, else 00H) | — | none |
| CWD | sign of AX copied into all bits of DX (AX bit 15 = 1 → DX = FFFFH, else 0000H) | — | none |

DIV/IDIV: divisor 0 or quotient too big for AL/AX → type 0 interrupt (divide error). CBW/CWD prepare a signed dividend for IDIV.

Examples (verified):
- AL = 05H, BL = 04H, `MUL BL` ⇒ AX = 0014H, CF = OF = 0.
- AL = 0C8H (200), BL = 05H, `MUL BL` ⇒ AX = 03E8H (1000), CF = OF = 1 (AH ≠ 0).
- AL = 0FEH (−2), BL = 03H, `IMUL BL` ⇒ AX = 0FFFAH (−6), CF = OF = 0.
- AX = 001EH (30), BL = 07H, `DIV BL` ⇒ AL = 04H (quotient), AH = 02H (remainder).
- AL = 9BH, `CBW` ⇒ AX = 0FF9BH.
**End**

#### Q D2-T5-03 | marks 2 | origin: ETE-2026-11 A1 | role: test
Which instruction reads a string of bytes and sends it to another memory location? (a) SCASB (b) MOVSB (c) LODSB (d) LODSB
**Answer**
**(b) MOVSB.** MOVSB: ES:[DI] ← DS:[SI], then SI and DI change by 1 (+1 if DF = 0, −1 if DF = 1). With `REP` it moves CX bytes. (SCASB compares AL with ES:[DI]; LODSB only loads AL from DS:[SI].)
**End**

#### Q D2-T5-04 | marks 4 | origin: SPL Q9 | role: test
Explain the working of the following instructions with suitable examples. (a) XCHG, (b) CMP, (c) MOVS, (d) CLD
**Answer**
(a) **XCHG dest, src** — exchanges the contents of the two operands: Temp ← DEST, DEST ← SRC, SRC ← Temp. Operands reg–reg or reg–mem (not mem–mem, not segment registers). No flags. Example: AX = 1111H, BX = 2222H, `XCHG AX, BX` ⇒ AX = 2222H, BX = 1111H. (verified)
(b) **CMP dest, src** — computes DEST − SRC, does not store the result, only sets OF SF ZF AF PF CF. Example: AL = 05H, BL = 07H, `CMP AL, BL` ⇒ AL stays 05H, CF = 1, ZF = 0, SF = 1 (05H < 07H). (verified)
(c) **MOVS (MOVSB / MOVSW)** — moves a byte/word from the source string DS:[SI] to the destination string ES:[DI] and updates SI and DI by ±1 (byte) or ±2 (word) according to DF. No flags. Example: SI = 0200H, DI = 0300H, DF = 0, DS:[0200H] = 41H, `MOVSB` ⇒ ES:[0300H] = 41H, SI = 0201H, DI = 0301H. (verified)
(d) **CLD** — clear direction flag: DF ← 0, so string instructions auto-increment SI and DI. Affects only DF. Example: `CLD` then `REP MOVSB` copies a block from low to high addresses.
**End**

#### Q D2-T5-05 | marks 8 | origin: SPL Q16 | role: test
Explain the working of the following instructions. Determine the output & the flags affected by these instructions. (i) AND (ii) SAR (iii) REPE (iv) CMPS (v) NOP
**Answer**
(i) **AND dest, src** — bitwise AND, result in dest. Flags: CF = OF = 0; SF, ZF, PF from the result; AF undefined.
AL = 0F5H, `AND AL, 0FH`: 1111 0101 ∧ 0000 1111 = 0000 0101 ⇒ **AL = 05H**, CF = 0, OF = 0, ZF = 0, SF = 0, PF = 1 (two 1s). (verified)
(ii) **SAR dest, count** — shift arithmetic right by 1 or by CL; the sign bit is copied into the MSB, the LSB goes to CF (divides a signed number by 2).
AL = 94H (−108), `SAR AL, 1`: 1001 0100 → 1100 1010 ⇒ **AL = 0CAH (−54)**, CF = 0, SF = 1, ZF = 0, PF = 1 (four 1s), OF = 0. (verified)
(iii) **REPE / REPZ** — prefix: repeat the following string instruction (CMPS/SCAS) while CX ≠ 0 **and** ZF = 1; CX ← CX − 1 after each repetition. No flags of its own.
(iv) **CMPS (CMPSB/CMPSW)** — compares DS:[SI] with ES:[DI] (computes [SI] − [DI]), sets OF SF ZF AF PF CF, operands unchanged, then SI, DI ± 1 (or 2).
Example (iii)+(iv): string 1 = 'ABCD' at SI, string 2 = 'ABXD' at DI, CX = 4, DF = 0, `REPE CMPSB` ⇒ stops after the 3rd comparison ('C' ≠ 'X'): **ZF = 0, CX = 1, SI and DI advanced by 3**. (verified)
(v) **NOP** — no operation: the CPU does nothing for one instruction time (3 clocks); used for delay or padding. No flags affected.
**End**

#### Q D2-T5-06 | marks 8 | origin: twin of ETE-2026-05 B3 (string group) | role: test
List and explain the string instructions of 8086 with the repeat prefixes. Show the registers used and the flags affected.
**Answer**
String instructions work on a string of bytes/words in memory: source at DS:SI, destination at ES:DI; after each element SI/DI change by 1 (B) or 2 (W): +1/+2 if DF = 0 (CLD), −1/−2 if DF = 1 (STD). CX holds the count when a REP prefix is used.

| Instruction | Operation | Flags |
|---|---|---|
| MOVSB / MOVSW | ES:[DI] ← DS:[SI]; SI, DI ± 1/2 | none |
| CMPSB / CMPSW | DS:[SI] − ES:[DI] (flags only); SI, DI ± 1/2 | OF SF ZF AF PF CF |
| SCASB / SCASW | AL (or AX) − ES:[DI] (flags only); DI ± 1/2 | OF SF ZF AF PF CF |
| LODSB / LODSW | AL (or AX) ← DS:[SI]; SI ± 1/2 | none |
| STOSB / STOSW | ES:[DI] ← AL (or AX); DI ± 1/2 | none |

| Prefix | Repeats while | Used with |
|---|---|---|
| REP | CX ≠ 0 | MOVS, STOS (LODS) |
| REPE / REPZ | CX ≠ 0 and ZF = 1 (equal) | CMPS, SCAS |
| REPNE / REPNZ | CX ≠ 0 and ZF = 0 (not equal) | CMPS, SCAS |

After each repetition CX ← CX − 1.
Example: SI = 0200H, DI = 0300H, CX = 000AH, `CLD`, `REP MOVSB` ⇒ the 10 bytes at DS:0200H–0209H are copied to ES:0300H–0309H; afterwards CX = 0000H, SI = 020AH, DI = 030AH. (verified)
**End**

#### Q D2-T5-07 | marks 4 | origin: twin of ETE-2026-05 B3 (shift/rotate group) | role: test
AL = 94H. Starting each time from AL = 94H, give AL and CF after: (a) SHL AL,1 (b) SHR AL,1 (c) SAR AL,1 (d) ROL AL,1 (e) ROR AL,1 (f) RCL AL,1 with CF = 1 (g) RCR AL,1 with CF = 1.
**Answer**
AL = 94H = 1001 0100.

| Instruction | Rule | AL after (binary) | AL | CF |
|---|---|---|---|---|
| SHL AL,1 | bits left, 0 into LSB, MSB → CF | 0010 1000 | 28H | 1 |
| SHR AL,1 | bits right, 0 into MSB, LSB → CF | 0100 1010 | 4AH | 0 |
| SAR AL,1 | bits right, sign bit kept, LSB → CF | 1100 1010 | 0CAH | 0 |
| ROL AL,1 | MSB → LSB and → CF | 0010 1001 | 29H | 1 |
| ROR AL,1 | LSB → MSB and → CF | 0100 1010 | 4AH | 0 |
| RCL AL,1 (CF = 1) | old CF → LSB, MSB → CF | 0010 1001 | 29H | 1 |
| RCR AL,1 (CF = 1) | old CF → MSB, LSB → CF | 1100 1010 | 0CAH | 0 |

All values verified. Count is 1 or CL (e.g. `MOV CL, 03H` / `SHR AL, CL`). SHL/SAL are the same instruction. SHR by 1 divides an unsigned number by 2 (deck: 32 → 16 → 8 → 4 → 2).
**End**

#### Q D2-T5-08 | marks 8 | origin: twin of ETE-2026-05 B3 (addition group) | role: opener
List and explain the different addition arithmetic instructions of 8086. Show the allowed operands for each and the flags affected.
**Answer**
Arithmetic group; operands for ADD/ADC: reg,reg · reg,mem · mem,reg · reg,imm · mem,imm (8 or 16 bit, same size; never mem,mem).

| Instruction | Operation | Allowed operands | Flags affected |
|---|---|---|---|
| ADD dest, src | (DEST) ← (DEST) + (SRC) | as above | OF SF ZF AF PF CF |
| ADC dest, src | (DEST) ← (DEST) + (SRC) + CF | as above | OF SF ZF AF PF CF |
| INC dest | (DEST) ← (DEST) + 1 | register or memory | OF SF ZF AF PF — **CF not affected** |
| AAA | ASCII adjust AL after addition: if AL low nibble > 9 or AF = 1: AL ← AL + 6, AH ← AH + 1, AF ← CF ← 1; AL high nibble cleared | AL (AH) implied | AF CF (others undefined) |
| DAA | decimal adjust AL after ADD/ADC of packed BCD | AL implied | SF ZF AF PF CF (OF undefined) |

Example: AX = 0FFFFH, BX = 0002H, `ADD AX, BX` ⇒ AX = 0001H, CF = 1; then DX = 0000H, `ADC DX, 0000H` ⇒ DX = 0001H (the carry is saved). (verified)
**End**

---

# D2-T6 Assembler directives

## Definitions
- **Assembler** — a program that translates an assembly language program (mnemonics) into machine language (object code). [src: unit7-instr deck p.64; U6p2 deck p.11]
- **Assembler directive (pseudo-instruction)** — a statement that gives direction to the assembler, not to the 8086: it controls how memory is allocated, how segments are organised and how symbols are handled. **Directives produce no machine code and do not execute at run time.** [src: unit7-dir deck p.2; U6p2 deck p.24]
- An assembly language program consists of two types of statements: **instructions** (translated to machine code) and **directives** (not translated). [src: unit7-instr deck p.64]
- **Macro** — a sequence of instructions to which a name is assigned; the assembler expands it inline wherever the name is used. Macros are for short sequences, subroutines for longer ones; a macro executes faster (no CALL/RET), a subroutine saves memory. [src: unit7-instr deck p.73]
- **Procedure** — a group of instructions that performs one task, stored once and used as often as needed: CALL links to it (return address saved on the stack), RET returns. [src: U6p2 deck p.42]
- **Fields of a line**: Label · Mnemonic (opcode) · Operand(s) · ;Comment. [src: unit7-instr deck p.79; U6p2 deck p.15]

## Method
Answering "explain directive X": name (full form) → what it tells the assembler → **format** → one example with its effect in memory. [src: unit7-instr deck p.66–73 (Format/Example per directive)]

| Directive | Meaning | Format | Example and effect |
|---|---|---|---|
| DB | Define Byte: allocates and initialises 1 byte per value | name DB values | `VAL1 DB 25H` (1 byte = 25H); `MSG DB 'HELLO'` (5 ASCII bytes); `ARR DB 10, 20, 30` |
| DW | Define Word: 2 bytes per value (low byte at lower address) | name DW values | `DATA1 DW 1234H` (34H, 12H); `ITEM DW ?` (2 bytes, uninitialised) |
| DD | Define Double word: 4 bytes | name DD values | `BIGVAL DD 12345678H` |
| DQ | Define Quad word: 8 bytes | name DQ values | `QVAL DQ 1122334455667788H` |
| DT | Define Ten bytes: 10 bytes (packed BCD) | name DT values | `TVAL DT 12345678901234567890H` |
| DUP | duplicate: repeats an initial value n times | n DUP (value) | `NUMS DB 10 DUP(0)` = 10 bytes of 0; `LIST DW 10 DUP(5)` = 10 words of 5; `DUP(?)` = uninitialised |
| ? | reserve without an initial value | name DB ? | `RESULT DB ?` |
| EQU | Equate: gives a name to a constant (or text); the assembler substitutes the value; **no memory**, cannot be redefined | name EQU expression | `TEMP EQU 34`, `PORT_A EQU 300H`, `CR EQU 0DH` |
| ASSUME | tells the assembler which logical segment is held by which segment register | ASSUME segreg:name, … | `ASSUME CS:CODE, DS:DATA` |
| SEGMENT / ENDS | mark the start and end of a logical segment | name SEGMENT … name ENDS | `DATA SEGMENT … DATA ENDS`, `CODE SEGMENT … CODE ENDS` |
| ORG | Origin: sets the location counter to an offset; the next data/code is placed there | ORG offset | `ORG 100H` (start at 0100H, .COM files); `ORG $+10` (skip 10 bytes) |
| PROC / ENDP | mark the start and end of a procedure; NEAR (same segment) or FAR | name PROC NEAR/FAR … name ENDP | `SMALL PROC NEAR … SMALL ENDP` |
| MACRO / ENDM | define a named macro (expanded inline) and its end | name MACRO [args] … ENDM | `CLEAR_REG MACRO REG … ENDM` |
| OFFSET | operator: gives the offset address of a variable within its segment | OFFSET name | `MOV DI, OFFSET RESULT` (DI ← address of RESULT) |
| END | marks the end of the program module; optionally names the entry point | END [label] | `END START` (execution starts at START) |
| EVEN / ALIGN | align the next item on an even / n-byte boundary (faster 16-bit access) | EVEN | `EVEN` before `DATA_ARRAY DW 100 DUP(?)` |
| EXTRN / PUBLIC / INCLUDE | link modules: symbol defined elsewhere / made visible to other modules / insert another source file | EXTRN name:type | `EXTRN SUB1:FAR`, `PUBLIC TOTAL`, `INCLUDE IO.INC` |

[src: unit7-dir deck p.3–14; unit7-instr deck p.66–73; U6p2 deck p.26–27; OFFSET: unit7-dir deck p.36]

Note: CS and SS are initialised by the loader; **DS (and ES) must be initialised by the programmer** — hence `MOV AX, DATA` / `MOV DS, AX` (a segment register cannot take an immediate value). [src: U6p2 deck p.23]

## DE bridge
DB/DW reserve memory words exactly as you sized ROM/RAM in DE: every DB value = one 8-bit location, every DW = two consecutive locations (low byte first). EQU is like a hard-wired constant — no flip-flops are used.

## Figures needed
- fig-program31: CROP `S/exam-pack/slides-unit7-8086-assembler-directives-and-programming.pdf` page 36 (Program 3.1 listing).

## Questions

#### Q D2-T6-01 | marks 8 | origin: deck unit7-dir p.2–11 + unit7-instr p.64–73 (directive explanation form) | role: teach
What are assembler directives? Explain the following with format and example: DB, DW, DD, DQ, DT, DUP, EQU, ASSUME, SEGMENT/ENDS, ORG, PROC/ENDP, MACRO/ENDM, OFFSET, END.
**Answer**
**Assembler directives (pseudo-instructions)** are statements that give directions to the assembler, not to the 8086. They tell the assembler how to allocate memory, organise segments, define procedures and macros, and handle symbols. **They produce no machine code and are not executed.** An ALP contains two types of statements: instructions (converted to machine code) and directives (not converted).

(Then write the Method table above: Directive | Meaning | Format | Example, rows DB … END.)

Complete example showing them together:
```asm
ASSUME CS:CODE, DS:DATA        ; CS holds CODE, DS holds DATA
DATA SEGMENT                   ; start of data segment
OPR1   DW 1234H                ; word 1234H at offset 0000H
OPR2   DW 0002H                ; word 0002H at offset 0002H
RESULT DW 01 DUP(?)            ; one word reserved at offset 0004H
DATA ENDS                      ; end of data segment
CODE SEGMENT                   ; start of code segment
START: MOV AX, DATA            ; data segment address into AX
       MOV DS, AX              ; DS initialised (no immediate to DS)
       MOV AX, OPR1            ; AX ← 1234H
       MOV BX, OPR2            ; BX ← 0002H
       CLC                     ; clear previous carry
       ADD AX, BX              ; AX ← 1234H + 0002H = 1236H
       MOV DI, OFFSET RESULT   ; DI ← offset of RESULT (0004H)
       MOV [DI], AX            ; RESULT ← 1236H
       MOV AH, 4CH             ; DOS function 4CH
       INT 21H                 ; return to DOS
CODE ENDS                      ; end of code segment
END START                      ; end of program; execution starts at START
```
Verified: RESULT (DS:0004H) = 1236H (bytes 36H, 12H).
**End**

#### Q D2-T6-02 | marks 1 | origin: SPL Q8 | role: test
The assembler directive Sum EQU 200 does ________.
**Answer**
It gives the name **Sum the constant value 200 (decimal)**; the assembler replaces Sum by 200 wherever it appears. **No memory is allocated and no machine code is produced.**
**End**

#### Q D2-T6-03 | marks 4 | origin: twin of deck unit7-dir p.3–5 (DB/DW/DD/DUP examples) | role: test
The data segment of a program is:
```text
DATA SEGMENT
VAL1  DB 25H
ARR   DB 10, 20, 30
DATA1 DW 1234H
NUMS  DB 3 DUP(0)
BIG   DD 12345678H
MSG   DB 'HI'
DATA ENDS
```
Give the offset of each variable, the byte stored at every location (hex), and the total size of the segment.
**Answer**
Location counter starts at 0000H; each DB value = 1 byte, DW = 2, DD = 4; words stored low byte first.

| Variable | Offset(s) | Bytes stored |
|---|---|---|
| VAL1 | 0000H | 25H |
| ARR | 0001H–0003H | 0AH, 14H, 1EH (10, 20, 30) |
| DATA1 | 0004H–0005H | 34H, 12H |
| NUMS | 0006H–0008H | 00H, 00H, 00H |
| BIG | 0009H–000CH | 78H, 56H, 34H, 12H |
| MSG | 000DH–000EH | 48H ('H'), 49H ('I') |

Total size = 1 + 3 + 2 + 3 + 4 + 2 = **15 bytes (0FH)**. (verified by the assembler model in verify_d2_alps.py)
**End**

#### Q D2-T6-04 | marks 4 | origin: deck unit7-instr p.64, p.73 + U6p2 p.12, p.42 | role: test
(a) Differentiate between an instruction and an assembler directive. (b) Differentiate between a macro and a procedure.
**Answer**
(a)

| Instruction | Directive |
|---|---|
| command to the 8086 processor | command to the assembler |
| translated into machine code | produces no machine code |
| executed at run time | acts only at assembly time |
| e.g. MOV, ADD, JMP | e.g. DB, EQU, ASSUME, ORG |

(b)

| Macro | Procedure |
|---|---|
| named sequence of instructions, expanded inline by the assembler at every use | group of instructions stored once, called when needed |
| no CALL/RET, no stack use | CALL saves the return address on the stack; RET returns |
| executes faster | small time to link and return |
| uses more memory (code repeated) | saves memory |
| for short sequences | for longer tasks |
| defined with MACRO … ENDM | defined with PROC … ENDP |
**End**

#### Q D2-T6-05 | marks 3 | origin: deck unit7-dir p.3–11 (fill-in form, cf. SPL Q8) | role: opener
Fill in: (a) `NUMS DB 10 DUP(0)` reserves ____ bytes. (b) `LIST DW 10 DUP(5)` reserves ____ bytes. (c) `ORG 100H` makes ____. (d) `END START` means ____. (e) The directive that tells the assembler which segment register holds which segment is ____.
**Answer**
(a) **10 bytes**, all 00H. (b) **20 bytes** (10 words, each 0005H). (c) the next code/data be placed from **offset 0100H**. (d) end of the program; **execution starts at label START**. (e) **ASSUME**.
**End**

---

# D2-T7 Writing programs

## Definitions
- **Algorithm** — a step-by-step set of exact steps that solves the problem; written first. **Flowchart** — pictorial representation of the algorithm; flow types: sequence, selection (if-then-else), repetition (loop). [src: U6p2 deck p.29]
- **REPEAT-UNTIL (do-while)** — loop whose test is at the **bottom**: the body runs at least once. **WHILE-DO** — test at the **top**: the body may run zero times. [src: U6p2 deck p.37–40; chat-pack §1 C1]
- **LOOP label** — CX ← CX − 1; if CX ≠ 0 jump to label, else continue. LOOPE/LOOPZ: loop while CX ≠ 0 and ZF = 1; LOOPNE/LOOPNZ: while CX ≠ 0 and ZF = 0; JCXZ: jump if CX = 0. [src: unit7-instr deck p.61, p.58; chat-pack §7 C1]
- **Signed byte** — MSB = sign: MSB 1 → negative, MSB 0 → positive. [src: U6p2 deck p.38]

## Method
1. Write the algorithm (or flowchart if asked). [src: U6p2 deck p.29]
2. Layout: `ASSUME` → `DATA SEGMENT` (data with DB/DW, results with `?`) → `CODE SEGMENT` → `MOV AX, DATA` / `MOV DS, AX` → body → `MOV AH, 4CH` / `INT 21H` → `CODE ENDS` / `END START`. A comment on every line. [src: unit7-dir deck p.36]
3. Given absolute addresses ("offset 0500H in segment 2000H") → `MOV AX, 2000H` / `MOV DS, AX` and use `[0500H]`. Never `MOV DS, 2000H` (no immediate into a segment register), never memory-to-memory. [src: unit7-dir deck p.33–35; ETE-2026-11 sol QA6]
4. Loops: counter in CX, pointer in SI (and DI), `INC SI`, `LOOP label` (repeat-until) or test-at-top + `JMP` (while). [src: U6p2 deck p.39–40]
5. Give a test case: input data → output value and where it is stored. [src: A3 Q5 wording "one test case with plausible output"]

## DE bridge
CX + LOOP is a down-counter with a zero detector (the NOR of all counter bits) that gates the jump; SI is an address register that increments like a counter driving the memory's address lines; `TEST AL, 80H` just looks at the MSB flip-flop of the byte.

## Figures needed
- fig-repeat-until: CROP `S/exam-pack/slides-U6-8086-part2-instruction-set-programming.pdf` page 38 (REPEAT-UNTIL flowchart region), if a flowchart is present on the page; else DRAW: Start → "CX ← 10, SI ← ARR, counts ← 0" → "AL ← [SI]" → diamond "MSB of AL = 1?" (yes → "negative count + 1", no → "positive count + 1") → "SI ← SI + 1, CX ← CX − 1" → diamond "CX = 0?" (no → back to "AL ← [SI]"; yes →) "store counts" → Stop.
- fig-while-do: DRAW: Start → "SI, DI, CL ← 10" → diamond "CL = 0?" at the top (yes → Stop) → body "exchange [SI] and [DI]; SI+1; DI+1; CL−1" → back to the diamond.
- fig-blockmove-flow: DRAW (for Q D2-T7-08): Start → "DS ← 7000H, ES ← 7000H" → "SI ← 0200H, DI ← 0300H, CX ← 16" → "DF ← 0 (CLD)" → "ES:[DI] ← DS:[SI]; SI+1; DI+1; CX−1" → diamond "CX = 0?" (no → back; yes → Stop).
- fig-ex31-flow: CROP `S/exam-pack/slides-unit7-8086-assembler-directives-and-programming.pdf` page 33, right half (Fig. 3.1 flowchart).

## Questions

#### Q D2-T7-01 | marks 10 | origin: ETE-2026-05 C1 | role: teach
Can you distinguish between the REPEAT-UNTIL and WHILE-DO loop structures? Support your answer with suitable explanation with a use case scenario. Write an optimal assembly language program to find the number of positive and negative numbers in an array of 10 signed bytes stored in memory and store the count of positive and negative numbers in memory.
**Answer**

| | REPEAT-UNTIL (do-while) | WHILE-DO |
|---|---|---|
| Condition tested | at the **bottom**, after the body | at the **top**, before the body |
| Body executes | **at least once** | zero or more times |
| 8086 form | body … `LOOP label` (or `DEC CX` / `JNZ label`) | `CMP CX, 0` / `JZ done` (or `JCXZ done`) … body … `JMP top` |
| Use case | process an array whose length is known to be ≥ 1 (10 signed bytes) | process a block whose length may be 0 (e.g. exchange blocks of variable length) |

[[fig:fig-repeat-until|REPEAT-UNTIL flowchart]] [[fig:fig-while-do|WHILE-DO flowchart]]

Algorithm: CX ← 10, SI → array, both counts ← 0; repeat { AL ← [SI]; if MSB = 1 negative count + 1 else positive count + 1; SI + 1 } until CX = 0; store the counts.

```asm
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
ARR    DB 81H, 9EH, 31H, 0ABH, 83H, 0A4H, 4FH, 68H, 92H, 0A2H  ; 10 signed bytes
PCNT   DB ?                    ; count of positive numbers
NCNT   DB ?                    ; count of negative numbers
DATA ENDS
CODE SEGMENT
START: MOV AX, DATA            ; data segment address
       MOV DS, AX              ; initialise DS
       MOV CX, 000AH           ; CX = 10 elements
       LEA SI, ARR             ; SI → first element
       MOV BL, 00H             ; BL = positive count
       MOV DL, 00H             ; DL = negative count
REPT1: MOV AL, [SI]            ; REPEAT: take one element
       AND AL, 80H             ; keep only the sign bit (MSB), sets SF
       JNS PVE                 ; SF = 0 → MSB = 0 → positive
       INC DL                  ; MSB = 1 → negative count + 1
       JMP UNTIL1
PVE:   INC BL                  ; positive count + 1
UNTIL1: INC SI                 ; next element
       LOOP REPT1              ; UNTIL CX = 0 (CX ← CX − 1, repeat if CX ≠ 0)
       MOV PCNT, BL            ; store positive count
       MOV NCNT, DL            ; store negative count
       MOV AH, 4CH             ; terminate
       INT 21H                 ; return to DOS
CODE ENDS
END START
```
Test case (the deck's array): 81H, 9EH, 0ABH, 83H, 0A4H, 92H, 0A2H have MSB 1 → 7 negative; 31H, 4FH, 68H have MSB 0 → 3 positive.
Output (verified): **PCNT (DS:000AH) = 03H, NCNT (DS:000BH) = 07H**; BL = 03H, DL = 07H, CX = 0000H.
(0 has MSB 0, so it is counted as positive.)
**End**

#### Q D2-T7-02 | marks 4 | origin: ETE-2026-11 A6 | role: test
Write an 8086 ALP to add the data byte at offset 0500H in segment 2000H to the byte at offset 0600H in the same segment and store the result at offset 0700H.
**Answer**
```asm
ASSUME CS:CODE
CODE SEGMENT
START: MOV AX, 2000H           ; segment address
       MOV DS, AX              ; DS = 2000H (segment register cannot take immediate)
       MOV AL, [0500H]         ; AL ← first byte (PA 20500H)
       ADD AL, [0600H]         ; AL ← AL + second byte (PA 20600H)
       MOV [0700H], AL         ; store result at 20700H
       MOV AH, 4CH             ; terminate
       INT 21H                 ; return to DOS
CODE ENDS
END START
```
Test case (verified): [20500H] = 35H, [20600H] = 24H ⇒ **[20700H] = 59H**.
Trap: the data are **bytes**, so use AL (the deck's Example 3.1 uses AX, which adds two words).
**End**

#### Q D2-T7-03 | marks 4 | origin: SPL Q18 (= unit7-dir deck p.34 Example 3.2) | role: test
Write an 8086-assembly language program to move the contents of the memory from the location 0500H to register BX and to CX. Add immediate byte 05H to the data residing in memory location, whose address is computed using DS 2000H and offset = 0600H. Store the result of the addition in 0700H. Assume that the data is located in the segment specified by the data segment register DS which contain 2000H.
**Answer**
```asm
ASSUME CS:CODE
CODE SEGMENT
START: MOV AX, 2000H           ; DS value
       MOV DS, AX              ; initialise data segment register
       MOV BX, [0500H]         ; BX ← word at 20500H
       MOV CX, BX              ; copy the same contents into CX
       MOV AL, [0600H]         ; AL ← byte at 20600H
       ADD AL, 05H             ; add immediate byte 05H
       MOV [0700H], AL         ; store result at 20700H
       MOV AH, 4CH             ; terminate
       INT 21H                 ; return to DOS
CODE ENDS
END START
```
Test case (verified): word at 20500H = 1234H, byte at 20600H = 35H ⇒ **BX = CX = 1234H, [20700H] = 3AH**.
(CX could also be loaded by `MOV CX, [0500H]` — the deck shows both options. The deck's own version adds in memory, `ADD BYTE PTR [0600H], 05H`, then copies 0600H to 0700H.)
**End**

#### Q D2-T7-04 | marks 4 | origin: deck unit7-dir p.35 Example 3.3 | role: test
Add the contents of the memory location 2000H:0500H to contents of 3000H:0600H and store the result in 5000H:0700H.
**Answer**
The operands are in different segments, so DS is re-loaded before each access.
```asm
ASSUME CS:CODE
CODE SEGMENT
START: MOV CX, 2000H           ; first segment
       MOV DS, CX              ; DS = 2000H
       MOV AX, [0500H]         ; AX ← first operand
       MOV CX, 3000H           ; second segment
       MOV DS, CX              ; DS = 3000H
       MOV BX, [0600H]         ; BX ← second operand
       ADD AX, BX              ; AX ← AX + BX
       MOV CX, 5000H           ; result segment
       MOV DS, CX              ; DS = 5000H
       MOV [0700H], AX         ; store result at 50700H
       MOV AH, 4CH             ; terminate
       INT 21H                 ; return to DOS
CODE ENDS
END START
```
Test case (verified): word at 20500H = 1234H, word at 30600H = 0002H ⇒ **word at 50700H = 1236H**.
**End**

#### Q D2-T7-05 | marks 8 | origin: U6p2 deck p.34–35 + unit7-dir deck p.28 | role: test
(a) Write an ALP to find the addition of two 8-bit numbers; keep the carry (16-bit result). (b) Write an ALP to add two 16-bit numbers and save the carry.
**Answer**
(a) Concept: look at the carry flag after ADD; if CF = 1, put 1 in AH.
```asm
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
VEC1   DB 0F6H, 24H            ; two 8-bit numbers
SUM    DW ?                    ; 16-bit result
DATA ENDS
CODE SEGMENT
START: MOV AX, DATA            ; initialise DS
       MOV DS, AX
       LEA SI, VEC1            ; SI → first number
       XOR AX, AX              ; AX = 0 (AH will hold the carry)
       MOV AL, [SI]            ; AL ← first number
       INC SI                  ; SI → second number
       MOV BL, [SI]            ; BL ← second number
       ADD AL, BL              ; AL ← AL + BL, CF = carry
       JNC SAVE                ; no carry → store
       INC AH                  ; carry → AH = 01H
SAVE:  MOV SUM, AX             ; store 16-bit result
       MOV AH, 4CH             ; terminate
       INT 21H
CODE ENDS
END START
```
Test (verified): F6H + 24H = 11AH ⇒ **SUM = 011AH** (bytes 1AH, 01H at DS:0002H).

(b)
```asm
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
OPR1   DW 0FFFFH               ; first 16-bit number
OPR2   DW 0002H                ; second 16-bit number
RES    DW ?                    ; lower 16 bits of sum
CARRY  DW ?                    ; carry word
DATA ENDS
CODE SEGMENT
START: MOV AX, DATA            ; initialise DS
       MOV DS, AX
       MOV AX, OPR1            ; AX ← first number
       MOV BX, OPR2            ; BX ← second number
       ADD AX, BX              ; AX ← AX + BX, sets CF
       MOV DX, 0000H           ; clear DX
       ADC DX, 0000H           ; DX ← 0 + 0 + CF (saves the carry)
       MOV RES, AX             ; store sum
       MOV CARRY, DX           ; store carry
       MOV AH, 4CH             ; terminate
       INT 21H
CODE ENDS
END START
```
Test (verified): FFFFH + 0002H = 1 0001H ⇒ **RES = 0001H, CARRY = 0001H**.
Subtraction is the same program with SUB (and SBB for the borrow): e.g. 5000H − 2000H = 3000H.
**End**

#### Q D2-T7-06 | marks 8 | origin: unit7-dir deck p.29–31 | role: test
(a) Write an ALP to multiply two 8-bit unsigned numbers and store the 16-bit product. (b) Write an ALP to divide a 16-bit number by an 8-bit number and store quotient and remainder.
**Answer**
(a) MUL: AX ← AL × source.
```asm
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
NUM1   DB 0C8H                 ; first number (200)
NUM2   DB 05H                  ; second number (5)
PROD   DW ?                    ; 16-bit product
DATA ENDS
CODE SEGMENT
START: MOV AX, DATA            ; initialise DS
       MOV DS, AX
       MOV AL, NUM1            ; AL ← first number
       MOV BL, NUM2            ; BL ← second number
       MUL BL                  ; AX ← AL × BL
       MOV PROD, AX            ; store 16-bit product
       MOV AH, 4CH             ; terminate
       INT 21H
CODE ENDS
END START
```
Test (verified): C8H × 05H = 200 × 5 = 1000 ⇒ **PROD = 03E8H**, CF = OF = 1 (AH ≠ 0). (Deck: 05H × 04H ⇒ AX = 0014H.)

(b) DIV with an 8-bit divisor: AL ← quotient of AX ÷ source, AH ← remainder.
```asm
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
DVDND  DW 001EH                ; dividend (30)
DVSR   DB 07H                  ; divisor (7)
QUO    DB ?                    ; quotient
REMD   DB ?                    ; remainder
DATA ENDS
CODE SEGMENT
START: MOV AX, DATA            ; initialise DS
       MOV DS, AX
       MOV AX, DVDND           ; AX ← 16-bit dividend
       MOV BL, DVSR            ; BL ← 8-bit divisor
       DIV BL                  ; AL ← quotient, AH ← remainder
       MOV QUO, AL             ; store quotient
       MOV REMD, AH            ; store remainder
       MOV AH, 4CH             ; terminate
       INT 21H
CODE ENDS
END START
```
Test (verified): 30 ÷ 7 ⇒ **QUO = 04H, REMD = 02H**.
**End**

#### Q D2-T7-07 | marks 10 | origin: A3 Q5 | role: test
Create a flow chart for the WALP to move a byte string, 16-bytes long, from the offset 0200H to 0300H in the segment 7000H. Write the code with proper comments & one test case with plausible output.
**Answer**
[[fig:fig-blockmove-flow|Flowchart: block move with REP MOVSB]]
Flowchart steps: Start → DS = ES = 7000H → SI = 0200H, DI = 0300H, CX = 16 → DF = 0 → ES:[DI] ← DS:[SI], SI + 1, DI + 1, CX − 1 → CX = 0? no: repeat; yes: Stop.
```asm
ASSUME CS:CODE
CODE SEGMENT
START: MOV AX, 7000H           ; segment of both strings
       MOV DS, AX              ; source segment (MOVS reads DS:SI)
       MOV ES, AX              ; destination segment (MOVS writes ES:DI)
       MOV SI, 0200H           ; source offset
       MOV DI, 0300H           ; destination offset
       MOV CX, 0010H           ; byte count = 16
       CLD                     ; DF = 0: SI, DI auto-increment
       REP MOVSB               ; ES:[DI] ← DS:[SI], repeat CX times
       MOV AH, 4CH             ; terminate
       INT 21H
CODE ENDS
END START
```
Test case (verified): 70200H–7020FH = 41H, 42H, …, 50H ('A'…'P') ⇒ after the run **70300H–7030FH = 41H…50H**; source unchanged; CX = 0000H, SI = 0210H, DI = 0310H.
**End**

#### Q D2-T7-08 | marks 10 | origin: MAKEUP-2026-06 C1 (also A3 Q4) | role: test
In the context of 8086 microprocessor assembly language programming what do you understand by the term LOOP structure. Compare and contrast its different types. Write an optimal assembly language program to exchange two data blocks of length 10-bytes stored in memory starting from 1200H and 1220H respectively.
**Answer**
A **LOOP structure** repeats a group of instructions (the body) until a condition is met; the condition is tested by a counter (CX) or a flag.

| | REPEAT-UNTIL | WHILE-DO |
|---|---|---|
| Test | bottom (after body) | top (before body) |
| Minimum executions | 1 | 0 |
| 8086 form | `LOOP label` / `DEC` + `JNZ` | `CMP`/`JCXZ` at top … `JMP top` |

8086 loop instructions: **LOOP** (CX ← CX − 1, jump if CX ≠ 0) · **LOOPE/LOOPZ** (jump if CX ≠ 0 and ZF = 1) · **LOOPNE/LOOPNZ** (jump if CX ≠ 0 and ZF = 0) · **JCXZ** (jump if CX = 0 — used for the WHILE test).

Program (WHILE-DO, the deck's method):
```asm
ASSUME CS:CODE
CODE SEGMENT
START: MOV AX, 2000H           ; data segment (assumed 2000H)
       MOV DS, AX              ; initialise DS
       MOV SI, 1200H           ; SI → block 1
       MOV DI, 1220H           ; DI → block 2
       XOR CX, CX              ; CX = 0
       MOV CL, 0AH             ; CL = 10 bytes
       CMP CL, 00H             ; WHILE CL ≠ 0
AGAIN: JZ NEXT                 ; CL = 0 → exit
       MOV AL, [SI]            ; AL ← block-1 byte
       XCHG AL, [DI]           ; block-2 byte ↔ AL
       XCHG AL, [SI]           ; AL (old block-2 byte) → block 1
       INC SI                  ; next byte of block 1
       INC DI                  ; next byte of block 2
       DEC CL                  ; count − 1 (sets ZF for the test)
       JMP AGAIN               ; back to the test at the top
NEXT:  MOV AH, 4CH             ; terminate
       INT 21H
CODE ENDS
END START
```
Test case (verified): block 1 (21200H–21209H) = 10H…19H, block 2 (21220H–21229H) = 20H…29H ⇒ after the run **block 1 = 20H…29H, block 2 = 10H…19H**.
**End**

#### Q D2-T7-09 | marks 8 | origin: U6p2 deck p.45 | role: test
WALP to find smallest number from the ten elements of a given array of 2-digit hex numbers. Using SUBROUTINE.
**Answer**
Algorithm: AL ← first element; for the other 9: if element < AL then AL ← element; store AL. The comparison loop is the procedure SMALL.
```asm
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
VEC1   DB 0ABH, 23H, 0A5H, 0C3H, 22H, 0ACH, 97H, 79H, 20H, 0B1H  ; 10 elements
SMALLEST DB ?                  ; result
DATA ENDS
CODE SEGMENT
START: MOV AX, DATA            ; initialise DS
       MOV DS, AX
       LEA SI, VEC1            ; SI → first element
       MOV CX, 0009H           ; 9 comparisons
       MOV AL, [SI]            ; AL ← first element (current smallest)
       CALL SMALL              ; find the smallest
       MOV SMALLEST, AL        ; store result
       MOV AH, 4CH             ; terminate
       INT 21H
SMALL  PROC NEAR               ; procedure: smallest of the array
RPT2:  INC SI                  ; next element
       CMP AL, [SI]            ; AL − element
       JC  UNT2                ; CF = 1 → AL smaller, keep AL
       MOV AL, [SI]            ; element is smaller (or equal) → new smallest
UNT2:  LOOP RPT2               ; repeat for 9 elements
       RET                     ; return to main program
SMALL  ENDP
CODE ENDS
END START
```
Output (verified): **SMALLEST (DS:000AH) = 20H**.
Trap: the deck loads only `MOV CL, 09H`, but LOOP counts with the whole CX — load CX (or clear CH).
**End**

#### Q D2-T7-10 | marks 8 | origin: twin of U6p2 deck p.45 (largest) | role: opener
WALP to find the largest number in an array of ten 8-bit unsigned numbers using a procedure.
**Answer**
Same as the smallest program with the jump reversed: keep AL when AL ≥ element (`JNC`).
```asm
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
VEC1   DB 0ABH, 23H, 0A5H, 0C3H, 22H, 0ACH, 97H, 79H, 20H, 0B1H  ; 10 elements
LARGEST DB ?                   ; result
DATA ENDS
CODE SEGMENT
START: MOV AX, DATA            ; initialise DS
       MOV DS, AX
       LEA SI, VEC1            ; SI → first element
       MOV CX, 0009H           ; 9 comparisons
       MOV AL, [SI]            ; AL ← first element (current largest)
       CALL BIG                ; find the largest
       MOV LARGEST, AL         ; store result
       MOV AH, 4CH             ; terminate
       INT 21H
BIG    PROC NEAR               ; procedure: largest of the array
RPT3:  INC SI                  ; next element
       CMP AL, [SI]            ; AL − element
       JNC UNT3                ; CF = 0 → AL ≥ element, keep AL
       MOV AL, [SI]            ; element is larger → new largest
UNT3:  LOOP RPT3               ; repeat for 9 elements
       RET                     ; return to main program
BIG    ENDP
CODE ENDS
END START
```
Output (verified): **LARGEST = 0C3H**.
**End**

#### Q D2-T7-11 | marks 10 | origin: A3 Q2 (= U6p2 deck p.31–32) | role: test
Write an assembly language program (ALP) to convert a capital case letter into a small case letter.
**Answer**
Concept (deck): ASCII 'A'–'Z' = 41H–5AH, 'a'–'z' = 61H–7AH; difference = 20H. Compare the letter with 5BH (between 'Z' and 'a'): below 5BH → capital → add 20H; otherwise small → subtract 20H (if-then-else).
```asm
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
CHAR   DB 'A'                  ; input letter (41H)
RES    DB ?                    ; converted letter
DATA ENDS
CODE SEGMENT
START: MOV AX, DATA            ; initialise DS
       MOV DS, AX
       MOV AL, CHAR            ; AL ← letter
       CMP AL, 5BH             ; capital letters are below 5BH
       JNC S2B                 ; CF = 0 → AL ≥ 5BH → small letter
B2S:   ADD AL, 20H             ; capital → small ('A' 41H → 'a' 61H)
       JMP E1
S2B:   SUB AL, 20H             ; small → capital
E1:    MOV RES, AL             ; store result
       MOV AH, 4CH             ; terminate
       INT 21H
CODE ENDS
END START
```
Test (verified): CHAR = 'A' (41H) ⇒ **RES = 'a' (61H)**; CHAR = 'Z' (5AH) ⇒ 'z' (7AH); CHAR = 'a' (61H) ⇒ 'A' (41H). (Input assumed to be a letter, as in the deck.)
**End**

#### Q D2-T7-12 | marks 10 | origin: A3 Q6 | role: test
WALP to convert an 8 bit binary number into equivalent gray code.
**Answer**
Gray code: G = B ⊕ (B shifted right by 1) (G₇ = B₇, Gᵢ = Bᵢ₊₁ ⊕ Bᵢ).
```asm
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
BIN    DB 0B6H                 ; binary number 1011 0110
GRAY   DB ?                    ; gray code
DATA ENDS
CODE SEGMENT
START: MOV AX, DATA            ; initialise DS
       MOV DS, AX
       MOV AL, BIN             ; AL ← B
       MOV BL, AL              ; BL ← B
       SHR BL, 1               ; BL ← B >> 1 = 0101 1011
       XOR AL, BL              ; AL ← B ⊕ (B >> 1)
       MOV GRAY, AL            ; store gray code
       MOV AH, 4CH             ; terminate
       INT 21H
CODE ENDS
END START
```
Test (verified): 1011 0110 ⊕ 0101 1011 = 1110 1101 ⇒ **GRAY = 0EDH**.
**End**

#### Q D2-T7-13 | marks 10 | origin: A3 Q7 | role: test
WALP to find square root of a two digit number. Assume that the number is a perfect square.
**Answer**
Method: sum of the first n odd numbers = n² (1 + 3 + 5 + … + (2n − 1) = n²). Subtract 1, 3, 5, … from the number; the number of subtractions needed to reach 0 is the square root.
```asm
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
NUM    DB 49                   ; perfect square (31H)
ROOT   DB ?                    ; square root
DATA ENDS
CODE SEGMENT
START: MOV AX, DATA            ; initialise DS
       MOV DS, AX
       MOV AL, NUM             ; AL ← number
       MOV BL, 01H             ; BL = first odd number
       MOV CL, 00H             ; CL = root counter
NEXT1: INC CL                  ; count one subtraction
       SUB AL, BL              ; subtract current odd number
       JZ  DONE                ; reached 0 → CL is the root
       ADD BL, 02H             ; next odd number
       JMP NEXT1
DONE:  MOV ROOT, CL            ; store root
       MOV AH, 4CH             ; terminate
       INT 21H
CODE ENDS
END START
```
Test (verified): 49 − 1 − 3 − 5 − 7 − 9 − 11 − 13 = 0 after 7 subtractions ⇒ **ROOT = 07H**. (Also verified: 16 → 4, 25 → 5, 64 → 8, 81 → 9.)
**End**

#### Q D2-T7-14 | marks 5 | origin: SPL Q19 | role: test
WALP to find number of times letter 'e' appears in the given string, 'exercise'. Store the count in memory.
**Answer**
```asm
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
STR1   DB 'exercise'           ; 8-character string
COUNT  DB ?                    ; number of 'e'
DATA ENDS
CODE SEGMENT
START: MOV AX, DATA            ; initialise DS
       MOV DS, AX
       LEA SI, STR1            ; SI → first character
       MOV CX, 0008H           ; 8 characters
       MOV BL, 00H             ; BL = count
NEXT2: MOV AL, [SI]            ; AL ← character
       CMP AL, 'e'             ; is it 'e' (65H)?
       JNE SKIP                ; no → skip
       INC BL                  ; yes → count + 1
SKIP:  INC SI                  ; next character
       LOOP NEXT2              ; repeat 8 times
       MOV COUNT, BL           ; store count
       MOV AH, 4CH             ; terminate
       INT 21H
CODE ENDS
END START
```
Output (verified): e-x-e-r-c-i-s-e has 'e' at positions 1, 3, 8 ⇒ **COUNT = 03H**.
**End**

#### Q D2-T7-15 | marks 5 | origin: SPL Q20 | role: test
Write a program to convert a 16 bit binary number into equivalent BCD number.
**Answer**
Method: divide repeatedly by 10; each remainder is one decimal digit (least significant first); push them, then pop to store the most significant digit first (unpacked BCD, one digit per byte).
```asm
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
BIN    DW 0FFFFH               ; 16-bit binary (65535)
BCD    DB 5 DUP(?)             ; up to 5 decimal digits
DATA ENDS
CODE SEGMENT
START: MOV AX, DATA            ; initialise DS
       MOV DS, AX
       MOV AX, BIN             ; AX ← binary number
       MOV BX, 000AH           ; divisor 10
       MOV CX, 0000H           ; digit count
NEXT3: MOV DX, 0000H           ; DX:AX is the dividend
       DIV BX                  ; AX ← quotient, DX ← remainder (one digit)
       PUSH DX                 ; save digit
       INC CX                  ; count digits
       CMP AX, 0000H           ; quotient 0?
       JNZ NEXT3               ; no → divide again
       LEA DI, BCD             ; DI → result area
POPD:  POP DX                  ; most significant digit first
       MOV [DI], DL            ; store digit
       INC DI
       LOOP POPD               ; CX digits
       MOV AH, 4CH             ; terminate
       INT 21H
CODE ENDS
END START
```
Output (verified): FFFFH = 65535 ⇒ **BCD = 06H, 05H, 05H, 03H, 05H**. (Also verified: 04D2H = 1234 ⇒ 01, 02, 03, 04.)
**End**

---

# D2-T8 Tracing a given program

## Definitions
- **Trace** — executing a program by hand, one instruction at a time, writing the registers/memory/flags that change after each instruction (or each loop pass). [src: ETE-2026-11 sol QC2 (trace table)]
- **"Explain each statement"** — a two-column table Statement | Role, directives included. [src: ETE-2026-11 sol QC2]

## Method
1. Read the directives: EQU values (decimal unless suffix H), DB/DW variables and their offsets. [src: ETE-2026-11 sol QC2]
2. Table "Statement | Role" for every line. [src: ETE-2026-11 sol QC2]
3. Trace table: one row per loop pass, columns = registers that change; stop when the exit condition is true. [src: ETE-2026-11 sol QC2]
4. State the output (memory + register values) and what the program computes (the idea). [src: ETE-2026-11 sol QC2]

## DE bridge
A trace table is the state table of a sequential circuit: present state (registers) → next state after each clock (instruction or loop pass).

## Figures needed
- none

## Questions

#### Q D2-T8-01 | marks 8 | origin: ETE-2026-11 C2 | role: teach
Analyze the 8086 program; explain each statement; determine output:
```text
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
NUM EQU 36
RESULT DB (?)
DATA ENDS
CODE SEGEMENT
START: MOV AX, DATA
       MOV DS, AX
       MOV CL, NUM
       MOV BL, 1
       MOV AL, 0
UP:    CMP CL, 0
       JZ ZRESULT
       SUB CL, BL
       INC AL
       ADD BL, 02
       JMP UP
ZRESULT: MOV RESULT, AL
       MOV AH, 4CH
       INT 21H
CODE ENDS
END START
```
**Answer**
Idea: sum of the first n odd numbers = n² (1 + 3 + 5 + … + (2n − 1) = n²). The program subtracts 1, 3, 5, … from 36 and counts the subtractions until CL = 0 ⇒ count = √36. ("SEGEMENT" in the paper is a typo for SEGMENT.)

| Statement | Role |
|---|---|
| ASSUME CS:CODE, DS:DATA | tells the assembler that CS holds CODE and DS holds DATA |
| DATA SEGMENT … DATA ENDS | defines the data segment |
| NUM EQU 36 | constant NUM = 36 (decimal = 24H); no memory used |
| RESULT DB (?) | reserves 1 uninitialised byte for the answer |
| CODE SEGMENT, START: | code segment begins; START = entry label |
| MOV AX, DATA / MOV DS, AX | loads the data segment address into DS (through AX) |
| MOV CL, NUM | CL = 36, the number being reduced |
| MOV BL, 1 | BL = 1, first odd number |
| MOV AL, 0 | AL = 0, counter (the answer) |
| UP: CMP CL, 0 | checks whether CL = 0 (sets ZF) |
| JZ ZRESULT | if CL = 0, leave the loop |
| SUB CL, BL | subtract the current odd number |
| INC AL | count one subtraction |
| ADD BL, 02 | next odd number |
| JMP UP | repeat the test |
| ZRESULT: MOV RESULT, AL | store the count in memory |
| MOV AH, 4CH / INT 21H | DOS function 4CH: terminate, return to DOS |
| CODE ENDS / END START | end of code segment / end of program, execution starts at START |

Trace:

| Pass | BL subtracted | CL after | AL |
|---|---|---|---|
| 1 | 1 | 35 | 1 |
| 2 | 3 | 32 | 2 |
| 3 | 5 | 27 | 3 |
| 4 | 7 | 20 | 4 |
| 5 | 9 | 11 | 5 |
| 6 | 11 | 0 | 6 |

Next `CMP CL, 0` gives ZF = 1 ⇒ jump to ZRESULT.
**Output: RESULT = 06H = √36.** Final registers (verified): AL = 06H, BL = 0DH (13, next odd number), CL = 00H.
Note: works only for a perfect square; otherwise CL passes 0 without equalling it and wraps around.
**End**

#### Q D2-T8-02 | marks 8 | origin: U6p2 deck p.45 (trace form, twin of ETE-2026-11 C2) | role: test
Explain each statement of the following program and determine the output.
```text
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
VEC1 DB 0ABH, 23H, 0A5H, 0C3H, 22H, 0ACH, 97H, 79H, 20H, 0B1H, ?
DATA ENDS
CODE SEGMENT
START: MOV AX, DATA
       MOV DS, AX
       LEA SI, VEC1
       MOV CX, 0009H
       MOV AL, [SI]
       CALL SMALL
       INC SI
       MOV [SI], AL
       MOV AH, 4CH
       INT 21H
SMALL  PROC NEAR
RPT:   CLD
       INC SI
       CMP AL, [SI]
       JC  UNT
       MOV AL, [SI]
UNT:   LOOP RPT
       RET
SMALL  ENDP
CODE ENDS
END START
```
**Answer**

| Statement | Role |
|---|---|
| ASSUME, DATA SEGMENT/ENDS | segment registers ↔ segments; data segment |
| VEC1 DB … , ? | 10 bytes at offsets 0000H–0009H, one empty byte at 000AH |
| MOV AX, DATA / MOV DS, AX | initialise DS |
| LEA SI, VEC1 | SI = 0000H, points to the first element |
| MOV CX, 0009H | 9 comparisons |
| MOV AL, [SI] | AL = ABH, first element = current smallest |
| CALL SMALL | push return address, go to procedure SMALL |
| RPT: CLD | DF = 0 (not needed here; no string instruction) |
| INC SI | next element |
| CMP AL, [SI] | AL − element; CF = 1 if AL < element (unsigned) |
| JC UNT | AL already smaller → keep it |
| MOV AL, [SI] | element smaller (or equal) → becomes the smallest |
| UNT: LOOP RPT | CX − 1; repeat while CX ≠ 0 |
| RET | pop return address, back to main program |
| INC SI / MOV [SI], AL | SI = 000AH; store the result after the array |
| MOV AH, 4CH / INT 21H | terminate |
| SMALL PROC NEAR … ENDP | procedure boundaries |

Trace of AL: AB → 23 (23 < AB) → 23 (A5) → 23 (C3) → 22 → 22 (AC) → 22 (97) → 22 (79) → 20 → 20 (B1).
**Output (verified): the smallest element 20H is stored at DS:000AH (the `?` byte after the array); AL = 20H, CX = 0000H, SI = 000AH.**
**End**

#### Q D2-T8-03 | marks 4 | origin: twin of unit7-dir deck p.19, p.28–31 (instruction examples, trace form) | role: test
Give AX, BX, CL, DX and CF after the following sequence (assume CF = 0 at start):
```text
MOV AX, 1234H
MOV BX, 5678H
XCHG AX, BX
MOV AL, 0C8H
MOV BL, 05H
MUL BL
MOV CL, 0AH
DIV CL
SHR AL, 1
MOV DX, 0FFFFH
ADD DX, 0002H
ADC AL, 00H
```
**Answer**

| Instruction | Result |
|---|---|
| MOV AX, 1234H | AX = 1234H |
| MOV BX, 5678H | BX = 5678H |
| XCHG AX, BX | AX = 5678H, BX = 1234H |
| MOV AL, 0C8H | AX = 56C8H |
| MOV BL, 05H | BX = 1205H |
| MUL BL | AX = C8H × 05H = 200 × 5 = 1000 = 03E8H; CF = OF = 1 (AH ≠ 0) |
| MOV CL, 0AH | CL = 0AH |
| DIV CL | 03E8H ÷ 0AH = 1000 ÷ 10 = 100 rem 0 ⇒ AL = 64H, AH = 00H ⇒ AX = 0064H |
| SHR AL, 1 | AL = 32H, CF = 0 |
| MOV DX, 0FFFFH | DX = FFFFH |
| ADD DX, 0002H | DX = 0001H, CF = 1 |
| ADC AL, 00H | AL = 32H + 0 + 1 = 33H, CF = 0 |

**Final (verified): AX = 0033H, BX = 1205H, CL = 0AH, DX = 0001H, CF = 0.**
**End**

#### Q D2-T8-04 | marks 4 | origin: twin of ETE-2026-11 C2 | role: opener
In the ETE-2026-11 C2 program (NUM EQU 36 …), the line is changed to `NUM EQU 64`. What is stored in RESULT, and what are CL and BL at the end? Why must NUM be a perfect square?
**Answer**
64 − 1 − 3 − 5 − 7 − 9 − 11 − 13 − 15: CL = 63, 60, 55, 48, 39, 28, 15, 0 after 8 subtractions ⇒ **RESULT = 08H (√64)**; CL = 00H, BL = 17 = 11H (next odd number). (verified)
The loop exits only when CL becomes exactly 0, which happens only if NUM is a sum 1 + 3 + … + (2n − 1) = n², i.e. a perfect square; otherwise SUB makes CL wrap below 0 and the count is wrong.
**End**
