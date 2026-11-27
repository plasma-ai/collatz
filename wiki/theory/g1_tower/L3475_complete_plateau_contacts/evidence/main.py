"""Check complete plateau source formulas, contacts and local-filter failures.

Default: exact source sums through plateau nine, clocks and finite volume
identities at n=1..100, local filters A=1..16 and three retained full
coefficient witnesses, plus paid complete-plateau contacts at n=1..4.
--quick omits the local-filter/witness replay and uses contact orders 1,2.
All acceptance checks are exact. LLL proposes finite witnesses only.
"""

from __future__ import annotations

import json
import math
import sys
import time
from fractions import Fraction as F
from pathlib import Path

from flint import fmpz_mat

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def ck(ok, label):
    """Record a check that cannot be disabled by optimized Python."""
    CHECKER.check(label, bool(ok))
    if not ok:
        raise ArithmeticError(label)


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


def clocks(count, mode):
    E = J = 0
    aa = []
    bb = []
    hh = []
    for k in range(count):
        f = math.isqrt(k) if mode == 'sqrt' else k
        fn = math.isqrt(k + 1) if mode == 'sqrt' else k + 1
        delta = k.bit_count() % 2 if mode == 'binary' else 0
        shallow = 7 * f + delta
        aa.append(E + J)
        bb.append(E + 2 * (shallow + 1))
        hh.append(3 ** (2 * (shallow + 1)) - 2 ** (3 * (shallow + 1)))
        E += 15 * fn + 3 + 2 * shallow
        J += shallow + 1
    ck(
        all((a < b for a, b in zip(aa, aa[1:]))),
        'all((a < b for a, b in zip(aa, aa[1:])))',
    )
    ck(
        all((a < b for a, b in zip(bb, bb[1:]))),
        'all((a < b for a, b in zip(bb, bb[1:])))',
    )
    return (aa, bb, hh)


def aa(k):
    return 24 * k**3 - 14 * k**2 + 9 * k


def start_beta(k):
    return (116 * k**3 - 69 * k**2 + 145 * k + 12) // 6


def bb(k):
    return (116 * k**3 + 279 * k**2 + 181 * k + 12) // 6


def ee(k):
    return (116 * k**3 - 69 * k**2 + 61 * k) // 6


def block(k):
    x, y = (2 ** (36 * k + 4), 3 ** (29 * k + 3))
    geom = (y ** (2 * k + 1) - x ** (2 * k + 1)) // (y - x)
    num = (3 ** (14 * k + 2) - 2 ** (21 * k + 3)) * geom
    ck(num % 2 and num % 3, 'num % 2 and num % 3')
    return (aa(k), bb(k), num)


def geometric():
    a, b, h = clocks(310, 'sqrt')
    records = []
    for A in range(1, 17):
        d = start_beta(A) - 14 * A + 12
        ra, rb = (36 * A + 4, 29 * A + 3)
        q = [3**d, -(2**ra) * 3 ** (d - rb)]
        p = []
        for k in range(A * A + 1):
            v = F(q[0] * 2 ** a[k] * h[k], 3 ** b[k])
            if k:
                v += F(q[1] * 2 ** a[k - 1] * h[k - 1], 3 ** b[k - 1])
            ck(v.denominator == 1, 'v.denominator == 1')
            p.append(v.numerator)
        ck(math.gcd(*p + q) == 1, 'math.gcd(*p + q) == 1')
        ck(p[-1] % 3, 'p[-1] % 3')
        E = 24 * A**3 + 58 * A * A + 53 * A + 4
        ck(E == aa(A + 1) - 15, 'E == aa(A + 1) - 15')
        first = (A + 1) ** 2
        error = F(q[0] * 2 ** a[first] * h[first], 3 ** b[first]) + F(
            q[1] * 2 ** a[first - 1] * h[first - 1], 3 ** b[first - 1]
        )
        ck(
            (abs(error.numerator) & -abs(error.numerator)).bit_length() - 1 == E,
            '(abs(error.numerator) & -abs(error.numerator)).bit_length() - 1 == E',
        )
        for k in range(A * A + 1, first):
            ck(
                F(q[0] * 2 ** a[k] * h[k], 3 ** b[k])
                + F(q[1] * 2 ** a[k - 1] * h[k - 1], 3 ** b[k - 1])
                == 0,
                'F(q[0] * 2 ** a[k] * h[k], 3 ** b[k]) + F(q[1] * 2 ** a[k - 1] * h[k - 1], 3 ** b[k - 1]) == 0',
            )
        norm = sum(map(abs, p + q))
        records.append(
            {
                'A': A,
                'denominator_exponent': d,
                'error_v2': E,
                'cost_bits': math.log2(norm),
                'gain': E - norm.bit_length(),
            }
        )
        if A == 8:
            with open(
                Path(__file__).parent / 'assets' / 'window16_80_witness.json'
            ) as f:
                w = json.load(f)
            ck(
                w['q'] == [0] * 15 + q or w['q'] == [0] * 15 + [-x for x in q],
                "w['q'] == [0] * 15 + q or w['q'] == [0] * 15 + [-x for x in q]",
            )
            s = 1 if w['q'] == [0] * 15 + q else -1
            ck(
                w['p'] == [0] * 15 + [s * x for x in p],
                "w['p'] == [0] * 15 + [s * x for x in p]",
            )
            ck(norm == w['paid'], "norm == w['paid']")
        if A == 5:
            evaluated = []
            for order, shift in ((8, 6), (10, 14)):
                with open(
                    Path(__file__).parent / 'assets' / f'window{order}_witness.json'
                ) as f:
                    w = json.load(f)
                s = 1 if w['q'] == [0] * shift + q else -1
                ck(
                    w['q'] == [0] * shift + [s * x for x in q],
                    "w['q'] == [0] * shift + [s * x for x in q]",
                )
                ck(
                    w['p'] == [0] * shift + [s * x for x in p],
                    "w['p'] == [0] * shift + [s * x for x in p]",
                )
                ck(norm == w['paid'], "norm == w['paid']")
                evaluated.append((sum(w['q']) * s, sum(w['p']) * s))
            ck(evaluated[0] == evaluated[1], 'evaluated[0] == evaluated[1]')
    ck(3**12 > 2**19, '3 ** 12 > 2 ** 19')
    ck(
        all((v < 0 for v in (-476, -13077, -96013, -85236))),
        'all((v < 0 for v in (-476, -13077, -96013, -85236)))',
    )
    for A in range(1, 100):
        E = 24 * A**3 + 58 * A * A + 53 * A + 4
        d = start_beta(A) - 14 * A + 12
        ck(
            72 * E - 114 * d == -476 * A**3 + 5487 * A * A + 2657 * A - 1308,
            '72 * E - 114 * d == -476 * A ** 3 + 5487 * A * A + 2657 * A - 1308',
        )
        t = A - 13
        ck(
            72 * E - 114 * d == -476 * t**3 - 13077 * t * t - 96013 * t - 85236,
            '72 * E - 114 * d == -476 * t ** 3 - 13077 * t * t - 96013 * t - 85236',
        )
    print(
        json.dumps(
            {
                'mode': 'geometric',
                'records': records,
                'witness_A8_exact_match': True,
                'orders8_10_same_evaluated_pair': True,
                'eventual_negative_cutoff': 13,
            }
        ),
        flush=True,
    )


def source_and_volume():
    a, b, h = clocks(110, 'sqrt')
    for A in range(10):
        av, bv, N = block(A)
        direct = sum(
            (F(2 ** a[k] * h[k], 3 ** b[k]) for k in range(A * A, (A + 1) ** 2)), F(0)
        )
        ck(direct == F(2**av * N, 3**bv), 'direct == F(2 ** av * N, 3 ** bv)')
    values = []
    for n in range(1, 101):
        m = 4 * n
        c = [
            2 * (aa(m) - aa(m - j // 2))
            - 15 * (j // 2)
            + (aa(m - j // 2) - aa(m - j // 2 - 1) if j % 2 else 0)
            for j in range(2 * n + 1)
        ]
        mu = [2 * aa(m) - aa(m - r) - 15 * r for r in range(n)]
        for r in range(n + 1):
            row = [c[j] + aa(m + r - j) for j in range(2 * n + 1)]
            low = min(row)
            expected = [2 * r, 2 * r + 1] if r < n else [2 * n]
            ck(
                [j for j, x in enumerate(row) if x == low] == expected,
                '[j for j, x in enumerate(row) if x == low] == expected',
            )
            ck(
                all((x - low >= 15 for j, x in enumerate(row) if j not in expected)),
                'all((x - low >= 15 for j, x in enumerate(row) if j not in expected))',
            )
        A3 = sum((bb(m - n + 1 + 2 * r) for r in range(n))) - sum(
            (bb(m - 1 - j) for j in range(n))
        )
        Ap = sum(c) - sum(mu) + n * aa(m - n - 1)
        Bp = sum((bb(m - 1 - j) for j in range(2 * n + 1))) + A3 - n * ee(m - n - 1)
        values.append((n, Ap, Bp))
    for idx, lead in [(1, F(570)), (2, F(6641, 6))]:
        vals = [F(row[idx]) for row in values]
        for _ in range(4):
            vals = [b - a for a, b in zip(vals, vals[1:])]
        ck(all((x == 24 * lead for x in vals)), 'all((x == 24 * lead for x in vals))')
    ck(3**5 < 2**8, '3 ** 5 < 2 ** 8')
    print(
        json.dumps(
            {
                'mode': 'source_volume',
                'source_checks': 10,
                'clock_checks': 100,
                'volume_lead_a': '570',
                'volume_lead_b': '6641/6',
                'surplus_lead': 1854 - F(6641, 6) * math.log2(3),
                'surplus_rational_lower': '1246/15',
            }
        ),
        flush=True,
    )


def contact(n):
    tick = time.monotonic()
    m = 4 * n
    a, b, N = zip(*(block(k) for k in range(5 * n + 2)))
    d = 2 * n + 1
    c = [
        2 * (aa(m) - aa(m - j // 2))
        - 15 * (j // 2)
        + (aa(m - j // 2) - aa(m - j // 2 - 1) if j % 2 else 0)
        for j in range(d)
    ]
    sc = [2 ** c[j] * 3 ** b[m - 1 - j] for j in range(d)]
    rows = []
    for r in range(n):
        k = m + r
        den = max((b[k - j] - b[m - 1 - j] for j in range(d)))
        row = [
            2 ** (c[j] + a[k - j]) * 3 ** (den + b[m - 1 - j] - b[k - j]) * N[k - j]
            for j in range(d)
        ]
        g = math.gcd(*row)
        row = [x // g for x in row]
        ck(
            [x % 2 for x in row] == [int(j in (2 * r, 2 * r + 1)) for j in range(d)],
            '[x % 2 for x in row] == [int(j in (2 * r, 2 * r + 1)) for j in range(d)]',
        )
        rows.append(row)
    base = kernel(rows, list(range(d)))
    ck(len(base) == n + 1, 'len(base) == n + 1')
    red = reduce_paid(base, sc)
    Pcoeff = [
        [
            0
            if j > k
            else 2 ** (c[j] + a[k - j]) * 3 ** (b[m - 1 - j] - b[k - j]) * N[k - j]
            for j in range(d)
        ]
        for k in range(m)
    ]
    Pall = fmpz_mat(red) * fmpz_mat(Pcoeff).transpose()
    E = 2 * aa(m) - aa(m - n) - 15 * n
    out = []
    for i, u in enumerate(red):
        ck(
            all((sum((x * y for x, y in zip(row, u))) == 0 for row in rows)),
            'all((sum((x * y for x, y in zip(row, u))) == 0 for row in rows))',
        )
        q = [s * x for s, x in zip(sc, u)]
        p = [int(Pall[i, k]) for k in range(m)]
        norm = sum(map(abs, p + q))
        content = math.gcd(*p + q)
        odd = content // (content & -content)
        paid = norm // odd
        lastv = None if not u[-1] else (abs(u[-1]) & -abs(u[-1])).bit_length() - 1
        rec = {
            'last_v2': lastv,
            'raw_cost_bits': math.log2(norm),
            'odd_content_bits': math.log2(odd),
            'paid_cost_bits': math.log2(paid),
        }
        if lastv is not None and lastv <= 14:
            tail = sum(
                (
                    F(q[j] * 2 ** a[m + n - j] * N[m + n - j], 3 ** b[m + n - j])
                    for j in range(d)
                ),
                F(0),
            )
            ck(
                (abs(tail.numerator) & -abs(tail.numerator)).bit_length() - 1
                == E + lastv,
                '(abs(tail.numerator) & -abs(tail.numerator)).bit_length() - 1 == E + lastv',
            )
            rec.update(
                {'exact_error_v2': E + lastv, 'gain': E + lastv - paid.bit_length()}
            )
        out.append(rec)
    print(
        json.dumps(
            {
                'mode': 'complete_blocks',
                'n': n,
                'm': m,
                'rank': len(base),
                'precision': E,
                'vectors': out,
                'best_gain': max((x['gain'] for x in out if 'gain' in x), default=None),
                'seconds': time.monotonic() - tick,
            }
        ),
        flush=True,
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    if hasattr(sys, 'set_int_max_str_digits'):
        sys.set_int_max_str_digits(0)
    source_and_volume()
    if not args.quick:
        geometric()
    for n in range(1, 3 if args.quick else 5):
        contact(n)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
