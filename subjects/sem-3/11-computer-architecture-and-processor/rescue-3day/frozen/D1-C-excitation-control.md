# D1-T5 Flip-flop control from conditional statements (excitation-table method)

## Definitions
- **Characteristic table** — gives the **next state** Q(t+1) when the inputs and the present state Q(t) are known. JK: JK = 00 → Q(t) (no change), 01 → 0 (clear), 10 → 1 (set), 11 → Q′(t) (complement). SR: 00 → Q(t), 01 → 0, 10 → 1, 11 → ? (not allowed). D: Q(t+1) = D. T: T = 0 → Q(t), T = 1 → Q′(t). [src: Mano §1-6, Figs. 1-19 to 1-22]
- **Excitation table** — the reverse: for a **required transition** Q(t) → Q(t+1) it lists the input values that cause it. "During the design of sequential circuits we usually know the required transition from present state to next state and wish to find the flip-flop input conditions that will cause the required transition." [src: Mano §1-6 "Excitation Tables", p.28]
- **Don't-care (X)** — "it does not matter whether the input to the flip-flop is 0 or 1"; it appears because two input combinations give the same transition (JK 0 → 0: J = 0, K = 0 holds; J = 0, K = 1 clears — both leave 0, so K = X). [src: Mano §1-6, p.28]
- **Table 1-3 — excitation tables of the four flip-flops** [src: Mano Table 1-3; values checked against the characteristic tables by `work/verify_excitation.py`]

| Q(t) | Q(t+1) | S | R |   | J | K |   | D |   | T |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | X |   | 0 | X |   | 0 |   | 0 |
| 0 | 1 | 1 | 0 |   | 1 | X |   | 1 |   | 1 |
| 1 | 0 | 0 | 1 |   | X | 1 |   | 0 |   | 1 |
| 1 | 1 | X | 0 |   | X | 0 |   | 1 |   | 0 |

- **Control function** — "a Boolean variable that is equal to 1 or 0", written before a colon: `P: R2 ← R1` means the transfer is done by the hardware only if P = 1. [src: Mano §4-1, Fig. 4-2]
- **Timing signal Tᵢ** — the 4-bit sequence counter SC counts 0 → 15; its outputs are decoded by a 4 × 16 decoder into T₀ … T₁₅. **Exactly one Tᵢ is 1 in any clock period**, so two statements with different Tᵢ can never act together. [src: Mano §5-4, Fig. 5-6, p.137]
- **Statement `xT₃: F ← 1`** — "when x = 1 during timing signal T₃, set F at the next clock edge". The AND gate x·T₃ is the hardware of the control function. **Otherwise F must not change** (hold). [src: Mano 5-20; ETE-2026-11 C1]
- **Gate sharing** — a product term (e.g. zT₂, or wT₅) needed by two inputs is formed **once** by one AND gate and its output wired to both OR gates. [src: ETE-2026-11 solution QC1; Mano 5-20 "minimize the number of gates"]

## Method
(The professor cuts marks if step 1 is not the start. Write all six steps.)
1. **Write the excitation table of the named flip-flop** (the 4-row block from Table 1-3 for JK / SR / D / T). [src: Mano Table 1-3; SPEC method rule]
2. **Make the condition table**: one row per statement + a last row "none → hold". Columns: **Condition | Operation | Needed | flip-flop inputs**. "Needed" = set / clear / complement / transfer / hold. [src: ETE-2026-11 solution QC1 table]
3. **Fill the inputs for each row from the excitation table.** Because the present state F is not known, a row must work for **both** F = 0 and F = 1: read both excitation rows and merge.
   - JK: set → J = 1, K = 0 (row 0→1 gives K = X, row 1→1 forces K = 0); clear → J = 0, K = 1; complement → J = 1, K = 1; transfer F ← G → J = G, K = G′; hold → J = 0, K = 0. The Nov-2026 solution makes exactly these choices (K = 0 for set, J = 0 for clear — **no X left in the table**). [src: Mano Table 1-3; ETE-2026-11 solution QC1; merge checked by script]
   - SR: set → S = 1, R = 0; clear → S = 0, R = 1; complement → S = F′, R = F; transfer → S = G, R = G′; hold → S = 0, R = 0 (S = R = 1 never). [src: Mano Table 1-3]
   - D: D = the required next value: set → 1; clear → 0; complement → F′; transfer → G; **hold → F** (a D flip-flop has no "no change" input, so hold needs a feedback term). [src: Mano Table 1-3, Q(t+1) = D]
   - T: T = F ⊕ (required next value): set → F′; clear → F; complement → 1; transfer → F ⊕ G; hold → 0. [src: Mano Table 1-3]
4. **Collect the 1s per input**: input = OR of (control function · value) over every row where it is not 0. The hold row gives 0 for JK/SR/T, so it adds nothing. [src: ETE-2026-11 solution QC1 "Collecting the 1s"]
5. **Minimize / share**: one AND gate per control function (xT₃, yT₁, zT₂, wT₅); a term used in both inputs is formed once and fanned out; G′ from an inverter (or the Q′ output of flip-flop G). Absorb when possible (a + a′b = a + b). [src: ETE-2026-11 solution QC1; Mano 5-20]
6. **Draw** the AND gates → OR gates → J, K (S, R / D / T) pins, clock to C, output F; then **state**: "when no control function is 1, J = K = 0 ⇒ F holds its value." [src: ETE-2026-11 solution QC1 p.5]

## DE bridge
This is DE sequential-circuit design done for one flip-flop: excitation table → input equations → SOP gates. The Tᵢ come from a DE counter (SC) feeding a 4 × 16 decoder, which is why only one Tᵢ is 1 at a time.

## Figures needed
- fig-sc-decoder: DRAW 4-bit sequence counter SC (inputs INR, CLR, clock) → 4 outputs → block "4 × 16 decoder" → 16 output lines labelled T₀, T₁, …, T₁₅; note under it "only one Tᵢ = 1 at a time".
- fig-c1-jk: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/SOLUTION-ETE-ECE2108-2026-11.pdf page 5 (top region: the logic diagram only, down to the line "Total: 6 AND + 1 NOT + 2 OR gates").
- fig-c1-sr: DRAW AND2(x,T₃)=A; AND2(z,T₂)=B; AND2(w,T₅)=P; AND2(y,T₁)=C; inverter G → G′; AND2(B,F′); AND2(B,F); AND2(P,G); AND2(P,G′); OR3(A, B·F′, P·G) → S; OR3(C, B·F, P·G′) → R; SR flip-flop box with S, R, clock C (clk), outputs Q = F and Q′ = F′; F and F′ fed back from the outputs to the two B-AND gates.
- fig-c1-d: DRAW AND2(x,T₃)=A; AND2(y,T₁)=C; AND2(z,T₂)=B; AND2(w,T₅)=P; AND2(B,F′); AND2(P,G); NOR3(C,B,P)=N; AND2(F,N); OR4(A, B·F′, P·G, F·N) → D; D flip-flop box with D, clk, Q = F, Q′ = F′; F and F′ fed back.
- fig-c1-t: DRAW AND3(x,T₃,F′); AND3(y,T₁,F); AND2(z,T₂); XOR2(F,G); AND3(w,T₅,F⊕G); OR4 of the four → T; T flip-flop box with T, clk, Q = F, Q′ = F′; F, F′ fed back.
- fig-ien: CROP subjects/sem-3/11-computer-architecture-and-processor/exam-pack/slides-unit2-basic-computer-organization-design.pdf page 44 (whole page: statements + JK gate diagram for IEN).
- fig-r: DRAW NOR3(T₀,T₁,T₂); OR2(FGI,FGO); AND3(NOR output, IEN, OR output) → J; AND2(R,T₂) → K (R taken from the flip-flop's own Q output); JK flip-flop box labelled R with J, K, clk, Q = R.
- fig-overlap: DRAW OR2(a,b); AND2(T₁, a+b) → J; inverter a → a′; AND3(a′,b,T₁); AND2(c,T₄); OR2(a′bT₁, cT₄) → K; JK flip-flop F with J, K, clk, Q = F.
- fig-e: DRAW AND3(D₇, I′, T₃) = r; AND2(D₁,T₅) = A; AND2(r,B₈) = M; AND2(r,B₁₀); AND2(r,B₇) = C7; AND2(r,B₆) = C6; inverters Cout → Cout′, AC(0) → AC(0)′, AC(15) → AC(15)′; AND2(A,Cout); AND2(A,Cout′); AND2(C7,AC(0)); AND2(C7,AC(0)′); AND2(C6,AC(15)); AND2(C6,AC(15)′); OR4(A·Cout, M, C7·AC(0), C6·AC(15)) → J; OR5(A·Cout′, rB₁₀, M, C7·AC(0)′, C6·AC(15)′) → K; JK flip-flop E with clk, Q = E.

## Questions

#### Q D1-T5-01 | marks 8 | origin: ETE-2026-11 C1 (= Mano 5-20 = A2 Q9) | role: teach
Flip-flop F: xT3: F ← 1 ; yT1: F ← 0 ; zT2: F ← F' ; wT5: F ← G. Otherwise F unchanged. Draw the logic diagram of the gates forming the control functions and inputs of F. Use a JK flip-flop, minimize gates.
**Answer**
Step 1 — JK excitation table (Mano Table 1-3):

| Q(t) | Q(t+1) | J | K |
|---|---|---|---|
| 0 | 0 | 0 | X |
| 0 | 1 | 1 | X |
| 1 | 0 | X | 1 |
| 1 | 1 | X | 0 |

(JK = 00 hold, 10 set, 01 reset, 11 complement.)

Step 2 — condition table (F may be 0 or 1, so each row must work for both):

| Condition | Operation | Needed | J | K |
|---|---|---|---|---|
| xT₃ | F ← 1 | set | 1 | 0 |
| yT₁ | F ← 0 | reset | 0 | 1 |
| zT₂ | F ← F′ | complement | 1 | 1 |
| wT₅ | F ← G | set if G = 1, reset if G = 0 | G | G′ |
| none | no change | hold | 0 | 0 |

Step 3 — collect the 1s (T₁, T₂, T₃, T₅ are timing signals, only one active at a time):
J = xT₃ + zT₂ + wT₅G
K = yT₁ + zT₂ + wT₅G′

Step 4 — gate minimization: zT₂ and wT₅ are each formed once and shared by J and K.
Gates: AND(x,T₃), AND(y,T₁), AND(z,T₂), AND(w,T₅) = P, AND(P,G), AND(P,G′), NOT(G), OR3 → J, OR3 → K.
Total: 6 AND + 1 NOT + 2 OR gates.

[[fig:fig-c1-jk|Control gates and JK flip-flop F (ETE-2026-11 C1)]]

When no condition is true, J = K = 0 ⇒ F holds its value.
**End**

#### Q D1-T5-02 | marks 8 | origin: twin of ETE-2026-11 C1 (SR flip-flop) | role: test
Same statements as C1 (xT3: F ← 1; yT1: F ← 0; zT2: F ← F′; wT5: F ← G; otherwise F unchanged). Use an SR flip-flop and minimize the number of gates.
**Answer**
SR excitation table (Mano Table 1-3):

| Q(t) | Q(t+1) | S | R |
|---|---|---|---|
| 0 | 0 | 0 | X |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | X | 0 |

Condition table:

| Condition | Operation | Needed | S | R |
|---|---|---|---|---|
| xT₃ | F ← 1 | set | 1 | 0 |
| yT₁ | F ← 0 | clear | 0 | 1 |
| zT₂ | F ← F′ | complement: if F = 0 set, if F = 1 clear | F′ | F |
| wT₅ | F ← G | set if G = 1, clear if G = 0 | G | G′ |
| none | no change | hold | 0 | 0 |

(SR has no complement input, so the complement row uses the flip-flop's own outputs F′, F as feedback.)
Collect the 1s:
S = xT₃ + zT₂F′ + wT₅G
R = yT₁ + zT₂F + wT₅G′
S = R = 1 never occurs: the S and R terms use different Tᵢ, or F′ and F, or G and G′.
Gates: AND(x,T₃), AND(y,T₁), AND(z,T₂) = B, AND(w,T₅) = P (B and P shared), AND(B,F′), AND(B,F), AND(P,G), AND(P,G′), NOT(G), OR3 → S, OR3 → R. Total: 8 AND + 1 NOT + 2 OR.

[[fig:fig-c1-sr|Control gates for SR flip-flop F]]

When no condition is true, S = R = 0 ⇒ F holds its value.
**End**

#### Q D1-T5-03 | marks 8 | origin: twin of ETE-2026-11 C1 (D flip-flop) | role: test
Same statements as C1 (xT3: F ← 1; yT1: F ← 0; zT2: F ← F′; wT5: F ← G; otherwise F unchanged). Use a D flip-flop.
**Answer**
D excitation table (Mano Table 1-3):

| Q(t) | Q(t+1) | D |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

(D = Q(t+1): D must always equal the wanted next value.)
Condition table:

| Condition | Operation | Needed | D |
|---|---|---|---|
| xT₃ | F ← 1 | set | 1 |
| yT₁ | F ← 0 | clear | 0 |
| zT₂ | F ← F′ | complement | F′ |
| wT₅ | F ← G | transfer | G |
| none of xT₃, yT₁, zT₂, wT₅ | no change | hold | F |

Collect the 1s:
D = xT₃ + zT₂F′ + wT₅G + F·(xT₃ + yT₁ + zT₂ + wT₅)′
Minimize: xT₃ + F·(xT₃)′(…)′ = xT₃ + F·(…)′ (absorption), so
D = xT₃ + zT₂F′ + wT₅G + F·(yT₁ + zT₂ + wT₅)′
Gates: AND(x,T₃), AND(y,T₁), AND(z,T₂) = B, AND(w,T₅) = P, AND(B,F′), AND(P,G), NOR3(yT₁, B, P) = N, AND(F,N), OR4 → D. Total: 7 AND + 1 NOR + 1 OR.

[[fig:fig-c1-d|Control gates for D flip-flop F]]

The hold term F·N is needed because a D flip-flop loads D at every clock edge; with no condition true, D = F ⇒ F holds.
**End**

#### Q D1-T5-04 | marks 8 | origin: twin of ETE-2026-11 C1 (T flip-flop) | role: opener
Same statements as C1 (xT3: F ← 1; yT1: F ← 0; zT2: F ← F′; wT5: F ← G; otherwise F unchanged). Use a T flip-flop.
**Answer**
T excitation table (Mano Table 1-3):

| Q(t) | Q(t+1) | T |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

(T = 1 only when the state must change: T = Q(t) ⊕ Q(t+1).)
Condition table:

| Condition | Operation | Needed | T |
|---|---|---|---|
| xT₃ | F ← 1 | toggle only if F = 0 | F′ |
| yT₁ | F ← 0 | toggle only if F = 1 | F |
| zT₂ | F ← F′ | always toggle | 1 |
| wT₅ | F ← G | toggle only if F ≠ G | F ⊕ G |
| none | no change | hold | 0 |

Collect the 1s:
T = xT₃F′ + yT₁F + zT₂ + wT₅(F ⊕ G)
Gates: AND3(x,T₃,F′), AND3(y,T₁,F), AND2(z,T₂), XOR(F,G), AND3(w,T₅,F⊕G), OR4 → T. Total: 4 AND + 1 XOR + 1 OR.

[[fig:fig-c1-t|Control gates for T flip-flop F]]

When no condition is true, T = 0 ⇒ F holds its value.
**End**

#### Q D1-T5-05 | marks 4 | origin: deck unit2 p.44 "Control of Flags" (= Mano §5-9 "Control of Single Flip-flops", Fig. 5-17) | role: opener
IEN changes by: pB7: IEN ← 1 (ION); pB6: IEN ← 0 (IOF); RT2: IEN ← 0 (end of interrupt cycle), where p = D7IT3. Derive the control gates for IEN using a JK flip-flop.
**Answer**
JK excitation table (Mano Table 1-3):

| Q(t) | Q(t+1) | J | K |
|---|---|---|---|
| 0 | 0 | 0 | X |
| 0 | 1 | 1 | X |
| 1 | 0 | X | 1 |
| 1 | 1 | X | 0 |

Condition table:

| Condition | Operation | Needed | J | K |
|---|---|---|---|---|
| pB₇ | IEN ← 1 | set | 1 | 0 |
| pB₆ | IEN ← 0 | clear | 0 | 1 |
| RT₂ | IEN ← 0 | clear | 0 | 1 |
| none | no change | hold | 0 | 0 |

Collect the 1s (p = D₇IT₃):
J = pB₇
K = pB₆ + RT₂
Gates: AND3(D₇, I, T₃) = p (shared), AND(p,B₇) → J, AND(p,B₆), AND(R,T₂), OR2 → K.

[[fig:fig-ien|Control inputs for IEN (deck unit2 p.44 / Mano Fig. 5-17)]]

When no condition is true, J = K = 0 ⇒ IEN holds its value.
**End**

#### Q D1-T5-06 | marks 8 | origin: Mano 5-23 | role: test
Show the complete logic of the interrupt flip-flop R in the basic computer. Use a JK flip-flop and minimize the number of gates.
**Answer**
Statements that change R (Mano §5-7, deck unit2 p.37):
T₀′T₁′T₂′(IEN)(FGI + FGO): R ← 1
RT₂: R ← 0
JK excitation table (Mano Table 1-3):

| Q(t) | Q(t+1) | J | K |
|---|---|---|---|
| 0 | 0 | 0 | X |
| 0 | 1 | 1 | X |
| 1 | 0 | X | 1 |
| 1 | 1 | X | 0 |

Condition table:

| Condition | Operation | Needed | J | K |
|---|---|---|---|---|
| T₀′T₁′T₂′(IEN)(FGI + FGO) | R ← 1 | set | 1 | 0 |
| RT₂ | R ← 0 | clear | 0 | 1 |
| none | no change | hold | 0 | 0 |

The two conditions never clash: the set condition needs T₂ = 0, the clear condition needs T₂ = 1.
Collect the 1s:
J = T₀′T₁′T₂′·IEN·(FGI + FGO)
K = RT₂
Minimize: T₀′T₁′T₂′ = (T₀ + T₁ + T₂)′ → one NOR gate.
Gates: NOR3(T₀,T₁,T₂), OR2(FGI,FGO), AND3(NOR, IEN, OR) → J, AND2(R,T₂) → K (R from the flip-flop's own output). Total: 1 NOR + 1 OR + 2 AND.

[[fig:fig-r|Control gates for the interrupt flip-flop R]]

When no condition is true, J = K = 0 ⇒ R holds its value.
**End**

#### Q D1-T5-07 | marks 8 | origin: twin of ETE-2026-11 C1 (overlapping conditions in one Tᵢ) | role: test
A flip-flop F is controlled by: aT1: F ← 1 ; bT1: F ← F′ ; cT4: F ← 0. If a = b = 1 during T1, the set has priority. Otherwise F does not change. Use a JK flip-flop and minimize the number of gates.
**Answer**
JK excitation table (Mano Table 1-3):

| Q(t) | Q(t+1) | J | K |
|---|---|---|---|
| 0 | 0 | 0 | X |
| 0 | 1 | 1 | X |
| 1 | 0 | X | 1 |
| 1 | 1 | X | 0 |

aT₁ and bT₁ share T₁, so they can both be 1. With set priority, the complement acts only when a = 0: its condition is a′bT₁.
Condition table:

| Condition | Operation | Needed | J | K |
|---|---|---|---|---|
| aT₁ | F ← 1 | set | 1 | 0 |
| a′bT₁ | F ← F′ | complement | 1 | 1 |
| cT₄ | F ← 0 | clear | 0 | 1 |
| none | no change | hold | 0 | 0 |

Collect the 1s:
J = aT₁ + a′bT₁ = T₁(a + a′b) = T₁(a + b)
K = a′bT₁ + cT₄
Gates: OR2(a,b), AND2(T₁, a+b) → J; NOT(a), AND3(a′,b,T₁), AND2(c,T₄), OR2 → K. Total: 3 AND + 2 OR + 1 NOT.
Check a = b = 1 at T₁: J = 1, K = 0 ⇒ F = 1 (set wins, as required).

[[fig:fig-overlap|Control gates for F with overlapping conditions]]

When no condition is true, J = K = 0 ⇒ F holds its value.
**End**

#### Q D1-T5-08 | marks 8 | origin: twin of Mano 5-20 using the E statements of Mano Table 5-6 | role: test
In the basic computer the flip-flop E is changed by: D1T5: E ← Cout (ADD); rB10: E ← 0 (CLE); rB8: E ← E′ (CME); rB7: E ← AC(0) (CIR); rB6: E ← AC(15) (CIL), where r = D7I′T3. Derive the control gates for E using a JK flip-flop; minimize the number of gates.
**Answer**
JK excitation table (Mano Table 1-3):

| Q(t) | Q(t+1) | J | K |
|---|---|---|---|
| 0 | 0 | 0 | X |
| 0 | 1 | 1 | X |
| 1 | 0 | X | 1 |
| 1 | 1 | X | 0 |

Condition table (r = D₇I′T₃, where D₇ is output 7 of the opcode decoder, I′ is the Q′ output of flip-flop I and T₃ is timing signal 3; only one Bᵢ is 1 in a register-reference instruction, and D₁T₅ never coincides with r):

| Condition | Operation | Needed | J | K |
|---|---|---|---|---|
| D₁T₅ | E ← Cout | transfer | Cout | Cout′ |
| rB₁₀ | E ← 0 | clear | 0 | 1 |
| rB₈ | E ← E′ | complement | 1 | 1 |
| rB₇ | E ← AC(0) | transfer | AC(0) | AC(0)′ |
| rB₆ | E ← AC(15) | transfer | AC(15) | AC(15)′ |
| none | no change | hold | 0 | 0 |

Collect the 1s:
J = D₁T₅Cout + rB₈ + rB₇AC(0) + rB₆AC(15)
K = D₁T₅Cout′ + rB₁₀ + rB₈ + rB₇AC(0)′ + rB₆AC(15)′
Sharing: r, D₁T₅, rB₈, rB₇, rB₆ each formed once and used by both J and K.
Gates: AND3(D₇,I′,T₃) = r; AND2(D₁,T₅); AND2(r,B₁₀); AND2(r,B₈); AND2(r,B₇); AND2(r,B₆); 6 AND2 for the ·Cout, ·Cout′, ·AC(0), ·AC(0)′, ·AC(15), ·AC(15)′ terms; 3 NOT (Cout′, AC(0)′, AC(15)′); OR4 → J; OR5 → K.

[[fig:fig-e|Control gates for flip-flop E]]

When no condition is true, J = K = 0 ⇒ E holds its value.
**End**

#### Q D1-T5-09 | marks 4 | origin: Mano ch.1 problem "derive the excitation table for the JK flip-flop and compare with Table 1-3" (number illegible in OCR, between 1-17 and 1-20) | role: test
Differentiate between the characteristic table and the excitation table of a flip-flop. Using the characteristic table of the JK flip-flop, derive its excitation table.
**Answer**
Characteristic table: gives Q(t+1) for given inputs and Q(t) (used in analysis). Excitation table: gives the inputs needed for a given transition Q(t) → Q(t+1) (used in design).
JK characteristic table:

| J | K | Q(t+1) |
|---|---|---|
| 0 | 0 | Q(t) (no change) |
| 0 | 1 | 0 (clear) |
| 1 | 0 | 1 (set) |
| 1 | 1 | Q′(t) (complement) |

Derivation, row by row:
- 0 → 0: JK = 00 (no change) or 01 (clear) ⇒ J = 0, K = X.
- 0 → 1: JK = 10 (set) or 11 (complement) ⇒ J = 1, K = X.
- 1 → 0: JK = 01 (clear) or 11 (complement) ⇒ J = X, K = 1.
- 1 → 1: JK = 00 (no change) or 10 (set) ⇒ J = X, K = 0.

| Q(t) | Q(t+1) | J | K |
|---|---|---|---|
| 0 | 0 | 0 | X |
| 0 | 1 | 1 | X |
| 1 | 0 | X | 1 |
| 1 | 1 | X | 0 |

Same as Mano Table 1-3. X = don't-care: either value gives the transition.
**End**
