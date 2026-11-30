"""Checks every number in cs-chat-v1.md. Circuits are solved from their netlists by MNA
(KCL at every node); time answers are compared with the s-domain solve of the same circuit."""
import numpy as np, cmath, math
from math import factorial as F
n_ok = 0; bad = []
def ck(name, got, want, tol=2e-3):
    global n_ok
    g = np.atleast_1d(np.array(got, dtype=complex)).ravel(); w = np.atleast_1d(np.array(want, dtype=complex)).ravel()
    ok = len(g) == len(w) and all(abs(a-b) <= tol*abs(b) if abs(b) > 0 else abs(a) < 1e-9 for a, b in zip(g, w))
    if ok: n_ok += 1
    else: bad.append(name); print("FAIL", name, g, w)
def P(m, d): return cmath.rect(m, math.radians(d))
# expr: number, or (const,{node:coef}) ; Z(a,b,z) ; I(a,b,e): e flows a->b through the source ; V(a,b,e): va-vb=e
def solve(els):
    nodes = sorted({x for e in els for x in e[1:3]}-{0}, key=str); ix = {k: i for i, k in enumerate(nodes)}
    nv = [e for e in els if e[0] == 'V']; N = len(nodes)
    A = np.zeros((N+len(nv),)*2, complex); b = np.zeros(N+len(nv), complex)
    ex = lambda e: e if isinstance(e, tuple) else (e, {})
    k = N
    for t, a, c, v in els:
        if t == 'Z':
            for p, s in ((a, 1), (c, -1)):
                if p != 0:
                    if a != 0: A[ix[p], ix[a]] += s/v
                    if c != 0: A[ix[p], ix[c]] -= s/v
        elif t == 'I':
            c0, d = ex(v)
            for p, s in ((a, 1), (c, -1)):
                if p != 0:
                    b[ix[p]] -= s*c0
                    for q, w in d.items():
                        if q != 0: A[ix[p], ix[q]] += s*w
        else:
            c0, d = ex(v)
            if a != 0: A[ix[a], k] += 1; A[k, ix[a]] += 1
            if c != 0: A[ix[c], k] -= 1; A[k, ix[c]] -= 1
            for q, w in d.items():
                if q != 0: A[k, ix[q]] -= w
            b[k] = c0; k += 1
    x = np.linalg.solve(A, b); r = {m: x[i] for m, i in ix.items()}; r[0] = 0
    for j in range(len(nv)): r['iV%d' % j] = x[N+j]   # current a->b through V source
    return r
def Zp(els, p1, p2):
    Z = np.zeros((2, 2), complex)
    for j, p in enumerate((p1, p2)):
        r = solve(els+[('I', 0, p, 1.0)]); Z[0, j] = r[p1]; Z[1, j] = r[p2]
    return Z
def conv(Z):
    d = np.linalg.det(Z); z11, z12, z21, z22 = Z.ravel()
    return dict(Y=np.linalg.inv(Z), T=np.array([[z11/z21, d/z21], [1/z21, z22/z21]]), h=np.array([[d/z22, z12/z22], [-z21/z22, 1/z22]]))
def Lt(terms, s): return sum(c*F(n)/(s-p)**(n+1) for c, n, p in terms)
def cosT(A, al, w, deg):  # A e^{-al t}cos(wt+deg)
    z = P(1, deg)*A/2; return [(z, 0, -al+1j*w), (z.conjugate(), 0, -al-1j*w)]
def sinT(A, al, w, deg): return cosT(A, al, w, deg-90)
SS = [0.7+0.3j, 1.9, 4+2j]
def tck(name, Fs, terms, tol=2e-3, sc=1):
    for s in SS: ck(name, Fs(s*sc), Lt(terms, s*sc), tol)

# trunk / basics
ck('VDR', [15*3/9, 15*6/9], [5, 10])
r = solve([('I', 0, 1, 12.), ('Z', 1, 0, 3.), ('Z', 1, 0, 6.), ('Z', 1, 0, 4.)]); ck('CDR', [r[1]/3, r[1]/6, r[1]/4], [16/3, 8/3, 4])
def lad(v):
    x = v[-1]
    for i in range(len(v)-2, -1, -1): x = v[i]+x if i % 2 else v[i]*x/(v[i]+x)
    return x
pr = [p for p in range(3, 200) if all(p % q for q in range(2, p))]
ck('ladder', lad(pr[:41]), 2.318, 5e-4)
r = solve([('V', 1, 0, 12.), ('Z', 1, 2, 2.), ('Z', 2, 3, 4.), ('V', 3, 0, 4.)]); ck('kvl loop', (r[1]-r[2])/2, 4/3)

# Thevenin class p.11 (mA, kOhm)
def th(load=None, short=False):
    e = [('V', 1, 0, 10.), ('Z', 1, 'A', 2.), ('Z', 'A', 'M', 2.), ('V', 'M', 0, (0, {1: 1.0, 'A': -1.0})), ('Z', 'A', 'B', 2.)]
    if load: e.append(('Z', 'B', 0, load))
    if short: e.append(('V', 'B', 0, 0.))
    return solve(e)
Voc = th()['B']; Isc = th(short=True)['iV2']; ck('p11', [Voc, Isc, Voc/Isc, th(load=1.)['B']], [20/3, 2.5, 8/3, 20/11])
Pm = max(abs(th(load=R)['B'])**2/R for R in np.linspace(.5, 8, 3001)); ck('p11 mpt sweep', [Pm, (20/3)**2/(4*8/3)], [4.1667, 4.1667])
def pp49(short):
    e = [('V', 1, 0, 6.), ('Z', 1, 'M', 5.), ('Z', 'M', 'a', 3.), ('Z', 'a', 0, 4.), ('I', 0, 'M', (0, {'M': .5, 'a': -.5}))]
    if short: e.append(('V', 'a', 0, 0.))
    return solve(e)
v = pp49(0)['a']; i = pp49(1)['iV1']; ck('PP4.9', [v, i, v/i, v*v/4/(v/i)], [16/3, 12, 4/9, 16])
def pp412(short):
    e = [('I', 0, 'L', 10.), ('Z', 'L', 0, 6.), ('V', 'L', 'a', (0, {'a': 2.})), ('Z', 'a', 0, 2.)]
    if short: e.append(('V', 'a', 0, 0.))
    return solve(e)
v = pp412(0)['a']; i = pp412(1)['iV1']; ck('PP4.12', [v, i], [10, 10])
def pp48(l=None):
    return solve([('V', 1, 0, 12.), ('Z', 1, 2, 6.), ('I', 0, 2, 2.), ('Z', 2, 3, 6.), ('Z', 3, 0, 4.)]+([('Z', 3, 0, l)] if l else []))
ck('PP4.8', [pp48()[3], pp48(1.)[3]], [6, 1.5])
ck('mpt', [10**2/(4*10), 100/20], [2.5, 5])
r = solve([('I', 0, 'a', 1.), ('Z', 'a', 0, 15.), ('V', 'q', 'a', (0, {'w': 4.})), ('Z', 'q', 'w', 10.), ('Z', 'w', 0, 5.)]); ck('PP4.10', r['a'], -7.5)

# first-order / Laplace
tck('E7.12', lambda s: (10/s+5/3)/(5+s/3), [(2, 0, 0), (3, 0, -15)])
tck('PP7.12', lambda s: (60/s+1.5*6)/(15+1.5*s), [(4, 0, 0), (2, 0, -10)])
tck('E7.17', lambda s: (12/s)/(6+3*s), [(2, 0, 0), (-2, 0, -2)])
tck('WBUT8c', lambda s: (50/s+.5)/(10+.5*s), [(5, 0, 0), (-4, 0, -20)])
tck('WBUT4', lambda s: (10/s)/(20+1e5/s), [(.5, 0, -5000)], sc=1000)
tck('RL 10V', lambda s: (10/s)/(1000+.001*s), [(.01, 0, 0), (-.01, 0, -1e6)], sc=1e5)
tck('RC 4V', lambda s: (10/s-4/s)/(1000+1e6/s), [(.006, 0, -1000)], sc=1000)
tck('RL dec', lambda s: (.001*.01)/(1000+.001*s), [(.01, 0, -1e6)], sc=1e5)
tck('PP7.17', lambda s: solve([('V', 1, 0, 12/s), ('Z', 1, 2, 3.), ('Z', 2, 0, 6.), ('Z', 2, 0, 2/s)])[2], [(8, 0, 0), (-8, 0, -1)])
def e164(s, L=False):
    r = solve([('V', 1, 0, 10/s), ('Z', 1, 2, 10/3), ('Z', 2, 0, 5*s), ('I', 2, 0, -1/s), ('Z', 2, 0, 10/s), ('I', 0, 2, .5)])
    return r[2]/(5*s)-1/s if L else r[2]
tck('E16.4', e164, [(35, 0, -1), (-30, 0, -2)]); tck('PP16.4', lambda s: e164(s, 1), [(3, 0, 0), (-7, 0, -1), (3, 0, -2)])
tck('E16.1', lambda s: solve([('V', 1, 0, 1/s), ('Z', 1, 2, 1.), ('Z', 2, 0, 3/s), ('Z', 2, 3, 5.), ('Z', 3, 0, s)])[3], sinT(3/math.sqrt(2), 4, math.sqrt(2), 0))
tck('PP16.1', lambda s: solve([('I', 0, 1, 10/s), ('Z', 1, 0, 4/s), ('Z', 1, 2, s), ('Z', 2, 0, 4.)])[2], [(40, 0, 0), (-40, 0, -2), (-80, 1, -2)])
tck('E16.2', lambda s: solve([('V', 1, 0, 10/(s+1)), ('Z', 1, 2, 10.), ('Z', 2, 0, 10.), ('Z', 2, 0, 10/s), ('I', 0, 2, 2.5)])[2], [(10, 0, -1), (15, 0, -2)])
tck('PP16.2', lambda s: solve([('V', 1, 0, 75/(s+2)), ('Z', 1, 2, 1.), ('Z', 2, 0, 2*s), ('Z', 2, 0, 2.)])[2], [(60, 0, -2), (-10, 0, -1/3)])
def pp166(s): return solve([('V', 1, 0, 30/s), ('Z', 1, 2, 1.), ('Z', 2, 0, 2.), ('Z', 2, 3, 1/s), ('V', 3, 0, (0, {1: 4., 2: -4.}))])[2]
tck('PP16.6', pp166, [(20, 0, 0), (4, 0, -.3)])
# CCVS 2ix in series with 5 ohm: node 1 is the top; ix=(v1-v3)/(2s)
tck('E16.6', lambda s: solve([('I', 0, 1, 10/s), ('V', 1, 2, (0, {1: 1/s, 3: -1/s})), ('Z', 2, 0, 5.), ('Z', 1, 3, 2*s), ('Z', 3, 0, 5.)])[3], [(31.25, 0, 0), (-31.25, 0, -4)])

# two-port
Z = Zp([('Z', 1, 'm', 2.), ('Z', 'm', 0, 4.), ('Z', 'm', 2, 6.)], 1, 2); c = conv(Z)
ck('T z', Z, [[6, 4], [4, 10]]); ck('T y', c['Y'], [[10/44, -4/44], [-4/44, 6/44]]); ck('T abcd', c['T'], [[1.5, 11], [.25, 2.5]]); ck('T h', c['h'], [[4.4, .4], [-.4, .1]])
Z = Zp([('Z', 1, 'm', 20.), ('Z', 'm', 0, 40.), ('Z', 'm', 2, 30.)], 1, 2); ck('E19.1', Z, [[60, 40], [40, 70]])
Z = Zp([('Z', 1, 0, 2.), ('Z', 1, 2, 20.), ('Z', 2, 0, 2.)], 1, 2); c = conv(Z); ck('WBUT9b', c['T'], [[11, 20], [6, 11]]); ck('WBUT9b y', c['Y'], [[.55, -.05], [-.05, .55]])
Z = Zp([('Z', 1, 0, 2.), ('Z', 1, 'x', 1.), ('V', 'x', 2, (0, {1: 3.})), ('Z', 2, 0, 1.)], 1, 2); ck('WBUT3', Z, [[-2, -1], [2, 1.5]])
Z = Zp([('Z', 1, 0, 2.), ('Z', 1, 2, 3.), ('Z', 2, 0, 5.)], 1, 2); ck('PP19.5 h', conv(Z)['h'], [[1.2, .4], [-.4, .4]])
Z = Zp([('Z', 1, 'm', 2.), ('Z', 'm', 0, 6.), ('Z', 'm', 2, 3.)], 1, 2); ck('E19.5 h', conv(Z)['h'], [[4, 2/3], [-2/3, 1/9]])
Z = Zp([('Z', 1, 'm', 8.), ('Z', 'm', 0, 2.), ('Z', 'm', 2, 4.), ('I', 'm', 2, (0, {1: 2/8, 'm': -2/8}))], 1, 2); ck('E19.4', conv(Z)['Y'], [[.15, -.05], [-.25, .25]])
Z = Zp([('Z', 1, 'm', 10.), ('Z', 'm', 0, 20.), ('V', 'm', 2, (0, {1: .3, 'm': -.3}))], 1, 2); ck('E19.8', conv(Z)['T'], [[30/17, 260/17], [1/17, 20/17]])
Z = Zp([('Z', 1, 'a', 1.), ('Z', 'a', 0, 2.), ('Z', 'a', 'b', 2.), ('Z', 'b', 0, 2.), ('Z', 'b', 2, 1.)], 1, 2); ck('C7.2a', Z, [[7/3, 2/3], [2/3, 7/3]])
Z = Zp([('Z', 1, 'a', 2.), ('Z', 'a', 0, 4.), ('Z', 'a', 2, 2.), ('Z', 2, 0, 1.)], 1, 2); ck('C7.2b', Z, [[26/7, 4/7], [4/7, 6/7]])
x = np.linalg.solve(np.array([[40, 20j], [30j, 60]]), [100, 0]); ck('E19.2', x, [2, -1j])
x = np.linalg.solve(np.array([[8, -4j], [-4j, 8]]), [P(2, 30), 0]); ck('PP19.2', x, [P(.2, 30), P(.1, 120)])
Vo = 50/(4+10*.1); Zt = (20+10*2)/(4+10*.1); ck('E19.9', [Vo, Zt, Vo**2/4/Zt], [10, 8, 3.125])
A = np.array([[1, 0, -5, 10], [0, 1, -.4, 1], [1, 2, 0, 0], [0, 0, 1, 10]], float); x = np.linalg.solve(A, [0, 0, 14, 0]); ck('PP19.9', x[[1, 3]], [1, -.2])
h = [2e3, 1e-4, 100, 1e-5]; ck('PP19.6', h[0]-h[1]*h[2]/(h[3]+1/5e4), 1666.7)
ck('E19.12', 1/(27*2.5/18-.9), .3509)
ck('E19.14', np.array([[5, 44], [1, 9]])@np.array([[1, 6], [.5, 4]]), [[27, 206], [5.5, 42]])
def Ts(z): return np.array([[1, z], [0, 1]], complex)
def Tp(z): return np.array([[1, 0], [1/z, 1]], complex)
ck('E19.14 ladder', Ts(4)@Tp(1)@Ts(8)@Tp(2)@Ts(6), [[27, 206], [5.5, 42]])
ck('PP19.14', Tp(20)@Ts(30)@Tp(50)@Ts(40)@Tp(20)@Ts(60), [[6.3, 472], [.425, 32]])
ck('E19.13', np.array([[2+4j, -4j], [-4j, 3+4j]])+np.array([[4-2j, -4], [-4, 4-6j]]), [[6+2j, -4-4j], [-4-4j, 7-2j]])
y1 = np.array([[2.5, -1], [-1, 1.5]])/11; y2 = np.array([[3, -1], [-1, 5/3]])/4; ck('C7.14', y1+y2, [[43/44, -15/44], [-15/44, 73/132]])
ck('C7.14 recip', [1.5*2.5-11*.25, 5/3*3-4], [1, 1])
ck('C7.15', np.array([[3, 1], [1, 3]])*2, [[6, 2], [2, 6]])
ck('mcq Y22', np.linalg.inv([[.9, .2], [.2, .6]])[1, 1], 1.8)

# RLC
def Vc(R, L, C, V, i0=0, v0=0): return lambda s: v0/s+((V/s-v0/s+L*i0)/(R+s*L+1/(s*C)))/(s*C)
tck('over', Vc(2500, 1, 1e-6, 10), [(10, 0, 0), (-40/3, 0, -500), (10/3, 0, -2000)], sc=500)
tck('crit', Vc(2000, 1, 1e-6, 10), [(10, 0, 0), (-10, 0, -1000), (-1e4, 1, -1000)], sc=500)
tck('under', Vc(1200, 1, 1e-6, 10), [(10, 0, 0)]+cosT(-10, 600, 800, 0)+sinT(-7.5, 600, 800, 0), sc=500)
tck('undamped', Vc(0, 1, 1e-6, 10), [(10, 0, 0)]+cosT(-10, 0, 1000, 0), sc=500)
tck('under i', lambda s: (10/s)/(1200+s+1e6/s), sinT(.0125, 600, 800, 0), sc=500)
tck('E8.7a', Vc(5, 1, .25, 24, 4, 4), [(24, 0, 0), (-64/3, 0, -1), (4/3, 0, -4)])
tck('E8.7b', Vc(4, 1, .25, 24, 4.8, 4.8), [(24, 0, 0), (-19.2, 0, -2), (-19.2, 1, -2)])
wd = math.sqrt(3.75); tck('E8.7c', Vc(1, 1, .25, 24, 12, 12), [(24, 0, 0)]+cosT(-12, .5, wd, 0)+sinT(21.69, .5, wd, 0))
tck('E8.4', lambda s: (0.5*1+6/s)/(9+.5*s+50/s), cosT(1, 9, math.sqrt(19), 0)+sinT(.6882, 9, math.sqrt(19), 0))
tck('PP8.5', lambda s: (-.05/s)/(1/2+1/(.4*s)+.025*s), [(-2, 1, -10)])
tck('PP8.6', lambda s: (-4.5/s)/(1/20+1/(10*s)+.004*s), [(150, 0, -10), (-150, 0, -2.5)])
ck('PP8.3', [10/10, 1/math.sqrt(.01), math.sqrt(99)], [1, 10, 9.95])
ck('E8.3', [-5+math.sqrt(24), -5-math.sqrt(24)], [-.101, -9.899])
ck('chk RLC', [1/math.sqrt(1e-8), 2*math.sqrt(1e-2/1e-6)], [1e4, 200]); ck('peak', 10*(1+math.exp(-600*math.pi/800)), 10.95, 1e-3)

# nodal / mesh
r = solve([('I', 0, 1, 3.), ('Z', 1, 3, 4.), ('Z', 1, 2, 2.), ('Z', 2, 0, 4.), ('Z', 2, 3, 8.), ('I', 3, 0, (0, {1: 1., 2: -1.}))]); ck('E3.2', [r[1], r[2], r[3]], [4.8, 2.4, -2.4])
r = solve([('I', 0, 1, 4.), ('Z', 1, 3, 2.), ('Z', 1, 2, 3.), ('Z', 2, 0, 4.), ('I', 3, 2, (0, {2: 1.})), ('Z', 3, 0, 6.)]); ck('PP3.2', [r[1], r[2], r[3]], [32, -25.6, 62.4])
r = solve([('I', 0, 1, 2.), ('Z', 1, 0, 2.), ('Z', 1, 2, 10.), ('V', 2, 1, 2.), ('Z', 2, 0, 4.), ('I', 2, 0, 7.)]); ck('E3.3', [r[1], r[2]], [-22/3, -16/3])
r = solve([('I', 0, 1, 3.), ('Z', 1, 0, 2.), ('Z', 1, 2, 6.), ('Z', 2, 0, 7.), ('I', 2, 0, 12.)]); ck('PP3.1', [r[1], r[2]], [-6, -42])
r = solve([('V', 1, 0, 24.), ('Z', 1, 'x', 10.), ('Z', 'x', 0, 12.), ('Z', 'x', 3, 4.), ('Z', 1, 3, 24.), ('V', 3, 0, (0, {1: .4, 'x': -.4}))]); ck('E3.6', (r[1]-r['x'])/10, 1.5)
x = np.linalg.solve(np.array([[11, -5, -6], [-5, 19, -2], [-1, -1, 2]], float), [12, 0, 0]); ck('E3.6 mesh', x, [2.25, .75, 1.5])
x = np.linalg.solve([[6, 14], [-1, 1]], [20, 6]); ck('supermesh', x, [-3.2, 2.8])
r = solve([('V', 1, 0, 10.), ('Z', 1, 2, 2.), ('Z', 2, 0, 4.), ('Z', 2, 3, 2.), ('V', 3, 0, 4.)]); ck('mesh2', [r[2], (10-r[2])/2, (r[2]-4)/2], [5.6, 2.2, .8])
x = np.linalg.solve([[18, -12], [-12, 24]], [45, -30]); ck('PP3.5', x, [2.5, 0])

# AC power
pw = lambda V, I: V*np.conj(I)
ck('E11.1', [600*math.cos(math.radians(55))], [344.2])
ck('E11.2', [.5*120*abs(120/(30-70j))*math.cos(math.atan2(70, 30))], [37.24])
ck('E11.3', [abs(P(5, 30)/(4-2j)), .5*5*1.118*math.cos(math.radians(26.565))], [1.118, 2.5])
I1 = P(120, 10)/P(60, -30); I2 = P(120, 10)/P(40, 45); S1 = pw(P(120, 10), I1); S2 = pw(P(120, 10), I2)
ck('E11.14', [I1, I2, S1, S2, S1+S2, abs(S1+S2), (S1+S2).real/abs(S1+S2)], [P(2, 40), P(3, -35), 207.85-120j, 254.6+254.6j, 462.4+134.6j, 481.6, .96])
Qc = 4000*(math.tan(math.acos(.8))-math.tan(math.acos(.95))); ck('E11.15', [Qc, Qc/(2*math.pi*60*120**2)], [1685.6, 310.5e-6])
Q = -2*math.tan(math.acos(.75))+4*math.tan(math.acos(.95)); ck('PP11.14', [Q, 6/math.hypot(6, Q)], [-.4495, .9972])
ck('E11.12', [12000*.856, 12000*math.sin(math.acos(.856)), math.degrees(math.acos(.856))], [10272, 6204, 31.13], 3e-3)
I = 220/(19-8j); ck('E11.13', [I, 220*np.conj(I), abs(I)**2*(4+2j), abs(I)**2*(15-10j)], [P(10.67, 22.83), 2163.5-910.8j, 455.4+227.7j, 1708-1139j], 3e-3)
ck('PP11.12', [math.cos(math.radians(75)), 100/math.sin(math.radians(75)), math.sqrt(103.53e3*250)], [.2588, 103.53, 5087])

# resonance
ck('E14.7', [1/math.sqrt(1e-3*.4e-6), 2/1e-3, 25, math.sqrt(1e6+2.5e9)-1e3, math.sqrt(1e6+2.5e9)+1e3, 10], [50e3, 2000, 25, 49.01e3, 51.01e3, 10], 1e-3)
ck('E14.7 VL', [10*50e3*1e-3], [500])
C = 1/(8000**2*25e-3); ck('PP14.7', [50*4/25e-3, C, 4/25e-3, 100**2/8, 100**2/16], [8000, .625e-6, 160, 1250, 625])
ck('E14.8', [1/math.sqrt(.2e-3*8e-6), 8e3/(25e3*.2e-3), 25e3/1600, 100/16e3, 100/32e3], [25e3, 1600, 15.625, 6.25e-3, 3.125e-3])
ck('PP14.8', [1/math.sqrt(20e-3*5e-9), 1e5/(1e5*20e-3), 1e5/50], [1e5, 50, 2000])
w = 2.; ck('E14.9', (1j*w*.1+.1+1/(2+2j*w)).imag, 0)
w = math.sqrt(1/(10e-3*.5e-3)-1/(20*.5e-3)**2); ck('PP14.9', [w], [435.9]); ck('PP14.9 im', abs((1j*w*10e-3+1/(1/20+1j*w*.5e-3)).imag) < 1e-9, 1)

# AC theorems
Vt = P(10, 0)*(8-6j)/(12-6j); Zt = 5j+4*(8-6j)/(12-6j); ck('E11.5', [Vt, Zt, abs(Vt)**2/8/Zt.real], [P(7.454, -10.3), 2.933+4.467j, 2.368])
Vt = 10*(-1000j)/(1000-1000j); Zt = 1000*(-1000j)/(1000-1000j); ck('ac th', [Vt, Zt, abs(Vt)**2/8/Zt.real, Vt/Zt, abs(Vt)**2/4/Zt.real], [P(7.071, -45), 500-500j, 12.5e-3, .01, 25e-3])
Zt = (40-30j)*20j/(40-10j); Vt = 20j/(40-10j)*P(150, 30); R = abs(Zt); ck('E11.6', [Zt, abs(Vt), R, .5*abs(Vt/(Zt+R))**2*R], [9.412+22.35j, 72.76, 24.25, 39.29])
Zt = 1/(1/(80+60j)+1/90+1/(-30j)); Vt = P(120, 60)*Zt/(80+60j); R = abs(Zt); ck('PP11.6', [R, .5*abs(Vt/(Zt+R))**2*R], [30, 6.863])
ck('phasor sum', [P(4, 30)+P(5, -110)], [P(3.218, -56.97)])

# transfer functions
tck('PP16.7', lambda s: 2*s/(s+6)*10/(s+3), [(-20, 0, -3), (40, 0, -6)])
for s in SS:
    ck('E16.7', 10*(s+1)**2/((s+1)**2+16), 10+Lt(sinT(-40, 1, 4, 0), s)); ck('PP16.7h', 2*s/(s+6), 2-12/(s+6))
    r = solve([('I', 0, 1, 1.), ('Z', 1, 0, s+4), ('Z', 1, 2, 1/(2*s)), ('Z', 2, 0, 2.)]); ck('E16.8', r[2], 4*s*(s+4)/(2*s*s+12*s+1)); ck('PP16.8', r[1]/(s+4), (4*s+1)/(2*s*s+12*s+1))
tck('WBUT conv', lambda s: (.18/(s+.3)-.18/(s+2.1))/s, [(18/35, 0, 0), (-.6, 0, -.3), (3/35, 0, -2.1)])
tck('RC lp', lambda s: 1/s/(1+s*1e-3), [(1, 0, 0), (-1, 0, -1000)], sc=1000)
tck('RC ramp', lambda s: 1/s**2/(1+s*1e-3), [(1, 1, 0), (-1e-3, 0, 0), (1e-3, 0, -1000)], sc=1000)

# inverse Laplace
tck('E15.9', lambda s: (s*s+12)/(s*(s+2)*(s+3)), [(2, 0, 0), (-8, 0, -2), (7, 0, -3)])
tck('PP15.9', lambda s: 6*(s+2)/((s+1)*(s+3)*(s+4)), [(1, 0, -1), (3, 0, -3), (-4, 0, -4)])
tck('E15.10', lambda s: (10*s*s+4)/(s*(s+1)*(s+2)**2), [(1, 0, 0), (-14, 0, -1), (13, 0, -2), (22, 1, -2)])
tck('WBUT10a', lambda s: (s+1)/(s*(s*s+4*s+4)), [(.25, 0, 0), (-.25, 0, -2), (.5, 1, -2)])
tck('E15.11', lambda s: 20/((s+3)*(s*s+8*s+25)), [(2, 0, -3)]+cosT(-2, 4, 3, 0)+sinT(-2/3, 4, 3, 0))

# superposition
r = solve([('V', 1, 0, 10.), ('Z', 1, 2, 4.), ('Z', 2, 0, 2.), ('I', 0, 2, 2.)]); ck('sp', [r[2], r[2]/2], [6, 3])
ck('mixed', [10/(1000+1000j)], [P(7.071e-3, -45)])
# sinusoidal / impulse / ramp on RL
tck('RL sin', lambda s: (40/(s*s+16))/(s+3), [(1.6, 0, -3)]+sinT(2, 0, 4, -math.degrees(math.atan2(4, 3))))
tck('RL imp', lambda s: 1/(3+s), [(1, 0, -3)])
tck('RL ramp', lambda s: 1/s**2/(3+s), [(1/3, 1, 0), (-1/9, 0, 0), (1/9, 0, -3)])
print(n_ok, "checks passed;", len(bad), "failed", sorted(set(bad)))
