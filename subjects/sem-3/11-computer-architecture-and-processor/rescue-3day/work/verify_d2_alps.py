"""Verify every 8086 program in frozen/D2-B-8086-programming.md on an 8086 emulator.

Harness = the one in chat-pack/verify_alps.py (keystone 16-bit assembler + unicorn 16-bit real mode),
extended with a small MASM-layout front end so the programs are run EXACTLY as written in the frozen file:
  - ASSUME / SEGMENT / ENDS / END lines dropped; `name PROC` -> label, `ENDP` dropped
  - DATA SEGMENT parsed (DB/DW/DD, DUP, ?, strings) and laid out from offset 0000H in segment DSEG
  - `MOV AX, DATA` -> DSEG; EQU constants substituted; OFFSET x / LEA r,x / bare variable -> [offset]
  - `INT 21H` and `HLT` -> jump to the end marker (emulation stops there)
Code is placed at CODE:0000H (CS = 1000H). Stack SS:SP = 9000H:FFFEH.
Also checks the flag/register examples quoted in the T5 answers (inline snippets).
Run: python verify_d2_alps.py
"""
import re, sys, pathlib
from keystone import Ks, KS_ARCH_X86, KS_MODE_16
from unicorn import Uc, UC_ARCH_X86, UC_MODE_16
from unicorn.x86_const import *

HERE = pathlib.Path(__file__).resolve().parent
MD = HERE.parent / "frozen" / "D2-B-8086-programming.md"
ks = Ks(KS_ARCH_X86, KS_MODE_16)
CSEG, DSEG, SSEG = 0x1000, 0x2000, 0x9000
FAIL = []
R = dict(AX=UC_X86_REG_AX, BX=UC_X86_REG_BX, CX=UC_X86_REG_CX, DX=UC_X86_REG_DX,
         SI=UC_X86_REG_SI, DI=UC_X86_REG_DI, DS=UC_X86_REG_DS, ES=UC_X86_REG_ES)
FLAGBIT = dict(CF=0, PF=2, AF=4, ZF=6, SF=7, OF=11, DF=10)

# ---------------------------------------------------------------- front end
def num(tok):
    t = tok.strip().upper()
    if t.endswith("H"):
        return int(t[:-1], 16)
    if re.fullmatch(r"[01]+B", t):
        return int(t[:-1], 2)
    return int(t, 10)

def split_items(s):
    out, cur, q = [], "", False
    for ch in s:
        if ch == "'":
            q = not q
        if ch == "," and not q:
            out.append(cur.strip()); cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out

def item_bytes(item, size):
    item = item.strip()
    m = re.fullmatch(r"(\w+)\s+DUP\s*\((.*)\)", item, re.I)
    if m:
        return item_bytes(m.group(2), size) * num(m.group(1))
    if item in ("?", "(?)"):
        return bytes(size)
    if item.startswith("'"):
        return item.strip("'").encode()
    return num(item).to_bytes(size, "little")

SIZES = {"DB": 1, "DW": 2, "DD": 4, "DQ": 8, "DT": 10}

def strip_comment(line):
    q = False
    for i, ch in enumerate(line):
        if ch == "'":
            q = not q
        if ch == ";" and not q:
            return line[:i]
    return line

def translate(src):
    """MASM-layout program -> (keystone asm text, data bytes, symbol table)."""
    consts, syms, data = {}, {}, bytearray()
    code, in_data = [], False
    for raw in src.splitlines():
        line = strip_comment(raw).rstrip()
        if not line.strip():
            continue
        u = line.upper().split()
        if u[0] == "ASSUME" or u[0] == "END":
            continue
        if len(u) >= 2 and u[1] in ("SEGMENT", "SEGEMENT"):
            in_data = (u[0] != "CODE")
            continue
        if len(u) >= 2 and u[1] == "ENDS":
            in_data = False
            continue
        if len(u) >= 3 and u[1] == "EQU":
            consts[u[0]] = u[2]
            continue
        if in_data:
            m = re.match(r"\s*(\w+)?\s*(DB|DW|DD|DQ|DT)\s+(.*)$", line, re.I)
            assert m, f"bad data line: {raw}"
            name, kind, rest = m.group(1), m.group(2).upper(), m.group(3)
            if name:
                syms[name.upper()] = (len(data), SIZES[kind])
            for it in split_items(rest):
                data += item_bytes(it, SIZES[kind])
            continue
        if len(u) >= 2 and u[1] == "PROC":
            code.append(u[0] + ":")
            continue
        if len(u) >= 2 and u[1] == "ENDP":
            continue
        code.append(line)
    out = []
    for line in code:
        L = line
        L = re.sub(r"\bINT\s+21H\b", "JMP ZZEND", L, flags=re.I)
        L = re.sub(r"\bHLT\b", "JMP ZZEND", L, flags=re.I)
        L = re.sub(r"(MOV\s+\w+\s*,\s*)DATA\b", lambda m: m.group(1) + hex(DSEG), L, flags=re.I)
        for k, v in consts.items():
            L = re.sub(rf"\b{k}\b", v, L, flags=re.I)
        for k, (off, sz) in syms.items():
            L = re.sub(rf"\bOFFSET\s+{k}\b", hex(off), L, flags=re.I)
            L = re.sub(rf"(LEA\s+\w+\s*,\s*){k}\b", lambda m: m.group(1) + f"[{hex(off)}]", L, flags=re.I)
            ptr = {1: "BYTE", 2: "WORD"}[sz]
            L = re.sub(rf"\b{k}\b", f"{ptr} PTR [{hex(off)}]", L, flags=re.I)
        L = re.sub(r"\b([01]+)B\b", lambda m: hex(int(m.group(1), 2)), L)
        out.append(L)
    out.append("ZZEND: NOP")
    return "\n".join(out), bytes(data), syms

class Run:
    def __init__(self, src, mem=None, regs=None, flags=0x0002):
        asm, data, self.syms = translate(src)
        enc, _ = ks.asm(asm, 0)
        code = bytes(enc)
        mu = Uc(UC_ARCH_X86, UC_MODE_16)
        mu.mem_map(0, 0x100000)
        mu.mem_write(DSEG * 16, data)
        for pa, bs in (mem or {}).items():
            mu.mem_write(pa, bytes(bs))
        mu.mem_write(CSEG * 16, code)
        mu.reg_write(UC_X86_REG_CS, CSEG)
        for r in (UC_X86_REG_DS, UC_X86_REG_ES):
            mu.reg_write(r, DSEG)
        mu.reg_write(UC_X86_REG_SS, SSEG)
        mu.reg_write(UC_X86_REG_SP, 0xFFFE)
        for k, v in (regs or {}).items():
            mu.reg_write(R[k], v)
        mu.reg_write(UC_X86_REG_EFLAGS, flags)
        mu.emu_start(CSEG * 16, CSEG * 16 + len(code) - 1, count=200000)
        self.mu = mu
    def reg(self, r):
        return self.mu.reg_read(R[r])
    def lo(self, r): return self.reg(r) & 0xFF
    def hi(self, r): return self.reg(r) >> 8
    def flag(self, f):
        return (self.mu.reg_read(UC_X86_REG_EFLAGS) >> FLAGBIT[f]) & 1
    def mem(self, pa, n=1):
        return bytes(self.mu.mem_read(pa, n))
    def var(self, name, n=None):
        off, sz = self.syms[name]
        return self.mem(DSEG * 16 + off, n or sz)

def check(name, cond, detail=""):
    if cond:
        print(f"ok   {name}")
    else:
        print(f"FAIL {name} {detail}")
        FAIL.append(name)

# ---------------------------------------------------------------- read the frozen file
text = MD.read_text(encoding="utf-8")
blocks = {}   # question id -> list of code blocks (asm or text) in order
for sec in re.split(r"^#### Q ", text, flags=re.M)[1:]:
    qid = sec.split()[0]
    blocks[qid] = re.findall(r"```(?:asm|text)\n(.*?)```", sec, flags=re.S)
def B(qid, i=0):
    return blocks[qid][i]

# every asm block in the file must be run below
asm_ids = {q: len(re.findall(r"```asm\n", sec)) for q, sec in
           ((s.split()[0], s) for s in re.split(r"^#### Q ", text, flags=re.M)[1:])}
RUN_BLOCKS = set()
def run(qid, i=0, **kw):
    RUN_BLOCKS.add((qid, i))
    return Run(B(qid, i), **kw)

# ---------------------------------------------------------------- T5 inline examples
r = Run("MOV AL, 05H\nMOV BL, 07H\nSUB AL, BL")
check("T5-01 SUB 05-07", r.lo("AX") == 0xFE and r.flag("CF") == 1 and r.flag("SF") == 1 and r.flag("ZF") == 0
      and r.flag("AF") == 1 and r.flag("PF") == 0 and r.flag("OF") == 0)
r = Run("MOV AL, 05H\nMOV BL, 07H\nCMP AL, BL")
check("T5-01/T5-04 CMP 05,07", r.lo("AX") == 0x05 and r.flag("CF") == 1 and r.flag("SF") == 1 and r.flag("ZF") == 0)
r = Run("MOV AL, 05H\nMOV BL, 04H\nMUL BL")
check("T5-02 MUL 05x04", r.reg("AX") == 0x0014 and r.flag("CF") == 0 and r.flag("OF") == 0)
r = Run("MOV AL, 0C8H\nMOV BL, 05H\nMUL BL")
check("T5-02 MUL C8x05", r.reg("AX") == 0x03E8 and r.flag("CF") == 1 and r.flag("OF") == 1)
r = Run("MOV AL, 0FEH\nMOV BL, 03H\nIMUL BL")
check("T5-02 IMUL -2x3", r.reg("AX") == 0xFFFA and r.flag("CF") == 0 and r.flag("OF") == 0)
r = Run("MOV AX, 001EH\nMOV BL, 07H\nDIV BL")
check("T5-02 DIV 30/7", r.lo("AX") == 0x04 and r.hi("AX") == 0x02)
r = Run("MOV AL, 9BH\nCBW")
check("T5-02 CBW 9B", r.reg("AX") == 0xFF9B)
r = Run("MOV AX, 1111H\nMOV BX, 2222H\nXCHG AX, BX")
check("T5-04 XCHG", r.reg("AX") == 0x2222 and r.reg("BX") == 0x1111)
r = Run("MOV SI, 0200H\nMOV DI, 0300H\nCLD\nMOVSB", mem={DSEG * 16 + 0x200: [0x41]})
check("T5-04 MOVSB", r.mem(DSEG * 16 + 0x300) == b"\x41" and r.reg("SI") == 0x201 and r.reg("DI") == 0x301)
r = Run("MOV AL, 0F5H\nAND AL, 0FH")
check("T5-05 AND", r.lo("AX") == 0x05 and r.flag("CF") == 0 and r.flag("OF") == 0 and r.flag("ZF") == 0
      and r.flag("SF") == 0 and r.flag("PF") == 1)
r = Run("MOV AL, 94H\nSAR AL, 1")
check("T5-05 SAR", r.lo("AX") == 0xCA and r.flag("CF") == 0 and r.flag("SF") == 1 and r.flag("ZF") == 0
      and r.flag("PF") == 1 and r.flag("OF") == 0)
r = Run("MOV SI, 0200H\nMOV DI, 0300H\nMOV CX, 4\nCLD\nREPE CMPSB",
        mem={DSEG * 16 + 0x200: b"ABCD", DSEG * 16 + 0x300: b"ABXD"})
check("T5-05 REPE CMPSB", r.flag("ZF") == 0 and r.reg("CX") == 1 and r.reg("SI") == 0x203 and r.reg("DI") == 0x303)
r = Run("MOV SI, 0200H\nMOV DI, 0300H\nMOV CX, 000AH\nCLD\nREP MOVSB",
        mem={DSEG * 16 + 0x200: bytes(range(1, 11))})
check("T5-06 REP MOVSB", r.mem(DSEG * 16 + 0x300, 10) == bytes(range(1, 11)) and r.reg("CX") == 0
      and r.reg("SI") == 0x20A and r.reg("DI") == 0x30A)
for ins, cf0, want_al, want_cf in [("SHL", 0, 0x28, 1), ("SHR", 0, 0x4A, 0), ("SAR", 0, 0xCA, 0),
                                    ("ROL", 0, 0x29, 1), ("ROR", 0, 0x4A, 0), ("RCL", 1, 0x29, 1),
                                    ("RCR", 1, 0xCA, 0)]:
    r = Run(f"MOV AL, 94H\n{ins} AL, 1", flags=0x0002 | cf0)
    check(f"T5-07 {ins}", r.lo("AX") == want_al and r.flag("CF") == want_cf, hex(r.lo("AX")))
r = Run("MOV AX, 0FFFFH\nMOV BX, 0002H\nADD AX, BX\nMOV DX, 0000H\nADC DX, 0000H")
check("T5-08 ADD/ADC", r.reg("AX") == 0x0001 and r.reg("DX") == 0x0001)

# ---------------------------------------------------------------- T6
r = run("D2-T6-01")
check("T6-01 Program 3.1 RESULT", r.var("RESULT") == bytes([0x36, 0x12]) and r.syms["RESULT"][0] == 4)
_, data, syms = translate(B("D2-T6-03"))
want = {"VAL1": 0, "ARR": 1, "DATA1": 4, "NUMS": 6, "BIG": 9, "MSG": 0x0D}
check("T6-03 offsets", all(syms[k][0] == v for k, v in want.items()), syms)
check("T6-03 bytes", data == bytes([0x25, 0x0A, 0x14, 0x1E, 0x34, 0x12, 0, 0, 0, 0x78, 0x56, 0x34, 0x12, 0x48, 0x49]))
check("T6-03 size", len(data) == 15)
_, d1, _ = translate("DATA SEGMENT\nNUMS DB 10 DUP(0)\nDATA ENDS")
_, d2, _ = translate("DATA SEGMENT\nLIST DW 10 DUP(5)\nDATA ENDS")
check("T6-05 DUP sizes", len(d1) == 10 and len(d2) == 20)

# ---------------------------------------------------------------- T7
r = run("D2-T7-01")
check("T7-01 +ve/-ve", r.var("PCNT") == b"\x03" and r.var("NCNT") == b"\x07" and r.syms["PCNT"][0] == 0x0A
      and r.lo("BX") == 3 and r.lo("DX") == 7 and r.reg("CX") == 0)
r = run("D2-T7-02", mem={0x20500: [0x35], 0x20600: [0x24]})
check("T7-02 Nov A6", r.mem(0x20700) == b"\x59")
r = run("D2-T7-03", mem={0x20500: [0x34, 0x12], 0x20600: [0x35]})
check("T7-03 SPL Q18", r.reg("BX") == 0x1234 == r.reg("CX") and r.mem(0x20700) == b"\x3A")
r = run("D2-T7-04", mem={0x20500: [0x34, 0x12], 0x30600: [0x02, 0x00]})
check("T7-04 Ex 3.3", r.mem(0x50700, 2) == bytes([0x36, 0x12]))
r = run("D2-T7-05", 0)
check("T7-05a 8-bit add carry", r.var("SUM") == bytes([0x1A, 0x01]) and r.syms["SUM"][0] == 2)
r = run("D2-T7-05", 1)
check("T7-05b 16-bit add carry", r.var("RES") == bytes([1, 0]) and r.var("CARRY") == bytes([1, 0]))
r = Run("MOV AX, 5000H\nMOV BX, 2000H\nSUB AX, BX")
check("T7-05 note SUB 5000-2000", r.reg("AX") == 0x3000)
r = run("D2-T7-06", 0)
check("T7-06a MUL", r.var("PROD") == bytes([0xE8, 0x03]) and r.flag("CF") == 1 and r.flag("OF") == 1)
r = run("D2-T7-06", 1)
check("T7-06b DIV", r.var("QUO") == b"\x04" and r.var("REMD") == b"\x02")
src = bytes(range(0x41, 0x51))
r = run("D2-T7-07", mem={0x70200: src})
check("T7-07 block move", r.mem(0x70300, 16) == src and r.mem(0x70200, 16) == src and r.reg("CX") == 0
      and r.reg("SI") == 0x210 and r.reg("DI") == 0x310)
b1, b2 = bytes(range(0x10, 0x1A)), bytes(range(0x20, 0x2A))
r = run("D2-T7-08", mem={0x21200: b1, 0x21220: b2})
check("T7-08 block exchange", r.mem(0x21200, 10) == b2 and r.mem(0x21220, 10) == b1)
r = run("D2-T7-09")
check("T7-09 smallest", r.var("SMALLEST") == b"\x20" and r.syms["SMALLEST"][0] == 0x0A)
r = run("D2-T7-10")
check("T7-10 largest", r.var("LARGEST") == b"\xC3")
src11 = B("D2-T7-11"); RUN_BLOCKS.add(("D2-T7-11", 0))
for ch, want in [("'A'", 0x61), ("'Z'", 0x7A), ("'a'", 0x41)]:
    r = Run(src11.replace("CHAR   DB 'A'", f"CHAR   DB {ch}"))
    check(f"T7-11 case {ch}", r.var("RES") == bytes([want]))
r = run("D2-T7-12")
check("T7-12 gray B6", r.var("GRAY") == b"\xED")
src13 = B("D2-T7-13"); RUN_BLOCKS.add(("D2-T7-13", 0))
for n in (49, 16, 25, 64, 81):
    r = Run(src13.replace("NUM    DB 49", f"NUM    DB {n}"))
    check(f"T7-13 sqrt {n}", r.var("ROOT")[0] ** 2 == n)
r = run("D2-T7-14")
check("T7-14 count e", r.var("COUNT") == b"\x03")
src15 = B("D2-T7-15"); RUN_BLOCKS.add(("D2-T7-15", 0))
r = Run(src15)
check("T7-15 FFFF->BCD", r.var("BCD", 5) == bytes([6, 5, 5, 3, 5]))
r = Run(src15.replace("BIN    DW 0FFFFH", "BIN    DW 04D2H"))
check("T7-15 04D2->BCD", r.var("BCD", 4) == bytes([1, 2, 3, 4]))

# ---------------------------------------------------------------- T8
r = run("D2-T8-01")
check("T8-01 Nov C2 RESULT", r.var("RESULT") == b"\x06" and r.lo("AX") == 6 and r.lo("BX") == 0x0D and r.lo("CX") == 0)
r = run("D2-T8-02")
check("T8-02 smallest trace", r.mem(DSEG * 16 + 0x0A) == b"\x20" and r.lo("AX") == 0x20 and r.reg("CX") == 0
      and r.reg("SI") == 0x0A)
r = run("D2-T8-03", regs={"CX": 0})
check("T8-03 register trace", r.reg("AX") == 0x0033 and r.reg("BX") == 0x1205 and r.lo("CX") == 0x0A
      and r.reg("DX") == 0x0001 and r.flag("CF") == 0)
r = Run(B("D2-T8-01").replace("NUM EQU 36", "NUM EQU 64"))
check("T8-04 NUM=64", r.var("RESULT") == b"\x08" and r.lo("CX") == 0 and r.lo("BX") == 0x11)

# ---------------------------------------------------------------- coverage: every asm block was run
missing = [(q, i) for q, n in asm_ids.items() for i in range(n) if (q, i) not in RUN_BLOCKS]
check("coverage: every ```asm block executed", not missing, missing)

print("\nALL D2-B CHECKS PASSED" if not FAIL else f"\n{len(FAIL)} FAILED: {FAIL}")
sys.exit(1 if FAIL else 0)
