"""Check the inverse-lattice reset table and its exact admission controls.

Run from repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L11063_inverse_lattice_resets/evidence/main.py

Inputs: assets/targets.json and L11060's assets/template.json. Exact standard
library arithmetic; a few seconds; no output files. Universal cyclic selection
is the owning proof's reset argument, not inferred from these finite controls.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)
GSTAR = 1004872583
A, B = 3**25, 2**40


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def numerator(word, forcing=None):
    if forcing is None:
        forcing = [1]*len(word)
    num, clock = 0, 0
    for e, f in zip(word, forcing, strict=True):
        num, clock = 3*num+f*2**clock, clock+e
    return num


def follow(start, word):
    cur = F(start)
    for e in word:
        value = 3*cur+1
        need(value > 0 and value.denominator % 2 == 1, 'positive odd-denominator phase')
        p = value.numerator
        need((p & -p).bit_length()-1 == e, 'exact target valuation')
        cur = value/2**e
    return cur


def constants():
    template_path = HERE.parent.parent/'L11060_anticycle_conductor_resonance/evidence/assets/template.json'
    template = json.loads(template_path.read_text())
    alpha, states = template['alpha'], template['states']
    Q = numerator(alpha, [1+2**abs(h) for h, _ in states[:-1]])
    need(len(alpha) == 21 and sum(alpha) == 36, 'literal template totals')
    need(Q == 560836332719 and Q+5*(2**36-3**21) == 848*GSTAR, 'literal source constant')
    need(B-A == 251*GSTAR, 'resonant constant identity')
    y = 2*pow(3, -1, 53) % 53
    x = pow(2, 36, 53)*pow(3, -21, 53) % 53
    need(pow(y, 13, 53) == 1 and all(pow(y, k, 53) != 1 for k in range(1, 13)),
         'fixed-edge order modulo 53')
    need(pow(x, 13, 53) == 23 and pow(23, 2, 53) == 52 and pow(23, 4, 53) == 1,
         'odd block count excludes 53 from D')
    need(-pow(3, -25, 251) % 251 == 231, 'ordinary inverse residue')
    need(F(251*F(16, 251)-16, 16*A) == 0 and 0 % 251 != 231,
         'forcing-251 source loses the essential residue')


def table(data):
    K = data['K']
    need(K == 33143374183477518 and K > 0 and K % 502 == 498, 'exact positive coefficient')
    need(data['states'] == [27781, 29287] and data['V_residue'] == 231
         and data['modulus'] == 251, 'declared state and lattice data')
    found = {}
    for row in data['transitions']:
        l, Y, YY, w = (row[k] for k in ['fixed_edges', 'source_state', 'target_state', 'word'])
        r, n, b = l-4, 21+l, 36+l
        expected = (57068-Y) if l == 4 else 27781
        need(l in (4, 5, 6, 7) and Y in data['states'] and YY == expected, 'swap or reset endpoint')
        need((l, Y) not in found, 'unique table entry')
        need(len(w) == n and sum(w) == b and min(w) >= 1, 'positive target word with exact totals')
        R = numerator(w)
        need(R == row['rho'] and 251*R == K*(3**r-2**r)+2**b*YY-3**n*Y,
             'exact affine numerator identity')
        # Construct a complete ordinary local source block. No cyclic source is inferred.
        mod = 2**b
        V = (-(3**r-2**r)*pow(3**n, -1, mod)) % mod
        V += mod*((231-V)*pow(mod, -1, 251) % 251)
        if V == 0:
            V += 251*mod
        VV = F(3**n*V+3**r-2**r, mod)
        need(V > 0 and VV > 0 and VV.denominator == 1 and V % 251 == int(VV) % 251 == 231,
             'ordinary inverse-coordinate local block')
        N, NN = F(16*A*V+16, 251), F(16*A*VV+16, 251)
        need(N.denominator == NN.denominator == 1 and int(N) % 16 == int(NN) % 16 == 0,
             'ordinary forward lattice')
        need(2**b*NN == 3**n*N+2**l*GSTAR, 'original N equation')
        need(int(N) % 2**(l+1) == 2**l and (251*int(N)-16) % A == 0,
             'simultaneous exact two-valuation and inverse three-lattice')
        z, zz = F(K*V+Y, 251), F(K*VV+YY, 251)
        need(z.denominator == zz.denominator == 1 and int(z) % 2 == int(zz) % 2 == 1,
             'ordinary odd target boundaries')
        need(follow(z, w) == zz, 'ordinary local target word')
        found[l, Y] = row
    need(set(found) == {(l, Y) for l in (4, 5, 6, 7) for Y in data['states']}, 'complete table')
    return found


def cycle(ls, K, rows):
    t, a = 21*len(ls)+sum(ls), 36*len(ls)+sum(ls)
    need(len(ls) % 2 == 1 and 3**t < 2**a < 4**t, 'closed control in the half domain')
    slope, offset = F(1), F(0)
    for l in ls:
        r = l-4
        lam = F(3**(25+r), 2**(40+r))
        slope, offset = lam*slope, lam*offset+F(3**r-2**r, 2**(40+r))
    V = offset/(1-slope)
    fixed = []
    for start in (27781, 29287):
        Y = start
        for l in ls:
            Y = rows[l, Y]['target_state']
        if Y == start:
            fixed.append(start)
    need(len(fixed) == 1, 'reset composite has exactly one fixed state')
    Y = fixed[0]
    z = F(K*V+Y, 251)
    curV, curz, word = V, z, []
    for l in ls:
        row = rows[l, Y]
        r = l-4
        curV = (3**(25+r)*curV+3**r-2**r)/2**(40+r)
        curz = follow(curz, row['word'])
        Y = row['target_state']
        need(curz == F(K*curV+Y, 251), 'same-source affine boundary')
        word.extend(row['word'])
    need(curV == V and curz == z and Y == fixed[0], 'complete source and target seam')
    need(len(word) == t and sum(word) == a and z == F(numerator(word), 2**a-3**t),
         'closed positive word with half totals')
    N = F(16*A*V+16, 251)
    need(N.denominator != 1, 'rational control is not an ordinary source')


def native_controls():
    for multiplier, forcing, orbit in [
        (3, -1, [5, 7]), (3, -1, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27]), (3, 1, [-5, -7]),
    ]:
        for cur, nxt in zip(orbit, orbit[1:]+orbit[:1], strict=True):
            value = multiplier*cur+forcing
            e = (abs(value) & -abs(value)).bit_length()-1
            need(e >= 1 and value//2**e == nxt, 'native cycle retained')


def main():
    evidence_parser(__doc__).parse_args()
    constants()
    data = json.loads((HERE/'assets/targets.json').read_text())
    rows = table(data)
    for order in ([4, 4, 5], [4, 4, 4, 4, 6], [4]*6+[7],
                  [4]*8+[4, 6, 6, 7, 5], [4]*8+[5, 7, 6, 6, 4]):
        cycle(order, data['K'], rows)
    native_controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
