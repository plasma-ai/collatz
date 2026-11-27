"""Check signed inverse transport and six returning half-target words.

From repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L11064_signed_inverse_macro_targets/evidence/main.py

Inputs: assets/targets.json and L11060's literal template. Standard-library
exact arithmetic; a few seconds; no output files. Checks finite certificates,
ordinary local blocks and rational seams. The proof supplies arbitrary pattern
concatenation; no ordinary cyclic source or independent review is inferred.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)
GSTAR = 1004872583


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def rho(word, forcing=None):
    forcing = [1]*len(word) if forcing is None else forcing
    num, clock = 0, 0
    for e, f in zip(word, forcing, strict=True):
        num, clock = 3*num+f*2**clock, clock+e
    return num


def follow(start, word):
    cur = F(start)
    for e in word:
        val = 3*cur+1
        need(val > 0 and val.denominator % 2 == 1, 'positive odd-denominator target')
        need((val.numerator & -val.numerator).bit_length()-1 == e, 'exact target valuation')
        cur = val/2**e
    return cur


def local(l):
    n, b = 21+l, 36+l
    forcing = 16*3**l-81*2**l
    mod = 2**b
    Z = -forcing*pow(3**n, -1, mod) % mod
    Z += mod*((184-Z)*pow(mod, -1, 251) % 251)
    if Z == 0:
        Z += 251*mod
    ZZ = F(3**n*Z+forcing, mod)
    need(Z > 0 and ZZ > 0 and ZZ.denominator == 1, 'positive ordinary signed inverse transport')
    need(Z % 251 == int(ZZ) % 251 == 184, 'same inverse residue at both boundaries')
    N, NN = F(3**21*Z+16, 251), F(3**21*ZZ+16, 251)
    need(N.denominator == NN.denominator == 1 and N > 0 and NN > 0, 'ordinary N reconstruction')
    need(2**b*NN == 3**n*N+2**l*GSTAR, 'original source equation')
    need(int(N) % 2**(l+1) == 2**l, 'exact forward boundary valuation')
    need((251*int(N)-16) % 3**21 == 0, 'inverse lattice at the same boundary')
    return Z, ZZ


def constants():
    template = json.loads((HERE.parent.parent/'L11060_anticycle_conductor_resonance/evidence/assets/template.json').read_text())
    alpha, states = template['alpha'], template['states']
    Q = rho(alpha, [1+2**abs(h) for h, _ in states[:-1]])
    need(len(alpha) == 21 and sum(alpha) == 36, 'literal template totals')
    need(Q == 560836332719 and Q+5*(2**36-3**21) == 848*GSTAR, 'source constant')
    need(251*GSTAR == 2**40-3**25, 'inverse congruence constant')
    need(-16*pow(3, -21, 251) % 251 == 184, 'ordinary inverse residue')
    y, x = 2*pow(3, -1, 53) % 53, pow(2, 36, 53)*pow(3, -21, 53) % 53
    need(pow(y, 13, 53) == 1 and all(pow(y, k, 53) != 1 for k in range(1, 13)), 'fixed-edge order modulo 53')
    need(pow(x, 13, 53) == 23 and pow(23, 2, 53) == 52 and pow(23, 4, 53) == 1, 'odd J excludes 53 from D')
    for l in range(21):
        local(l)
        forcing = 16*3**l-81*2**l
        need((forcing > 0)-(forcing < 0) == (l > 4)-(l < 4), 'forcing changes sign at four')
    need(F(251*F(16, 251)-16, 3**21) == 0 and 0 % 251 != 184, 'forcing-251 control fails residue')
    low, high = [1, 1, 1, 1, 12, 1], [4, 1, 6, 2, 1, 3]
    need(len(low) == len(high) == 6 and sum(low) == sum(high) == 17
         and rho(low)-rho(high) == 6*3**6, 'six-step merger identity')
    need(follow(1887, low) == follow(1893, high), 'ordinary starts merge with exact valuations')


def table(data):
    H = data['H']
    need(H == 200053244096182 and H > 0 and H % 2 == 0 and (184*H+171) % 251 == 0, 'paid positive coefficient')
    need(data['Z_residue'] == 184 and data['modulus'] == 251, 'declared inverse lattice')
    need(data['states'] == [27781, 29287, 194947, 109105], 'declared states')
    expected = {(5, 27781): 27781, (4, 27781): 29287, (5, 29287): 27781,
                (0, 29287): 194947, (5, 194947): 109105, (5, 109105): 27781}
    rows = {}
    for row in data['transitions']:
        l, Y, YY, word = (row[k] for k in ('fixed_edges', 'source_state', 'target_state', 'word'))
        need((l, Y) not in rows and expected.get((l, Y)) == YY, 'specified unique transition')
        need(len(word) == 21+l and sum(word) == 36+l and min(word) > 0, 'positive word with exact totals')
        need(Y > 0 and YY > 0 and Y % 502 == YY % 502 == 171, 'positive odd boundary residues')
        R = rho(word)
        need(R == row['rho'] and 251*R == H*(16*3**l-81*2**l)+2**(36+l)*YY-3**(21+l)*Y, 'exact target identity')
        Z, ZZ = local(l)
        z, zz = F(H*Z+Y, 251), F(H*ZZ+YY, 251)
        need(z.denominator == zz.denominator == 1 and int(z) % 2 == int(zz) % 2 == 1, 'ordinary target boundaries')
        need(follow(z, word) == zz, 'ordinary local target transport')
        rows[l, Y] = row
    need(set(rows) == set(expected), 'complete six-word certificate')
    need(data['macros'] == [[5], [4, 5], [4, 0, 5, 5]], 'three declared returning patterns')
    for macro, totals in zip(data['macros'], [(26, 41), (51, 81), (98, 158)], strict=True):
        Y, word = 27781, []
        for l in macro:
            row = rows[l, Y]
            Y = row['target_state']
            word.extend(row['word'])
        need(Y == 27781 and (len(word), sum(word)) == totals, 'returning pattern and its totals')
    return rows


def cycle(order, data, rows):
    ls = [l for index in order for l in data['macros'][index]]
    t, a = 21*len(ls)+sum(ls), 36*len(ls)+sum(ls)
    need(len(ls) % 2 == 1 and 3**t < 2**a < 4**t, 'rational control in half domain')
    P, C, clock = 1, 0, 0
    for l in ls:
        P, C, clock = 3**(21+l)*P, 3**(21+l)*C+2**clock*(16*3**l-81*2**l), clock+36+l
    Z = F(C, 2**a-P)
    Y, current, word = 27781, Z, []
    start = F(data['H']*Z+Y, 251)
    target = start
    for l in ls:
        row = rows[l, Y]
        target = follow(target, row['word'])
        current = (3**(21+l)*current+16*3**l-81*2**l)/2**(36+l)
        Y = row['target_state']
        need(target == F(data['H']*current+Y, 251), 'same-source affine rational boundary')
        word.extend(row['word'])
    need(current == Z and Y == 27781 and target == start, 'complete source and target seams')
    need(len(word) == t and sum(word) == a and start == F(rho(word), 2**a-3**t), 'closed positive half word')
    need(F(3**21*Z+16, 251).denominator != 1, 'closed control does not give an ordinary source')


def native_controls():
    for mul, forcing, orbit in [(3, -1, [5, 7]), (3, -1, [17, 25, 37, 55, 41, 61, 91]),
                                (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27]), (3, 1, [-5, -7])]:
        for cur, nxt in zip(orbit, orbit[1:]+orbit[:1], strict=True):
            val = mul*cur+forcing
            e = (abs(val) & -abs(val)).bit_length()-1
            need(e >= 1 and val//2**e == nxt, 'native cycle retained')


def main():
    evidence_parser(__doc__).parse_args()
    constants()
    data = json.loads((HERE/'assets/targets.json').read_text())
    rows = table(data)
    for order in ([0, 1, 1], [0, 2], [0, 1, 2], [2, 0, 1], [0, 1, 2, 1, 2]):
        cycle(order, data, rows)
    native_controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
