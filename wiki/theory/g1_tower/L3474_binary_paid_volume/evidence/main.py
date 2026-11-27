"""Check the paid binary lattice volume formulas and finite guarded classes.

Default: formulas at n=1..100, all 4680 tails at n=1..4, three order-eight
raw lattices, and the order-ten all-one lattice/content correction.
--quick uses n=1..2 and omits the order-eight and order-ten calculations.
Exact integers decide every check;
floating weights guide reduction and floating logarithms are display only.
The infinite volume theorem and conditional class implication are proved
in the accompanying text, not inferred from these finite tests.
"""

from __future__ import annotations

import json
import math
import random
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


def run(n, label, intervals=False, pure=False, dual=True):
    start = time.monotonic()
    L = 5 * n + 3
    rng = random.Random(700 + n)
    tapes = {
        'zeros': [0] * L,
        'ones': [1] * L,
        'popcount': [k.bit_count() % 2 for k in range(L)],
        'random': [rng.randrange(2) for _ in range(L)],
    }
    bits = tapes[label]
    rows, sc, h, E = data(n, bits, 'pure' if pure else 'binary')
    met, red = metrics(rows, sc, list(range(2 * n + 1)), dual=dual)
    out = {'n': n, 'tape': label, 'symbol': 'pure' if pure else 'binary', 'E': E, **met}
    pcoeff = []
    for k in range(4 * n):
        rr = []
        for j in range(2 * n + 1):
            if j > k:
                rr.append(0)
            else:
                ck(
                    sc[j] % h[k - j].denominator == 0,
                    'sc[j] % h[k - j].denominator == 0',
                )
                rr.append(sc[j] // h[k - j].denominator * h[k - j].numerator)
        pcoeff.append(rr)
    Pall = fmpz_mat(red) * fmpz_mat(pcoeff).transpose()
    vecs = []
    for vi, u in enumerate(red):
        ck(
            not any((sum((x * y for x, y in zip(row, u))) for row in rows)),
            'not any((sum((x * y for x, y in zip(row, u))) for row in rows))',
        )
        qq = [s * x for s, x in zip(sc, u)]
        pp = [int(Pall[vi, k]) for k in range(4 * n)]
        if n <= 2:
            ck(
                pp
                == [
                    sum((qq[j] * h[k - j] for j in range(min(k, 2 * n) + 1)), F(0))
                    for k in range(4 * n)
                ],
                'pp == [sum((qq[j] * h[k - j] for j in range(min(k, 2 * n) + 1)), F(0)) for k in range(4 * n)]',
            )
        g = math.gcd(*(int(x) for x in pp + qq))
        raw = sum((abs(x) for x in pp + qq))
        oddg = g // 2 ** val(g, 2)
        rec = {
            'parity': u[-1] % 2,
            'last_v2': val(u[-1], 2),
            'raw_full_bits': lg(raw),
            'g_bits': lg(g),
            'g_v2': val(g, 2),
            'paid_primitive_bits': lg(raw // oddg),
        }
        if rec['parity']:
            rec['margin'] = E - lg(raw // oddg)
        vecs.append(rec)
    out['vectors'] = vecs
    if intervals:
        sub = []
        for a in range(2 * n + 1):
            for b in range(a + 1, min(a + n, 2 * n + 1) + 1):
                cols = [j for j in range(2 * n + 1) if not a <= j < b]
                base = kernel(rows, cols)
                if not base:
                    continue
                B = fmpz_mat([[x * sc[j] for x, j in zip(v, cols)] for v in base])
                det = int((B * B.transpose()).det())
                sub.append(
                    {
                        'zero_interval': [a, b],
                        'rank': len(base),
                        'mean_deficit': met['mu_bits']
                        - math.log2(det) / (2 * len(base)),
                    }
                )
        out['worst_intervals'] = sorted(sub, key=lambda x: -x['mean_deficit'])[:5]
        out['interval_count'] = len(sub)
    out['seconds'] = round(time.monotonic() - start, 3)
    return out


def assignments(cost):
    states = {0: 0}
    for row in cost:
        nxt = {}
        for mask, score in states.items():
            for j, entry in enumerate(row):
                if mask >> j & 1:
                    continue
                key = mask | 1 << j
                if key not in nxt or nxt[key] < score + entry:
                    nxt[key] = score + entry
        states = nxt
    return max(states.values())


def slope():
    checks = 0
    for n in range(1, 101):
        aw = sum(
            (
                36 * (4 * n * j + (j - 1) ** 2 // 4 - j * (j + 1) // 2)
                + 19 * j
                + 21 * (j // 2)
                for j in range(2 * n + 1)
            )
        )
        mu = sum(
            (
                36 * ((4 * n + r) * (4 * n + r - 1) // 2 - r * r - r)
                + 19 * (4 * n + r)
                + 21 * r
                for r in range(n)
            )
        )
        dh = sum((29 * k * (k - 1) // 2 + 34 * k + 4 for k in range(2 * n - 1, 4 * n)))
        a3 = sum(((r + 1) * (29 * (3 * n + r) + F(29 * r, 2) + 34) for r in range(n)))
        ck(
            aw == 264 * n**3 + 113 * n * n - 11 * n,
            'aw == 264 * n ** 3 + 113 * n * n - 11 * n',
        )
        ck(
            mu == 354 * n**3 - 66 * n * n + 4 * n,
            'mu == 354 * n ** 3 - 66 * n * n + 4 * n',
        )
        ck(
            dh == F(812, 3) * n**3 + 88 * n * n - F(77, 3) * n - 1,
            'dh == F(812, 3) * n ** 3 + 88 * n * n - F(77, 3) * n - 1',
        )
        ck(
            a3 == 58 * n**3 + F(121, 2) * n * n + F(5, 2) * n,
            'a3 == 58 * n ** 3 + F(121, 2) * n * n + F(5, 2) * n',
        )
        real_a = n * (36 * (3 * n - 1) * (3 * n - 2) // 2 + 19 * (3 * n - 1))
        real_b = n * (-F(29, 2) * (3 * n - 1) * (3 * n - 2) - 18 * (3 * n - 1))
        ck(
            aw - mu + real_a == 72 * n**3 + 74 * n * n + 2 * n,
            'aw - mu + real_a == 72 * n ** 3 + 74 * n * n + 2 * n',
        )
        ck(
            dh + a3 + real_b == F(1189, 6) * n**3 + 225 * n * n - F(205, 6) * n - 1,
            'dh + a3 + real_b == F(1189, 6) * n ** 3 + 225 * n * n - F(205, 6) * n - 1',
        )
        checks += 6
        if n <= 5:
            costs = [
                [
                    (r + 1) * (29 * (4 * n - 1 - j) + F(29 * r, 2) + 34)
                    for j in range(2 * n + 1)
                ]
                for r in range(n)
            ]
            ck(assignments(costs) == a3, 'assignments(costs) == a3')
            checks += 1
    ck(2**46 > 3**29, '2 ** 46 > 3 ** 29')
    kappa = 342 - F(1189, 6) * math.log2(3)
    print(
        json.dumps(
            {
                'test': 'slope',
                'checks': checks + 1,
                'leading_mean': 414 - kappa,
                'kappa': kappa,
                'uniform_bound': '[72n^3+74n^2+2n + log2(3)(1189n^3/6+225n^2-205n/6-1) + log2(n!)+log2(C(2n+1,n))/2]/(n+1)',
            }
        ),
        flush=True,
    )


def finite(n):
    start = time.monotonic()
    count = 2 ** (3 * n)
    worst = 10**30
    max_deficit = -1e100
    min_bound = None
    for mask in range(count):
        eta = [mask >> i & 1 for i in range(3 * n)]
        bits = [1] * (2 * n) + eta + [0] * 3
        rows, sc, h, E = data(n, bits)
        met, red = metrics(rows, sc, list(range(2 * n + 1)), dual=False)
        good = [u for u in red if u[-1] % 2]
        ck(good, 'good')
        norm = min((sum((abs(x * s) for x, s in zip(u, sc))) for u in good))
        den = 5 * norm
        num = 4 * 2**E
        gain = num.bit_length() - den.bit_length()
        if gain >= 0:
            if den * 2**gain > num:
                gain -= 1
        elif den > num * 2 ** (-gain):
            gain -= 1
        ck(gain >= 0 and den * 2**gain <= num, 'gain >= 0 and den * 2 ** gain <= num')
        if gain < worst:
            worst = gain
            min_bound = {
                'mask': mask,
                'eta': eta,
                'E': E,
                'raw_norm_bits': math.log2(norm),
            }
        max_deficit = None
        if (mask + 1) % 256 == 0:
            print(
                json.dumps(
                    {
                        'test': 'exhaust_progress',
                        'n': n,
                        'done': mask + 1,
                        'total': count,
                        'worst_gain': worst,
                    }
                ),
                flush=True,
            )
    print(
        json.dumps(
            {
                'test': 'exhaust',
                'n': n,
                'count': count,
                'worst_certified_gain_bits': worst,
                'witness': min_bound,
                'max_primal_lower_deficit': max_deficit,
                'seconds': time.monotonic() - start,
            }
        ),
        flush=True,
    )
    ck(worst >= {1: 34, 2: 94, 3: 205, 4: 369}[n], 'paid finite class gain')


def main():
    args = evidence_parser(__doc__).parse_args()
    slope()
    for n in range(1, 3 if args.quick else 5):
        finite(n)
    if not args.quick:
        for label, lower in [('zeros', 24716), ('ones', 24795), ('popcount', 24862)]:
            rec = run(8, label)
            ck(
                rec['certified_lambda1_lower_power2'] >= lower,
                'order eight raw dual lower certificate',
            )
            print(json.dumps(rec), flush=True)
        rec = run(10, 'ones')
        ck(
            rec['certified_lambda1_lower_power2'] >= 38691,
            'order ten raw dual lower certificate',
        )
        ck(
            sum(1441 <= x['g_v2'] <= 1443 for x in rec['vectors']) == 10,
            'dyadic content must be paid',
        )
        print(json.dumps(rec), flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
