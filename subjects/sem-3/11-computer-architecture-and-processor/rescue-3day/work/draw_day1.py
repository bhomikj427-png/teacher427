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

if __name__ == "__main__":
    want = sys.argv[1:] or list(FIGS)
    for n in want:
        p = os.path.join(OUT, n + ".svg")
        if os.path.exists(p) and not os.environ.get("FORCE"): continue
        FIGS[n]().save(p); print("drew", n)
