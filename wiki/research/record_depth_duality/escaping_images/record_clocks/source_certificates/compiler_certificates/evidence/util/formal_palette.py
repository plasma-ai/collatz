"""Exact uncovered cylinders for formal rational-descent palettes.

g-normalization: 128 g' = 243 g + 106 + eps, eps in {0,1}; x = 36 g + 31.
Operation of reduced ratio kappa = u/v in (0,1), delay j0 (kappa * r^j0 < 1):
  e_j = v w_j - u g_j,  E = Z cap [(106u-107v)/115, (107u-106v)/115],
  e_j is the unique element of E congruent to -u g_j mod v (|E| < v),
  v eta_j = 128 e_{j+1} - 243 e_j - 106 (v-u) + u eps_j  must be 0 or v.
A failure at step j certified only from data fixed by the cylinder
(code prefix of n blocks, residues of g_0 modulo the odd part of v) kills the
operation on the whole cylinder: needs j + 1 + ceil(a/7) <= n, 2^a || v.
Everything is exact integer arithmetic.
"""

from fractions import Fraction as Fr
from math import gcd, ceil

P, Q, A, R = 243, 128, 106, 115
GUARD = {e: (-(A + e) * pow(P, -1, Q)) % Q for e in (0, 1)}  # g mod 128 for digit e
PRED = {((A + h) * pow(Q, -1, P)) % P for h in (0, 1)}  # g mod 243 with a predecessor


def chain(g0, n):
    g, code, out = g0, [], [g0]
    for _ in range(n):
        m = g % Q
        if m == GUARD[0]:
            e = 0
        elif m == GUARD[1]:
            e = 1
        else:
            return out, code, False
        g = (P * g + A + e) // Q
        out.append(g)
        code.append(e)
    return out, code, True


def least_source(code):
    """Least nonnegative g with this n-block code (residue mod 128^n), by the joint recurrence."""
    r, h, mod, slope = 0, 0, 1, 1  # g0 = r + mod*t ; g_k = h + slope*t
    for e in code:
        t = ((GUARD[e] - h) * pow(slope, -1, Q)) % Q
        r, h = r + mod * t, h + slope * t
        h = (P * h + A + e) // Q
        mod, slope = mod * Q, slope * P
    return r, mod


def least_predecessorless(code):
    r, mod = least_source(code)
    g = r if r > 0 else mod
    while g % P in PRED:
        g += mod
    return g


def E_range(u, v):
    lo = Fr(A * u - (A + 1) * v, R)
    hi = Fr((A + 1) * u - A * v, R)
    return -((-lo.numerator) // lo.denominator), hi.numerator // hi.denominator


def two_adic(v):
    a = 0
    while v % 2 == 0:
        v //= 2
        a += 1
    return a


def run(u, v, j0, gs, code):
    """Return ('fail', j) for the first certified failure, or ('alive', last certified j)."""
    lo, hi = E_range(u, v)
    a = two_adic(v)
    look = ceil(a / 7)
    n = len(code)

    def e_of(g):
        c = (-u * g) % v
        e = lo + ((c - lo) % v)
        return e if e <= hi else None

    last = j0 - 1
    for j in range(j0, n):
        if j + 1 + look > n:
            break
        ej, ej1 = e_of(gs[j]), e_of(gs[j + 1])
        if ej is None:
            return ('fail', j)
        if ej1 is None:
            return ('fail', j + 1)
        num = Q * ej1 - P * ej - A * (v - u) + u * code[j]
        if num not in (0, v):
            return ('fail', j)
        last = j
    return ('alive', last)


def palette(vmax):
    ops = set()
    for v in range(2, vmax + 1):
        for u in range(1, v):
            if gcd(u, v) == 1:
                ops.add((u, v))
    special = [
        (115, 128),
        (13, 243),
        (115, 243),
        (141, 243),
        (128, 243),
        (128**2, 243**2),
        (128**3, 243**3),
        (13, 256),
        (243, 256),
        (11561, 16384),
        (115 * 128, 243**2),
        (804341908383071, 2**56),
    ]
    for d in range(2, 4097):
        special.append((1, d))
    for k in (1, 2, 3):
        for d in (Q**k - 1, Q**k, Q**k + 1):
            special.append((1, d))
    for u, v in special:
        gg = gcd(u, v)
        ops.add((u // gg, v // gg))
    return sorted(ops, key=lambda t: (t[1], t[0]))


def delays(u, v):
    js, j = [], 0
    while Fr(u, v) * Fr(P, Q) ** j < 1:
        js.append(j)
        j += 1
    return js


def evaluate(code, ops):
    g0 = least_predecessorless(code)
    gs, c, ok = chain(g0, len(code))
    if not (ok and c == code and g0 % P not in PRED):
        raise ArithmeticError(
            'Certificate obligation failed: ok and c == code and (g0 % P not in PRED)'
        )
    alive = []
    for u, v in ops:
        for j0 in delays(u, v):
            st = run(u, v, j0, gs, code)
            if st[0] == 'alive':
                alive.append((u, v, j0, st[1]))
    return g0, alive


def flip_lemma_checks():
    """Lemma B on explicit sliding-block operations: zero-sea outputs and single flips."""
    out = []
    for u, v in [
        (115, 128),
        (11561, 16384),
        (13, 256),
        (804341908383071, 2**56),
        (115, 243),
        (13, 243),
    ]:
        res = {}
        for name, code in [
            ('zero', [0] * 40),
            ('flip', [0] * 20 + [1] + [0] * 19),
            ('one', [1] * 40),
            ('oneflip', [1] * 20 + [0] + [1] * 19),
        ]:
            g0 = least_source(code)[0] or Q ** len(code)
            gs, c, ok = chain(g0, len(code))
            best = None
            for j0 in [0]:
                best = run(u, v, j0, gs, code)
            res[name] = best
        out.append(dict(u=u, v=v, results={k: list(t) for k, t in res.items()}))
    return out


def power_sum_unique(limit=6):
    """Every finite sum of distinct powers r^s, |s|<=limit, has a distinct value (2-adic valuation)."""
    from itertools import combinations

    r = Fr(P, Q)
    seen = {}
    exps = list(range(-limit, limit + 1))
    count = 0
    for k in range(1, 5):
        for S in combinations(exps, k):
            val = sum(r**s for s in S)
            if val in seen:
                raise ArithmeticError((S, seen[val]))
            seen[val] = S
            count += 1
    # coefficient-2 sums are never distinct-power sums
    doubles = 0
    for s in exps:
        val = 2 * r**s
        if val in seen:
            raise ArithmeticError(('double', s))
        doubles += 1
    below_one = sorted((float(v), S) for v, S in seen.items() if 0 < v < 1)
    return dict(
        distinct_sets=count,
        doubles_checked=doubles,
        smallest_below_one=[list(S) for _, S in below_one[-5:]],
    )


def certify():
    """Check the retained witness directly, without rerunning its search."""
    ops = palette(200)
    code = list(map(int, '10011010110001000000000000'))
    g0, alive = evaluate(code, ops)
    expected_g = 4692828571431883609572863627400144137032993070818570839
    if g0 != expected_g or alive:
        raise ArithmeticError(('uncovered cylinder', g0, alive))
    pairs = sum(len(delays(u, v)) for u, v in ops)
    if (len(ops), pairs, g0 % P) != (16143, 73011, 147):
        raise ArithmeticError('full rational-palette range or predecessor guard')
    from util.native import g_word

    if g_word(tuple(code))[0] != g0:
        raise ArithmeticError('ordinary native source changed')
    flips = flip_lemma_checks()
    frow = next(row for row in flips if row['u'] == 804341908383071)
    if frow['results']['flip'] != ['fail', 12] or frow['results']['oneflip'] != [
        'fail',
        12,
    ]:
        raise ArithmeticError('single-flip native filter witness')
    powers = power_sum_unique()
    if powers['distinct_sets'] != 1092 or powers['doubles_checked'] != 13:
        raise ArithmeticError('power-sum finite range')
    return dict(
        operations=len(ops),
        operation_delay_pairs=pairs,
        code=''.join(map(str, code)),
        g0=str(g0),
        x0=str(36 * g0 + 31),
        predecessor_residue=g0 % P,
        flip_checks=flips,
        power_sums=powers,
    )
