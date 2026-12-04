"""Exact finite coefficient, residue, comparison and control checks.

This checks finite statements and counterexamples, never global payment.
The owning evidence/main.py also runs the complete finite base.
"""

from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent


def require(ok, label):
    if not ok:
        raise ValueError(label)


def step(x, a=3, b=1):
    return (a * x + b) // 2 if x % 2 else x // 2


def coefficient_boundary(cap):
    """floor(j log_3 2), entirely by powers, including j=0."""
    p3, p2, o = 1, 1, 0
    ans = [0]
    for _j in range(1, cap + 1):
        p2 *= 2
        while 3 * p3 < p2:
            p3 *= 3
            o += 1
        ans.append(o)
    return ans


def exact_thresholds(cap=24727):
    """Both the crude M(k) and the existing extremal threshold D(k)."""
    p3, p2, o, C = 1, 1, 0, 0
    best_num, best_den = 0, 1
    ext_num, ext_den = 0, 1
    first_m = first_ext = None
    records = []
    snapshots = {}
    lim = 2**25
    # At entry to iteration k, C and p3 are the minimal surviving
    # word's carry and coefficient at length k-1.
    for k in range(1, cap + 1):
        p2 *= 2
        if p3 < p2:
            # A zero now is a first coefficient crossing.
            num, den = o * p3, 3 * (p2 - p3)
            require(C * den <= num * (p2 - p3), ('extremal<=crude', k))
            if num * best_den > best_num * den:
                best_num, best_den = num, den
            if C * ext_den > ext_num * (p2 - p3):
                ext_num, ext_den = C, p2 - p3
                records.append([k, ext_num // ext_den])
            if num >= lim * den and first_m is None:
                first_m = k
            if C >= lim * (p2 - p3) and first_ext is None:
                first_ext = k
            # Minimal surviving bit at this index is 1.
            C = 3 * C + p2 // 2
            p3 *= 3
            o += 1
        # If p3 >= p2, a zero preserves survival and C does not change.
        if k in (22618, 22619, 23672, 23673):
            snapshots[str(k)] = [best_num // best_den, ext_num // ext_den]
    return {
        'cap': cap,
        'first_M_ge_2pow25': first_m,
        'first_extremal_ge_2pow25': first_ext,
        'extremal_records': records,
        'record_floors': snapshots,
    }


def descent_closure(x, W, a=3, b=1, memo=None):
    if memo is None:
        memo = {1: 0}
    if x in memo:
        return memo[x]
    y = x
    for j in range(1, W(x) + 1):
        y = step(y, a, b)
        if y < x:
            memo[x] = j + descent_closure(y, W, a, b, memo)
            return memo[x]
    memo[x] = 0
    return 0


def word_data(word, a=3, b=1):
    C, A, Q = 0, 1, 1
    for bit in word:
        if bit:
            C = a * C + b * Q
            A *= a
        Q *= 2
    residue = (-C * pow(A, -1, Q)) % Q
    source = residue if residue else Q
    y = source
    for bit in word:
        require(y % 2 == bit, 'actual word')
        y = step(y, a, b)
    require(Q * y == A * source + C, 'joint source/image')
    return A, Q, C, source, y


def residue_attempt(cap=20):
    """Test a proposed reduction to the extremal first-crossing word.

    False proposal: the word maximizing the affine threshold also
    minimizes source/threshold, hence suffices to exclude integer delay.
    Complete words are reconstructed before any comparison.
    """
    active = [((), 1, 1, 0)]
    by_level = []
    first_counterexample = None
    for k in range(1, cap + 1):
        nxt, terminals = [], []
        for w, A, Q, C in active:
            Qp = 2 * Q
            if A < Qp:
                ww = w + (0,)
                r = (-C * pow(A, -1, Qp)) % Qp or Qp
                theta = F(C, Qp - A)
                if C:
                    terminals.append((ww, r, theta))
            else:
                nxt.append((w + (0,), A, Qp, C))
            nxt.append((w + (1,), 3 * A, Qp, 3 * C + Q))
        if terminals:
            largest = max(terminals, key=lambda z: z[2])
            smallest = min(terminals, key=lambda z: F(z[1], 1) / z[2])
            by_level.append([k, len(terminals), smallest[1], str(smallest[2])])
            if smallest[0] != largest[0] and first_counterexample is None:
                first_counterexample = {
                    'k': k,
                    'threshold_maximizer': {
                        'word': ''.join(map(str, largest[0])),
                        'n': largest[1], 'theta': str(largest[2]),
                        'ratio': str(F(largest[1], 1) / largest[2]),
                    },
                    'ratio_minimizer': {
                        'word': ''.join(map(str, smallest[0])),
                        'n': smallest[1], 'theta': str(smallest[2]),
                        'ratio': str(F(smallest[1], 1) / smallest[2]),
                    },
                }
                for ww, _r, _t in (largest, smallest):
                    word_data(ww)
                # This is a discriminating test, not a longer census.
                break
        active = nxt
    require(first_counterexample is not None, 'finite test found obstruction')
    return {'counterexample': first_counterexample, 'levels_until_witness': by_level}


def repaired_log_interval(terms=256):
    def log_interval(z):
        v, total = z, F(0)
        for j in range(terms):
            total += 2 * v / (2 * j + 1)
            v *= z * z
        return total, total + 2 * v / ((2 * terms + 1) * (1 - z*z))
    l2, u2 = log_interval(F(1, 3))
    l3, u3 = log_interval(F(1, 2))
    lo, hi = l3 / u2, u3 / l2
    require(F(15849, 10000) < lo < hi < F(1585, 1000), 'rigorous alpha bracket')
    a, conv = [], []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    while True:
        fl, fu = lo.numerator // lo.denominator, hi.numerator // hi.denominator
        if fl != fu:
            break
        a.append(fl)
        p, q = fl * pm1 + pm2, fl * qm1 + qm2
        conv.append((p, q))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
        if lo == fl:
            break
        lo, hi = 1 / (hi - fl), 1 / (lo - fl)
    return {'terms': terms, 'certified_cf_terms': a[:24], 'convergents': conv[:18]}


def controls():
    out = []
    for a, b, seed in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        cycle, x = [], seed
        while x not in cycle:
            require(x > 1 and len(cycle) < 100, 'finite native control')
            cycle.append(x)
            x = step(x, a, b)
        require(x == seed, 'cycle closes')
        W = lambda n: 2 * n.bit_length()**2 + 64
        vals = [descent_closure(n, W, a, b) for n in cycle]
        margins = [v - vp - 1 for v, vp in zip(vals, vals[1:] + vals[:1])]
        require(sum(margins) == -len(cycle) and min(margins) < 0, 'unpaid control')
        A=Q=1
        ratios=[]
        for v in cycle:
            A *= a if v%2 else 1
            Q *= 2
            ratios.append(F(A,Q))
        if a==3:
            require(all(r>1 for r in ratios),'all repeated signed prefixes supercritical')
        else:
            require(all(r>=1 for r in ratios[:-1]) and ratios[-1]==F(125,128),'quinary kappa exactly seven')
        out.append({'a': a, 'b': b, 'cycle': cycle, 'F': vals, 'margins': margins,
                    'cycle_coefficient':str(ratios[-1]),'kappa':'infinity' if a==3 else 7})
    # A local paying candidate need not be paid by descent closure.
    W = lambda n: 1
    require(descent_closure(3, W) == descent_closure(5, W) == 0, 'local universality witness')
    return out
