"""Verify every memory map / chip-select design in frozen/D2-C-memory-interfacing.md.

8086 designs: simulate the chip-select logic over all 2^20 bus addresses and the three
legal (A0, BHE#) cases, then check: chips selected == chips that should answer,
per-chip byte ranges == the ranges written in the answers, no two chips of one bank
selected together, sizes, FFFF0H in EPROM, RAM start, chip address lines.
Mano designs (T9): chip counts, line counts, map ranges.
Run: python verify_interfacing.py   (prints FAIL lines and a total)
"""
import numpy as np

N = 1 << 20
A = np.arange(N, dtype=np.int64)
bit = lambda i: ((A >> i) & 1).astype(bool)
fails = 0
checks = 0


def ok(cond, msg):
    global fails, checks
    checks += 1
    if not cond:
        fails += 1
        print("FAIL:", msg)


def nand(*xs):          # active-low "all ones" detector
    r = np.ones(N, bool)
    for x in xs:
        r &= x
    return ~r


def or_(*xs):           # active-low "all zeros" detector / OR gate
    r = np.zeros(N, bool)
    for x in xs:
        r |= x
    return r


def and_(*xs):
    r = np.ones(N, bool)
    for x in xs:
        r &= x
    return r


def dec138(a, b, c, en):
    """74138: outputs O0..O7 active low; en = E1#=0 and E2#=0 and E3=1."""
    idx = a.astype(int) + 2 * b.astype(int) + 4 * c.astype(int)
    return [~(en & (idx == i)) for i in range(8)]


def check_design(name, chips, cs_fn, ranges, need_reset=True, ram_start=None):
    """chips: {chip: (type, bank, size_bytes, pair_start)}; cs_fn(bhe) -> {chip: CS# array}."""
    seen = {c: [] for c in chips}
    for a0v, bhe in [(0, 0), (0, 1), (1, 0)]:
        a0 = bit(0)
        mask = (a0 == bool(a0v))
        bhe_arr = np.full(N, bool(bhe))
        cs = cs_fn(bhe_arr)
        sel = {c: (~cs[c]) & mask for c in chips}
        for c, (typ, bank, size, start) in chips.items():
            base = A & ~1
            in_pair = (base >= start) & (base < start + 2 * size)
            bank_on = (a0v == 0) if bank == "even" else (bhe == 0)
            expect = in_pair & mask & bank_on
            ok(np.array_equal(sel[c], expect), f"{name}: {c} select mismatch for A0={a0v} BHE#={bhe}")
            byte = A if bank == "even" else (A | 1)   # odd bank byte = A0 forced 1
            seen[c].append(byte[sel[c]])
        for bank in ("even", "odd"):
            same = [sel[c] for c in chips if chips[c][1] == bank]
            ok(np.all(np.sum(same, axis=0) <= 1), f"{name}: two {bank} chips selected together")
    for c, (typ, bank, size, start) in chips.items():
        b = np.unique(np.concatenate(seen[c]))
        ok(len(b) == size, f"{name}: {c} answers {len(b)} bytes, chip has {size}")
        lo, hi = int(b.min()), int(b.max())
        ok((lo, hi) == ranges[c], f"{name}: {c} range {lo:05X}-{hi:05X} != written {ranges[c][0]:05X}-{ranges[c][1]:05X}")
        ok(all((x & 1) == (0 if bank == "even" else 1) for x in (lo, hi)), f"{name}: {c} bank parity")
        n = size.bit_length() - 1
        ok(1 << n == size, f"{name}: {c} size not power of 2")
    if need_reset:
        ok(any(chips[c][0] == "EPROM" and ranges[c][0] <= 0xFFFF0 <= ranges[c][1] for c in chips
               if chips[c][1] == "even"), f"{name}: FFFF0H not in EPROM")
    if ram_start is not None:
        ok(min(ranges[c][0] for c in chips if chips[c][0] == "RAM") == ram_start, f"{name}: RAM start")
    print(f"{name}: " + "; ".join(f"{c} {ranges[c][0]:05X}-{ranges[c][1]:05X}" for c in chips))


def ab(lo, hi):
    return [bit(i) for i in range(lo, hi + 1)]


# ---------- 1. ETE-2026-11 D1 (teach): 2x8K EPROM + 2x8K RAM, gates, decode A14-A19 ----------
def cs_n26(bhe):
    rom = nand(*ab(14, 19))          # ROM# = NAND(A14..A19)
    ram = or_(*ab(14, 19))           # RAM# = OR(A14..A19)
    return {"EPROM-1(even)": rom | bit(0), "EPROM-2(odd)": rom | bhe,
            "RAM-1(even)": ram | bit(0), "RAM-2(odd)": ram | bhe}

K8 = 8 * 1024
check_design("ETE-2026-11 D1", {
    "EPROM-1(even)": ("EPROM", "even", K8, 0xFC000), "EPROM-2(odd)": ("EPROM", "odd", K8, 0xFC000),
    "RAM-1(even)": ("RAM", "even", K8, 0x00000), "RAM-2(odd)": ("RAM", "odd", K8, 0x00000)}, cs_n26, {
    "EPROM-1(even)": (0xFC000, 0xFFFFE), "EPROM-2(odd)": (0xFC001, 0xFFFFF),
    "RAM-1(even)": (0x00000, 0x03FFE), "RAM-2(odd)": (0x00001, 0x03FFF)}, ram_start=0)

# ---------- 2. ETE-2025-05 D1 = A3 Q9 = deck Q2: 2x16K EPROM + 2x32K RAM, gates ----------
def cs_e25(bhe):
    c = nand(*ab(15, 19))            # C  = NAND(A15..A19)
    cp = or_(*ab(16, 19))            # C' = OR(A16..A19)
    return {"CS1 EPROM(odd)": c | bhe, "CS2 EPROM(even)": c | bit(0),
            "CS3 RAM(odd)": cp | bhe, "CS4 RAM(even)": cp | bit(0)}

K16, K32 = 16 * 1024, 32 * 1024
for nm in ("ETE-2025-05 D1", "A3 Q9"):
    check_design(nm, {
        "CS1 EPROM(odd)": ("EPROM", "odd", K16, 0xF8000), "CS2 EPROM(even)": ("EPROM", "even", K16, 0xF8000),
        "CS3 RAM(odd)": ("RAM", "odd", K32, 0x00000), "CS4 RAM(even)": ("RAM", "even", K32, 0x00000)}, cs_e25, {
        "CS1 EPROM(odd)": (0xF8001, 0xFFFFF), "CS2 EPROM(even)": (0xF8000, 0xFFFFE),
        "CS3 RAM(odd)": (0x00001, 0x0FFFF), "CS4 RAM(even)": (0x00000, 0x0FFFE)}, ram_start=0)

# ---------- 3. ETE-2026-05 D1: 2x8K + 2x8K, 74138 (A=BHE#, B=A0, C=A14), enable NAND(A15..A19) ----------
def cs_138(sel_bit, hi_lo):
    def f(bhe):
        g = nand(*ab(hi_lo, 19))              # 7430 output: 0 when all 1
        e1n, e2n, e3 = g, g, ~g               # E1#, E2# <- 7430; E3 <- inverter
        en = (~e1n) & (~e2n) & e3
        O = dec138(bhe, bit(0), bit(sel_bit), en)
        return {"EPROM(even)": O[4] & O[5], "EPROM(odd)": O[4] & O[6],
                "RAM(even)": O[0] & O[1], "RAM(odd)": O[0] & O[2]}
    return f

check_design("ETE-2026-05 D1 (74138)", {
    "EPROM(even)": ("EPROM", "even", K8, 0xFC000), "EPROM(odd)": ("EPROM", "odd", K8, 0xFC000),
    "RAM(even)": ("RAM", "even", K8, 0xF8000), "RAM(odd)": ("RAM", "odd", K8, 0xF8000)}, cs_138(14, 15), {
    "EPROM(even)": (0xFC000, 0xFFFFE), "EPROM(odd)": (0xFC001, 0xFFFFF),
    "RAM(even)": (0xF8000, 0xFBFFE), "RAM(odd)": (0xF8001, 0xFBFFF)})

# ---------- 4. MAKEUP-2026-06 D1 = deck Q1: 2x4K + 2x4K, 74138 (C=A13), enable NAND(A14..A19) ----------
K4 = 4 * 1024
check_design("MAKEUP-2026-06 D1 (74138, deck Q1)", {
    "EPROM(even)": ("EPROM", "even", K4, 0xFE000), "EPROM(odd)": ("EPROM", "odd", K4, 0xFE000),
    "RAM(even)": ("RAM", "even", K4, 0xFC000), "RAM(odd)": ("RAM", "odd", K4, 0xFC000)}, cs_138(13, 14), {
    "EPROM(even)": (0xFE000, 0xFFFFE), "EPROM(odd)": (0xFE001, 0xFFFFF),
    "RAM(even)": (0xFC000, 0xFDFFE), "RAM(odd)": (0xFC001, 0xFDFFF)})

# deck p.29 table: decoder input -> output index for each BHE#/A0/A13 row
for (a13, a0, bhe, out) in [(0, 0, 0, 0), (0, 0, 1, 1), (0, 1, 0, 2), (1, 0, 0, 4), (1, 0, 1, 5), (1, 1, 0, 6)]:
    ok(4 * a13 + 2 * a0 + bhe == out, f"deck p.29 row {a13}{a0}{bhe} -> O{out}")

# ---------- 5. A3 Q10: 2x4K + 2x4K, gates, decode A13-A19 ----------
def cs_q10(bhe):
    c = nand(*ab(13, 19)); cp = or_(*ab(13, 19))
    return {"CS1 EPROM(odd)": c | bhe, "CS2 EPROM(even)": c | bit(0),
            "CS3 RAM(odd)": cp | bhe, "CS4 RAM(even)": cp | bit(0)}

check_design("A3 Q10", {
    "CS1 EPROM(odd)": ("EPROM", "odd", K4, 0xFE000), "CS2 EPROM(even)": ("EPROM", "even", K4, 0xFE000),
    "CS3 RAM(odd)": ("RAM", "odd", K4, 0x00000), "CS4 RAM(even)": ("RAM", "even", K4, 0x00000)}, cs_q10, {
    "CS1 EPROM(odd)": (0xFE001, 0xFFFFF), "CS2 EPROM(even)": (0xFE000, 0xFFFFE),
    "CS3 RAM(odd)": (0x00001, 0x01FFF), "CS4 RAM(even)": (0x00000, 0x01FFE)}, ram_start=0)

# ---------- control signals (deck p.20): MEMRD# = RD# OR NOT(M/IO#), MEMWR# = WR# OR NOT(M/IO#) ----------
for m, rd, wr, op in [(0, 0, 1, "IOR"), (0, 1, 0, "IOW"), (1, 0, 1, "MEMR"), (1, 1, 0, "MEMW")]:
    memrd = rd | (1 - m); memwr = wr | (1 - m)
    ok((memrd == 0) == (op == "MEMR") and (memwr == 0) == (op == "MEMW"), f"MEMRD/MEMWR row {op}")

# ---------- T9: Mano chip / map arithmetic ----------
lg = lambda x: x.bit_length() - 1
ok(2048 // 128 == 16, "12-1a / ETE-2026-05 A5: 16 chips")
ok(lg(2048) == 11 and lg(128) == 7 and 11 - 7 == 4 and 2 ** 4 == 16, "12-1 b,c: 11 lines, 7 common, 4x16 decoder")
ok(lg(1 << 20) == 20, "SPL Q6: 20 address lines")
ok((4096 // 128) * (16 // 8) == 64, "Mano 2-21: 64 chips")
ok(1024 * 8 // (1024 * 1) == 8 and 16 * 1024 * 8 // 1024 == 128 and lg(16 * 1024) == 14, "Mano 12-2")
ok(10 + 8 + 4 + 2 == 24, "Mano 12-3: 24 pins")
# Mano 12-4: extend Fig 12-4 to 4096 RAM + 4096 ROM
ram4 = [(i * 128, i * 128 + 127) for i in range(32)]
rom4 = [(0x1000 + j * 512, 0x1000 + j * 512 + 511) for j in range(8)]
ok(ram4[0] == (0, 0x7F) and ram4[-1] == (0xF80, 0xFFF) and rom4[0] == (0x1000, 0x11FF) and rom4[-1] == (0x1E00, 0x1FFF), "Mano 12-4 map ends")
ok(lg(32) == 5 and lg(8) == 3, "Mano 12-4 decoders 5x32, 3x8")
allr = sorted(ram4 + rom4)
ok(all(allr[i][1] + 1 == allr[i + 1][0] for i in range(len(allr) - 1)), "Mano 12-4 contiguous, no overlap")
# A3 Q8 = Mano 12-5, 16-line bus: 00 RAM, 01 ROM, 10 interface (lines 16,15)
ram = [(i * 256, i * 256 + 255) for i in range(8)]
rom = [(0x4000 + j * 1024, 0x4000 + j * 1024 + 1023) for j in range(4)]
itf = [(0x8000 + k * 4, 0x8000 + k * 4 + 3) for k in range(4)]
ok(2048 // 256 == 8 and 4096 // 1024 == 4 and 4 * 4 == 16, "Mano 12-5 counts 8, 4, 16")
ok(ram[-1][1] == 0x07FF and rom[0][0] == 0x4000 and rom[-1][1] == 0x4FFF and itf[-1][1] == 0x800F, "Mano 12-5 ranges")
ok(all(r[0] >> 14 == 0 for r in ram) and all(r[0] >> 14 == 1 and r[1] >> 14 == 1 for r in rom)
   and all(r[0] >> 14 == 2 for r in itf), "Mano 12-5 top bits 00/01/10")
ok([hex(r[0]) for r in rom] == ['0x4000', '0x4400', '0x4800', '0x4c00'], "Mano 12-5 ROM chip starts")
# 14-bit alternative
ok((1 << 12) == 0x1000 and (2 << 12) == 0x2000, "Mano 12-5 14-bit alternative 1000/2000")
# Mano Table 12-1 itself
t121 = [(0, 0x7F), (0x80, 0xFF), (0x100, 0x17F), (0x180, 0x1FF), (0x200, 0x3FF)]
ok(all(t121[i][1] + 1 == t121[i + 1][0] for i in range(4)), "Mano Table 12-1 contiguous")

# every hex range quoted above must appear in the frozen file
from pathlib import Path
txt = Path(__file__).resolve().parent.parent.joinpath("frozen", "D2-C-memory-interfacing.md").read_text(encoding="utf-8")
for r in ["FC001H–FFFFFH", "FC000H–FFFFEH", "00001H–03FFFH", "00000H–03FFEH", "F8001H–FFFFFH", "F8000H–FFFFEH",
          "00001H–0FFFFH", "00000H–0FFFEH", "F8001H–FBFFFH", "F8000H–FBFFEH", "FE001H–FFFFFH", "FE000H–FFFFEH",
          "FC001H–FDFFFH", "FC000H–FDFFEH", "00001H–01FFFH", "00000H–01FFEH", "4C00–4FFF", "800C–800F",
          "1E00–1FFF", "0F80–0FFF", "4400–47FF", "4800–4BFF", "0700–07FF"]:
    ok(r in txt, f"range {r} not in frozen file")

print(f"\n{checks} checks, {fails} failed")
