# D2-T9 Memory chips and memory maps

## Definitions
- **Memory chip size "words × bits"** — e.g. 128 × 8 = 128 words of 8 bits (one byte) each. A 128 × 8 chip "requires a 7-bit address and an 8-bit bidirectional data bus". [src: Mano §12-2, Fig. 12-2]
- **Address lines of a chip** — k address lines select one of 2ᵏ words: lines = log₂(words). 128 = 2⁷ → 7 lines; 512 = 2⁹ → 9 lines; 1M = 2²⁰ → 20 lines. Data lines = bits per word. [src: Mano §12-2 ("The nine address lines in the ROM chip specify any one of the 512 bytes"); Mano 2-19]
- **Chip select (CS) inputs** — control inputs that enable the chip "only when it is selected by the microprocessor". Mano's RAM chip works only when **CS1 = 1 and CS2̅ = 0**; otherwise, or if neither RD nor WR is enabled, the memory is inhibited and its data bus is in the **high-impedance** state. [src: Mano §12-2, Fig. 12-2(b) function table]

| CS1 | CS2̅ | RD | WR | Memory function | State of data bus |
|---|---|---|---|---|---|
| 0 | 0 | × | × | Inhibit | High-impedance |
| 0 | 1 | × | × | Inhibit | High-impedance |
| 1 | 0 | 0 | 0 | Inhibit | High-impedance |
| 1 | 0 | 0 | 1 | Write | Input data to RAM |
| 1 | 0 | 1 | × | Read | Output data from RAM |
| 1 | 1 | × | × | Inhibit | High-impedance |

- **ROM chip** — organized like the RAM chip but read-only, so its data bus is output only and there is no RD/WR input; Mano's ROM is 512 × 8 (9 address lines, CS1, CS2̅). [src: Mano §12-2, Fig. 12-3]
- **Memory address map** — "a pictorial representation of assigned address space for each chip in the system": a table with Component | Hexadecimal address | Address bus lines, where **x** marks the lines connected to the chip's own address inputs. [src: Mano §12-2 "Memory Address Map", Table 12-1]
- **Low lines / high lines** — "The low-order lines in the address bus select the byte within the chips and other lines in the address bus select a particular chip through its chip select inputs." [src: Mano §12-2 "Memory Connection to CPU"]

Mano Table 12-1 (512 bytes RAM from four 128 × 8 chips + 512 bytes ROM from one 512 × 8 chip; bus lines numbered 1 = LSB): [src: Mano Table 12-1]

| Component | Hex address | 10 | 9 | 8 | 7 6 5 4 3 2 1 |
|---|---|---|---|---|---|
| RAM 1 | 0000–007F | 0 | 0 | 0 | x x x x x x x |
| RAM 2 | 0080–00FF | 0 | 0 | 1 | x x x x x x x |
| RAM 3 | 0100–017F | 0 | 1 | 0 | x x x x x x x |
| RAM 4 | 0180–01FF | 0 | 1 | 1 | x x x x x x x |
| ROM | 0200–03FF | 1 | x | x | x x x x x x x |

## Method
1. **Number of chips** = (total words ÷ chip words) × (total bits per word ÷ chip bits per word). [src: Mano 12-1(a), Mano 2-21]
2. **Lines inside a chip** = log₂(chip words); these are the **lowest** bus lines and go to **every** chip in parallel. [src: Mano §12-2, Table 12-1 "The x's are always assigned to the low-order bus lines"]
3. **Lines to tell chips apart** = log₂(number of chips in the block) → they drive an **n × 2ⁿ decoder** whose outputs go to the chips' CS inputs. [src: Mano §12-2, Fig. 12-4 (lines 8, 9 → 2 × 4 decoder → CS1 of each RAM)]
4. **One more high line (or the given high bits) selects RAM vs ROM (vs interface)**. [src: Mano §12-2 ("we choose line 10 for this purpose"); Mano 12-5]
5. **Write the map table**: each row = one chip; fixed bits for the select lines, x's for the inside lines; **start address = all x = 0, end = all x = 1**, converted to hex in groups of four lines. [src: Mano §12-2, Table 12-1 text]
6. Lines not used by the map are **assumed 0** (Mano: "the other 6 are not used in this example and are assumed to be zero"). Leaving lines out of the decoding is **partial decoding** (each chip then answers at more than one address); using every remaining line is **absolute (full) decoding**. [src: Mano §12-2 Table 12-1 note; the two terms are standard names, not printed in the deck]

## DE bridge
A memory chip is the DE RAM/ROM: n address lines → 2ⁿ words, data out through tri-state buffers (high-Z when not selected). Choosing a chip is a DE **decoder**: the high address lines are the decoder inputs and each decoder output is one chip's chip select.

## Figures needed
- fig-ram-chip: DRAW Mano Fig. 12-2(a): box "128 × 8 RAM"; inputs on the left, top to bottom: "Chip select 1" (CS1), "Chip select 2" (CS2̅, bubble), "Read" (RD), "Write" (WR), "7-bit address" (AD 7, bus slash 7); on the right a two-headed arrow "8-bit data bus". Below it the function table above.
- fig-rom-chip: DRAW Mano Fig. 12-3: box "512 × 8 ROM"; inputs CS1, CS2̅ (bubble), "9-bit address" (AD 9); output arrow "8-bit data bus" (one direction, out).
- fig-mano-12-4: DRAW Mano Fig. 12-4 (CPU with 512 B RAM + 512 B ROM): CPU block with address bus lines 1–10, RD, WR, data bus. 2 × 4 decoder: inputs lines 8 and 9, outputs 0–3 → CS1 of RAM 1 … RAM 4. Line 10 → CS2̅ of all four RAMs (RAM selected when line 10 = 0). Lines 1–7 → AD7 of every RAM. RD, WR → every RAM. Every RAM's data pins ↔ data bus (two-way). ROM 512 × 8: lines 1–9 → AD9, line 10 → CS1, RD → the other chip select (enabled only during read); data → data bus (one way).

## Questions

#### Q D2-T9-01 | marks 4 | origin: Mano 12-1 | role: teach
a. How many 128 × 8 RAM chips are needed to provide a memory capacity of 2048 bytes?
b. How many lines of the address bus must be used to access 2048 bytes of memory? How many of these lines will be common to all chips?
c. How many lines must be decoded for chip select? Specify the size of the decoders.
**Answer**
a. Number of chips:
$$\frac{2048}{128}$$
= **16 chips**.
b. 2048 = 2¹¹ → **11 address lines**. One chip has 128 = 2⁷ words → **7 lines (A₀–A₆) common to all 16 chips**.
c. Lines decoded = 11 − 7 = **4 lines (A₇–A₁₀)**; 2⁴ = 16 outputs, one per chip → **one 4 × 16 decoder**; each output drives the CS of one chip.
**End**

#### Q D2-T9-02 | marks 3 | origin: ETE-2026-05 A5 (= MAKEUP-2026-06 A2 = SPL Q7) | role: opener
A computer uses RAM chips of 128 × 8 capacity. ______ chips are needed, to provide a memory capacity of 2048 bytes?
**Answer**
(2048 × 8 bits) ÷ (128 × 8 bits):
$$\frac{2048}{128}$$
= **16 chips.**
**End**

#### Q D2-T9-03 | marks 2 | origin: SPL Q6 | role: test
For a 1MB × 16 RAM, how many address lines & data lines are required?
**Answer**
1M words = 2²⁰ → **20 address lines**; 16 bits per word → **16 data lines**. (Read "1MB × 16" as 1M words × 16 bits.)
**End**

#### Q D2-T9-04 | marks 2 | origin: Mano 2-21 | role: test
How many 128 × 8 memory chips are needed to provide a memory capacity of 4096 × 16?
**Answer**
Words: 4096 ÷ 128 = 32 rows of chips. Width: 16 ÷ 8 = 2 chips side by side per row.
Chips = 32 × 2 = **64 chips**.
**End**

#### Q D2-T9-05 | marks 5 | origin: Mano 12-2 | role: test
A computer uses RAM chips of 1024 × 1 capacity.
a. How many chips are needed, and how should their address lines be connected to provide a memory capacity of 1024 bytes?
b. How many chips are needed to provide a memory capacity of 16K bytes? Explain in words how the chips are to be connected to the address bus.
**Answer**
a. A byte is 8 bits and one chip gives 1 bit of each word → **8 chips**. All **10 address lines** (1024 = 2¹⁰) go to **all 8 chips in parallel**; chip i gives data bit i; the 8 chip selects are tied together (one row of 8 chips = 1024 × 8).
b. 16K × 8 ÷ (1024 × 1) = 16 × 8 = **128 chips**, as **16 rows of 8 chips**. 16K = 2¹⁴ → 14 address lines. The **low 10 lines (A₀–A₉)** go to every chip; the **high 4 lines (A₁₀–A₁₃)** go to a **4 × 16 decoder**; decoder output j drives the chip selects of the 8 chips of row j.
**End**

#### Q D2-T9-06 | marks 3 | origin: Mano 12-3 | role: test
A ROM chip of 1024 × 8 bits has four select inputs and operates from a 5-volt power supply. How many pins are needed for the IC package? Draw a block diagram and label all input and output terminals in the ROM.
**Answer**
Address 1024 = 2¹⁰ → 10 pins; data 8 pins; chip select 4 pins; power 2 pins (+5 V, ground).
Pins = 10 + 8 + 4 + 2 = **24 pins**.
Block diagram: box "1024 × 8 ROM"; inputs A₀–A₉ (10), CS1, CS2, CS3, CS4; outputs D₀–D₇ (8); pins Vcc (+5 V) and GND.
**End**

#### Q D2-T9-07 | marks 8 | origin: Mano 12-4 | role: test
Extend the memory system of Fig. 12-4 to 4096 bytes of RAM and 4096 bytes of ROM. List the memory-address map and indicate what size decoders are needed.
**Answer**
Chips: RAM 4096 ÷ 128 = **32 chips** (128 × 8); ROM 4096 ÷ 512 = **8 chips** (512 × 8).
Total 8192 bytes = 2¹³ → bus lines 1–13. Line 13 = 0 → RAM, 1 → ROM.
RAM: lines 1–7 inside each chip; lines 8–12 (5 lines) pick 1 of 32 → **5 × 32 decoder**.
ROM: lines 1–9 inside each chip; lines 10–12 (3 lines) pick 1 of 8 → **3 × 8 decoder**.

| Component | Hex address | Bus lines 13 … 1 |
|---|---|---|
| RAM 1 | 0000–007F | 0 0000 0xxx xxxx |
| RAM 2 | 0080–00FF | 0 0000 1xxx xxxx |
| … | … | lines 12–8 count 00000 → 11111 |
| RAM 32 | 0F80–0FFF | 0 1111 1xxx xxxx |
| ROM 1 | 1000–11FF | 1 000x xxxx xxxx |
| ROM 2 | 1200–13FF | 1 001x xxxx xxxx |
| … | … | lines 12–10 count 000 → 111 |
| ROM 8 | 1E00–1FFF | 1 111x xxxx xxxx |

Connections: 5 × 32 decoder outputs → CS1 of RAM 1–32, line 13 → CS2̅ of every RAM (RAM only when line 13 = 0); RD, WR → every RAM. 3 × 8 decoder (enabled by line 13 = 1) outputs → CS1 of ROM 1–8, RD → the other select of every ROM. Decoders needed: **one 5 × 32 (RAM) and one 3 × 8 (ROM)**.
**End**

#### Q D2-T9-08 | marks 10 | origin: A3 Q8 (= Mano 12-5) | role: test
A computer employs RAM chips of 256 × 8 and ROM chips of 1024 × 8. The computer system needs 2K bytes of RAM, 4K bytes of ROM, and four interface units, each with four registers. A memory-mapped I/O configuration is used. The two highest-order bits of the address bus are assigned 00 for RAM, 01 for ROM, and 10 for interface registers.
a. How many RAM and ROM chips are needed?
b. Draw a memory-address map for the system.
c. Give the address range in hexadecimal for RAM, ROM, and interface.
**Answer**
a. RAM: 2048 ÷ 256 = **8 chips**; ROM: 4096 ÷ 1024 = **4 chips**; interface registers 4 × 4 = 16.
Address bus = 16 lines (Mano §12-2: "there are 16 lines in the address bus"); lines 16, 15 = the two highest-order bits.
- RAM: 256 = 2⁸ → lines 1–8 inside a chip; lines 9–11 → 3 × 8 decoder (8 chips).
- ROM: 1024 = 2¹⁰ → lines 1–10 inside a chip; lines 11–12 → 2 × 4 decoder (4 chips).
- Interface: lines 1–2 = register select (RS1 RS0, 4 registers); lines 3–4 → 2 × 4 decoder (4 units).
- Unused lines = 0.

b. Memory-address map:

| Component | Hex address | Bus lines 16 … 1 |
|---|---|---|
| RAM 1 | 0000–00FF | 0000 0000 xxxx xxxx |
| RAM 2 | 0100–01FF | 0000 0001 xxxx xxxx |
| … | … | lines 11–9 count 000 → 111 |
| RAM 8 | 0700–07FF | 0000 0111 xxxx xxxx |
| ROM 1 | 4000–43FF | 0100 00xx xxxx xxxx |
| ROM 2 | 4400–47FF | 0100 01xx xxxx xxxx |
| ROM 3 | 4800–4BFF | 0100 10xx xxxx xxxx |
| ROM 4 | 4C00–4FFF | 0100 11xx xxxx xxxx |
| Interface 1 | 8000–8003 | 1000 0000 0000 00xx |
| Interface 2 | 8004–8007 | 1000 0000 0000 01xx |
| Interface 3 | 8008–800B | 1000 0000 0000 10xx |
| Interface 4 | 800C–800F | 1000 0000 0000 11xx |

c. **RAM 0000–07FF, ROM 4000–4FFF, Interface 8000–800F.**
(If the bus is taken as the minimum 14 lines, the two top bits are lines 14, 13 and the ranges become RAM 0000–07FF, ROM 1000–1FFF, interface 2000–200F — state the bus width you assume.)
**End**

---

# D2-T10 8086 memory interfacing (Section D, 12 marks, every paper)

## Definitions
- **AD₁₅–AD₀** — multiplexed address/data pins: "Whenever ALE pin is high these pins carry address and when ALE pin is low these pins carry data"; with octal latches (74373) strobed by ALE they split into A₁₅–A₀ and D₁₅–D₀. [src: deck U6 part3 p.9]
- **A₁₉/S₆–A₁₆/S₃** — address bits A₁₉–A₁₆ while ALE = 1, status S₆–S₃ after; one more 74373 latch separates them. [src: deck U6 part3 p.10]
- **ALE** — Address Latch Enable: high while the AD and A/S pins carry an address. **DT/R̅** — data bus transmitting (1) or receiving (0); sets the direction of the data-bus buffers. **DEN̅** — data bus enable; 0 while data moves on the bus. [src: deck U6 part3 p.21–22]
- **RD̅, WR̅, M/IO̅** — RD̅ = 0: 8086 reads; WR̅ = 0: 8086 writes; M/IO̅ = 1 memory cycle, 0 I/O cycle. [src: deck U6 part3 p.19]

| M/IO̅ | RD̅ | WR̅ | Operation |
|---|---|---|---|
| 0 | 0 | 1 | I/O read |
| 0 | 1 | 0 | I/O write |
| 1 | 0 | 1 | Memory read |
| 1 | 1 | 0 | Memory write |

  [src: deck U6 part3 p.20]
- **MEMRD̅ / MEMWR̅ (MRD̅ / MWR̅)** — the memory read / write strobes the deck wires to the chips; from the table above: **MEMRD̅ = RD̅ + (M/IO̅)′, MEMWR̅ = WR̅ + (M/IO̅)′** (OR gate with an inverter on M/IO̅). [src: deck U6 part3 p.20 (table), p.26/p.30/p.33 (labels MRD̅, MWR̅, MEMRD̅, MEMWR̅); gate form checked by `work/verify_interfacing.py`]
- **Reset address FFFF0H** — on RESET, CS = FFFFH and IP = 0000H, so the 8086 "begin[s] executing instructions from the memory address FFFF0H". This location must be in **EPROM** (non-volatile), so the **EPROM goes at the top of memory**; the deck's questions say "Ensure that the address FFFF0H lie in the EPROM". [src: deck U6 part3 p.16, p.28, p.31]
- **RAM at 00000H** — the deck's Q2 asks "The RAM address must start at 00000H" (the interrupt vector table area). [src: deck U6 part3 p.31; ETE-2026-11 solution QD1 point 3]
- **Even and odd banks** — the 16-bit data bus is split: **even bank on D₀–D₇, selected by A₀ = 0; odd bank on D₈–D₁₅, selected by BHE̅ = 0**. So with ×8 chips, each memory type needs **one chip per bank** (a pair). [src: deck U6 part3 p.29 tables, p.30 (EVEN chips on D₇–D₀, ODD chips on D₈–D₁₅)]

| BHE̅ | A₀ | Indication |
|---|---|---|
| 0 | 0 | Whole word (2 bytes) |
| 0 | 1 | Upper byte from or to odd address |
| 1 | 0 | Lower byte from or to even address |
| 1 | 1 | None |

  [src: deck U6 part3 p.29]
- **74138** — 3-to-8 decoder, outputs O₀–O₇ active low; enabled only when E̅₁ = 0, E̅₂ = 0, E₃ = 1. **7430** — 8-input NAND (output 0 only when all inputs are 1). [src: deck U6 part3 p.26–27, p.29]
- **Absolute decoding** — every address line above the chip lines enters the select logic, so each byte has exactly one address. All deck solutions decode all remaining lines (A₁₄–A₁₉ in Q1, A₁₅–A₁₉ / A₁₆–A₁₉ in Q2). [src: deck U6 part3 p.26, p.33; term: see D2-T9 Method 6]

## Method
(The deck's procedure, pp. 26–33. Write every step.)
1. **Banks**: one chip of each type on the even bank (D₀–D₇, A₀) and one on the odd bank (D₈–D₁₅, BHE̅). Pair size = 2 × chip size. [src: deck p.29, p.30]
2. **Address lines per chip**: chip of 2ⁿ bytes → n lines, connected to bus **A₁ … Aₙ** (chip pin A₀ ← bus A₁), because A₀ is used for bank select. 4K → A₁–A₁₂; 8K → A₁–A₁₃; 16K → A₁–A₁₄; 32K → A₁–A₁₅. [src: deck p.30 ("A₁–A₁₂" to 4K chips), p.33 ("A₁–A₁₄" to 16K ROM, "A₁–A₁₅" to 32K RAM)]
3. **Memory map**: EPROM pair at the **top** ending at FFFFFH (contains FFFF0H); RAM pair from **00000H** (gate method) or directly below the EPROM (74138 method, deck Q1). Write the **address-bit table** A₁₉ … A₀ with start/end rows for each pair and the hex range per pair and per chip. [src: deck p.28, p.32]
4. **Decode the remaining high lines**:
   - **Gate method** (deck Q2): C = NAND(high lines of EPROM block) → 0 only when all are 1; C′ = OR(high lines of RAM block) → 0 only when all are 0. Then **CS̅ = block signal + bank signal** (OR gates; drawn as NAND with bubbled inputs): CS̅₁ (EPROM odd) = C + BHE̅, CS̅₂ (EPROM even) = C + A₀, CS̅₃ (RAM odd) = C′ + BHE̅, CS̅₄ (RAM even) = C′ + A₀. [src: deck p.33]
   - **Decoder method** (deck Q1): 74138 inputs (LSB → MSB) **BHE̅, A₀, block line** (the one line that separates EPROM from RAM); the other high lines into a **7430 NAND → E̅₁ and E̅₂, and through an inverter → E₃**. Outputs: O₀ = word in RAM, O₁ = even byte in RAM, O₂ = odd byte in RAM, O₄ = word in EPROM, O₅ = even byte in EPROM, O₆ = odd byte in EPROM. Chip selects: **CS̅₃ (RAM odd) = AND(O₀, O₂), CS̅₄ (RAM even) = AND(O₀, O₁), CS̅₁ (EPROM odd) = AND(O₄, O₆), CS̅₂ (EPROM even) = AND(O₄, O₅)** (AND of active-low signals = 0 if either is 0). [src: deck p.29 decoder table, p.30 final diagram]
5. **Control**: EPROM OE̅ ← MEMRD̅; RAM RD̅ ← MEMRD̅, WR̅ ← MEMWR̅. [src: deck p.26, p.30, p.33]
6. **Bus front end**: AD₀–AD₁₅, A₁₆–A₁₉, BHE̅ latched by ALE (3 latches, 8282/74373) → A₀–A₁₉, BHE̅; data through 2 transceivers (8286) controlled by DT/R̅ and DEN̅ → D₀–D₁₅. [src: deck p.9–10, p.21–22; ETE-2026-11 solution QD1 diagram]
7. **Draw the final diagram** with every label (chip name, size, bank, address lines, data lines, CS̅, OE̅/RD̅/WR̅). [src: deck p.30, p.33]

## DE bridge
The 74138 is the DE 3-to-8 decoder with enables (deck p.27 shows its AND-gate circuit and truth table). C = NAND of the high lines is the DE "all-ones detector", C′ = OR is the "all-zeros detector". Chip data pins are tri-state outputs; CS̅ = 1 puts a chip in high-Z, which is how many chips share D₀–D₁₅.

## Figures needed
- fig-74138: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-U6-8086-part3-pins-min-max-mode-memory-interfacing.pdf page 27 (whole page: 3-to-8 decoder circuit + truth table).
- fig-deck-q1-map: CROP same deck page 28 (whole page: address table FFFFFH/FE000H EPROM, FDFFFH/FC000H RAM).
- fig-deck-q1-table: CROP same deck page 29 (whole page: 74138 with BHE̅, A₀, A₁₃; 7430; BHE̅/A₀ table; decoder input table).
- fig-deck-q1-final: CROP same deck page 30 (whole page: final diagram, 4K EPROM/RAM with 74138).
- fig-deck-q2-map: CROP same deck page 32 (whole page: 16K/32K address table).
- fig-deck-q2-final: CROP same deck page 33 (whole page: C, C′ gates, CS̅₁–CS̅₄, final diagram).
- fig-n26-official: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/SOLUTION-ETE-ECE2108-2026-11.pdf page 6 (region from "Chip-select logic" down to the "Working" line: equations + diagram).
- fig-frontend: DRAW (left part of every Section-D diagram) 8086 CPU box (minimum mode, MN/MX̅ = +5 V) with pins AD₀–AD₁₅, A₁₆/S₃–A₁₉/S₆, BHE̅/S₇, ALE, M/IO̅, RD̅, WR̅, DT/R̅, DEN̅. AD₀–AD₁₅, A₁₆–A₁₉, BHE̅ → box "Latch 8282 × 3" (strobe STB ← ALE) → thick address bus "A₀–A₁₉, BHE̅" running right. AD₀–AD₁₅ ↔ box "Transceiver 8286 × 2" (T ← DT/R̅, OE̅ ← DEN̅) ↔ two thick data buses "D₀–D₇" and "D₈–D₁₅" running right. Small gate block: inverter on M/IO̅ → (M/IO̅)′; OR2(RD̅, (M/IO̅)′) → MEMRD̅; OR2(WR̅, (M/IO̅)′) → MEMWR̅; both run right as control lines.
- fig-n26: DRAW fig-frontend + decode block: NAND6(A₁₄, A₁₅, A₁₆, A₁₇, A₁₈, A₁₉) → C; OR6(A₁₄ … A₁₉) → C′; OR2(C, BHE̅) → CS̅₁; OR2(C, A₀) → CS̅₂; OR2(C′, BHE̅) → CS̅₃; OR2(C′, A₀) → CS̅₄. Four chip boxes in a row: [EPROM 8K × 8 (odd), CS̅₁, OE̅ ← MEMRD̅, address pins A₀–A₁₂ ← bus A₁–A₁₃, data D₀–D₇ of chip ↔ bus D₈–D₁₅]; [EPROM 8K × 8 (even), CS̅₂, OE̅ ← MEMRD̅, A₁–A₁₃, ↔ D₀–D₇]; [RAM 8K × 8 (odd), CS̅₃, RD̅ ← MEMRD̅, WR̅ ← MEMWR̅, A₁–A₁₃, ↔ D₈–D₁₅]; [RAM 8K × 8 (even), CS̅₄, RD̅ ← MEMRD̅, WR̅ ← MEMWR̅, A₁–A₁₃, ↔ D₀–D₇]. Arrow heads: EPROM data one way (out), RAM data two-way.
- fig-e25: DRAW fig-frontend + NAND5(A₁₅ … A₁₉) → C; OR4(A₁₆ … A₁₉) → C′; OR2(C, BHE̅) → CS̅₁; OR2(C, A₀) → CS̅₂; OR2(C′, BHE̅) → CS̅₃; OR2(C′, A₀) → CS̅₄. Chips: [16K × 8 EPROM (odd), CS̅₁, OE̅ ← MEMRD̅, A₀–A₁₃ ← bus A₁–A₁₄, ↔ D₈–D₁₅]; [16K × 8 EPROM (even), CS̅₂, OE̅ ← MEMRD̅, A₁–A₁₄, ↔ D₀–D₇]; [32K × 8 RAM (odd), CS̅₃, RD̅ ← MEMRD̅, WR̅ ← MEMWR̅, A₀–A₁₄ ← bus A₁–A₁₅, ↔ D₈–D₁₅]; [32K × 8 RAM (even), CS̅₄, RD̅ ← MEMRD̅, WR̅ ← MEMWR̅, A₁–A₁₅, ↔ D₀–D₇]. (Same layout as deck p.33.)
- fig-e26: DRAW fig-frontend + 7430 NAND with inputs A₁₅, A₁₆, A₁₇, A₁₈, A₁₉ and its 3 spare inputs tied to +5 V; output → E̅₁ and E̅₂ of a 74138, and through an inverter → E₃. 74138 inputs: A (LSB) ← BHE̅, B ← A₀, C (MSB) ← A₁₄. Outputs O₀ … O₇ (bubbles). AND2(O₄, O₆) → CS̅₁; AND2(O₄, O₅) → CS̅₂; AND2(O₀, O₂) → CS̅₃; AND2(O₀, O₁) → CS̅₄. O₃, O₇ unused. Chips: four 8K × 8 boxes as in fig-n26 (EPROM odd CS̅₁, EPROM even CS̅₂, RAM odd CS̅₃, RAM even CS̅₄; all on A₁–A₁₃; odd ↔ D₈–D₁₅, even ↔ D₀–D₇; EPROM OE̅ ← MEMRD̅; RAM RD̅ ← MEMRD̅, WR̅ ← MEMWR̅).
- fig-mk26: DRAW = deck p.30 (fig-deck-q1-final) with fig-frontend added: 7430 inputs A₁₄ … A₁₉ (2 spare inputs to +5 V) → E̅₁, E̅₂, inverter → E₃; 74138 A ← BHE̅, B ← A₀, C ← A₁₃; AND2(O₆, O₄) → CS̅₁ (EPROM odd); AND2(O₄, O₅) → CS̅₂ (EPROM even); AND2(O₂, O₀) → CS̅₃ (RAM odd); AND2(O₁, O₀) → CS̅₄ (RAM even); four 4K × 8 chips, chip A₀–A₁₁ ← bus A₁–A₁₂; odd ↔ D₈–D₁₅, even ↔ D₀–D₇; EPROM OE̅ ← MRD̅; RAM RD̅ ← MRD̅, WR̅ ← MWR̅.
- fig-q10: DRAW fig-frontend + NAND7(A₁₃ … A₁₉) → C (7430, 8th input to +5 V); OR7(A₁₃ … A₁₉) → C′; OR2(C, BHE̅) → CS̅₁; OR2(C, A₀) → CS̅₂; OR2(C′, BHE̅) → CS̅₃; OR2(C′, A₀) → CS̅₄; four 4K × 8 chips, chip A₀–A₁₁ ← bus A₁–A₁₂; EPROM odd (CS̅₁) and RAM odd (CS̅₃) ↔ D₈–D₁₅; EPROM even (CS̅₂) and RAM even (CS̅₄) ↔ D₀–D₇; EPROM OE̅ ← MEMRD̅; RAM RD̅ ← MEMRD̅, WR̅ ← MEMWR̅.

## Questions

#### Q D2-T10-01 | marks 12 | origin: ETE-2026-11 D1 | role: teach
Interface diagram: 8086 CPU with two 8K×8 EPROM and two 8K×8 RAM. Neat diagram, proper labels.
**Answer**
**1. Banks.** 8086 data bus = 16 bits → even bank (D₀–D₇, A₀ = 0) and odd bank (D₈–D₁₅, BHE̅ = 0). One EPROM and one RAM in each bank. Pair = 2 × 8K = 16 KB.

**2. Lines per chip.** 8K = 2¹³ → 13 lines → bus **A₁–A₁₃** (A₀ is the bank select). Remaining lines **A₁₄–A₁₉** select the pair.

**3. Memory map.** EPROM at the top (reset address FFFF0H must be in EPROM); RAM from 00000H.

| Address | A₁₉ A₁₈ A₁₇ A₁₆ A₁₅ A₁₄ | A₁₃ … A₁ A₀ | Block |
|---|---|---|---|
| FFFFFH | 1 1 1 1 1 1 | 1 … 1 1 | EPROM end |
| FC000H | 1 1 1 1 1 1 | 0 … 0 0 | EPROM start |
| 03FFFH | 0 0 0 0 0 0 | 1 … 1 1 | RAM end |
| 00000H | 0 0 0 0 0 0 | 0 … 0 0 | RAM start |

| Chip | A₁₉–A₁₄ | Bank select | Address range |
|---|---|---|---|
| EPROM (odd), CS̅₁ | 111111 | BHE̅ = 0 | FC001H–FFFFFH |
| EPROM (even), CS̅₂ | 111111 | A₀ = 0 | FC000H–FFFFEH |
| RAM (odd), CS̅₃ | 000000 | BHE̅ = 0 | 00001H–03FFFH |
| RAM (even), CS̅₄ | 000000 | A₀ = 0 | 00000H–03FFEH |

EPROM pair FC000H–FFFFFH (contains FFFF0H ✓); RAM pair 00000H–03FFFH.

**4. Chip-select logic** (active low, + = OR gate):
C = NAND(A₁₉, A₁₈, A₁₇, A₁₆, A₁₅, A₁₄) → 0 only for the EPROM block.
C′ = OR(A₁₉, A₁₈, A₁₇, A₁₆, A₁₅, A₁₄) → 0 only for the RAM block.
CS̅₁ = C + BHE̅  CS̅₂ = C + A₀  CS̅₃ = C′ + BHE̅  CS̅₄ = C′ + A₀

| BHE̅ | A₀ | Chips enabled |
|---|---|---|
| 0 | 0 | both chips of the pair (word on D₀–D₁₅) |
| 0 | 1 | odd chip only (byte on D₈–D₁₅) |
| 1 | 0 | even chip only (byte on D₀–D₇) |
| 1 | 1 | none |

**5. Control.** MEMRD̅ = RD̅ + (M/IO̅)′, MEMWR̅ = WR̅ + (M/IO̅)′. EPROM OE̅ ← MEMRD̅; RAM RD̅ ← MEMRD̅, WR̅ ← MEMWR̅.

**6. Bus.** AD₀–AD₁₅, A₁₆–A₁₉, BHE̅ latched by ALE (8282 × 3); data through 8286 × 2 (DT/R̅, DEN̅).

**7. Diagram.**
[[fig:fig-n26|8086 with two 8K × 8 EPROM and two 8K × 8 RAM (gate decoding)]]

Working: word access at an even address → A₀ = 0, BHE̅ = 0 → both chips of the pair are selected and 16 bits move at once; byte access → only the even (A₀ = 0) or odd (BHE̅ = 0) chip.
(The posted solution puts M/IO̅ inside the two block gates instead — ROM̅ = NAND(A₁₉ … A₁₄, M/IO̅), RAM̅ = OR(A₁₉ … A₁₄, (M/IO̅)′) — and wires plain RD̅/WR̅ to the chips; same map, equally correct.)
[[fig:fig-n26-official|Posted solution, ETE-2026-11 QD1]]
**End**

#### Q D2-T10-02 | marks 20 | origin: ETE-2025-05 D1 (= deck U6 part3 Q2, p.31–33) | role: test
Design an interface diagram showcasing interfacing between a CPU and two chips of 16K x 8 EPROM and two chips of 32K x 8 RAM. Select an appropriate memory map. Draw a neat diagram with proper labels. Assume that the CPU to has 20 address lines and multiplexed 16 data lines for interfacing. Ensure that the address 0xFFFF0 H must lie in EPROM.
**Answer**
**1. Banks.** 16-bit data bus → even bank D₀–D₇ (A₀ = 0), odd bank D₈–D₁₅ (BHE̅ = 0); one EPROM and one RAM per bank.
EPROM pair = 2 × 16K = 32 KB; RAM pair = 2 × 32K = 64 KB.

**2. Lines per chip.** EPROM 16K = 2¹⁴ → 14 lines → **A₁–A₁₄**; decode **A₁₅–A₁₉**.
RAM 32K = 2¹⁵ → 15 lines → **A₁–A₁₅**; decode **A₁₆–A₁₉**.

**3. Memory map.** EPROM at the top (FFFF0H = reset address must be in EPROM); RAM from 00000H.

| Address | A₁₉ A₁₈ A₁₇ A₁₆ A₁₅ | A₁₄ … A₀ | Block |
|---|---|---|---|
| FFFFFH | 1 1 1 1 1 | 1 … 1 | 32 KB EPROM end |
| F8000H | 1 1 1 1 1 | 0 … 0 | 32 KB EPROM start |

| Address | A₁₉ A₁₈ A₁₇ A₁₆ | A₁₅ … A₀ | Block |
|---|---|---|---|
| 0FFFFH | 0 0 0 0 | 1 … 1 | 64 KB RAM end |
| 00000H | 0 0 0 0 | 0 … 0 | 64 KB RAM start |

| Chip | Lines | Bank select | Address range |
|---|---|---|---|
| EPROM (odd), CS̅₁ | A₁–A₁₄ | BHE̅ = 0 | F8001H–FFFFFH |
| EPROM (even), CS̅₂ | A₁–A₁₄ | A₀ = 0 | F8000H–FFFFEH |
| RAM (odd), CS̅₃ | A₁–A₁₅ | BHE̅ = 0 | 00001H–0FFFFH |
| RAM (even), CS̅₄ | A₁–A₁₅ | A₀ = 0 | 00000H–0FFFEH |

FFFF0H lies in F8000H–FFFFFH ✓.

**4. Chip-select logic** (active low, + = OR gate):
C = NAND(A₁₅, A₁₆, A₁₇, A₁₈, A₁₉) → 0 only for F8000H–FFFFFH.
C′ = OR(A₁₆, A₁₇, A₁₈, A₁₉) → 0 only for 00000H–0FFFFH.
CS̅₁ = C + BHE̅  CS̅₂ = C + A₀  CS̅₃ = C′ + BHE̅  CS̅₄ = C′ + A₀

| BHE̅ | A₀ | Indication |
|---|---|---|
| 0 | 0 | whole word (2 bytes): both chips of the pair |
| 0 | 1 | upper byte, odd address (D₈–D₁₅) |
| 1 | 0 | lower byte, even address (D₀–D₇) |
| 1 | 1 | none |

**5. Control and bus.** MEMRD̅ = RD̅ + (M/IO̅)′, MEMWR̅ = WR̅ + (M/IO̅)′. EPROM OE̅ ← MEMRD̅; RAM RD̅ ← MEMRD̅, WR̅ ← MEMWR̅. Multiplexed AD₀–AD₁₅: address latched by ALE (8282 × 3, also A₁₆–A₁₉ and BHE̅); data through 8286 × 2 (DT/R̅, DEN̅).

**6. Diagram.**
[[fig:fig-e25|8086 with two 16K × 8 EPROM and two 32K × 8 RAM]]
[[fig:fig-deck-q2-final|Deck U6 part3 p.33 — the professor's solution]]
**End**

#### Q D2-T10-03 | marks 12 | origin: ETE-2026-05 D1 | role: test
Design an interface diagram showcasing interfacing between a CPU and two chips of 8K x 8 EPROM and two chips of 8K x 8 RAM. What do you think is the best method of implementing the interfacing using a decoder IC or using logic gates. Justify your choice. Draw a neat diagram with proper labels. Assume that the CPU to has 20 address lines and multiplexed 16 data lines for interfacing.
**Answer**
**Choice: decoder IC (74138).** Justification: one 74138 decodes BHE̅, A₀ and the block line together, so it gives the word / even-byte / odd-byte selects for both pairs at once; one 7430 does all the high-line decoding; fewer ICs than separate gates for every chip; spare outputs (O₃, O₇) and the enable inputs let more memory be added without redesign.

**1. Banks.** Even bank D₀–D₇ (A₀ = 0), odd bank D₈–D₁₅ (BHE̅ = 0); pair = 16 KB.

**2. Lines per chip.** 8K = 2¹³ → **A₁–A₁₃**. **A₁₄** separates EPROM (1) from RAM (0) → decoder input. **A₁₅–A₁₉** = 1 → 7430 enables the decoder.

**3. Memory map** (EPROM at the top so the reset address FFFF0H is in EPROM; RAM directly below, as in the deck's decoder design):

| Address | A₁₉ … A₁₅ | A₁₄ | A₁₃ … A₀ | Block |
|---|---|---|---|---|
| FFFFFH | 1 1 1 1 1 | 1 | 1 … 1 | EPROM end |
| FC000H | 1 1 1 1 1 | 1 | 0 … 0 | EPROM start |
| FBFFFH | 1 1 1 1 1 | 0 | 1 … 1 | RAM end |
| F8000H | 1 1 1 1 1 | 0 | 0 … 0 | RAM start |

| Chip | Address range |
|---|---|
| EPROM (odd), CS̅₁ | FC001H–FFFFFH |
| EPROM (even), CS̅₂ | FC000H–FFFFEH |
| RAM (odd), CS̅₃ | F8001H–FBFFFH |
| RAM (even), CS̅₄ | F8000H–FBFFEH |

**4. Decoder logic.** 7430 NAND(A₁₅ … A₁₉, spare inputs at +5 V) → E̅₁, E̅₂; inverter → E₃. 74138 inputs: A (LSB) ← BHE̅, B ← A₀, C ← A₁₄.

| A₁₄ | A₀ | BHE̅ | Output | Selection |
|---|---|---|---|---|
| 0 | 0 | 0 | O₀ | word in RAM (even and odd) |
| 0 | 0 | 1 | O₁ | only even address in RAM |
| 0 | 1 | 0 | O₂ | only odd address in RAM |
| 1 | 0 | 0 | O₄ | word in EPROM |
| 1 | 0 | 1 | O₅ | only even address in EPROM |
| 1 | 1 | 0 | O₆ | only odd address in EPROM |

CS̅₁ (EPROM odd) = AND(O₄, O₆); CS̅₂ (EPROM even) = AND(O₄, O₅); CS̅₃ (RAM odd) = AND(O₀, O₂); CS̅₄ (RAM even) = AND(O₀, O₁).

**5. Control and bus.** EPROM OE̅ ← MEMRD̅; RAM RD̅ ← MEMRD̅, WR̅ ← MEMWR̅ (MEMRD̅ = RD̅ + (M/IO̅)′, MEMWR̅ = WR̅ + (M/IO̅)′). Address latched by ALE (8282 × 3); data via 8286 × 2 (DT/R̅, DEN̅).

**6. Diagram.**
[[fig:fig-e26|8086 with two 8K × 8 EPROM and two 8K × 8 RAM (74138 decoding)]]
(Gate method for comparison: C = NAND(A₁₄ … A₁₉), C′ = OR(A₁₄ … A₁₉), CS̅ = block + bank — the design of D2-T10-01, which needs separate gates for each block.)
**End**

#### Q D2-T10-04 | marks 12 | origin: MAKEUP-2026-06 D1 (= deck U6 part3 Q1, p.26–30) | role: test
Design an interface diagram showcasing interfacing between a CPU and two chips of 4K x 8 EPROM and two chips of 4K x 8 RAM. What do you think is the best method of implementing the interfacing using a decoder IC or using logic gates. Justify your choice. Select an appropriate memory map. Draw a neat diagram with proper labels. Assume that the CPU to has 20 address lines and multiplexed 16 data lines for interfacing. Ensure that the address 0xFFFF0H must lie in EPROM.
**Answer**
**Choice: decoder IC (74138)** — the deck's method for this exact question. One 74138 + one 7430 give all four chip selects including word / byte selection; fewer ICs than gates per chip; spare outputs O₃, O₇ for expansion.

**1. Banks.** Even bank D₀–D₇ (A₀ = 0), odd bank D₈–D₁₅ (BHE̅ = 0). Pair = 2 × 4K = 8 KB.

**2. Lines per chip.** 4K = 2¹² → 12 lines → **A₁–A₁₂**. **A₁₃** separates EPROM (1) / RAM (0). **A₁₄–A₁₉** = 1 enable the decoder.

**3. Memory map** (deck p.28):

| Address | A₁₉ … A₁₄ | A₁₃ | A₁₂ … A₀ | Block |
|---|---|---|---|---|
| FFFFFH | 1 1 1 1 1 1 | 1 | 1 … 1 | EPROM 8K × 8 end |
| FE000H | 1 1 1 1 1 1 | 1 | 0 … 0 | EPROM start |
| FDFFFH | 1 1 1 1 1 1 | 0 | 1 … 1 | RAM 8K × 8 end |
| FC000H | 1 1 1 1 1 1 | 0 | 0 … 0 | RAM start |

| Chip | Address range |
|---|---|
| EPROM (odd), CS̅₁ | FE001H–FFFFFH |
| EPROM (even), CS̅₂ | FE000H–FFFFEH |
| RAM (odd), CS̅₃ | FC001H–FDFFFH |
| RAM (even), CS̅₄ | FC000H–FDFFEH |

FFFF0H lies in FE000H–FFFFFH ✓.

**4. Decoder logic.** 7430 NAND(A₁₄ … A₁₉, 2 spare inputs at +5 V) → E̅₁, E̅₂; inverter → E₃. 74138: A ← BHE̅, B ← A₀, C ← A₁₃.

| Decoder input C B A = A₁₃ A₀ BHE̅ | Output | Selection |
|---|---|---|
| 0 0 0 | O₀ | word on D₀–D₁₅, even and odd addresses in RAM |
| 0 0 1 | O₁ | byte on D₀–D₇, only even address in RAM |
| 0 1 0 | O₂ | byte on D₈–D₁₅, only odd address in RAM |
| 1 0 0 | O₄ | word on D₀–D₁₅, even and odd addresses in ROM |
| 1 0 1 | O₅ | byte on D₀–D₇, only even address in ROM |
| 1 1 0 | O₆ | byte on D₈–D₁₅, only odd address in ROM |

CS̅₁ (EPROM odd) = AND(O₆, O₄); CS̅₂ (EPROM even) = AND(O₄, O₅); CS̅₃ (RAM odd) = AND(O₂, O₀); CS̅₄ (RAM even) = AND(O₁, O₀).

**5. Control and bus.** EPROM OE̅ ← MRD̅; RAM RD̅ ← MRD̅, WR̅ ← MWR̅. Address latched by ALE (8282 × 3); data via 8286 × 2 (DT/R̅, DEN̅).

**6. Diagram.**
[[fig:fig-mk26|8086 with two 4K × 8 EPROM and two 4K × 8 RAM (74138 decoding)]]
[[fig:fig-deck-q1-final|Deck U6 part3 p.30 — the professor's final diagram]]
**End**

#### Q D2-T10-05 | marks 10 | origin: A3 Q9 | role: test
Design an interface diagram showcasing interfacing between a CPU and two chips of 16K x 8 EPROM and two chips of 32K x 8 RAM. Select an appropriate memory map. Draw a neat diagram with proper labels. Assume that the CPU to has 20 address lines and multiplexed 16 data lines for interfacing.
**Answer**
**1. Banks.** Even bank D₀–D₇ (A₀ = 0), odd bank D₈–D₁₅ (BHE̅ = 0). EPROM pair 32 KB, RAM pair 64 KB.

**2. Lines.** EPROM 16K = 2¹⁴ → A₁–A₁₄, decode A₁₅–A₁₉. RAM 32K = 2¹⁵ → A₁–A₁₅, decode A₁₆–A₁₉.

**3. Memory map.** EPROM at the top (the 8086 starts at FFFF0H after reset, so it must be EPROM); RAM from 00000H.

| Chip | High lines | Address range |
|---|---|---|
| EPROM (odd), CS̅₁ | A₁₉–A₁₅ = 11111, BHE̅ = 0 | F8001H–FFFFFH |
| EPROM (even), CS̅₂ | A₁₉–A₁₅ = 11111, A₀ = 0 | F8000H–FFFFEH |
| RAM (odd), CS̅₃ | A₁₉–A₁₆ = 0000, BHE̅ = 0 | 00001H–0FFFFH |
| RAM (even), CS̅₄ | A₁₉–A₁₆ = 0000, A₀ = 0 | 00000H–0FFFEH |

Pairs: EPROM F8000H–FFFFFH (32 KB), RAM 00000H–0FFFFH (64 KB).

**4. Logic.** C = NAND(A₁₅ … A₁₉); C′ = OR(A₁₆ … A₁₉).
CS̅₁ = C + BHE̅, CS̅₂ = C + A₀, CS̅₃ = C′ + BHE̅, CS̅₄ = C′ + A₀ (OR gates, active low).
BHE̅ A₀ = 00 word (both chips), 01 odd byte, 10 even byte, 11 none.

**5. Control and bus.** EPROM OE̅ ← MEMRD̅; RAM RD̅ ← MEMRD̅, WR̅ ← MEMWR̅. ALE latches (8282 × 3), 8286 × 2 transceivers (DT/R̅, DEN̅).

**6. Diagram.**
[[fig:fig-e25|8086 with two 16K × 8 EPROM and two 32K × 8 RAM]]
**End**

#### Q D2-T10-06 | marks 10 | origin: A3 Q10 | role: opener
Design an interface diagram showcasing interfacing between a CPU and two chips of 4K x 8 EPROM and two chips of 4K x 8 RAM. Select an appropriate memory map. Draw a neat diagram with proper labels. Assume that the CPU has 20 address lines and multiplexed 16 data lines for interfacing.
**Answer**
**1. Banks.** Even bank D₀–D₇ (A₀ = 0), odd bank D₈–D₁₅ (BHE̅ = 0). Pair = 8 KB.

**2. Lines.** 4K = 2¹² → **A₁–A₁₂** to every chip; decode **A₁₃–A₁₉**.

**3. Memory map.** EPROM at the top (reset address FFFF0H in EPROM); RAM from 00000H.

| Address | A₁₉ … A₁₃ | A₁₂ … A₀ | Block |
|---|---|---|---|
| FFFFFH | 1 1 1 1 1 1 1 | 1 … 1 | EPROM end |
| FE000H | 1 1 1 1 1 1 1 | 0 … 0 | EPROM start |
| 01FFFH | 0 0 0 0 0 0 0 | 1 … 1 | RAM end |
| 00000H | 0 0 0 0 0 0 0 | 0 … 0 | RAM start |

| Chip | Address range |
|---|---|
| EPROM (odd), CS̅₁ | FE001H–FFFFFH |
| EPROM (even), CS̅₂ | FE000H–FFFFEH |
| RAM (odd), CS̅₃ | 00001H–01FFFH |
| RAM (even), CS̅₄ | 00000H–01FFEH |

**4. Logic.** C = NAND(A₁₃ … A₁₉) (7430, 8th input at +5 V); C′ = OR(A₁₃ … A₁₉).
CS̅₁ = C + BHE̅, CS̅₂ = C + A₀, CS̅₃ = C′ + BHE̅, CS̅₄ = C′ + A₀ (OR gates, active low).
BHE̅ A₀ = 00 word (both chips), 01 odd byte, 10 even byte, 11 none.

**5. Control and bus.** EPROM OE̅ ← MEMRD̅; RAM RD̅ ← MEMRD̅, WR̅ ← MEMWR̅. ALE latches (8282 × 3), 8286 × 2 transceivers (DT/R̅, DEN̅).

**6. Diagram.**
[[fig:fig-q10|8086 with two 4K × 8 EPROM and two 4K × 8 RAM (gate decoding)]]
**End**
