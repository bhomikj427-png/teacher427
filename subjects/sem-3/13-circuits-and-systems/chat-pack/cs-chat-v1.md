# Circuits and Systems (ECE2107) ETE — chat file v1 (30 Nov 2026)
This file is the truth authority: answer from it, and say so before adding anything not in it. The ETE is on **1 Dec 2026**. The goal is to **score**, not to cover everything. The numerical answers were checked by `verify_cs.py` (208 checks, 0 failed: each circuit solved from scratch by KCL, each time answer compared with the s-domain solve).

## Missing — ask Bhomik (assumptions in force until he answers)
1. **Past papers / this year's pattern.** None exist for ECE2107: no past ETE, no MTE paper, no hand-out. Assumed until confirmed: **3 h, 80 marks, sections A–D**, shaped like this semester's sister papers (CAP, DSA): A = 6 short answers (~16 marks) · B = 4 × 8 · C = 2 × 8–10 · D = 1 × 12–16.
2. **Syllabus.** The ETE syllabus image is attached to the subject (six units, all in §T). How marks split across units is **not known**. The MTE syllabus covered units 1–3 (plus Laplace for first-order circuits only). AC power, resonance, full Laplace circuits and two-ports came after it, so they haven't been examined yet; that's why they rank high here. This is an estimate.
3. **Calculator.** Unknown → assume not allowed. So keep answers as fractions, use rectangular form or 3-4-5 triangles, and leave $$e^{-x}$$, $$\sqrt{\ }$$ and $$\tan^{-1}$$ unevaluated.
4. **Class notes after transients.** The notes stop at first-order circuits. Units 4–6 come from the two books the professor named.
5. **One open question on the class Thévenin problem** (Q1): the source "2I" is read as 2 kΩ × I. A classmate's notes use 2 Ω and get 5.0025 V. State the unit you assume on the answer sheet.

---

## How to teach Bhomik (follow every message)
0. **The trunk first.** At the start of a fresh session, recap the trunk (§T) in 5 lines with its table. Skip this if Progress says it's done.
1. **The picture before the steps.** Before any solution, give 3–5 plain lines on what the parts are and what each one does. Define every symbol the first time it appears.
2. **A diagram in every message.** Draw it with the inline diagram tool (SVG). Use tables for comparisons and step-by-step states. Never ASCII art, and never put math in code blocks; typeset all math with $$.
3. **Bridge from what he already knows.** Bhomik is solid in digital electronics. Use a DE twin where a real one exists: L and C = a **flip-flop** (it holds its value across the switching instant; what it holds is the initial condition) · a two-port = a **black box found by its truth table** (try one input at a time, record the outputs; 4 numbers describe it) · cascaded two-ports = **modules chained output to input** (matrices multiply). Don't force one where it doesn't fit.
4. **The exam answer as a two-column table:** **Write** (exact words for the answer sheet) | **Why** (plain meaning).
5. **Beats.** One idea per beat. End with a 2-minute **Try** with its answer right below it. Escalate each beat. Questions teach; they never test cold.
6. **Nothing is done until Bhomik says it clicked.** If he's lost, ask which beat broke and restart from that beat only.
7. **No rote.** He can't memorise lists, but formulas are fine. Derive everything from the trunk facts. Pure-memorisation items (theorem statements and limitations, element classification, lumped vs distributed, reciprocity/symmetry table) only if time is left.
8. **Flow over coverage.** Keep it short and high-signal, with no narration or attention hooks. If he's frustrated or stuck, stop generating and ask one question about the mode he wants. Pacing signal he can send: **easy / ok / hard / stuck**.
9. **Known weak spots in this subject.** (a) In circuit steps he loses *what we are doing and why*: name the move first ("KCL at A"), then do it. (b) Phasors, $$j$$ and angles are new: do the AC warm-up (Q6, beat 0) before any AC question. (c) Mark every sign and arrow on the diagram before writing any equation. (d) Dependent sources: write the controlling quantity in node voltages first, and never switch the source off.

## Switching to a new session
When Bhomik says "handoff", don't write a separate summary. Rewrite this file's **Progress** table (each topic: clicked / taught but not confirmed / not started, plus where he got stuck) and **What worked / what failed**, then send the full updated file. He attaches it to the new chat and says "start". The new session reads Progress and starts at its "Next" topic.

## What worked / what failed
- **Worked (every subject so far):** one trunk lens for the whole subject; a physical picture first; a diagram in every reply; Write | Why tables; confirming his own model with a diagram that settles it; a fast exam question straight after a short picture; Tries with the answers right below; short beats with the easy/ok/hard/stuck signal; `/layer-deeper` when he keeps asking "but why".
- **Failed (every subject so far):** dumping a full solution at once; text without diagrams; describing parts that aren't drawn; jargon; several new ideas in one message; calling a topic "done" after covering it; long messages; going too slow on easy material.
- **This subject:** 21 Oct: a bare worked solution to a superposition problem failed ("i dont understand what we are doing and why we are doing it"). Asking for How / What / Why per step was his own fix.

---

## T. The trunk — every element is an impedance; write KCL; solve; convert back
> **What this subject is:** finding voltages and currents in a circuit, when the input is constant, sinusoidal, or suddenly switched.
> **The facts everything derives from:** (1) every element obeys $$V = Z\,I$$, with $$Z_R = R,\ Z_L = sL,\ Z_C = \dfrac{1}{sC}$$ · (2) **KCL**: currents leaving a node add to 0 (or **KVL**: voltages round a loop add to 0) · (3) inductor current and capacitor voltage **cannot jump**, because $$v = L\,\dfrac{di}{dt}$$ and $$i = C\,\dfrac{dv}{dt}$$ would need to be infinite.
> Each topic is those facts with a different $$s$$: DC steady state is $$s = 0$$ (L = wire, C = gap), AC steady state is $$s = j\omega$$, and switching keeps $$s$$ general (Laplace) plus fact 3 for the starting values.

| Topic (syllabus unit) | Which facts | The organised move / the formula |
|---|---|---|
| Nodal, mesh, source transformation (1) | 2 | unknown = node voltages: $$\sum \dfrac{V_A - V_{other}}{Z} = 0$$; or unknown = loop currents |
| Superposition (2) | 1 is linear | one source at a time, add the answers |
| Thévenin / Norton (2) | 1 is linear, so any box is a line $$V = V_{Th} - Z_{Th} I$$ | two points on the line: open ($$V_{oc}$$) and short ($$I_{sc}$$); $$Z_{Th} = V_{oc}/I_{sc}$$ |
| Maximum power (2) | Thévenin + maximise $$P$$ | $$R_L = R_{Th}$$, $$P = \dfrac{V_{Th}^2}{4R_{Th}}$$; AC: $$Z_L = Z_{Th}^*$$ |
| First order (3) | 3 | start, finish, $$\tau$$: $$x = x(\infty) + [x(0^+) - x(\infty)]e^{-t/\tau}$$ |
| Second order RLC (3) | 1 + 3 | loop impedance = 0 gives $$s^2 + 2\alpha s + \omega_0^2 = 0$$; its roots are the shape |
| Phasors and AC power (4) | 1 at $$s = j\omega$$ | $$S = V I^* = P + jQ$$ (rms) |
| Resonance (4) | 1 at $$s = j\omega$$ | set the imaginary part of $$Z$$ (or $$Y$$) to 0 |
| Laplace circuits (5) | 1 + 2 + 3 | L adds a source $$L\,i(0^-)$$; C adds a source $$\dfrac{v(0^-)}{s}$$; then KCL |
| Transfer function, response (5) | 1 | $$H = \dfrac{out}{in}$$ with zero start; output = $$\mathcal{L}^{-1}\{H\cdot input\}$$ |
| Two-ports (6) | 1 + 2, two ports | write KVL/KCL at both ports, read off the 4 coefficients |

---

## Example flow — copy this rhythm
Diagrams are described in [brackets]; in a session, actually draw them.

**Reply A (opening a fresh session: the trunk)**
> A circuit is a set of nodes (junctions, each at one voltage) joined by elements. Every element lets through current = voltage difference ÷ impedance (its "resistance", which depends on $$s$$ for L and C). Current can't pile up at a node, so it adds to zero. [diagram: node A joined by 2 Ω to a 10 V source, 4 Ω to ground, 2 Ω to a 4 V source; three arrows leaving A] **Try:** write KCL at A and find $$V_A$$. → $$\dfrac{V_A-10}{2}+\dfrac{V_A}{4}+\dfrac{V_A-4}{2}=0 \Rightarrow V_A = 5.6\text{ V}$$

**Reply B (confirming or correcting his model with a diagram that settles it)**
> "Not quite: the inductor is not a wire at $$t=0^+$$. It keeps its old current." [diagram: three snapshots side by side, $$0^-$$: L as a wire carrying 5 A; $$0^+$$: L drawn as a 5 A current source; $$\infty$$: L as a wire carrying 2 A]
> | Write | Why |
> |---|---|
> | $$i(0^+) = i(0^-) = 5$$ A | a jump would need infinite voltage |
> | $$i(\infty) = \dfrac{10}{2+3} = 2$$ A | long after, nothing changes, so $$L\,di/dt = 0$$: a wire |
> **Try:** $$R$$ seen by L is 5 Ω and $$L = \tfrac13$$ H. Write $$i(t)$$. → $$2 + 3e^{-15t}$$ A

**Don't do this:** a full solution dumped in one message, no diagram, the topic then called "done".

---

## Progress (30 Nov 2026) — read this first
| Topic | State |
|---|---|
| Trunk recap | not started |
| Q1 Thévenin/Norton with a dependent source + max power | not started |
| Q2 Switched circuits: first order, Laplace with initial conditions | not started |
| Q3 Two-port parameters | not started |
| Q4 RLC damping | not started |
| Q5 Nodal and mesh | not started |
| Q6 AC warm-up, AC power | not started |
| Q7 Resonance | not started |
| Q8 AC Thévenin + maximum power | not started |
| Q9 Transfer function, system response | not started |
| Q10 Inverse Laplace | not started |
| Q11 Superposition | not started |
| Q12 Interconnection of two-ports | not started |
| Q13 Impulse, ramp, sinusoidal inputs | not started |
| Q14 Section A one-liners | not started |
| Q15 Derivations | not started |
| Q16 Theory statements | not started |

**Recommended next (marks per minute):** Trunk → Q5a (15 min, KCL skill) → Q1 → Q2 → Q10 → Q3 → Q4 → Q6 → Q7 → Q9 → Q8 → Q11 → Q12 → Q14 → Q15 → Q13 → Q16.
**Only 4 hours:** Q5a, Q1, Q2, Q3 (Z and T), Q4, Q6, Q7, Q14.

---

## Q. Exam question bank — ranked by chance × marks (work top to bottom)
No past paper exists, so "Seen in" lists what the professor put on the board, the named books, and **WBUT** (another university's 2011–13 papers on the same topics, printed in the named book). It is weaker evidence than a MUJ paper. The order goes from logical (least memory) to memory-heavy: **Q1–Q5** are pure method, **Q6–Q13** need a few formulas, **Q14–Q16** are memory.

| Rank | Question type | Marks (est.) | Seen in | Rote load | Minutes today |
|---|---|---|---|---|---|
| Q1 | Thévenin/Norton with a dependent source + maximum power | 8–16 | class p.11 (longest board question), theorems assignment, WBUT | low | 40 |
| Q2 | Switched circuit: find i(t) or v(t), step-wise and by Laplace | 8–16 | class p.19–23, WBUT 2011 Q4 + Q8(c, 10 marks), 2012 Q10(b) | low | 50 |
| Q3 | Z, Y, h, T of a network; convert; terminated two-port | 8–16 | unit 6; WBUT 2011 (2 Qs), 2012 (2 Qs), 2013 (2 Qs) | low–med | 50 |
| Q4 | RLC: classify, find v(t) | 8–12 | MTE syllabus item 7, Sadiku 8 | low–med | 35 |
| Q5 | Nodal / mesh (dependent source, supernode, supermesh) | 8 | unit 1; used inside Q1–Q3 | low | 35 |
| Q6 | AC power: P, Q, S, pf; pf correction | 8 | unit 4, Sadiku 11 | med | 40 |
| Q7 | Series/parallel resonance: ω₀, Q, B, half-power | 8 | unit 4, Sadiku 14 | med | 30 |
| Q8 | AC Thévenin + conjugate match | 8 | class p.16, theorems assignment | med | 25 |
| Q9 | Transfer function, impulse/step response | 8 | unit 5, WBUT 2011 Q10(b, 6 marks) | med | 25 |
| Q10 | Inverse Laplace by partial fractions | 4–6 | unit 5, WBUT 2012 Q10(a); needed by Q2 | med | 25 |
| Q11 | Superposition (DC; DC + AC) | 5–8 | class p.7, p.9 | low–med | 20 |
| Q12 | Interconnected two-ports | 5–8 | unit 6, WBUT 2012 Q8(c, 4 marks) | med | 20 |
| Q13 | First-order response to impulse, ramp, sinusoid | 5–8 | unit 3 names them; set 2 p.22 | med | 20 |
| Q14 | Section A one-liners | ~16 in total | all units | med | 25 |
| Q15 | Derivations (max power, half-power, AD − BC = 1) | 4–7 each | class p.13; WBUT 2013 Q2, Q7(a) | med | 25 |
| Q16 | Theory statements, limitations, classification | 2–5 each | class p.1–3, p.6, p.10, p.15 — *only if time is left* | high | 20 |

### Q1. Thévenin/Norton with a dependent source + maximum power (8–16 marks)
**Question (class p.11):** "Find the load current using Thévenin's theorem." 10 V source → 2 kΩ (current $$I$$, flowing right) → node A. From A down: 2 kΩ in series with a dependent voltage source $$2I$$ (+ on top) to ground. From A right: 2 kΩ → node B. Load $$R_L = 1$$ kΩ from B to ground. *(Units: V, mA, kΩ, so $$2I$$ means 2 kΩ × I.)* Extended: find $$R_L$$ for maximum power, and that power.

**Picture.** Any box of sources and resistors, seen from two terminals, acts like one voltage source $$V_{Th}$$ behind one resistor $$R_{Th}$$. With nothing connected you see $$V_{Th}$$ (no current, so no drop). With the terminals shorted, the current is $$V_{Th}/R_{Th}$$. So two easy measurements, open and short, give both numbers. A dependent source (diamond) is not free: its value follows $$I$$, so it stays on always.

**Diagram spec.** [1: full circuit with $$I$$ arrow, + on top of the diamond, nodes A, B labelled] [2: load removed; note "0 current in the right 2 kΩ, so $$V_B = V_A$$"] [3: B shorted to ground, $$I_{sc}$$ arrow down through the short] [4: $$V_{Th}=20/3$$ V, $$R_{Th}=8/3$$ kΩ, $$R_L$$]

**Exam answer.**
| Write | Why |
|---|---|
| Remove $$R_L$$. $$I = \dfrac{10 - V_A}{2}$$, so $$2I = 10 - V_A$$ | put the controlling current in terms of the node voltage first |
| KCL at A: $$\dfrac{10 - V_A}{2} = \dfrac{V_A - 2I}{2} \Rightarrow 10 - V_A = V_A - (10 - V_A)$$ | all the current arriving goes down; none goes right |
| $$V_A = V_{Th} = \dfrac{20}{3} = 6.67$$ V | no current, so no drop across the right 2 kΩ |
| Short B. KCL at A: $$\dfrac{10 - V_A}{2} = \dfrac{V_A - (10 - V_A)}{2} + \dfrac{V_A}{2}$$ | now current also goes right, into the short |
| $$10 - V_A = 3V_A - 10 \Rightarrow V_A = 5$$ V, $$I_{sc} = \dfrac{5}{2} = 2.5$$ mA $$= I_N$$ | short-circuit current is the Norton current |
| $$R_{Th} = \dfrac{V_{Th}}{I_{sc}} = \dfrac{20/3}{2.5} = \dfrac{8}{3}$$ kΩ | slope of the line joining open and short |
| $$I_L = \dfrac{20/3}{8/3 + 1} = \dfrac{20}{11} = 1.82$$ mA | one loop now |
| Max power: $$R_L = R_{Th} = \dfrac83$$ kΩ, $$P_{max} = \dfrac{V_{Th}^2}{4R_{Th}} = \dfrac{25}{6} = 4.17$$ mW | half of $$V_{Th}$$ lands on the load; $$P = (V_{Th}/2)^2/R$$ |

**The three cases for $$R_{Th}$$.** No dependent source: switch sources off (voltage source → wire, current source → gap) and combine resistors. Dependent + independent sources: $$V_{oc}/I_{sc}$$. Only dependent sources: $$V_{Th} = 0$$; push in 1 A, read the voltage.

**Try 1 (Sadiku PP 4.9):** 6 V → 5 Ω → node M → 3 Ω (current $$I_x$$ right) → node a → 4 Ω to ground. A dependent current source $$1.5I_x$$ feeds **into** M from ground. Find the Thévenin equivalent at a. → Open: $$I_x = V_a/4$$, $$V_M = 1.75V_a$$; KCL at M: $$\dfrac{6 - 1.75V_a}{5} + 1.5I_x = I_x \Rightarrow V_{Th} = \dfrac{16}{3}$$ V. Short: $$I_x = V_M/3 \Rightarrow V_M = 36$$ V, $$I_{sc} = 12$$ A. $$R_{Th} = \dfrac49$$ Ω. (Maximum power: 16 W.)

**Try 2 (Norton, Sadiku PP 4.12):** 10 A into the left node L; 6 Ω from L to ground; a dependent source $$2v_x$$ from L (+) to a (−); 2 Ω from a to ground, with $$v_x$$ across it. → Short a: $$v_x = 0$$, the dependent source becomes a wire, $$I_N = 10$$ A. Open: $$V_L = 3v_x$$, $$10 = \dfrac{3v_x}{6} + \dfrac{v_x}{2} \Rightarrow v_x = 10$$ V. $$R_N = 1$$ Ω.

**Try 3 (only dependent, Sadiku PP 4.10):** Terminal a to ground: 15 Ω. Also from a: a dependent source $$4v_x$$ (− at a), then 10 Ω, then 5 Ω to ground with $$v_x$$ across the 5 Ω. → Push in 1 A; $$i$$ down the branch: $$v_x = 5i$$, $$V_a = 15i - 20i = -5i$$, $$1 = \dfrac{V_a}{15} + i \Rightarrow V_a = -7.5$$ V. $$V_{Th} = 0$$, $$R_{Th} = -7.5$$ Ω (negative is allowed: a dependent source can supply power).

**Try 4 (no dependent source + source transformation, Sadiku PP 4.8):** 12 V → 6 Ω → node; 2 A into that node; node → 6 Ω → a; 4 Ω from a to ground; load 1 Ω at a. → 12 V with 6 Ω becomes 2 A ∥ 6 Ω; 2 + 2 = 4 A ∥ 6 Ω becomes 24 V with 6 Ω; plus 6 Ω = 12 Ω. $$V_{Th} = 24\cdot\dfrac{4}{16} = 6$$ V, $$R_{Th} = 12 \parallel 4 = 3$$ Ω, $$I = 1.5$$ A.

**Try 5 (class p.16):** 10 V, 10 kΩ in series, variable $$R_L$$. Find $$R_L$$ for max power, source power, load power, efficiency, load voltage. → 10 kΩ; 5 mW; 2.5 mW; 50 %; 5 V. (Class p.17, with 5 kΩ: 5 kΩ, 5 mW, 50 %.)

**Trap:** count $$I_{sc}$$ from a to b through the short, or the sign of $$R_{Th}$$ is lost. $$P_{max} = V_{Th}^2/4R_{Th}$$, not $$/2R_{Th}$$.

### Q2. Switched circuits: first order, then Laplace with initial conditions (8–16 marks)
**Question (WBUT 2011 Q8(c), 10 marks):** "In the circuit shown below, determine the current i(t) when the switch is changed from position 1 to 2 at t = 0. Find the steady-state current using final-value theorem." Switch position 1: 10 V battery; position 2: 50 V battery (same polarity). The switch feeds 10 Ω in series with 0.5 H.

**Picture.** Before the switch moves, everything is settled: L is a wire, so a steady current flows. L acts like a flip-flop: at the switching instant it **holds** that current. After the switch, the current slides exponentially from the held value to the new settled value. How fast depends on $$\tau = L/R$$ ($$RC$$ for a capacitor), where $$R$$ is the Thévenin resistance that L or C sees. Laplace gives the same result by algebra: the held current appears as an extra source $$L\,i(0^-)$$.

**Diagram spec.** [1: $$0^-$$ circuit, L as a wire] [2: $$0^+$$ circuit, L as a current source of the held value] [3: s-domain circuit: $$50/s$$, 10, $$0.5s$$, extra source $$0.5\times1$$ aiding the current] [4: exponential curve from 1 A to 5 A, mark $$\tau$$]

**Exam answer.**
| Write | Why |
|---|---|
| $$t = 0^-$$: L is a short, $$i(0^-) = \dfrac{10}{10} = 1$$ A | settled DC: $$di/dt = 0$$ |
| $$i(0^+) = i(0^-) = 1$$ A | inductor current cannot jump |
| KVL in s: $$\dfrac{50}{s} = 10\,I + 0.5s\,I - 0.5(1)$$ | switched DC is $$V/s$$; $$\mathcal{L}\{L\,di/dt\} = L[sI - i(0^-)]$$ |
| $$I(s) = \dfrac{100}{s(s+20)} + \dfrac{1}{s+20} = \dfrac{5}{s} - \dfrac{4}{s+20}$$ | divide by 0.5, partial fractions |
| $$i(t) = 5 - 4e^{-20t}$$ A, $$t > 0$$ | starts at 1, ends at 5 ✓ |
| Final value: $$\lim_{s\to0} sI(s) = \lim \dfrac{100 + s}{s + 20} = 5$$ A | allowed: the only pole of $$sI$$ is at −20 (left half) |
| Step-wise check: $$\tau = \dfrac{0.5}{10} = \dfrac{1}{20}$$ s, $$i = 5 + (1-5)e^{-20t}$$ ✓ | same answer, 1 line |

**Recipe (any first-order circuit).** (1) $$0^-$$: old circuit, L wire, C gap → $$i_L$$ or $$v_C$$. (2) $$0^+$$: same value. (3) $$\infty$$: new circuit, L wire, C gap. (4) $$\tau = L/R_{Th}$$ or $$R_{Th}C$$. (5) $$x = x(\infty) + [x(0^+) - x(\infty)]e^{-t/\tau}$$.

**Try 1 (Sadiku Ex 7.12):** 10 V → 2 Ω → 3 Ω → $$\tfrac13$$ H. A closed switch shorts the 3 Ω for a long time and opens at t = 0. → $$i(0)=5$$, $$i(\infty)=2$$, $$\tau=\tfrac1{15}$$: $$i = 2 + 3e^{-15t}$$ A.

**Try 2 (Sadiku PP 7.12):** 6 A source in parallel with 10 Ω; 1.5 H from there to a 5 Ω resistor that a closed switch shorts; the switch opens at t = 0. → $$i(0) = 6$$ A (the switch shorts everything through L), $$i(\infty) = 6\cdot\dfrac{10}{15} = 4$$ A, $$\tau = \dfrac{1.5}{15} = 0.1$$ s: $$i = 4 + 2e^{-10t}$$ A.

**Try 3 (class set 2 p.20):** V, switch closes at t = 0, R and C in series, C empty. Find $$v_C, v_R, I$$ at $$0^-, 0^+, \infty$$. → $$0^-$$: all 0. $$0^+$$: $$v_C = 0, v_R = V, I = V/R$$. $$\infty$$: $$v_C = V, v_R = 0, I = 0$$.

**Try 4 (class p.21–22):** 10 V switched onto 1 kΩ + 1 mH. → $$\tau = 1$$ µs, $$i = 10(1 - e^{-t/1\mu s})$$ mA; $$I(s) = \dfrac{10^4}{s(s+10^6)}$$.

**Try 5 (class p.22, switch opens):** 10 V, 1 kΩ, 1 mH in series, switch opens at t = 0. → $$I_L(0^-) = I_L(0^+) = 10$$ mA. In one series loop R must carry the same current, so "$$I_R(0^+) = 0$$" can't be literally true; with no path the ideal circuit has a voltage spike. If R–L is left closed on itself: $$i = 10e^{-t/1\mu s}$$ mA.

**Try 6 (WBUT 2011 Q4):** 10 V through 10 Ω charges 10 µF (switch at 1, settled); the switch moves to 2, which puts another 10 Ω in place of the battery. Find the loop current. → $$v_C(0) = 10$$ V, loop resistance 20 Ω, $$\tau = 200$$ µs: $$|i| = 0.5e^{-5000t}$$ A, flowing **out of** C. (Trap: the book prints +0.5 for a current drawn into C's side; its own KVL gives −0.5 in that direction. State your arrow.)

**Second beat: Laplace with two stores (Sadiku Ex 16.4, 8+ marks).** "Find the value of the voltage across the capacitor assuming that $$v_s(t) = 10u(t)$$ V and assume that at t = 0, −1 A flows through the inductor and +5 V is across the capacitor." $$v_s$$ → $$\tfrac{10}{3}$$ Ω → node 1; 5 H (current down) and 0.1 F from node 1 to ground. [diagram: s-domain circuit: $$10/s$$, $$10/3$$, $$5s$$ in parallel with a current source $$i(0)/s$$ down, C branch = $$10/s$$ in series with a source $$5/s$$]

| Write | Why |
|---|---|
| $$\dfrac{V_1 - 10/s}{10/3} + \dfrac{V_1}{5s} + \dfrac{-1}{s} + \dfrac{V_1 - 5/s}{10/s} = 0$$ | KCL leaving node 1: R, L, L's held current, C |
| $$0.1\left(s + 3 + \dfrac{2}{s}\right)V_1 = \dfrac3s + \dfrac1s + 0.5$$ | collect $$V_1$$ |
| $$V_1 = \dfrac{5s + 40}{(s+1)(s+2)} = \dfrac{35}{s+1} - \dfrac{30}{s+2}$$ | cover-up: at −1, $$35/1$$; at −2, $$30/(-1)$$ |
| $$v(t) = (35e^{-t} - 30e^{-2t})u(t)$$ V | check: $$v(0) = 5$$ ✓, $$v(\infty) = 0$$ ✓ (L shorts DC) |

**Try 7 (PP 16.4):** same circuit, inductor current. → $$I = \dfrac{V_1}{5s} - \dfrac1s$$: $$i = 3 - 7e^{-t} + 3e^{-2t}$$ A.
**Try 8 (Ex 16.1):** $$u(t)$$ → 1 Ω → node with $$\tfrac13$$ F to ground → 5 Ω → 1 H to ground; $$v_o$$ across L; zero start. → $$V_o = \dfrac{3}{s^2 + 8s + 18}$$, $$v_o = \dfrac{3}{\sqrt2}e^{-4t}\sin\sqrt2 t$$ V.
**Try 9 (Ex 16.2):** $$10e^{-t}u(t)$$ → 10 Ω → node; 10 Ω, 0.1 F and a source $$2\delta(t)$$ A (into the node) to ground; $$v_o(0) = 5$$ V. → $$V_o = \dfrac{25s+35}{(s+1)(s+2)}$$, $$v_o = 10e^{-t} + 15e^{-2t}$$ V.
**Try 10 (PP 16.6, dependent + theorems):** $$30u(t)$$ V → 1 Ω (current $$i_x$$) → node $$v_o$$ → 2 Ω to ground; from the node 1 F to a dependent source $$4i_x$$ (+ on top). Zero start. → $$V_o = \dfrac{24(s + 0.25)}{s(s + 0.3)}$$; $$v_o(0^+) = \lim_{s\to\infty}sV_o = 24$$ V; $$v_o(\infty) = \lim_{s\to0}sV_o = 20$$ V; $$v_o = 20 + 4e^{-0.3t}$$ V.
**Try 11 (Ex 16.6):** $$10u(t)$$ A into the top node; from it, a dependent source $$2i_x$$ (+ on top) in series with 5 Ω to ground, and 2 H (current $$i_x$$) to 5 Ω to ground, output across the last 5 Ω. → Thévenin at the output: $$V_{Th} = \dfrac{50}{s}$$, $$Z_{Th} = 2s + 3$$; $$V_o = \dfrac{125}{s(s+4)}$$; $$v_o = 31.25(1 - e^{-4t})$$ V.

### Q3. Two-port parameters (8–16 marks)
**Question (Sadiku PP 19.3 / 19.8 network):** "Obtain the z, y, h and transmission parameters for the T network": 2 Ω series, 4 Ω shunt, 6 Ω series.

**Picture.** A two-port is a box with an input pair ($$V_1, I_1$$) and an output pair ($$V_2, I_2$$), both currents drawn **into** the box. Four quantities, two equations, so four numbers describe the box: its "truth table". Z, Y, h and T are the same two equations rearranged: Z has V's on the left, Y has I's on the left, h has $$V_1, I_2$$, and T has the input ($$V_1, I_1$$) in terms of the output ($$V_2, -I_2$$). So never learn four tables: write KVL once, then rearrange.

**Diagram spec.** [T network, $$I_1$$ entering left, $$I_2$$ entering right, both loops meeting in the shunt 4 Ω carrying $$I_1 + I_2$$] [four boxes, each showing which two quantities are on the left]

**Exam answer.**
| Write | Why |
|---|---|
| KVL left: $$V_1 = 2I_1 + 4(I_1 + I_2) = 6I_1 + 4I_2$$ | both currents meet in the 4 Ω |
| KVL right: $$V_2 = 6I_2 + 4(I_1 + I_2) = 4I_1 + 10I_2$$ | same, from the right |
| $$[Z] = \begin{bmatrix}6&4\\4&10\end{bmatrix}$$ Ω, $$\Delta_z = 60 - 16 = 44$$ | read off the coefficients |
| $$[Y] = [Z]^{-1} = \dfrac{1}{44}\begin{bmatrix}10&-4\\-4&6\end{bmatrix}$$ S = $$\begin{bmatrix}0.2273&-0.0909\\-0.0909&0.1364\end{bmatrix}$$ | solve the same pair for the I's: swap the diagonal, negate the rest, divide by $$\Delta$$ |
| T: from the 2nd line $$I_1 = \dfrac{V_2}{4} - \dfrac{10}{4}I_2$$, so $$C = \dfrac1{z_{21}} = 0.25$$ S, $$D = \dfrac{z_{22}}{z_{21}} = 2.5$$ | T form is $$I_1 = CV_2 + D(-I_2)$$ |
| Put in the 1st: $$V_1 = 1.5V_2 - 11I_2$$, so $$A = \dfrac{z_{11}}{z_{21}} = 1.5$$, $$B = \dfrac{\Delta_z}{z_{21}} = 11$$ Ω | $$V_1 = AV_2 + B(-I_2)$$ |
| h: from the 2nd line $$I_2 = -0.4I_1 + 0.1V_2$$, so $$h_{21} = -\dfrac{z_{21}}{z_{22}} = -0.4$$, $$h_{22} = \dfrac1{z_{22}} = 0.1$$ S | h form has $$I_2$$ on the left |
| Put in the 1st: $$V_1 = 4.4I_1 + 0.4V_2$$, so $$h_{11} = \dfrac{\Delta_z}{z_{22}} = 4.4$$ Ω, $$h_{12} = \dfrac{z_{12}}{z_{22}} = 0.4$$ | |
| Check: $$z_{12} = z_{21}$$, $$AD - BC = 3.75 - 2.75 = 1$$, $$h_{12} = -h_{21}$$: reciprocal. $$z_{11} \ne z_{22}$$, $$A \ne D$$: not symmetrical | three free marks |

**Open/short definitions (write them beside the numbers):** $$z_{11} = \dfrac{V_1}{I_1}\Big|_{I_2=0}$$, $$y_{11} = \dfrac{I_1}{V_1}\Big|_{V_2=0}$$, $$h_{11} = \dfrac{V_1}{I_1}\Big|_{V_2=0}$$, $$A = \dfrac{V_1}{V_2}\Big|_{I_2=0}$$, $$B = -\dfrac{V_1}{I_2}\Big|_{V_2=0}$$. The "|" condition just kills one term of the equation.

**Shortcuts (from KVL/KCL, not memory).** T network ($$Z_a$$ series, $$Z_c$$ shunt, $$Z_b$$ series): $$Z = \begin{bmatrix}Z_a+Z_c&Z_c\\Z_c&Z_b+Z_c\end{bmatrix}$$. π network ($$Y_a$$ shunt, $$Y_c$$ bridge, $$Y_b$$ shunt): $$Y = \begin{bmatrix}Y_a+Y_c&-Y_c\\-Y_c&Y_b+Y_c\end{bmatrix}$$. So **T → start with Z; π → start with Y; chain → start with T.**

**Try 1 (WBUT 2011 Q9(b), 7 marks):** transmission parameters of the π: 2 Ω shunt, 20 Ω bridge, 2 Ω shunt. → $$Y$$: $$y_{11} = y_{22} = 0.55$$, $$y_{12} = y_{21} = -0.05$$ S. Output open: $$A = \dfrac{20+2}{2} = 11$$; $$C = 11\cdot\tfrac12 + \tfrac12 = 6$$ S. Output shorted: $$B = 20$$ Ω, $$D = \dfrac{20}{2}+1 = 11$$. $$AD - BC = 121 - 120 = 1$$ ✓, symmetrical.
**Try 2 (Ex 19.1):** T of 20, 40 (shunt), 30 Ω. → $$Z = \begin{bmatrix}60&40\\40&70\end{bmatrix}$$ Ω.
**Try 3 (PP 19.5):** h of π: 2 Ω, 3 Ω bridge, 5 Ω. → $$h_{11} = 2\parallel3 = 1.2$$ Ω, $$h_{12} = \dfrac{2}{5} = 0.4$$, $$h_{21} = -0.4$$, $$h_{22} = \dfrac{1}{5}+\dfrac{1}{5} = 0.4$$ S.
**Try 4 (Ex 19.5):** h of T: 2, 6 (shunt), 3 Ω. → $$4$$ Ω, $$\tfrac23$$, $$-\tfrac23$$, $$\tfrac19$$ S.

**Second beat: with a dependent source (WBUT 2011 Q3, 5 marks).** "Determine the Z-parameters": 2 Ω shunt at port 1; 1 Ω then a source $$3V_1$$ (+ on the left) in the top wire; 1 Ω shunt at port 2. [diagram with $$I$$ = top-wire current, right]

| Write | Why |
|---|---|
| $$I = I_1 - \dfrac{V_1}{2}$$, $$V_2 = 1\cdot(I + I_2)$$ | KCL at each port's top node |
| $$V_1 = I + 3V_1 + V_2 \Rightarrow V_1 = I + 3V_1 + I + I_2$$ | KVL along the top |
| $$-2V_1 = 2I_1 - V_1 + I_2 \Rightarrow V_1 = -2I_1 - I_2$$ | substitute $$I$$ |
| $$V_2 = I_1 - \dfrac{V_1}{2} + I_2 = 2I_1 + 1.5I_2$$ | |
| $$[Z] = \begin{bmatrix}-2&-1\\2&1.5\end{bmatrix}$$ Ω; $$z_{12}\ne z_{21}$$: not reciprocal | a dependent source breaks reciprocity |

**Try 5 (Ex 19.8):** 10 Ω series, 20 Ω shunt, then a source $$3I_1$$ (+ left) in the top wire. T parameters? → Open: $$V_1 = 30I_1$$, $$V_2 = 20I_1 - 3I_1 = 17I_1$$: $$A = \tfrac{30}{17} = 1.765$$, $$C = \tfrac1{17} = 0.0588$$ S. Short: node voltage $$= 3I_1$$, $$V_1 = 13I_1$$, $$-I_2 = \tfrac{17}{20}I_1$$: $$B = \tfrac{260}{17} = 15.29$$ Ω, $$D = \tfrac{20}{17} = 1.176$$.
**Try 6 (Ex 19.4):** 8 Ω from port 1 to node o; 2 Ω from o to ground; 4 Ω from o to port 2; a dependent current source $$2i$$ from o to port 2, $$i$$ = current in the 8 Ω. Y? → $$\begin{bmatrix}0.15&-0.05\\-0.25&0.25\end{bmatrix}$$ S.

**Third beat: terminated two-port.** Method: the box gives 2 equations, the source side gives 1, the load side gives 1. Solve.
**Try 7 (Ex 19.2):** $$z_{11}=40, z_{12}=j20, z_{21}=j30, z_{22}=50$$ Ω; $$100\angle0°$$ V at port 1; 10 Ω at port 2. → $$V_2 = -10I_2$$ gives $$I_1 = j2I_2$$, then $$I_2 = -j$$: $$I_1 = 2\angle0°$$ A, $$I_2 = 1\angle{-90°}$$ A.
**Try 8 (Ex 19.9, combines three units):** $$T = \begin{bmatrix}4&20\\0.1&2\end{bmatrix}$$; 50 V with 10 Ω at the input; find $$R_L$$ for maximum power and the power. → Open ($$I_2=0$$): $$50 - 10(0.1V_2) = 4V_2 \Rightarrow V_{Th} = 10$$ V. Source off: $$-10I_1 = 4V_2 - 20I_2$$ and $$I_1 = 0.1V_2 - 2I_2 \Rightarrow 5V_2 = 40I_2$$: $$R_{Th} = 8$$ Ω. $$P = \dfrac{100}{32} = 3.125$$ W.
**Try 9 (PP 19.9):** $$T = \begin{bmatrix}5&10\\0.4&1\end{bmatrix}$$, 14 V with 2 Ω, load 10 Ω. → $$I_1 = 1$$ A, $$I_2 = -0.2$$ A.
**Try 10 (PP 19.6):** $$h_{11}=2$$ kΩ, $$h_{12}=10^{-4}$$, $$h_{21}=100$$, $$h_{22}=10^{-5}$$ S, load 50 kΩ. Input impedance? → $$Z_{in} = h_{11} - \dfrac{h_{12}h_{21}}{h_{22} + 1/Z_L} = 1.667$$ kΩ.
**Try 11 (Chakraborty 7.2):** Z of (a) ladder 1 series, 2 shunt, 2 series, 2 shunt, 1 series; (b) 2 series, 4 shunt, 2 series, 1 shunt. → (a) $$\begin{bmatrix}7/3&2/3\\2/3&7/3\end{bmatrix}$$ (b) $$\begin{bmatrix}26/7&4/7\\4/7&6/7\end{bmatrix}$$ Ω.

**When a set doesn't exist:** a single series $$Z$$ has Y but no Z-set; a single shunt has Z but no Y-set ($$\Delta = 0$$).

### Q4. RLC: classify and find the response (8–12 marks)
**Question (textbook, MTE pack B20):** "10 V is switched onto a series R, 1 H, 1 µF circuit (at rest). Classify the response for R = 2.5 kΩ, 2 kΩ, 1.2 kΩ, 0, and find $$v_C(t)$$."

**Picture.** L and C swap energy like a mass on a spring; R is friction. Big friction: a slow creep. No friction: oscillates forever. Just enough: fastest arrival without overshoot. Two numbers decide: $$\alpha$$ (how strong the friction is) and $$\omega_0$$ (how fast it would swing freely).

**Diagram spec.** [series loop 10 V, switch, R, L, C with $$v_C$$] [one plot, four curves heading for 10 V; the undamped one swings 0–20] [s-plane: two real poles / double pole / complex pair / on the $$j\omega$$ axis]

**Exam answer.**
| Write | Why |
|---|---|
| $$I(s) = \dfrac{V/s}{R + sL + 1/sC} \Rightarrow s^2 + \dfrac{R}{L}s + \dfrac1{LC} = 0$$ | total loop impedance = 0 gives the characteristic equation |
| $$\alpha = \dfrac{R}{2L}$$, $$\omega_0 = \dfrac1{\sqrt{LC}} = 1000$$ rad/s, roots $$-\alpha \pm \sqrt{\alpha^2 - \omega_0^2}$$ | quadratic formula on $$s^2 + 2\alpha s + \omega_0^2$$ |
| Critical when $$\alpha = \omega_0$$: $$R_c = 2\sqrt{L/C} = 2$$ kΩ | the border between creep and swing |
| $$v_C(0^+) = 0$$, $$\dfrac{dv_C}{dt}(0^+) = \dfrac{i(0^+)}{C} = 0$$, $$v_C(\infty) = 10$$ | C voltage and L current can't jump |
| 2.5 kΩ: $$\alpha = 1250 > \omega_0$$, **overdamped**, roots −500, −2000: $$v_C = 10 + A_1e^{-500t} + A_2e^{-2000t}$$ | final value + two decays |
| $$A_1 + A_2 = -10$$, $$-500A_1 - 2000A_2 = 0 \Rightarrow A_1 = -\tfrac{40}{3}, A_2 = \tfrac{10}{3}$$ | the two starting conditions |
| 2 kΩ: **critical**: $$v_C = 10 - 10(1 + 1000t)e^{-1000t}$$ | equal roots: form $$(A + Bt)e^{-\alpha t}$$ |
| 1.2 kΩ: $$\alpha = 600$$, **underdamped**, $$\omega_d = \sqrt{1000^2 - 600^2} = 800$$: $$v_C = 10 - e^{-600t}(10\cos800t + 7.5\sin800t)$$ | 600-800-1000 triangle; peak 10.95 V at $$t = \pi/\omega_d = 3.93$$ ms |
| 0: **undamped**: $$v_C = 10(1 - \cos1000t)$$ | no friction |

**Parallel RLC:** KCL instead of KVL: $$\dfrac1R + \dfrac1{sL} + sC = 0$$, so $$\alpha = \dfrac1{2RC}$$, same $$\omega_0$$. (Here a **small** R damps.)

**Try 1 (Sadiku Ex 8.7, stored energy):** 24 V → R → 1 H → node; 0.25 F and, through a closed switch, 1 Ω to ground; the switch opens at t = 0. Find v(t) for R = 5, 4, 1 Ω. → $$\omega_0 = 2$$. **R = 5:** $$i(0) = 4$$ A, $$v(0) = 4$$ V, $$\dot v(0) = \dfrac{4}{0.25} = 16$$; roots −1, −4; $$v = 24 - \tfrac{64}{3}e^{-t} + \tfrac43e^{-4t}$$. **R = 4:** $$i(0) = v(0) = 4.8$$; $$v = 24 - 19.2(1 + t)e^{-2t}$$. **R = 1:** $$i(0) = v(0) = 12$$, $$\alpha = 0.5$$, $$\omega_d = 1.936$$; $$v = 24 - 12e^{-0.5t}\cos1.936t + 21.69e^{-0.5t}\sin1.936t$$ V.
**Try 2 (Ex 8.3 / PP 8.3):** (a) R = 40, L = 4, C = ¼. (b) R = 10, L = 5, C = 2 mF. → (a) $$\alpha = 5, \omega_0 = 1$$, roots −0.101, −9.899, overdamped. (b) $$\alpha = 1, \omega_0 = 10$$, $$-1 \pm j9.95$$, underdamped.
**Try 3 (Ex 8.4):** 10 V, 4 Ω, switch (closed long, opens at t = 0), then two parallel branches: 0.02 F + 3 Ω, and 6 Ω + 0.5 H. Find i in L. → $$i(0) = 1$$ A, $$v_C(0) = 6$$ V; loop of 9 Ω: $$\alpha = 9, \omega_0 = 10$$, $$\omega_d = \sqrt{19} = 4.359$$; $$\dfrac{di}{dt}(0) = \dfrac{6 - 9}{0.5} = -6$$; $$i = e^{-9t}(\cos4.359t + 0.688\sin4.359t)$$ A.
**Try 4 (PP 8.5, parallel):** R = 2, L = 0.4, C = 25 mF, $$v(0) = 0$$, $$i_L(0) = 50$$ mA. → $$\alpha = \omega_0 = 10$$, critical, $$\dot v(0) = -\dfrac{0.05}{0.025} = -2$$: $$v = -2te^{-10t}$$ V.
**Try 5 (PP 8.6, parallel):** 20 Ω, 10 H, 4 mF, $$i_L(0) = 4.5$$ A, source switched away. → $$\alpha = 6.25, \omega_0 = 5$$, roots −2.5, −10: $$v = 150(e^{-10t} - e^{-2.5t})$$ V.

**Traps:** $$\alpha = R/2L$$, not $$R/L$$. The ringing is at $$\omega_d$$, not $$\omega_0$$. Never use the one-$$\tau$$ formula on RLC.

### Q5. Nodal and mesh (8 marks)
**Question 5a (Sadiku Ex 3.2):** "Determine the voltages at the nodes." 3 A into node 1; 4 Ω between 1 and 3; 2 Ω between 1 and 2 (current $$i_x$$ from 1 to 2); 4 Ω from 2 to ground; 8 Ω between 2 and 3; a dependent source $$2i_x$$ from node 3 **down** to ground.

**Picture.** A node is a junction, all at one voltage. Give ground 0 V. For each other node: total current leaving = 0. Each resistor's current = (this node − that node)/R. That's one equation per node.

**Diagram spec.** [the circuit, nodes coloured, every arrow drawn leaving its node] [beside it, the mesh version of 5c with clockwise loops]

**Exam answer.**
| Write | Why |
|---|---|
| Node 1: $$3 = \dfrac{v_1 - v_3}{4} + \dfrac{v_1 - v_2}{2} \Rightarrow 3v_1 - 2v_2 - v_3 = 12$$ | 3 A comes in, two ways out |
| Node 2: $$\dfrac{v_1 - v_2}{2} = \dfrac{v_2 - v_3}{8} + \dfrac{v_2}{4} \Rightarrow -4v_1 + 7v_2 - v_3 = 0$$ | $$i_x$$ arrives and splits |
| Node 3: $$\dfrac{v_1 - v_3}{4} + \dfrac{v_2 - v_3}{8} = 2\cdot\dfrac{v_1 - v_2}{2} \Rightarrow 2v_1 - 3v_2 + v_3 = 0$$ | $$2i_x$$ leaves; $$i_x = (v_1 - v_2)/2$$ |
| Add 1 + 3: $$5v_1 - 5v_2 = 12$$. Add 2 + 3: $$v_1 = 2v_2$$ | $$v_3$$ cancels both times |
| $$v_1 = 4.8$$ V, $$v_2 = 2.4$$ V, $$v_3 = -2.4$$ V | |

**Try 1 (PP 3.2):** 4 A into node 1; 2 Ω 1–3; 3 Ω 1–2; 4 Ω 2–ground ($$i_x$$ down); dependent $$4i_x$$ from 3 to 2; 6 Ω 3–ground. → 32, −25.6, 62.4 V.
**Try 2 (PP 3.1):** 3 A into 1, 2 Ω 1–ground, 6 Ω 1–2, 7 Ω 2–ground, 12 A out of 2. → −6, −42 V.
**5b. Supernode (Ex 3.3):** 2 A into node 1; 2 Ω 1–ground; 10 Ω 1–2; a 2 V source between 1 and 2 (+ at 2); 4 Ω 2–ground; 7 A out of 2. → A voltage source's current is unknown, so put one bag round both nodes: $$2 = \dfrac{v_1}{2} + \dfrac{v_2}{4} + 7$$ and $$v_2 = v_1 + 2$$: $$v_1 = -7.333$$ V, $$v_2 = -5.333$$ V (the 10 Ω is inside the bag, so it doesn't matter).
**5c. Mesh (MTE pack B6):** 10 V, 2 kΩ, shunt 4 kΩ, 2 kΩ, 4 V (+ on top, opposing). → $$10 = 6i_1 - 4i_2$$, $$-4 = -4i_1 + 6i_2$$: $$i_1 = 2.2$$ mA, $$i_2 = 0.8$$ mA, middle node 5.6 V.
**5d. Mesh, dependent source (Ex 3.6):** 24 V on the left; from its top, 10 Ω ($$I_o$$ down) to node x, 24 Ω to node y; 12 Ω x–ground, 4 Ω x–y, dependent $$4I_o$$ from y (+) to ground. → $$11i_1 - 5i_2 - 6i_3 = 12$$, $$-5i_1 + 19i_2 - 2i_3 = 0$$, $$-i_1 - i_2 + 2i_3 = 0$$: $$i = 2.25, 0.75, 1.5$$ A; $$I_o = i_1 - i_2 = 1.5$$ A.
**5e. Supermesh (Sadiku §3.5):** 20 V with 6 Ω in mesh 1; a 6 A source (arrow up) in the shared branch; 10 Ω + 4 Ω in mesh 2. → Skip the shared branch: $$6i_1 + 14i_2 = 20$$ and $$i_2 = i_1 + 6$$: $$i_1 = -3.2$$ A, $$i_2 = 2.8$$ A.
**Try 3 (PP 3.5):** left mesh 45 V, 2 + 4 Ω, shared 12 Ω; right mesh 30 V (+ on top), 9 + 3 Ω. → $$i_1 = 2.5$$ A, $$i_2 = 0$$.

### Q6. AC power (8 marks)
**Beat 0 — AC warm-up (15 min, before anything AC).** A sinusoid $$V_m\cos(\omega t + \theta)$$ is a rotating arrow of length $$V_m$$ starting at angle $$\theta$$; we freeze it: $$V = V_m\angle\theta$$. $$j$$ = "turn the arrow 90° anticlockwise", so $$j\cdot j = -1$$. Put $$s = j\omega$$ in the trunk: $$Z_L = j\omega L$$ (voltage leads by 90°), $$Z_C = \dfrac{1}{j\omega C} = -\dfrac{j}{\omega C}$$ (voltage lags by 90°). Add in rectangular, multiply/divide in polar (lengths multiply, angles add). $$\sin x = \cos(x - 90°)$$. [diagram: complex plane with $$3 + j4 = 5\angle53.13°$$, and its turn by $$j$$]
**Try:** add $$4\cos(\omega t + 30°)$$ and $$5\sin(\omega t - 20°)$$. → $$4\angle30° + 5\angle{-110°} = 3.218\angle{-56.97°}$$.
**Try:** 10 V peak, ω = 1000, 1 kΩ + 1 H in series. → $$Z = 1000 + j1000$$, $$I = 7.07\angle{-45°}$$ mA.

**Question (Sadiku Ex 11.14):** "$$Z_1 = 60\angle{-30°}$$ and $$Z_2 = 40\angle45°$$ [in parallel across $$120\angle10°$$ V rms]. Calculate the total: (a) apparent power, (b) real power, (c) reactive power, and (d) pf, supplied by the source."

**Picture.** Current and voltage are two rotating arrows, $$\theta$$ apart. Only the part of the current along the voltage does work: real power $$P$$ (watts). The sideways part just sloshes in and out of L and C: reactive power $$Q$$ (VAR, + for L, − for C). $$S = P + jQ$$ is a right triangle; its hypotenuse is the apparent power (VA) and $$\cos\theta = P/|S|$$ is the power factor.

**Diagram spec.** [source with two parallel branches, $$I_1, I_2$$ marked] [power triangle: $$P$$ along, $$Q$$ up (lagging) or down (leading), $$|S|$$ hypotenuse, $$\theta$$]

**Exam answer.**
| Write | Why |
|---|---|
| $$S = VI^* = \dfrac{\lvert V\rvert^2}{Z^*}$$ (rms) | the conjugate makes the angle $$\theta_v - \theta_i$$, the difference |
| $$S_1 = \dfrac{120^2}{60\angle30°} = 240\angle{-30°} = 207.85 - j120$$ VA | capacitive: Q negative |
| $$S_2 = \dfrac{120^2}{40\angle{-45°}} = 360\angle45° = 254.6 + j254.6$$ VA | inductive: Q positive |
| $$S = 462.4 + j134.6$$ VA | complex powers add (apparent powers don't) |
| $$P = 462.4$$ W, $$Q = 134.6$$ VAR, $$\lvert S\rvert = 481.6$$ VA | |
| pf $$= \dfrac{462.4}{481.6} = 0.96$$ lagging | Q > 0, so current lags |

**Second question, pf correction (Ex 11.15):** "When connected to a 120-V (rms), 60-Hz power line, a load absorbs 4 kW at a lagging power factor of 0.8. Find the value of capacitance necessary to raise the pf to 0.95."

| Write | Why |
|---|---|
| $$Q_1 = P\tan\theta_1 = 4000\times0.75 = 3000$$ VAR | $$\cos\theta_1 = 0.8$$: 3-4-5 triangle |
| $$Q_2 = P\tan\theta_2 = 4000\times0.3287 = 1314.4$$ VAR | P unchanged, a capacitor takes no watts |
| $$Q_C = Q_1 - Q_2 = 1685.6$$ VAR | what the capacitor must cancel |
| $$C = \dfrac{Q_C}{\omega V_{rms}^2} = \dfrac{1685.6}{2\pi(60)(120)^2} = 310.5$$ µF | capacitor's $$Q = V^2/X_C = \omega CV^2$$ |

**Instantaneous and average (Ex 11.1):** $$v = 120\cos(377t + 45°)$$, $$i = 10\cos(377t - 10°)$$. → $$p = vi = 344.2 + 600\cos(754t + 35°)$$ W (use $$2\cos A\cos B = \cos(A-B) + \cos(A+B)$$); average $$P = \tfrac12V_mI_m\cos(\theta_v - \theta_i) = 344.2$$ W: the constant part.

**Try 1 (Ex 11.13):** 220 V rms → line $$4 + j2$$ → load $$15 - j10$$. → $$I = 10.67\angle22.83°$$ A; source $$2163.5 - j910.8$$; line $$455.4 + j227.7$$; load $$1708 - j1139$$ VA. Line + load = source ✓.
**Try 2 (PP 11.14):** loads 2 kW at 0.75 leading and 4 kW at 0.95 lagging, in parallel. → $$S = 6 - j0.4495$$ kVA, pf 0.9972 leading.
**Try 3 (Ex 11.12):** 12 kVA at 0.856 lagging, 120 V rms: P, Q, I, Z? → 10.27 kW, 6.204 kVAR, 100 A, $$1.2\angle31.13°$$ Ω.
**Try 4 (PP 11.12):** 100 kVAR into $$250\angle{-75°}$$ Ω: pf, $$\lvert S\rvert$$, V? → 0.2588 leading, 103.53 kVA, 5.087 kV.
**Try 5 (Ex 11.2, peak values):** $$120\angle0°$$ across $$30 - j70$$. → $$I = 1.576\angle66.8°$$, $$P = \tfrac12(120)(1.576)\cos66.8° = 37.24$$ W.
**Trap:** peak values need the ½; rms values don't.

### Q7. Resonance (8 marks)
**Question (Sadiku Ex 14.7):** "R = 2 Ω, L = 1 mH, and C = 0.4 µF [in series with $$20\sin\omega t$$]. (a) Find the resonant frequency and the half-power frequencies. (b) Calculate the quality factor and bandwidth. (c) Determine the amplitude of the current at $$\omega_0$$, $$\omega_1$$, and $$\omega_2$$."

**Picture.** L's impedance grows with frequency and points up ($$+j$$); C's shrinks and points down ($$-j$$). At one frequency they're equal and cancel: only R is left. In series that means smallest Z and biggest current; in parallel it means biggest Z and biggest voltage. Away from it the response falls; the two frequencies where power is halved (current $$\div\sqrt2$$) mark the bandwidth.

**Diagram spec.** [series loop] [three phasor sketches: below, at, above $$\omega_0$$] [current vs ω: peak 10 A at 50 krad/s, 7.07 A marked at 49 and 51, B between them]

**Exam answer.**
| Write | Why |
|---|---|
| $$Z = R + j\left(\omega L - \dfrac{1}{\omega C}\right)$$; resonance: $$\omega_0L = \dfrac1{\omega_0C} \Rightarrow \omega_0 = \dfrac1{\sqrt{LC}} = 50$$ krad/s | imaginary part = 0 |
| Half power: $$\omega L - \dfrac1{\omega C} = \pm R$$, so $$\lvert Z\rvert = \sqrt2R$$ | power halves when current $$\div\sqrt2$$ |
| $$\omega_{1,2} = \mp\dfrac{R}{2L} + \sqrt{\left(\dfrac{R}{2L}\right)^2 + \dfrac1{LC}} \approx 49, 51$$ krad/s (exact 49.01, 51.01) | solve the two quadratics |
| $$B = \omega_2 - \omega_1 = \dfrac RL = 2$$ krad/s; $$Q = \dfrac{\omega_0}{B} = \dfrac{\omega_0L}{R} = 25$$ | |
| $$I(\omega_0) = \dfrac{20}{2} = 10$$ A; $$I(\omega_1) = I(\omega_2) = \dfrac{10}{\sqrt2} = 7.07$$ A | |
| $$V_L = V_C = QV = 25\times20 = 500$$ V | bigger than the source: worth a line |

**Parallel (KCL twin):** $$Y = \dfrac1R + j\left(\omega C - \dfrac1{\omega L}\right)$$: same $$\omega_0$$, $$Q = \dfrac{R}{\omega_0L} = \omega_0RC$$, $$B = \dfrac1{RC}$$.
**Try 1 (PP 14.7):** series, R = 4 Ω, L = 25 mH, Q = 50, $$V_m$$ = 100. → $$\omega_0 = 8000$$, $$C = 0.625$$ µF, $$B = 160$$, $$\omega_{1,2} = 7920, 8080$$; $$P = 1.25$$ kW at $$\omega_0$$, 0.625 kW at the edges.
**Try 2 (Ex 14.8):** parallel, 8 kΩ, 0.2 mH, 8 µF, $$10\sin\omega t$$. → 25 krad/s, Q = 1600, B = 15.625 rad/s, $$\omega_{1,2} = 24\,992, 25\,008$$; $$P = 6.25$$ mW, 3.125 mW at the edges.
**Try 3 (PP 14.8):** parallel, 100 kΩ, 20 mH, 5 nF. → 100 krad/s, Q = 50, B = 2 krad/s, 99 and 101 krad/s.
**Try 4 (Ex 14.9, mixed circuit):** 0.1 F ∥ 10 Ω ∥ (2 H + 2 Ω). → $$\text{Im}\,Y = 0.1\omega - \dfrac{2\omega}{4 + 4\omega^2} = 0 \Rightarrow \omega_0 = 2$$ rad/s.
**Try 5 (PP 14.9):** 10 mH in series with (0.5 mF ∥ 20 Ω). → $$\omega_0 = \sqrt{\dfrac1{LC} - \dfrac1{R^2C^2}} = 435.9$$ rad/s.
**Trap:** for a mixed circuit $$1/\sqrt{LC}$$ is wrong; set Im = 0.

### Q8. AC Thévenin + maximum power (8 marks)
**Question (Sadiku Ex 11.5):** "Determine the load impedance $$Z_L$$ that maximizes the average power drawn from the circuit. What is the maximum average power?" $$10\angle0°$$ V (peak) → 4 Ω → node; $$8 - j6$$ Ω from node to ground; $$j5$$ Ω from node to the load.

**Picture.** Exactly Q1 with impedances. The load's reactance should cancel the source's reactance (resonance), then its resistance should match. So the best load is the mirror image of $$Z_{Th}$$: the conjugate.

**Diagram spec.** [circuit] [$$V_{Th}$$, $$Z_{Th} = 2.933 + j4.467$$, $$Z_L = 2.933 - j4.467$$ with the $$\pm j$$ parts crossed out]

**Exam answer.**
| Write | Why |
|---|---|
| $$Z_{Th} = j5 + 4\parallel(8 - j6) = 2.933 + j4.467$$ Ω | source off (wire), look back in |
| $$V_{Th} = 10\cdot\dfrac{8 - j6}{12 - j6} = 7.454\angle{-10.3°}$$ V | no current in $$j5$$ |
| $$Z_L = Z_{Th}^* = 2.933 - j4.467$$ Ω | cancel reactance, match resistance |
| $$P = \dfrac{\lvert V_{Th}\rvert^2}{8R_{Th}} = \dfrac{55.56}{23.47} = 2.368$$ W | peak: ½ × ¼ = ⅛ (rms: $$\lvert V\rvert^2/4R$$) |

**Try 1:** $$10\angle0°$$ V peak, ω = 1000, 1 kΩ series, 1 µF across the output. → $$V_{Th} = 7.07\angle{-45°}$$ V, $$Z_{Th} = 500 - j500$$ Ω, $$I_N = 10$$ mA, $$Z_L = 500 + j500$$ Ω, $$P = 12.5$$ mW.
**Try 2, load is a pure R (Ex 11.6):** $$150\angle30°$$ → $$40 - j30$$ → $$j20 \parallel R_L$$. → $$Z_{Th} = 9.412 + j22.35$$, $$R_L = \lvert Z_{Th}\rvert = 24.25$$ Ω, $$V_{Th} = 72.76$$ V, $$P = 39.29$$ W.
**Try 3 (PP 11.6):** $$120\angle60°$$ → $$80 + j60$$ → 90 Ω ∥ $$-j30$$ ∥ $$R_L$$. → 30 Ω, 6.863 W.
**Trap:** for a resistive load use $$\lvert Z_{Th}\rvert$$, and then $$P = \tfrac12\lvert I\rvert^2R_L$$, not the ⅛ formula.

### Q9. Transfer function and system response (8 marks)
**Question (Sadiku PP 16.7):** "The transfer function of a linear system is $$H(s) = \dfrac{2s}{s+6}$$. Find the output y(t) due to the input $$10e^{-3t}u(t)$$ and its impulse response."

**Picture.** $$H(s)$$ = output ÷ input in the s-world with nothing stored at the start. It's one multiplier for the whole circuit. An impulse has transform 1, so the impulse response is $$H$$ itself, inverted. A step is $$1/s$$, so the step response is the running total (integral) of the impulse response.

**Diagram spec.** [block: input → $$H(s)$$ → output, three rows: impulse 1, step $$1/s$$, general $$X(s)$$] [s-plane with the pole at −6]

**Exam answer.**
| Write | Why |
|---|---|
| $$Y = HX = \dfrac{2s}{s+6}\cdot\dfrac{10}{s+3} = \dfrac{20s}{(s+3)(s+6)}$$ | multiply |
| $$= \dfrac{-20}{s+3} + \dfrac{40}{s+6} \Rightarrow y = -20e^{-3t} + 40e^{-6t}$$, $$t \ge 0$$ | cover-up: $$\dfrac{-60}{3}$$, $$\dfrac{-120}{-3}$$ |
| $$h = \mathcal{L}^{-1}\left\{2 - \dfrac{12}{s+6}\right\} = 2\delta(t) - 12e^{-6t}u(t)$$ | same degree top and bottom: divide first |

**Try 1 (Ex 16.8):** current $$I_o$$ splits between ($$s + 4$$) and ($$\tfrac1{2s} + 2$$); $$V_o$$ is across the 2 Ω. $$H = V_o/I_o$$? → $$2\cdot\dfrac{s+4}{s + 6 + 1/2s} = \dfrac{4s(s+4)}{2s^2 + 12s + 1}$$. And $$I_1/I_o = \dfrac{4s+1}{2s^2+12s+1}$$.
**Try 2 (Ex 16.7):** output $$10e^{-t}\cos4t$$ for input $$e^{-t}u(t)$$. → $$H = \dfrac{10(s+1)^2}{(s+1)^2+16}$$, $$h = 10\delta(t) - 40e^{-t}\sin4t\,u(t)$$.
**Try 3 (WBUT 2011 Q10(b), 6 marks):** "The response of a network to an impulse is $$h(t) = 0.18(e^{-0.3t} - e^{-2.1t})$$. Find the response of the network to a step function using the convolution theorem." → $$y = \displaystyle\int_0^t h(\tau)\,u(t-\tau)\,d\tau = \int_0^t h\,d\tau = 0.5143 - 0.6e^{-0.3t} + 0.0857e^{-2.1t}$$ (check: $$y(0) = 0$$ ✓).
**Try 4:** RC low-pass, output across C. → $$H = \dfrac{1}{1 + sRC}$$, pole at $$-1/RC$$, step response $$1 - e^{-t/RC}$$.
**Poles in one line:** left half = dies out (stable), on the $$j\omega$$ axis = keeps oscillating, right half = blows up.

### Q10. Inverse Laplace by partial fractions (4–6 marks; needed by Q2)
**Question (WBUT 2012 Q10(a)):** "Find the inverse Laplace transform of $$F(s) = \dfrac{s+1}{s(s^2+4s+4)}$$."

**Picture.** Each pole of $$F$$ is one exponential in time. Partial fractions split $$F$$ into one piece per pole; each piece is read straight off the table. Cover-up rule: to get the number over $$(s-p)$$, cover that factor and put $$s = p$$ in the rest.

**Diagram spec.** [s-plane with poles marked, an arrow from each pole to its time piece: 0 → constant, −2 → $$e^{-2t}$$, double −2 → $$te^{-2t}$$, $$-4 \pm j3$$ → $$e^{-4t}$$ times cos/sin 3t]

**Exam answer.**
| Write | Why |
|---|---|
| $$\dfrac{s+1}{s(s+2)^2} = \dfrac As + \dfrac{B}{s+2} + \dfrac{C}{(s+2)^2}$$ | double pole needs two terms |
| $$A = \dfrac{1}{4}$$, $$C = \dfrac{-1}{-2} = \dfrac12$$ | cover-up at 0 and at −2 |
| $$A + B = 0 \Rightarrow B = -\dfrac14$$ | $$s^2$$ coefficients on both sides (top has none) |
| $$f(t) = \left(\tfrac14 - \tfrac14e^{-2t} + \tfrac12te^{-2t}\right)u(t)$$ | check $$f(0) = 0$$ ✓ |

**The only pairs needed:** $$\delta \leftrightarrow 1$$, $$u \leftrightarrow \tfrac1s$$, $$t \leftrightarrow \tfrac1{s^2}$$, $$e^{-at} \leftrightarrow \tfrac1{s+a}$$, $$te^{-at} \leftrightarrow \tfrac1{(s+a)^2}$$, $$\sin\omega t \leftrightarrow \tfrac{\omega}{s^2+\omega^2}$$, $$\cos\omega t \leftrightarrow \tfrac{s}{s^2+\omega^2}$$; times $$e^{-at}$$ = replace $$s$$ by $$s+a$$; $$f' \leftrightarrow sF - f(0^-)$$; $$\int f \leftrightarrow F/s$$.
**Try 1 (Ex 15.9):** $$\dfrac{s^2+12}{s(s+2)(s+3)}$$ → $$2 - 8e^{-2t} + 7e^{-3t}$$.
**Try 2 (PP 15.9):** $$\dfrac{6(s+2)}{(s+1)(s+3)(s+4)}$$ → $$e^{-t} + 3e^{-3t} - 4e^{-4t}$$.
**Try 3 (Ex 15.10):** $$\dfrac{10s^2+4}{s(s+1)(s+2)^2}$$ → $$1 - 14e^{-t} + 13e^{-2t} + 22te^{-2t}$$.
**Try 4 (Ex 15.11, complex poles):** $$\dfrac{20}{(s+3)(s^2+8s+25)}$$ → complete the square, $$(s+4)^2 + 3^2$$: $$2e^{-3t} - 2e^{-4t}\cos3t - \tfrac23e^{-4t}\sin3t$$.

### Q11. Superposition (5–8 marks)
**Question (class p.7–8):** "Find I through the 2 Ω by superposition." 10 V → 4 Ω → node A; 2 Ω from A to ground; 2 A source up into A. *(The board labels say 4k/2k but the working uses ohms.)*

**Picture.** The circuit is linear, so each source's effect adds. Keep one source, switch the others off (voltage source → wire, current source → gap), solve an easy circuit, repeat, add with signs.

**Diagram spec.** [full circuit] [only 10 V: current source open] [only 2 A: battery a wire, 4 ∥ 2] with the same arrow for I on all three.

**Exam answer.**
| Write | Why |
|---|---|
| 10 V alone: $$I' = \dfrac{10}{4+2} = \dfrac53$$ A | current source open |
| 2 A alone: $$I'' = 2\cdot\dfrac{4}{6} = \dfrac43$$ A | voltage source shorted, current divider |
| $$I = \dfrac53 + \dfrac43 = 3$$ A (check: nodal $$V_A = 6$$ V) | same direction, so add |

**Try 1 (DC + AC, textbook):** 10 V DC in series with $$10\cos1000t$$, driving 1 kΩ + 1 H. Steady state i? → DC: L a wire, 10 mA. AC: $$\dfrac{10}{1000 + j1000} = 7.07\angle{-45°}$$ mA. $$i = 10 + 7.07\cos(1000t - 45°)$$ mA. **Add in time, never as phasors, when frequencies differ.**
**Try 2 (class p.9, limitation):** two ideal 5 V sources in parallel across 1 kΩ. → Shorting one shorts the resistor, so each case gives 0 and the "sum" is 0 A; the true current is 5 mA. Superposition can't be applied to ideal voltage sources in parallel.
**Trap:** powers don't add; dependent sources are never switched off.

### Q12. Interconnection of two-ports (5–8 marks)
**Question (Sadiku Ex 19.14):** "Find the transmission parameters for the circuit": 4 Ω series, 1 Ω shunt, 8 Ω series, 2 Ω shunt, 6 Ω series.

**Picture.** Ports in **series** share a current and add voltages → Z matrices add. Ports in **parallel** share a voltage and add currents → Y matrices add. **Cascade**: the output of one is the input of the next → T matrices multiply, in order. Choose the set whose left side is what adds.

**Diagram spec.** [three sketches: series, parallel, cascade, with the shared quantity highlighted] [the ladder cut by a dashed line into two blocks]

**Exam answer.**
| Write | Why |
|---|---|
| Series element: $$\begin{bmatrix}1&Z\\0&1\end{bmatrix}$$; shunt: $$\begin{bmatrix}1&0\\1/Z&1\end{bmatrix}$$ | $$V_1 = V_2 + ZI$$; $$I_1 = V_2/Z + I$$ |
| $$T_a = \begin{bmatrix}5&44\\1&9\end{bmatrix}$$ (4, 1, 8) and $$T_b = \begin{bmatrix}1&6\\0.5&4\end{bmatrix}$$ (2, 6) | multiply the elements in order |
| $$T = T_aT_b = \begin{bmatrix}27&206\\5.5&42\end{bmatrix}$$ | $$AD - BC = 1134 - 1133 = 1$$ ✓ |

**Try 1 (PP 19.14):** 20 shunt, 30 series, 50 shunt, 40 series, 20 shunt, 60 series. → $$\begin{bmatrix}6.3&472\\0.425&32\end{bmatrix}$$.
**Try 2, series (Ex 19.12):** box $$Z = \begin{bmatrix}12&8\\8&20\end{bmatrix}$$ with a common 10 Ω under it; source $$V_s$$ with 5 Ω; load 20 Ω. $$V_2/V_s$$? → add 10 to all four: $$\begin{bmatrix}22&18\\18&30\end{bmatrix}$$; 0.3509.
**Try 3, parallel (Ex 19.13):** $$Y_a = \begin{bmatrix}2+j4&-j4\\-j4&3+j4\end{bmatrix}$$, $$Y_b = \begin{bmatrix}4-j2&-4\\-4&4-j6\end{bmatrix}$$ → $$\begin{bmatrix}6+j2&-4-j4\\-4-j4&7-j2\end{bmatrix}$$ S.
**Try 4 (Chakraborty 7.14):** $$T_1 = (1.5, 11, 0.25, 2.5)$$, $$T_2 = (\tfrac53, 4, 1, 3)$$, in parallel. → convert: $$y_{11} = \dfrac DB, y_{12} = y_{21} = -\dfrac1B, y_{22} = \dfrac AB$$; sum $$\begin{bmatrix}43/44&-15/44\\-15/44&73/132\end{bmatrix}$$ S.
**Try 5 (Chakraborty 7.15):** two T's (2, 1 shunt, 2) in series. → $$\begin{bmatrix}6&2\\2&6\end{bmatrix}$$ Ω.

### Q13. First-order response to impulse, ramp, sinusoid (5–8 marks)
**Question (built on the syllabus line "step, impulse, and sinusoidal inputs"):** R = 3 Ω, L = 1 H in series, at rest, driven by $$10\sin4t\,u(t)$$. Find i(t).

**Picture.** The answer has two parts: a decaying exponential (the circuit's own, at its pole $$-R/L$$) and a steady sinusoid (the phasor answer). The exponential is whatever makes i start at 0.

**Diagram spec.** [RL loop, source $$10\sin4t$$] [plot: steady sine, decaying exponential, their sum starting at 0]

**Exam answer.**
| Write | Why |
|---|---|
| $$I(s) = \dfrac{40}{(s^2+16)(s+3)}$$ | $$\mathcal{L}\{10\sin4t\} = \dfrac{40}{s^2+16}$$, divided by $$R + sL$$ |
| Coefficient at −3: $$\dfrac{40}{25} = 1.6$$ | cover-up |
| Steady part: $$\dfrac{10}{3 + j4} = 2\angle{-53.13°}$$ → $$2\sin(4t - 53.13°)$$ | phasor, 3-4-5 triangle |
| $$i(t) = 1.6e^{-3t} + 2\sin(4t - 53.13°)$$ A | at 0: $$1.6 - 1.6 = 0$$ ✓ |

**Try 1:** same RL, unit impulse. → $$I = \dfrac1{s+3}$$, $$i = e^{-3t}$$ A (the impulse makes i jump to $$1/L$$).
**Try 2:** same RL, unit ramp. → $$i = \dfrac t3 - \dfrac19 + \dfrac19e^{-3t}$$ A.
**Try 3 (set 2 p.22):** RC, τ = 1 ms, $$v_C$$ for δ, u, r. → $$\tfrac1\tau e^{-t/\tau}$$; $$1 - e^{-t/\tau}$$; $$t - \tau + \tau e^{-t/\tau}$$. Each is the integral of the one before.

### Q14. Section A one-liners (~16 marks in total)
**Question type:** one fact or a 2-line sum each. Do them as fast fire: ask, then show the answer right below.
**Picture.** Every one of them is a trunk fact at a special value.
**Diagram spec.** [a tiny sketch per item when it has a circuit]
**Exam answer.**
| Write | Why |
|---|---|
| Ideal current source: internal R = ∞; ideal voltage source: 0 | their value must not depend on the load |
| At $$0^+$$: empty C = wire, idle L = gap. At ∞ (DC): C = gap, L = wire | can't jump; then $$d/dt = 0$$ |
| After τ: 63.2 % done; after 5τ: 99.3 % | $$1 - e^{-1}$$, $$1 - e^{-5}$$ |
| $$u = \dfrac{dr}{dt}$$, $$\delta = \dfrac{du}{dt}$$ | step is the derivative of the ramp |
| Step response $$1 - e^{-at}$$ → impulse response $$ae^{-at}$$ | differentiate |
| Series RC, unit step: $$v_C = 1 - e^{-t/RC}$$ | |
| RC low-pass $$H = \dfrac1{1+RCs}$$ | divider |
| $$Z = \begin{bmatrix}0.9&0.2\\0.2&0.6\end{bmatrix}$$ → $$Y_{22} = 1.8$$ | $$0.9/\Delta$$, Δ = 0.5 |
| $$I_1 = 2V_1 + V_2$$, $$I_2 = 2V_1 + 3V_2$$ → $$z_{12} = -\tfrac14$$ Ω | $$-y_{12}/\Delta_y$$, Δ = 4 |
| Cascade → T matrices multiply | WBUT key says "Z added": **wrong** |
| Reciprocal: $$z_{12} = z_{21}$$, $$y_{12} = y_{21}$$, $$h_{12} = -h_{21}$$, $$AD - BC = 1$$ | a 2012 WBUT option prints $$h_{12} = h_{21}$$: the sign is missing |
| Symmetrical: $$z_{11} = z_{22}$$, $$y_{11} = y_{22}$$, $$A = D$$, $$\Delta_h = 1$$ | turning the box round changes nothing |
| Load matched to $$60 + j40$$ → $$60 - j40$$ Ω | conjugate |
| Efficiency at maximum power (Thévenin circuit): 50 % | same R, same current |
| Resonance: pf = 1; series: Z minimum, I maximum; parallel: Z maximum | reactances cancel |
| $$V_{rms} = V_m/\sqrt2$$; average power in a pure L or C = 0 | 90° apart |
| pf lagging = inductive (Q > 0); leading = capacitive (Q < 0) | |
| Series: $$\alpha = \dfrac{R}{2L}$$; parallel: $$\alpha = \dfrac1{2RC}$$; $$\zeta = \dfrac{\alpha}{\omega_0}$$ | |
| L = 10 mH, C = 1 µF: $$\omega_0 = 10^4$$, $$R_c = 200$$ Ω; 100 Ω under-, 500 Ω overdamped | |
| 15 V across 3 kΩ + 6 kΩ: 5 V, 10 V | divider (class p.4) |
| 12 A into 3 ∥ 6 ∥ 4 kΩ: 5.33, 2.67, 4 A | $$V = 12\times\tfrac43 = 16$$, over each R (class p.5) |
| 12 V, 2 kΩ, 4 kΩ, opposing 4 V: $$i = \tfrac43$$ mA | KVL |
| $$10\sin(2000t+30°)$$ across 3 kΩ + 7 kΩ: 3 and 7 $$\sin(2000t + 30°)$$ V | resistors don't shift phase (class p.5) |
| Ladder 3 shunt, 5 series, 7 shunt, 11 series, 13 shunt … kΩ: ≈ 2.318 kΩ | if the values continue as primes (class p.1) |
| Final-value theorem fails if $$sF$$ has a pole on the $$j\omega$$ axis or to the right | there is no final value |

**Try:** RL, $$i(0^+) = 2$$ A, $$i(\infty) = 0$$, τ = 5 ms. i at 10 ms? → $$2e^{-2} = 0.27$$ A.

### Q15. Derivations (4–7 marks each)
**Question 15a (class p.13; WBUT 2013 Q2):** "State and prove maximum power transfer theorem."
**Picture.** Small $$R_L$$: no voltage on it. Large $$R_L$$: no current through it. The peak is between, where the slope is zero.
**Diagram spec.** [$$P_L$$ vs $$R_L$$, peak at $$R_{Th}$$]
**Exam answer.**
| Write | Why |
|---|---|
| $$P_L = \left(\dfrac{V_{Th}}{R_{Th}+R_L}\right)^2R_L$$ | $$I^2R$$ |
| $$\dfrac{dP_L}{dR_L} = V_{Th}^2\dfrac{(R_{Th}+R_L) - 2R_L}{(R_{Th}+R_L)^3} = 0 \Rightarrow R_L = R_{Th}$$ | quotient rule, cancel one bracket |
| $$P_{max} = \dfrac{V_{Th}^2}{4R_{Th}}$$, η = 50 % | substitute |
| AC: $$P = \dfrac{\lvert V_{Th}\rvert^2R_L}{(R_{Th}+R_L)^2 + (X_{Th}+X_L)^2}$$ (rms). $$X_L = -X_{Th}$$ first, then $$R_L = R_{Th}$$: $$Z_L = Z_{Th}^*$$ | make the bottom smallest, then it's the DC case |

**Question 15b (WBUT 2013 Q7(a)):** "Prove that $$AD - BC = 1$$." → From Z (Q3): $$A = \dfrac{z_{11}}{z_{21}}, B = \dfrac{\Delta_z}{z_{21}}, C = \dfrac1{z_{21}}, D = \dfrac{z_{22}}{z_{21}}$$. So $$AD - BC = \dfrac{z_{11}z_{22} - (z_{11}z_{22} - z_{12}z_{21})}{z_{21}^2} = \dfrac{z_{12}}{z_{21}} = 1$$ for a reciprocal network.

**Question 15c (WBUT 2011 Q9(a)):** "Condition of reciprocity and symmetry for short-circuit parameters." → Reciprocal: source at port 1, ammeter (short) at port 2 reads the same as swapped. Source $$V_s$$ at 1, $$V_2 = 0$$: $$I_2 = y_{21}V_s$$. Source at 2, $$V_1 = 0$$: $$I_1 = y_{12}V_s$$. Equal readings: $$y_{12} = y_{21}$$. Symmetrical: the box looks the same from both sides: $$\dfrac{I_1}{V_1}\Big|_{V_2=0} = \dfrac{I_2}{V_2}\Big|_{V_1=0}$$: $$y_{11} = y_{22}$$.

**Question 15d:** "Derive the half-power frequencies and show $$\omega_0 = \sqrt{\omega_1\omega_2}$$." → $$\omega L - \dfrac1{\omega C} = \pm R \Rightarrow \omega^2 \mp \dfrac RL\omega - \dfrac1{LC} = 0$$; positive roots $$\omega_{2,1} = \pm\dfrac{R}{2L} + \sqrt{\left(\dfrac{R}{2L}\right)^2 + \dfrac1{LC}}$$. Subtract: $$B = \dfrac RL$$. Multiply (difference of squares): $$\omega_1\omega_2 = \dfrac1{LC} = \omega_0^2$$.

**Question 15e:** "Express h in terms of Y" (WBUT 2012 Q8(b), 4 marks). → $$I_1 = y_{11}V_1 + y_{12}V_2 \Rightarrow V_1 = \dfrac{1}{y_{11}}I_1 - \dfrac{y_{12}}{y_{11}}V_2$$; put in $$I_2 = y_{21}V_1 + y_{22}V_2$$: $$I_2 = \dfrac{y_{21}}{y_{11}}I_1 + \dfrac{\Delta_y}{y_{11}}V_2$$.

**Question 15f:** "Initially relaxed series RC, find i(t)" (WBUT 2011 Q8(b), 3 marks). → $$I\left(R + \dfrac1{sC}\right) = \dfrac Vs \Rightarrow I = \dfrac{V/R}{s + 1/RC}$$, $$i = \dfrac VRe^{-t/RC}$$.

**Question 15g:** "Derive $$v = L\,di/dt$$; why can't inductor current jump?" (class p.3) → $$\psi = N\phi = Li$$, $$v = \dfrac{d\psi}{dt} = L\dfrac{di}{dt}$$; a jump needs $$di/dt = \infty$$, so $$v = \infty$$. For C: $$q = Cv \Rightarrow i = C\dfrac{dv}{dt}$$.
**Try:** why does the series/parallel α differ? → KVL gives $$R/L$$, KCL gives $$1/RC$$ as the middle coefficient; each is $$2\alpha$$.

### Q16. Theory statements (2–5 marks each) — *only if time is left*
**Question (class p.1–3, 6–7, 10, 15):** state the theorem, its procedure and its limitations; classify the elements.
**Picture.** Each statement is one sentence about linearity.
**Diagram spec.** [element tree: active (independent V, I; dependent VCVS, VCCS, CCVS, CCCS) and passive (R, L, C)] [circle = independent, diamond = dependent]
**Exam answer.**
| Write | Why |
|---|---|
| **Superposition:** in a linear circuit with several sources, the response in any element is the algebraic sum of the responses to each source acting alone | linear = effects add |
| Limits: not for non-linear or unilateral circuits (diode), not for power, not for ideal voltage sources in parallel | power is squared; see Q11 |
| **Thévenin:** any linear two-terminal network = $$V_{Th}$$ (open-circuit voltage) in series with $$Z_{Th}$$. Steps: remove load, find $$V_{Th}$$, find $$Z_{Th}$$, put the load back | its V–I graph is a straight line |
| **Norton:** = $$I_N$$ (short-circuit current) in parallel with $$Z_N = Z_{Th}$$; $$I_N = V_{Th}/Z_{Th}$$ | source transformation of Thévenin |
| **KCL / KVL:** currents at a node sum to 0 / voltages round a loop sum to 0 | charge and energy are conserved |
| **Active** can supply energy (sources, amplifier); **passive** can't (R dissipates; L stores $$\tfrac12Li^2$$ in a magnetic field; C stores $$\tfrac12Cv^2$$ in an electric field) | |
| Dependent-source devices in class: VCVS = op-amp 741, CCCS = BJT BC547, VCCS = MOSFET | $$I_C = \beta I_B$$ |
| **Lumped:** size ≪ wavelength, so L and C sit at points; **distributed:** spread along the length (long transmission line) | |
| **Resonance:** inductive and capacitive reactances are equal, so the impedance is purely resistive and pf = 1 | |
| **Nodal vs mesh:** fewer nodes → nodal; fewer meshes → mesh; current sources suit nodal, voltage sources suit mesh | fewer equations |
| **Test signals** (class): δ, transform 1 (lighter spark); u, $$1/s$$ (switch); r, $$1/s^2$$ (accelerator) | |

**Try:** which device is a CCCS? → BJT.

*Verify every number, trace and program output (by hand, a script, or by running the code) before it goes into this file.*

---

## Solved papers
No ECE2107 paper exists. Keys for what does exist:

### Class board questions (the professor's own, 14)
| Q | Answer |
|---|---|
| p.1 ladder · p.4 divider · p.5 current divider · p.5 AC divider | see Q14 |
| p.7 superposition | 3 A, Q11 |
| p.9 two 5 V sources | 0 A by the rule, true 5 mA, Q11 Try 2 |
| p.11 Thévenin with 2I | 20/3 V, 8/3 kΩ, 20/11 mA, Q1 |
| p.16–17 maximum power | Q1 Try 5 |
| p.19 R and switch | $$0$$, $$V/R$$, $$V/R$$ at $$0^-, 0^+, \infty$$ (no transient: R stores nothing) |
| p.21 RL closes | 0, 0, V/R; Q2 Try 4 |
| p.22 RL opens | Q2 Try 5 |
| Set 2 p.20 RC closes | Q2 Try 3 |

### WBUT 2011–13 (another university, in-syllabus questions only)
| Q | Answer |
|---|---|
| 2011 Q3 (Z with $$3V_1$$) | Q3, second beat |
| 2011 Q4 (RC switch) | Q2 Try 6 |
| 2011 Q8(a) final-value theorem / (b) RC / (c) RL switch | Q14, Q15f, Q2 |
| 2011 Q9(a) reciprocity / (b) T of π | Q15c, Q3 Try 1 |
| 2011 Q10(b) convolution | Q9 Try 3 |
| 2012 Q8(b) h from Y / (c) cascade | Q15e, Q12 |
| 2012 Q10(a) inverse Laplace | Q10 |
| 2013 Q2 max power AC / Q7(a) AD − BC | Q15a, Q15b |

### Theorems assignment (171 questions)
All solved in `assignment-theorems/pdf/ECE2107-Theorems-Assignment.pdf` (158 pp.). The types are Q1, Q8 and Q11.

## Books
| Book | Governs |
|---|---|
| Alexander & Sadiku, *Fundamentals of Electric Circuits* 5e | truth for every topic; source of the "Ex" and "PP" items (ch. 3, 4, 7, 8, 11, 14, 15, 16, 19) |
| Ghosh & Chakraborty, *Circuit Theory and Networks* 4e | numerical practice, two-ports (ch. 7), WBUT papers. Its printed keys have errors: the ones met here are flagged as Traps |
| Class notes (2 sets) and the MTE study pack | what the professor stressed, units 1–3 |
