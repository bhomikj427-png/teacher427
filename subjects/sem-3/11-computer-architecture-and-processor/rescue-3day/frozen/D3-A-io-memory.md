# D3-T1 I/O organization

## Definitions
- **Peripheral** — an input or output device attached to the computer (keyboard, display unit, printer; magnetic disk and tape give auxiliary storage). Peripherals are electromechanical and electromagnetic devices. [src: Mano §11-1 p.382]
- **I/O interface (interface unit)** — special hardware between the CPU (processor bus) and a peripheral that supervises and synchronizes all input and output transfers and resolves the differences between the central computer and each peripheral. [src: Mano §11-2 p.385]
- **I/O bus** — data lines, address lines and control lines from the processor, attached to all peripheral interfaces. Each interface has an address decoder; only the interface that detects its own address activates the path to its device. [src: Mano §11-2 p.386]
- **I/O command (function code)** — code on the control lines, executed in the interface: **control**, **status**, **data output**, **data input**. [src: Mano §11-2 p.387]
- **Isolated I/O** — one common bus for memory and I/O, but separate read/write control lines (I/O read, I/O write vs memory read, memory write); I/O addresses form their own address space; distinct input/output instructions. [src: Mano §11-2 p.388]
- **Memory-mapped I/O** — one common bus with common read/write lines; interface registers are given memory addresses; no specific I/O instructions — memory-reference instructions are used for I/O. [src: Mano §11-2 p.388–389]
- **Synchronous transfer** — the registers of the two units share a common clock. **Asynchronous** — each unit uses its own private clock, so control signals must indicate when data is being transmitted. [src: Mano §11-3 p.391]
- **Strobe** — a single control line that times each transfer; activated by the source or by the destination. [src: Mano §11-3 p.391]
- **Handshaking** — each data item is accompanied by a control signal indicating data in the bus, and the receiving unit replies with another control signal acknowledging receipt (two-wire control). [src: Mano §11-3 p.391, 393]
- **Timeout** — an internal clock starts counting when a unit enables a handshake signal; if the reply does not come within a set time, an error is assumed (can interrupt the processor). [src: Mano §11-3 p.396]
- **Start bit / stop bit** — in asynchronous serial transmission the line rests at 1; a character = start bit (always 0) + character bits + one or two stop bits (always 1). [src: Mano §11-3 p.396–397]
- **Baud rate** — rate at which serial information is transmitted = data transfer in bits per second. [src: Mano §11-3 p.398]
- **UART / asynchronous communication interface** — IC that works as transmitter and receiver between the computer and a terminal; registers: transmitter register, receiver register, control register, status register (+ two shift registers). [src: Mano §11-3 p.398, Fig. 11-8]
- **Programmed I/O** — each data item transfer is initiated by an instruction in the program; the CPU stays in a loop checking the flag until the device is ready. [src: Mano §11-4 p.403]
- **Interrupt-initiated I/O** — the interface issues an interrupt request when the device is ready; meanwhile the CPU executes another program. [src: Mano §11-4 p.403, 406]
- **Vectored / non-vectored interrupt** — non-vectored: branch address is a fixed location in memory; vectored: the interrupting source supplies the branch information (interrupt vector). [src: Mano §11-4 p.406]
- **DMA (direct memory access)** — the interface transfers data into and out of memory through the memory bus; the CPU only supplies the starting address and number of words, then continues; the CPU merely delays its memory access. [src: Mano §11-4 p.403]
- **BR / BG** — bus request (DMA → CPU) and bus grant (CPU → DMA). **Burst transfer** — a block of words is transferred in one continuous burst while the DMA holds the buses. **Cycle stealing** — one word is transferred, then control of the buses returns to the CPU (the DMA "steals" one memory cycle). [src: chat-pack §8.5; Mano §11-7 p.421 "stealing one memory cycle"; Mano §11-6 pp.415–420 absent from OCR]
- **Priority interrupt** — a system that decides which source is serviced first when two or more requests arrive simultaneously; high-speed devices (magnetic disk) get high priority, slow ones (keyboard) low. [src: Mano §11-5 p.407]
- **Polling** — software priority: one common branch address; the program tests sources in priority order. [src: Mano §11-5 p.407]
- **Daisy chain** — serial connection of all interrupting devices; highest priority first; the interrupt acknowledge passes PI → PO through each device. [src: Mano §11-5 p.408]
- **Parallel priority interrupt** — interrupt register (one bit per device) + mask register + priority encoder producing the vector address. [src: Mano §11-5 p.409–410]
- **IOP (input–output processor)** — a processor with direct memory access capability that communicates with I/O devices; it combines interface logic with DMA; the CPU is master, the IOP a slave that executes the I/O program (commands) from memory. [src: Mano §11-4 p.403, §11-7 p.421]

## Method
1. "Explain interface" → definition, the **four differences** (signal conversion, synchronization, format, operating modes), then I/O bus + interface module (Fig. 11-1), then the four I/O commands. [src: Mano §11-2]
2. Strobe / handshake → for each: block diagram (who drives which line) → timing diagram → sequence of events; then the weakness (strobe: no confirmation) and the fix (handshake: second line, timeout). [src: Mano §11-3 Figs. 11-3 to 11-6]
3. Serial-rate numerics → bits per character = 1 start + character bits (+ parity if given) + stop bits; characters/s = baud ÷ bits per character; bit time = 1 ÷ baud. Synchronous: no start/stop bits → baud ÷ 8. [src: Mano §11-3 p.397–398]
4. Interface address decoding → write each register address in binary; the bits common to all registers of the interface drive CS (through gates/decoder); the two low bits drive RS1, RS0. [src: Mano §11-2 p.390]
5. Priority encoder → I0 highest; x = I0′I1′, y = I0′I1 + I0′I2′, IST = I0 + I1 + I2 + I3; vector address = fixed bits + encoder outputs. [src: Mano Table 11-2 p.412]
6. Interrupt cycle microoperations: SP ← SP − 1, M[SP] ← PC, INTACK ← 1, PC ← VAD, IEN ← 0. [src: Mano §11-5 p.412–413]

## DE bridge
The interface's CS/RS decoding is the DE decoder; the daisy-chain stage is two AND gates on PI and RF; the parallel-priority unit is the DE **priority encoder** fed by AND gates (request AND mask). A strobe edge is the clock edge that loads a register.

## Figures needed
- fig-io-bus: DRAW Mano Fig. 11-1 — Processor on the left; one I/O bus (three labelled groups: data, address, control) running right; four "Interface" boxes hanging from it, each to its device: Keyboard and display terminal, Printer, Magnetic disk, Magnetic tape.
- fig-io-interface: DRAW Mano Fig. 11-2 — "Bus buffers" box joined to the bidirectional data bus (to CPU); internal bus to Port A register, Port B register, Control register, Status register (each with a line "I/O data"/"to I/O device" on the right); "Timing and control" box with inputs CS, RS1, RS0, RD (I/O read), WR (I/O write). Table under it: CS RS1 RS0 = 0 x x → none (data bus high-impedance); 1 0 0 → Port A; 1 0 1 → Port B; 1 1 0 → Control; 1 1 1 → Status.
- fig-strobe: DRAW two panels. (a) Source-initiated (Fig. 11-3): Source unit → Data bus → Destination unit; Strobe line arrow Source → Destination. Timing: Data row with a "valid data" window; Strobe row a pulse that rises after data becomes valid and falls before data is removed. (b) Destination-initiated (Fig. 11-4): same boxes, Strobe arrow Destination → Source; timing: Strobe rises first, then data becomes valid, strobe falls (destination loads on falling edge), data removed after.
- fig-handshake: DRAW two panels. (a) Source-initiated (Fig. 11-5): block: Data bus and "Data valid" Source → Destination, "Data accepted" Destination → Source. Timing rows Data bus, Data valid, Data accepted with numbered arrows: ① data on bus, Data valid ↑ → ② Data accepted ↑ → ③ Data valid ↓ (data invalid) → ④ Data accepted ↓. Sequence boxes (two columns, Source | Destination): "Place data on bus. Enable data valid." → "Accept data from bus. Enable data accepted." → "Disable data valid. Invalidate data on bus." → "Disable data accepted. Ready to accept data (initial state)." (b) Destination-initiated (Fig. 11-6): "Ready for data" Destination → Source, "Data valid" Source → Destination; timing: ① Ready for data ↑ → ② data on bus, Data valid ↑ → ③ Ready for data ↓ → ④ Data valid ↓, data invalid; sequence: "Ready to accept data. Enable ready for data." → "Place data on bus. Enable data valid." → "Accept data from bus. Disable ready for data." → "Disable data valid. Invalidate data on bus (initial state)."
- fig-async-frame: DRAW Mano Fig. 11-7 — a line waveform: idle 1, Start bit 0, eight character bits 1 1 0 0 0 1 0 1, Stop bits 1 1; label "Start bit", "Character bits", "Stop bits".
- fig-dma: DRAW — CPU box with lines BR (in, from DMA) and BG (out, to DMA), address bus, data bus, RD, WR to memory; DMA controller box with Address register, Word count register, Control register, Data bus buffers, Address bus buffers, inputs DS (DMA select), RS (register select), RD, WR, BR out, BG in, Interrupt out to CPU; DMA request (in) and DMA acknowledge (out) to the I/O peripheral device; Random-access memory unit on the shared address/data/RD/WR bus.
- fig-daisy: DRAW Mano Fig. 11-12 — Device 1, Device 2, Device 3 in a row, each with PI (in) and PO (out) and a VAD output to the processor data bus; "Interrupt acknowledge" from CPU INTACK into Device 1 PI; Device 1 PO → Device 2 PI → Device 2 PO → Device 3 PI → Device 3 PO "to next device"; common "Interrupt request" line from all devices to CPU INT.
- fig-parallel-priority: DRAW Mano Fig. 11-14 — interrupt register bits 0 Disk, 1 Printer, 2 Reader, 3 Keyboard; mask register bits 0–3; four AND gates (Ii = interrupt bit AND mask bit) → priority encoder inputs I0–I3; encoder outputs x, y into the VAD register (other bits fixed 0) → bus buffers enabled by INTACK → data bus; encoder output IST → AND with IEN → "Interrupt to CPU".

## Questions

#### Q D3-T1-01 | marks 8 | origin: Mano §11-3 (Figs. 11-3 to 11-6) | role: teach
What is asynchronous data transfer? Explain the strobe control and the handshaking methods (source-initiated and destination-initiated) with block diagrams and timing diagrams. What is the disadvantage of the strobe method and how does handshaking remove it?
**Answer**
**Asynchronous transfer:** the CPU and the interface each use their own private clock, so control signals must be sent between the two units to show when data is on the bus. Two methods: strobe and handshaking. The sender is the **source**, the receiver the **destination** (CPU = source in a write/output, destination in a read/input).

**1. Strobe control** — a single control line times each transfer.
- **Source-initiated:** the source places data on the data bus; after a short delay (to let data settle) it activates the strobe. The destination usually loads the data on the **falling edge** of the strobe. The source removes the data a little after disabling the strobe. (Example: memory-write signal from CPU to memory.)
- **Destination-initiated:** the destination activates the strobe to ask for data; the source places the data on the bus; the destination loads it on the falling edge and disables the strobe; the source removes the data after a set time. (Example: memory-read signal from CPU.)

[[fig:fig-strobe|Strobe: (a) source-initiated, (b) destination-initiated — block and timing diagrams]]

**Disadvantage of strobe:** a source that starts the transfer has no way of knowing that the destination actually received the data; a destination that starts it has no way of knowing that the source actually placed data on the bus.

**2. Handshaking** — adds a **second control line** that replies to the unit that started the transfer. One line goes source → destination (valid data on the bus); the other destination → source (can accept data).
- **Source-initiated** (lines *data valid*, *data accepted*):
  1. Source places data on the bus and enables **data valid**.
  2. Destination accepts the data and enables **data accepted**.
  3. Source disables data valid (data on bus now invalid).
  4. Destination disables data accepted → initial state. The source sends the next item only after data accepted is disabled.
- **Destination-initiated** (lines *ready for data*, *data valid*):
  1. Destination enables **ready for data**.
  2. Source places data on the bus and enables **data valid**.
  3. Destination accepts the data and disables ready for data.
  4. Source disables data valid, invalidates data → initial state.

[[fig:fig-handshake|Handshaking: (a) source-initiated, (b) destination-initiated — block, timing, sequence of events]]

**Why handshaking is better:** both units take part in every transfer, so it is flexible and reliable; any delay between states is allowed and the rate is set by the slower unit. If one unit is faulty the transfer is not completed — detected by a **timeout** (alarm/interrupt if the reply does not arrive in a set time).
**End**

#### Q D3-T1-02 | marks 8 | origin: ETE-2026-05 B4 | role: test
What do you understand by interface? What is the purpose of input-output interface? List & explain the different types of issues resolved by a communication link.
**Answer**
**Interface:** special hardware between the CPU (processor bus) and a peripheral that supervises and synchronizes all input and output transfers. Peripherals need special communication links to the CPU; the purpose of the link is to resolve the differences between the central computer and each peripheral.

**Purpose:** let the CPU control each peripheral and exchange data with it without disturbing the other peripherals; decode the address and control from the I/O bus, interpret them for the device, synchronize the data flow and supervise the transfer.

**Issues resolved by the communication link (the four differences):**
1. **Signal conversion** — peripherals are electromechanical and electromagnetic; the CPU and memory are electronic, so signal values must be converted.
2. **Synchronization** — the data transfer rate of peripherals is slower than that of the CPU, so a synchronization mechanism is needed.
3. **Format conversion** — data codes and formats in peripherals differ from the word format of the CPU and memory.
4. **Control of operating modes** — the operating modes of peripherals differ from each other, and each must be controlled so as not to disturb the others connected to the CPU.

**I/O bus and interface modules:** the processor drives an I/O bus (data, address, control lines) attached to all interfaces; each interface has an address decoder — only the addressed interface connects its device; others are disabled.
[[fig:fig-io-bus|Connection of I/O bus to input–output devices]]

**Four I/O commands an interface receives:** control (activate the device, e.g. rewind tape), status (test conditions/errors), data output (bus → interface register → device), data input (device → interface register → bus).
**End**

#### Q D3-T1-03 | marks 8 | origin: MAKEUP-2026-06 B4 (= Mano 11-5) | role: test
What is the difference between isolated I/O and memory-mapped I/O? What are the advantages and disadvantages of each?
**Answer**
Both use one common bus for memory and I/O.

| Isolated I/O | Memory-mapped I/O |
|---|---|
| separate address space for I/O addresses | interface registers occupy part of the memory address space |
| separate control lines: I/O read, I/O write vs memory read, memory write | one set of read/write lines for both |
| distinct input/output instructions (8086: IN, OUT) | no specific I/O instructions; any memory-reference instruction (MOV, AND, …) works on interface registers |
| memory address range not affected by I/O addresses | addresses given to interface registers cannot be used for memory → memory range reduced |

**Isolated I/O** — advantages: full memory address space kept; memory and I/O addresses never clash; I/O instructions stand out in the program. Disadvantages: only a few I/O instructions; extra control lines.
**Memory-mapped I/O** — advantages: all memory-reference instructions (more numerous than I/O instructions) are available for I/O; same load/store instructions for memory and I/O; simple. Disadvantages: uses up memory addresses; every memory instruction must be decoded against I/O addresses.
**End**

#### Q D3-T1-04 | marks 5 | origin: ETE-2025-05 B5 (= Mano 11-10) | role: test
Give at least six status conditions for the setting of individual bits in the status register of an asynchronous communication interface.
**Answer**
1. **Transmitter register empty** — CPU may load the next character.
2. **Transmitter shift register empty** — last character fully shifted out.
3. **Receiver register full** — a received character is available for the CPU.
4. **Parity error** — number of 1s in the received data is not the correct parity.
5. **Framing error** — right number of stop bits not detected at the end of the character.
6. **Overrun error** — CPU did not read the receiver register before the next character became available in the shift register (character lost).
**End**

#### Q D3-T1-05 | marks 3 | origin: MAKEUP-2026-06 A3 (= Mano 11-12) | role: test
How many characters per second can be transmitted over a 1200-baud line in (a) synchronous serial transmission, (b) asynchronous serial transmission with one start bit and two stop bits, (c) asynchronous with one stop bit? Assume a character code of eight bits.
**Answer**
1200 baud = 1200 bits/s.
(a) Synchronous: no start/stop bits → 8 bits/character:
$$\frac{1200}{8}$$
= **150 characters/s**
(b) 1 start + 8 + 2 stop = 11 bits/character:
$$\frac{1200}{11}$$
= 109.09 ≈ **109 characters/s**
(c) 1 start + 8 + 1 stop = 10 bits/character:
$$\frac{1200}{10}$$
= **120 characters/s**
**End**

#### Q D3-T1-06 | marks 3 | origin: twin of Mano §11-3 p.397–398 example | role: test
A terminal sends 10 characters per second; each character has a start bit, eight information bits and two stop bits. Find the bit time and the baud rate.
**Answer**
Bits per character = 1 + 8 + 2 = 11. Time per character = 1/10 = 0.1 s.
bit time =
$$\frac{0.1}{11}$$
= 0.00909 s = **9.09 ms**
Baud rate = 10 × 11 = **110 baud**.
**End**

#### Q D3-T1-07 | marks 3 | origin: Mano 11-11 | role: test
How many bits are there in the transmitter shift register of the asynchronous communication interface when it is attached to a terminal that needs one stop bit? List the bits when the letter W is transmitted using ASCII with even parity.
**Answer**
Bits = 1 start + 7 ASCII bits + 1 parity + 1 stop = **10 bits** (character code with parity = 8 bits).
W = 57H = 101 0111 → five 1s → even parity bit = **1** (total 1s = 6, even).
Shift register contents (fields): start **0** | character **1010111** | parity **1** | stop **1**.
**End**

#### Q D3-T1-08 | marks 3 | origin: Mano 11-1 | role: test
The addresses assigned to the four registers of the I/O interface of Fig. 11-2 are equal to the binary equivalent of 12, 13, 14 and 15. Show the external circuit that must be connected between a 6-bit I/O address from the CPU and the CS, RS1 and RS0 inputs of the interface.
**Answer**
| Decimal | A5 A4 A3 A2 A1 A0 | Register (RS1 RS0) |
|---|---|---|
| 12 | 0 0 1 1 0 0 | Port A (00) |
| 13 | 0 0 1 1 0 1 | Port B (01) |
| 14 | 0 0 1 1 1 0 | Control (10) |
| 15 | 0 0 1 1 1 1 | Status (11) |

The four high bits are 0011 for all four registers:
**CS = A5′ A4′ A3 A2** (one 4-input AND gate with inverters on A5, A4); **RS1 = A1, RS0 = A0** (direct wires).
**End**

#### Q D3-T1-09 | marks 3 | origin: Mano 11-2 | role: test
Six interface units of the type of Fig. 11-2 are connected to a CPU with an 8-bit I/O address. The high-order address line goes to CS of the first interface, …, the sixth line to CS of the sixth. The two low-order lines go to RS1 and RS0 of all six. Determine the 8-bit address of each register in each interface.
**Answer**
CS of interface k = 1 only on its own line (others 0); RS1 RS0 = 00, 01, 10, 11 → Port A, Port B, Control, Status.

| Interface | CS line | Port A | Port B | Control | Status |
|---|---|---|---|---|---|
| 1 | A7 | 1000 0000 (80H) | 81H | 82H | 83H |
| 2 | A6 | 0100 0000 (40H) | 41H | 42H | 43H |
| 3 | A5 | 0010 0000 (20H) | 21H | 22H | 23H |
| 4 | A4 | 0001 0000 (10H) | 11H | 12H | 13H |
| 5 | A3 | 0000 1000 (08H) | 09H | 0AH | 0BH |
| 6 | A2 | 0000 0100 (04H) | 05H | 06H | 07H |
**End**

#### Q D3-T1-10 | marks 8 | origin: Mano §11-4 + Mano 11-18 | role: test
Explain the three modes of data transfer between the computer and I/O devices. What is the basic advantage of interrupt-initiated transfer over programmed I/O? (Use Mano's example: the CPU reads the status register and checks the flag in 1 µs; the device sends 100 bytes per second.)
**Answer**
**1. Programmed I/O** — each data item is transferred by an I/O instruction in the program, between a CPU register and the device; then a store instruction moves it to memory. The CPU must constantly monitor the interface: per byte it (1) reads the status register, (2) checks the flag bit and loops back if not set, (3) reads the data register, then stores it in memory.
Inefficiency: 100 bytes/s → one byte every
$$\frac{1}{100}$$
s = 10,000 µs
so the CPU checks the flag 10,000 / 1 = **10,000 times** between transfers — wasted time.
**2. Interrupt-initiated I/O** — the interface is told to issue an interrupt request when the device is ready; meanwhile the CPU runs another program. On the interrupt the CPU saves the return address (PC) in a stack, branches to the service routine, does the transfer, and returns. Vectored (source supplies branch address) or non-vectored (fixed address).
**3. DMA** — the interface transfers data directly to/from memory over the memory bus; the CPU only supplies the starting address and word count, then continues; the CPU merely delays its memory access (cycle stealing / burst).

**Advantage of interrupt over programmed I/O:** the CPU does not waste time in the flag-checking loop; it executes useful work and attends to the device only when the device is ready.
**End**

#### Q D3-T1-11 | marks 8 | origin: Mano §11-6 (DMA controller) | role: test
What is DMA? With a block diagram explain the DMA controller and DMA transfer. Explain BR and BG, and burst transfer versus cycle stealing.
**Answer**
**DMA:** the transfer of data between a fast storage device (magnetic disk) and memory without passing through the CPU; the peripheral (through the DMA controller) manages the memory buses directly, removing the CPU from the path.

**BR / BG:** the DMA controller asks for the buses with **bus request (BR)**; the CPU completes its current bus cycle, places its address bus, data bus and RD/WR lines in the high-impedance state, and answers with **bus grant (BG)**. While BG = 1 the DMA controls the buses; when BR is removed, the CPU takes the buses back.

**DMA controller registers:** address register (memory address of the next word, incremented after each word), word count register (decremented after each word), control register (transfer mode: read/write). The CPU initializes them through the data bus (DS = DMA select, RS = register select, RD/WR) with: starting address, word count, direction, then starts the DMA.

**Transfer:** device sends DMA request → DMA sends BR → CPU gives BG → DMA puts its address on the address bus, enables RD or WR, sends DMA acknowledge to the device → word moves between device and memory → address register +1, word count −1 → when the count reaches 0 the DMA removes BR and **interrupts** the CPU to report the end of the block.

[[fig:fig-dma|CPU, DMA controller (BR/BG, address/word-count/control registers), memory and I/O device]]

**Burst transfer:** the DMA keeps the buses and transfers a whole block of words in one continuous burst — for fast devices (magnetic disk).
**Cycle stealing:** the DMA transfers one word, then returns the buses to the CPU; it "steals" one memory cycle per word — the CPU is only delayed one memory cycle at a time.
**End**

#### Q D3-T1-12 | marks 5 | origin: Mano 11-28 | role: test
It is necessary to transfer 256 words from a magnetic disk to a memory section starting from address 1230 by DMA. (a) Give the initial values that the CPU must transfer to the DMA controller. (b) Give the step-by-step account of the actions taken during the input of the first two words.
**Answer**
(a) Address register ← **1230**; word count register ← **256**; control register ← input (disk → memory, i.e. memory write) mode; then start the DMA.
(b) Word 1: disk sends DMA request → DMA sends BR = 1 → CPU finishes its bus cycle, floats its buses, BG = 1 → DMA places **1230** on the address bus, enables the memory write, sends DMA acknowledge → disk puts word 1 on the data bus → memory stores it at 1230 → address register = **1231**, word count = **255** (≠ 0, continue).
Word 2: same sequence at address **1231** → address register = **1232**, word count = **254**.
(When the count reaches 0: DMA removes BR and interrupts the CPU.)
**End**

#### Q D3-T1-13 | marks 3 | origin: Mano 11-29 | role: test
A DMA controller transfers 16-bit words to memory using cycle stealing. The words are assembled from a device that transmits characters at 2400 characters per second. The CPU executes 1 million instructions per second. By how much will the CPU be slowed down because of the DMA transfer?
**Answer**
One 16-bit word = 2 eight-bit characters → words/s = 2400 / 2 = **1200 words/s** → 1200 memory cycles stolen per second.
Assume each stolen cycle delays the CPU by one instruction time (1 µs):
$$\frac{1200}{1000000}$$
× 100 = **0.12 %**
**End**

#### Q D3-T1-14 | marks 8 | origin: Mano §11-5 (Figs. 11-12, 11-14) | role: test
What is a priority interrupt? Explain the daisy-chaining priority and the parallel priority interrupt methods with diagrams.
**Answer**
**Priority interrupt:** a system that sets a priority over the interrupt sources to decide which is serviced first when two or more requests arrive at once, and which may interrupt while another is being serviced. Fast devices (magnetic disk) get high priority, slow devices (keyboard) low. Software method = polling (one common branch address, sources tested in priority order; slow if many sources). Hardware methods: serial (daisy chain) or parallel.

**Daisy chain (serial):** all devices are connected in series, highest priority first. The interrupt request line is common to all (wired logic). The CPU answers with interrupt acknowledge into device 1's **PI**.
- PI = 0 → PO = 0 (acknowledge already blocked).
- PI = 1, device not requesting → PO = 1 (passes acknowledge on).
- PI = 1, device requesting → PO = 0 and it places its **vector address (VAD)** on the data bus.
The device with PI = 1, PO = 0 is the highest-priority requester. Farther from the CPU = lower priority.
[[fig:fig-daisy|Daisy-chain priority interrupt]]

**Parallel priority:** an **interrupt register** whose bits are set by each device; a **mask register** (set by program) enables/disables each request; each request bit AND its mask bit feeds a **priority encoder** (I0 = disk highest, I1 printer, I2 reader, I3 keyboard).

| I0 I1 I2 I3 | x y | IST |
|---|---|---|
| 1 × × × | 0 0 | 1 |
| 0 1 × × | 0 1 | 1 |
| 0 0 1 × | 1 0 | 1 |
| 0 0 0 1 | 1 1 | 1 |
| 0 0 0 0 | × × | 0 |

x = I0′I1′, y = I0′I1 + I0′I2′, IST = I0 + I1 + I2 + I3. x, y form part of VAD (e.g. six 0s + xy → vectors 0, 1, 2, 3). IST AND IEN → interrupt to CPU; INTACK places VAD on the data bus.
Interrupt cycle: SP ← SP − 1, M[SP] ← PC, INTACK ← 1, PC ← VAD, IEN ← 0.
[[fig:fig-parallel-priority|Parallel priority interrupt hardware]]
**End**

#### Q D3-T1-15 | marks 3 | origin: Mano 11-20 | role: test
What happens in the daisy-chain priority interrupt when device 1 requests an interrupt after device 2 has sent an interrupt request to the CPU but before the CPU responds with the interrupt acknowledge?
**Answer**
The request line is common, so the CPU just sees one interrupt. When the acknowledge arrives, device 1 has PI = 1 and is requesting → it puts PO = 0 and places **its own VAD** on the bus. Device 2 receives PI = 0, so it is blocked. **Device 1 (higher priority) is serviced first**; device 2's request stays pending and is serviced after the acknowledge next reaches it.
**End**

#### Q D3-T1-16 | marks 4 | origin: Mano 11-24 + Mano 11-25 | role: test
(a) The three outputs xyz of an 8 × 3 priority encoder provide a vector address of the form 101xyz00. List the eight vector addresses starting from the highest priority. (b) What should be done in Fig. 11-14 to make the four VAD values equal to 76, 77, 78 and 79?
**Answer**
(a) Highest priority I0 → xyz = 000, then 001 … 111:
10100000, 10100100, 10101000, 10101100, 10110000, 10110100, 10111000, 10111100 (A0H, A4H, A8H, ACH, B0H, B4H, B8H, BCH).
(b) 76 = 0100 1100, 77 = 0100 1101, 78 = 0100 1110, 79 = 0100 1111 → the upper six bits are **010011** for all, the last two are 00–11. So set the six fixed bits of the VAD register to 010011 and keep x y as the two low bits: **VAD = 010011xy**.
**End**

#### Q D3-T1-17 | marks 5 | origin: Mano §11-7 (Fig. 11-20) | role: test
What is an input–output processor (IOP)? Explain CPU–IOP communication.
**Answer**
**IOP:** a processor with direct memory access capability that communicates with I/O devices; it combines the interface logic with DMA. The computer is split into memory, CPU and IOP. The IOP fetches and executes its own instructions (**commands**) from memory; it gathers data at the device rate and format (e.g. packs four bytes into one 32-bit word) and transfers to memory by stealing memory cycles. The CPU is master, the IOP slave; the memory acts as a message centre.

**CPU–IOP communication:**
1. CPU sends an instruction to test the IOP path → IOP puts a status word in memory.
2. CPU checks the status word; if OK, sends "start I/O" with the address of the IOP program in memory.
3. CPU continues with another program; IOP accesses memory for its program and conducts the I/O transfers using DMA, preparing a status report.
4. Transfer complete → IOP interrupts the CPU.
5. CPU requests the IOP status → IOP transfers the status word to memory → CPU checks it for correct transfer and continues.
**End**

# D3-T2 Memory organization

## Definitions
- **Main memory** — the memory unit that communicates directly with the CPU; **auxiliary memory** — backup storage (magnetic disks, tapes) for information not currently used. [src: Mano §12-1 p.445]
- **Memory hierarchy** — all storage devices from slow, high-capacity auxiliary memory, to faster main memory, to a smaller and faster cache; goal: highest possible average access speed at minimum total cost. As capacity increases, cost per bit falls and access time rises. [src: Mano §12-1 p.446–447]
- **Cache memory** — very-high-speed small memory between CPU and main memory that holds the currently used parts of programs and data, compensating for the speed difference between main memory and processor logic. The CPU directly accesses cache and main memory, not auxiliary memory. [src: Mano §12-1 p.446–447]
- **SRAM / DRAM** — static RAM: internal flip-flops, valid while power is on, shorter read/write cycles; dynamic RAM: charge on capacitors, must be refreshed every few ms, lower power and larger capacity per chip. [src: Mano §12-2 p.448]
- **ROM / bootstrap loader** — ROM holds programs permanently resident and constant tables; it holds the bootstrap loader, the initial program that starts the software when power is turned on (RAM is volatile). [src: Mano §12-2 p.448–449]
- **Memory address map** — table giving the address range assigned to each chip. [src: Mano §12-2 p.450]
- **Access time / transfer rate** (auxiliary memory) — access time = seek time + transfer time; transfer rate = characters or words per second after positioning. [src: Mano §12-3 p.454]
- **Associative memory (CAM)** — memory accessed by content, simultaneously and in parallel, not by address; registers: argument A, key K (mask), match M (one bit per word); costlier than RAM because each cell has match logic. [src: Mano §12-4 p.456–457]
- **Locality of reference** — over a short interval, the addresses generated by a program refer to a few localized areas of memory repeatedly. [src: Mano §12-5 p.462] **Temporal** locality: a recently used item (loop, subroutine) is used again soon → keep it in cache. **Spatial** locality: items near a used address (sequential code, arrays) are used soon → bring in a whole block. [src: chat-pack §8.6; Mano §12-5 p.462 loops/arrays]
- **Hit / miss / hit ratio** — hit: word found in cache; miss: not found; hit ratio = hits ÷ (hits + misses). [src: Mano §12-5 p.463]
- **Mapping** — transformation of data from main memory to cache: associative, direct, set-associative. [src: Mano §12-5 p.463]
- **Tag / index** — direct mapping splits the n-bit address into k-bit index (addresses the cache) and (n − k)-bit tag (stored with the data and compared). [src: Mano §12-5 p.465]
- **Set** — the tag–data items in one word of a set-associative cache. [src: Mano §12-5 p.467]
- **Write-through / write-back** — write-through: main memory updated on every write, cache in parallel if it holds the word; write-back: only the cache updated, location marked by a flag and copied to memory when displaced. [src: Mano §12-5 p.469]
- **Valid bit** — per cache word; cleared at initialization, set when the word is first loaded. [src: Mano §12-5 p.469]
- **Virtual memory** — lets programmers use an address space as large as auxiliary memory; every CPU address is mapped by hardware (mapping table) from a virtual to a physical address, dynamically. [src: Mano §12-6 p.469–470]
- **Address space / memory space** — virtual addresses (set N) vs physical main-memory locations (set M); with virtual memory N > M. [src: Mano §12-6 p.470]
- **Page / block (page frame)** — equal fixed-size groups: page = group of address space, block = group of memory space. [src: Mano §12-6 p.472]
- **Page table** — one word per page: block number + presence bit (1 = page is in main memory). [src: Mano §12-6 p.472]
- **Page fault** — the program references a page still in auxiliary memory; the program is suspended until the page is brought in (by the IOP), meanwhile another program runs. [src: Mano §12-6 p.475]
- **FIFO / LRU replacement** — FIFO removes the page in memory the longest (easy; may remove pages too often); LRU removes the least recently used page (counter per page, cleared on reference, incremented periodically; highest count = LRU). [src: Mano §12-6 p.475–476; §12-5 p.468 for cache]

## Method
1. **Average access time** (Mano: on a miss the cache is checked, then main memory): t_avg = h·t_c + (1 − h)(t_c + t_m). [src: Mano §12-5 p.463 example = 200 ns; chat-pack §2 A4]
2. **Cache field sizes (Mano word-addressed):** address bits n = log₂(main-memory words); word field = log₂(block size); index = log₂(cache words) for direct mapping (= block field + word field); set-associative k-way: index = log₂(cache words ÷ k); tag = n − index; associative: whole address is stored (tag = n). [src: Mano §12-5 Figs. 12-12, 12-14, 12-15]
3. **Cache field sizes (byte-addressed, P&H form):** offset = log₂(bytes per block); sets = blocks ÷ ways; index = log₂(sets); tag = address bits − index − offset; total tag bits = tag × number of blocks. [src: chat-pack §2 A5, §8.6]
4. **Cache word length:** direct = (valid) + tag + data; k-way = k × (tag + data). [src: Mano §12-5 p.467]
5. **Paging:** line bits = log₂(page size); page bits = virtual bits − line bits; block bits = physical bits − line bits; pages = N ÷ page size; blocks = M ÷ page size. [src: Mano §12-6 p.472]
6. **Replacement trace:** a table, one column per reference, the four resident pages after each; mark faults. [src: Mano 12-21]

## DE bridge
RAM/ROM chips with CS and n address lines → 2ⁿ words are straight DE. The cache tag compare is a DE **equality comparator** (XNOR per bit, then AND); the associative-memory match line is exactly that, with the key bit ORed in. Splitting an address into tag | index | word is the "high lines select the chip, low lines select inside the chip" idea.

## Figures needed
- fig-hierarchy: DRAW Mano Fig. 12-1 — CPU ↔ Cache memory ↔ Main memory; Main memory ↔ I/O processor ↔ Magnetic disks and Magnetic tapes (auxiliary memory). Side arrow: up = faster, costlier per bit; down = larger, slower.
- fig-cache-fields: DRAW four labelled address/word boxes for Mano's example (main 32K × 12 → 15-bit address, cache 512 × 12): (1) Associative: cache word = Address 15 bits | Data 12 bits. (2) Direct, 1-word blocks: CPU address = Tag 6 | Index 9; cache word = Tag 6 | Data 12. (3) Direct, 8-word blocks: Tag 6 | Block 6 | Word 3 (Block + Word = Index 9). (4) Two-way set-associative: CPU address = Tag 6 | Index 9; cache word = Tag 6 | Data 12 | Tag 6 | Data 12 = 36 bits; cache = 512 × 36.
- fig-assoc-mem: DRAW Mano Fig. 12-6 — Argument register (A, n bits) and Key register (K, n bits) on top; below them "Associative memory array and logic, m words, n bits per word" box with Input, Read, Write lines; Match register M (m bits) on the right; Output at the bottom.
- fig-paged-vm: DRAW Mano Fig. 12-19 — virtual address register "101 | 0101010011" (page no. | line number); page number goes to a memory page table (addresses 000–111; entries: 001 → block 11 presence 1, 010 → 00 presence 1, 101 → 01 presence 1, 110 → 10 presence 1; others presence 0); table output "01 1" into memory table buffer register; block 01 + line 0101010011 into main memory address register "01 0101010011" → main memory.

## Questions

#### Q D3-T2-01 | marks 8 | origin: Mano §12-5 example (Figs. 12-10 to 12-15) | role: teach
A main memory stores 32K words of 12 bits; the cache stores 512 of these words. Explain the three cache mapping procedures — associative, direct and set-associative (set size 2) — showing the address fields and cache word format for each. Also show the fields for direct mapping with a block size of 8 words.
**Answer**
Main memory 32K = 2¹⁵ words → **15-bit address**. Cache 512 = 2⁹ words → 9 bits address the cache.

**1. Associative mapping** — the cache is an associative memory storing **both address and data**: cache word = 15-bit address + 12-bit data = 27 bits. The CPU address goes into the argument register and all stored addresses are searched in parallel. Hit → data sent to CPU; miss → word read from main memory and the address–data pair stored in cache; if full, a pair is replaced (e.g. FIFO, round-robin). Fastest and most flexible (any word anywhere) but expensive.

**2. Direct mapping** — the cache is a RAM. Address split: **index = 9 bits** (cache address), **tag = 15 − 9 = 6 bits**. Cache word = tag 6 + data 12 = 18 bits. The index reads the cache word; its stored tag is compared with the address tag: equal → hit; not equal → miss, word read from memory and stored with the new tag.
Example: cache index 000 holds tag 00, data 1220; CPU asks for 02000 (octal) → index 000, tag 02 ≠ 00 → miss → 5670 read from memory, index 000 now tag 02, data 5670.
Disadvantage: two words with the same index but different tags cannot be in cache together — hit ratio drops if both are used repeatedly.

**Direct mapping, 8-word blocks:** 512 / 8 = **64 blocks** → index 9 = **block 6 + word 3**; tag 6 is common to all 8 words of the block; on a miss the whole block of 8 words is brought in.

**3. Set-associative (2-way)** — each cache word holds **two** tag–data items under one index. Address: tag 6 | index 9. Cache word = 2 × (6 + 12) = **36 bits** → cache 512 × 36, holding 1024 main-memory words. The tag of the address is compared with both tags of the set (associative search). Hit ratio improves with set size, but word length and comparison logic grow. On a miss with a full set: random, FIFO or LRU replacement.

[[fig:fig-cache-fields|Address fields and cache word formats for the 32K × 12 / 512 × 12 example]]
**End**

#### Q D3-T2-02 | marks 2 | origin: ETE-2025-05 A4 | role: test
Determine the average access time of a computer with cache access time of 100 ns, a main memory access time of 1000 ns, and a hit ratio of 0.9.
**Answer**
On a miss the cache is checked first, then main memory: miss time = 100 + 1000 = 1100 ns.
t_avg = h·t_c + (1 − h)(t_c + t_m) = 0.9(100) + 0.1(1100) = 90 + 110 = **200 ns** (vs 1000 ns without a cache).
(If cache and memory are accessed in parallel: 0.9(100) + 0.1(1000) = 190 ns — state the assumption; Mano's text gives 200 ns.)
**End**

#### Q D3-T2-03 | marks 4 | origin: twin of ETE-2025-05 A4 | role: test
Cache access time 100 ns, main memory 1000 ns. 80% of memory requests are reads, 20% writes. Hit ratio for reads is 0.9. A write-through procedure is used. Find (a) average access time considering only reads, (b) average access time for both reads and writes, (c) hit ratio taking the writes into account.
**Answer**
(a) Reads: 0.9(100) + 0.1(100 + 1000) = 90 + 110 = **200 ns**.
(b) Write-through: every write goes to main memory = 1000 ns.
t_avg = 0.8(200) + 0.2(1000) = 160 + 200 = **360 ns**.
(c) Writes always use main memory (count as misses): hit ratio = 0.8 × 0.9 = **0.72**.
**End**

#### Q D3-T2-04 | marks 2 | origin: ETE-2025-05 A5 | role: test
Assuming a cache of 4K blocks, a 4-word block size, and a 32-bit address, find the total number of sets and the total number of tag bits for a cache that is direct mapped.
**Answer**
Byte addressing, 4-byte words → block = 4 × 4 = 16 bytes → **offset = 4 bits**.
Direct mapped → one block per set → **sets = 4K = 4096** → index = 12 bits.
Tag = 32 − 12 − 4 = **16 bits**.
Total tag bits = 16 × 4096 = **65,536 = 64 Kbits**.
(Same cache, 2-way: 2048 sets, tag 17, 69,632 bits · 4-way: 1024 sets, tag 18, 73,728 bits · fully associative: 1 set, tag 28, 114,688 bits.)
**End**

#### Q D3-T2-05 | marks 4 | origin: twin of Mano Fig. 12-14 (direct mapping with blocks) | role: test
A computer has a main memory of 64K × 16 and a cache of 1K words. The cache uses direct mapping with a block size of four words. (a) How many bits are in the tag, index, block and word fields of the address? (b) How many bits are in each cache word, including a valid bit? (c) How many blocks can the cache hold?
**Answer**
(a) 64K = 2¹⁶ → 16-bit address. Cache 1K = 2¹⁰ → **index 10 bits** = block 8 + word 2 (4 = 2² words per block). **Tag = 16 − 10 = 6 bits**.
`Tag 6 | Block 8 | Word 2`
(b) Cache word = valid 1 + tag 6 + data 16 = **23 bits**.
(c) Blocks = 1024 / 4 = **256 blocks**.
**End**

#### Q D3-T2-06 | marks 4 | origin: twin of Mano Fig. 12-15 (set-associative) | role: test
For the same memory (64K × 16 main, 1K-word cache, one-word blocks), give the address fields and the cache word length for (a) a two-way set-associative cache, (b) an associative cache.
**Answer**
(a) Two-way: cache sets = 1024 / 2 = 512 → **index 9 bits**, **tag = 16 − 9 = 7 bits**. Cache word = 2 × (7 + 16) = **46 bits** → cache 512 × 46.
(b) Associative: the full 16-bit address is stored with the data → cache word = 16 + 16 = **32 bits**, 1024 words; the CPU address (16 bits) is the argument, no index field.
**End**

#### Q D3-T2-07 | marks 5 | origin: Mano §12-1, §12-2, §12-5 | role: test
What is memory hierarchy? Why is it used? Explain locality of reference (temporal and spatial) and how it makes the cache effective. Compare RAM and ROM and state the use of the bootstrap loader.
**Answer**
**Hierarchy:** registers → cache → main memory → magnetic disk → magnetic tape. Upward: faster, smaller, costlier per bit; downward: larger, slower, cheaper. The CPU directly accesses cache and main memory; auxiliary memory is reached through the IOP (DMA, large blocks).
[[fig:fig-hierarchy|Memory hierarchy]]
**Why:** economics — the goal is the highest possible average access speed at the lowest total cost; not all information is needed at once, so unused information is kept in cheap auxiliary memory.
**Locality of reference:** over a short interval, a program's addresses refer to a few localized areas repeatedly (loops, subroutines, table look-up, arrays).
- **Temporal:** a recently referenced item is referenced again soon → keep it in cache.
- **Spatial:** addresses near a referenced one are referenced soon → transfer a whole block on a miss.
Because of locality, most requests hit the small cache (hit ratios ≥ 0.9), so the average access time approaches the cache's.
**RAM vs ROM:** RAM — read/write, volatile, holds programs and data that change (static = flip-flops, fast; dynamic = capacitors, refreshed, dense). ROM — read only, non-volatile, holds permanent programs and constant tables. **Bootstrap loader** (in ROM): at power-on the PC is set to its first address; it loads part of the operating system from disk into main memory and transfers control to it.
**End**

#### Q D3-T2-08 | marks 4 | origin: Mano §12-5 (writing into cache, replacement) | role: test
Explain write-through and write-back methods of writing into cache. Name the replacement algorithms used in associative and set-associative caches.
**Answer**
**Write-through:** main memory is updated on every write; the cache is updated in parallel if it holds the word. Advantage: main memory always holds the same data as cache — important with DMA (an I/O device always gets the latest data).
**Write-back:** only the cache location is updated; it is marked by a flag (dirty bit) and copied to main memory only when the word is removed from the cache. Reason: a word may be updated several times while in cache; only one memory write is needed.
**Replacement** (when a miss occurs and the set/cache is full): **random**, **FIFO** (item in the set longest), **LRU** (item least recently used by the CPU); FIFO and LRU need a few extra bits per cache word. Direct mapping needs no algorithm (the index fixes the place).
**End**

#### Q D3-T2-09 | marks 8 | origin: Mano §12-4 | role: test
What is associative memory? Draw its block diagram and derive the match logic for one word including the key register. Illustrate with A = 101 111100, K = 111 000000.
**Answer**
**Associative memory (CAM):** accessed by content, simultaneously and in parallel, not by address. Writing needs no address (finds an empty location); reading specifies the content (or part) and all matching words are marked. Costlier than RAM: every cell has storage plus match logic → used where search time is critical.
**Organization:** m words × n bits; argument register A (n bits), key register K (n bits, mask), match register M (m bits). Each word is compared in parallel with A; matching words set their M bit; matched words are then read in sequence.
[[fig:fig-assoc-mem|Block diagram of associative memory]]
**Example:** K = 111 000000 → only the three leftmost bits are compared.
Word 1 = 100 111100 → 100 ≠ 101 → **no match**; Word 2 = 101 000001 → 101 = 101 → **match**.
**Match logic:** bits equal: x_j = A_j F_ij + A_j′ F_ij′ (1 if both 1 or both 0).
Word equal if all x_j = 1: M_i = x₁ x₂ x₃ … x_n.
Include the key: bit j is compared only if K_j = 1 → use (x_j + K_j′): K_j = 1 → x_j; K_j = 0 → 1.
M_i = (x₁ + K₁′)(x₂ + K₂′) … (x_n + K_n′) = Π (j = 1 … n) (A_j F_ij + A_j′ F_ij′ + K_j′).
Each cell: two AND gates + one OR gate; inverters for A_j, K_j once per column; all OR outputs of a word into one AND → M_i. (K all 0 → M_i = 1 for every word; must be avoided.)
**End**

#### Q D3-T2-10 | marks 4 | origin: Mano 12-9 + 12-10 + 12-11 | role: test
(a) Obtain the complement function of the match logic of one word, showing M_i′ is a sum of exclusive-OR functions. (b) Obtain the match function including a tag bit T_i that shows whether the word is active. (c) What additional logic gives a no-match result when all key bits are 0?
**Answer**
(a) M_i = Π (A_j F_ij + A_j′ F_ij′ + K_j′). By De Morgan, M_i′ = Σ (A_j F_ij + A_j′ F_ij′ + K_j′)′ = Σ (A_j F_ij + A_j′ F_ij′)′ K_j = **Σ (j = 1 … n) (A_j ⊕ F_ij) K_j**. Logic: per bit an XOR and an AND with K_j, all into an OR → M_i′; an inverter at the end gives M_i.
(b) Only active words (T_i = 1) may match: **M_i = T_i · Π (A_j F_ij + A_j′ F_ij′ + K_j′)**.
(c) AND the match with "at least one key bit is 1": **M_i = (K₁ + K₂ + … + K_n) · Π (A_j F_ij + A_j′ F_ij′ + K_j′)** — one n-input OR gate, common to all words.
**End**

#### Q D3-T2-11 | marks 8 | origin: Mano §12-6 (Figs. 12-16 to 12-19) | role: test
Explain virtual memory. Define address space and memory space. Explain address mapping using pages with a memory page table, and the page fault. Take address space 8K, memory space 4K, page = 1K words.
**Answer**
**Virtual memory:** lets the user write programs as if a memory as large as auxiliary memory were available. Every CPU address is mapped (by hardware, a mapping table, dynamically during execution) from a **virtual address** to a **physical address** in main memory.
**Address space (N):** the set of virtual addresses generated by programs. **Memory space (M):** the set of physical main-memory locations. With virtual memory N > M. (Mano: N = 1024K = 2²⁰ → 20-bit virtual address; M = 32K = 2¹⁵ → 15-bit physical address.)
**Pages and blocks:** both spaces split into equal groups — page (address space) and block / page frame (memory space).
Example: N = 8K = 2¹³ → 13-bit virtual address; M = 4K = 2¹² → 12-bit physical; page 1K = 2¹⁰ → 8 pages, 4 blocks.
Virtual address = **page 3 bits | line 10 bits**; physical address = **block 2 bits | line 10 bits**. The line is the same in both; only page → block is mapped.
**Memory page table:** 8 words (one per page), each = block number + **presence bit**. Example: pages 1, 2, 5, 6 in blocks 3, 0, 1, 2.
Virtual address 101 0101010011 → page 5 → table word: block 01, presence 1 → physical address **01 0101010011**.
[[fig:fig-paged-vm|Memory table in a paged system]]
**Page fault:** presence bit = 0 → the page is still in auxiliary memory. The program is suspended, the OS has the IOP bring the page into main memory (replacing one by FIFO/LRU if full), another program runs meanwhile, then the original program resumes.
(The RAM page table wastes space — n pages need n words though only m blocks exist; an **associative page table** with one word per block, page no. + block no., removes the waste.)
**End**

#### Q D3-T2-12 | marks 3 | origin: twin of Mano 12-19 | role: test
An address space is specified by 24 bits and the memory space by 16 bits. (a) How many words are in the address space? (b) In the memory space? (c) If a page consists of 2K words, how many pages and blocks are there?
**Answer**
(a) 2²⁴ = **16M words** (16,777,216). (b) 2¹⁶ = **64K words** (65,536).
(c) Page = 2K = 2¹¹ words:
pages =
$$\frac{2^{24}}{2^{11}}$$
= 2¹³ = **8192**; blocks =
$$\frac{2^{16}}{2^{11}}$$
= 2⁵ = **32**
**End**

#### Q D3-T2-13 | marks 3 | origin: Mano 12-20 | role: test
A virtual memory has a page size of 1K words. There are eight pages and four blocks. The associative memory page table contains: page 0 → block 3, page 1 → block 1, page 4 → block 2, page 6 → block 0. List all virtual addresses (decimal) that cause a page fault.
**Answer**
Pages in memory: 0, 1, 4, 6. Pages **2, 3, 5, 7** are not → page fault. Page p covers addresses 1024p to 1024p + 1023:
- page 2: **2048–3071**
- page 3: **3072–4095**
- page 5: **5120–6143**
- page 7: **7168–8191**
**End**

#### Q D3-T2-14 | marks 5 | origin: Mano 12-21 | role: test
Address space 8K, memory space 4K, page and block size 1K. Page reference changes: 4 2 0 1 2 6 1 4 0 1 0 2 3 5 7. Determine the four pages resident in main memory after each reference if the replacement algorithm is (a) FIFO, (b) LRU.
**Answer**
Four blocks. F = page fault. Pages listed oldest → newest (FIFO: by load time; LRU: by last use).

(a) **FIFO**
| Ref | 4 | 2 | 0 | 1 | 2 | 6 | 1 | 4 | 0 | 1 | 0 | 2 | 3 | 5 | 7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pages | 4 | 4 2 | 4 2 0 | 4 2 0 1 | 4 2 0 1 | 2 0 1 6 | 2 0 1 6 | 0 1 6 4 | 0 1 6 4 | 0 1 6 4 | 0 1 6 4 | 1 6 4 2 | 6 4 2 3 | 4 2 3 5 | 2 3 5 7 |
| Fault | F | F | F | F | | F | | F | | | | F | F | F | F |
Final pages **2, 3, 5, 7**; **10 faults**.

(b) **LRU**
| Ref | 4 | 2 | 0 | 1 | 2 | 6 | 1 | 4 | 0 | 1 | 0 | 2 | 3 | 5 | 7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pages | 4 | 4 2 | 4 2 0 | 4 2 0 1 | 4 0 1 2 | 0 1 2 6 | 0 2 6 1 | 2 6 1 4 | 6 1 4 0 | 6 4 0 1 | 6 4 1 0 | 4 1 0 2 | 1 0 2 3 | 0 2 3 5 | 2 3 5 7 |
| Fault | F | F | F | F | | F | | F | F | | | F | F | F | F |
Final pages **2, 3, 5, 7**; **11 faults**.
**End**

#### Q D3-T2-15 | marks 8 | origin: A3 Q8 (= Mano 12-5) | role: test
A computer employs RAM chips of 256 × 8 and ROM chips of 1024 × 8. The system needs 2K bytes of RAM, 4K bytes of ROM, and four interface units, each with four registers. A memory-mapped I/O configuration is used. The two highest-order bits of the address bus are 00 for RAM, 01 for ROM, and 10 for interface registers. (a) How many RAM and ROM chips are needed? (b) Draw a memory-address map. (c) Give the address range in hexadecimal for RAM, ROM and interface.
**Answer**
(a) RAM chips = 2048 / 256 = **8**; ROM chips = 4096 / 1024 = **4**; interface registers = 4 × 4 = 16.
Address: largest block ROM 4K = 2¹² → 12 bits + 2 select bits → **14-bit address** (A13–A0).
(b), (c)
| Component | Hex range | A13 A12 | A11 A10 A9 A8 | Inside |
|---|---|---|---|---|
| RAM 1–8 | **0000–07FF** | 0 0 | 0, then A10–A8 → 3 × 8 decoder (chip) | A7–A0 in each chip |
| ROM 1–4 | **1000–1FFF** | 0 1 | A11–A10 → 2 × 4 decoder (chip) | A9–A0 in each chip |
| Interface 1–4 | **2000–200F** | 1 0 | 0 | A3–A2 select unit, A1–A0 select register |
**End**
