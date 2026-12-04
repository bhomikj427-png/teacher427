# D3-TEST Day-3 unseen timed test (Summer-2026-07 paper in the Nov-2026 layout)

Time 3 h · 80 marks · no calculator · all questions compulsory · missing data may be assumed suitably (state it).
Layout = ETE-2026-11: A 6 questions (2, 3, 3, 4, 4, 4 = 20) · B 4 × 8 = 32 · C 2 × 8 = 16 · D 1 × 12 = 12.
Source paper: `exam-pack/PYQ-SUMMER-ECE2202-2026-07.pdf` (held back until now). Slots the summer paper could not fill
in this layout are substitutes, labelled in `origin`. Summer items not used: A3 (max active memory of 8086, 256 KB) and
B3 (define parallel processing and pipeline); pipeline is tested by A2. All numbers, tables and the ALP are checked by
`rescue-3day/work/verify_test.py` (ALP assembled with keystone and run on unicorn, 51 data sets).

## Marking guide (what the examiner looks for)
- **A1 (2)** marks go for: the right option (d) 3, and naming the three: TF, IF, DF.
- **A2 (3)** marks go for: the formula S = n·tₙ / ((k + n − 1)·tₚ) written first, the substitution, 4.76, and S_max = tₙ/tₚ = 5 (not k = 6).
- **A3 (3)** marks go for: one RTL statement per case (1 each); the register on the bus read from the select code; AR takes only bits 0–11; memory write = M[AR] ← …
- **A4 (4)** marks go for: naming each mode, EA, the right segment (SS for BP, DS for BX), BA = segment × 10H, PA = BA + EA (1 each part for EA, 1 for PA).
- **A5 (4)** marks go for: 4096 words, 8-bit word, 32,768 bits = 4 KB (12 address lines), and (b) 2ᵏ with the reason (k bits give 2ᵏ distinct addresses).
- **A6 (4)** marks go for: "True", what an IOP is (interface logic + DMA in one unit, a processor with its own I/O program), the three modules, how the CPU and IOP share work.
- **B1 (8)** marks go for: (i) why shifts are needed (Mano's sentence + uses) 2; (ii) table of logical / circular / arithmetic with serial input, information lost or not, use 3; (iii) four correct values, each shift applied to the previous result 3.
- **B2 (8)** marks go for: the single-bus diagram 2; the seven-step control sequence with the exact signal names (fetch steps 1–3, operand steps 4–7, WMFC, Select4/SelectY, End) 4; one-line meaning of each step 2.
- **B3 (8)** marks go for: algorithm 2; flowchart 2; program with ASSUME/SEGMENT/ENDS layout, LSB test, two counters, stores at 010CH and 010DH, comments 4.
- **B4 (8)** marks go for: block diagram + timing diagram of the destination-initiated strobe 3; its sequence of events 2; the handshake version and a comparison table (one control line vs two, no confirmation vs reply, timeout) 3.
- **C1 (8)** marks go for: "No" for each with the hardware reason from Fig. 5-4 (memory addressed only by AR; adder inputs only AC and DR; adder output only into AC) 3; a correct microoperation sequence for each 3; a timing diagram 2.
- **C2 (8)** marks go for: **the JK excitation table written first** 2; the Condition | Operation | Needed | J | K table for R and IEN 2; J and K equations 2; the gate diagram with shared gates (RT₂, p) 2.
- **D1 (12)** marks go for: chip size → 12 address lines A1–A12 2; memory map with FFFF0H inside the EPROM 2; address-bit table 2; decoder truth table (BHE̅, A0, A13) and chip-select equations 3; complete labelled diagram (even bank D0–D7, odd bank D8–D15, MRD̅/MWR̅, OE̅) 3.

## Figures needed
- d3t-bus-basic: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 15 (Common Bus System, Mano Fig. 5-4) | fallback DRAW Mano Fig. 5-4: 16-line common bus; select inputs S2 S1 S0; sources 1 AR, 2 PC, 3 DR, 4 AC, 5 IR, 6 TR, 7 memory unit 4096 × 16 (address input from AR only); AR, PC, DR, AC, TR with LD INR CLR, IR and OUTR LD only; adder and logic circuit with inputs AC, DR, INPR, output → AC, carry → E.
- d3t-single-bus: DRAW single-bus processor: one vertical internal bus. On it: PC; MAR (output to "memory address lines", input from bus only); MDR (two-way to bus, two-way to "memory data lines"); IR (input from bus, output → "instruction decoder and control logic", which issues the control signals); registers R0 … R(n−1); TEMP; Y (input from bus). Y and the constant 4 enter a 2-to-1 MUX labelled "Select" (Select4 / SelectY) → ALU input A; the bus → ALU input B; ALU control lines Add, Sub, …, carry-in; ALU output → Z; Z output → bus.
- d3t-evenodd-flow: DRAW flowchart: Start → "DS ← DATA; SI ← 0100H; CX ← 10; BL ← 0 (odd); BH ← 0 (even)" → "AL ← [SI]" → diamond "LSB of AL = 1?" yes → "BL ← BL + 1"; no → "BH ← BH + 1" → both join → "SI ← SI + 1; CX ← CX − 1" → diamond "CX = 0?" no → back to "AL ← [SI]"; yes → "[010CH] ← BL; [010DH] ← BH" → Stop.
- d3t-strobe: DRAW Mano Fig. 11-4: (a) block diagram: Source unit ⇄ Destination unit, "Data bus" arrow source → destination, "Strobe" arrow destination → source; (b) timing: Data bus line with a "Valid data" window; Strobe pulse that rises first, data becomes valid after it, strobe falls while data still valid, data removed after.
- d3t-handshake: DRAW Mano Fig. 11-6: (a) block diagram: Source → Destination "Data bus", "Data valid" source → destination, "Ready for data" destination → source; (b) timing: Ready for data rises (1); Data bus becomes valid and Data valid rises (2); Ready for data falls (3); Data valid falls and data removed (4).
- d3t-c1-timing: DRAW the code-block timing diagram of the C1 answer as waveforms (Clock, T0, T1 and the transfers at each rising edge).
- d3t-c2-gates: DRAW: NOR3(T0, T1, T2) → AND3 with IEN and OR2(FGI, FGO) → J of JK flip-flop R. AND2(R, T2) = "RT₂" → K of R and also → OR2 → K of IEN. AND3(D7, I, T3) = p → AND2(p, B7) → J of IEN; AND2(p, B6) → the OR2 → K of IEN. Both flip-flops share the clock; R's output R feeds back to AND2(R, T2).
- d3t-mem-map: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part3-pins-min-max-mode-memory-interfacing.pdf page 28 (address-bit map FFFFFH / FE000H EPROM, FDFFFH / FC000H RAM, A13 split).
- d3t-decoder-table: CROP same pdf page 29 (74138 with BHE̅, A0, A13; 7430 enable; BHE̅/A0 table; selection table).
- d3t-mem-final: CROP same pdf page 30 (final diagram: 74138, four AND gates → CS̅1–CS̅4, two 4K × 8 ROMs on D8–D15 / D0–D7, two 4K × 8 RAMs, A1–A12, MRD̅ → OE̅/RD̅, MWR̅ → WR̅).

## Questions

### Section A

#### Q D3-TEST-A1 | marks 2 | origin: SUMMER-2026-07 A1 | role: test
The 16-bit flag register of 8086 consists of ________ control flags.
(a) 16 (b) 8 (c) 6 (d) 3
**Answer**
**(d) 3** — TF (trap, bit 8), IF (interrupt enable, bit 9), DF (direction, bit 10). The other six (CF, PF, AF, ZF, SF, OF) are status flags; 9 flags are used out of 16 bits. [src: U6-8086 part1 deck p.56 flag register; chat-pack §8.7]
**End**

#### Q D3-TEST-A2 | marks 3 | origin: SUMMER-2026-07 A5 (= Mano 9-4) | role: test
A non-pipeline system takes 50 ns to process a task. The same task can be processed in a six-segment pipeline with a clock cycle of 10 ns. Determine the speedup ratio of the pipeline for 100 tasks. What is the maximum speedup that can be achieved?
**Answer**
Given: tₙ = 50 ns, k = 6, tₚ = 10 ns, n = 100. [src: Mano §9-2 speedup]
Pipeline time = (k + n − 1)·tₚ = (6 + 99) × 10 = 1050 ns. Non-pipeline time = n·tₙ = 100 × 50 = 5000 ns.
$$S = \frac{n\,t_n}{(k+n-1)\,t_p} = \frac{100 \times 50}{105 \times 10} = \frac{5000}{1050} = 4.76$$
Maximum speedup (n → ∞):
$$S_{max} = \frac{t_n}{t_p} = \frac{50}{10} = 5$$
(S_max = k = 6 only if tₙ = k·tₚ; here tₙ = 50 ns < 6 × 10 = 60 ns, so S_max = 5.) [src: Mano §9-2]
**End**

#### Q D3-TEST-A3 | marks 3 | origin: twin of ETE-2026-11 A3 (Mano 5-3 form), new select codes | role: test
Consider the common bus system of the basic computer taught in class. For each case give the register transfer that will be executed at the next clock transition:

| | S2S1S0 | LD of register | Memory | Adder |
|---|---|---|---|---|
| a. | 101 | AR | — | — |
| b. | 010 | TR | — | — |
| c. | 011 | — | Write | — |

**Answer**
Bus select codes: 001 AR, 010 PC, 011 DR, 100 AC, 101 IR, 110 TR, 111 memory. Memory address always comes from AR. [src: Mano §5-2 Fig. 5-4]
- a. 101 → IR on the bus; AR (12 bits) loads bus bits 0–11: **AR ← IR(0–11)**
- b. 010 → PC on the bus; TR loads it: **TR ← PC**
- c. 011 → DR on the bus; memory write at the address in AR: **M[AR] ← DR**
**End**

#### Q D3-TEST-A4 | marks 4 | origin: twin of ETE-2026-11 A5, new numbers | role: test
Given [BX] = 1200H, [BP] = 2400H, [SI] = 0300H, [DI] = 0500H, [CS] = 4000H, [DS] = 3000H, [ES] = 6000H, [SS] = 5000H, displacement = 1234H. Name the addressing mode and find the effective address and the physical address of the memory operand:
(a) MOV AX, [BP] + 1234H  (b) MOV CL, [BX][DI] + 1234H
**Answer**
EA = offset of the operand in its segment; BA = (segment) × 10H; PA = BA + EA. BX → DS, BP → SS by default. [src: U6-8086 part1 deck p.67, p.74, p.76]
- (a) **Register relative (based with displacement)**, base BP → segment SS.
  EA = BP + disp = 2400H + 1234H = **3634H**; BA = 5000H × 10H = 50000H; **PA = 50000H + 3634H = 53634H**.
- (b) **Relative based-indexed**, base BX → segment DS.
  EA = BX + DI + disp = 1200H + 0500H + 1234H = **2934H**; BA = 3000H × 10H = 30000H; **PA = 30000H + 2934H = 32934H**.
**End**

#### Q D3-TEST-A5 | marks 4 | origin: SUMMER-2026-07 A2 + A4 (merged; 2 + 3 marks → 4) | role: test
(a) A semiconductor memory is specified as 4K × 8. Indicate the number of words, word size and total capacity of this memory.
(b) If the memory address register (MAR) is k bits long, the processor can address ________ memory locations. (a) k + 10 (b) 2ᵏ (c) k × 10 (d) k²
**Answer**
- (a) 4K = 4 × 1024 = **4096 words** (= 2¹² → 12 address lines); word size = **8 bits**; capacity = 4096 × 8 = **32,768 bits = 4096 bytes = 4 KB**. [src: Mano §2-7 / §12-2, "words × bits per word"]
- (b) **(b) 2ᵏ** — each address is a k-bit binary number, and k bits have 2ᵏ distinct combinations. [src: Mano §2-7]
**End**

#### Q D3-TEST-A6 | marks 4 | origin: SUMMER-2026-07 A6 (3 → 4 marks) | role: test
State whether the given statement is True or False. Support your answer.
"Many computers combine the interface logic with the requirements for direct memory access into one unit and call it an I/O processor (IOP)."
**Answer**
**True.** (Mano's own sentence.) [src: Mano §11-4 Modes of Transfer]
- An IOP combines the interface logic with DMA in one unit. It can handle many peripherals through a DMA and interrupt facility. [src: Mano §11-4]
- The computer is then divided into three separate modules: the **memory unit, the CPU and the IOP**. [src: Mano §11-4]
- The IOP is a processor with direct memory access: it fetches and executes its own I/O instructions (an I/O program in memory). The CPU only starts the IOP (tells it where its program is); the IOP does the transfers and interrupts the CPU when done, so the CPU is free for computation. [src: Mano §11-7]
**End**

### Section B

#### Q D3-TEST-B1 | marks 8 | origin: SUMMER-2026-07 B1 | role: test
i) Explain the need to have a shift microoperation in a processor.
ii) Compare and contrast different types of shift operations.
iii) Find the sequence of binary values in register R following a logical shift-right, a circular shift right, a logical shift left, and a circular shift left, starting from R = 11111111.
**Answer**
**(i) Need.** "Shift microoperations are used for serial transfer of data. They are also used in conjunction with arithmetic, logic, and other data-processing operations." [src: Mano §4-6] Uses: serial transfer between registers; multiply by 2 (shift left) and divide by 2 (shift right) of a signed number (arithmetic shift); moving a bit into a position where it can be tested; packing/unpacking fields (with logic microoperations). [src: Mano §4-6]

**(ii) Types.** The bit entering through the serial input decides the type. [src: Mano §4-6, Table 4-7]

| | Logical | Circular (rotate) | Arithmetic |
|---|---|---|---|
| Symbol | shl, shr | cil, cir | ashl, ashr |
| Serial input | 0 | bit shifted out of the other end | ashr: sign bit copied; ashl: 0 into right end |
| Information lost? | yes, the bit shifted out | no, bits circulate | yes, the bit shifted out |
| Sign bit | not treated specially | not treated specially | kept: ashr leaves sign unchanged; ashl may overflow (V = Rₙ₋₁ ⊕ Rₙ₋₂) |
| Use | serial transfer, bit moves | rotate fields without loss, bit testing | signed × 2 (ashl), signed ÷ 2 (ashr) |
| Example (R = 10010100) | shr → 01001010 | cir → 01001010 | ashr → 11001010 (−108 → −54) |

**(iii) Sequence** (each shift acts on the previous result): [src: Mano §4-6; Mano 4-21 form]

| Operation | R |
|---|---|
| start | 11111111 |
| shr (0 enters left) | 01111111 |
| cir (LSB 1 re-enters left) | 10111111 |
| shl (0 enters right) | 01111110 |
| cil (MSB 0 re-enters right) | 11111100 |
**End**

#### Q D3-TEST-B2 | marks 8 | origin: SUMMER-2026-07 B2 | role: test
Write down the control signals with proper steps and illustrations for the execution of Add [R3],R1 instruction on a single bus architecture.
**Answer**
Meaning: R1 ← [[R3]] + R1 — the memory word whose address is in R3 is added to R1; result in R1. Registers on the single bus: PC, MAR, MDR, IR, Y, Z, TEMP, R0 … R(n−1). [src: chat-pack §7 summer B2 (Hamacher sequence)]

[[fig:d3t-single-bus|Single-bus organisation of the processor datapath]]

| Step | Control signals | What happens |
|---|---|---|
| 1 | PCout, MARin, Read, Select4, Add, Zin | PC → MAR, memory read starts; ALU computes PC + 4 into Z |
| 2 | Zout, PCin, Yin, WMFC | PC ← PC + 4 (also into Y); wait for memory function complete |
| 3 | MDRout, IRin | instruction word MDR → IR (fetch ends) |
| 4 | R3out, MARin, Read | operand address R3 → MAR, memory read starts |
| 5 | R1out, Yin, WMFC | R1 → Y while the memory read completes |
| 6 | MDRout, SelectY, Add, Zin | ALU adds Y (R1) and MDR (operand); sum → Z |
| 7 | Zout, R1in, End | R1 ← sum; End starts the next fetch |

Steps 1–3 are the fetch common to all instructions; steps 4–7 are the execution of Add. [src: chat-pack §7 summer B2]
**End**

#### Q D3-TEST-B3 | marks 8 | origin: SUMMER-2026-07 C2 (10 → 8 marks) | role: test
Create an algorithm, flow chart and an 80x86 assembly language program for identifying ten numbers stored in memory as even number or odd number. The program must store the count of odd and even numbers in data segment at the locations 010CH and 010DH respectively.
**Answer**
Assumption: the ten byte numbers are at DS:0100H–0109H. A number is odd if its LSB (bit 0) = 1, even if bit 0 = 0. [src: chat-pack §7 summer C2]

**Algorithm**
1. Load DS with the data segment address.
2. SI ← 0100H (first number), CX ← 10 (count), BL ← 0 (odd count), BH ← 0 (even count).
3. AL ← [SI]; test bit 0 of AL.
4. If bit 0 = 1, BL ← BL + 1; else BH ← BH + 1.
5. SI ← SI + 1; CX ← CX − 1; if CX ≠ 0 go to step 3.
6. [010CH] ← BL (odd count); [010DH] ← BH (even count). Stop.

**Flowchart**
[[fig:d3t-evenodd-flow|Flowchart: count odd and even numbers]]

**Program** [src: unit7 assembler-directives deck p.3 (DB), pp.6–7 (SEGMENT/ENDS, ASSUME), p.11 (ORG); chat-pack §7 summer C2]
```asm
ASSUME CS:CODE, DS:DATA
DATA SEGMENT
        ORG 0100H
NUMS    DB 05H,12H,27H,30H,44H,59H,62H,7EH,81H,9AH  ; ten numbers (sample)
        ORG 010CH
ODDC    DB ?            ; DS:010CH  count of odd numbers
EVENC   DB ?            ; DS:010DH  count of even numbers
DATA ENDS
CODE SEGMENT
START:  MOV AX, DATA
        MOV DS, AX      ; DS = data segment
        MOV SI, 0100H   ; SI -> first number
        MOV CX, 10      ; ten numbers
        MOV BL, 00H     ; odd count = 0
        MOV BH, 00H     ; even count = 0
NEXT:   MOV AL, [SI]    ; AL = current number
        TEST AL, 01H    ; LSB = 1 ?  (ZF = 1 if LSB = 0)
        JNZ ODD1        ; LSB = 1 -> odd
        INC BH          ; LSB = 0 -> even count + 1
        JMP SKIP
ODD1:   INC BL          ; odd count + 1
SKIP:   INC SI          ; next number
        LOOP NEXT       ; CX = CX - 1, repeat until CX = 0
        MOV ODDC, BL    ; [010CH] = odd count
        MOV EVENC, BH   ; [010DH] = even count
        MOV AH, 4CH
        INT 21H         ; return to DOS
CODE ENDS
END START
```
Result for the sample data: odd = 05H, 27H, 59H, 81H → **[010CH] = 04H**; even = 12H, 30H, 44H, 62H, 7EH, 9AH → **[010DH] = 06H**.
**End**

#### Q D3-TEST-B4 | marks 8 | origin: SUMMER-2026-07 B4 | role: test
With the help of a suitable diagram explain the working of destination-initiated strobe for asynchronous data transfer. Compare and contrast this method with the destination-initiated asynchronous data transfer using handshaking method.
**Answer**
**Destination-initiated strobe** — one control line (strobe) from destination to source. [src: Mano §11-3, Fig. 11-4]
[[fig:d3t-strobe|Destination-initiated strobe: (a) block diagram (b) timing diagram]]
1. The destination unit activates the strobe pulse, informing the source to provide the data.
2. The source responds by placing the requested binary information on the data bus.
3. The data must be valid and remain on the bus long enough for the destination to accept it; the falling edge of the strobe can trigger the destination register.
4. The destination disables the strobe; the source removes the data after a predetermined time.
Example: a memory-read signal from the CPU (destination) to memory (source). [src: Mano §11-3]

**Destination-initiated handshake** — two control lines: *ready for data* (destination → source) and *data valid* (source → destination). [src: Mano §11-3, Fig. 11-6]
[[fig:d3t-handshake|Destination-initiated transfer using handshaking]]
1. Destination: ready to accept data → enables *ready for data*.
2. Source: places data on the bus → enables *data valid*.
3. Destination: accepts data from the bus → disables *ready for data*.
4. Source: disables *data valid*, invalidates data on the bus (initial state).

| | Strobe (destination-initiated) | Handshake (destination-initiated) |
|---|---|---|
| Control lines | one (strobe) | two (ready for data, data valid) |
| Reply | none: the destination has no way of knowing whether the source actually placed the data on the bus | each signal is answered: the source replies with *data valid* |
| Timing | fixed: data must stay valid for an assumed time | each unit responds at its own rate; rate set by the slower unit |
| Reliability | low: a faulty unit goes unnoticed | high: transfer completes only with both units taking part; a **timeout** detects a faulty unit |
| Hardware | simpler | one more line and control logic |
| Common | both are asynchronous, both started by the destination, both move data on the same data bus | |
[src: Mano §11-3 Handshaking]
**End**

### Section C

#### Q D3-TEST-C1 | marks 8 | origin: SUMMER-2026-07 C1 (= Mano 5-5; 10 → 8 marks) | role: test
Explain why each of the following microoperations. Can they be executed during a single clock pulse in a basic computer system. If yes, then specify a sequence of microoperations that will perform the operation. If no, then explain why not with the help of a timing diagram.
a. IR ← M[PC]  b. AC ← AC + TR  c. DR ← DR + AC (AC does not change)
**Answer**
**None of the three can be done in one clock pulse** in the basic computer (Fig. 5-4). [src: Mano 5-5; Mano §5-2]
[[fig:d3t-bus-basic|Basic computer registers on the common bus (Mano Fig. 5-4)]]

| | Why not | Sequence |
|---|---|---|
| a. IR ← M[PC] | memory address inputs are connected only to AR ("AR must always be used to specify a memory address") | t₁: AR ← PC (S = 010, LD AR) · t₂: IR ← M[AR] (S = 111, read, LD IR) |
| b. AC ← AC + TR | the adder and logic circuit takes inputs only from AC and DR (and INPR); TR cannot reach the adder | t₁: DR ← TR (S = 110, LD DR) · t₂: AC ← AC + DR, E ← Cout |
| c. DR ← DR + AC, AC unchanged | the adder output goes only into AC, never into DR | t₁: AC ← AC + DR, DR ← AC (bus S = 100 carries the old AC to DR) · t₂: AC ← DR, DR ← AC (swap: DR = sum, AC = old AC) |
[src: Mano §5-2 Common Bus System ("DR ← AC and AC ← DR can be executed at the same time"); Mano §5-5 fetch T0, T1]

Check of c with AC = A, DR = D: after t₁ AC = A + D, DR = A; after t₂ AC = A, DR = A + D. ✓

Timing diagram (each transfer happens at the rising clock edge that ends its timing signal): [src: Mano §5-4 Fig. 5-7 style]
```
Clock   _|‾|_|‾|_|‾|_
T0/t1   ‾‾‾‾|_______        a: AR ← PC        b: DR ← TR        c: AC ← AC+DR, DR ← AC
T1/t2   ____|‾‾‾|___        a: IR ← M[AR]     b: AC ← AC+DR     c: AC ← DR, DR ← AC
            ↑   ↑
     1st edge   2nd edge  → result available only after the 2nd edge (two clock pulses)
```
**End**

#### Q D3-TEST-C2 | marks 8 | origin: substitute — Mano 5-23 (flip-flop R) + Mano §5-10 Fig. 5-17 (flip-flop IEN); not in any paper or assignment | role: test
In the basic computer the interrupt flip-flop R and the interrupt-enable flip-flop IEN change only by the following statements (p = D₇IT₃, Bᵢ = bit i of IR):

T₀′T₁′T₂′(IEN)(FGI + FGO): R ← 1  RT₂: R ← 0
pB₇: IEN ← 1 (ION)  pB₆: IEN ← 0 (IOF)  RT₂: IEN ← 0

Otherwise R and IEN must not change. Draw the logic diagram showing the gates that form the control functions and the inputs of R and IEN. Use JK flip-flops and minimize the number of gates.
**Answer**
**Step 1 — JK excitation table** (Mano Table 1-3): [src: Mano §1-6 Table 1-3]

| Q(t) | Q(t+1) | J | K |
|---|---|---|---|
| 0 | 0 | 0 | × |
| 0 | 1 | 1 | × |
| 1 | 0 | × | 1 |
| 1 | 1 | × | 0 |

So: set (→ 1 from either state) needs J = 1, K = 0; clear (→ 0) needs J = 0, K = 1; no change needs J = K = 0. [src: Mano Table 1-3]

**Step 2 — table of conditions** [src: method of ETE-2026-11 C1 solution; Mano §5-10 Control of Single Flip-flops]

| Flip-flop | Condition | Operation | Needed | J | K |
|---|---|---|---|---|---|
| R | T₀′T₁′T₂′·IEN·(FGI + FGO) | R ← 1 | set | 1 | 0 |
| R | RT₂ | R ← 0 | clear | 0 | 1 |
| R | none | — | hold | 0 | 0 |
| IEN | pB₇ | IEN ← 1 | set | 1 | 0 |
| IEN | pB₆ | IEN ← 0 | clear | 0 | 1 |
| IEN | RT₂ | IEN ← 0 | clear | 0 | 1 |
| IEN | none | — | hold | 0 | 0 |

**Step 3 — collect the 1s:**
- R: **J_R = T₀′T₁′T₂′·IEN·(FGI + FGO)** **K_R = RT₂**
- IEN: **J_IEN = pB₇** **K_IEN = pB₆ + RT₂**, with p = D₇IT₃ [src: Mano §5-10 Fig. 5-17]

The set and clear conditions never occur together (R's set needs T₂′, its clear needs T₂; p needs T₃, RT₂ needs T₂; B₇ and B₆ are never both 1 in one I/O instruction), so J = K = 1 never arises.

**Step 4 — minimize and share gates:**
- T₀′T₁′T₂′ = (T₀ + T₁ + T₂)′ → **one 3-input NOR** instead of three inverters.
- **RT₂ is formed once** and feeds both K_R and the OR gate of K_IEN.
- p = D₇IT₃ formed once and shared by J_IEN and K_IEN.
- Gates: NOR3 (T₀, T₁, T₂), OR2 (FGI, FGO), AND3 → J_R; AND2 (R, T₂) → K_R; AND3 (D₇, I, T₃) = p; AND2 (p, B₇) → J_IEN; AND2 (p, B₆); OR2 → K_IEN. Total **5 AND + 1 NOR + 2 OR**.
(Note: from the excitation table, a 0 → 0 transition has K = ×, so K_R = T₂ alone would also work; but RT₂ is needed for IEN anyway, so it costs no extra gate.)

[[fig:d3t-c2-gates|Control gates for flip-flops R and IEN (JK)]]
**End**

### Section D

#### Q D3-TEST-D1 | marks 12 | origin: SUMMER-2026-07 D1 (= deck U6 part3 Q1, pp.26–30) | role: test
Design an interface between 8086 CPU and two 4K × 8 EPROMs and two 4K × 8 RAM chips with 8086. Select suitable maps and ensure starting address of EPROM is FFFFFH.
**Answer**
Assumption: "starting address FFFFFH" is read as the EPROM block ending at FFFFFH, so that the reset address FFFF0H (CS = FFFFH, IP = 0000H) lies in the EPROM. [src: chat-pack §1a; U6 part3 deck p.28]

**1. Banks and chip size.** 8086 data bus = 16 bits: **even bank** on D0–D7, selected by **A0 = 0**; **odd bank** on D8–D15, selected by **BHE̅ = 0**. So each memory type needs one chip per bank: EPROM pair and RAM pair, 8 KB each. [src: U6 part3 deck p.29 BHE̅/A0 table]

| BHE̅ | A0 | Indication |
|---|---|---|
| 0 | 0 | whole word (2 bytes) |
| 0 | 1 | upper byte from/to odd address |
| 1 | 0 | lower byte from/to even address |
| 1 | 1 | none |

4K = 2¹² → **12 address lines per chip: A1–A12** (A0 is used for bank select). [src: U6 part3 deck p.30 "A1–A12"]

**2. Memory map** (EPROM at the top, holds FFFF0H; RAM directly below; A13 separates them; A19–A14 all 1 for both). [src: U6 part3 deck p.28]

| Address | A19 A18 A17 A16 A15 A14 | A13 | A12 … A1 A0 | |
|---|---|---|---|---|
| FFFFFH | 1 1 1 1 1 1 | 1 | 1 … 1 1 | EPROM pair end |
| FE000H | 1 1 1 1 1 1 | 1 | 0 … 0 0 | EPROM pair start |
| FDFFFH | 1 1 1 1 1 1 | 0 | 1 … 1 1 | RAM pair end |
| FC000H | 1 1 1 1 1 1 | 0 | 0 … 0 0 | RAM pair start |

| Chip | Bank | Addresses |
|---|---|---|
| EPROM-even (CS̅2) | D0–D7 | FE000H, FE002H, … FFFFEH |
| EPROM-odd (CS̅1) | D8–D15 | FE001H, FE003H, … FFFFFH |
| RAM-even (CS̅4) | D0–D7 | FC000H, FC002H, … FDFFEH |
| RAM-odd (CS̅3) | D8–D15 | FC001H, FC003H, … FDFFFH |

[[fig:d3t-mem-map|Address map (deck p.28)]]

**3. Decoding with 74138.** [src: U6 part3 deck pp.29–30]
- Enable: A19–A14 → **7430 (8-input NAND)**; its output (0 when all are 1) → E̅1 and E̅2, and through an inverter → E3.
- Select inputs: **A = BHE̅, B = A0, C = A13**.

| A13 (C) | A0 (B) | BHE̅ (A) | Output | Selection |
|---|---|---|---|---|
| 0 | 0 | 0 | O0 | word on D0–D15, even and odd RAM |
| 0 | 0 | 1 | O1 | byte on D0–D7, even RAM only |
| 0 | 1 | 0 | O2 | byte on D8–D15, odd RAM only |
| 1 | 0 | 0 | O4 | word on D0–D15, even and odd EPROM |
| 1 | 0 | 1 | O5 | byte on D0–D7, even EPROM only |
| 1 | 1 | 0 | O6 | byte on D8–D15, odd EPROM only |

[[fig:d3t-decoder-table|74138 decoder, enable and selection table (deck p.29)]]

**4. Chip selects** (outputs active low; an AND gate on two active-low outputs gives 0 if either is 0): [src: U6 part3 deck p.30]
- **CS̅1 (EPROM odd) = O4 · O6**  **CS̅2 (EPROM even) = O4 · O5**
- **CS̅3 (RAM odd) = O0 · O2**   **CS̅4 (RAM even) = O0 · O1**

**5. Control and data connections.** [src: U6 part3 deck pp.26, 30]
- A1–A12 → address pins A0–A11 of all four chips.
- EPROMs: OE̅ ← MRD̅. RAMs: RD̅ ← MRD̅, WR̅ ← MWR̅. (MRD̅ = 0 when M/IO̅ = 1 and RD̅ = 0; MWR̅ = 0 when M/IO̅ = 1 and WR̅ = 0.)
- Odd chips (CS̅1, CS̅3) on D8–D15; even chips (CS̅2, CS̅4) on D0–D7.
- AD0–AD15 are multiplexed: the address is latched by 8282 latches strobed by ALE; data pass through 8286 transceivers (DT/R̅, DEN̅). [src: chat-pack §1a step 6]

**6. Final diagram**
[[fig:d3t-mem-final|Interface of two 4K × 8 EPROMs and two 4K × 8 RAMs with 8086 (deck p.30)]]
```
 A19..A14 ─► 7430 NAND ─┬─► E̅1, E̅2          74138                       ┌ EPROM 4K×8 ODD ┐  ┌ EPROM 4K×8 EVEN ┐
                        └─►|>o─► E3     BHE̅ ─► A     O0 O1 O2 O4 O5 O6   │CS̅1=O4·O6       │  │CS̅2=O4·O5        │
                                       A0  ─► B                          │A0–A11 ◄ A1–A12 │  │A0–A11 ◄ A1–A12  │
                                       A13 ─► C                          │OE̅ ◄ MRD̅        │  │OE̅ ◄ MRD̅         │
                                                                         └── D8–D15 ──────┘  └── D0–D7 ────────┘
                                                                         ┌ RAM 4K×8 ODD ──┐  ┌ RAM 4K×8 EVEN ──┐
                                                                         │CS̅3=O0·O2       │  │CS̅4=O0·O1        │
                                                                         │A0–A11 ◄ A1–A12 │  │A0–A11 ◄ A1–A12  │
                                                                         │RD̅◄MRD̅ WR̅◄MWR̅  │  │RD̅◄MRD̅ WR̅◄MWR̅   │
                                                                         └── D8–D15 ──────┘  └── D0–D7 ────────┘
```
(Gate alternative, if the RAM must start at 00000H: EPROM FE000H–FFFFFH with block select C = NAND(A13 … A19); RAM 00000H–01FFFH with C′ = OR(A13 … A19); CS̅ = C + A0 / C + BHE̅ for EPROM even / odd, C′ + A0 / C′ + BHE̅ for RAM even / odd.) [src: chat-pack §1a 4K row]
**End**
