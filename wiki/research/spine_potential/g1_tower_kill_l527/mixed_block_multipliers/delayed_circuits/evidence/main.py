"""Exact delayed circuits, head selectors, and complete factor-inverse tests.

From the repository root run:
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/evidence/main.py

Inputs are the explicit integers and rational values below. Integer/Fraction
arithmetic and SymPy exact ranks/Hermite bases are used. Default and --quick
have identical coverage; allow five minutes and 4 GiB. The finite classification
uses the analytic L<=8 reduction in L11128. L11129's asymptotic limits are
proved analytically; finite ranks do not establish infinitely many native
prefixes. Six sources2^k-1 through first1, fixed-center erasure, control
energies, the formal staircase and binary product expansions through r=8
are replayed. No numerical logarithmic integral, H1 bound or unrestricted
multiplier optimum is certified here. All output goes to stdout.
"""
from collections import defaultdict
from contextlib import redirect_stdout
from fractions import Fraction as F
from functools import reduce
from io import StringIO
import json
from math import gcd, lcm
from pathlib import Path
import runpy

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

from tools import Checker, evidence_parser
from util.repair_checks import check_repairs


def depth(v):
    return (v & -v).bit_length()-1


def orbit(n, count, a=3, c=1):
    xs = [n]
    for _ in range(count):
        x = xs[-1]
        xs.append(x//2 if x % 2 == 0 else (a*x+c)//2)
    return xs


def heads(n, count, a=3, c=1):
    xs = orbit(n, count, a, c)
    times = [0]+[t+1 for t in range(count-1) if xs[t] % 2 == 0]
    return [(t, (a-2)*xs[t]+c) for t in times]


def factors(q):
    q = F(q)
    out = {int(p): int(e) for p, e in sp.factorint(q.numerator).items()}
    for p, e in sp.factorint(q.denominator).items():
        out[int(p)] = out.get(int(p), 0)-int(e)
    return {p: e for p, e in out.items() if e}


def matrix(chars):
    fs = [factors(q) for _, q in chars]
    ps = sorted({p for f in fs for p in f})
    return sp.Matrix([[t for t, _ in chars]]+
                     [[f.get(p, 0) for f in fs] for p in ps])


def even_step(z):
    d = depth(z+1)-1
    return 3**d*(z+1)//2**(d+1), d


def adjacent(check):
    candidates, count = [], 0
    for L in range(2, 9):
        a = F(3**(L-2), 2**L)
        for b in range(L-1):
            C = 1+2*F(2, 3)**b
            for d in range(L-1):
                count += 1
                D = 1+2*F(2, 3)**d
                r = D/C/a
                if r <= 1:
                    continue
                z = C/(r-1)
                if z.denominator != 1 or z <= 1 or z.numerator % 2 == 0:
                    continue
                zs, ds = [int(z)], []
                for _ in range(4):
                    zz, dd = even_step(zs[-1])
                    zs.append(zz)
                    ds.append(dd)
                r0 = F(zs[0]+1, zs[0])*F(zs[1]+1, zs[1])
                r1 = F(zs[2]+1, zs[2])*F(zs[3]+1, zs[3])
                check.check(f'adjacent integral candidate {L,b,d,z} realizes both windows',
                            ds[0] == b and ds[2] == d and
                            ds[0]+ds[1]+2 == ds[2]+ds[3]+2 == L and r0 == r1 == r)
                candidates.append((L, b, d, int(z), tuple(zs)))
    check.check('all 140 pairs and exactly two integral candidates', count == 140 and
                candidates == [(4, 1, 1, 3, (3, 3, 3, 3, 3)),
                               (6, 1, 0, 147, (147, 111, 189, 95, 243))])
    for n, steps in [(1, 0), (2, 1), (97, 75), (146, 74)]:
        xs = orbit(n, steps)
        check.check(f'classified source {n} reaches one at {steps}',
                    xs[-1] == 1 and 1 not in xs[:-1])


def prefix_model(check):
    base = [(1, F(3, 2)), (4, F(4, 7)), (2, F(37, 49)), (8, F(95, 98))]
    for K in [0, 1, 2, 3, 4, 8, 12, 16, 20, 24]:
        extra = [(-j, F(97*2**j+1, 98)) for j in range(1, K+1)]
        check.check(f'prefix K={K} full relative rank and actual arrival at97',
                    matrix(base+extra).rank() == K+4 and orbit(97*2**K, K)[-1] == 97)
    coeff = defaultdict(int)
    for i in range(2):
        for j in range(5):
            for k in range(4):
                for ell in range(4):
                    coeff[1+i+j-k-ell] += 1
    check.check('dilution fourth-moment constant coefficient', coeff[0] == 27)


def quotient_order(columns, v):
    H = hermite_normal_form(sp.Matrix.hstack(*columns))
    try:
        coeff, params = H.gauss_jordan_solve(v)
    except ValueError:
        return None
    if params.rows:
        raise ValueError('nonunique Hermite coordinates')
    return reduce(lcm, (int(c.q) for c in coeff), 1)


def balanced(check):
    expected = {27: {14: (119, None), 23: (1, 27)},
                97: {15: (122, None), 17: (1, 89)},
                871: {19: (958, None), 20: (1, 367)}}
    for n, cases in expected.items():
        hs = heads(n, 100)
        fs = [factors(F(v)*F(2, 3)**t) for t, v in hs]
        ps = sorted({p for f in fs for p in f})
        raw = [sp.Matrix([f.get(p, 0) for p in ps]) for f in fs]
        rel = [v-raw[0] for v in raw]
        for j, (qr, qb) in cases.items():
            check.check(f'{n} head{j} balanced quotient order',
                        quotient_order(raw[:j], raw[j]) == qr and
                        quotient_order(rel[1:j], rel[j]) == qb)
        if n == 27:
            coeff = {0: 111, 1: -265, 5: 119, 8: 8, 10: 119}
            rhs = sum((k*raw[j] for j, k in coeff.items()), sp.zeros(len(ps), 1))
            check.check('source27 unbalanced relation and unique old expression',
                        rhs == 119*raw[14] and sum(coeff.values()) == 92 and
                        sp.Matrix.hstack(*raw[:14]).rank() == 14)


def tolls(check):
    for n, N in [(27, 70), (97, 80), (871, 120), (65535, 140)]:
        hs = heads(n, N)
        ds = [depth(v) for _, v in hs]
        ms = [v//2**d for (_, v), d in zip(hs, ds)]
        ok = True
        for j in range(len(hs)-1):
            ok &= gcd(ms[j], ms[j+1]) == 1
            C, Q, D = 1, 0, 1
            for k in range(j+1, len(hs)):
                C, Q, D = 3**ds[k-1]*C, 3**ds[k-1]*Q+D, D*2**(ds[k]+1)
                ok &= D*ms[k] == C*ms[j]+Q
        check.check(f'{n} all ordered head toll identities to cut{N}', ok)
    for n, N, U, K in [(27, 40, 7, 8), (65535, 140, 26, 33)]:
        fs = [{p: e for p, e in factors(v).items() if p >= 5} for _, v in heads(n, N)]
        ps = sorted({p for f in fs for p in f})
        M = sp.Matrix([[f.get(p, 0) for f in fs] for p in ps])
        kernel = M.nullspace()
        coloops = [j for j in range(len(fs)) if all(v[j] == 0 for v in kernel)]
        private = [j for j, f in enumerate(fs)
                   if any(all(p not in g for i, g in enumerate(fs) if i != j) for p in f)]
        check.check(f'{n}:{N} private count and full-cut coloop count',
                    len(private) == U and len(coloops) == K)
    for n, a, c, p, H in [(1, 3, 1, 2, 1), (5, 3, -1, 3, 1),
                          (17, 3, -1, 11, 4), (13, 5, 1, 7, 4)]:
        xs = orbit(n, p, a, c)
        check.check(f'control {a},{c},{n} state and head periods',
                    xs[-1] == n and n not in xs[1:-1] and
                    sum(x % 2 == 0 for x in xs[:-1]) == H)


def add(p, k, v):
    p[k] += v
    if not p[k]:
        del p[k]


def mul(p, q):
    out = defaultdict(F)
    for (t, x), a in p.items():
        for (u, y), b in q.items():
            add(out, (t+u, x*y), a*b)
    return out


def ip(p, q):
    return sum((v*q.get(k, 0) for k, v in p.items()), F(0))


A = {(0, F(1)): F(1), (1, F(3, 2)): F(-1)}


def data(n, N):
    Z = {(t, F(x+1)): F(1) for t, x in enumerate(orbit(n, N)[:N])}
    R, W = mul(A, Z), defaultdict(F)
    for p in (A, R):
        for (t, x), a in p.items():
            for (u, y), b in p.items():
                add(W, (t-u, x/y), a*b)
    return Z, R, W, {k: v for k, v in W.items() if k[0] > 0}


def single(d):
    _, R, W, P = d
    AP, RP = mul(A, P), mul(R, P)
    b, g = ip(A, AP)+ip(R, RP), ip(AP, AP)+ip(RP, RP)
    return W[(0, F(1))]-b*b/g


def retune(check, n, N0, N, expected):
    old, new = data(n, N0), data(n, N)
    Z, R, W, P = new
    P0, D = old[3], defaultdict(F, P)
    for k, v in P0.items():
        add(D, k, -v)
    fs = [P0, D]
    fa, fr = [mul(A, f) for f in fs], [mul(R, f) for f in fs]
    G = [[ip(fa[i], fa[j])+ip(fr[i], fr[j]) for j in range(2)] for i in range(2)]
    b = [ip(A, fa[i])+ip(R, fr[i]) for i in range(2)]
    det = G[0][0]*G[1][1]-G[0][1]**2
    if not check.check(f'{n}:{N0}-{N} positive Gram determinant', det > 0):
        return
    cs = [(b[0]*G[1][1]-b[1]*G[0][1])/det,
          (b[1]*G[0][0]-b[0]*G[0][1])/det]
    g = defaultdict(F, {(0, F(1)): F(1)})
    for f, c in zip(fs, cs):
        for k, v in f.items():
            add(g, k, -c*v)
    h = mul(A, g)
    hZ = mul(h, Z)
    hn, zn = ip(h, h), ip(hZ, hZ)
    E = hn+zn
    check.check(f'{n}:{N0}-{N} both complete norms and every terminal row',
                E == W[(0, F(1))]-sum(c*v for c, v in zip(cs, b)) == F(expected) and
                max(t for t, _ in hZ) == 2*N and h[(0, F(1))] == 1 and
                all(t > 0 or q == 1 for t, q in h) and E > single(old))
    if n == 2386:
        check.check('deep circuit exact two norms and old price',
                    hn == F(2653279697467394, 1315547646889441) and
                    zn == F(24155263371642072, 1315547646889441) and
                    single(old) == F(506, 27))


def disconnected(check):
    for n, j in [(934, 12), (1934, 22), (2386, 9), (6362, 9)]:
        hs = heads(n, 100)
        t0, v0 = hs[0]
        t2, v2 = hs[2]
        tj, vj = hs[j]
        tk, vk = hs[j+2]
        r = tk+t0-t2-tj
        check.check(f'{n} exact disconnected timed relation',
                    F(vk*v0, v2*vj) == F(3, 2)**r)
        if n == 2386:
            M = matrix([(1, F(3, 2))]+[(t, F(v, v0)) for t, v in hs[1:j+2]])
            xs = orbit(n, 71)
            scores = [3*depth(x+1)-2*t for t, x in enumerate(xs)]
            check.check('source2386 depths7,8, full old rank and globally pd times',
                        hs[2] == (3, 896) and hs[9] == (24, 2046) and
                        hs[11] == (27, 768) and hs[12][0] == 36 and
                        M.rank() == M.cols == 11 and xs[67:] == [1, 2, 1, 2, 1] and
                        all(scores[t] >= max(scores[t+1:]) for t in (3, 27)))
    for n, N0, N, E in [
            (27, 33, 40, '319644904/16781299'),
            (97, 8, 9, '194707/24164'), (97, 9, 14, '231899/24212'),
            (871, 76, 84, '527194251242/10659438475'),
            (871, 84, 91, '1333709463128/24682510523'),
            (934, 36, 38, '3000799832/120423511'),
            (1934, 63, 70, '77565197650/1790871293'),
            (2386, 27, 36, '739128454/36270479'),
            (6362, 27, 30, '145790582/6715495')]:
        retune(check, n, N0, N, E)


def coupled_structure(check):
    xs = orbit(1934, 70)
    ps = {p for x in xs[:70] for p in factors(x+1)} | {2, 3}
    selected = [(t, depth(v)) for t, v in heads(1934, 71) if 63 <= t <= 70]
    old = data(1934, 63)[1]
    new = data(1934, 70)[1]
    insertion = defaultdict(F, new)
    for k, coefficient in old.items():
        add(insertion, k, -coefficient)
    check.check('source1934 complete coupled support and three even inputs',
                len(ps) == 19 and len(old) == 48 and len(insertion) == 6 and
                len(new) == 54 and ip(new, new) == 54 and
                selected[:3] == [(63, 4), (68, 0), (69, 0)] and
                selected[-1][0] == 70 and
                all(xs[t] % 2 == 0 for t in (67, 68, 69)))


def main():
    evidence_parser(__doc__).parse_args()
    check = Checker()
    adjacent(check)
    output = StringIO()
    with redirect_stdout(output):
        runpy.run_path(str(Path(__file__).with_name('util')/'head_coordinates.py'))
    second = json.loads(output.getvalue())
    check.check('independent head-coordinate enumeration gives the same sources',
                {row['n'] for row in second['valid']} == {1, 2, 97, 146})
    prefix_model(check)
    balanced(check)
    tolls(check)
    disconnected(check)
    coupled_structure(check)
    check_repairs(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
