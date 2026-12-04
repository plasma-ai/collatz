"""Exact finite Markov moments for the equal-matrix collision 0110/1001.
9*n=8*y-5; source n=2 mod3, so this is a literal two-odd-edge path.
"""
import json
from pathlib import Path
from fractions import Fraction
import sympy as sp
from collections import deque
D = Path(__file__).resolve().parents[1] / 'output'
D.mkdir(exist_ok=True)
blocks = ('0110', '1001')

def step(state, w, phase=0):
    c, r = state
    z = o = p = 0
    for digit in map(int, w):
        bit = c % 2
        c = (c + 8 * digit - 9 * bit) // 2
        r = (r + bit * (1 if phase == 0 else -1)) % 3
        phase ^= 1
        if bit:
            o += 1
            p += z
        else:
            z += 1
    return ((c, r), z, o, p)
initial, zi, oi, pi = step((-5, 0), '11')
if not (initial == (-2, 0) and zi == 0 and (pi == 0)):
    raise ValueError('Exact obligation failed: initial == (-2, 0) and zi == 0 and (pi == 0)')
states = [initial]
index = {initial: 0}
for s in states:
    for w in blocks:
        ss, *_ = step(s, w)
        if ss not in index:
            index[ss] = len(states)
            states.append(ss)
k = len(states)
B = sp.zeros(3 * k)
C = sp.zeros(k)
for i, s in enumerate(states):
    for w in blocks:
        ss, z, o, p = step(s, w)
        j = index[ss]
        C[j, i] += 1
        B[j, i] += 1
        B[k + j, k + i] += 1
        B[k + j, i] += z
        B[2 * k + j, 2 * k + i] += 1
        B[2 * k + j, k + i] += o
        B[2 * k + j, i] += p
finalC = sp.zeros(1, 3 * k)
finalP = sp.zeros(1, 3 * k)
for i, s in enumerate(states):
    ss, z, o, p = step(s, '1')
    if ss == (0, 2):
        finalC[i] = 1
        finalP[2 * k + i] = 1
        finalP[k + i] = o
        finalP[i] = p
v = sp.zeros(3 * k, 1)
v[0] = 1
print('states', k, 'moment dimension', 3 * k, flush=True)
x = sp.Symbol('x')
cp = C.charpoly(x).as_expr()
print('count charpoly', sp.factor(cp), flush=True)
cpB = B.charpoly(x).as_expr()
facts = sp.factor_list(cpB)
print('moment charpoly', facts, flush=True)
a = 1
b = 1
for factor, exponent in facts[1]:
    if factor.subs(x, 2) == 0:
        a *= factor ** exponent
    else:
        b *= factor ** exponent
inv = sp.invert(b, a, x)
proj = sp.rem(sp.expand(b * inv), cpB, x)
pcoeff = sp.Poly(proj, x).all_coeffs()
E = sp.zeros(3 * k)
for c in pcoeff:
    E = E * B + c * sp.eye(3 * k)
if not (E * E == E and (B - 2 * sp.eye(3 * k)) ** 3 * E == sp.zeros(3 * k)):
    raise ValueError('Exact obligation failed: E * E == E and (B - 2 * sp.eye(3 * k)) ** 3 * E == sp.zeros(3 * k)')
vE = E * v
Cs = []
Ps = []
for t in range(3):
    Cs.append((finalC * vE)[0] / 2 ** t)
    Ps.append((finalP * vE)[0] / 2 ** t)
    vE = B * vE
T = sp.Symbol('t')
polyC = sp.interpolate(list(enumerate(Cs)), T)
polyP = sp.interpolate(list(enumerate(Ps)), T)
polyD = sp.expand(polyP - (2 * T * T + 2 * T) * polyC)
expectedC=x**3*(x-2)*(x+1)**4*(x*x-x+1)**2
expectedB=x**9*(x-2)**3*(x+1)**12*(x*x-x+1)**6
if sp.expand(cp-expectedC)!=0 or sp.expand(cpB-expectedB)!=0:
    raise ValueError('stated characteristic polynomials')
if polyC!=sp.Rational(1,9) or sp.expand(polyD-sp.Rational(1,9)+sp.Rational(11,54)*T)!=0:
    raise ValueError('stated dominant coefficients')
print('dominant C/2^t' , polyC, 'P/2^t', polyP, 'drop/2^t', polyD, flush=True)
seq = []
zv = v
for t in range(41):
    cnt = int((finalC * zv)[0])
    psum = int((finalP * zv)[0])
    delta = psum - (2 * t * t + 2 * t) * cnt
    if t in [4, 6, 8, 10, 12, 14, 16, 20, 30, 40]:
        seq.append({'t': t, 'count': cnt, 'pair_sum': psum, 'drop_sum': delta, 'mean_drop': str(Fraction(delta, cnt)) if cnt else None})
    zv = B * zv
raw = json.loads((D / 'collision_drift.json').read_text())
for row in seq:
    prior = [r for r in raw['inverse_lift_e'] if r['t'] == row['t'] and r['e'] == 2]
    if prior:
        if not (row['count'] == prior[0]['accepted'] and row['mean_drop'] == prior[0]['mean_drop']):
            raise ValueError("Exact obligation failed: row['count'] == prior[0]['accepted'] and row['mean_drop'] == prior[0]['mean_drop']")
(D / 'collision_moments.json').write_text(json.dumps({'states': states, 'count_characteristic': str(sp.factor(cp)), 'moment_characteristic': str(sp.factor(cpB)), 'dominant_count': str(polyC), 'dominant_pair_sum': str(polyP), 'dominant_drop_sum': str(polyD), 'exact_replay': seq, 'standing': 'exact finite matrix calculation, no universal collision drift claim'}, indent=2) + '\n')
print(seq, flush=True)
