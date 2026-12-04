"""Brute-force check of every answer in frozen/D1-C-excitation-control.md.

For every input combination and every timing signal T_i (exactly one active, as a
4x16 decoder driven by SC guarantees), the flip-flop's next state computed from the
derived input equations + the flip-flop's characteristic table must equal what the
register-transfer statements require, and must equal the present state ("hold")
when no statement's control function is true.
Run:  python verify_excitation.py
"""
from itertools import product

# ---- characteristic tables (Mano Fig. 1-19..1-22) ----
def nxt_jk(q, j, k):
    return [q, 0, 1, 1 - q][2 * j + k]          # 00 hold, 01 clear, 10 set, 11 compl

def nxt_sr(q, s, r):
    assert not (s and r), "S = R = 1 (forbidden) occurred"
    return 1 if s else (0 if r else q)

def nxt_d(q, d):
    return d

def nxt_t(q, t):
    return q ^ t

# ---- excitation table (Mano Table 1-3) self-check against characteristic tables ----
X = None
EXC = {
    "SR": {(0, 0): (0, X), (0, 1): (1, 0), (1, 0): (0, 1), (1, 1): (X, 0)},
    "JK": {(0, 0): (0, X), (0, 1): (1, X), (1, 0): (X, 1), (1, 1): (X, 0)},
    "D":  {(0, 0): (0,), (0, 1): (1,), (1, 0): (0,), (1, 1): (1,)},
    "T":  {(0, 0): (0,), (0, 1): (1,), (1, 0): (1,), (1, 1): (0,)},
}
FN = {"SR": nxt_sr, "JK": nxt_jk, "D": nxt_d, "T": nxt_t}
for ff, tab in EXC.items():
    for (q, q1), ins in tab.items():
        choices = [(0, 1) if v is None else (v,) for v in ins]
        for combo in product(*choices):
            if ff == "SR" and combo == (1, 1):
                continue
            assert FN[ff](q, *combo) == q1, (ff, q, q1, combo)
        # and every input combo NOT allowed by the row must fail (table is complete/minimal)
        for combo in product((0, 1), repeat=len(ins)):
            if ff == "SR" and combo == (1, 1):
                continue
            allowed = all(v is None or v == c for v, c in zip(ins, combo))
            if not allowed:
                assert FN[ff](q, *combo) != q1, (ff, q, q1, combo, "should not work")
print("Table 1-3 excitation tables: consistent with characteristic tables")

checks = 0


def run(name, var_names, t_range, statements, ff, eqs, constraint=lambda v: True):
    """statements: list of (cond(v,T,F) -> bool, op(v,F) -> next value); first true wins."""
    global checks
    n = 0
    for vals in product((0, 1), repeat=len(var_names)):
        v = dict(zip(var_names, vals))
        if not constraint(v):
            continue
        for ti in t_range:
            T = [1 if i == ti else 0 for i in range(16)]
            for F in (0, 1):
                want = F
                for cond, op in statements:
                    if cond(v, T, F):
                        want = op(v, F)
                        break
                ins = [e(v, T, F) for e in eqs]
                got = FN[ff](F, *ins)
                assert got == want, (name, v, ti, F, ins, got, want)
                n += 1
    checks += n
    print(f"{name}: OK ({n} cases)")


NOT = lambda a: 1 - a
C1 = [  # ETE-2026-11 C1 / Mano 5-20
    (lambda v, T, F: v["x"] and T[3], lambda v, F: 1),
    (lambda v, T, F: v["y"] and T[1], lambda v, F: 0),
    (lambda v, T, F: v["z"] and T[2], lambda v, F: 1 - F),
    (lambda v, T, F: v["w"] and T[5], lambda v, F: v["G"]),
]
C1V = ["x", "y", "z", "w", "G"]

# Q01 JK
run("Q01 C1 JK", C1V, range(16), C1, "JK", [
    lambda v, T, F: (v["x"] & T[3]) | (v["z"] & T[2]) | (v["w"] & T[5] & v["G"]),
    lambda v, T, F: (v["y"] & T[1]) | (v["z"] & T[2]) | (v["w"] & T[5] & NOT(v["G"])),
])
# Q02 SR
run("Q02 C1 SR", C1V, range(16), C1, "SR", [
    lambda v, T, F: (v["x"] & T[3]) | (v["z"] & T[2] & NOT(F)) | (v["w"] & T[5] & v["G"]),
    lambda v, T, F: (v["y"] & T[1]) | (v["z"] & T[2] & F) | (v["w"] & T[5] & NOT(v["G"])),
])
# Q03 D
run("Q03 C1 D", C1V, range(16), C1, "D", [
    lambda v, T, F: (v["x"] & T[3]) | (v["z"] & T[2] & NOT(F)) | (v["w"] & T[5] & v["G"])
    | (F & NOT((v["y"] & T[1]) | (v["z"] & T[2]) | (v["w"] & T[5]))),
])
# Q04 T
run("Q04 C1 T", C1V, range(16), C1, "T", [
    lambda v, T, F: (v["x"] & T[3] & NOT(F)) | (v["y"] & T[1] & F) | (v["z"] & T[2])
    | (v["w"] & T[5] & (F ^ v["G"])),
])

# Q05 IEN (Mano Fig. 5-17 / deck unit2 p.44); p = D7 I T3; I/O instr has one bit -> not B6 and B7 together
p = lambda v, T: v["D7"] & v["I"] & T[3]
run("Q05 IEN JK", ["D7", "I", "B7", "B6", "R"], range(16), [
    (lambda v, T, F: p(v, T) and v["B7"], lambda v, F: 1),
    (lambda v, T, F: p(v, T) and v["B6"], lambda v, F: 0),
    (lambda v, T, F: v["R"] and T[2], lambda v, F: 0),
], "JK", [
    lambda v, T, F: p(v, T) & v["B7"],
    lambda v, T, F: (p(v, T) & v["B6"]) | (v["R"] & T[2]),
], constraint=lambda v: not (v["B7"] and v["B6"]))

# Q06 R (Mano 5-23); the flip-flop is R itself, so F plays the role of R
run("Q06 R JK", ["IEN", "FGI", "FGO"], range(16), [
    (lambda v, T, F: (not T[0]) and (not T[1]) and (not T[2]) and v["IEN"] and (v["FGI"] or v["FGO"]),
     lambda v, F: 1),
    (lambda v, T, F: F and T[2], lambda v, F: 0),
], "JK", [
    lambda v, T, F: NOT(T[0] | T[1] | T[2]) & v["IEN"] & (v["FGI"] | v["FGO"]),
    lambda v, T, F: F & T[2],
])

# Q07 overlap twin: aT1: F<-1 ; bT1: F<-F' ; cT4: F<-0 ; set has priority over complement
run("Q07 overlap JK", ["a", "b", "c"], range(16), [
    (lambda v, T, F: v["a"] and T[1], lambda v, F: 1),
    (lambda v, T, F: v["b"] and T[1], lambda v, F: 1 - F),
    (lambda v, T, F: v["c"] and T[4], lambda v, F: 0),
], "JK", [
    lambda v, T, F: T[1] & (v["a"] | v["b"]),
    lambda v, T, F: (NOT(v["a"]) & v["b"] & T[1]) | (v["c"] & T[4]),
])

# Q08 E flip-flop (Mano Table 5-6 statements); D0..D7 one-hot from the 3x8 decoder,
# register-reference instructions have exactly one of B0..B11 set

for d in range(8):
    for bsel in (None, 6, 7, 8, 10, 0):
        Dv = {f"D{i}": int(i == d) for i in range(8)}
        Bv = {f"B{i}": int(i == bsel) for i in range(12)}
        r = lambda v, T: v["D7"] & NOT(v["I"]) & T[3]
        base = dict(Dv, **Bv)
        run_name = f"Q08 E JK (D{d}, B{bsel})"
        stm = [
            (lambda v, T, F: v["D1"] and T[5], lambda v, F: v["Cout"]),
            (lambda v, T, F: r(v, T) and v["B10"], lambda v, F: 0),
            (lambda v, T, F: r(v, T) and v["B8"], lambda v, F: 1 - F),
            (lambda v, T, F: r(v, T) and v["B7"], lambda v, F: v["AC0"]),
            (lambda v, T, F: r(v, T) and v["B6"], lambda v, F: v["AC15"]),
        ]
        names = ["I", "Cout", "AC0", "AC15"]
        def wrap(f, base=base):
            return lambda v, T, F: f(dict(base, **v), T, F)
        J = lambda v, T, F: (v["D1"] & T[5] & v["Cout"]) | (r(v, T) & v["B8"]) \
            | (r(v, T) & v["B7"] & v["AC0"]) | (r(v, T) & v["B6"] & v["AC15"])
        K = lambda v, T, F: (v["D1"] & T[5] & NOT(v["Cout"])) | (r(v, T) & v["B10"]) | (r(v, T) & v["B8"]) \
            | (r(v, T) & v["B7"] & NOT(v["AC0"])) | (r(v, T) & v["B6"] & NOT(v["AC15"]))
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            run(run_name, names, range(16), [(wrap(c), (lambda o: (lambda v, F: o(dict(base, **v), F)))(o)) for c, o in stm],
                "JK", [wrap(J), wrap(K)])
print("Q08 E JK: OK (all D0-D7 x {none,B0,B6,B7,B8,B10})")

# Q09: JK excitation table derived from characteristic table == Table 1-3 (checked at top)
derived = {}
for q, q1 in product((0, 1), repeat=2):
    ok = [(j, k) for j, k in product((0, 1), repeat=2) if nxt_jk(q, j, k) == q1]
    js = {j for j, _ in ok}; ks = {k for _, k in ok}
    derived[(q, q1)] = (js.pop() if len(js) == 1 else X, ks.pop() if len(ks) == 1 else X)
assert derived == EXC["JK"], derived
print("Q09 JK excitation derived from characteristic table == Table 1-3")

# condition-level inputs (present state unknown -> merge the two rows): the 'Needed' table
def merged(ff, op):
    rows = {"set": [(0, 1), (1, 1)], "clear": [(0, 0), (1, 0)], "hold": [(0, 0), (1, 1)],
            "compl": [(0, 1), (1, 0)]}[op]
    out = []
    for i in range(len(EXC[ff][rows[0]])):
        a, b = EXC[ff][rows[0]][i], EXC[ff][rows[1]][i]
        out.append((a, b))
    return out
print("JK merged rows (Q=0 row, Q=1 row):", {op: merged("JK", op) for op in ("set", "clear", "compl", "hold")})
print(f"ALL CHECKS PASSED ({checks} cases)")
