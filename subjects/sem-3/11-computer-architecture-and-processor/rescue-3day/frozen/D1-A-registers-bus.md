# D1-T1 The trunk: what a computer is
## Definitions
- **Digital computer** — a digital system that performs various computational tasks; "digital" means the information is represented by variables that take a limited number of discrete values (in practice two: binary). [src: Mano §1-1]
- **Computer architecture** — concerned with the structure and behaviour of the computer as seen by the user: information formats, instruction set, techniques for addressing memory. Describes *what* the computer does; deals with functional behaviour; high-level design; comes first; also called instruction set architecture; comprises instruction sets, registers, data types, addressing modes. [src: Mano §1-1; deck unit1 p.5–6]
- **Computer organization** — concerned with the way the hardware components operate and are connected together to form the computer system. Describes *how* it does it; deals with structural relationship; low-level design; comes after the architecture; frequently called microarchitecture; consists of physical units such as circuit designs, peripherals, adders. [src: Mano §1-1; deck unit1 p.5–6]
- **Microarchitecture** — the organization that implements a given architecture (the deck: "Computer Organization is frequently called as micro architecture"). [src: deck unit1 p.6]
- **Microoperation** — an elementary operation performed on the data stored in registers (shift, load, clear, increment …), executed in one clock pulse. Four types: register transfer, arithmetic, logic, shift. [src: deck unit1 p.11, p.22; Mano §4-1]
- **Register transfer language (RTL)** — a symbolic notation used to describe the microoperation transfers among registers; a tool for describing the internal organization of digital computers and for design. [src: deck unit1 p.13; Mano §4-1]
- **Instruction (instruction code)** — a group of bits that instruct the computer to perform a specific operation; divided into an operation code (opcode) and an address/operand part. [src: Mano §5-1; deck unit2 p.8–9]
- **Program** — a sequence of (machine) instructions; instructions and needed data are stored in memory. [src: deck unit2 p.8; Mano §1-1]
- **Stored program concept** — the ability to store and execute instructions; the most important property of a general-purpose computer. [src: Mano §5-1]
- **Functional units** — a computer has 5 functionally independent main parts: input, memory, arithmetic & logic (ALU), output, control. Processor = ALU + control. [src: deck unit1 p.8–10]
- **Register** — a group of flip-flops, each holding one bit, with a common clock; bits numbered 0 (right) to n − 1 (left). [src: Mano §4-2]
- **Basic Computer** — Mano's model processor: memory 4096 × 16 (12-bit address, 16-bit word), registers below, one 16-bit common bus. [src: deck unit2 p.7; Mano §5-2]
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

  [src: Mano Table 5-1; deck unit2 p.13]
- **AR and PC are 12 bits** because 4096 = 2¹² words need a 12-bit address. [src: Mano §5-2; deck unit2 p.11]
- **SC** — 4-bit sequence counter; counts 0–15, decoded by a 4 × 16 decoder into timing signals T0–T15; can be incremented or cleared synchronously (e.g. D3T4: SC ← 0). [src: Mano §5-4; deck unit2 p.21–22]
- **E** — 1-bit flip-flop, extended AC bit: receives the end carry-out of an addition in AC. [src: Mano §5-2]
- **I** — 1-bit flip-flop that receives bit 15 of IR (the indirect bit: 0 direct, 1 indirect) at T2. [src: Mano §5-4, §5-5; deck unit2 p.9, p.24]
- **S** — start-stop flip-flop; HLT clears it and stops SC from counting. [src: Mano §5-5 (Table 5-3); deck unit2 p.26]
- **R** — interrupt flip-flop; set to 1 if IEN = 1 and FGI or FGO = 1 while not in T0, T1, T2. [src: Mano §5-7; deck unit2 p.36–37]
- **IEN** — 1-bit interrupt enable flip-flop; ION sets it (computer can be interrupted), IOF clears it (flags cannot interrupt). [src: Mano §5-7; deck unit2 p.31, p.35]
- **FGI** — 1-bit input flag (control flip-flop): set to 1 when new information is available in the input device (INPR), cleared to 0 when the computer accepts it. [src: Mano §5-7; deck unit2 p.31]
- **FGO** — 1-bit output flag: initially 1; cleared to 0 when the computer loads OUTR; set to 1 by the output device when it has finished printing. [src: Mano §5-7; deck unit2 p.31]
- The flags "are needed to synchronize the timing difference between I/O device and the computer". [src: deck unit2 p.31]
- Status flip-flops of the Basic Computer: I, S, E, R, IEN, FGI, FGO. [src: deck unit2 p.42]
- **Single-bus CPU registers** (notation of the past papers' control-sequence questions): **PC** — address of next instruction; **IR** — holds the fetched instruction; **MAR** — memory address register, its output drives the memory address lines (`R1out, MARin, Read`); **MDR** — memory data register, holds the word read from or written to memory, connects to both the bus and the memory data lines (`MDRinE`, `MDRout`); **Y** — holds one ALU operand while the other comes from the bus (`Yin`, `SelectY`); **Z** — holds the ALU result until it is placed on the bus (`Zin`, `Zout`); **TEMP** — temporary register for intermediate data. [src: chat-pack §1 B2, §7 make-up B2 (register list + signal names); TEMP role not shown in any source sequence — see report]
- **von Neumann architecture** — one memory for program and data, one shared bus; fetch and data access take turns (von Neumann bottleneck); features: stored-program concept, sequential execution, CPU + memory + I/O. **Harvard** — separate program and data memories and buses, so fetch and data access happen together. [src: chat-pack §6 Q6, SPL Q1; syllabus topic deck unit1 p.2]
- **CISC** (Mano): large number of instructions (100–250), some specialised and rarely used, many addressing modes (5–20), variable-length formats, instructions that manipulate operands in memory. **RISC** (Mano): relatively few instructions, few addressing modes, memory access limited to load and store, all operations within CPU registers, fixed-length easily decoded format, single-cycle execution, hardwired rather than microprogrammed control. [src: Mano §8-8]
## Method
1. "Define X": write the source sentence (Mano/deck), then one example. [src: Mano §1-1; deck unit1 p.5]
2. "Compare X and Y": a two-column table, one property per row, same property on both sides. [src: deck unit1 p.6 (table layout)]
3. "How do the registers interact" (Basic Computer): every register output goes onto the 16-bit common bus through its select code S2S1S0; the bus feeds every register input; the register whose LD = 1 takes the bus value at the clock edge; memory address always comes from AR; AC's inputs come only from the adder and logic circuit (inputs AC, DR, INPR). [src: Mano §5-2; deck unit2 p.15–16]
4. Trace an instruction one timing signal at a time: write the RTL statement, then which register is put on the bus (S2S1S0), which LD/INR/CLR is active, memory read/write. [src: Mano §5-5; deck unit2 p.24]
## DE bridge
Every register here is a DE register: D flip-flops sharing a clock, with LD (parallel load), INR (counter enable) and CLR (synchronous clear) — PC, AR, DR, AC, TR are "binary counters with parallel load", IR and OUTR are plain load registers. SC is a 4-bit counter + 4 × 16 decoder; E, I, S, R, IEN, FGI, FGO are single flip-flops.
## Figures needed
- fig-functional-units: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit1-register-transfer-microoperations.pdf page 7 (whole diagram: Input, CPU = ALU + Control, Output, Main Memory)
- fig-bc-registers: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 13 (whole page: register boxes with bit numbers + list table)
- fig-common-bus: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 15 (whole Fig. 5-4 diagram)
- fig-bus-select-table: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 16 (S2 S1 S0 → register table, right half)
- fig-fetch-bus: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 24 (whole page: T0/T1 gates driving S2S1S0, Read, LD(AR), INR(PC), LD(IR))
- fig-single-bus: DRAW one vertical "internal processor bus". Connected to the bus (each with an "in" arrow from the bus and an "out" arrow to the bus): PC, MAR, MDR, IR, Y, R0 … R(n−1), TEMP, Z. MAR has one extra arrow out of the CPU labelled "memory address lines". MDR has one extra two-way arrow labelled "memory data lines". IR has an extra arrow to a box "instruction decoder & control logic", which outputs "control signals". Y's output goes to input 1 of a 2-to-1 MUX; input 0 of the MUX is the constant "4"; MUX select labelled "Select4 / SelectY". MUX output → ALU input A; bus → ALU input B; ALU control lines "Add, Sub, …"; ALU output → Z; Z output → bus.
## Questions
#### Q D1-T1-01 | marks 8 | origin: twin of deck unit2 p.13 + p.24 example | role: teach
List the registers of the basic computer with their size and function. Explain how they are connected, and trace the fetch phase of an instruction register by register. Take PC = 3AF and M[3AF] = 932E.
**Answer**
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
**End**

#### Q D1-T1-02 | marks 12 | origin: A1 Q1 | role: test
Define: (i) Digital computer (ii) Computer architecture (iii) Computer organization (iv) Microarchitecture (v) Microoperations (vi) Register transfer language.
**Answer**
- (i) **Digital computer**: a digital system that performs various computational tasks, with information represented by variables that take a limited number of discrete values (binary 0, 1).
- (ii) **Computer architecture**: the structure and behaviour of the computer as seen by the user — information formats, instruction set, registers, data types, addressing modes. It describes *what* the computer does.
- (iii) **Computer organization**: the way the hardware components operate and are connected together to realise the architecture — circuits, control signals, adders, peripherals. It describes *how* it does it.
- (iv) **Microarchitecture**: another name for the organization — the specific implementation of an instruction set architecture (datapath, control).
- (v) **Microoperation**: an elementary operation performed on data stored in registers in one clock pulse, e.g. shift, load, clear, increment.
- (vi) **RTL**: a symbolic notation for describing the microoperation transfers among registers, e.g. P: R2 ← R1.
**End**

#### Q D1-T1-03 | marks 4 | origin: A1 Q2 | role: test
What distinguishes computer organization from computer architecture?
**Answer**

| Computer architecture | Computer organization |
|---|---|
| what the computer does | how it does it |
| functional behaviour | structural relationship |
| high-level design issue | low-level design issue |
| also called instruction set architecture | also called microarchitecture |
| instruction set, registers, data types, addressing modes | circuit designs, peripherals, adders, control signals |
| decided first | comes after the architecture |
**End**

#### Q D1-T1-04 | marks 10 | origin: A1 Q4 | role: test
List the various elements that constitute a computer. Explain the roles and responsibility of each element.
**Answer**
A computer has 5 functionally independent main parts:

[[fig:fig-functional-units|Functional units of a computer]]

1. **Input unit** — accepts program and data, e.g. keyboard; a key press is translated into its binary code and sent to memory or processor.
2. **Memory unit** — stores programs and data. Primary storage: fast, electronic speed, holds the program while it runs (RAM: any location reached in a short fixed time). Secondary storage: large amounts, e.g. magnetic and optical disks.
3. **ALU** — performs arithmetic and logic operations on operands brought into processor registers.
4. **Output unit** — sends processed results to the outside world, e.g. printer, display.
5. **Control unit** — controls the other units: sends control signals (read/write) and timing signals that decide when each action takes place, and senses their states.

Processor (CPU) = ALU + control unit.
**End**

#### Q D1-T1-05 | marks 10 | origin: A1 Q6 | role: test
Describe the features of the von Neumann architecture. Compare and contrast von Neumann and Harvard architecture.
**Answer**
Features of von Neumann: stored-program concept (program kept in memory in binary, like data); instructions executed sequentially; CPU + memory + I/O; one shared path between CPU and memory.

| von Neumann | Harvard |
|---|---|
| one memory for program and data | separate program and data memories |
| one shared bus | separate buses |
| fetch and data access take turns (von Neumann bottleneck) | fetch and data access at the same time |
| simpler, cheaper | faster, more hardware |
| general-purpose PCs | DSPs, microcontrollers, split L1 caches |
**End**

#### Q D1-T1-06 | marks 10 | origin: A1 Q20 | role: test
Write short notes on (i) RISC architecture and (ii) CISC architecture.
**Answer**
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
**End**

#### Q D1-T1-07 | marks 10 | origin: A1 Q3 | role: test
Briefly explain the different generations of computers. Tabulate the significant technological contributions and human contributors of each generation.
**Answer**

| Gen | Period (approx.) | Technology | Machines | People |
|---|---|---|---|---|
| 1 | 1945–56 | vacuum tubes, machine language | ENIAC, EDVAC, UNIVAC I | Eckert & Mauchly, von Neumann |
| 2 | 1956–64 | transistors, magnetic core, assembly + FORTRAN | IBM 7090, TX-0 | Bardeen, Brattain, Shockley; Backus |
| 3 | 1964–71 | ICs (SSI/MSI), operating systems | IBM System/360 | Kilby, Noyce |
| 4 | 1971–80s | LSI/VLSI, microprocessor, PCs | Intel 4004, IBM PC | Hoff, Faggin |
| 5 | 1980s– | ULSI, parallel processing, AI | Japan FGCS project | — |
**End**

#### Q D1-T1-08 | marks 2 | origin: ETE-2026-05 A1 | role: test
The first electronic computer was (a) Difference Engine (b) EDVAC (c) EDSAC (d) ENIAC
**Answer**
**(d) ENIAC.**
**End**

#### Q D1-T1-09 | marks 10 | origin: A1 Q5 | role: test
In how many ways are computers divided? Distinguish between each type of computers.
**Answer**
Three ways:
1. **By size**: personal computer, notebook, workstation, mainframe/enterprise system, server, supercomputer (increasing size, speed, cost).
2. **By data handled**: analog (continuous quantities), digital (discrete/binary values), hybrid (both).
3. **By purpose**: general-purpose (any program can be loaded) and special-purpose / embedded (one fixed task, e.g. a washing-machine controller).
**End**

#### Q D1-T1-10 | marks 5 | origin: SPL Q1–Q5 | role: test
(1) The basic architecture of a digital computer is based on which model? (2) What are the three main units of a digital computer? (3) What is meant by "word length"? (4) What is a mnemonic? (5) What is meant by instruction?
**Answer**
1. The **von Neumann** (stored-program) model.
2. CPU (ALU + control unit), memory, input/output.
3. Word length = number of bits the CPU processes as one unit (register / data-bus width); basic computer 16 bits, 8086 16 bits.
4. Mnemonic = short symbolic name for an opcode, e.g. MOV, ADD.
5. Instruction = a group of bits that tells the computer to perform a specific operation: opcode + address/operand.
**End**

#### Q D1-T1-11 | marks 4 | origin: SPL Q11 | role: test
Differentiate between a compiler and an interpreter.
**Answer**

| Compiler | Interpreter |
|---|---|
| translates the whole program to object code first | translates and executes line by line |
| errors listed after full compilation | stops at the first error |
| fast execution, object file kept | slower, no object file |
| C, C++ | Python, BASIC |
**End**

#### Q D1-T1-12 | marks 4 | origin: twin of ETE-2026-05 B2 (register part) | role: test
In a single-bus processor, state the role of MAR, MDR, PC, IR, Y, Z and TEMP. Which of them take part in the fetch of an instruction?
**Answer**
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
**End**

#### Q D1-T1-13 | marks 4 | origin: twin of deck unit2 p.31 + p.42 | role: test
State the size and function of SC, E, I, S, R, IEN, FGI and FGO in the basic computer.
**Answer**
- SC — 4-bit sequence counter; its 4 × 16 decoder gives timing signals T0–T15; incremented or cleared (SC ← 0).
- E — 1 bit; extended AC bit, takes the end carry of an addition.
- I — 1 bit; takes IR(15), the indirect bit (0 direct, 1 indirect).
- S — 1 bit; start-stop flip-flop, cleared by HLT.
- R — 1 bit; interrupt flip-flop, set when IEN = 1 and (FGI + FGO) = 1 outside T0–T2.
- IEN — 1 bit; interrupt enable, set by ION, cleared by IOF.
- FGI — 1 bit; input flag: 1 when INPR holds a new character, cleared when it is taken into AC.
- FGO — 1 bit; output flag: 1 when the output device is ready, cleared when OUTR is loaded.
FGI and FGO synchronize the timing difference between the I/O device and the computer.
**End**

#### Q D1-T1-14 | marks 2 | origin: twin of deck unit2 p.11 | role: opener
In the basic computer, which registers are 12 bits wide, and why? Which register cannot receive data from memory directly through the bus?
**Answer**
AR and PC are 12 bits, because they hold memory addresses and 4096 = 2¹² words. AC cannot: its inputs come only from the adder and logic circuit (AC ← DR is done through the adder).
**End**

# D1-T2 Register transfer and buses
## Definitions
- **Register transfer** — copying the content of one register into another: R2 ← R1. The source R1 does not change. It implies a path from the outputs of R1 to the inputs of R2 and that R2 has parallel load. [src: Mano §4-2; deck unit1 p.14]
- **Control function** — a Boolean variable (1 or 0) written before the transfer and terminated by a colon: P: R2 ← R1 means "if (P = 1) then (R2 ← R1)". [src: Mano §4-2; deck unit1 p.14]
- **Basic symbols** (Mano Table 4-1): letters (and numerals) — a register, e.g. MAR, R2; parentheses ( ) — part of a register, e.g. R2(0–7), R2(L); arrow ← — transfer of information, e.g. R2 ← R1; colon : — terminates a control function, e.g. P:; comma , — separates two microoperations done at the same time, e.g. A ← B, B ← A. [src: Mano Table 4-1; deck unit1 p.15]
- In a control function "+" means OR; in a microoperation "+" means arithmetic plus. [src: Mano problem 4-8]
- **Clock** — not written in the statement; every transfer happens at a clock edge: P becomes 1 after edge t, the load happens at edge t + 1. [src: Mano §4-2 Fig. 4-2]
- **T: R2 ← R1, R1 ← R2** — exchange in one common clock pulse; possible with edge-triggered flip-flops. [src: Mano §4-2]
- **Connecting registers directly** — to completely connect n registers needs n(n − 1) lines: O(n²) cost, not realistic. [src: deck unit1 p.15]
- **Bus** — a path (a group of wires) over which information is transferred from any of several sources to any of several destinations; a set of common lines, one for each bit of a register, through which binary information is transferred one at a time. [src: deck unit1 p.16; Mano §4-3]
- **Bus with multiplexers** — k registers of n bits → n multiplexers, each k × 1, with log₂k common select lines; MUX i takes bit i of every register. [src: Mano §4-3]
- **Three-state gate** — a gate with three states: 1, 0, and high impedance (behaves like an open circuit, output disconnected). Three-state buffer: control C = 1 → output Y = input A; C = 0 → high impedance. [src: Mano §4-3 Fig. 4-4; deck unit1 p.16]
- **Bus with three-state buffers** — the outputs of k buffers (one per register) are wired together to form one bus line; a decoder makes sure only one buffer is active; decoder enable 0 → all buffers off, bus line high-impedance. n-bit bus → n groups of k buffers, one decoder. [src: Mano §4-3 Fig. 4-5]
- **Bus transfer** — BUS ← C, R1 ← BUS: C placed on the bus, bus loaded into R1 (load control of R1 active); written simply R1 ← C when the bus is known to exist. [src: Mano §4-3; deck unit1 p.21]
- **Memory read** — DR ← M[AR]: transfer into DR from the memory word M selected by the address in AR. **Memory write** — M[AR] ← R1: content of R1 into the memory word selected by AR. M alone means M[AR]. [src: Mano §4-3; deck unit1 p.21]
- **Basic Computer bus select** (Mano Fig. 5-4, deck unit2 p.16): S2S1S0 = 000 none, 001 AR, 010 PC, 011 DR, 100 AC, 101 IR, 110 TR, 111 memory (memory also needs Read). [src: Mano §5-2, Table 5-7; deck unit2 p.16]
## Method
1. **Hardware of P: R2 ← R1**: n lines from R1 outputs to R2 inputs; P → Load of R2; common clock to both. Control function with several variables → build it with AND/OR gates first, its output → Load. [src: Mano §4-2 Fig. 4-2; Mano problem 4-8]
2. **MUX count form**: n bits per register → **n MUXes**; k registers → each MUX **k × 1**; select lines = **log₂k** (shared by all MUXes). [src: Mano §4-3]
3. **MUX bus drawing**: MUX i gets bit i of R0…R(k−1) on inputs 0…k−1; same S1S0 to all MUXes; MUX outputs = bus lines; bus lines → inputs of all registers; destination chosen by its Load. Write the select table. [src: Mano Fig. 4-3, Table 4-2]
4. **Tri-state bus drawing**: per register a group of n buffers (one per bit); bus line i = joined outputs of bit i of every register; a log₂k × k decoder with enable E drives the buffer controls (Di → buffers of Ri); write the E S1 S0 table. [src: Mano §4-3 Fig. 4-5; Nov-2026 solution B1]
5. **"Given S2S1S0, LD, memory, adder — which transfer?"** (Mano 5-3 form): (a) read S2S1S0 → the source on the bus (111 = memory, needs Read); (b) the register with LD = 1 is the destination; (c) Write → M[AR] ← bus; (d) AC is loaded only through the adder: "Add" → AC ← AC + DR, "transfer" → AC ← DR; S2S1S0 = 000 means the bus is not used. Write the transfer in RTL; list both transfers with a comma if two happen. [src: Mano §5-2; A2 Q2 = Mano 5-3]
6. **Reverse form** ("given the transfer, give S2S1S0, LD, memory, adder" — Mano 5-4): source → S2S1S0; destination → LD; M on either side → Read/Write; AC destination → adder operation. [src: Mano 5-4]
7. Bus select signals are generated by an 8 × 3 encoder: S0 = x1 + x3 + x5 + x7, S1 = x2 + x3 + x6 + x7, S2 = x4 + x5 + x6 + x7 (xi = 1 selects source i). [src: Mano §5-9 Table 5-7]
## DE bridge
A register with Load is DE's "register with parallel load" (each D flip-flop fed by a 2 × 1 MUX: Load = 1 → new input, Load = 0 → own output). A MUX bus is just n DE multiplexers sharing select lines; a tri-state bus is DE's three-state buffer + a decoder (one-hot output, so only one buffer drives). Memory read/write is DE's RAM with address lines from AR.
## Figures needed
- fig-rtl-transfer: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit1-register-transfer-microoperations.pdf page 14 (bottom-right block diagram: Control Circuit → P → Load of R2, R1 → R2 n lines, Clock)
- fig-rtl-symbols: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit1-register-transfer-microoperations.pdf page 15 (symbol table + "n(n−1) lines" bullets)
- fig-mux-bus: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit1-register-transfer-microoperations.pdf page 16 (bottom-left: four 4 × 1 MUX bus for registers A–D)
- fig-tsb-line: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit1-register-transfer-microoperations.pdf page 16 (bottom-right: three-state buffer symbol + "Bus line with three-state buffers" with 2 × 4 decoder)
- fig-dest-decoder: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit1-register-transfer-microoperations.pdf page 16 (top-right: bus lines → R0–R3, 2 × 4 decoder on Load)
- fig-memory-unit: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit1-register-transfer-microoperations.pdf page 17 (right half: memory unit, address register, buffer register, read/write)
- fig-common-bus: (same as D1-T1) CROP slides-unit2 page 15
- fig-tsb-4reg: DRAW four boxes "Register R0" … "Register R3" stacked on the left; from each a 4-line arrow (slash, "4") into one three-state buffer triangle; control input of the buffer from R0 labelled D0, R1 → D1, R2 → D2, R3 → D3. All four buffer outputs join one thick vertical "4-line common bus"; from the bus an arrow "to inputs of R0–R3 (LD)". At right a box "2 × 4 decoder" with inputs S1, S0, enable E and outputs D0–D3. Below: detail "bus line 0": R0(0), R1(0), R2(0), R3(0) each into a buffer controlled by D0, D1, D2, D3, all outputs joined to the line "Bus line 0". Caption: "each triangle = 4 buffers, 16 in total". (Matches Nov-2026 solution B1 figure.)
- fig-exchange: DRAW registers R1 and R2 (n bits) side by side; n-line arrow from R1 outputs to R2 inputs and n-line arrow from R2 outputs to R1 inputs (crossed); an AND gate with inputs y and T2, output wired to the Load input of both R1 and R2; a common Clock line to both.
- fig-x-yT2: DRAW AND gate (inputs y, T2) → OR gate (other input x) → output labelled "x + yT2" → Load of register AR (n bits). AR outputs and BR outputs (n lines each) into a box "n-bit adder"; adder sum (n lines) → AR inputs. Clock to AR.
- fig-r5-mux: DRAW R0, R1, R2, R3 (8 bits each) → inputs 0, 1, 2, 3 of "8 × (4 × 1 MUX)"; MUX outputs (8 lines) → R5 inputs. T0, T1, T2, T3 → "4 × 2 encoder" → S1, S0 → MUX select. OR gate (T0, T1, T2, T3) → Load of R5. Clock to R5. Encoder written as S1 = T2 + T3 (OR gate), S0 = T1 + T3 (OR gate).
- fig-reg-load: DRAW 4 D flip-flops A0–A3 with common Clock and Clear; in front of each a 2 × 1 MUX: input 0 = own output Ai, input 1 = data input Ii, select = Load; MUX output → D. Outputs A0–A3.
## Questions
#### Q D1-T2-01 | marks 8 | origin: ETE-2026-11 B1 | role: teach
What is a BUS? Draw a neatly labelled common bus system for four registers of 4 bits each using tri-state buffers and a decoder. Explain working.
**Answer**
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
**End**

#### Q D1-T2-02 | marks 10 | origin: ETE-2026-05 C2 (= A1 Q14) | role: test
In how many ways can you design a bus system for connecting four registers where each register can store only four bits? Support your answer with neatly labelled diagrams and explanation of working.
**Answer**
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
**End**

#### Q D1-T2-03 | marks 3 | origin: Mano 4-6 (= ETE-2025-05 A1) | role: test
A digital computer has a common bus system for 16 registers of 32 bits each. The bus is constructed with multiplexers. (a) How many selection inputs are there in each multiplexer? (b) What size of multiplexers are needed? (c) How many multiplexers are there in the bus?
**Answer**
k = 16 registers, n = 32 bits.
- (a) log₂16 = **4 selection inputs**.
- (b) each MUX selects 1 of 16 → **16 × 1**.
- (c) one MUX per bit → **32 multiplexers**.
**End**

#### Q D1-T2-04 | marks 3 | origin: Mano 8-1 (ETE-2026-05 A6 is part a) | role: test
A bus-organized CPU has 16 registers with 32 bits in each, an ALU, and a destination decoder. (a) How many multiplexers are there in the A bus, and what is the size of each? (b) How many selection inputs are needed for MUX A and MUX B? (c) How many inputs and outputs are there in the decoder? (d) How many inputs and outputs are there in the ALU for data, including input and output carries? (e) Formulate a control word assuming the ALU has 35 operations.
**Answer**
- (a) **32 multiplexers, each 16 × 1** (one per bit). (Bus B has another 32.)
- (b) log₂16 = **4** for MUX A and **4** for MUX B.
- (c) decoder **4 inputs, 16 outputs** (4 × 16, one Load per register).
- (d) ALU inputs = 32 + 32 + 1 (carry in) = **65**; outputs = 32 + 1 (carry out) = **33**.
- (e) 35 operations → 2⁶ = 64 ≥ 35 → OPR = 6 bits.

| SELA | SELB | SELD | OPR |
|---|---|---|---|
| 4 | 4 | 4 | 6 |
Control word = 4 + 4 + 4 + 6 = **18 bits**.
**End**

#### Q D1-T2-05 | marks 8 | origin: Mano 4-2 | role: test
The outputs of four registers R0, R1, R2, R3 are connected through 4-to-1-line multiplexers to the inputs of a fifth register R5. Each register is eight bits long. The required transfers are: T0: R5 ← R0, T1: R5 ← R1, T2: R5 ← R2, T3: R5 ← R3. The timing variables are mutually exclusive. Draw a block diagram showing the hardware, including the connections from the four timing variables to the selection inputs of the multiplexers and to the load input of R5.
**Answer**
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
**End**

#### Q D1-T2-06 | marks 4 | origin: A1 Q10 | role: test
Categorise the following statements as register or memory transfer statements and explain the operation: (i) A ← B (ii) A(L) ← B(H) (iii) R1 ← M[AR] (iv) M ← R2
**Answer**
- (i) **Register transfer**: content of B copied into A; B unchanged.
- (ii) **Register transfer** (of part of a register): high byte of B, B(8–15), copied into the low byte of A, A(0–7).
- (iii) **Memory transfer – read**: the memory word whose address is in AR is transferred into R1.
- (iv) **Memory transfer – write**: M stands for M[AR]; content of R2 written into the memory word whose address is in AR.
**End**

#### Q D1-T2-07 | marks 4 | origin: A1 Q11 | role: test
Represent the conditional control statement as a register transfer statement: If (S = 1) then (AL ← BH). Explain the operation being performed.
**Answer**
**S: AL ← BH**
S is the control function (terminated by a colon). When S = 1, at the next clock edge the high half of register B is copied into the low half of register A; the rest of A and all of B are unchanged. If S = 0 nothing happens.
**End**

#### Q D1-T2-08 | marks 8 | origin: A1 Q12 (= Mano 4-1) | role: test
Represent as a register transfer statement: If (y = 1 && T2 = 1) then (R2 ← R1) and (R1 ← R2). Create a block diagram of the hardware that implements it. Explain the working of the circuit.
**Answer**
**yT2: R2 ← R1, R1 ← R2** (comma = both in the same clock pulse — an exchange).

[[fig:fig-exchange|Hardware for yT2: R2 ← R1, R1 ← R2]]

- AND gate: inputs y, T2; output yT2 → Load of R1 **and** Load of R2.
- n lines R1 outputs → R2 inputs; n lines R2 outputs → R1 inputs; common clock.
- Working: when y = 1 and T2 = 1, both Loads are 1; at the next clock edge each register loads the other's old value (edge-triggered flip-flops read the old outputs before they change), so the contents are exchanged. Otherwise both registers keep their contents.
- Example: R1 = 0101, R2 = 1100, yT2 = 1 → after the edge R1 = 1100, R2 = 0101.
**End**

#### Q D1-T2-09 | marks 2 | origin: Mano 4-3 | role: test
Represent the following conditional control statement by two register transfer statements with control functions: If (P = 1) then (R1 ← R2) else if (Q = 1) then (R1 ← R3).
**Answer**
P: R1 ← R2
P′Q: R1 ← R3
**End**

#### Q D1-T2-10 | marks 3 | origin: Mano 4-4 | role: test
What has to be done to the bus system of Fig. 4-3 to be able to transfer information from any register to any other register? Specifically, show the connections needed for a path from the outputs of register C to the inputs of register A.
**Answer**
- Connect the 4 bus lines (MUX outputs) to the parallel inputs of every register (A, B, C, D), and give each register a Load control input; the destination is chosen by its Load.
- Path C → A: S1S0 = 10 (C's bits on the bus through inputs 2 of the MUXes); bus line i → input i of A; Load(A) = 1. At the clock edge: A ← C.
**End**

#### Q D1-T2-11 | marks 3 | origin: Mano 4-7 (part b = ETE-2025-05 A2) | role: test
The following transfer statements specify a memory. Explain the memory operation in each case. (a) R2 ← M[AR] (b) M[AR] ← R3 (c) R5 ← M[R5]
**Answer**
- (a) **Memory read**: the word at the address held in AR is transferred into R2.
- (b) **Memory write**: the content of R3 is written into the memory word whose address is in AR.
- (c) **Memory read** using R5 as the address register: the word at the address held in R5 is read and loaded into R5 (the address in R5 is replaced by the data).
**End**

#### Q D1-T2-12 | marks 5 | origin: MTE-2026-09 Q4 (= Mano 4-8) | role: test
Create the block diagram of the hardware that implements the register transfer statement x + yT2: AR ← AR + BR, where AR and BR are two n-bit registers and x, y and T2 are control variables. Explain the working with a suitable example and include the logic gates for the control function.
**Answer**
Control function: x + yT2 ("+" here = OR) → AND gate (y, T2), then OR gate with x; output → Load of AR.
Microoperation: AR + BR ("+" here = arithmetic add) → n-bit adder with inputs AR and BR; sum → AR inputs.

[[fig:fig-x-yT2|Hardware for x + yT2: AR ← AR + BR]]

Working: Load(AR) = 1 when x = 1, or when y = 1 and T2 = 1. Then at the clock edge AR takes AR + BR; otherwise AR is unchanged; BR never changes.
Example (n = 4): AR = 0101, BR = 0011, x = 0, y = 1, T2 = 1 → Load = 0 + 1·1 = 1 → AR = 0101 + 0011 = **1000**. With x = 0, y = 1, T2 = 0 → Load = 0 → AR stays 0101.
**End**

#### Q D1-T2-13 | marks 3 | origin: ETE-2026-11 A3 | role: test
Common bus system taught in class. For each case give the register transfer at the next clock transition: (a) S2S1S0 = 111, LD of IR, Memory Read, Adder – (b) S2S1S0 = 110, LD of PC, Memory –, Adder –
**Answer**
Bus select codes: S2S1S0 = 001 AR, 010 PC, 011 DR, 100 AC, 101 IR, 110 TR, 111 Memory.
- (a) 111 ⇒ memory word (at address in AR) on bus, read, loaded into IR: **IR ← M[AR]**
- (b) 110 ⇒ TR on bus, loaded into PC: **PC ← TR**
**End**

#### Q D1-T2-14 | marks 10 | origin: A2 Q2 (= Mano 5-3) | role: test
The following control inputs are active in the common bus system taught in class. For each case, specify the register transfer that will be executed during the next clock transition.

| | S2 S1 S0 | LD of register | Memory | Adder |
|---|---|---|---|---|
| a | 1 1 1 | IR | Read | – |
| b | 1 1 0 | PC | – | – |
| c | 1 0 0 | DR | Write | – |
| d | 0 0 0 | AC | – | Add |
**Answer**
- (a) 111 = memory on bus, Read, LD(IR): **IR ← M[AR]**
- (b) 110 = TR on bus, LD(PC): **PC ← TR**
- (c) 100 = AC on bus; LD(DR) and Write both take the bus value: **DR ← AC, M[AR] ← AC**
- (d) 000 = nothing on the bus; AC loads the adder output, Add uses AC and DR: **AC ← AC + DR** (carry → E)
**End**

#### Q D1-T2-15 | marks 10 | origin: A2 Q3 (= Mano 5-4) | role: test
The following register transfers are to be executed in the system of Fig. 5-4. For each, specify (1) S2S1S0, (2) the register whose LD must be active, (3) memory read or write, (4) the operation in the adder and logic circuit. (a) AR ← PC (b) IR ← M[AR] (c) M[AR] ← TR (d) AC ← DR, DR ← AC (simultaneously)
**Answer**

| Transfer | S2S1S0 | LD | Memory | Adder/logic |
|---|---|---|---|---|
| a. AR ← PC | 010 | AR | — | — |
| b. IR ← M[AR] | 111 | IR | Read | — |
| c. M[AR] ← TR | 110 | — | Write | — |
| d. AC ← DR, DR ← AC | 100 | AC, DR | — | transfer DR to AC |
(d): AC is on the bus → DR loads it; at the same time DR passes through the adder and logic circuit into AC; both load at the same clock edge.
**End**

#### Q D1-T2-16 | marks 8 | origin: A1 Q13 | role: test
What specifically is a bus in the context of computer architecture? What is its role? List the names of five most popular such structures.
**Answer**
- **Bus**: a path (group of common wires, one per bit) over which information is transferred from any of several sources to any of several destinations, one source at a time.
- **Role**: replaces direct connections — completely connecting n registers needs n(n − 1) sets of lines (O(n²)); with a bus all sources and destinations share one set of n lines; select lines (MUX or decoder + tri-state) choose the source, Load chooses the destination.
- Example: n = 8 registers → 8 × 7 = 56 direct paths, but one common bus.
- Five bus structures: ISA, EISA, PCI, PCI Express, USB (also SCSI, VESA Local Bus).
**End**

#### Q D1-T2-17 | marks 4 | origin: SPL Q12 | role: test
What is a bus? What are the different buses and what jobs do they do in a microprocessor?
**Answer**
Bus = shared group of lines between CPU, memory and I/O.
- **Address bus**: unidirectional, CPU → memory/I/O, selects the location (8086: 20 lines, 1 MB).
- **Data bus**: bidirectional, carries the data (8086: 16 lines).
- **Control bus**: control and timing signals that set the direction and type of transfer (RD̅, WR̅, M/IO̅, ALE, INTR …).
**End**

#### Q D1-T2-18 | marks 4 | origin: A1 Q7(v) | role: test
Explain the working of a 4-bit register with parallel load. Support your answer with a circuit formed with basic gates.
**Answer**
[[fig:fig-reg-load|4-bit register with parallel load]]
- Four D flip-flops A0–A3 with a common clock (and clear).
- In front of each flip-flop a 2 × 1 MUX (two ANDs + OR): Di = Load·Ii + Load′·Ai.
- Load = 1: at the clock edge the inputs I0–I3 are loaded in parallel (this is the "Load" used by every register transfer).
- Load = 0: each flip-flop gets back its own output → contents unchanged even though the clock keeps running.
**End**

#### Q D1-T2-19 | marks 3 | origin: MAKEUP-2026-06 A6 | role: opener
A bus-organized CPU has 32 registers with 16 bits in each, an ALU, and a destination decoder. There is requirement of ___ multiplexers to implement the bus; give the size of each multiplexer.
**Answer**
n = 16 bits → **16 multiplexers**; k = 32 registers → each **32 × 1**, with log₂32 = 5 select lines.
**End**

#### Q D1-T2-20 | marks 3 | origin: twin of ETE-2026-11 A3 | role: opener
Common bus system of the basic computer. Give the register transfer at the next clock transition: (a) S2S1S0 = 010, LD of AR (b) S2S1S0 = 100, LD of OUTR
**Answer**
- (a) 010 = PC on bus, LD(AR): **AR ← PC**
- (b) 100 = AC on bus, LD(OUTR) (OUTR takes the low 8 bus lines): **OUTR ← AC(0–7)**
**End**
