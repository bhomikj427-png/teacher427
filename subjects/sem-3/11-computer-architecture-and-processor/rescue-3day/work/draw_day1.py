import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from dlib import *
OUT = os.path.join(os.path.dirname(__file__), "..", "src", "svg")
os.makedirs(OUT, exist_ok=True)
FIGS = {}
def fig(f): FIGS[f.__name__.replace("_", "-")] = f; return f
def tri(c, x, y, w, h, ctrl=None):
    """right-pointing 3-state buffer; (x,y)=left-centre. returns in,out,ctrl pt (bottom)"""
    c.ax.add_patch(Polygon([(x, y - h / 2), (x, y + h / 2), (x + w, y)], fc="white", ec=K, lw=1.3, zorder=2))
    cx = x + w * 0.35
    return dict(inp=(x, y), out=(x + w, y), ctl=(cx, y - h / 2 + (h / 2) * 0.35 / 1.0 * 1.0 * (cx - x) / w * 0 + (h / 2) * ((cx - x) / w)))

@fig
def fig_tsb_4reg():
    c = C(18.5, 23)
    ys = [20.0, 17.8, 15.6, 13.4]; bx = 9.5
    c.line([(bx, 12.6), (bx, 20.8)], lw=5)
    c.line([(bx, 20.8), (bx, 22.1)], lw=1.3, arrow=True)
    c.txt(bx + 0.4, 22.1, "to inputs of R0\u2013R3 (LD)", ha="left")
    c.txt(bx - 0.4, 20.9 + 0.6, "4-line common bus", ha="right")
    dec_x = 13.0
    c.box(dec_x, 11.6, 2.8, 8.4, "2 \u00d7 4\ndecoder")
    for i, y in enumerate(ys):
        c.box(0.6, y - 0.6, 3.2, 1.2, f"Register R{i}")
        c.line([(3.8, y), (6.0, y)], arrow=True); c.slash(4.9, y, 4)
        t = tri(c, 6.0, y, 1.4, 1.0)
        c.line([(7.4, y), (bx, y)])
        gy = y - 0.9; px = 6.7
        c.line([(dec_x, gy), (px, gy), (px, y - 0.25)], arrow=True)
        c.txt(dec_x + 0.15, gy, f"D{i}", ha="left", zorder=6)
        c.txt(8.0, gy + 0.3, f"D{i}")
    for lab, y in (("S1", 18.5), ("S0", 16.0), ("E", 13.5)):
        c.line([(17.0, y), (dec_x + 2.8, y)], arrow=True); c.txt(17.15, y, lab, ha="left")
    # detail
    c.txt(7.5, 8.4, "Detail: bus line 0", fs=11)
    dy = [6.2, 4.9, 3.6, 2.3]; jx = 8.6
    for i, y in enumerate(dy):
        c.txt(4.5, y, f"R{i}(0)", ha="right")
        c.line([(4.6, y), (6.0, y)], arrow=True)
        c.ax.add_patch(Polygon([(6.0, y - 0.35), (6.0, y + 0.35), (7.0, y)], fc="white", ec=K, lw=1.3, zorder=2))
        px = 6.35
        c.line([(px, y - 0.58), (px, y - 0.23)], arrow=True)
        c.txt(px + 0.12, y - 0.62, f"D{i}", ha="left", va="top")
        c.line([(7.0, y), (jx, y)])
    c.line([(jx, dy[0]), (jx, dy[-1])], lw=2.2)
    c.line([(jx, (dy[0] + dy[-1]) / 2), (11.2, (dy[0] + dy[-1]) / 2)], arrow=True)
    c.txt(11.4, (dy[0] + dy[-1]) / 2, "Bus line 0", ha="left")
    c.txt(9.2, 0.6, "each triangle = 4 buffers, 16 in total", fs=11)
    return c

def table(c, x, y, colw, rowh, rows, fs=None, header=True):
    """top-left (x,y); rows list of lists"""
    W = sum(colw); H = rowh * len(rows)
    c.box(x, y - H, W, H, lw=1.2)
    for r, row in enumerate(rows):
        yy = y - rowh * (r + 0.5)
        if r: c.line([(x, y - rowh * r), (x + W, y - rowh * r)], lw=1.0)
        xx = x
        for j, cell in enumerate(row):
            if j: c.line([(xx, y - rowh * len(rows)), (xx, y)], lw=1.0) if r == 0 else None
            c.txt(xx + colw[j] / 2 if j < len(row) - 1 or len(colw) == len(row) and not str(cell).startswith("R") else xx + 0.2, yy, cell, fs=fs,
                  ha="center" if j < len(row) - 1 else "left")
            xx += colw[j]

@fig
def fig_410():
    c = C(16, 18.6)
    o = 4.4
    c.box(0.6, o + 11.0, 3.6, 1.8, "Register R2")
    c.box(8.0, o + 9.8, 4.4, 3.0, "4-bit Adder")
    c.box(8.0, o + 5.0, 4.4, 1.8, "Quad 2 \u00d7 1 MUX")
    c.box(8.0, o + 1.6, 4.4, 1.8, "Register R1")
    c.line([(4.2, o + 11.9), (8.0, o + 11.9)], arrow=True); c.slash(6.4, o + 11.9, 4); c.txt(7.85, o + 12.3, "B", ha="right", fs=9)
    c.dot(5.2, o + 11.9)
    c.line([(5.2, o + 11.9), (5.2, o + 7.9), (9.0, o + 7.9), (9.0, o + 6.8)], arrow=True)
    c.txt(9.25, o + 7.35, "I0", ha="left")
    c.line([(11.4, o + 9.8), (11.4, o + 6.8)], arrow=True); c.txt(11.65, o + 8.3, "I1 (sum)", ha="left")
    c.line([(12.4, o + 2.5), (14.6, o + 2.5), (14.6, o + 14.1), (10.2, o + 14.1), (10.2, o + 12.8)], arrow=True)
    c.slash(14.6, o + 8.0, 4, dy=0.0); c.txt(10.0, o + 13.4, "A", ha="right", fs=9)
    c.line([(10.2, o + 5.0), (10.2, o + 3.4)], arrow=True); c.slash(10.2, o + 4.2, 4)
    c.line([(5.0, o + 5.9), (8.0, o + 5.9)], arrow=True); c.txt(4.9, o + 5.9, "Select = x", ha="right")
    c.line([(5.0, o + 2.9), (8.0, o + 2.9)], arrow=True); c.txt(4.9, o + 2.9, "Load = T", ha="right")
    c.line([(5.0, o + 2.0), (8.0, o + 2.0)], arrow=True); c.txt(4.9, o + 2.0, "Clock", ha="right")
    c.line([(8.0, o + 1.8), (8.35, o + 2.0), (8.0, o + 2.2)], lw=1.1)
    rows = [["T", "x", "action"], ["0", "\u00d7", "no load, R1 unchanged"],
            ["1", "1", "R1 \u2190 R1 + R2  (MUX passes sum)"], ["1", "0", "R1 \u2190 R2  (MUX passes R2)"]]
    x0, y0, rh = 2.0, 3.6, 0.8
    cw = [1.2, 1.2, 9.6]
    c.box(x0, y0 - rh * 4, sum(cw), rh * 4)
    for r in range(1, 4): c.line([(x0, y0 - rh * r), (x0 + sum(cw), y0 - rh * r)], lw=1)
    c.line([(x0 + 1.2, y0), (x0 + 1.2, y0 - 4 * rh)], lw=1); c.line([(x0 + 2.4, y0), (x0 + 2.4, y0 - 4 * rh)], lw=1)
    for r, row in enumerate(rows):
        yy = y0 - rh * (r + .5)
        c.txt(x0 + .6, yy, row[0]); c.txt(x0 + 1.8, yy, row[1]); c.txt(x0 + 2.7, yy, row[2], ha="left")
    return c

def clk(c, pt, d=0.22):
    x, y = pt
    c.line([(x, y - d), (x + 0.32, y), (x, y + d)], lw=1.1)

@fig
def fig_411():
    c = C(19.6, 15.5)
    c.box(1.2, 12.6, 4.4, 1.7, "R2 (4-bit register)")
    clk(c, (1.2, 13.1)); 
    c.box(5.6, 8.6, 5.0, 2.8, "4-bit adder")
    c.txt(8.8, 11.05, "A", fs=9); c.txt(6.4, 11.05, "B", fs=9)
    c.box(12.6, 2.6, 5.0, 5.4, "R1 (4-bit counter\nwith parallel load)")
    ins = {"I0\u2013I3": 7.1, "Load": 5.8, "Increment": 4.6, "": 3.3}
    for lab, y in ins.items():
        if lab: c.txt(12.75, y, lab, ha="left", fs=9)
    clk(c, (12.6, 3.3)); c.txt(12.95, 3.3, "Clock", ha="left", fs=9) if False else None
    c.txt(13.3, 3.05, "Clock", ha="left", fs=9, va="top")
    # R2 -> adder B
    c.line([(3.4, 12.6), (3.4, 12.0), (6.4, 12.0), (6.4, 11.4)], arrow=True); c.slash(5.0, 12.0, 4)
    # R1 out -> adder A
    c.line([(17.6, 7.1), (18.1, 7.1), (18.1, 14.8), (8.8, 14.8), (8.8, 11.4)], arrow=True); c.slash(18.1, 11.0, 4, dy=0)
    c.txt(16.0, 7.1, "", fs=9)
    # Cin
    c.line([(4.6, 9.6), (5.6, 9.6)], arrow=True); c.txt(4.5, 9.6, "Cin = 0", ha="right")
    # adder S -> R1 I
    c.line([(8.8, 8.6), (8.8, 7.1), (12.6, 7.1)], arrow=True); c.slash(8.8, 7.85, 4)
    c.txt(9.0, 8.1, "S0\u2013S3", ha="left", fs=9)
    # control
    c.txt(1.4, 5.8, "x", ha="right"); c.line([(1.5, 5.8), (12.6, 5.8)], arrow=True); c.dot(2.2, 5.8)
    n = c.inv(3.4, 4.82)
    c.line([(2.2, 5.8), (2.2, 4.82), n["ins"][0]])
    a = c.gate("and", 8.0, 4.6, 2)
    c.line([n["out"], (5.4, 4.82), (5.4, a["ins"][0][1] ), a["ins"][0]]) if False else c.line([n["out"], a["ins"][0]])
    c.txt(5.4, 5.1, "x\u2032", fs=9)
    c.txt(5.3, a["ins"][1][1], "y", ha="right"); c.line([(5.4, a["ins"][1][1]), a["ins"][1]])
    c.line([a["out"], (12.6, 4.6)], arrow=True); c.txt(10.6, 4.9, "x\u2032y", fs=9)
    # clock
    c.txt(0.2, 2.4, "Clock", ha="left"); c.line([(1.7, 2.4), (11.8, 2.4), (11.8, 3.3), (12.6, 3.3)], arrow=True)
    c.dot(0.9, 2.4) if False else None
    c.line([(1.0, 2.4), (1.0, 13.1), (1.2, 13.1)])
    c.dot(1.0, 2.4)
    return c

def lab(c, text, pt, dx=0.7, fs=None):
    c.txt(pt[0] - dx - 0.08, pt[1], text, ha="right", fs=fs)
    c.line([(pt[0] - dx, pt[1]), pt])

def drop(c, pt, to, xm=None, arrow=False, dot=False):
    c.wire(pt, to, xm=xm, arrow=arrow, dot=dot)

def ffbox(c, x, y, w, h, name, pins, outs):
    return c.ff(x, y, w, h, name, pins, outs)

@fig
def fig_sc_decoder():
    c = C(17, 11.5)
    c.box(1.5, 3.2, 4.2, 4.6, "4-bit\nsequence\ncounter SC")
    for t, y in (("INR", 6.8), ("CLR", 5.5)):
        c.line([(0.1, y), (1.5, y)], arrow=True); c.txt(0.2, y + 0.35, t, ha="left", fs=9)
    c.line([(0.1, 4.2), (1.5, 4.2)], arrow=True); c.txt(0.2, 4.55, "clock", ha="left", fs=9)
    clk(c, (1.5, 4.2))
    c.line([(5.7, 5.5), (8.4, 5.5)], arrow=True); c.slash(7.0, 5.5, 4)
    c.box(8.4, 1.0, 3.8, 9.0, "4 \u00d7 16\ndecoder")
    for y, n in ((9.0, "T\u2080"), (7.6, "T\u2081"), (2.2, "T\u2081\u2085")):
        c.line([(12.2, y), (14.0, y)], arrow=True); c.txt(14.2, y, n, ha="left", fs=11)
    c.txt(13.1, 4.8, "\u22ee", fs=14)
    c.txt(10.3, 0.35, "only one T\u1d62 = 1 at a time", fs=11)
    return c

def ff_feed(c, f, nin=None):
    pass

@fig
def fig_c1_sr():
    c = C(24, 19)
    # L1
    A = c.gate("and", 3.4, 16.0); lab(c, "x", A["ins"][0]); lab(c, "T₃", A["ins"][1])
    B = c.gate("and", 3.4, 9.6); lab(c, "z", B["ins"][0]); lab(c, "T₂", B["ins"][1])
    P = c.gate("and", 3.4, 7.0); lab(c, "w", P["ins"][0]); lab(c, "T₅", P["ins"][1])
    Cg = c.gate("and", 3.4, 5.0); lab(c, "y", Cg["ins"][0]); lab(c, "T₁", Cg["ins"][1])
    for g, n, dy in ((A, "A", .65), (B, "B", .65), (P, "P", .65), (Cg, "C", .65)):
        c.txt(g["out"][0] + 0.25, g["out"][1] + dy - 0.15, n, fs=10)
    N = c.inv(6.4, 1.8)
    c.txt(4.9, 1.8, "G", ha="right"); c.line([(5.0, 1.8), N["ins"][0]]); c.dot(5.4, 1.8)
    c.txt(N["out"][0] + 0.3, 2.2, "G′", fs=10)
    # L2
    BF1 = c.gate("and", 9.2, 13.2); BF2 = c.gate("and", 9.2, 6.0)
    PG1 = c.gate("and", 9.2, 10.8); PG2 = c.gate("and", 9.2, 3.2)
    # B fan-out
    c.line([B["out"], (5.0, 9.6)]); c.dot(5.0, 9.6)
    c.line([(5.0, 9.6), (5.0, 13.42), BF1["ins"][0]], arrow=True)
    c.line([(5.0, 9.6), (5.0, 6.22), BF2["ins"][0]], arrow=True)
    # P fan-out
    c.line([P["out"], (4.6, 7.0)]); c.dot(4.6, 7.0)
    c.line([(4.6, 7.0), (4.6, 11.02), PG1["ins"][0]], arrow=True)
    c.line([(4.6, 7.0), (4.6, 3.42), PG2["ins"][0]], arrow=True)
    # G rail
    c.line([(5.4, 1.8), (5.4, 10.58), PG1["ins"][1]], arrow=True)
    c.line([N["out"], (7.6, 1.8), (7.6, 2.98), PG2["ins"][1]], arrow=True)
    lab(c, "", PG1["ins"][1], 0)
    # OR gates
    ORS = c.gate("or", 14.0, 12.4, 3); ORR = c.gate("or", 14.0, 4.8, 3)
    c.line([A["out"], (12.0, 16.0), (12.0, ORS["ins"][0][1]), ORS["ins"][0]], arrow=True)
    c.wire(BF1["out"], ORS["ins"][1], xm=12.4, arrow=True)
    c.wire(PG1["out"], ORS["ins"][2], xm=12.8, arrow=True)
    c.line([Cg["out"], (11.6, 5.0), (11.6, ORR["ins"][0][1]), ORR["ins"][0]], arrow=True)
    c.wire(BF2["out"], ORR["ins"][1], xm=12.4, arrow=True)
    c.wire(PG2["out"], ORR["ins"][2], xm=12.8, arrow=True)
    c.txt(12.9, 15.4, "", fs=9)
    p = c.ff(17.0, 3.6, 3.6, 10.0, "SR\nflip-flop", [("S", 0.88), ("clk", 0.5), ("R", 0.12)], [("Q′", 0.75), ("Q", 0.25)])
    c.line([ORS["out"], p["S"]], arrow=True); c.line([ORR["out"], p["R"]], arrow=True)
    c.txt(15.6, 8.6, "clk", ha="right"); c.line([(15.7, 8.6), p["clk"]], arrow=True); clk(c, p["clk"])
    qp, q = p["Q′"], p["Q"]
    c.line([qp, (22.4, qp[1]), (22.4, 18.0), (7.0, 18.0), (7.0, BF1["ins"][1][1]), BF1["ins"][1]], arrow=True)
    c.line([q, (22.4, q[1]), (22.4, 0.4), (7.0, 0.4), (7.0, BF2["ins"][1][1]), BF2["ins"][1]], arrow=True)
    c.txt(21.8, qp[1] + 0.4, "F′", ha="left"); c.txt(21.8, q[1] + 0.4, "F", ha="left")
    c.txt(8.3, 12.7, "", fs=9)
    return c

@fig
def fig_c1_d():
    c = C(25, 17)
    A = c.gate("and", 3.4, 14.2); lab(c, "x", A["ins"][0]); lab(c, "T₃", A["ins"][1])
    B = c.gate("and", 3.4, 9.6); lab(c, "z", B["ins"][0]); lab(c, "T₂", B["ins"][1])
    P = c.gate("and", 3.4, 6.6); lab(c, "w", P["ins"][0]); lab(c, "T₅", P["ins"][1])
    Cg = c.gate("and", 3.4, 3.6); lab(c, "y", Cg["ins"][0]); lab(c, "T₁", Cg["ins"][1])
    for g, n in ((A, "A"), (B, "B"), (P, "P"), (Cg, "C")):
        c.txt(g["out"][0] + 0.25, g["out"][1] + 0.5, n)
    BF = c.gate("and", 9.2, 11.6); PG = c.gate("and", 9.2, 8.2)
    NR = c.gate("nor", 9.2, 4.0, 3); FN = c.gate("and", 12.6, 3.0)
    # B -> BF in1, NOR in2
    c.line([B["out"], (5.0, 9.6)]); c.dot(5.0, 9.6)
    c.line([(5.0, 9.6), (5.0, 11.82), BF["ins"][0]], arrow=True)
    c.line([(5.0, 9.6), (5.0, 4.0), NR["ins"][1]], arrow=True)
    c.line([P["out"], (4.6, 6.6)]); c.dot(4.6, 6.6)
    c.line([(4.6, 6.6), (4.6, 8.42), PG["ins"][0]], arrow=True)
    c.line([(4.6, 6.6), (4.6, 4.41 - 0.0), (4.6, 4.0 - 0.41), NR["ins"][2]], arrow=True) if False else None
    c.line([(4.6, 6.6), (4.6, 3.59), NR["ins"][2]], arrow=True)
    c.line([Cg["out"], (5.4, 3.6), (5.4, NR["ins"][0][1]), NR["ins"][0]], arrow=True)
    c.txt(5.5, 4.55, "", fs=9)
    # G into PG
    lab(c, "G", PG["ins"][1])
    c.wire(NR["out"], FN["ins"][1], xm=11.0, arrow=True)
    c.txt(10.9, 4.35, "N", fs=10)
    lab(c, "F", FN["ins"][0], dx=0.5) if False else None
    OR = c.gate("or", 15.4, 9.0, 4)
    c.line([A["out"], (12.2, 14.2), (12.2, OR["ins"][0][1]), OR["ins"][0]], arrow=True)
    c.wire(BF["out"], OR["ins"][1], xm=13.0, arrow=True)
    c.wire(PG["out"], OR["ins"][2], xm=13.6, arrow=True)
    c.wire(FN["out"], OR["ins"][3], xm=14.2, arrow=True)
    p = c.ff(18.0, 6.4, 3.6, 5.2, "D\nflip-flop", [("D", 0.65), ("clk", 0.25)], [("Q′", 0.78), ("Q", 0.22)])
    c.line([OR["out"], (17.0, 9.0), (17.0, p["D"][1]), p["D"]], arrow=True) if False else c.line([OR["out"], (17.0, 9.0), (17.0, p["D"][1]), p["D"]], arrow=True)
    c.txt(16.6, p["clk"][1], "clk", ha="right"); c.line([(16.7, p["clk"][1]), p["clk"]], arrow=True); clk(c, p["clk"])
    qp, q = p["Q′"], p["Q"]
    # F' feedback to BF in2 (top route); F feedback to FN in1 (bottom route)
    c.line([qp, (23.4, qp[1]), (23.4, 16.0), (7.0, 16.0), (7.0, BF["ins"][1][1]), BF["ins"][1]], arrow=True)
    c.line([q, (23.4 - 0.0, q[1]) if False else (22.6, q[1]), (22.6, 0.5), (7.6, 0.5), (7.6, 1.0), (11.5, 1.0), (11.5, FN["ins"][0][1]), FN["ins"][0]], arrow=True) if False else None
    c.line([q, (22.6, q[1]), (22.6, 0.5), (11.2, 0.5), (11.2, FN["ins"][0][1]), FN["ins"][0]], arrow=True)
    c.txt(21.9, qp[1] + 0.4, "F′", ha="left"); c.txt(21.9, q[1] - 0.45, "F", ha="left")
    return c


@fig
def fig_c1_t():
    c = C(22, 19)
    G1 = c.gate("and", 3.6, 15.0, 3); lab(c, "x", G1["ins"][0]); lab(c, "T₃", G1["ins"][1])
    G2 = c.gate("and", 3.6, 11.0, 3); lab(c, "y", G2["ins"][0]); lab(c, "T₁", G2["ins"][1])
    G3 = c.gate("and", 3.6, 7.6, 2); lab(c, "z", G3["ins"][0]); lab(c, "T₂", G3["ins"][1])
    X = c.gate("xor", 3.6, 4.4, 2); lab(c, "G", X["ins"][1])
    G5 = c.gate("and", 8.4, 2.6, 3); lab(c, "w", G5["ins"][0]); lab(c, "T₅", G5["ins"][1])
    c.txt(6.4, 4.1, "F⊕G", fs=10)
    c.wire(X["out"], G5["ins"][2], xm=7.0, arrow=True)
    OR = c.gate("or", 13.4, 9.0, 4, H=2.2)
    c.wire(G1["out"], OR["ins"][0], xm=10.0, arrow=True)
    c.wire(G2["out"], OR["ins"][1], xm=10.5, arrow=True)
    c.wire(G3["out"], OR["ins"][2], xm=11.0, arrow=True)
    c.wire(G5["out"], OR["ins"][3], xm=11.5, arrow=True)
    p = c.ff(16.8, 6.0, 3.4, 6.0, "T\nflip-flop", [("T", 0.5), ("clk", 0.12)], [("Q′", 0.8), ("Q", 0.2)])
    c.line([OR["out"], (15.4, 9.0), (15.4, p["T"][1]), p["T"]], arrow=True) if False else c.line([OR["out"], p["T"]], arrow=True)
    c.txt(15.6, p["clk"][1], "clk", ha="right"); c.line([(15.7, p["clk"][1]), p["clk"]], arrow=True); clk(c, p["clk"])
    qp, q = p["Q′"], p["Q"]
    xr = 0.7
    c.line([qp, (21.2, qp[1]), (21.2, 18.0), (xr, 18.0), (xr, G1["ins"][2][1]), G1["ins"][2]], arrow=True)
    c.line([q, (21.2, q[1]), (21.2, 0.4), (xr, 0.4), (xr, G2["ins"][2][1]), G2["ins"][2]], arrow=True)
    c.dot(xr, X["ins"][0][1]); c.line([(xr, X["ins"][0][1]), X["ins"][0]], arrow=True)
    c.txt(20.4, qp[1] + 0.4, "F′", ha="left"); c.txt(20.4, q[1] - 0.45, "F", ha="left")
    return c

def jk_r(c):
    N = c.gate("nor", 3.4, 11.0, 3); lab(c, "T₀", N["ins"][0]); lab(c, "T₁", N["ins"][1]); lab(c, "T₂", N["ins"][2])
    O = c.gate("or", 3.4, 4.8, 2); lab(c, "FGI", O["ins"][0]); lab(c, "FGO", O["ins"][1])
    A = c.gate("and", 8.6, 7.6, 3)
    c.wire(N["out"], A["ins"][0], xm=6.0, arrow=True)
    c.txt(6.3, A["ins"][1][1], "IEN", ha="right"); c.line([(6.4, A["ins"][1][1]), A["ins"][1]], arrow=True)
    c.wire(O["out"], A["ins"][2], xm=6.4 + 0.5 + 0.2, arrow=True) if False else c.wire(O["out"], A["ins"][2], xm=7.0, arrow=True)
    K = c.gate("and", 8.6, 2.2, 2)
    p = c.ff(12.6, 2.6, 3.6, 6.0, "R", [("J", 0.8), ("K", 0.25), ("clk", 0.07)], [("Q", 0.8)])
    c.line([A["out"], (11.0, 7.6), (11.0, p["J"][1]), p["J"]], arrow=True)
    c.line([K["out"], (11.0, 2.2), (11.0, p["K"][1]), p["K"]], arrow=True)
    c.txt(11.6, p["clk"][1], "clk", ha="right", va="top") if False else None
    c.txt(11.9, p["clk"][1] - 0.35, "clk", ha="right"); c.line([(12.0, p["clk"][1]), p["clk"]]); clk(c, p["clk"])
    q = p["Q"]
    c.txt(17.4, q[1] + 0.4, "Q = R", ha="left")
    c.line([q, (17.2, q[1]), (17.2, 0.4), (5.2, 0.4), (5.2, K["ins"][0][1]), K["ins"][0]], arrow=True)
    c.dot(17.2, q[1])
    c.txt(5.0, 0.7, "R", ha="right")
    c.txt(7.0, K["ins"][1][1] - 0.0, "T₂", ha="right"); c.line([(7.1, K["ins"][1][1]), K["ins"][1]], arrow=True)
    return c

@fig
def fig_r():
    return jk_r(C(20, 13.5))

@fig
def r_ff_gates():
    return jk_r(C(20, 13.5))

@fig
def fig_overlap():
    c = C(20, 17)
    O1 = c.gate("or", 3.4, 15.0, 2); lab(c, "a", O1["ins"][0]); lab(c, "b", O1["ins"][1])
    A1 = c.gate("and", 8.4, 13.2, 2); lab(c, "T₁", A1["ins"][0])
    c.wire(O1["out"], A1["ins"][1], xm=5.6, arrow=True)
    c.txt(5.0, 15.4, "a + b", ha="left", fs=10)
    N = c.inv(3.4, 9.6); lab(c, "a", N["ins"][0], 0.9)
    A2 = c.gate("and", 8.4, 6.8, 3); 
    c.wire(N["out"], A2["ins"][0], xm=5.6, arrow=True); c.txt(4.9, 10.0, "a′", fs=10)
    lab(c, "b", A2["ins"][1]); lab(c, "T₁", A2["ins"][2])
    A3 = c.gate("and", 8.4, 2.6, 2); lab(c, "c", A3["ins"][0]); lab(c, "T₄", A3["ins"][1])
    O2 = c.gate("or", 12.4, 4.8, 2)
    c.wire(A2["out"], O2["ins"][0], xm=10.6, arrow=True); c.wire(A3["out"], O2["ins"][1], xm=10.6, arrow=True)
    p = c.ff(15.4, 3.4, 3.4, 8.2, "JK\nF", [("J", 0.8), ("K", 0.12), ("clk", 0.45)], [("Q = F", 0.8)])
    c.line([A1["out"], (14.0, 13.2), (14.0, p["J"][1]), p["J"]], arrow=True)
    c.line([O2["out"], (14.0, 4.8), (14.0, p["K"][1]), p["K"]], arrow=True)
    c.txt(14.6, p["clk"][1], "clk", ha="right"); c.line([(14.7, p["clk"][1]), p["clk"]]); clk(c, p["clk"])
    return c

@fig
def fig_e():
    c = C(31, 25.8, fs=9)
    H2 = 1.2
    r = c.gate("and", 2.0, 15.0, 3, H=1.9)
    lab(c, "D₇", r["ins"][0], 0.5); lab(c, "I′", r["ins"][1], 0.5); lab(c, "T₃", r["ins"][2], 0.5)
    c.txt(r["out"][0] + 0.2, 15.6, "r", ha="left")
    rx = 3.9
    c.line([r["out"], (rx, 15.0)]); c.dot(rx, 15.0)
    c.line([(rx, 3.6), (rx, 24.2)])
    def col2(y, label, name, B=True):
        g = c.gate("and", 6.0, y, 2, H=H2)
        if B:
            c.line([(rx, g["ins"][0][1]), g["ins"][0]], arrow=True); c.dot(rx, g["ins"][0][1])
            lab(c, label, g["ins"][1], 0.5)
        c.txt(g["out"][0] + 0.15, y + 0.55, name, ha="left")
        return g
    M = col2(24.0, "B₈", "M"); C6 = col2(21.0, "B₆", "C₆"); C7 = col2(18.0, "B₇", "C₇")
    RB = col2(3.5, "B₁₀", "rB₁₀")
    A = c.gate("and", 6.0, 14.2, 2, H=H2); lab(c, "D₁", A["ins"][0], 0.5); lab(c, "T₅", A["ins"][1], 0.5)
    c.txt(A["out"][0] + 0.15, 14.75, "A", ha="left")
    # rails
    xr6, xr7, xrA = 8.0, 8.9, 9.8
    ys6 = (22.0, 7.2); ys7 = (19.6, 9.6); ysA = (17.2, 12.0)
    def rail(g, x, ys, ):
        pins = [yy + 0.3 for yy in ys]
        c.line([g["out"], (x, g["out"][1])]); c.dot(x, g["out"][1])
        c.line([(x, min(pins)), (x, max(pins))])
        return pins
    p6 = rail(C6, xr6, ys6); p7 = rail(C7, xr7, ys7); pA = rail(A, xrA, ysA)
    cx3 = 16.0
    def col3(y, rail_x, lit, primed, rail_pin):
        g = c.gate("and", cx3, y, 2, H=H2)
        c.line([(rail_x, g["ins"][0][1]), g["ins"][0]], arrow=True); c.dot(rail_x, g["ins"][0][1])
        pin = g["ins"][1]
        if primed:
            iv = c.inv(13.6, pin[1])
            c.txt(12.9, pin[1], lit, ha="right"); c.line([(13.0, pin[1]), iv["ins"][0]])
            c.line([iv["out"], pin], arrow=True)
        else:
            c.txt(14.9, pin[1], lit, ha="right"); c.line([(15.0, pin[1]), pin], arrow=True)
        return g
    JC6 = col3(22.0, xr6, "AC(15)", False, 0); JC7 = col3(19.6, xr7, "AC(0)", False, 0); JA = col3(17.2, xrA, "Cout", False, 0)
    KA = col3(12.0, xrA, "Cout", True, 0); KC7 = col3(9.6, xr7, "AC(0)", True, 0); KC6 = col3(7.2, xr6, "AC(15)", True, 0)
    OJ = c.gate("or", 22.0, 18.0, 4, H=2.1); OK = c.gate("or", 22.0, 9.0, 5, H=2.6)
    mx, bx = 20.9, 20.6
    # J inputs: in0 M, in1 C6.AC15, in2 C7.AC0, in3 A.Cout
    c.line([M["out"], (mx, 24.0), (mx, OK["ins"][0][1]), OK["ins"][0]], arrow=True)
    c.dot(mx, OJ["ins"][0][1]); c.line([(mx, OJ["ins"][0][1]), OJ["ins"][0]], arrow=True)
    c.wire(JC6["out"], OJ["ins"][1], xm=17.5, arrow=True)
    c.wire(JC7["out"], OJ["ins"][2], xm=18.3, arrow=True)
    c.wire(JA["out"], OJ["ins"][3], xm=19.1, arrow=True)
    c.wire(KA["out"], OK["ins"][1], xm=17.5, arrow=True)
    c.wire(KC7["out"], OK["ins"][2], xm=18.3, arrow=True)
    c.wire(KC6["out"], OK["ins"][3], xm=19.1, arrow=True)
    c.line([RB["out"], (bx, 3.5), (bx, OK["ins"][4][1]), OK["ins"][4]], arrow=True)
    p = c.ff(24.2, 5.5, 3.0, 14.5, "JK\nflip-flop\nE", [("J", 0.862), ("K", 0.241), ("clk", 0.5)], [("Q", 0.65)])
    c.line([OJ["out"], p["J"]], arrow=True); c.line([OK["out"], p["K"]], arrow=True)
    c.txt(23.8, p["clk"][1], "clk", ha="right"); c.line([(23.9, p["clk"][1]), p["clk"]]); clk(c, p["clk"])
    c.line([p["Q"], (28.2, p["Q"][1])], arrow=True); c.txt(28.3, p["Q"][1], "Q = E", ha="left")
    return c

@fig
def pc_gates():
    c = C(29, 45.8, fs=9)
    H2 = 1.2
    def g2(cx, cy, l0, l1, kind="and", n=2, H=H2):
        g = c.gate(kind, cx, cy, n, H=H)
        lab(c, l0, g["ins"][0], 0.5); lab(c, l1, g["ins"][1], 0.5)
        return g
    # PC box
    c.box(22.5, 19.0, 4.2, 25.0, "PC\n(12 bits)")
    pin = {"LD": (22.5, 42.0), "CLR": (22.5, 37.0), "INR": (22.5, 22.0), "Clock": (22.5, 20.5)}
    for k, (x, y) in pin.items():
        if k != "Clock": c.txt(x + 0.15, y, k, ha="left", fs=9)
    clk(c, pin["Clock"]); c.txt(21.9, 20.5, "Clock", ha="right"); c.line([(22.0, 20.5), pin["Clock"]])
    # LD
    a1 = g2(6, 43.0, "D₄", "T₄"); a2 = g2(6, 41.0, "D₅", "T₅")
    o = c.gate("or", 11.0, 42.0, 2, H=H2)
    c.wire(a1["out"], o["ins"][0], xm=8.5, arrow=True); c.wire(a2["out"], o["ins"][1], xm=8.5, arrow=True)
    c.line([o["out"], pin["LD"]], arrow=True)
    # CLR
    cl = g2(8, 37.0, "R", "T₁")
    c.line([cl["out"], pin["CLR"]], arrow=True)
    # INR terms
    t1 = g2(8, 33.0, "R′", "T₁"); t2 = g2(8, 30.8, "R", "T₂")
    t3 = c.gate("and", 8, 28.0, 3, H=1.9); lab(c, "D₆", t3["ins"][0], 0.5); lab(c, "T₆", t3["ins"][1], 0.5)
    nd = c.gate("nor", 3.2, 25.9, 1, H=0.8)
    c.slash(1.3, 25.9, 16); c.txt(0.2, 25.9, "DR(0–15)", ha="left", fs=9) if False else None
    c.txt(1.0, 26.6, "DR(0–15)", ha="left")
    c.line([(0.9, 25.9), nd["ins"][0]], arrow=True)
    c.slash(1.5, 25.9, 16, dy=0.0) if False else None
    c.wire(nd["out"], t3["ins"][2], xm=5.6, arrow=True)
    c.txt(5.0, 26.2, "DRz", ha="left") if False else c.txt(4.9, 25.4, "DRz", ha="left")
    # r group
    rg = [g2(9, 23.5, "B₄", "AC(15)′"), g2(9, 21.5, "B₃", "AC(15)"), None, g2(9, 17.5, "B₁", "E′")]
    z = c.gate("and", 9, 19.5, 2, H=H2); lab(c, "B₂", z["ins"][0], 0.5); rg[2] = z
    na = c.gate("nor", 4.2, 19.0, 1, H=0.8)
    c.txt(0.2, 19.7, "AC(0–15)", ha="left"); c.line([(0.9, 19.0), na["ins"][0]], arrow=True); c.slash(1.5, 19.0, 16, dy=0.0) if False else None
    c.wire(na["out"], z["ins"][1], xm=6.3, arrow=True); c.txt(5.9, 18.5, "ACz", ha="left") if False else c.txt(5.4, 18.4, "ACz", ha="left")
    o4 = c.gate("or", 12.8, 20.5, 4, H=2.4)
    for i, g in enumerate(rg):
        c.wire(g["out"], o4["ins"][i], xm=10.6 + 0.35 * i, arrow=True)
    rr = c.gate("and", 12.8, 15.0, 3, H=1.9)
    lab(c, "D₇", rr["ins"][0], 0.5); lab(c, "I′", rr["ins"][1], 0.5); lab(c, "T₃", rr["ins"][2], 0.5)
    c.txt(rr["out"][0] + 0.15, 15.7, "r", ha="left")
    rt = c.gate("and", 16.6, 18.0, 2, H=H2)
    c.wire(rr["out"], rt["ins"][0], xm=14.8, arrow=True); c.wire(o4["out"], rt["ins"][1], xm=14.8 + 0.0, arrow=True) if False else c.wire(o4["out"], rt["ins"][1], xm=15.0, arrow=True)
    # p group
    pg1 = g2(9, 12.5, "B₉", "FGI"); pg2 = g2(9, 10.5, "B₈", "FGO")
    o2 = c.gate("or", 12.8, 11.5, 2, H=H2)
    c.wire(pg1["out"], o2["ins"][0], xm=11.0, arrow=True); c.wire(pg2["out"], o2["ins"][1], xm=11.0, arrow=True)
    pp = c.gate("and", 12.8, 6.5, 3, H=1.9)
    lab(c, "D₇", pp["ins"][0], 0.5); lab(c, "I", pp["ins"][1], 0.5); lab(c, "T₃", pp["ins"][2], 0.5)
    c.txt(pp["out"][0] + 0.15, 7.2, "p", ha="left")
    pt = c.gate("and", 16.6, 9.0, 2, H=H2)
    c.wire(pp["out"], pt["ins"][1], xm=14.6, arrow=True); c.wire(o2["out"], pt["ins"][0], xm=15.0, arrow=True)
    # OR5
    o5 = c.gate("or", 20.0, 22.0, 5, H=3.0)
    c.wire(t1["out"], o5["ins"][0], xm=15.0 - 0.8, arrow=True)
    c.wire(t2["out"], o5["ins"][1], xm=15.0 - 0.0, arrow=True)
    c.wire(t3["out"], o5["ins"][2], xm=15.8, arrow=True)
    c.wire(rt["out"], o5["ins"][3], xm=18.0, arrow=True)
    c.wire(pt["out"], o5["ins"][4], xm=18.7, arrow=True)
    c.line([o5["out"], pin["INR"]], arrow=True)
    return c

def hline_arrow(c, x0, x1, y, label=None, ly=0.38, **k):
    c.line([(x0, y), (x1, y)], arrow=True)
    if label: c.txt((x0 + x1) / 2, y + ly, label, fs=k.get("fs"))

def trap(c, x, y, w, h, label):
    c.ax.add_patch(Polygon([(x, y), (x + w, y + 0.18 * h), (x + w, y + 0.82 * h), (x, y + h)], fc="white", ec=K, lw=1.3, zorder=2))
    c.txt(x + w * 0.5, y + h / 2, label, zorder=5)

@fig
def fig_single_bus():
    c = C(27, 24.5, fs=9)
    bx = 12.0
    c.line([(bx, 0.0), (bx, 23.0)], lw=5)
    c.txt(bx, 23.7, "internal processor bus", fs=10)
    # left registers: in arrow (bus -> reg) at y+.3, out (reg -> bus) at y-.3
    def left(y, name):
        c.box(6.5, y - 0.6, 3.0, 1.2, name)
        c.line([(bx - 0.1, y + 0.3), (9.5, y + 0.3)], arrow=True); c.txt(10.8, y + 0.72, "in", fs=9)
        c.line([(9.5, y - 0.3), (bx - 0.1, y - 0.3)], arrow=True); c.txt(10.8, y - 0.75, "out", fs=9)
    left(20.0, "PC"); left(16.2, "MAR"); left(12.4, "MDR"); left(8.6, "IR")
    c.line([(6.5, 16.2), (0.4, 16.2)], arrow=True); c.txt(3.45, 16.65, "memory address lines", fs=9)
    c.darrow((6.5, 12.4), (0.4, 12.4)); c.txt(3.45, 12.85, "memory data lines", fs=9)
    c.line([(6.5, 8.6), (3.4, 8.6), (3.4, 6.2)], arrow=True)
    c.box(0.6, 3.6, 5.6, 2.6, "instruction decoder\n& control logic")
    c.line([(3.4, 3.6), (3.4, 1.8)], arrow=True); c.txt(3.7, 2.2, "control signals", ha="left")
    # right registers
    def right(y, name, inn=True, out=True):
        c.box(14.5, y - 0.6, 3.0, 1.2, name)
        if inn: c.line([(bx + 0.1, y + 0.3), (14.5, y + 0.3)], arrow=True); c.txt(13.3, y + 0.72, "in", fs=9)
        if out: c.line([(14.5, y - 0.3), (bx + 0.1, y - 0.3)], arrow=True); c.txt(13.3, y - 0.75, "out", fs=9)
    right(21.0, "R0"); right(18.8, "R1"); c.txt(16.0, 17.1, "⋮", fs=14); right(15.3, "R(n−1)")
    right(12.4, "TEMP")
    right(9.0, "Y", out=False)
    right(1.2, "Z", inn=False)
    # Z: in from ALU
    # MUX
    m = c.mux(19.3, 5.8, 1.4, 3.4, 2, labels=["0", "1"])
    c.line([(17.5, 9.0), (18.4, 9.0), (18.4, m["ins"][1][1]), m["ins"][1]], arrow=True) if False else None
    c.line([(17.5, 8.4), (18.4, 8.4), (18.4, m["ins"][1][1]), m["ins"][1]], arrow=True) if False else None
    c.line([(17.5, 9.0 - 0.0), (18.5, 9.0), (18.5, m["ins"][1][1]), m["ins"][1]], arrow=True) if False else None
    c.wire((17.5, 9.0), m["ins"][1], xm=18.6, arrow=True)
    c.txt(18.1, m["ins"][0][1], "4", ha="right"); c.line([(18.25, m["ins"][0][1]), m["ins"][0]], arrow=True)
    c.line([(20.0, 11.0), m["top"]], arrow=True) if False else c.line([(20.0, 10.6), (20.0, 9.1)], arrow=True)
    c.txt(20.0, 10.95, "Select4 / SelectY", ha="center", fs=9)
    # ALU
    trap(c, 23.0, 3.2, 2.6, 5.6, "ALU")
    c.wire(m["out"], (23.0, 7.9), xm=22.0, arrow=True); c.txt(22.7, 8.25, "A", ha="center", fs=9) if False else None
    c.dot(bx, 4.4); c.line([(bx, 4.4), (23.0, 4.4)], arrow=True); c.txt(22.5, 4.0, "B", ha="center", fs=9) if False else None
    c.txt(23.15, 7.9, "A", ha="left", fs=9); c.txt(23.15, 4.4, "B", ha="left", fs=9)
    c.line([(24.3, 10.3), (24.3, 8.7)], arrow=True); c.txt(24.3, 10.7, "Add, Sub, …", fs=9)
    c.line([(25.6, 6.0), (26.3, 6.0), (26.3, 1.2), (17.5, 1.2)], arrow=True)
    c.line([(14.5, 0.9), (bx + 0.1, 0.9)], arrow=True)
    return c

@fig
def single_bus_datapath():
    c = C(39, 25.5, fs=9)
    bx = 18.0
    c.line([(bx, 0.0), (bx, 23.6)], lw=5)
    c.txt(bx, 24.3, "Internal processor bus", fs=10)
    # left registers
    def lreg(y, name):
        c.box(8.5, y - 0.6, 3.0, 1.2, name)
    lreg(21.5, "PC"); lreg(18.0, "MAR"); lreg(14.5, "MDR"); lreg(10.6, "IR")
    # PC two-way
    c.darrow((11.5, 21.5), (bx - 0.1, 21.5)); c.txt(13.0, 22.0, "PCin", fs=9) if False else None
    c.txt(12.6, 22.05, "PCin", fs=9); c.txt(16.8, 21.0, "PCout", fs=9)
    # MAR in only
    c.line([(bx - 0.1, 18.0), (11.5, 18.0)], arrow=True); c.txt(14.8, 18.5, "MARin", fs=9)
    # MDR two-way
    c.darrow((11.5, 14.5), (bx - 0.1, 14.5)); c.txt(12.9, 15.0, "MDRin", fs=9); c.txt(16.6, 14.0, "MDRout", fs=9)
    # IR
    c.line([(bx - 0.1, 11.0), (11.5, 11.0)], arrow=True); c.txt(14.8, 11.5, "IRin", fs=9)
    c.line([(11.5, 10.2), (bx - 0.1, 10.2)], arrow=True); c.txt(14.8, 9.7, "Offset-field-of-IRout", fs=9)
    # memory bus
    c.box(0.3, 13.2, 2.4, 6.2, "Memory\nbus")
    c.line([(8.5, 18.0), (2.7, 18.0)], arrow=True); c.txt(5.6, 18.5, "Address lines", fs=9)
    c.darrow((8.5, 14.5), (2.7, 14.5)); c.txt(5.6, 15.0, "Data lines", fs=9); c.txt(5.6, 13.95, "MDRinE / MDRoutE", fs=9)
    # decoder
    c.line([(8.5, 10.6), (6.0, 10.6), (6.0, 6.3)], arrow=True)
    c.box(3.2, 3.3, 5.6, 3.0, "Instruction decoder\nand control logic")
    c.line([(6.0, 3.3), (6.0, 1.6)], arrow=True); c.txt(6.3, 2.0, "Control signals", ha="left")
    c.line([(3.2, 4.8), (1.5, 4.8), (1.5, 13.2)])
    c.line([(1.9, 4.8), (3.2, 4.8)], arrow=True); c.line([(1.5, 12.4), (1.5, 13.2)], arrow=True)
    c.txt(1.8, 9.0, "Memory bus control\nlines: Read, Write, MFC", ha="left", fs=9)
    # right registers
    def rreg(y, name):
        c.box(24.5, y - 0.6, 3.0, 1.2, name)
    for y, n in ((21.5, "R0"), (19.8, "R1"), (16.8, "R(n−1)"), (14.2, "TEMP")):
        rreg(y, n)
    c.txt(26.0, 18.3, "⋮", fs=14)
    for y, lb in ((21.5, "Riin / Riout"), (19.8, None), (16.8, None)):
        c.darrow((bx + 0.1, y), (24.5, y))
    c.txt(21.3, 22.0, "Riin / Riout", fs=9)
    c.txt(21.3, 20.3, "Riin / Riout", fs=9) if False else None
    c.darrow((bx + 0.1, 14.2), (24.5, 14.2))
    rreg(10.05, "Y"); c.line([(bx + 0.1, 10.05), (24.5, 10.05)], arrow=True); c.txt(21.3, 11.35, "Yin", fs=9)
    # MUX
    m = c.mux(30.0, 9.2, 1.3, 3.4, 2, labels=["0", "1"])
    c.wire((27.5, 10.05), m["ins"][1], xm=28.8, arrow=True) if False else c.line([(27.5, 10.05), m["ins"][1]], arrow=True)
    c.txt(28.9, m["ins"][0][1], "4", ha="right"); c.line([(29.05, m["ins"][0][1]), m["ins"][0]], arrow=True)
    c.line([(30.65, 14.8), (30.65, 12.5)], arrow=True); c.txt(28.6, 15.2, "Select (Select4 / SelectY)", ha="left", fs=9)
    # ALU
    trap(c, 33.5, 5.0, 2.6, 6.2, "ALU")
    c.wire(m["out"], (33.5, 10.2), xm=32.4, arrow=True)
    c.txt(33.65, 10.2, "A", ha="left", fs=9); c.txt(33.65, 6.0, "B", ha="left", fs=9)
    c.dot(bx, 6.0); c.line([(bx, 6.0), (33.5, 6.0)], arrow=True)
    c.line([(34.8, 13.7), (34.8, 11.4)], arrow=True); c.txt(34.8, 14.15, "Add, Sub, XOR …", fs=9)
    c.line([(34.8, 3.4), (34.8, 5.0)], arrow=True); c.txt(34.8, 2.9, "Carry-in", fs=9)
    # Z
    c.box(24.5, 0.4, 3.0, 1.2, "Z")
    c.line([(36.1, 8.0), (36.7, 8.0), (36.7, 1.0), (27.5, 1.0)], arrow=True); c.txt(32.0, 1.45, "Zin", fs=9)
    c.line([(24.5, 1.0), (bx + 0.1, 1.0)], arrow=True); c.txt(21.3, 1.45, "Zout", fs=9)
    return c

def clkb(c, x, y, up=True):
    d = 0.3 if up else -0.3
    c.line([(x - 0.22, y), (x, y + d), (x + 0.22, y)], lw=1.1)

@fig
def fig_exchange():
    c = C(17, 15, fs=10)
    c.box(1.0, 5.0, 4.0, 2.0, "R1 (n-bit)"); c.box(11.0, 5.0, 4.0, 2.0, "R2 (n-bit)")
    c.line([(5.0, 6.5), (11.0, 5.5)], arrow=True); c.slash(6.4, 6.29, "n", dy=0.4)
    c.line([(11.0, 6.5), (5.0, 5.5)], arrow=True); c.slash(9.6, 6.29, "n", dy=0.4)
    g = c.gate("and", 8.0, 11.0, 2, H=1.3)
    lab(c, "y", g["ins"][0], 0.8); lab(c, "T₂", g["ins"][1], 0.8)
    ox, oy = g["out"]
    c.line([(ox, oy), (9.6, oy)]); c.dot(9.6, oy)
    c.txt(9.8, oy + 0.45, "yT₂", ha="left")
    c.line([(9.6, oy), (13.0, oy), (13.0, 7.0)], arrow=True)
    c.line([(9.6, oy), (9.6, 13.2), (3.0, 13.2), (3.0, 7.0)], arrow=True)
    c.txt(3.2, 7.45, "Load", ha="left", fs=9); c.txt(13.2, 7.45, "Load", ha="left", fs=9)
    c.line([(0.4, 3.0), (14.0, 3.0)]); c.txt(0.4, 3.45, "Clock", ha="left", fs=9)
    for x in (3.0, 13.0):
        c.line([(x, 3.0), (x, 5.0 - 0.0)], arrow=True); c.dot(x, 3.0)
        clkb(c, x, 5.0)
    return c

def arbr(c, both_clk, name_pairs=None):
    c.box(1.0, 7.0, 4.0, 2.0, "AR (n bits)"); c.box(1.0, 2.0, 4.0, 2.0, "BR (n bits)")
    c.box(9.0, 4.2, 4.2, 3.0, "n-bit adder")
    c.line([(5.0, 8.0), (7.0, 8.0), (7.0, 6.6), (9.0, 6.6)], arrow=True); c.slash(6.0, 8.0, "n")
    c.line([(5.0, 3.0), (7.0, 3.0), (7.0, 4.8), (9.0, 4.8)], arrow=True); c.slash(6.0, 3.0, "n")
    c.txt(9.15, 6.6, "A", ha="left", fs=9); c.txt(9.15, 4.8, "B", ha="left", fs=9)
    c.line([(13.2, 5.7), (14.8, 5.7), (14.8, 11.2), (0.4, 11.2), (0.4, 8.2), (1.0, 8.2)], arrow=True); c.slash(14.8, 8.4); c.txt(15.1, 8.4, "n", ha="left")
    c.txt(13.3, 6.1, "sum", ha="left", fs=9) if False else None
    # clock
    c.line([(3.0, 6.0), (3.0, 7.0)], arrow=True); clkb(c, 3.0, 7.0); c.txt(3.2, 5.6, "Clock", ha="left", fs=9)
    if both_clk:
        c.line([(3.0, 1.0), (3.0, 2.0)], arrow=True); clkb(c, 3.0, 2.0); c.txt(3.2, 0.6, "Clock", ha="left", fs=9)

@fig
def fig_x_yT2():
    c = C(21, 18.5, fs=10)
    arbr(c, False)
    g = c.gate("and", 3.0, 16.6, 2, H=1.3); lab(c, "y", g["ins"][0], 0.8); lab(c, "T₂", g["ins"][1], 0.8)
    o = c.gate("or", 8.0, 15.8, 2, H=1.3)
    c.wire(g["out"], o["ins"][0], xm=5.4, arrow=True); lab(c, "x", o["ins"][1], 0.8)
    c.line([o["out"], (9.4, 15.8), (9.4, 13.2), (3.0, 13.2), (3.0, 9.0)], arrow=True)
    c.txt(9.6, 16.2, "x + yT₂", ha="left"); c.txt(3.2, 9.5, "Load", ha="left", fs=9)
    return c

@fig
def fig_mte4():
    c = C(21, 18.5, fs=10)
    arbr(c, True)
    g = c.gate("and", 3.0, 16.6, 2, H=1.3); lab(c, "y", g["ins"][0], 0.8); lab(c, "T₂", g["ins"][1], 0.8)
    o = c.gate("or", 8.0, 15.8, 2, H=1.3)
    c.wire(g["out"], o["ins"][1], xm=5.4, arrow=True); c.txt(5.0, 17.0, "yT₂", ha="left") if False else c.txt(5.0, 16.9, "yT₂", ha="left")
    lab(c, "x", o["ins"][0], 0.8)
    c.line([o["out"], (9.4, 15.8), (9.4, 13.2), (3.0, 13.2), (3.0, 9.0)], arrow=True)
    c.txt(9.6, 16.2, "Load", ha="left"); c.txt(3.2, 9.5, "Load", ha="left", fs=9) if False else None
    return c

@fig
def fig_49():
    c = C(21, 14, fs=10)
    c.box(14.5, 2.4, 5.0, 4.4, "AR (binary counter\nwith count enable)")
    c.txt(14.65, 5.2, "Increment", ha="left", fs=9) if False else None
    c.txt(14.65, 6.0, "Increment\n(count enable)", ha="left", fs=9)
    clk(c, (14.5, 3.0))
    c.line([(12.5, 3.0), (14.5, 3.0)], arrow=True); c.txt(12.4, 3.0, "Clock", ha="right")
    A = c.gate("and", 3.0, 11.0, 3); lab(c, "x", A["ins"][0], 0.8); lab(c, "y", A["ins"][1], 0.8); lab(c, "T₀", A["ins"][2], 0.8)
    N = c.inv(2.2, 6.6); lab(c, "y", N["ins"][0], 0.9)
    B = c.gate("and", 6.4, 6.0, 2); c.wire(N["out"], B["ins"][0], xm=4.2, arrow=True); lab(c, "T₂", B["ins"][1], 0.8)
    c.txt(3.5, 7.0, "y′", ha="left")
    c.txt(3.8, 11.7, "xyT₀", ha="left") if False else None
    c.txt(3.9, 11.6, "xyT₀", ha="left")
    c.txt(7.1, 6.5, "y′T₂", ha="left")
    c.txt(3.9, 14.0, "") 
    O = c.gate("or", 11.0, 8.6, 3, H=1.8)
    c.wire(A["out"], O["ins"][0], xm=8.0, arrow=True)
    lab(c, "T₁", O["ins"][1], 1.0) if False else None
    c.txt(8.2, O["ins"][1][1], "T₁", ha="right"); c.line([(8.3, O["ins"][1][1]), O["ins"][1]], arrow=True)
    c.wire(B["out"], O["ins"][2], xm=8.6, arrow=True)
    c.line([O["out"], (13.3, 8.6), (13.3, 6.0), (14.5, 6.0)], arrow=True)
    return c

def mux_register(c, enc):
    c.txt(0.4, 18.0, "") 
    ys = [16.4, 13.4, 10.4, 7.4]
    for i, y in enumerate(ys):
        c.box(1.0, y - 0.7, 3.4, 1.4, f"R{i} (8 bits)")
        c.line([(4.4, y), (8.0, y)], arrow=True); c.slash(6.0, y, 8)
        c.txt(8.15, y + 0.0, str(i), ha="left", fs=9)
    c.box(8.0, 5.8, 3.6, 12.0, "8 × (4 × 1 MUX)" if enc else "8 MUXes,\n4 × 1 each")
    c.box(15.0, 11.0, 3.6, 1.6, "R5 (8 bits)")
    c.line([(11.6, 11.8), (15.0, 11.8)], arrow=True); c.slash(13.3, 11.8, 8)

@fig
def fig_r5_mux():
    c = C(22, 21, fs=10)
    mux_register(c, True)
    c.box(1.8, 0.2, 5.8, 5.2, "", ls="--", lw=1.0)
    c.txt(4.7, 4.9, "4 × 2 encoder", fs=10)
    # T lines
    c.txt(0.9, 4.1, "T₀", ha="right"); c.line([(1.0, 4.1), (1.8, 4.1)], arrow=True)
    O1 = c.gate("or", 4.9, 3.0, 2, H=1.1); O0 = c.gate("or", 4.9, 1.3, 2, H=1.1)
    c.txt(0.9, O1["ins"][0][1], "T₂", ha="right"); c.line([(1.0, O1["ins"][0][1]), O1["ins"][0]], arrow=True)
    c.txt(0.9, O0["ins"][0][1], "T₁", ha="right"); c.line([(1.0, O0["ins"][0][1]), O0["ins"][0]], arrow=True)
    c.txt(0.9, 0.5, "T₃", ha="right"); c.line([(1.0, 0.5), (3.2, 0.5), (3.2, O1["ins"][1][1]), O1["ins"][1]], arrow=True)
    c.dot(3.2, O0["ins"][1][1]); c.line([(3.2, O0["ins"][1][1]), O0["ins"][1]], arrow=True)
    c.line([O1["out"], (9.2, O1["out"][1]), (9.2, 5.8)], arrow=True); c.txt(8.0, O1["out"][1] + 0.4, "S1", fs=10)
    c.line([O0["out"], (10.4, O0["out"][1]), (10.4, 5.8)], arrow=True); c.txt(8.0, O0["out"][1] + 0.4, "S0", fs=10)
    c.txt(9.4, 5.3, "S", fs=9) if False else None
    # load OR4
    L = c.gate("or", 13.0, 3.4, 4, H=2.0)
    for i, t in enumerate(("T₀", "T₁", "T₂", "T₃")):
        c.txt(11.0, L["ins"][i][1], t, ha="right"); c.line([(11.1, L["ins"][i][1]), L["ins"][i]], arrow=True)
    c.line([L["out"], (16.8, 3.4), (16.8, 11.0)], arrow=True); c.txt(17.0, 6.0, "Load", ha="left", fs=9)
    c.line([(16.8, 14.0), (16.8, 12.6)], arrow=True); clkb(c, 16.8, 12.6, up=False); c.txt(17.0, 13.7, "Clock", ha="left", fs=9)
    return c

@fig
def fig_42():
    c = C(22, 21, fs=10)
    mux_register(c, False)
    O1 = c.gate("or", 4.9, 3.0, 2, H=1.1); O0 = c.gate("or", 4.9, 1.3, 2, H=1.1)
    for g, a, b in ((O1, "T₂", "T₃"), (O0, "T₁", "T₃")):
        lab(c, a, g["ins"][0], 1.0, fs=10); lab(c, b, g["ins"][1], 1.0, fs=10)
    c.line([O1["out"], (9.2, O1["out"][1]), (9.2, 5.8)], arrow=True); c.txt(8.0, O1["out"][1] + 0.4, "S1", fs=10)
    c.line([O0["out"], (10.4, O0["out"][1]), (10.4, 5.8)], arrow=True); c.txt(8.0, O0["out"][1] + 0.4, "S0", fs=10)
    L = c.gate("or", 13.0, 3.4, 4, H=2.0)
    for i, t in enumerate(("T₀", "T₁", "T₂", "T₃")):
        c.txt(11.0, L["ins"][i][1], t, ha="right"); c.line([(11.1, L["ins"][i][1]), L["ins"][i]], arrow=True)
    c.line([L["out"], (16.8, 3.4), (16.8, 11.0)], arrow=True); c.txt(17.0, 6.0, "Load", ha="left", fs=9)
    c.line([(16.8, 14.0), (16.8, 12.6)], arrow=True); clkb(c, 16.8, 12.6, up=False); c.txt(17.0, 13.7, "Clock", ha="left", fs=9)
    return c

@fig
def fig_reg_load():
    c = C(18, 21, fs=10)
    ys = [16.5, 12.1, 7.7, 3.3]
    LR, KR = 7.4, 14.2
    CR = 15.4
    for i, y in enumerate(ys):
        m = c.mux(5.0, y - 1.1, 1.4, 2.2, 2, labels=["0", "1"])
        c.txt(3.9, m["ins"][1][1], f"I{i}", ha="right"); c.line([(4.0, m["ins"][1][1]), m["ins"][1]], arrow=True)
        c.txt(5.7, y, "", fs=9)
        c.box(9.0, y - 1.1, 2.6, 2.2, "")
        c.txt(10.3, y + 0.35, f"D FF\nA{i}", fs=9) if False else c.txt(10.3, y - 0.1, f"D", fs=10)
        c.txt(9.15, y + 0.0, "D", ha="left", fs=9) if False else None
        c.line([m["out"], (9.0, y)], arrow=True)
        clkb(c, 10.3, y - 1.1, up=True)
        # feedback
        c.line([(11.6, y), (13.0, y)]); c.dot(12.4, y)
        c.line([(12.4, y), (12.4, y + 1.5), (4.3, y + 1.5), (4.3, m["ins"][0][1]), m["ins"][0]], arrow=True)
        c.txt(13.1, y, f"A{i}", ha="left"); c.line([(12.4, y), (13.0, y)], arrow=True) if False else None
        # load select
        c.line([(LR, y - 1.4), (m["bot"][0], y - 1.4), m["bot"]], arrow=True); c.dot(LR, y - 1.4)
        # clock to FF bottom, clear to top
        c.line([(KR, y - 1.5), (10.3, y - 1.5), (10.3, y - 1.1)], arrow=True); c.dot(KR, y - 1.5)
        c.line([(CR, y + 1.9), (10.9, y + 1.9), (10.9, y + 1.1)], arrow=True); c.dot(CR, y + 1.9)
    c.line([(LR, 0.9), (LR, ys[0] - 1.4)]); c.txt(LR, 0.4, "Load", fs=10)
    c.line([(KR, 0.9), (KR, ys[0] - 1.5)]); c.txt(KR, 0.4, "Clock", fs=10)
    c.line([(CR, 0.9), (CR, ys[0] + 1.9)]); c.txt(CR, 0.4, "Clear", fs=10)
    c.line([(KR, 0.9), (KR, 0.9)]); 
    return c

@fig
def fig_logic_stage4():
    c = C(21, 23, fs=10)
    ys = [16.0, 12.0, 8.0, 4.0]
    kinds = ["xor", "xnor", "nor", "nand"]
    outs = ["Aᵢ ⊕ Bᵢ", "(Aᵢ ⊕ Bᵢ)′", "(Aᵢ + Bᵢ)′", "(AᵢBᵢ)′"]
    c.txt(0.5, 19.8, "Aᵢ", ha="left"); c.txt(0.5, 18.8, "Bᵢ", ha="left")
    ax_, bx_ = 3.0, 4.2
    c.line([(1.4, 19.8), (ax_, 19.8), (ax_, 4.0 + 0.25)]); c.line([(1.4, 18.8), (bx_, 18.8), (bx_, 4.0 - 0.25)])
    m = c.mux(15.0, 1.5, 2.6, 17.0, 4, labels=["0", "1", "2", "3"], label="4×1\nMUX", fs=10)
    for y, k, o, mp in zip(ys, kinds, outs, m["ins"]):
        g = c.gate(k, 9.0, y, 2, H=1.4)
        c.line([(ax_, g["ins"][0][1]), g["ins"][0]], arrow=True); c.dot(ax_, g["ins"][0][1])
        c.line([(bx_, g["ins"][1][1]), g["ins"][1]], arrow=True); c.dot(bx_, g["ins"][1][1])
        c.line([g["out"], mp], arrow=True)
        c.txt((g["out"][0] + mp[0]) / 2, y + 0.45, o, fs=9)
    c.txt(15.9, 20.3, "S1", fs=10); c.txt(16.9, 20.3, "S0", fs=10) if False else c.txt(16.8, 20.3, "S0", fs=10)
    c.line([(15.9, 19.8), (15.9, 18.2)], arrow=True); c.line([(16.8, 19.8), (16.8, 17.95)], arrow=True)
    c.line([m["out"], (19.2, m["out"][1])], arrow=True); c.txt(19.4, m["out"][1], "Eᵢ", ha="left")
    c.txt(10.5, 0.4, "Repeat for i = 0 … 7; S1 S0 common to all stages.", fs=10)
    return c

@fig
def fig_decrementer():
    c = C(23, 12, fs=10)
    xs = {3: 1.5, 2: 6.0, 1: 10.5, 0: 15.0}
    for i, x in xs.items():
        c.box(x, 4.0, 3.0, 2.6, "FA")
        c.txt(x + 1.5, 4.5, f"stage {i}", fs=9) if False else None
        c.txt(x + 1.5, 7.0 + 0.0, "", fs=9)
        c.line([(x + 0.8, 9.0), (x + 0.8, 6.6)], arrow=True); c.txt(x + 0.8, 9.5, f"A{i}")
        c.line([(x + 2.2, 9.0), (x + 2.2, 6.6)], arrow=True); c.txt(x + 2.2, 9.5, "1")
        c.line([(x + 1.5, 4.0), (x + 1.5, 2.2)], arrow=True); c.txt(x + 1.5, 1.7, f"D{i}")
        c.txt(x + 1.5, 10.5, f"stage {i}", fs=9)
    c.line([(21.0, 5.3), (18.0, 5.3)], arrow=True); c.txt(21.2, 5.3, "C0 = 0", ha="left")
    for a, b, n in ((15.0, 13.5, "C1"), (10.5, 9.0, "C2"), (6.0, 4.5, "C3")):
        c.line([(a, 5.3), (b, 5.3)], arrow=True); c.txt((a + b) / 2, 5.75, n, fs=10)
    c.line([(1.5, 5.3), (0.3, 5.3)], arrow=True); c.txt(0.9, 5.75, "C4", fs=10)
    c.txt(11.5, 0.4, "A − 1 = A + 1111", fs=11)
    return c

@fig
def fig_shifter():
    c = C(25, 17, fs=10)
    ys = [14.0, 10.0, 6.0, 2.0]
    ins = [("$I_R$", "A₁"), ("A₀", "A₂"), ("A₁", "A₃"), ("A₂", "$I_L$")]
    for i, (y, (a, b)) in enumerate(zip(ys, ins)):
        m = c.mux(8.0, y - 1.4, 2.6, 2.8, 2, labels=["0", "1"])
        c.txt(6.2, m["ins"][0][1], a, ha="right"); c.line([(6.3, m["ins"][0][1]), m["ins"][0]], arrow=True)
        c.txt(6.2, m["ins"][1][1], b, ha="right"); c.line([(6.3, m["ins"][1][1]), m["ins"][1]], arrow=True)
        c.line([m["out"], (12.0, y)], arrow=True); c.txt(12.2, y, f"H{i}", ha="left")
        c.line([(4.2, y - 1.5), (m["bot"][0], y - 1.5), m["bot"]], arrow=True); c.dot(4.2, y - 1.5)
    c.line([(4.2, 0.7), (4.2, ys[0] - 1.5)]); c.txt(4.2, 0.2, "S", fs=11)
    c.txt(5.0, 0.2, "(S = 0: shift right/down,  S = 1: shift left/up)", ha="left", fs=9)
    # function table
    x0, y0, rh = 14.2, 14.5, 1.3
    cw = [1.6, 2.0, 2.0, 2.0, 2.0]
    rows = [["S", "H0", "H1", "H2", "H3"], ["0", "$I_R$", "A₀", "A₁", "A₂"], ["1", "A₁", "A₂", "A₃", "$I_L$"]]
    W = sum(cw)
    c.box(x0, y0 - rh * 3, W, rh * 3)
    for r in range(1, 3): c.line([(x0, y0 - rh * r), (x0 + W, y0 - rh * r)], lw=1)
    xx = x0
    for w in cw[:-1]:
        xx += w; c.line([(xx, y0), (xx, y0 - 3 * rh)], lw=1)
    for r, row in enumerate(rows):
        xx = x0
        for j, cell in enumerate(row):
            c.txt(xx + cw[j] / 2, y0 - rh * (r + 0.5), cell); xx += cw[j]
    return c

@fig
def three_word_placement():
    c = C(21, 16, fs=10)
    rows = [(14.0, "0100H", "3A", "← opcode (word 1), PC points here"),
            (12.5, "0101H", "25", "← address high byte (word 2)"),
            (11.0, "0102H", "30", "← address low byte (word 3)"),
            (9.5, "0103H", "…", "← next instruction"),
            (4.8, "2530H", "7B", "← 8-bit operand")]
    for y, a, d, note in rows:
        c.box(6.0, y - 0.65, 2.8, 1.3, a); c.box(8.8, y - 0.65, 1.8, 1.3, d)
        c.txt(10.9, y, note, ha="left")
    c.txt(7.4, 7.2, "⋮", fs=14); c.txt(9.7, 7.2, "⋮", fs=14)
    c.line([(6.4, 13.0), (5.8, 13.0), (5.8, 10.3), (6.4, 10.3)]) if False else None
    c.line([(5.9, 13.2), (5.5, 13.2), (5.5, 10.8), (5.9, 10.8)])
    c.ax.annotate("", xy=(5.9, 4.8), xytext=(5.5, 12.0), arrowprops=dict(arrowstyle="-|>", color=K, lw=1.3, connectionstyle="arc3,rad=0.45", mutation_scale=11), zorder=4)
    c.txt(0.6, 8.6, "effective address\n2530H", ha="left")
    c.box(8.0, 0.6, 2.6, 1.4, "DR")
    c.line([(9.7, 4.15), (9.7, 2.0)], arrow=True)
    return c

def wave_hi(c, x0, y, ts, h=0.9, lw=1.4):
    """ts: sorted transition times starting low; returns after drawing"""
    pts = [(x0, y)]
    lvl = 0
    for t in ts:
        pts.append((t, y + lvl * h)); lvl = 1 - lvl; pts.append((t, y + lvl * h))
    return pts

@fig
def c7t3_timing():
    c = C(25, 18, fs=10)
    cw = 2.8; X0 = 5.0
    X = lambda t: X0 + t * cw
    rows = [("Clock", 15.0), ("T₀", 13.0), ("T₁", 11.2), ("T₂", 9.4), ("T₃", 7.6), ("T₄", 5.8), ("C₇", 4.0), ("CLR SC (= C₇T₃)", 2.2)]
    h = 0.9
    def draw(y, ts, end=6.0, start_lvl=0):
        pts = [(X(0), y + start_lvl * h)]
        lvl = start_lvl
        for t in ts:
            pts.append((X(t), y + lvl * h)); lvl = 1 - lvl; pts.append((X(t), y + lvl * h))
        pts.append((X(end), y + lvl * h))
        c.line(pts, lw=1.5)
    # clock: rises at integers, falls at half
    ts = []
    for k in range(6): ts += [k + 0.0, k + 0.5]
    pts = [(X(0), 15.0)]
    lvl = 0
    for t in ts[:]:
        pts.append((X(t), 15.0 + lvl * h)); lvl = 1 - lvl; pts.append((X(t), 15.0 + lvl * h))
    pts.append((X(6), 15.0 + lvl * h)); pts.append((X(6), 15.0)); 
    c.line(pts, lw=1.5)
    # labels for positive edges at end of each cycle k -> t = k
    for k, n in zip(range(1, 7), ["T₀", "T₁", "T₂", "T₃", "T₀", "T₁"]):
        c.txt(X(k), 16.4, n, fs=10)
        if k < 6: c.line([(X(k), 16.0), (X(k), 15.95)]) 
    c.txt(X(0.5), 16.9, "cycle 1", fs=9) if False else None
    for k in range(6): c.txt(X(k + 0.5) + 0.0, 17.5, f"cycle {k+1}", fs=9)
    def pulse(y, spans, end=6.0):
        pts = [(X(0), y)]
        for a, b in spans:
            pts += [(X(a), y), (X(a), y + h), (X(b), y + h), (X(b), y)]
        if spans and spans[-1][1] >= end: pts.pop()
        else: pts.append((X(end), y))
        c.line(pts, lw=1.5)
    pulse(13.0, [(0, 1), (4, 5)]); pulse(11.2, [(1, 2), (5, 6)]); pulse(9.4, [(2, 3)]); pulse(7.6, [(3, 4)]); pulse(5.8, [])
    pulse(4.0, [(2, 6)]); pulse(2.2, [(3, 4)])
    for name, y in rows:
        c.txt(X0 - 0.3, y + 0.45, name, ha="right")
    c.txt(X(3.0), 5.8 + 0.45 + 0.55, "T₄ never occurs", fs=9) if False else c.txt(X(3.0), 5.8 + 1.1, "T₄ never occurs", fs=10)
    # SC value row
    y = 0.4
    c.txt(X0 - 0.3, y + 0.45, "SC value", ha="right")
    for k, v in enumerate(["0", "1", "2", "3", "0", "1"]):
        c.box(X(k), y, cw, 0.9, v, lw=1.1)
    # dashed vertical at edge labelled T3 (t = 4)
    c.line([(X(4), -0.0), (X(4), 16.0)], lw=1.2, ls="--")
    c.txt(X(4) + 0.15, 3.1, "SC cleared here", ha="left", fs=10, bbox=dict(fc="white", ec="none", pad=1)) if False else c.txt(X(4) + 0.2, 3.1, "SC cleared here", ha="left", fs=10)
    return c

@fig
def mem_read_timing():
    c = C(26, 19, fs=10)
    cw = 3.0; X0 = 7.0
    X = lambda t: X0 + t * cw
    h = 0.9
    rows = ["Clock", "MARin", "Address", "Read", "MR (memory read)", "MDRinE", "Data", "MFC", "MDRout, R2in"]
    ys = {n: 15.0 - 1.7 * i for i, n in enumerate(rows)}
    T = 6.0
    # clock (6 cycles: step 1 = cycle 1, step 2 = cycles 2-5, step 3 = cycle 6)
    pts = [(X(0), ys["Clock"])]
    for k in range(6):
        pts += [(X(k), ys["Clock"]), (X(k), ys["Clock"] + h), (X(k + 0.5), ys["Clock"] + h), (X(k + 0.5), ys["Clock"])]
    pts.append((X(6), ys["Clock"])); c.line(pts, lw=1.5)
    def pulse(y, spans):
        pts = [(X(0), y)]
        for a, b in spans: pts += [(X(a), y), (X(a), y + h), (X(b), y + h), (X(b), y)]
        if spans and spans[-1][1] >= T: pts.pop()
        else: pts.append((X(T), y))
        c.line(pts, lw=1.5)
    pulse(ys["MARin"], [(0, 1)]); pulse(ys["Read"], [(0, 1)]); pulse(ys["MR (memory read)"], [(1, 5)])
    pulse(ys["MDRinE"], [(1, 5)]); pulse(ys["MFC"], [(4.5, 5)]); pulse(ys["MDRout, R2in"], [(5, 6)])
    # bus-style bands
    def band(y, a, b, lab):
        c.line([(X(a), y + h / 2), (X(a) + 0.3, y + h), (X(b) - 0.3, y + h), (X(b), y + h / 2), (X(b) - 0.3, y), (X(a) + 0.3, y), (X(a), y + h / 2)], lw=1.5)
        c.txt((X(a) + X(b)) / 2, y + h / 2, lab, fs=9)
    y = ys["Address"]
    c.line([(X(0), y), (X(0.0) + 0.0, y)])
    band(y, 0, 6, "address valid")
    band(ys["Data"], 3.8, 5, "data valid")
    for n in rows: c.txt(X0 - 0.3, ys[n] + h / 2, n, ha="right")
    # steps
    top = 17.6
    for (a, b, lbl) in ((0, 1, "1"), (1, 5, "2 (waits for MFC)"), (5, 6, "3")):
        c.line([(X(a), top), (X(b), top)], lw=1.2)
        c.line([(X(a), top - 0.2), (X(a), top + 0.2)], lw=1.2); c.line([(X(b), top - 0.2), (X(b), top + 0.2)], lw=1.2)
        c.txt((X(a) + X(b)) / 2, top + 0.6, "Step " + lbl)
    for t in (1, 5):
        c.line([(X(t), 1.0), (X(t), top)], lw=0.9, ls="--")
    return c

if __name__ == "__main__":
    want = sys.argv[1:] or list(FIGS)
    for n in want:
        p = os.path.join(OUT, n + ".svg")
        if os.path.exists(p) and not os.environ.get("FORCE"): continue
        FIGS[n]().save(p); print("drew", n)
