"""Exact gap-aligned contact tests, retaining the complete source and lift.

The only rounded outputs are log summaries; certification uses integers and
Fractions. A passing finite example is never an all-order upper bound.
"""
from tools import Checker
CHECKER = Checker(quiet=True)

def check(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise AssertionError(message)
from fractions import Fraction as F
from pathlib import Path
from math import gcd, log2
import json
import sys
import time
ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
UTIL = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/evidence/util'
sys.path.insert(0, str(UTIL))
from contact import c
from tails import paired_word, alternating_word
from flint import fmpz_mat
OUTPUT = Path(__file__).resolve().parents[1] / 'output'

def fast_lattice(f, n, a=3):
    """A two-saturated kernel suffices before complete odd image saturation.

    Nullspace columns span over Q. Remove integer content, then halve any
    mod-two dependence. The resulting coefficient lattice equals the full
    integer kernel after localization at two; its remaining index is odd and
    is removed exactly by the odd image saturation. The rational metric is
    invariant under all these changes of basis.
    """
    A = fmpz_mat([[f[k - l] for l in range(n + 1)] for k in range(n + 1, 2 * n)])
    B, r = A.nullspace()
    check(r == 2, 'r==2')
    rows = []
    for j in range(2):
        row = [int(B[i, j]) for i in range(n + 1)]
        g = gcd(*row)
        rows.append([x // g for x in row])
    divisions = 0
    while [x % 2 for x in rows[0]] == [x % 2 for x in rows[1]]:
        row = [x + y for x, y in zip(*rows)]
        g = gcd(*row)
        check(g > 0 and g % 2 == 0, 'g>0 and g%2==0')
        rows[1] = [x // g for x in row]
        divisions += 1
    K = fmpz_mat(rows)
    check(K * A.transpose() == fmpz_mat(2, n - 1), 'K*A.transpose()==fmpz_mat(2,n-1)')
    polys = rows
    cs = [c.convolution(p, f, n + 1) for p in polys]
    I = c.qm([c.image(p, cc, n, a) for p, cc in zip(polys, cs)])
    check(I.det() != 0, 'I.det()!=0')
    H = fmpz_mat([[int(I[i, j]) for j in range(2)] for i in range(2)]).hnf()
    h1, h12, h2 = map(int, (H[0, 0], H[0, 1], H[1, 1]))
    alpha, gamma = (2 ** c.v2(h1), 2 ** c.v2(h2))
    beta = h12 * pow(h1 // alpha, -1, gamma) % gamma if gamma > 1 else 0
    W = c.qm([[x * 2 ** l * a ** (n - l) for l, x in enumerate(p)] for p in polys])
    inv = I.inv()
    Q = inv * (W * W.transpose()) * inv.transpose()
    return (K, I, Q, (alpha, beta, gamma))

def lg(q):
    q = F(q)
    return log2(abs(q.numerator)) - log2(q.denominator)

def contact_row(f, J, n, a=3):
    start = time.monotonic()
    if not c.hankel(f, n):
        return dict(n=n, normal=False, seconds=time.monotonic() - start)
    K, I, Q, (alpha, beta, gamma) = fast_lattice(f, n, a)
    u, v = c.gauss([[alpha, beta], [0, gamma]], Q)
    nu1, nu2 = [c.quadratic(w, w, Q) for w in (u, v)]
    check(nu1 <= nu2 and 2 * abs(c.quadratic(u, v, Q)) <= nu1, 'nu1 <= nu2 and 2*abs(c.quadratic(u,v,Q)) <= nu1')
    base = a ** n * 2 ** J[n - 1]
    passes = nu2 ** 5 <= base ** 10 * 2 ** (4 * n)
    return dict(n=n, normal=True, r1=(lg(nu1) / 2 - lg(base)) / n, r2=(lg(nu2) / 2 - lg(base)) / n, passes=passes, u=u, v=v, lambda2_squared=str(nu2), J=J[n - 1], seconds=time.monotonic() - start)

def runs(word):
    data = []
    t = m = 0
    while t < len(word):
        if not word[t]:
            t += 1
            continue
        d = 0
        while t + d < len(word) and word[t + d]:
            d += 1
        if d >= 2:
            data.append(dict(t=t, m=m, d=d))
        t += d
        m += d
    return data

def main(which='paired'):
    OUTPUT.mkdir(exist_ok=True)
    if which == 'audit':
        cases = 0
        for seed, a, eta in [(27, 3, 1), (7, 5, 1), (17, 3, -1)]:
            f, J, _ = c.orbit_source(seed, 50, a, eta)
            for n in range(2, 23):
                if not c.hankel(f, n):
                    continue
                _, _, Q, S = c.lattice(f, n, a)
                _, _, Q2, S2 = fast_lattice(f, n, a)
                check(Q == Q2 and S == S2, 'Q==Q2 and S==S2')
                cases += 1
        print(json.dumps(dict(name='fast_kernel_crosscheck', cases=cases, passed=True)), flush=True)
        return
    if which == 'plateau':
        out = OUTPUT / 'gaps_plateau.jsonl'
        with out.open('w') as stream:
            for d in (3, 5, 8):
                for R in (4, 8, 16):
                    word = ([1] * d + [0]) * R
                    for j in range(80):
                        word += [1] * (d + 1 + j // 8) + [0]
                    n0 = d * R
                    ns = range(n0 - 1, n0 + 3)
                    f, J = c.word_source(word, 2 * max(ns) + 2)
                    for n in ns:
                        row = dict(name='plateau', d=d, R=R, anchor=n0, **contact_row(f, J, n))
                        print(json.dumps(row), file=stream, flush=True)
                        print(json.dumps({k: v for k, v in row.items() if k not in ('u', 'v', 'lambda2_squared')}), flush=True)
        return
    if which in ('paired', 'alternating'):
        word = (paired_word if which == 'paired' else alternating_word)(80)[0]
        anchors = runs(word)[1:7]
        candidates = {}
        for j, s in enumerate(anchors):
            for kind, n in [('start', s['m']), ('start+1', s['m'] + 1), ('middle', s['m'] + s['d'] // 2), ('exit-1', s['m'] + s['d'] - 1), ('exit', s['m'] + s['d']), ('exit+1', s['m'] + s['d'] + 1)]:
                candidates.setdefault(n, []).append(dict(anchor=j + 2, kind=kind, **s))
    elif which == 'critical':
        from inputs import critical_entropic
        word, stages = critical_entropic(6000, 3)
        anchors = runs(word)
        anchors = [s for s in anchors if s['d'] >= 60][:2]
        candidates = {}
        for j, s in enumerate(anchors):
            for kind, n in [('start', s['m']), ('start+1', s['m'] + 1), ('middle', s['m'] + s['d'] // 2), ('exit-1', s['m'] + s['d'] - 1), ('exit', s['m'] + s['d']), ('exit+1', s['m'] + s['d'] + 1)]:
                candidates.setdefault(n, []).append(dict(anchor=j + 1, kind=kind, **s))
    else:
        raise ValueError(which)
    f, J = c.word_source(word, 2 * max(candidates) + 2)
    out = OUTPUT / f'gaps_{which}.jsonl'
    with out.open('w') as stream:
        for n, labels in sorted(candidates.items()):
            row = dict(name=which, labels=labels, **contact_row(f, J, n))
            print(json.dumps(row), file=stream, flush=True)
            print(json.dumps({k: v for k, v in row.items() if k not in ('u', 'v', 'lambda2_squared')}), flush=True)
if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'paired')
