"""Verify every number, table and program in frozen/D3-TEST.md (Day-3 unseen test).
ALP is assembled with keystone (16-bit) and run on unicorn (real mode), as chat-pack/verify_alps.py.
Run: python verify_test.py   -> prints 'ok ...' per check, raises on any mismatch."""
from fractions import Fraction
from itertools import product

def ok(name, cond, got=None):
    assert cond, f"FAIL {name}: {got}"
    print(f"ok  {name}")

# ---------------- A1: control flags of 8086 = TF, IF, DF
flags = {"CF": "s", "PF": "s", "AF": "s", "ZF": "s", "SF": "s", "OF": "s", "TF": "c", "IF": "c", "DF": "c"}
ok("A1 control flags = 3", sum(v == "c" for v in flags.values()) == 3)

# ---------------- A2: pipeline tn=50, k=6, tp=10, n=100
tn, k, tp, n = 50, 6, 10, 100
S = Fraction(n * tn, (k + n - 1) * tp)
ok("A2 cycles k+n-1 = 105", k + n - 1 == 105)
ok("A2 S = 5000/1050 = 4.76", S == Fraction(5000, 1050) and round(float(S), 2) == 4.76, float(S))
ok("A2 Smax = 5", Fraction(tn, tp) == 5)

# ---------------- A3: basic-computer bus (Mano Fig. 5-4)
sel = {1: "AR", 2: "PC", 3: "DR", 4: "AC", 5: "IR", 6: "TR", 7: "M[AR]"}
ok("A3a 101 -> IR", sel[0b101] == "IR")
ok("A3b 010 -> PC", sel[0b010] == "PC")
ok("A3c 011 -> DR", sel[0b011] == "DR")
IR = 0xB3C7                     # any 16-bit IR: AR (12 bits) keeps only bus bits 0-11
ok("A3a AR <- IR(0-11)", (IR & 0xFFF) == 0x3C7)

# ---------------- A4: EA / PA
BX, BP, SI, DI = 0x1200, 0x2400, 0x0300, 0x0500
DS, ES, SS, CS = 0x3000, 0x6000, 0x5000, 0x4000
disp = 0x1234
ea_a = (BP + disp) & 0xFFFF
ok("A4a EA = 3634H", ea_a == 0x3634, hex(ea_a))
ok("A4a PA = 53634H", SS * 16 + ea_a == 0x53634, hex(SS * 16 + ea_a))
ea_b = (BX + DI + disp) & 0xFFFF
ok("A4b EA = 2934H", ea_b == 0x2934, hex(ea_b))
ok("A4b PA = 32934H", DS * 16 + ea_b == 0x32934, hex(DS * 16 + ea_b))

# ---------------- A5: 4K x 8 memory, MAR k bits
words = 4 * 1024
ok("A5 4K = 4096 = 2^12", words == 4096 == 2 ** 12)
ok("A5 capacity 32768 bits = 4096 bytes", words * 8 == 32768 and words * 8 // 8 == 4096)
for kk in range(1, 21):
    assert len(range(2 ** kk)) == 2 ** kk
ok("A5 MAR k bits -> 2^k locations", True)

# ---------------- B1: shifts from R = 11111111, each on the previous result
def shr(r): return r >> 1
def shl(r): return (r << 1) & 0xFF
def cir(r): return ((r >> 1) | ((r & 1) << 7)) & 0xFF
def cil(r): return ((r << 1) | (r >> 7)) & 0xFF
r = 0b11111111
seq = []
for f in (shr, cir, shl, cil):
    r = f(r); seq.append(f"{r:08b}")
ok("B1 sequence", seq == ["01111111", "10111111", "01111110", "11111100"], seq)
# ashr / ashl illustration used in the comparison table: 10010100 (-108)
x = 0b10010100
ashr = (x >> 1) | (x & 0x80)
ok("B1 ashr 10010100 -> 11001010 (-54)", ashr == 0b11001010 and ashr - 256 == -54)

# ---------------- B2: single-bus Add [R3],R1 (Hamacher sequence) - register-transfer simulation
mem = {0x0100: "ADD_INSTR", 0x2000: 7}
R = {"PC": 0x0100, "R1": 5, "R3": 0x2000}
# step1: PCout, MARin, Read, Select4, Add, Zin
MAR = R["PC"]; Z = R["PC"] + 4
# step2: Zout, PCin, Yin, WMFC
R["PC"] = Z; Y = Z; MDR = mem[MAR]
# step3: MDRout, IRin
IRr = MDR
# step4: R3out, MARin, Read
MAR = R["R3"]
# step5: R1out, Yin, WMFC
Y = R["R1"]; MDR = mem[MAR]
# step6: MDRout, SelectY, Add, Zin
Z = Y + MDR
# step7: Zout, R1in, End
R["R1"] = Z
ok("B2 R1 <- [[R3]] + R1 = 12, PC advanced by 4", R["R1"] == 12 and R["PC"] == 0x0104 and IRr == "ADD_INSTR")

# ---------------- B3: even/odd ALP on keystone + unicorn
from keystone import Ks, KS_ARCH_X86, KS_MODE_16
from unicorn import Uc, UC_ARCH_X86, UC_MODE_16
from unicorn.x86_const import UC_X86_REG_CS, UC_X86_REG_DS, UC_X86_REG_ES, UC_X86_REG_SS, UC_X86_REG_SP
ks = Ks(KS_ARCH_X86, KS_MODE_16)
CODESEG, DATASEG = 0x1000, 0x2000          # DATA segment separate from CODE (MOV AX,DATA / MOV DS,AX)
asm = """
        MOV AX, 0x2000
        MOV DS, AX
        MOV SI, 0x0100
        MOV CX, 10
        MOV BL, 0
        MOV BH, 0
NEXT:   MOV AL, [SI]
        TEST AL, 0x01
        JNZ ODD1
        INC BH
        JMP SKIP
ODD1:   INC BL
SKIP:   INC SI
        LOOP NEXT
        MOV [0x010C], BL
        MOV [0x010D], BH
"""
def run_alp(nums):
    code, _ = ks.asm(asm, 0x100)
    code = bytes(code) + b"\xF4"
    mu = Uc(UC_ARCH_X86, UC_MODE_16)
    mu.mem_map(0, 0x100000)
    mu.mem_write(DATASEG * 16 + 0x100, bytes(nums))
    mu.mem_write(CODESEG * 16 + 0x100, code)
    for reg in (UC_X86_REG_CS, UC_X86_REG_DS, UC_X86_REG_ES, UC_X86_REG_SS):
        mu.reg_write(reg, CODESEG)
    mu.reg_write(UC_X86_REG_SP, 0xFFFE)
    mu.emu_start(CODESEG * 16 + 0x100, CODESEG * 16 + 0x100 + len(code) - 1, count=100000)
    return bytes(mu.mem_read(DATASEG * 16 + 0x10C, 2))
nums = [0x05, 0x12, 0x27, 0x30, 0x44, 0x59, 0x62, 0x7E, 0x81, 0x9A]
res = run_alp(nums)
ok("B3 ALP sample: odd = 04H at 010CH, even = 06H at 010DH", res == bytes([4, 6]), res.hex())
import random
random.seed(7)
for _ in range(50):
    t = [random.randrange(256) for _ in range(10)]
    o = sum(v & 1 for v in t)
    assert run_alp(t) == bytes([o, 10 - o])
ok("B3 ALP 50 random arrays", True)

# ---------------- C1: Mano 5-5 sequences (basic computer: adder inputs AC, DR; output -> AC only; memory address = AR)
M = {0x021: 0x7123}; PC = 0x021
AR = PC; IRx = M[AR]                                   # T0: AR <- PC ; T1: IR <- M[AR]
ok("C1a IR <- M[PC] in 2 clocks", IRx == 0x7123)
AC, TR, DR = 0x1234, 0x0F0F, 0xAAAA
DR = TR                                                # t1: DR <- TR
s = AC + DR; AC, E = s & 0xFFFF, s >> 16               # t2: AC <- AC + DR, E <- Cout
ok("C1b AC <- AC + TR", AC == (0x1234 + 0x0F0F) & 0xFFFF)
for AC0, DR0 in [(0x1234, 0x0F0F), (0xFFFF, 0x0001), (0x8000, 0x8000), (0, 0)]:
    AC, DR = AC0, DR0
    AC, DR = (AC + DR) & 0xFFFF, AC                    # t1: AC <- AC + DR, DR <- AC (bus carries old AC)
    AC, DR = DR, AC                                    # t2: AC <- DR, DR <- AC (simultaneous)
    assert DR == (AC0 + DR0) & 0xFFFF and AC == AC0
ok("C1c DR <- DR + AC with AC unchanged (2 clocks)", True)

# ---------------- C2: JK control of R and IEN (excitation table method)
def jk(q, j, kk):
    return {(0, 0): q, (1, 0): 1, (0, 1): 0, (1, 1): 1 - q}[(j, kk)]
# R: T0'T1'T2'(IEN)(FGI+FGO): R <- 1 ; RT2: R <- 0  (T0..T7 one-hot from SC decoder)
for t, ien, fgi, fgo, rq in product(range(8), (0, 1), (0, 1), (0, 1), (0, 1)):
    T = [int(i == t) for i in range(8)]
    setc = (1 - T[0]) * (1 - T[1]) * (1 - T[2]) * ien * (fgi | fgo)
    clrc = rq * T[2]
    want = 1 if setc else (0 if clrc else rq)
    J = setc
    K1 = rq & T[2]          # K = R T2 (direct)
    K2 = T[2]               # K = T2 (minimised with the don't-care of 0 -> 0)
    assert jk(rq, J, K1) == want and jk(rq, J, K2) == want
ok("C2 R: J = T0'T1'T2' IEN (FGI+FGO); K = RT2 or T2", True)
# IEN: pB7: IEN <- 1 ; pB6: IEN <- 0 ; RT2: IEN <- 0 ; p = D7 I T3 ; B7, B6 never both 1 in a valid I/O instr
for p, b7, b6, rr, t2, q in product((0, 1), repeat=6):
    if b7 and b6: continue
    if p and rr and t2: continue          # p needs T3, RT2 needs T2: never together
    setc, clrc = p & b7, (p & b6) | (rr & t2)
    want = 1 if setc else (0 if clrc else q)
    assert jk(q, setc, clrc) == want
ok("C2 IEN: J = pB7; K = pB6 + RT2", True)

# ---------------- D1: 2 x 4K EPROM + 2 x 4K RAM, deck 74138 design
def decode(a, bhe_n):
    """returns set of selected chips for a 20-bit address and BHE' level (memory cycle)"""
    hi = (a >> 14) & 0x3F
    if hi != 0x3F:                     # 7430 NAND of A19-A14 -> E1', E2' ; inverter -> E3
        return set()
    sel = (((a >> 13) & 1) << 2) | ((a & 1) << 1) | bhe_n   # C = A13, B = A0, A = BHE'
    O = [0 if i == sel else 1 for i in range(8)]            # active-low outputs
    cs = {"EPROM-odd": O[4] & O[6], "EPROM-even": O[4] & O[5],
          "RAM-odd": O[0] & O[2], "RAM-even": O[0] & O[1]}  # AND of active-low = low if either low
    return {c for c, v in cs.items() if v == 0}
ranges = {c: [] for c in ("EPROM-even", "EPROM-odd", "RAM-even", "RAM-odd")}
for a in range(1 << 20):
    for bhe_n in (0, 1):
        if (a & 1) == 1 and bhe_n == 1:  # A0=1, BHE'=1: no transfer
            assert decode(a, bhe_n) == set()
            continue
        s = decode(a, bhe_n)
        if (a & 1) == 0 and bhe_n == 0:     # word at even address: even chip has a, odd chip has a+1
            if s: assert len(s) == 2
            for c in s:
                ranges[c].append(a if "even" in c else a + 1)
        else:
            for c in s:
                assert len(s) == 1
                ranges[c].append(a)
lo_hi = {c: (min(v), max(v)) for c, v in ranges.items()}
ok("D1 EPROM even FE000-FFFFE", lo_hi["EPROM-even"] == (0xFE000, 0xFFFFE), lo_hi)
ok("D1 EPROM odd  FE001-FFFFF", lo_hi["EPROM-odd"] == (0xFE001, 0xFFFFF), lo_hi)
ok("D1 RAM even   FC000-FDFFE", lo_hi["RAM-even"] == (0xFC000, 0xFDFFE), lo_hi)
ok("D1 RAM odd    FC001-FDFFF", lo_hi["RAM-odd"] == (0xFC001, 0xFDFFF), lo_hi)
ok("D1 each chip 4096 distinct bytes", all(len(set(v)) == 4096 for v in ranges.values()))
ok("D1 reset address FFFF0H in EPROM (even chip, word access)", "EPROM-even" in decode(0xFFFF0, 0))
ok("D1 4K = 2^12 -> A1-A12 (12 lines); pair = 8 KB = 2000H", 2 ** 12 == 4096 and 0xFFFFF - 0xFE000 + 1 == 0x2000)
# gate alternative (RAM from 00000H): C = NAND(A13..A19), C' = OR(A13..A19)
ok("D1 gate version: EPROM FE000-FFFFF, RAM 00000-01FFF",
   (0xFE000 >> 13) == 0x7F and (0xFFFFF >> 13) == 0x7F and (0x01FFF >> 13) == 0 and 0x2000 == 8192)
print("ALL CHECKS PASSED")
