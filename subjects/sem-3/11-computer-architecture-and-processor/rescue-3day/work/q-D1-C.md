#### Q D1-T5-01 | marks 8 | origin: ETE-2026-11 C1 (= Mano 5-20 = A2 Q9) | role: teach
Flip-flop F: xT3: F ← 1 ; yT1: F ← 0 ; zT2: F ← F' ; wT5: F ← G. Otherwise F unchanged. Draw the logic diagram of the gates forming the control functions and inputs of F. Use a JK flip-flop, minimize gates.

#### Q D1-T5-02 | marks 8 | origin: twin of ETE-2026-11 C1 (SR flip-flop) | role: test
Same statements as C1 (xT3: F ← 1; yT1: F ← 0; zT2: F ← F′; wT5: F ← G; otherwise F unchanged). Use an SR flip-flop and minimize the number of gates.

#### Q D1-T5-03 | marks 8 | origin: twin of ETE-2026-11 C1 (D flip-flop) | role: test
Same statements as C1 (xT3: F ← 1; yT1: F ← 0; zT2: F ← F′; wT5: F ← G; otherwise F unchanged). Use a D flip-flop.

#### Q D1-T5-04 | marks 8 | origin: twin of ETE-2026-11 C1 (T flip-flop) | role: opener
Same statements as C1 (xT3: F ← 1; yT1: F ← 0; zT2: F ← F′; wT5: F ← G; otherwise F unchanged). Use a T flip-flop.

#### Q D1-T5-05 | marks 4 | origin: deck unit2 p.44 "Control of Flags" (= Mano §5-9 "Control of Single Flip-flops", Fig. 5-17) | role: opener
IEN changes by: pB7: IEN ← 1 (ION); pB6: IEN ← 0 (IOF); RT2: IEN ← 0 (end of interrupt cycle), where p = D7IT3. Derive the control gates for IEN using a JK flip-flop.

#### Q D1-T5-06 | marks 8 | origin: Mano 5-23 | role: test
Show the complete logic of the interrupt flip-flop R in the basic computer. Use a JK flip-flop and minimize the number of gates.

#### Q D1-T5-07 | marks 8 | origin: twin of ETE-2026-11 C1 (overlapping conditions in one Tᵢ) | role: test
A flip-flop F is controlled by: aT1: F ← 1 ; bT1: F ← F′ ; cT4: F ← 0. If a = b = 1 during T1, the set has priority. Otherwise F does not change. Use a JK flip-flop and minimize the number of gates.

#### Q D1-T5-08 | marks 8 | origin: twin of Mano 5-20 using the E statements of Mano Table 5-6 | role: test
In the basic computer the flip-flop E is changed by: D1T5: E ← Cout (ADD); rB10: E ← 0 (CLE); rB8: E ← E′ (CME); rB7: E ← AC(0) (CIR); rB6: E ← AC(15) (CIL), where r = D7I′T3. Derive the control gates for E using a JK flip-flop; minimize the number of gates.

#### Q D1-T5-09 | marks 4 | origin: Mano ch.1 problem "derive the excitation table for the JK flip-flop and compare with Table 1-3" (number illegible in OCR, between 1-17 and 1-20) | role: test
Differentiate between the characteristic table and the excitation table of a flip-flop. Using the characteristic table of the JK flip-flop, derive its excitation table.
