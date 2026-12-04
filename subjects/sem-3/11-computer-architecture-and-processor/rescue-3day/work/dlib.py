import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, PathPatch, Rectangle
from matplotlib.path import Path
plt.rcParams.update({"svg.fonttype": "path", "font.family": "DejaVu Sans"})
K = "black"

class C:
    def __init__(s, w, h, scale=None, fs=10):
        s.w, s.h, s.fs = w, h, fs
        sc = scale or min(0.55, 8.6 / w)
        s.fig = plt.figure(figsize=(w * sc, h * sc))
        s.ax = s.fig.add_axes([0, 0, 1, 1]); s.ax.set_xlim(0, w); s.ax.set_ylim(0, h)
        s.ax.axis("off"); s.fig.patch.set_facecolor("white")
    def save(s, path):
        s.fig.savefig(path, format="svg", facecolor="white")
        import os
        png = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..", "tmp", "cap-rescue", os.path.basename(path)[:-4] + ".png")
        os.makedirs(os.path.dirname(png), exist_ok=True)
        s.fig.savefig(png, format="png", dpi=80, facecolor="white"); plt.close(s.fig)
    def txt(s, x, y, t, ha="center", va="center", fs=None, **k):
        return s.ax.text(x, y, t, ha=ha, va=va, fontsize=fs or s.fs, color=K, **k)
    def box(s, x, y, w, h, label="", fs=None, lw=1.3, fc="white", ls="-"):
        s.ax.add_patch(Rectangle((x, y), w, h, fill=True, fc=fc, ec=K, lw=lw, ls=ls, zorder=2))
        if label: s.txt(x + w / 2, y + h / 2, label, fs=fs, zorder=5)
    def line(s, pts, lw=1.3, arrow=False, ls="-", dot=None):
        xs, ys = zip(*pts)
        if arrow:
            s.ax.plot(xs[:-1] + (xs[-1],), ys[:-1] + (ys[-1],), color=K, lw=lw, ls=ls, zorder=3, solid_capstyle="butt")
            (x0, y0), (x1, y1) = pts[-2], pts[-1]
            s.ax.annotate("", xy=(x1, y1), xytext=(x0 + (x1 - x0) * 0.6, y0 + (y1 - y0) * 0.6),
                          arrowprops=dict(arrowstyle="-|>", color=K, lw=lw, mutation_scale=11, shrinkA=0, shrinkB=0), zorder=4)
        else:
            s.ax.plot(xs, ys, color=K, lw=lw, ls=ls, zorder=3, solid_capstyle="butt")
    def dot(s, x, y, r=0.08):
        s.ax.add_patch(Circle((x, y), r, fc=K, ec=K, zorder=6))
    def darrow(s, a, b, lw=1.3):
        s.ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="<|-|>", color=K, lw=lw, mutation_scale=11, shrinkA=0, shrinkB=0), zorder=4)
    def slash(s, x, y, n=None, vertical=False, dy=0.3):
        s.line([(x - 0.1, y - 0.18), (x + 0.1, y + 0.18)], lw=1.1)
        if n is not None: s.txt(x + 0.05, y + dy, str(n), fs=s.fs - 1)
    def wire(s, a, b, xm=None, arrow=False, dot=False):
        if abs(a[1] - b[1]) < 1e-9: pts = [a, b]
        else:
            xm = (a[0] + b[0]) / 2 if xm is None else xm
            pts = [a, (xm, a[1]), (xm, b[1]), b]
        s.line(pts, arrow=arrow)
        if dot: s.dot(*a)
    def src(s, label, pt, dx=-0.7, ha="right"):
        s.txt(pt[0] + dx - 0.05, pt[1], label, ha="right")
        s.line([(pt[0] + dx, pt[1]), pt])
    # ---------- gates
    def gate(s, kind, cx, cy, n=2, W=1.1, H=None):
        H = H or max(0.7, 0.36 * n + 0.15)
        x0, x1 = cx - W / 2, cx + W / 2
        bot, top = cy - H / 2, cy + H / 2
        bub = kind in ("nor", "nand", "xnor")
        base = kind[1:] if kind in ("nor", "nand", "xnor") else kind
        base = {"nor": "or", "nand": "and", "xnor": "xor"}.get(kind, kind)
        c = 0.3 * W
        V, Cd = [], []
        if base == "and":
            rx = 0.45 * W; xm = x1 - rx
            V = [(x0, bot), (xm, bot), (xm + 0.55 * rx, bot), (x1, cy - 0.55 * H / 2), (x1, cy),
                 (x1, cy + 0.55 * H / 2), (xm + 0.55 * rx, top), (xm, top), (x0, top), (x0, bot)]
            Cd = [Path.MOVETO, Path.LINETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.LINETO, Path.LINETO]
            # fix: use proper sequence
            V = [(x0, bot), (xm, bot), (xm + 0.55 * rx, bot), (x1, cy - 0.55 * H / 2), (x1, cy),
                 (x1, cy + 0.55 * H / 2), (xm + 0.55 * rx, top), (xm, top), (x0, top), (x0, bot)]
            Cd = [Path.MOVETO, Path.LINETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.LINETO, Path.CLOSEPOLY]
            inx = lambda y: x0
        else:
            xs = x0 + (0.14 * W if base == "xor" else 0)
            V = [(xs, bot), (xs + 0.5 * W, bot), (x1 - 0.15 * W, cy - 0.3 * H), (x1, cy),
                 (x1 - 0.15 * W, cy + 0.3 * H), (xs + 0.5 * W, top), (xs, top),
                 (xs + c, cy), (xs, bot)]
            Cd = [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE3, Path.CURVE3]
            V = V[:7] + [(xs + c, cy), (xs, bot)]
            Cd = [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CURVE3, Path.CURVE3]
            def inx(y, xs=xs):
                t = (y - bot) / H
                return xs + 2 * t * (1 - t) * c
        s.ax.add_patch(PathPatch(Path(V, Cd), fc="white", ec=K, lw=1.3, zorder=2))
        if base == "xor":
            s.ax.add_patch(PathPatch(Path([(x0, bot), (x0 + c, cy), (x0, top)], [Path.MOVETO, Path.CURVE3, Path.CURVE3]), fc="none", ec=K, lw=1.3, zorder=2))
            inx0 = inx
            inx = lambda y, f=inx0, x0=x0, bot=bot, H=H, c=c: x0 + 2 * ((y - bot) / H) * (1 - (y - bot) / H) * c
        ins = []
        for i in range(n):
            y = cy + H / 2 - H * (i + 0.5) / n
            ins.append((inx(y) if callable(inx) else x0, y))
        ox = x1
        if bub:
            s.ax.add_patch(Circle((x1 + 0.08, cy), 0.08, fc="white", ec=K, lw=1.3, zorder=3)); ox = x1 + 0.16
        for p in ins:  # stub lines drawn by caller; return pins
            pass
        return dict(ins=ins, out=(ox, cy), cx=cx, cy=cy)
    def inv(s, cx, cy, W=0.7, H=0.55):
        x0, x1 = cx - W / 2, cx + W / 2 - 0.16
        s.ax.add_patch(Polygon([(x0, cy - H / 2), (x0, cy + H / 2), (x1, cy)], fc="white", ec=K, lw=1.3, zorder=2))
        s.ax.add_patch(Circle((x1 + 0.08, cy), 0.08, fc="white", ec=K, lw=1.3, zorder=3))
        return dict(ins=[(x0, cy)], out=(x1 + 0.16, cy))
    def mux(s, x, y, w, h, n, labels=None, label=None, fs=None):
        s.ax.add_patch(Polygon([(x, y), (x + w, y + 0.12 * h), (x + w, y + 0.88 * h), (x, y + h)], fc="white", ec=K, lw=1.3, zorder=2))
        ins = []
        for i in range(n):
            yy = y + h - h * (i + 0.5) / n
            ins.append((x, yy))
            if labels: s.txt(x + 0.12, yy, labels[i], ha="left", fs=(fs or s.fs) - 1, zorder=5)
        if label: s.txt(x + w * 0.6, y + h / 2, label, fs=fs, zorder=5)
        return dict(ins=ins, out=(x + w, y + h / 2), top=(x + w / 2, y + h - 0.06 * h), bot=(x + w / 2, y + 0.06 * h))
    def ff(s, x, y, w, h, name, left, right, clk_row=None):
        """left: list of (label,yfrac) ; clk drawn as triangle if label=='clk'"""
        s.box(x, y, w, h)
        s.txt(x + w / 2, y + h / 2, name, fs=s.fs + 1, zorder=5)
        pins = {}
        for lab, yf in left:
            yy = y + h * yf; pins[lab] = (x, yy)
            if lab in ("clk", "Clock", "C"):
                s.line([(x, yy - 0.2), (x + 0.3, yy), (x, yy + 0.2)], lw=1.1)
            else:
                s.txt(x + 0.12, yy, lab, ha="left", fs=s.fs - 0.5, zorder=5)
        for lab, yf in right:
            yy = y + h * yf; pins[lab] = (x + w, yy)
            s.txt(x + w - 0.12, yy, lab, ha="right", fs=s.fs - 0.5, zorder=5)
        return pins
    def bubble_in(s, pt):  # not used
        pass
