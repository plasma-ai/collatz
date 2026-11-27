"""Check the all-order valuation-clock countermodel and local projection formulas.

Default: explicit bad Gaussian vectors and exact squared-Gram inequalities
at n=8,10; every n-minor gcd through n=4; 2433 exact projection checks;
and support-wise lower bounds at n=2,4,6,8 on three binary tapes and
the complete plateau source. --quick keeps the minor and projection
checks and reduces the support test to n=2, omitting the large vectors.
Logarithms only describe sizes; the counterexample inequalities are exact.
"""

from __future__ import annotations

import itertools
import json
import math
import time
from fractions import Fraction as F

from flint import fmpq_mat, fmpz_mat

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def ck(ok, label):
    """Record a check that cannot be disabled by optimized Python."""
    CHECKER.check(label, bool(ok))
    if not ok:
        raise ArithmeticError(label)


def val(a, p):
    a = F(a)
    if not a:
        return 10**30
    x, y = (abs(a.numerator), a.denominator)
    if p == 2:
        return (x & -x).bit_length() - (y & -y).bit_length()
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    while y % p == 0:
        y //= p
        k -= 1
    return k


def lg(a):
    a = abs(F(a))
    return math.log2(a.numerator) - math.log2(a.denominator)


def data(n, bits, symbol='binary'):
    q, z, U = (F(2**36, 3**29), F(2**19, 3**18), F(8, 9))
    m = 4 * n
    cnt = [0]
    for bit in bits:
        cnt.append(cnt[-1] + bit)
    h = []
    for k in range(5 * n + 2):
        g = U ** cnt[k] * (1 - U ** (7 * k + bits[k] + 1))
        if symbol == 'pure':
            g = F(1)
        h.append(q ** (k * (k - 1) // 2) * z**k * g)
    w = [
        q ** (m * j + (j - 1) ** 2 // 4 - j * (j + 1) // 2) * z**j * U ** (7 * (j // 2))
        for j in range(2 * n + 1)
    ]
    dh = [
        29 * k * (k - 1) // 2
        + (18 * k if symbol == 'pure' else 32 * k + 2 * cnt[k + 1] + 2)
        for k in range(5 * n + 2)
    ]
    den = [
        29 * (m * j + (j - 1) ** 2 // 4 - j * (j + 1) // 2)
        + 18 * j
        + 14 * (j // 2)
        + dh[m - 1 - j]
        for j in range(2 * n + 1)
    ]
    sc = [w[j] * 3 ** den[j] for j in range(2 * n + 1)]
    ck(all((x.denominator == 1 for x in sc)), 'all((x.denominator == 1 for x in sc))')
    sc = [int(x) for x in sc]
    rows = []
    for k in range(m, m + n):
        row = [sc[j] * h[k - j] for j in range(2 * n + 1)]
        d = math.lcm(*(x.denominator for x in row))
        ints = [int(x * d) for x in row]
        g = math.gcd(*ints)
        rows.append([x // g for x in ints])
    return (rows, sc, h, 414 * n * n - 10 * n + 3 * cnt[3 * n])


def kernel(rows, cols):
    C = fmpz_mat([[row[j] for j in cols] for row in rows])
    H, T = C.transpose().hnf(transform=True)
    out = [
        [int(T[i, j]) for j in range(len(cols))]
        for i in range(len(cols))
        if not any((H[i, k] for k in range(len(rows))))
    ]
    return out


def reduce_paid(basis, sc):
    logs = [math.log2(x) for x in sc]
    lo = min(logs)
    wt = [2 ** max(0, round(x - lo)) for x in logs]
    R = fmpz_mat([[x * w for x, w in zip(b, wt)] for b in basis]).lll()
    out = [[int(R[i, j]) // wt[j] for j in range(len(sc))] for i in range(len(basis))]
    ck(
        all(
            (
                int(R[i, j]) % wt[j] == 0
                for i in range(len(basis))
                for j in range(len(sc))
            )
        ),
        'all((int(R[i, j]) % wt[j] == 0 for i in range(len(basis)) for j in range(len(sc))))',
    )
    return out


def metrics(rows, sc, cols, dual=True):
    base = kernel(rows, cols)
    if not base:
        return (None, None)
    s = [sc[j] for j in cols]
    red = reduce_paid(base, s)
    B = fmpz_mat([[x * w for x, w in zip(b, s)] for b in red])
    G = B * B.transpose()
    det = int(G.det())
    ck(det > 0, 'det > 0')
    mu = math.log2(det) / (2 * len(red))
    raw = [sum((abs(x * w) for x, w in zip(b, s))) for b in red]
    result = {
        'rank': len(red),
        'mu_bits': mu,
        'det_squared_bitlength': det.bit_length(),
        'raw_l1_bits': [math.log2(x) for x in raw],
        'raw_l1_upper_powers2': [x.bit_length() for x in raw],
    }
    ck(
        all(
            (
                not any((sum((x * row[j] for x, j in zip(v, cols))) for row in rows))
                for v in red
            )
        ),
        'all((not any((sum((x * row[j] for x, j in zip(v, cols))) for row in rows)) for v in red))',
    )
    if dual:
        if len(red) <= 12:
            inv = fmpq_mat(G).inv()
            dsq = [(int(inv[i, i].p), int(inv[i, i].q)) for i in range(len(red))]
        else:
            dsq = []
            for i in range(len(red)):
                keep = [j for j in range(len(red)) if j != i]
                minor = fmpz_mat([[G[j, k] for k in keep] for j in keep])
                dsq.append((int(minor.det()), det))
        log_dsq = [math.log2(x) - math.log2(y) for x, y in dsq]
        result['lambda1_lower_bits'] = -max(log_dsq) / 2
        result['primal_lower_deficit'] = mu - result['lambda1_lower_bits']
        result['dual_mean_bits'] = -mu
        result['dual_basis_bits'] = [x / 2 for x in log_dsq]
        result['dual_first_lower_bits'] = (
            -max((lg(int(G[i, i])) for i in range(len(red)))) / 2
        )
        lower_exp = math.floor(result['lambda1_lower_bits'])
        if lower_exp >= 0:
            ck(
                all((x * 2 ** (2 * lower_exp) <= y for x, y in dsq)),
                'all((x * 2 ** (2 * lower_exp) <= y for x, y in dsq))',
            )
        else:
            ck(
                all((x <= y * 2 ** (-2 * lower_exp) for x, y in dsq)),
                'all((x <= y * 2 ** (-2 * lower_exp) for x, y in dsq))',
            )
        result['certified_lambda1_lower_power2'] = lower_exp
    return (result, red)


def aa(k):
    return 24 * k**3 - 14 * k**2 + 9 * k


def bb(k):
    return (116 * k**3 + 279 * k**2 + 181 * k + 12) // 6


def block(k):
    x, y = (2 ** (36 * k + 4), 3 ** (29 * k + 3))
    geom = (y ** (2 * k + 1) - x ** (2 * k + 1)) // (y - x)
    num = (3 ** (14 * k + 2) - 2 ** (21 * k + 3)) * geom
    ck(num % 2 and num % 3, 'num % 2 and num % 3')
    return (aa(k), bb(k), num)


def coefficient_clocks(n, mode='binary', bad=False):
    m = 4 * n
    d = 2 * n + 1
    if mode == 'blocks':
        a = [aa(k) for k in range(5 * n + 2)]
        b = [bb(k) for k in range(5 * n + 2)]
        c = [
            2 * (aa(m) - aa(m - j // 2))
            - 15 * (j // 2)
            + (aa(m - j // 2) - aa(m - j // 2 - 1) if j % 2 else 0)
            for j in range(d)
        ]
    else:
        bits = (
            [0] * (5 * n + 3)
            if mode == 'zeros'
            else [1] * (5 * n + 3)
            if mode == 'ones'
            else [k.bit_count() % 2 for k in range(5 * n + 3)]
        )
        D = [0]
        for x in bits:
            D.append(D[-1] + x)
        a = [18 * k * k + k + 3 * D[k] for k in range(5 * n + 2)]
        b = [
            29 * k * (k - 1) // 2 + 32 * k + 2 * D[k + 1] + 2 for k in range(5 * n + 2)
        ]
        c = [
            36 * (m * j + (j - 1) ** 2 // 4 - j * (j + 1) // 2) + 19 * j + 21 * (j // 2)
            for j in range(d)
        ]
    ck(
        all((a[k + 1] - 2 * a[k] + a[k - 1] > 0 for k in range(1, len(a) - 1))),
        'all((a[k + 1] - 2 * a[k] + a[k - 1] > 0 for k in range(1, len(a) - 1)))',
    )
    ck(
        all((b[k + 1] - 2 * b[k] + b[k - 1] > 0 for k in range(1, len(b) - 1))),
        'all((b[k + 1] - 2 * b[k] + b[k - 1] > 0 for k in range(1, len(b) - 1)))',
    )
    c[-1] += 15 if bad else 0
    b0 = [b[m - 1 - j] for j in range(d)]
    return (a, b, c, b0)


def solve(n, mode='binary', bad=False):
    start = time.monotonic()
    m = 4 * n
    d = 2 * n + 1
    a, b, c, b0 = coefficient_clocks(n, mode, bad)
    inf = 10**30
    N = 1 << d
    v2 = [inf] * N
    v3 = [inf] * N
    for J in itertools.combinations(range(d), n):
        mask = sum((1 << j for j in J))
        v2[mask] = sum((c[j] + a[m + r - j] for r, j in enumerate(J)))
        v3[mask] = sum((b0[j] - b[m + r - j] for r, j in enumerate(reversed(J))))
    for j in range(d):
        bit = 1 << j
        for mask in range(N):
            if mask & bit:
                s = mask ^ bit
                if v2[s] < v2[mask]:
                    v2[mask] = v2[s]
                if v3[s] < v3[mask]:
                    v3[mask] = v3[s]
    best = inf
    bestmask = None
    certificate = None
    by_size = {}
    count = 0
    for mask in range(N):
        if mask.bit_count() <= n:
            continue
        count += 1
        price = 0
        coords = []
        for j in range(d):
            if not mask & 1 << j:
                continue
            m2 = v2[mask ^ 1 << j] - v2[mask]
            m3 = v3[mask ^ 1 << j] - v3[mask]
            ck(m2 >= 0 and m3 >= 0, 'm2 >= 0 and m3 >= 0')
            z = 12 * (c[j] + m2) + 19 * (b0[j] + m3)
            price = max(price, z)
            coords.append([j, m2, m3, z])
        if price < best:
            best, bestmask, certificate = (price, mask, coords)
        size = mask.bit_count()
        by_size[size] = min(by_size.get(size, inf), price)
    ck(3**12 > 2**19, '3 ** 12 > 2 ** 19')
    print(
        json.dumps(
            {
                'mode': mode,
                'n': n,
                'bad_last_class': bad,
                'certified_lower_power2': best // 12,
                'bound_score_over12': best,
                'minimizing_support': [j for j in range(d) if bestmask & 1 << j],
                'coordinate_obligations': certificate,
                'supports_checked': count,
                'lower_powers_by_support_size': {
                    s: v // 12 for s, v in by_size.items()
                },
                'seconds': time.monotonic() - start,
            }
        ),
        flush=True,
    )


def unit_witness(n):
    tick = time.monotonic()
    m = 4 * n
    d = 2 * n + 1
    actual, sc, source, E = data(n, [0] * (5 * n + 3))
    a = [18 * k * k + k for k in range(5 * n + 2)]
    b = [29 * k * (k - 1) // 2 + 32 * k + 2 for k in range(5 * n + 2)]
    h = [F(2**aa, 3**bb) for aa, bb in zip(a, b)]
    for k in range(len(h)):
        ck(val(source[k], 2) == a[k], 'val(source[k], 2) == a[k]')
        ck(source[k].denominator == 3 ** b[k], 'source[k].denominator == 3 ** b[k]')
        ck(source[k].numerator % 3, 'source[k].numerator % 3')
    rows = []
    for r in range(n):
        rr = [s * h[m + r - j] for j, s in enumerate(sc)]
        den = math.lcm(*(x.denominator for x in rr))
        row = [int(x * den) for x in rr]
        g = math.gcd(*row)
        rows.append([x // g for x in row])
    met, red = metrics(rows, sc, list(range(d)), dual=False)
    B = fmpz_mat([[s * x for s, x in zip(sc, u)] for u in red])
    det = int((B * B.transpose()).det())
    qrat, zrat = (F(2**36, 3**29), F(2**19, 3**32))
    gauss = [F(1)]
    for order in range(1, n + 1):
        old = gauss
        gauss = [
            (old[j] if j < len(old) else F(0))
            + (qrat ** (order - j) * old[j - 1] if j else F(0))
            for j in range(order + 1)
        ]
    two = 4 * (n - 1) * (36 * n + 1)
    three = 145 * n * n + 67 * n + 2
    scale = 2**two * 3**three
    qcoef = [0] * d
    for j in range(n + 1):
        v = scale * (-zrat * qrat ** (3 * n)) ** j * gauss[j]
        ck(v.denominator == 1, 'v.denominator == 1')
        qcoef[n - 1 + j] = v.numerator
    ck(
        all((x % s == 0 for x, s in zip(qcoef, sc))),
        'all((x % s == 0 for x, s in zip(qcoef, sc)))',
    )
    explicit = [x // s for x, s in zip(qcoef, sc)]
    ck(explicit[-1] == 0, 'explicit[-1] == 0')
    ck(
        all((sum((x * y for x, y in zip(row, explicit))) == 0 for row in rows)),
        'all((sum((x * y for x, y in zip(row, explicit))) == 0 for row in rows))',
    )
    explicit_norm = sum(map(abs, qcoef))
    explicit_failure = explicit_norm ** (2 * (n + 1)) * 2 ** (52 * n * (n + 1)) < det
    ck(explicit_failure, 'explicit_failure')
    candidates = []
    for u in red:
        if u[-1] and val(u[-1], 2) < 15:
            continue
        norm = sum((abs(s * x) for s, x in zip(sc, u)))
        failed = norm ** (2 * (n + 1)) * 2 ** (52 * n * (n + 1)) < det
        candidates.append(
            {
                'last_coordinate_zero': u[-1] == 0,
                'norm_bits': math.log2(norm),
                'deficit_below_mean': met['mu_bits'] - math.log2(norm),
                'violates_26n_bound_exactly': failed,
            }
        )
    ck(candidates, 'candidates')
    print(
        json.dumps(
            {
                'n': n,
                'same_valuation_clocks': True,
                'mean_bits': met['mu_bits'],
                'best_bad': min(candidates, key=lambda x: x['norm_bits']),
                'explicit_norm_bits': math.log2(explicit_norm),
                'explicit_violates_26n_bound': explicit_failure,
                'seconds': time.monotonic() - tick,
            }
        ),
        flush=True,
    )


def unit_minors():
    checks = 0
    for n in range(1, 5):
        m = 4 * n
        d = 2 * n + 1
        a, b, c, b0 = coefficient_clocks(n, 'zeros')
        rows = []
        for r in range(n):
            de = max((b[m + r - j] - b0[j] for j in range(d)))
            row = [
                2 ** (c[j] + a[m + r - j]) * 3 ** (de + b0[j] - b[m + r - j])
                for j in range(d)
            ]
            g = math.gcd(*row)
            rows.append([x // g for x in row])
        common = 0
        for J in itertools.combinations(range(d), n):
            determinant = int(fmpz_mat([[row[j] for j in J] for row in rows]).det())
            common = math.gcd(common, determinant)
            checks += 1
        expected = math.prod(
            ((3 ** (29 * k) - 2 ** (36 * k)) ** (n - k) for k in range(1, n))
        )
        ck(common % expected == 0, 'common % expected == 0')
        rest = common // expected
        rest //= rest & -rest
        while rest % 3 == 0:
            rest //= 3
        ck(rest == 1, 'rest == 1')
    print(
        json.dumps(
            {'orders': [1, 2, 3, 4], 'minor_checks': checks, 'odd_gcd_formula': True}
        ),
        flush=True,
    )


def projection_checks():
    checks = 0
    for mode in ('zeros', 'ones', 'popcount', 'blocks'):
        for n in (1, 2, 3) if mode != 'blocks' else (1, 2):
            m = 4 * n
            d = 2 * n + 1
            a, b, c, b0 = coefficient_clocks(n, mode, bad=True)
            if mode == 'blocks':
                Ns = [block(k)[2] for k in range(5 * n + 2)]
                rows = []
                for r in range(n):
                    de = max((b[m + r - j] - b0[j] for j in range(d)))
                    row = [
                        2 ** (c[j] + a[m + r - j])
                        * 3 ** (de + b0[j] - b[m + r - j])
                        * Ns[m + r - j]
                        for j in range(d)
                    ]
                    g = math.gcd(*row)
                    rows.append([x // g for x in row])
            else:
                bits = (
                    [0] * (5 * n + 3)
                    if mode == 'zeros'
                    else [1] * (5 * n + 3)
                    if mode == 'ones'
                    else [k.bit_count() % 2 for k in range(5 * n + 3)]
                )
                rows, _, _, _ = data(n, bits)
                for row in rows:
                    row[-1] *= 2**15
            minors = {}
            shift = None
            for J in itertools.combinations(range(d), n):
                D = int(fmpz_mat([[row[j] for j in J] for row in rows]).det())
                ck(D, 'D')
                predicted = (
                    sum((c[j] + a[m + r - j] for r, j in enumerate(J))),
                    sum((b0[j] - b[m + r - j] for r, j in enumerate(reversed(J)))),
                )
                actual = (val(D, 2), val(D, 3))
                if shift is None:
                    shift = tuple((x - y for x, y in zip(actual, predicted)))
                ck(
                    actual == tuple((x + y for x, y in zip(predicted, shift))),
                    'actual == tuple((x + y for x, y in zip(predicted, shift)))',
                )
                minors[J] = predicted
                checks += 1
            for size in range(n + 1, d + 1):
                for S in itertools.combinations(range(d), size):
                    base = kernel(rows, list(S))
                    ck(len(base) == size - n, 'len(base) == size - n')
                    for prime, i in ((2, 0), (3, 1)):
                        common = min(
                            (v[i] for J, v in minors.items() if set(J) <= set(S))
                        )
                        for t, j in enumerate(S):
                            without = min(
                                (
                                    v[i]
                                    for J, v in minors.items()
                                    if set(J) <= set(S) and j not in J
                                )
                            )
                            expected = without - common
                            actual = min((val(row[t], prime) for row in base))
                            ck(actual == expected, 'actual == expected')
                            checks += 1
    print(json.dumps({'mode': 'projection_replay', 'exact_checks': checks}), flush=True)


def main():
    args = evidence_parser(__doc__).parse_args()
    unit_minors()
    projection_checks()
    if not args.quick:
        for n in (8, 10):
            unit_witness(n)
    for n in (2,) if args.quick else (2, 4, 6, 8):
        for mode in ('zeros', 'ones', 'popcount', 'blocks'):
            solve(n, mode, bad=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
