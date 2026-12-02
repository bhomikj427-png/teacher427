# Engineering Economics (MEE2003) ETE — chat file v1 (2 Dec 2026)
This file is the truth authority: answer from it, and say so before adding anything not in it. The ETE is on **{date not given yet: ask Bhomik once, then write it here}**. The goal is to **score**, not to cover everything. The numerical answers were checked by `verify_eco.py` (39 checks, 0 failed).

## Missing — ask Bhomik (assumptions in force until he answers)
1. **Past papers / this year's pattern.** Bhomik will **paste the past papers straight into this chat** (they are not in this file). Until one arrives, assume **3 h, 80 marks scaled to 40, sections A–D**, the shape of this semester's other MUJ ETEs (A = short answers ~16 marks · B = 4 × 8 · C = 2 × 8–10 · D = 1 × 12–16). **When a paper is pasted, run the protocol below before anything else.**
2. **Syllabus.** Taken from the course hand-out (L1–L36, §T). The MTE covered L1–L24. **No slides exist for L20–L36** (cost elements, LCC, break-even, budgets, risk, depreciation, value analysis, replacement). Those entries use Assignment III and the standard methods of the prescribed text (Panneerselvam); their numbers are built for practice, not copied from the professor.
3. **Calculator.** Assumed allowed (every NPV needs $$(1+i)^n$$). If not: keep answers in factor form, e.g. $$3{,}00{,}000\times(P/A, 10\%, 5)$$.
4. **ETE date.** Not given.

**Pasted-paper protocol (do this the moment Bhomik pastes a paper).**
1. Write the paper's shape in one line: sections, marks per question, choices ("any 4 of 6"). Replace the assumption in item 1.
2. Tag every question with its §Q entry (Q1…Q16), or "NEW" if none fits. Count marks per §Q entry across all pasted papers.
3. Re-rank the §Q table: chance = how many pasted papers ask it; keep "logical → memory" as the tie-break. Say what moved and why in 3 lines.
4. Mark word-for-word repeats across papers, and any overlap with Assignment III: those are the most likely to come again.
5. Solve a "NEW" question in this file's format (picture → diagram → Write | Why → Try). Check every number twice by a different route (e.g. NPV by factor *and* year by year) and say "checked twice by hand, not by script".
6. Paper numbers are third-party; if a printed answer disagrees with your working, recheck, then flag it as a **Trap**.

---

## How to teach Bhomik (follow every message)
0. **The trunk first.** At the start of a fresh session, recap the trunk (§T) in 5 lines with its table. Skip this if Progress says it's done.
1. **The picture before the steps.** Before any solution, give 3–5 plain lines on what the parts are and what each one does. Define every symbol the first time it appears.
2. **A diagram in every message.** Draw it with the inline diagram tool (SVG). Use tables for comparisons and step-by-step states. Never ASCII art, and never put math in code blocks; typeset all math with $$.
   *This subject's diagrams:* cash-flow timelines (arrows up = money in, down = money out, year 0 on the left), cost/revenue line graphs with the crossing point, book-value staircases, supply/demand crosses, the EOQ U-curve.
3. **Bridge from what he already knows.** Bhomik is solid in digital electronics. Use a DE twin where a real one exists: break-even, IRR and accept/reject are a **comparator** (the output flips where two inputs are equal) · two machines with different lives compared per year = comparing two clocks by **frequency**, not by total ticks. Don't force one where it doesn't fit.
4. **The exam answer as a two-column table:** **Write** (exact words for the answer sheet) | **Why** (plain meaning).
5. **Beats.** One idea per beat. End with a 2-minute **Try** with its answer right below it. Escalate each beat. Questions teach; they never test cold.
6. **Nothing is done until Bhomik says it clicked.** If he's lost, ask which beat broke and restart from that beat only.
7. **No rote.** He can't memorise lists, but formulas are fine. Derive everything from the trunk facts. Pure-memorisation items (lists of risk types, budget types, estimate characteristics, economic-system merits, decision-making steps, financing options) only if time is left.
8. **Flow over coverage.** Keep it short and high-signal, with no narration or attention hooks. If he's frustrated or stuck, stop generating and ask one question about the mode he wants. Pacing signal he can send: **easy / ok / hard / stuck**.
9. **Known weak spot in this subject:** marks are lost on the **last line**. Every numerical ends with a one-line decision (accept / reject / choose B / replace at year 5), and units (₹, years, %, units).

## Switching to a new session
When Bhomik says "handoff", don't write a separate summary. Rewrite this file's **Progress** table (each topic: clicked / taught but not confirmed / not started, plus where he got stuck) and **What worked / what failed**, then send the full updated file. He attaches it to the new chat and says "start". The new session reads Progress and starts at its "Next" topic.
**Pasted papers don't carry over by themselves:** on handoff, also copy each pasted paper's questions into **Solved papers** (question text + the §Q it maps to + the answer), and the new ranking into §Q.

## What worked / what failed
- **Worked (every subject so far):** one trunk lens for the whole subject; a physical picture first; a diagram in every reply; Write | Why tables; confirming his own model with a diagram that settles it; a fast exam question straight after a short picture; Tries with the answers right below; short beats with the easy/ok/hard/stuck signal; `/layer-deeper` when he keeps asking "but why".
- **Failed (every subject so far):** dumping a full solution at once; text without diagrams; describing parts that aren't drawn; jargon; several new ideas in one message; calling a topic "done" after covering it; long messages; going too slow on easy material.
- **This subject:** {{add as sessions happen}}

---

## T. The trunk — MOVE money to one time, then find where two things MEET
> **What this subject is:** choosing between engineering options with money as the yardstick.
> **The facts everything derives from:** (1) **MOVE:** money at different times can't be added until it is moved to one time: $$F = P(1+i)^n$$, so $$P = \dfrac{F}{(1+i)^n}$$, and an equal yearly amount $$A$$ for $$n$$ years is worth $$P = A\cdot\dfrac{1-(1+i)^{-n}}{i}$$ today · (2) **MEET:** most answers are the point where two quantities are equal: demand = supply, revenue = cost, PV in = PV out, ordering cost = holding cost · (3) **profit = revenue − cost**, and every cost is either **fixed** (same whatever you make) or **variable** (per unit).
> Each numerical is "move to one basis, then compare or find the meeting point"; each theory question is the *why* behind one of those moves.

| Topic (lectures) | Which facts | The organised move / the formula |
|---|---|---|
| Equilibrium, tax, subsidy (L3–5) | MEET | $$Q_d = Q_s$$; tax: replace $$P$$ by $$P - T$$ in supply |
| Elasticity (L6–7) | ratio of changes | $$E = \dfrac{\Delta Q}{\Delta X}\cdot\dfrac{X}{Q}$$ (original values) |
| Decision making, estimates (L8–12) | theory; estimate = rate × size | parametric $$= rate\times qty$$; analogous $$= old\times\dfrac{new\ size}{old\ size}$$ |
| EOQ (L13) | MEET | ordering = holding at $$Q^* = \sqrt{2DS/H}$$ |
| Payback, ROR (L14) | cumulative | invest ÷ yearly inflow; $$ROR = 1/PB$$ |
| TVM, NPV (L15–17) | MOVE | $$NPV = \sum \dfrac{F_t}{(1+i)^t} - F_0$$ |
| IRR (L18–19) | MOVE + MEET | the $$i$$ where NPV = 0 (interpolate) |
| Elements of cost (L20) | 3 | prime → works → production → total cost → price |
| LCC, financing (L21) | MOVE | all costs over the life on one basis (total, PV or per year) |
| Break-even (L22–24) | MEET + 3 | $$BEP = \dfrac{FC}{p - v}$$ |
| Budgets, budgetary control (L26–28) | 3 | flexible budget = fixed + variable × activity; variance = actual − budget |
| Risk vs return (L29) | expected value | $$E(R) = \sum p\,R$$; risk = spread $$\sigma$$ |
| Depreciation (L30–33) | MOVE cost over the life | SLM, declining balance, sinking fund |
| Value analysis (L34–35) | ratio | $$Value = \dfrac{function}{cost}$$ |
| Replacement (syllabus) | MEET | replace when the average annual cost is lowest |

---

## Example flow — copy this rhythm
Diagrams are described in [brackets]; in a session, actually draw them.

**Reply A (opening a fresh session: the trunk)**
> ₹100 today can earn interest; ₹100 in 5 years can't be spent today. So before adding rupees from different years, move them all to today. [diagram: timeline 0–5, ₹1000 arrow at year 5, dashed arrow back to year 0 labelled ÷1.1⁵, landing as ₹621] **Try:** at 10%, what is ₹1000 in 5 years worth today? → $$\dfrac{1000}{1.1^5} = ₹620.92$$

**Reply B (confirming or correcting his model with a diagram that settles it)**
> "Not quite: Assignment III Q1 gives both systems the same total, ₹5,00,000, but B lasts 15 years, A only 10." [diagram: two bars of equal height, A split into 10 slices, B into 15]
> | Write | Why |
> |---|---|
> | Annual cost: A $$=\dfrac{5{,}00{,}000}{10} = ₹50{,}000$$, B $$=\dfrac{5{,}00{,}000}{15} = ₹33{,}333$$ | different lives must be compared per year |
> | B has the lower life-cycle cost per year → choose B | the decision line |
> **Try:** with 10% interest, does B still win? → yes: EAC A = ₹56,275, B = ₹41,435

**Don't do this:** a full solution dumped in one message, no diagram, the topic then called "done".

---

## Progress (2 Dec 2026) — read this first
| Topic | State |
|---|---|
| Trunk recap | not started |
| Pasted papers | none yet: run the protocol on the first one |
| Q1 Depreciation | not started |
| Q2 NPV, IRR, payback, sensitivity | not started |
| Q3 Break-even | not started |
| Q4 LCC, EAC, replacement | not started |
| Q5 EOQ | not started |
| Q6 Equilibrium with tax/subsidy | not started |
| Q7 Elasticity | not started |
| Q8 Cost sheet | not started |
| Q9 Flexible budget, variance | not started |
| Q10 Value analysis | not started |
| Q11 Risk vs return | not started |
| Q12 Estimates | not started |
| Q13 Section A one-liners | not started |
| Q14 Budget theory | not started |
| Q15 Risk / value / decision theory | not started |
| Q16 Economics basics, financing, systems | not started |

**Recommended next (marks per minute):** Trunk → Q1 → Q2 → Q3 → Q4 → Q5 → Q8 → Q9 → Q10 → Q11 → Q6 → Q7 → Q12 → Q13 → Q14 → Q15 → Q16. **Once a paper is pasted, re-rank first.**

---

## Q. Exam question bank — ranked by chance × marks (work top to bottom)
Ranking evidence (no paper yet): lecture count in the hand-out, the numericals in Assignment III, and the MTE pack. **L1–L24 were already on the MTE but the ETE covers the whole syllabus**; L25–L36 have never been examined, so their numericals rank high. Order within a tier: logical (least memory) → memory-heavy.

| Rank | Question type | Marks (est.) | Seen in | Rote load | Minutes today |
|---|---|---|---|---|---|
| Q1 | Depreciation table: SLM, declining balance, DDB, sinking fund | 8–16 | L30–33 (4 lectures, all numericals) | low | 40 |
| Q2 | NPV / IRR / payback; sensitivity to the rate | 8–16 | L14–19, A3 Q6, notes | low | 40 |
| Q3 | Break-even: BEP, margin of safety, P/V ratio, two machines | 8–12 | L22–24 (3 lectures of numericals) | low | 35 |
| Q4 | LCC / equivalent annual cost / replacement age | 8 | L21, A3 Q1, L8–9 cloud and car | low | 30 |
| Q5 | EOQ, orders, cycle time, reorder point | 5–8 | L13 + practice sheet | low | 20 |
| Q6 | Equilibrium with a tax or subsidy | 5–8 | L4–5 (4 problems) | low | 20 |
| Q7 | Elasticity numericals | 3–5 | L7 (3 problems) | low | 10 |
| Q8 | Cost sheet: prime, works, production, total cost, price | 5–8 | L20, syllabus "elements of cost, prime cost, overheads" | low–med | 20 |
| Q9 | Flexible budget + variance | 5–8 | L26–28, A3 Q10–11 | med | 20 |
| Q10 | Value analysis: value, improvement %, phases | 3–8 | L34–35, A3 Q2, Q8 | med | 20 |
| Q11 | Risk vs return: expected return, σ, choose | 3–8 | L29, A3 Q4, Q5, Q9 | med | 20 |
| Q12 | Estimates: ROM, parametric, analogous, bottom-up | 3–5 | L10–12 | med | 15 |
| Q13 | Section A one-liners | ~16 in total | all | med | 25 |
| Q14 | Budget and budgetary control theory | 5–8 | L26–28, A3 Q10–11 | high | 15 |
| Q15 | Risk types, value-analysis job plan, decision-making steps | 5–8 | A3 Q3, L8–9, L35 | high | 20 |
| Q16 | Economics basics, project financing, system analysis | 2–5 each — *only if time is left* | L1–3, L21, syllabus | high | 15 |

### Q1. Depreciation (8–16 marks)
**Question (Panneerselvam-type, numbers built for practice):** "An equipment costs ₹1,00,000, has a life of 8 years and a salvage value of ₹20,000. Find the depreciation charge and the book value at the end of each year by (a) the straight-line method, (b) the declining balance method with K = 0.2, (c) the double declining balance method, (d) the sinking fund method at 12%."

**Picture.** A machine loses value as it's used. Depreciation is how you spread its cost, minus what you'll sell it for at the end (salvage), across its life. Book value = cost − all depreciation so far. The methods differ only in *how* the loss is spread: equal slices (SLM), a fixed fraction of what's left (declining balance, which front-loads the loss), or slices that grow like a savings deposit earning interest (sinking fund).

**Diagram spec.** [book value vs year, 0–8, four staircases from ₹1,00,000: SLM straight down to 20,000; DB 0.2 dropping fast and ending at 16,777; DDB ending at 10,011; sinking fund slow at first, ending at 20,000] [state table, one row per year, for the method asked]

**Exam answer.**
| Write | Why |
|---|---|
| P = ₹1,00,000 (first cost), F = ₹20,000 (salvage), n = 8 years | define symbols first: easy marks |
| **(a) SLM:** $$D = \dfrac{P - F}{n} = \dfrac{80{,}000}{8} = ₹10{,}000$$ per year; $$B_t = P - tD$$ | equal slices of the loss |
| $$B_1 = 90{,}000,\ B_3 = 70{,}000,\ B_8 = 20{,}000$$ (table) | ends exactly at salvage |
| **(b) Declining balance, K = 0.2:** $$D_t = K\,B_{t-1}$$, $$B_t = P(1-K)^t$$ | a fixed fraction of what's left |
| $$D_1 = 20{,}000,\ B_1 = 80{,}000;\ D_2 = 16{,}000,\ B_2 = 64{,}000;\ B_3 = 51{,}200 \dots B_8 = 16{,}777$$ | never hits salvage by itself |
| (If K must land exactly on salvage: $$K = 1 - (F/P)^{1/n} = 1 - 0.2^{1/8} = 0.1822$$) | solve $$P(1-K)^n = F$$ |
| **(c) DDB:** $$K = \dfrac{2}{n} = 0.25$$: $$D_1 = 25{,}000,\ B_1 = 75{,}000;\ D_2 = 18{,}750,\ B_2 = 56{,}250 \dots B_8 = 10{,}011$$ | double the SLM rate; salvage ignored in the rate |
| **(d) Sinking fund:** $$A = (P - F)\dfrac{i}{(1+i)^n - 1} = 80{,}000 \times \dfrac{0.12}{1.12^8 - 1} = ₹6{,}504.23$$ | the yearly deposit that grows to the loss |
| Depreciation in year t $$= A(1+i)^{t-1}$$: 6,504.23, 7,284.73, 8,158.90 … 14,378.77 | each year adds the deposit + interest on the fund |
| $$B_t = P - A\dfrac{(1+i)^t - 1}{i}$$: $$B_1 = 93{,}496,\ B_2 = 86{,}211,\ B_3 = 78{,}052 \dots B_8 = 20{,}000$$ | ends exactly at salvage |

**Full tables (for checking his own):**
| Year | SLM B | DB 0.2 B | DDB B | Sinking fund D | Sinking fund B |
|---|---|---|---|---|---|
| 1 | 90,000 | 80,000 | 75,000 | 6,504 | 93,496 |
| 2 | 80,000 | 64,000 | 56,250 | 7,285 | 86,211 |
| 3 | 70,000 | 51,200 | 42,188 | 8,159 | 78,052 |
| 4 | 60,000 | 40,960 | 31,641 | 9,138 | 68,914 |
| 5 | 50,000 | 32,768 | 23,730 | 10,235 | 58,680 |
| 6 | 40,000 | 26,214 | 17,798 | 11,463 | 47,217 |
| 7 | 30,000 | 20,972 | 13,348 | 12,838 | 34,379 |
| 8 | 20,000 | 16,777 | 10,011 | 14,379 | 20,000 |

**Try 1 (sum-of-years' digits, in case it's asked):** same machine. → Digits sum $$1 + 2 + \dots + 8 = 36$$. Year 1: $$80{,}000\times\tfrac{8}{36} = ₹17{,}777.78$$; year 2: $$\tfrac{7}{36}$$ → ₹15,555.56; $$B_3 = 1{,}00{,}000 - 80{,}000\times\tfrac{21}{36} = ₹53{,}333.33$$.
**Try 2:** which method gives the largest charge in year 1, and why would a firm want that? → DDB (₹25,000): bigger early depreciation lowers early taxable profit, and matches machines that lose value fastest when new.
**Trap:** in declining balance, K multiplies the **previous book value**, not the first cost.

### Q2. NPV, IRR, payback, sensitivity (8–16 marks)
**Question (Assignment III Q6):** "An engineering project requires an initial investment of ₹10,00,000 and generates cash flows of ₹3,00,000 per year for 5 years. Calculate the NPV at: 1. 10% discount rate 2. 12% discount rate 3. 14% discount rate. Explain what the results indicate about the project's sensitivity to the discount rate."

**Picture.** NPV moves every rupee to today and adds: positive means the project beats the alternative (earning i elsewhere). The discount rate is that alternative. As the rate rises, future money is worth less today, so NPV falls; the rate where it hits zero is the IRR, the project's own rate of return.

**Diagram spec.** [timeline: −10,00,000 at year 0, five +3,00,000 arrows] [NPV vs rate curve falling through +1.37 L, +0.81 L, +0.30 L, crossing zero near 15.2%]

**Exam answer.**
| Write | Why |
|---|---|
| $$NPV = -10{,}00{,}000 + 3{,}00{,}000\times(P/A, i, 5)$$, $$(P/A, i, n) = \dfrac{1-(1+i)^{-n}}{i}$$ | equal yearly flows: one factor |
| 10%: factor 3.7908 → NPV = **₹1,37,236** | |
| 12%: factor 3.6048 → NPV = **₹81,433** | |
| 14%: factor 3.4331 → NPV = **₹29,924** | |
| NPV > 0 at all three → **accept**; but it falls by about ₹50,000 per 2% rise, so the project is **sensitive** to the rate. It turns negative above the IRR ≈ 15.2% | sensitivity = how much the answer moves when an input moves |

**Payback (L14):** even flows: $$PB = \dfrac{investment}{yearly\ inflow}$$; uneven: cumulative table, $$PB = years\ before + \dfrac{unrecovered}{that\ year's\ flow}$$. $$ROR = \dfrac{1}{PB}$$.
**IRR (L18–19):** find one rate with NPV > 0 and one with NPV < 0, then $$IRR = i_1 + (i_2 - i_1)\dfrac{NPV_1}{NPV_1 - NPV_2}$$.

**Try 1 (L18–19 machine):** −$50,000, +$15,000 for 5 years; NPV at 10, 15, 20%, IRR. → +6,861.80, +282.33, −5,140.82; IRR = $$15 + 5\times\dfrac{282.33}{5423.15} = 15.26\%$$ (exact 15.24%).
**Try 2 (L16–17):** $2000 now; $100 for 3 years plus $2500 in year 3; 10%. → NPV = $126.97 → accept.
**Try 3 (L16–17):** A vs B, $10,000 each, 10%: A = 5000, 4000, 3000, 1000; B = 1000, 3000, 4000, 6750. → NPV A = $788.20, B = $1,004.03 → choose B. (**Trap:** the slide prints 780.18 and 1052.19; both are mis-added.)
**Try 4 (payback vs NPV, L16–17):** A = −1200, 400, 400, 400, 200, 200; B = −1200, 400, 400, 350, 800, 800; 10%. → Payback A = 3 yr, B = 3.0625 yr; NPV A = $55.53, B = $800.32 → **choose B**: payback ignores flows after recovery.
**Try 5 (L14, uneven):** $200,000; 70k, 60k, 55k, 40k, 30k, 25k; target 3 yr. → 3 + 15,000/40,000 = 3.375 yr → reject.
**Try 6 (L18–19, salvage):** −5,00,000, then 1,60,000 × 3 and 2,10,000 in year 4. → NPV₁₃ = +6,581, NPV₁₄ = −4,202, IRR = 13.61%. (**Trap:** the slide's 9,635 and −6,774 are wrong; its 13.61% is right.)
**Try 7 (notes):** ₹1,50,000, ₹50,000 × 5, 10%. → NPV = ₹39,539 → accept.

### Q3. Break-even analysis (8–12 marks)
**Question (Panneerselvam-type, numbers built for practice):** "Fixed cost ₹20,00,000; variable cost ₹100 per unit; selling price ₹200 per unit; present sales 30,000 units. Find (a) the break-even point in units and in rupees, (b) the margin of safety, (c) the profit, (d) the sales needed for a profit of ₹15,00,000."

**Picture.** Every unit sold brings ₹200 but costs ₹100 extra to make, so each unit **contributes** ₹100 towards the fixed cost (rent, salaries) that is paid anyway. Break-even is the sales level where the contributions have just paid the fixed cost: revenue line meets total-cost line. Beyond it, each unit's ₹100 is profit.

**Diagram spec.** [x = units, y = ₹; fixed-cost flat line at 20 L; total-cost line from 20 L with slope 100; revenue line from 0 with slope 200; they cross at 20,000 units / ₹40 L; shade loss left, profit right; mark actual 30,000 and the margin of safety]

**Exam answer.**
| Write | Why |
|---|---|
| Contribution per unit $$= p - v = 200 - 100 = ₹100$$; P/V ratio $$= \dfrac{p - v}{p} = 50\%$$ | what each unit leaves after its own cost |
| $$BEP = \dfrac{FC}{p - v} = \dfrac{20{,}00{,}000}{100} = 20{,}000$$ units | units needed to pay the fixed cost |
| $$BEP(₹) = \dfrac{FC}{P/V} = ₹40{,}00{,}000$$ | same point, in rupees |
| Margin of safety $$= 30{,}000 - 20{,}000 = 10{,}000$$ units = ₹20,00,000 = 33.3% of sales | how far sales can fall before a loss |
| Profit $$= (p - v)q - FC = 100\times30{,}000 - 20{,}00{,}000 = ₹10{,}00{,}000$$ | = contribution of the units beyond BEP |
| Target sales $$= \dfrac{FC + profit}{p - v} = \dfrac{35{,}00{,}000}{100} = 35{,}000$$ units | fixed cost and target together |

**Try 1 (two periods given):** sales ₹1,00,000 → profit ₹10,000; sales ₹1,50,000 → profit ₹20,000. P/V, FC, BEP, sales for ₹30,000 profit, margin of safety at ₹1,50,000? → $$P/V = \dfrac{\Delta profit}{\Delta sales} = \dfrac{10{,}000}{50{,}000} = 20\%$$; $$FC = 1{,}00{,}000\times0.2 - 10{,}000 = ₹10{,}000$$; BEP = ₹50,000; target ₹2,00,000; MoS = ₹1,00,000.
**Try 2 (choose a machine):** X: FC ₹1,00,000, v ₹30/unit; Y: FC ₹1,60,000, v ₹20/unit. → Equal cost when $$1{,}00{,}000 + 30q = 1{,}60{,}000 + 20q \Rightarrow q = 6{,}000$$ units. Below 6,000 choose X; above, Y (e.g. at 8,000: X ₹3,40,000, Y ₹3,20,000).
**Trap:** margin of safety is measured from **actual** sales down to BEP, not from zero.

### Q4. Life-cycle cost, equivalent annual cost, replacement (8 marks)
**Question (Assignment III Q1):** "Two air-conditioning systems are being considered. System A: initial cost ₹1,00,000, operating cost ₹30,000/year, maintenance cost ₹10,000/year, life 10 years. System B: initial cost ₹1,25,000, operating ₹20,000/year, maintenance ₹5,000/year, life 15 years. Calculate the Life Cycle Cost (LCC) of both systems and compare them. Which system has the lower LCC?"

**Picture.** The price tag is only the first cost. Life-cycle cost adds everything paid over the asset's life: running, maintenance, minus resale. When lives differ, totals mislead, so compare cost per year (equivalent annual cost); with interest, move everything to today first.

**Diagram spec.** [two timelines: A with 10 down-arrows of 40,000, B with 15 of 25,000] [bar pair: totals equal; per-year bars B lower]

**Exam answer.**
| Write | Why |
|---|---|
| $$LCC_A = 1{,}00{,}000 + (30{,}000 + 10{,}000)\times10 = ₹5{,}00{,}000$$ | first cost + yearly costs × life |
| $$LCC_B = 1{,}25{,}000 + (20{,}000 + 5{,}000)\times15 = ₹5{,}00{,}000$$ | |
| Equal totals, unequal lives → per year: A ₹50,000, B ₹33,333 | different lives: compare per year |
| **B has the lower LCC per year → choose B** | decision line |
| (With 10% interest: $$PV_A = 1{,}00{,}000 + 40{,}000\times6.1446 = ₹3{,}45{,}783$$, $$EAC_A = PV\times(A/P,10\%,10) = ₹56{,}275$$; $$PV_B = 1{,}25{,}000 + 25{,}000\times7.6061 = ₹3{,}15{,}152$$, $$EAC_B = ₹41{,}435$$: B again) | $$(A/P, i, n) = \dfrac{i}{1-(1+i)^{-n}}$$ spreads a present sum into equal yearly amounts |

**Try 1 (L8–9 car):** petrol ₹8 L + ₹90,000/yr × 8 − resale ₹2 L; electric ₹12 L + ₹35,000/yr × 8 − ₹3 L. → ₹13,20,000 vs ₹11,80,000 → electric.
**Try 2 (L8–9 cloud, 10%, 3 yr):** A ₹15,000/month; B ₹2,50,000 upfront + ₹7,000/month. → EAC A = ₹1,80,000; B = 84,000 + 2,50,000 × 0.40211 = ₹1,84,529 → **A**. (**Trap:** the slide says B at ₹1,40,000; even without interest B is ₹1,67,333.)
**Try 3 (L16–17 furnace, 10%, 10 yr):** $100 + $40/yr vs $200 + $20/yr. → PV $345.78 vs $322.89 → high-efficiency. At 30% the extra $100 gives −$38.17 → standard.

**Second beat: replacement age (syllabus "Replacement analysis").** "A machine costs ₹20,000; resale value negligible. Maintenance in years 1–6: ₹2,000, 3,000, 4,000, 6,000, 8,000, 11,000. When should it be replaced?" (No interest.)
| Write | Why |
|---|---|
| Average annual cost after n years $$= \dfrac{20{,}000 + \sum maintenance}{n}$$ | buying cost shared over more years, but repairs climb |
| n = 1…6: 22,000 · 12,500 · 9,667 · 8,750 · **8,600** · 9,000 | table |
| Minimum at n = 5 → **replace at the end of year 5** | the U-curve's bottom |
| Check: year-6 repair (11,000) > average so far (8,600) | replace when next year's cost exceeds the running average |
**Try 4:** if year-6 maintenance were ₹8,000, what changes? → average for 6 years = 51,000/6 = ₹8,500 < 8,600 → keep it one more year.

### Q5. EOQ (5–8 marks)
**Question (L13 practice sheet Q4):** "450 bicycles a month. Tyres at ₹20 each. Carrying cost 15% of cost. Ordering cost ₹50 per order. (i) EOQ (ii) orders per year (iii) total cost."

**Picture.** Big orders: few order fees, lots of stock sitting (holding cost). Small orders: little stock, many fees. Total cost is a U; its bottom is where the yearly ordering cost equals the yearly holding cost.

**Diagram spec.** [cost vs Q: falling ordering curve, rising holding line, U-shaped total, minimum at 600 where the two cross]

**Exam answer.**
| Write | Why |
|---|---|
| $$D = 2\times450\times12 = 10{,}800$$ tyres/yr; $$H = 0.15\times20 = ₹3$$; $$S = ₹50$$ | 2 tyres per bike, monthly → yearly; H in ₹ |
| $$TC = \dfrac{D}{Q}S + \dfrac{Q}{2}H$$; $$\dfrac{dTC}{dQ} = 0 \Rightarrow Q^* = \sqrt{\dfrac{2DS}{H}} = \sqrt{3{,}60{,}000} = 600$$ | the meeting point |
| Orders $$= \dfrac{10{,}800}{600} = 18$$ per year | |
| Ordering ₹900 + holding ₹900 = ₹1,800; with purchase (₹2,16,000): **₹2,17,800** | give both, labelled |

**Try 1 (L13):** D = 5,000 cars, S = 15,000, H = 500. → 548 per order, ≈ 9 orders/yr.
**Try 2 (L13):** 16,000 units at ₹2, S = ₹45, carrying 10%. → H = 0.20; EOQ 2,683; cycle ≈ 2 months.
**Try 3 (sheet Q2):** D 12,500, S ₹2,000, H ₹48, lead time ½ month. → EOQ 1,021; ≈ 12 orders; ROP = 12,500/24 = 521.
**Try 4 (sheet Q3):** D 20, S ₹40, H 16% of ₹100, lead 3 months. → EOQ 10; ROP = 5.
**Try 5 (sheet Q1):** D 1,200, ₹28, H 30%, S ₹20, now ordering 100. → now ₹660/yr; EOQ 76; 16 orders.

### Q6. Equilibrium with a tax or subsidy (5–8 marks)
**Question (L4–5 P1):** "Xd = ½(5 − P), Xs = 2P − 3. (i) equilibrium price and quantity (ii) new price and quantity with a tax of ₹6/5 per unit (iii) total tax revenue (iv) price actually realised by the seller."

**Picture.** The market settles where buyers want exactly what sellers offer. A tax means the seller keeps only $$P - T$$, so supply reacts to that: the supply line shifts up by T, the price rises by less than T, and the quantity falls.

**Diagram spec.** [demand line down, supply line up, cross at (1.4, 2.20); shifted supply crossing at (0.92, 3.16); tax wedge 3.16 → 1.96 shaded as revenue]

**Exam answer.**
| Write | Why |
|---|---|
| $$\tfrac12(5 - P) = 2P - 3 \Rightarrow P = \tfrac{11}{5} = ₹2.20$$, $$X = \tfrac75 = 1.4$$ | MEET |
| Tax: $$X_s' = 2(P - \tfrac65) - 3$$; $$\tfrac12(5 - P) = 2P - \tfrac{27}{5} \Rightarrow P' = \tfrac{79}{25} = ₹3.16$$, $$X' = \tfrac{23}{25} = 0.92$$ | seller reacts to the net price |
| Revenue $$= T\,X' = \tfrac65\times\tfrac{23}{25} = ₹1.104$$ | uses the **new** quantity |
| Seller gets $$P' - T = ₹1.96$$ | its own sub-question |

**Try 1 (L4–5 P2, subsidy):** P = 5 − 2X, P = ½(X + 5), subsidy ₹5/2 (deck puts it on demand). → X = 1, P = ₹3; X′ = 2, P′ = ₹3.50 (buyer pays ₹1); subsidy ₹5.
**Try 2 (L4–5 P3):** Qd = 200 − 10P, Qs = 50 + 15P, then Qs′ = 100 + 15P. → P = 6, Q = 140 → P = 4, Q = 160 (cheaper input, supply up).
**Try 3 (L4–5 P4):** 3Q + 4P = 24, P = ¼Q + 3, tax ⅓. → Q = 3, P = 3.75; Q′ = 8/3, P′ = 4; revenue 8/9; seller 11/3.
**Try 4:** Qd = 120 − 4P, Qs = 20 + 6P, tax ₹5. → P = 10, Q = 80 → P′ = 13, Q′ = 68, revenue ₹340, seller ₹8.

### Q7. Elasticity (3–5 marks)
**Question (L7 P1):** "Price reduced from ₹50 to ₹48 per unit to attract more customers. Demand increased from 100 to 110 units. Calculate the price elasticity of demand."
**Picture.** Elasticity = how strongly quantity reacts, in percent, to a percent change in something (price, income, another good's price, advertising). Above 1 in size: strong reaction.
**Diagram spec.** [two demand curves through one point, flat (elastic) and steep (inelastic)]
**Exam answer.**
| Write | Why |
|---|---|
| $$E_p = \dfrac{\Delta Q}{\Delta P}\cdot\dfrac{P}{Q} = \dfrac{10}{-2}\cdot\dfrac{50}{100} = -2.5$$ | original P and Q |
| $$\lvert E_p\rvert > 1$$ → relatively elastic (revenue rises 5,000 → 5,280) | interpret by size |
**Try 1 (L7 P2):** income 100 → 200, quantity 25 → 30. → $$E_y = 0.2$$: necessity. **Try 2 (L7 P3):** advertising 6,000 → 12,000, quantity 8,000 → 10,000. → $$E_a = 0.25$$. **Try 3:** cross elasticity sign? → + substitutes, − complements, 0 unrelated.

### Q8. Cost sheet: elements of cost (5–8 marks)
**Question (standard type, numbers built for practice):** "Direct materials ₹50,000; direct labour ₹30,000; direct expenses ₹5,000; factory overheads ₹15,000; administration overheads ₹10,000; selling and distribution overheads ₹8,000; 1,000 units made and sold; profit 20% on cost. Prepare a cost sheet and find the selling price per unit."
**Picture.** Cost is built in layers, like a stack: what goes **directly** into the product (material, labour, direct expenses) is the **prime cost**; add the factory's indirect costs (power, supervision) → **works cost**; add office costs → **cost of production**; add selling costs → **total cost**; add profit → **selling price**.
**Diagram spec.** [stacked bar: 85,000 / +15,000 / +10,000 / +8,000 / +23,600, each layer labelled]
**Exam answer.**
| Write | Why |
|---|---|
| Prime cost = 50,000 + 30,000 + 5,000 = **₹85,000** | all direct costs |
| Works (factory) cost = 85,000 + 15,000 = **₹1,00,000** | + factory overheads |
| Cost of production = 1,00,000 + 10,000 = **₹1,10,000** | + office/admin overheads |
| Total cost (cost of sales) = 1,10,000 + 8,000 = **₹1,18,000** | + selling and distribution |
| Selling price = 1,18,000 × 1.2 = **₹1,41,600**, i.e. ₹141.60 per unit | profit on cost |
**Try:** classify: machine oil, wages of a machine operator, factory rent, salesman's salary. → indirect material (factory overhead); direct labour; factory overhead; selling overhead.
**Types of cost (one line each):** fixed vs variable (does it change with output?); direct vs indirect (traceable to one unit?); sunk (already spent, ignore in decisions); opportunity (best alternative forgone); marginal (cost of one more unit).

### Q9. Flexible budget and variance (5–8 marks)
**Question (standard type, numbers built for practice):** "Overheads of a factory: fixed ₹30,000; variable ₹5 per unit; semi-variable ₹6,000 + ₹0.80 per unit. Prepare a flexible budget at 5,000, 7,000 and 9,000 units, with cost per unit. At 7,000 units the actual overhead was ₹80,000: find the variance."
**Picture.** A fixed budget is set for one activity level; a flexible budget recomputes the allowed cost for whatever activity actually happened, using fact 3 (fixed + variable × units). Variance compares actual with that allowed figure: actual cost above budget = unfavourable.
**Diagram spec.** [table: units across, cost lines down] [bar: allowed 76,600 vs actual 80,000, gap 3,400 red]
**Exam answer.**
| Write | Why |
|---|---|
| Budget $$= 30{,}000 + 5u + (6{,}000 + 0.8u)$$ | each cost by its behaviour |
| 5,000 units: ₹65,000 (₹13.00/unit) · 7,000: ₹76,600 (₹10.94) · 9,000: ₹88,200 (₹9.80) | fixed cost spread over more units → cost per unit falls |
| Variance at 7,000 = 80,000 − 76,600 = **₹3,400 unfavourable** | actual cost above allowed |
**Variance in one line (A3 Q11):** variance = actual − budget. **Favourable**: better than budget (cost lower, or revenue higher). **Unfavourable (adverse)**: worse (cost higher, or revenue lower). It points management to the cause (price, usage, efficiency).
**Try:** budgeted sales ₹2,00,000, actual ₹1,80,000. → ₹20,000 unfavourable (revenue below budget).

### Q10. Value analysis (3–8 marks)
**Question (Assignment III Q2):** "A component currently costs ₹1,000 and provides a functional performance of 80 units. After value analysis, the component is redesigned at a cost of ₹800, while its functional performance increases to 90 units. Calculate: 1. Original value. 2. New value. 3. Percentage improvement in value."
**Picture.** Value = what a thing does ÷ what it costs. Value analysis asks of every part "what is its function, and can that function be had cheaper?" Value rises if function goes up, cost goes down, or both.
**Diagram spec.** [two bars: function 80 over cost 1,000 → 0.08; function 90 over cost 800 → 0.1125; arrow +40.6%]
**Exam answer.**
| Write | Why |
|---|---|
| $$Value = \dfrac{function}{cost}$$ | definition |
| Original $$= \dfrac{80}{1000} = 0.08$$ units/₹ | |
| New $$= \dfrac{90}{800} = 0.1125$$ units/₹ | |
| Improvement $$= \dfrac{0.1125 - 0.08}{0.08} = 40.6\%$$ | relative to the original |
**Ways to raise value (A3 Q8):** same function at lower cost · more function at the same cost · much more function at slightly more cost · less unneeded function at much lower cost. Never cut the required function or quality.
**Job plan (L35, a list: only if time is left):** information (facts, costs) → function analysis (verb + noun, e.g. "conduct current") → creative / speculation (brainstorm alternatives) → evaluation (cost each idea) → development / investigation → recommendation and implementation. Miles' short form: **blast** (break the item down, find the function), **create** (alternatives), **refine** (develop the best).
**Types of value:** use value (what it does), esteem value (prestige), cost value, exchange value.

### Q11. Risk vs return (3–8 marks)
**Question (Assignment III Q5):** "Initial investment ₹1,00,000 for both. Expected return: A 10%, B 16%. Risk level: A low, B high. Calculate the expected return in rupees for both projects and compare them. State which project is more suitable for a risk-averse investor."
**Picture.** Return is what you expect to earn; risk is how far the actual result can stray from that. Investors only accept more risk if they're paid more, so riskier projects must offer higher expected returns.
**Diagram spec.** [two bell curves: A narrow around 10%, B wide around 16%] [risk–return line rising]
**Exam answer.**
| Write | Why |
|---|---|
| A: 1,00,000 × 10% = **₹10,000**; B: 1,00,000 × 16% = **₹16,000** | expected return in ₹ |
| B earns ₹6,000 more but its outcome is uncertain | the trade-off |
| A risk-averse investor chooses **A** (stable return); a risk-tolerant one with spare funds may choose B | decision line (also A3 Q4: solar = A, tidal = B) |
**Try (expected value and σ):** returns 10%, 15%, 20% with probabilities 0.3, 0.5, 0.2. → $$E(R) = 3 + 7.5 + 4 = 14.5\%$$; $$\sigma^2 = 0.3(4.5)^2 + 0.5(0.5)^2 + 0.2(5.5)^2 = 12.25$$, $$\sigma = 3.5\%$$; coefficient of variation $$= \dfrac{3.5}{14.5} = 0.24$$ (risk per unit of return: compare projects with it).
**Why high risk → high return (A3 Q9):** investors demand a premium for bearing uncertainty; without it nobody would fund the risky project.

### Q12. Estimates (3–5 marks)
**Question (L10–12):** "Previous CMS: 10,000 lines of code, 1,000 person-hours. New CMS: 15,000 lines. Estimate the effort." **Picture.** Every estimate is rate × size, at a different depth of detail. **Diagram spec.** [accuracy funnel: ROM −50…+100% at the start, definitive −5…+10% at the end]
**Exam answer.**
| Write | Why |
|---|---|
| Analogous: $$1{,}000\times\dfrac{15{,}000}{10{,}000} = 1{,}500$$ person-hours | scale one past project |
| Parametric: rate × quantity (₹180/kg × 625 kg = ₹1,12,500) | statistical rate from many projects |
| Bottom-up: sum the tasks + contingency (740 h × 1.2 = 888 h) | most accurate, slowest |
| ROM: average of the range × size (₹175/sq ft × 10,000 = ₹17.5 L) | earliest, roughest |
**Try:** past 20-storey tower took 30 months; new one 30 storeys. → analogous: 45 months.

### Q13. Section A one-liners (~16 marks in total)
**Question type:** one fact or a 2-line sum each; fast fire. **Picture.** Each is a trunk fact at one value. **Diagram spec.** [a tiny sketch when the item has a graph]
**Exam answer.**
| Write | Why |
|---|---|
| ₹1000 in 5 yr at 10% today: ₹620.92 | $$1000/1.1^5$$ |
| ₹5,000 at 8% for 3 yr: ₹6,298.56 | $$5000\times1.08^3$$ |
| NPV > 0 accept, < 0 reject, = 0 indifferent | |
| IRR > cost of capital → accept | |
| Payback ignores the time value of money and flows after payback | its two cons |
| At EOQ, ordering cost = holding cost | the U's bottom |
| BEP = FC/(p − v); P/V = (p − v)/p | |
| SLM D = (P − F)/n; DDB rate = 2/n | |
| Value = function/cost | |
| Change in quantity demanded = movement along; change in demand = shift | own price vs other factors |
| Technical efficiency < 100%; economic efficiency must be > 100% | output/input vs worth/cost |
| ROM accuracy −50% to +100%; definitive −5% to +10% | slide ranges |
| Opportunity cost = value of the next-best alternative forgone | |
| Inferior good: $$E_y < 0$$; luxury: $$E_y > 1$$ | |
| Sunk cost is ignored in decisions | already spent either way |
| Prime cost = direct material + direct labour + direct expenses | |
| Fixed budget: one activity level; flexible: adjusts with activity | |
| Zero-based budget: every expense justified from zero each period | not last year + x% |
**Try:** P/V 40%, FC ₹80,000. BEP? → ₹2,00,000.

### Q14. Budget and budgetary control theory (5–8 marks)
**Question (Assignment III Q10):** "Explain the major components of budgetary control."
**Picture.** A budget is a plan written in money for a future period; budgetary control is the loop that keeps the firm on that plan: plan → record actual → compare → act. It's a feedback loop, like a thermostat.
**Diagram spec.** [loop: set budget → record actual → variance → find cause → corrective action → back to budget]
**Exam answer.**
| Write | Why |
|---|---|
| Components: (1) objectives and budget preparation (budget committee, budget manual, budget period, key/limiting factor) (2) recording actual performance (3) comparison and variance analysis (4) finding causes and taking corrective action (5) revision of budgets | the loop, step by step |
| Types (by function): sales, production, materials, labour, overhead, cash, capital expenditure budgets → combined into the **master budget** | one per department, then the summary |
| Types (by flexibility): fixed vs flexible; (by period) long/short term; zero-based; performance budget | |
| Advantages: planning, coordination, control of cost, responsibility fixed, efficiency measured | |
| Limitations: based on estimates, rigid if fixed, costly to run, needs management support | |
**Try:** which budget is drawn first, and why? → the sales budget: it fixes the key factor (how much can be sold), and production, materials and cash follow from it.

### Q15. Risk types, value-analysis plan, decision steps (5–8 marks)
**Question (Assignment III Q3):** "Explain the following types of risk in engineering economics: 1. Business Risk 2. Technical Risk 3. Operational Risk 4. Financial Risk 5. Political and Regulatory Risk 6. Environmental and Social Risk. Also explain any two methods of risk management."
**Picture.** Each risk is one thing that can make actual cash flows differ from the plan; name what goes wrong and give one example.
**Diagram spec.** [six boxes around "project cash flow", each with a one-word example]
**Exam answer.**
| Write | Why |
|---|---|
| Business: demand, competition or prices change (sales fall) | market side |
| Technical: technology fails or underperforms (new design doesn't work) | engineering side |
| Operational: breakdowns, human error, supply delays | day-to-day running |
| Financial: interest rates, debt, currency, inability to pay | money side |
| Political and regulatory: law, tax or policy changes, permits | government side |
| Environmental and social: pollution rules, disasters, public opposition | outside world |
| Management methods: **avoid** (drop the risky option), **reduce** (testing, maintenance, diversify), **transfer** (insurance, contracts), **accept** (with a contingency reserve); also sensitivity analysis | pick any two and explain |
**Decision-making steps (L8–9), if asked:** recognise the problem → define the goal → collect data → find feasible alternatives → choose the criterion → model → predict outcomes → choose the best → audit.
**Try:** a supplier strike stops production: which risk, and one method? → operational; reduce it with a second supplier.

### Q16. Economics basics, project financing, system analysis (2–5 marks each) — *only if time is left*
**Question (L1–3, L21, syllabus):** define / differentiate / list.
**Picture.** Each is a short definition; tie it to an example.
**Diagram spec.** [PPC bowed outward; demand and supply cross; financing tree: owners' money vs borrowed money]
**Exam answer.**
| Write | Why |
|---|---|
| Scarcity: wants exceed resources → choice; micro = individual units, macro = aggregates | L1–2 |
| Law of demand: price ↑ → quantity ↓ (substitution + income effect); law of supply: price ↑ → quantity ↑ | L3 |
| Project financing: **equity** (shares; owners, no fixed repayment), **debt** (term loans, debentures; interest and repayment), retained earnings, venture capital, government grants/subsidies, leasing, public–private partnership (BOT) | owners' vs borrowed money |
| System: a set of parts working towards one goal (input → process → output, with feedback); system analysis studies the parts and their links; system engineering designs the whole across its life | syllabus "system concept" |
| Economic systems: capitalist (market decides), socialist (state plans), mixed (both) | L1 |
**Try:** debt vs equity, one difference. → debt must be repaid with interest whatever the profit; equity needn't be repaid and shares in profit.

*Verify every number, trace and program output (by hand, a script, or by running the code) before it goes into this file.*

---

## Solved papers
No MEE2003 paper is in this file yet: Bhomik pastes them into the chat (protocol at the top). On handoff, add each one here.

### Assignment III (Oct 2026)
| Q | Answer |
|---|---|
| 1 LCC | Q4: both ₹5,00,000; per year A ₹50,000, B ₹33,333 → B |
| 2 value | Q10: 0.08 → 0.1125, +40.6% |
| 3 risk types | Q15 |
| 4 solar vs tidal | Q11: risk-averse → solar (A); risk-tolerant with funds → tidal (B) |
| 5 expected return | Q11: ₹10,000 vs ₹16,000 → A for risk-averse |
| 6 NPV at 10/12/14% | Q2: ₹1,37,236 · ₹81,433 · ₹29,924; sensitive, IRR ≈ 15.2% |
| 7 why O&M costs | Q4: they often exceed the first cost over the life (A3 Q1: ₹4 L of A's ₹5 L) |
| 8 raise value | Q10 |
| 9 risk → return | Q11 |
| 10 budgetary control | Q14 |
| 11 variance | Q9 |

### Professor's slide problems (L1–L19)
All 37 are solved in the MTE study pack (`study-pack/`, file 00 has the question → file table); the numerical types are Q2, Q4–Q7, Q12 here. Slide errors flagged as Traps: cloud EAC (Q4), NPV A vs B (Q2), equipment IRR working (Q2).

## Books
| Book | Governs |
|---|---|
| R. Panneerselvam, *Engineering Economics* (T1, not on disk) | truth for methods: depreciation, break-even, replacement, value analysis |
| Riggs, Bedworth & Randhawa (T2) · P.L. Mehta, *Managerial Economics* (T3) | economics basics, demand, elasticity |
| Professor's slides L1–L19 + handwritten notes L14–19 + EOQ sheet | what the professor stressed (in the MTE study pack) |
| Assignment III | the only post-MTE evidence |
