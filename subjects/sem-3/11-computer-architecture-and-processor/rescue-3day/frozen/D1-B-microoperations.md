# D1-T3 Microoperations
## Definitions
- **Microoperation** — an elementary operation performed with the data (stored in registers), done in one clock pulse. Four categories: register transfer, arithmetic, logic, shift. [src: deck unit1 p.22; Mano §4-1]
- **Arithmetic microoperations** (Mano Table 4-3): R3 ← R1 + R2 (add); R3 ← R1 − R2 (subtract); R2 ← R2′ (1's complement); R2 ← R2′ + 1 (2's complement, negate); R3 ← R1 + R2′ + 1 (R1 plus 2's complement of R2 = subtraction); R1 ← R1 + 1 (increment); R1 ← R1 − 1 (decrement). Multiply and divide are not in the basic set (done by sequences of add/subtract and shift). [src: Mano §4-4, Table 4-3]
- **Binary adder** — n full-adders (FA) in cascade; the output carry of each FA goes to the input carry of the next higher FA; input carry C0, output carry C4 (4-bit). A bits from one register, B bits from another. [src: Mano §4-4 Fig. 4-6; deck unit1 p.24]
- **Binary adder-subtractor** — the 4-bit adder with one XOR gate on each B input; each XOR gets Bᵢ and the mode input M; M also goes to C0. M = 0: B ⊕ 0 = B, C0 = 0 → A + B. M = 1: B ⊕ 1 = B′, C0 = 1 → A + B′ + 1 = A − B. For unsigned numbers this gives A − B if A ≥ B, or the 2's complement of (B − A) if A < B; for signed numbers the result is A − B provided there is no overflow. [src: Mano §4-4 Fig. 4-7; deck unit1 p.24]
- **Binary incrementer** — 4 half-adders (HA) in cascade; the least significant HA has one input at logic-1 and the other at A0; each carry goes to the next HA. C4 = 1 only after incrementing 1111 (outputs then 0000). [src: Mano §4-4 Fig. 4-8; deck unit1 p.24]
- **Arithmetic circuit** — 4 FAs + 4 multiplexers (4×1). A goes straight to the X inputs of the adder; each MUX feeds a Y input and has data inputs B, B′, 0, 1, selected by S1 S0; Cin goes to the carry input of the least significant FA. Output **D = A + Y + Cin** (arithmetic plus). [src: Mano §4-4 Fig. 4-9; deck unit1 p.25]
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
[src: Mano Table 4-4; deck unit1 p.25]
  (Y = 1 means all 1s = 1111 = 2's complement of 1, so A + 1111 = A − 1.) [src: Mano §4-4]
- **Logic microoperations** — bit-wise operations on non-numeric data in registers; each bit treated as a binary variable. Symbols: ∨ = OR microoperation, ∧ = AND microoperation, bar/′ = complement; "+" in a microoperation = arithmetic plus, "+" in a control function = OR. [src: Mano §4-5; deck unit1 p.26]
- **16 logic microoperations** (Mano Table 4-6), x → A, y → B: F0 = 0 (clear) · F1 = A ∧ B (AND) · F2 = A ∧ B′ · F3 = A (transfer A) · F4 = A′ ∧ B · F5 = B (transfer B) · F6 = A ⊕ B (XOR) · F7 = A ∨ B (OR) · F8 = (A ∨ B)′ (NOR) · F9 = (A ⊕ B)′ (XNOR) · F10 = B′ (complement B) · F11 = A ∨ B′ · F12 = A′ (complement A) · F13 = A′ ∨ B · F14 = (A ∧ B)′ (NAND) · F15 = all 1's (set). Most computers use only four — AND, OR, XOR, complement. [src: Mano Tables 4-5, 4-6, §4-5]
- **One stage of logic circuit** — four gates (AND, OR, XOR, NOT on Aᵢ) into a 4×1 MUX, select S1 S0: 00 AND (E = A ∧ B), 01 OR (A ∨ B), 10 XOR (A ⊕ B), 11 complement (A′); repeated n times, select common to all stages. [src: Mano Fig. 4-10]
- **Applications** (A = processor register, B = logic operand) [src: deck unit1 p.27–28 table; Mano §4-5]:

| Operation | RTL | Effect |
|---|---|---|
| Selective-set | A ← A ∨ B | sets A's bits where B has 1s |
| Selective-complement | A ← A ⊕ B | complements A's bits where B has 1s |
| Selective-clear | A ← A ∧ B′ | clears A's bits where B has 1s |
| Mask (delete) | A ← A ∧ B | clears A's bits where B has 0s |
| Clear | A ← A ⊕ B | all 0s if A and B are equal (compare) |
| Insert | A ← (A ∧ B) ∨ C | mask the field (AND), then OR the new value |
  Mano's truth-table example for each: A = 1010, B = 1100 → set 1110, complement 0110, selective-clear 0010, mask 1000. [src: Mano §4-5]
- **Shift microoperations** — used for serial transfer and with arithmetic/logic operations. Shift-left: serial input enters the rightmost position; shift-right: it enters the leftmost position. What enters the serial input decides the type. [src: Mano §4-6; deck unit1 p.29]
  - **Logical shift** — 0 enters: R ← shl R, R ← shr R. [src: Mano §4-6; deck unit1 p.30]
  - **Circular shift (rotate)** — the bit shifted out re-enters at the other end: R ← cil R, R ← cir R. [src: Mano §4-6; deck unit1 p.31]
  - **Arithmetic shift** — shifts a signed (2's complement) number; ashl multiplies by 2, ashr divides by 2; the sign bit Rₙ₋₁ must stay. **ashr**: sign bit unchanged and copied right, R₀ lost. **ashl**: 0 into R₀, Rₙ₋₁ lost and replaced by Rₙ₋₂. **Overflow** after ashl if before the shift Rₙ₋₁ ≠ Rₙ₋₂: **Vₛ = Rₙ₋₁ ⊕ Rₙ₋₂** (Vₛ = 1 → overflow and sign reversal), loaded into the overflow flip-flop with the same clock pulse. [src: Mano §4-6 Fig. 4-11, Table 4-7]
- **4-bit combinational shifter** — 4 MUXes (2×1), data inputs A0–A3, outputs H0–H3, serial inputs I_R and I_L, select S: S = 0 shift right (down): H0 = I_R, H1 = A0, H2 = A1, H3 = A2; S = 1 shift left (up): H0 = A1, H1 = A2, H2 = A3, H3 = I_L. n data bits → n MUXes; the shifted value is loaded back in one clock. [src: Mano §4-6 Fig. 4-12]
- **ALU / ALSU** — a common combinational operational unit: source registers → ALU → destination register in one clock period. One ALSU stage = arithmetic-circuit stage (output Dᵢ) + logic-circuit stage (output Eᵢ) + two shift inputs, into a 4×1 MUX selected by S3 S2: 0 ← Dᵢ, 1 ← Eᵢ, 2 ← A₍ᵢ₋₁₎ (shr), 3 ← A₍ᵢ₊₁₎ (shl). Cᵢ₊₁ of each stage → Cᵢ of the next; Cin of the first stage is a select variable for arithmetic only. 8 arithmetic + 4 logic + 2 shift = **14 operations**, selected by S3 S2 S1 S0 Cin. [src: Mano §4-7 Fig. 4-13; deck unit1 p.32 figure]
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
[src: deck unit1 p.32 (image read); Mano Table 4-8]
  Note: this ordering differs from the stand-alone arithmetic circuit (Table 4-4 / deck p.25). The ALSU's arithmetic rows hold if its Y-MUX passes 0, B, B′, 1 for S1 S0 = 00, 01, 10, 11. Learn both tables as printed; for any ALSU question use the p.32 table. [src: derived from deck p.32 rows, Y = F − A − Cin; recorded in progress log 2026-11]
- **Signed numbers (8 bits)**: signed-magnitude = sign bit + magnitude; 1's complement of a negative = invert all bits of the positive; 2's complement = 1's complement + 1. Range of n-bit 2's complement: −2ⁿ⁻¹ … +2ⁿ⁻¹ − 1 (8 bits: −128 … +127; 7 bits: −64 … +63). [src: Mano §3-3]
- **2's complement add / subtract** — add the two numbers including sign bits, discard the carry out of the sign position; to subtract, take the 2's complement of the subtrahend and add. [src: Mano §3-3]
- **Overflow (signed)** — can occur only when both numbers have the same sign. Detected when the **carry into the sign bit ≠ carry out of the sign bit** (XOR of the two carries = 1). For unsigned numbers the end carry shows overflow. [src: Mano §3-3]

## Method
1. **"Which logic microoperation changes A into A_new?"** Write A and A_new bit by bit, mark the changed positions. Only 0 → 1 changes → selective-set, B = 1s at those positions, A ← A ∨ B. Only 1 → 0 changes → mask, B = 0s at those positions and 1s elsewhere, A ← A ∧ B (or selective-clear with B = 1s there, A ← A ∧ B′). Mixed changes → selective-complement, B = 1s at every changed position, A ← A ⊕ B. Always end with the check line (compute A op B). [src: Mano §4-5; Mano 4-18; chat-pack §1 A2]
2. **Insert**: mask with 0s over the field to replace and 1s elsewhere (AND), then OR with the new value placed in that field. [src: Mano §4-5; deck unit1 p.28]
3. **Adder-subtractor numericals**: if M = 1 write B′ and C0 = 1, then add column by column showing carries; give S3–S0 and C4. Unsigned: C4 = 1 ↔ A ≥ B. [src: Mano §4-4]
4. **Signed add/sub**: convert each number to n-bit 2's complement (positive binary → invert → +1), add, write the carry into and out of the sign bit; unequal → overflow; then decode the result. [src: Mano §3-3]
5. **Sequence of microoperations** (Mano 4-19 type): do each line on the values left by the previous line; comma = same clock, both use the old values; subtraction = add 2's complement and drop the end carry. [src: Mano §4-2, §4-4]
6. **Shifts**: each shift acts on the previous result; state what entered the serial input. Arithmetic shift-left: check Rₙ₋₁ ⊕ Rₙ₋₂ before shifting. [src: Mano §4-6]
7. **ALSU / arithmetic circuit questions**: draw the stage, give the function table, then for each asked operation state the select inputs, what the MUX passes, and F with a numerical example. [src: deck unit1 p.25, p.32; Mano §4-7]

## DE bridge
Full-adder, half-adder, 4×1 and 2×1 MUX, XOR gate and shift register are DE parts you already know: the adder-subtractor is a ripple adder with XOR-controlled B; the arithmetic circuit is the same adder with a MUX choosing what goes into Y; the ALSU adds one more MUX on the output. Logic microoperations are just truth tables applied bit by bit.

## Figures needed
- fig-adders: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit1-register-transfer-microoperations.pdf page 24 (whole page: binary adder, adder-subtractor, incrementer)
- fig-arith-circuit: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit1-register-transfer-microoperations.pdf page 25 (whole page: 4-bit arithmetic circuit + function table)
- fig-alsu: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit1-register-transfer-microoperations.pdf page 32 (right half: one ALSU stage + function table)
- fig-logic-stage4: DRAW one stage of a 4-operation logic circuit for XOR/XNOR/NOR/NAND. Inputs Aᵢ, Bᵢ on the left, each fanned out to four 2-input gates stacked top to bottom: XOR gate (output Aᵢ ⊕ Bᵢ) → MUX input 0; XNOR gate (output (Aᵢ ⊕ Bᵢ)′) → input 1; NOR gate (output (Aᵢ + Bᵢ)′) → input 2; NAND gate (output (AᵢBᵢ)′) → input 3. One 4×1 MUX box labelled "4×1 MUX" with select lines S1, S0 entering from the top; output line labelled Eᵢ on the right. Caption under it: "Repeat for i = 0 … 7; S1 S0 common to all stages."
- fig-logic-ops-table: TABLE (no drawing) — the Applications table above.
- fig-decrementer: DRAW four full-adder boxes in a row, labelled FA, right to left stage 0 … 3. Each FA has two top inputs: Aᵢ and a constant 1 (labelled "1"). Carry chain: C0 = 0 enters the rightmost FA; C1, C2, C3 arrows go right-to-left between FAs; C4 leaves the leftmost FA on the left. Outputs D0–D3 below each FA. Caption: "A − 1 = A + 1111".
- fig-shifter: DRAW Mano Fig. 4-12: four 2×1 MUXes stacked vertically, outputs H0 (top) … H3 (bottom). Common select S on all four (S = 0 shift right/down, S = 1 shift left/up). MUX for H0: input 0 = serial input I_R, input 1 = A1. H1: 0 = A0, 1 = A2. H2: 0 = A1, 1 = A3. H3: 0 = A2, 1 = serial input I_L. Function table beside it: S = 0 → H0 H1 H2 H3 = I_R A0 A1 A2; S = 1 → A1 A2 A3 I_L.

## Questions
#### Q D1-T3-01 | marks 10 | origin: MAKEUP-2026-06 C2 | role: teach
Design a digital circuit that performs the 8-bit binary logic operations of exclusive OR, exclusive NOR, NOR, and NAND on 8-bit binary data from register A and register B. Show the logic diagram of one typical stage. Explain the working of the circuit with the help of supporting truth tables and examples. Assume that register A holds the 8-bit binary 11011001. Determine the B operand and the logic microoperation to be performed in order to change the value in A to 01101101. Explain the working of the circuit and mention the values assigned to the select lines for the required operation.
**Answer**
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
**End**

#### Q D1-T3-02 | marks 6 | origin: Mano 4-18 | role: test
Register A holds the 8-bit binary 11011001. Determine the B operand and the logic microoperation to be performed in order to change the value in A to: a. 01101101 b. 11111101
**Answer**
a. A = 11011001 → 01101101: bits 7, 5, 4, 2 change, in both directions → selective-complement.
**B = 10110100, A ← A ⊕ B.** Check: 11011001 ⊕ 10110100 = 01101101 ✓.

b. A = 11011001 → 11111101: only bits 5 and 2 change, both 0 → 1 → selective-set.
**B = 00100100, A ← A ∨ B.** Check: 11011001 ∨ 00100100 = 11111101 ✓.
**End**

#### Q D1-T3-03 | marks 2 | origin: MTE-2026-09 Q1 | role: test
Bits in register R1 have the value of 1000 after a masking operation is performed using register bits in R2 with value 1100. Determine the original binary value present in register R1. Also, explain which bit positions were masked?
**Answer**
Masking = AND: R1 ← R1 ∧ R2 clears R1's bits where R2 has 0s and keeps the bits where R2 has 1s.
- R2 = 1100 → bits 3, 2 kept: original R1₃ R1₂ = 1 0.
- R2 bits 1, 0 = 0 → R1₁ R1₀ were cleared (masked); their original values cannot be known.
**Original R1 = 10xx** (1000, 1001, 1010 or 1011). **Bits 1 and 0 (the two rightmost) were masked.**
**End**

#### Q D1-T3-04 | marks 4 | origin: twin of deck unit1 p.28 example | role: test
Register A holds 1011 0110. Using logic microoperations, replace the four rightmost bits of A by the value 0101. Show each step and name the microoperations.
**Answer**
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
**End**

#### Q D1-T3-05 | marks 4 | origin: deck unit1 p.27 table | role: test
What are logic microoperations? Write the register transfer statement for selective-set, selective-complement, selective-clear, mask, clear and insert, with a 4-bit example of each.
**Answer**
Logic microoperations are bit-wise operations on non-numeric data in registers; each bit is treated as a binary variable; used to change bit values, delete a group of bits, or insert new bit values.

| Operation | RTL | Example (A before, B, A after) |
|---|---|---|
| Selective-set | A ← A ∨ B | 1010, 1100 → 1110 |
| Selective-complement | A ← A ⊕ B | 1010, 1100 → 0110 |
| Selective-clear | A ← A ∧ B′ | 1010, 1100 → 0010 |
| Mask (delete) | A ← A ∧ B | 1010, 1100 → 1000 |
| Clear | A ← A ⊕ B | 1010, 1010 → 0000 (equal words) |
| Insert | A ← (A ∧ B) ∨ C | 0110 1010, mask 0000 1111 → 0000 1010; OR 1001 0000 → 1001 1010 |
**End**

#### Q D1-T3-06 | marks 2 | origin: ETE-2026-05 A2 | role: opener
Register A and B hold the 8-bit binary values 11011001 and 10110100 respectively. Which logic microoperation would be performed in order to change the value in A to 01101101?
**Answer**
**Exclusive-OR (selective-complement): A ← A ⊕ B.** The 1s in B complement those bits of A.
Check: 11011001 ⊕ 10110100 = 01101101 ✓.
**End**

#### Q D1-T3-07 | marks 8 | origin: A1 Q16 | role: test
Design a 4-bit adder-subtractor combinational circuit using four full-adder circuits. Explain its working using the following combination. i) M = 0, A = 0111, B = 0110 ii) M = 1, A = 0101, B = 1010
**Answer**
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
**End**

#### Q D1-T3-08 | marks 5 | origin: Mano 4-12 | role: opener
The adder-subtractor circuit of Fig. 4-7 has the following values for input mode M and data inputs A and B. In each case, determine the values of the outputs: S3, S2, S1, S0, and C4.
a. M = 0, A = 0111, B = 0110 b. M = 0, A = 1000, B = 1001 c. M = 1, A = 1100, B = 1000 d. M = 1, A = 0101, B = 1010 e. M = 1, A = 0000, B = 0001
**Answer**
M = 1 → add B′ and C0 = 1.

| | M | A | B (or B′ + 1) | S3S2S1S0 | C4 |
|---|---|---|---|---|---|
| a | 0 | 0111 | + 0110 | **1101** | **0** |
| b | 0 | 1000 | + 1001 | **0001** | **1** |
| c | 1 | 1100 | + 0111 + 1 | **0100** | **1** |
| d | 1 | 0101 | + 0101 + 1 | **1011** | **0** |
| e | 1 | 0000 | + 1110 + 1 | **1111** | **0** |
Checks: a 7 + 6 = 13; b 8 + 9 = 17 = 16 + 1; c 12 − 8 = 4 (C4 = 1: A ≥ B); d 5 − 10 → 2's complement of 5 (C4 = 0: A < B); e 0 − 1 → 1111 (C4 = 0).
**End**

#### Q D1-T3-09 | marks 5 | origin: ETE-2025-05 B1 | role: test
Design a 4-bit combinational decrementer circuit using four full-adder circuits. Explain its working with the help of a suitable example.
**Answer**
A − 1 = A + (2's complement of 0001) = **A + 1111**. So each full-adder gets Aᵢ and a constant **1** on its B input; C0 = 0; carries ripple C1 → C4; outputs D3–D0.

[[fig:fig-decrementer|4-bit decrementer with four full-adders (Mano 4-13)]]

Example A = 0110 (6):
```
A          0 1 1 0
+          1 1 1 1
         1 0 1 0 1   → D = 0101 (5), end carry C4 = 1 discarded
```
A = 0000: 0000 + 1111 = 1111 (−1, or 15 unsigned), C4 = 0.
**End**

#### Q D1-T3-10 | marks 4 | origin: A1 Q8 | role: test
How are the +64 and −64 signed numbers represented in the signed-magnitude, 1's complement, and 2's complement number systems? (8 bits)
**Answer**
+64 = 0100 0000 (sign 0, magnitude 64 = 2⁶).

| System | +64 | −64 |
|---|---|---|
| Signed-magnitude | 01000000 | 11000000 (sign 1 + magnitude) |
| Signed-1's complement | 01000000 | 10111111 (invert all bits of +64) |
| Signed-2's complement | 01000000 | 11000000 (1's complement + 1) |
**End**

#### Q D1-T3-11 | marks 4 | origin: A1 Q9 | role: test
Perform the addition of two signed numbers R1 = +64 and R2 = +84 using 2's complement number systems. The size of each register is 8-bit.
**Answer**
+64 = 01000000, +84 = 01010100.
```
carries:  0 1   (carry out of sign, carry into sign)
  +64    0 1000000
  +84    0 1010100
         1 0010100   = 10010100
```
Result **10010100**. Carry into the sign bit = **1**, carry out of the sign bit = **0** → unequal → **overflow**. (+148 > +127; the 8-bit result has a negative sign bit and reads −108.)
**End**

#### Q D1-T3-12 | marks 5 | origin: ETE-2025-05 B2 | role: test
Perform the arithmetic operation (−35) + (−40) with binary numbers and with negative numbers in signed-2's complement representation. Use seven bits to accommodate each number together with its sign. Determine if there is an overflow by checking the carry into and out of the sign bit position.
**Answer**
+35 = 0100011 → 1's complement 1011100 → **−35 = 1011101**.
+40 = 0101000 → 1's complement 1010111 → **−40 = 1011000**.
```
carries:  1 0   (carry out of sign, carry into sign)
  −35    1 011101
  −40    1 011000
       1 0 110101   7-bit result = 0110101 (+53, wrong sign)
```
Carry into the sign bit = **0**, carry out = **1** → unequal → **overflow**. (−75 is outside the 7-bit range −64 … +63.)
**End**

#### Q D1-T3-13 | marks 8 | origin: A1 Q18 (= Mano 4-19, new names) | role: test
The initial values of the 8-bit registers R1, R2, R3, and R4 are as follows. Determine the results in each register once the following sequence of micro-operations has been performed. i) R1 ← R1 + R2 ii) R3 ← R3 ∧ R4, R2 ← R2 + 1 iii) R1 ← R1 − R3. Given: R1 = 11110010, R2 = 11111111, R3 = 10111001, and R4 = 11101010.
**Answer**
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
**End**

#### Q D1-T3-14 | marks 8 | origin: A1 Q19 | role: test
Find the sequence of binary values in register R following a logical shift-right, a circular shift right, a logical shift left, and a circular shift left, starting from R = 11111111.
**Answer**
Each shift acts on the previous result.

| Microoperation | Serial input | R |
|---|---|---|
| start | — | 11111111 |
| R ← shr R | 0 enters MSB | **01111111** |
| R ← cir R | LSB 1 re-enters MSB | **10111111** |
| R ← shl R | 0 enters LSB | **01111110** |
| R ← cil R | MSB 0 re-enters LSB | **11111100** |
**End**

#### Q D1-T3-15 | marks 4 | origin: Mano 4-20 | role: test
An 8-bit register contains the binary value 10011100. What is the register value after an arithmetic shift right? Starting from the initial number 10011100, determine the register value after an arithmetic shift left, and state whether there is an overflow.
**Answer**
10011100 = −100 (signed 2's complement).
- **ashr**: sign bit R₇ = 1 stays and is copied right, R₀ lost → **11001110** (−50 = −100 ÷ 2).
- **ashl**: 0 into R₀, R₇ replaced by R₆ → **00111000**.
  Before the shift R₇ = 1, R₆ = 0 → Vₛ = R₇ ⊕ R₆ = 1 ⊕ 0 = **1 → overflow** (sign changes 1 → 0; −200 is outside −128 … +127).
**End**

#### Q D1-T3-16 | marks 2 | origin: Mano 4-22 | role: test
What is the value of output H in the 4-bit combinational shifter (Fig. 4-12) if input A is 1001, S = 1, I_R = 1, and I_L = 0?
**Answer**
[[fig:fig-shifter|4-bit combinational shifter (Mano Fig. 4-12)]]
A3A2A1A0 = 1001. S = 1 → shift left (up): H0 = A1, H1 = A2, H2 = A3, H3 = I_L.
H0 = 0, H1 = 0, H2 = 1, H3 = 0 → **H3H2H1H0 = 0100** (I_R is not used when S = 1).
**End**

#### Q D1-T3-17 | marks 8 | origin: deck unit1 p.25 (figure + function table) | role: test
Draw the 4-bit arithmetic circuit and give its function table. For A = 0110 and B = 0011 find D and Cout when S1 S0 Cin = 011 and when S1 S0 Cin = 110.
**Answer**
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
**End**

#### Q D1-T3-18 | marks 16 | origin: A1 Q17 | role: test
Design a 4-bit arithmetic-logic-shift circuit. Explain the working of the circuit for the following functions. i) Transfer A ii) Add with carry iii) XOR iv) Shift right A
**Answer**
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
**End**

# D1-T4 Hardware for conditional register transfers
## Definitions
- **Control function** — a Boolean variable (or function) that is 1 or 0; `P: R2 ← R1` means the transfer is executed only if P = 1. "If (P = 1) then (R2 ← R1)" is written P: R2 ← R1. [src: Mano §4-2; deck unit1 p.14]
- **Hardware of `P: R2 ← R1`** — the n outputs of R1 go to the n inputs of R2; P drives the **Load** input of R2; the clock is applied to R2. P becomes 1 after the clock edge at t; the transfer happens at the next clock edge t + 1. The clock is not written in the statement. [src: Mano §4-2 Fig. 4-2]
- **"+" in a control function = OR**, "+" in a microoperation = arithmetic plus. [src: Mano §4-5]
- **Comma** — separates microoperations done in the same clock; `T: R2 ← R1, R1 ← R2` exchanges the two registers in one clock pulse if T = 1, possible with edge-triggered flip-flops. [src: Mano §4-2, Table 4-1]
- **Register with load** — n D flip-flops; Load = 1 → inputs copied at the clock edge; Load = 0 → no change. **Counter with parallel load** (Mano Fig. 2-11): inputs Clear, Load, Increment; Load = 1 → load inputs (Increment ignored); Load = 0, Increment = 1 → count up by 1. **Counter with count enable** (Fig. 2-10): increments at each clock while enable = 1. [src: Mano §2-6, Table 2-5]
- **Quadruple 2-to-1-line MUX** — four 2×1 MUXes with one common select: select = 0 passes input I0 (4 lines), select = 1 passes I1. [src: Mano §2-3; A1 Q7(iv)]

## Method
1. Write each statement as `control function: microoperation`. [src: Mano §4-2]
2. **Source of the destination's inputs**: one source → wire it directly; two or more sources → a MUX in front of the destination, select = the variable that tells the cases apart; arithmetic source → adder (inputs = the two registers, output → MUX/destination). [src: Mano 4-10, 4-2]
3. **Load (or Increment) of the destination = OR of all control functions that write it**; simplify (e.g. xT + x′T = T). Draw the AND/OR/NOT gates that form it. [src: Mano 4-8, 4-10]
4. Clock to every register; draw every block, label every select and load line, and write the bus widths (n or 4). [src: Mano Fig. 4-2]
5. Finish with a table: control inputs → action at the clock edge. [src: ETE-2026-11 solution QB2]

## DE bridge
Register with load = D flip-flops with a 2×1 MUX feedback (Load picks new data or old Q); quadruple 2×1 MUX, 4-bit adder and counter are DE blocks. The only new thing is reading the control function as an SOP expression and building it with gates.

## Figures needed
- fig-410: DRAW (as in Nov-2026 solution QB2): box "Register R2" (left); box "4-bit Adder" (right of R2); box "Quad 2 × 1 MUX" below the adder; box "Register R1" below the MUX. Arrows: R2 output → adder input B (slash, 4); R1 output → loops up the right side → adder input A; adder output → MUX input I1 (labelled "I1 (sum)"); R2 output also → MUX input I0 (labelled "I0"); MUX output → R1 inputs (slash, 4); line "Select = x" into the MUX side; line "Load = T" into R1's load input; line "Clock" into R1's clock input (triangle). Table under it: T x | action — 0 × no load, R1 unchanged; 1 1 R1 ← R1 + R2 (MUX passes sum); 1 0 R1 ← R2 (MUX passes R2).
- fig-411: DRAW box "R2 (4-bit register)" and box "R1 (4-bit counter with parallel load)" with inputs Load, Increment, Clock. Box "4-bit adder": input A from R1 outputs (4 lines), input B from R2 outputs (4 lines), Cin = 0; adder outputs S0–S3 → R1 parallel inputs I0–I3. Control: x → R1 Load directly; x → NOT gate → x′; x′ and y → 2-input AND gate → R1 Increment (label x′y). Clock to R1 and R2.
- fig-mte4: DRAW box "AR (n-bit)" and box "BR (n-bit)"; box "n-bit adder" with input A from AR, input B from BR; adder output (n lines) → AR inputs. Control gates: y and T2 → 2-input AND gate (output yT2); x and yT2 → 2-input OR gate → "Load" input of AR. Clock to AR and BR.
- fig-exchange: DRAW two boxes "R1 (n-bit)" and "R2 (n-bit)" side by side; R1 outputs (n lines) → R2 inputs; R2 outputs (n lines) → R1 inputs (crossed arrows). y and T2 → 2-input AND gate; its output (yT2) splits to the Load input of R1 and the Load input of R2. Common clock to both.
- fig-49: DRAW box "AR (binary counter with count enable)" with inputs "Increment (count enable)" and Clock. Gates: x, y, T0 → 3-input AND (xyT0); y → NOT → y′; y′ and T2 → 2-input AND (y′T2); xyT0, T1, y′T2 → 3-input OR → Increment input of AR.
- fig-42: DRAW four 8-bit registers R0, R1, R2, R3 feeding a block "8 MUXes, 4 × 1 each" (inputs 0 ← R0, 1 ← R1, 2 ← R2, 3 ← R3, 8 lines each); MUX outputs (8 lines) → R5 inputs. Select S1 = OR(T2, T3), S0 = OR(T1, T3) (two 2-input OR gates, common to all 8 MUXes). Load of R5 = 4-input OR(T0, T1, T2, T3). Clock to R5.

## Questions
#### Q D1-T4-01 | marks 8 | origin: ETE-2026-11 B2 (= ETE-2026-05 B1 = Mano 4-10) | role: teach
Consider the following register transfer statements for two 4-bit registers R1 and R2. xT: R1 ← R1 + R2 ; x′T: R1 ← R2. Every time that variable T = 1, either the content of R2 is added to the content of R1 if x = 1, or the content of R2 is transferred to R1 if x = 0. Draw a diagram showing the hardware implementation of the two statements. Use block diagrams for the two 4-bit registers, a 4-bit adder, and a quadruple 2-to-1-line multiplexer that selects the inputs to R1. In the diagram, show how the control variables x and T select the inputs of the multiplexer and the load input of register R1.
**Answer**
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
**End**

#### Q D1-T4-02 | marks 8 | origin: MAKEUP-2026-06 B1 (= Mano 4-11) | role: test
Draw a block diagram that shows how to implement the following statements: x: R1 ← R1 + R2 ; x′y: R1 ← R1 + 1, where R1 is a counter with parallel load and R2 is a 4-bit register. Support your answer with suitable explanation.
**Answer**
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
**End**

#### Q D1-T4-03 | marks 5 | origin: MTE-2026-09 Q4 (= Mano 4-8 with z = T2) | role: test
Create the block diagram of the hardware that implements the following register transfer statement: x + yT2: AR ← AR + BR, where AR and BR are two n-bit registers and x, y, and T2 are control variables. Explain the working of the block diagram with a suitable example and include the logic gates for the control function in both design and explanation.
**Answer**
- Control function x + yT2 ("+" = OR): AND gate (y, T2) → yT2; OR gate (x, yT2) → **Load of AR = x + yT2**.
- Microoperation AR + BR ("+" = add): n-bit adder, A = AR, B = BR; adder output (n lines) → AR inputs. BR is only read.

[[fig:fig-mte4|Hardware for x + yT2: AR ← AR + BR]]

Working: the adder always forms AR + BR; AR takes it only at a clock edge when Load = 1, i.e. when x = 1, or when y = 1 and T2 = 1.
Example (n = 4): AR = 0101, BR = 0011.
- x = 0, y = 1, T2 = 1 → Load = 0 + 1·1 = 1 → AR = 0101 + 0011 = **1000**.
- x = 0, y = 1, T2 = 0 → Load = 0 + 0 = 0 → AR stays 0101.
- x = 1 (any y, T2) → Load = 1 → AR = 1000.
**End**

#### Q D1-T4-04 | marks 8 | origin: A1 Q12 (= Mano 4-1) | role: test
Represent the following conditional control statement as a register transfer statement. If (y = 1 && T2 = 1) then (R2 ← R1) and (R1 ← R2). Create a block diagram of the hardware that implements the register transfer statement. Explain the working of the circuit.
**Answer**
**yT2: R2 ← R1, R1 ← R2** (control function = AND of y and T2; comma = both in the same clock → exchange).

[[fig:fig-exchange|Hardware for yT2: R2 ← R1, R1 ← R2]]

- AND gate y·T2 drives the **Load of R1 and the Load of R2**.
- R1 outputs → R2 inputs; R2 outputs → R1 inputs (n lines each); common clock.
- Working: when y = 1 and T2 = 1, both loads are 1; at the clock edge each register takes the other's **old** value, so the contents are exchanged in one clock pulse with no temporary register. This works because the registers use edge-triggered flip-flops (the outputs change only after the edge). If yT2 = 0, both keep their values.
**End**

#### Q D1-T4-05 | marks 5 | origin: Mano 4-9 | role: test
Show the hardware that implements the following statement. Include the logic gates for the control function and a block diagram for the binary counter with a count enable input. xyT0 + T1 + y′T2: AR ← AR + 1
**Answer**
- AR ← AR + 1 = increment → AR is a binary counter; the control function drives its **count enable (Increment)**.
- Control function (SOP, "+" = OR): 3-input AND (x, y, T0) → xyT0; NOT gate on y → y′; 2-input AND (y′, T2) → y′T2; 3-input OR (xyT0, T1, y′T2) → **Increment = xyT0 + T1 + y′T2**.

[[fig:fig-49|Hardware for xyT0 + T1 + y′T2: AR ← AR + 1]]

AR increments at the clock edge whenever T1 = 1, or x = y = 1 during T0, or y = 0 during T2; otherwise AR is unchanged.
**End**

#### Q D1-T4-06 | marks 8 | origin: Mano 4-2 | role: opener
The outputs of four registers, R0, R1, R2, and R3, are connected through 4-to-1-line multiplexers to the inputs of a fifth register, R5. Each register is eight bits long. The required transfers are dictated by four timing variables T0 through T3 as follows: T0: R5 ← R0 ; T1: R5 ← R1 ; T2: R5 ← R2 ; T3: R5 ← R3. The timing variables are mutually exclusive, which means that only one variable is equal to 1 at any given time, while the other three are equal to 0. Draw a block diagram showing the hardware implementation of the register transfers. Include the connections necessary from the four timing variables to the selection inputs of the multiplexers and to the load input of register R5.
**Answer**
- 8-bit registers, 4 sources → **8 MUXes of 4 × 1**; MUX i takes bit i of R0, R1, R2, R3 on inputs 0, 1, 2, 3; the 8 MUX outputs → R5 inputs.
- Select lines from the timing variables (only one is 1):

| Active | S1 | S0 | MUX passes |
|---|---|---|---|
| T0 | 0 | 0 | R0 |
| T1 | 0 | 1 | R1 |
| T2 | 1 | 0 | R2 |
| T3 | 1 | 1 | R3 |
  → **S1 = T2 + T3**, **S0 = T1 + T3** (two OR gates).
- R5 loads whenever any transfer is required: **Load(R5) = T0 + T1 + T2 + T3** (4-input OR gate). Clock to R5.

[[fig:fig-42|Hardware for T0–T3: R5 ← R0 … R3]]
**End**

#### Q D1-T4-07 | marks 3 | origin: Mano 4-3 (MUX/load line added) | role: opener
Represent the following conditional control statement by two register transfer statements with control functions. If (P = 1) then (R1 ← R2) else if (Q = 1) then (R1 ← R3). Which control lines would drive R1's load and the select of a quadruple 2×1 MUX in front of R1?
**Answer**
**P: R1 ← R2**
**P′Q: R1 ← R3** (the "else" means P = 0, so the second control function is P′Q).
Hardware: MUX select = P (P = 1 → R2, P = 0 → R3); **Load(R1) = P + P′Q = P + Q**.
**End**
