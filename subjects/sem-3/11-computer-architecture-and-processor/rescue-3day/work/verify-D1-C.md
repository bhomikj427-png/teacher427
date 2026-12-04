# Verify D1-C (frozen/D1-C-excitation-control.md) — independent verifier, 2026-12-04

Procedure: blind solutions first (`work/blind-D1-C.md`, written before the frozen file was opened); my own brute-force
simulation of every input equation against the RTL statements (0 mismatches, Q01–Q04, Q07, Q08); then compared. Also ran
the frozen agent's `work/verify_excitation.py` → "ALL CHECKS PASSED (29952 cases)".

## Table 1-3 (written from memory by the frozen agent)
The OCR of Mano Table 1-3 has no values (blank rows). Checked instead against Mano's characteristic tables (Figs. 1-19 to
1-22) and Mano's own text p.28 ("0 → 0 … J must be 0 … K … don't-care x"). All 16 rows correct:
SR 0x/10/01/x0, JK 0x/1x/x1/x0, D 0/1/0/1, T 0/1/1/0. **AGREE.**

## Per question
| Q | Verdict | Notes |
|---|---|---|
| D1-T5-01 (JK, ETE-2026-11 C1) | AGREE | J = xT₃ + zT₂ + wT₅G, K = yT₁ + zT₂ + wT₅G′; 6 AND + 1 NOT + 2 OR — identical to the professor's QC1 solution (table columns, "JK = 00 hold, 10 set, 01 reset, 11 complement" line, "Collecting the 1s", sharing sentence, closing hold sentence). Excitation table added in front, as SPEC requires; does not contradict the professor. Figure CROP: solution PDF page 5 does hold the diagram + "Total: 6 AND…" line (page 4 holds the table) — correct. |
| D1-T5-02 (SR) | AGREE | S = xT₃ + zT₂F′ + wT₅G, R = yT₁ + zT₂F + wT₅G′; 8 AND + 1 NOT + 2 OR. fig-c1-sr complete (F, F′ feedback shown). |
| D1-T5-03 (D) | AGREE | D = xT₃ + zT₂F′ + wT₅G + F·(yT₁ + zT₂ + wT₅)′; absorption step correct; 7 AND + 1 NOR + 1 OR counted correctly; fig-c1-d complete. |
| D1-T5-04 (T) | AGREE | T = xT₃F′ + yT₁F + zT₂ + wT₅(F ⊕ G); gate count correct; fig complete. |
| D1-T5-05 (IEN) | AGREE | J = pB₇, K = pB₆ + RT₂, p = D₇IT₃. Deck unit2 p.44 "CONTROL OF FLAGS" confirmed to hold the statements + JK diagram (CROP target correct); matches Mano Fig. 5-17 text. 4-mark length fine. |
| D1-T5-06 (R, Mano 5-23) | AGREE | J = T₀′T₁′T₂′·IEN·(FGI + FGO), K = RT₂; NOR3 trick valid; 1 NOR + 1 OR + 2 AND. Source tags checked: deck unit2 p.37 carries "T0′T1′T2′(IEN)(FGI + FGO): R ← 1"; Mano §5-7 carries RT₂: R ← 0. |
| D1-T5-07 (overlap) | AGREE | J = T₁(a + b), K = a′bT₁ + cT₄; 3 AND + 2 OR + 1 NOT; set-priority check line present. |
| D1-T5-08 (E) | AGREE + minor CLARITY-ISSUE | Equations identical to mine; D₁T₅ = ADD's E ← Cout step and rB₁₀/B₈/B₇/B₆ = CLE/CME/CIR/CIL confirmed in Mano Table 5-6 / deck p.40–41. Clarity: r = D₇I′T₃ uses I′ but the answer/figure never says where I′ comes from — add "I′ from the Q′ output of flip-flop I" (no gate counted) so the gate count (12 AND + 3 NOT + 2 OR) is not challenged. |
| D1-T5-09 (char. vs excitation) | AGREE + minor note | Derivation and table correct; matches Mano p.28 definitions. Origin: the problem is Mano ch.1 end-of-chapter (text "Using the information from the characteristic table of the JK flip-flop listed in Fig. 1-21(b), derive the excitation table…") — number still unconfirmed from OCR; tag as written is honest, leave. |

## Definitions / method / sources
- Every term used (characteristic table, excitation table, don't-care, control function, timing signal, gate sharing) is
  defined before use. Mano §4-1 quote ("A control function is a Boolean variable that is equal to 1 or 0") present in
  OCR; 4 × 16 timing decoder present (§5-4). Tags plausible.
- Method order (excitation table → condition table → collect 1s → share → draw → hold sentence) is followed in all 8
  derivation questions. Nothing contradicts the Nov-2026 solution's choices (no X left in the condition table, K = 0 for
  set, J = 0 for clear, G/G′ for transfer, 6-AND count).

## Totals
AGREE 9 / DISAGREE 0 / METHOD-ISSUE 0 / CLARITY-ISSUE 1 (Q08, I′ source) + 1 cosmetic note (Q09 problem number).
