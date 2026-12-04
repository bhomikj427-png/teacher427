# Blind solutions — D1-C (written before opening frozen/D1-C-excitation-control.md)

Sources: Mano 3e §1-6 (Fig. 1-21 JK char. table, Table 1-3 excitation, text on JK 0→0 = J 0, K x), §5-7 interrupt cycle,
Table 5-6, §5-9 "Control of Single Flip-flops" + Fig. 5-17, problems 5-20 / 5-23; Nov-2026 solution QC1.
Python check: brute-force simulation of every derived input equation against the RTL statements (all cases, one Tᵢ
active at a time) — 0 mismatches for Q01–Q04, Q07, Q08 (script in session scratchpad, chk.py).

Excitation tables (Mano Table 1-3; values not legible in OCR, derived from the characteristic tables, consistent with
Mano's text "0→0: J must be 0, K is x"):
- SR: 0→0: S 0, R x · 0→1: 1 0 · 1→0: 0 1 · 1→1: x 0
- D: D = Q(t+1) (0,1,0,1)
- JK: 0→0: 0 x · 0→1: 1 x · 1→0: x 1 · 1→1: x 0
- T: 0→0: 0 · 0→1: 1 · 1→0: 1 · 1→1: 0

## Q01 (JK) — matches Nov-2026 sol QC1
| Cond | Op | Needed | J | K |
|---|---|---|---|---|
| xT3 | F←1 | set | 1 | 0 |
| yT1 | F←0 | clear | 0 | 1 |
| zT2 | F←F′ | complement | 1 | 1 |
| wT5 | F←G | G | G | G′ |
| none | hold | — | 0 | 0 |
J = xT3 + zT2 + wT5G ; K = yT1 + zT2 + wT5G′. zT2 and wT5 formed once, shared. 6 AND + 1 NOT + 2 OR (3-input).

## Q02 (SR)
F←1: S1 R0; F←0: S0 R1; F←F′ depends on F: F=0 → S1 R0, F=1 → S0 R1 ⇒ S = F′, R = F; F←G: S = G, R = G′.
S = xT3 + zT2F′ + wT5G ; R = yT1 + zT2F + wT5G′ (F, F′ from the flip-flop outputs). S = R = 1 never occurs.
Gates: AND xT3, yT1, zT2, wT5; AND zT2·F′, zT2·F, wT5·G, wT5·G′ (8 two-input AND) or 6 three-input AND; 1 NOT (G′); 2 OR.

## Q03 (D)
D = Q(t+1): D = xT3 + zT2F′ + wT5G + F·(no condition), no condition = (xT3 + yT1 + zT2 + wT5)′.
Simplifies (absorption of xT3) to D = xT3 + zT2F′ + wT5G + F·(yT1 + zT2 + wT5)′. yT1 contributes no 1-term (D = 0).
Key point: a D flip-flop has no "hold" input combination, so the hold case must be fed back from F.

## Q04 (T)
T = 1 when the state must change: F←1: T = F′; F←0: T = F; F←F′: T = 1; F←G: T = F ⊕ G; none: T = 0.
T = xT3F′ + yT1F + zT2 + wT5(F ⊕ G). Gates: 4 AND (+ xT3,wT5 sub-ANDs if 2-input), 1 XOR, 1 OR (4-input).

## Q05 (IEN, Mano Fig. 5-17)
pB7: set → J; pB6: clear → K; RT2: clear → K. J = pB7, K = pB6 + RT2, p = D7IT3.
Gates: AND(D7,I,T3)=p; AND(p,B7)→J; AND(p,B6), AND(R,T2), OR → K.

## Q06 (R, Mano 5-23)
Statements (Mano §5-7, Table 5-6): T0′T1′T2′(IEN)(FGI + FGO): R←1 ; RT2: R←0.
J = T0′T1′T2′·IEN·(FGI + FGO) ; K = RT2.
Min gates: T0′T1′T2′ = (T0 + T1 + T2)′ → 1 NOR; 1 OR (FGI+FGO); 1 AND (3-input) → J; 1 AND (R,T2) → K. Total 4 gates.

## Q07 (overlap, set priority)
aT1: set (1,0); bT1: complement (1,1); a=b=1 at T1 ⇒ set wins ⇒ K must be 0 then ⇒ complement term gated by a′.
J = aT1 + bT1 = (a + b)T1 ; K = a′bT1 + cT4. Gates: OR(a,b) + AND(·T1) → J; NOT a, AND(a′,b,T1), AND(c,T4), OR → K.
(3 AND, 2 OR, 1 NOT.) Trap: writing K = bT1 + cT4 gives complement (not set) when a=b=1 and F=1.

## Q08 (E)
| Cond | Op | J | K |
|---|---|---|---|
| D1T5 | E←Cout | Cout | Cout′ |
| rB10 | E←0 | 0 | 1 |
| rB8 | E←E′ | 1 | 1 |
| rB7 | E←AC(0) | AC(0) | AC(0)′ |
| rB6 | E←AC(15) | AC(15) | AC(15)′ |
J = D1T5·Cout + rB8 + rB7·AC(0) + rB6·AC(15)
K = D1T5·Cout′ + rB10 + rB8 + rB7·AC(0)′ + rB6·AC(15)′
Shared: r = D7I′T3 (one AND), D1T5, rB8, rB7, rB6 each formed once and used by J and K.

## Q09 (characteristic vs excitation)
Characteristic table: given inputs (and Q(t)) → next state Q(t+1) (analysis). Excitation table: given required
transition Q(t)→Q(t+1) → the input values that cause it (design) [Mano §1-6 text].
From JK char. (00 hold, 01 clear, 10 set, 11 complement): 0→0: J0 K0 (hold) or J0 K1 (clear) ⇒ 0 x; 0→1: J1 K0 or J1 K1 ⇒ 1 x;
1→0: J0 K1 or J1 K1 ⇒ x 1; 1→1: J0 K0 or J1 K0 ⇒ x 0. Same as Table 1-3.
