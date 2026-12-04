"""Count-conditioned exact prices for partitions into complete native epochs.

This first test keeps every original-column lift and primitive price. It
does not estimate the constant per selected triple or give an H1 selector.
"""

from fractions import Fraction
from functools import reduce
from itertools import combinations
import json
from math import gcd, isqrt, log2, prod

from occupation_checks import actual, compose, need


def outside(n, q):
    n = abs(n)
    need(n > 0, "nonzero price coordinate")
    for p in (2, q):
        while n % p == 0:
            n //= p
    return n


def norm(terms, q):
    need(sum(terms) == 0, "complete signed relation")
    g = reduce(gcd, terms)
    primitive = [x // g for x in terms]
    height = max(map(abs, primitive))
    return Fraction(height, prod(outside(x, q) for x in primitive)), height


def frontier(q, anchors, rows):
    n = len(rows)
    P, K = [0], [0]
    for D, A, k in rows:
        P.append(P[-1] + D)
        K.append(K[-1] + k)
    sources = [pow(q, P[-1] - P[i + 1]) * (1 << K[i]) * A
               for i, (_, A, _) in enumerate(rows)]
    original, _ = norm([pow(q, P[-1]) * anchors[0][2], *sources,
                        -(1 << K[-1]) * anchors[-1][2]], q)
    costs = {}
    for a in range(n):
        for b in range(a + 1, n + 1):
            D, A, k = compose(q, rows[a:b])
            terms = [pow(q, D) * anchors[a][2], A,
                     -(1 << k) * anchors[b][2]]
            value, height = norm(terms, q)
            lift = pow(q, P[-1] - P[b]) * (1 << K[a])
            need(lift * A == sum(sources[a:b]), "complete original carry-column lift")
            need(lift * terms[0] == pow(q, P[-1] - P[a]) * (1 << K[a]) * anchors[a][2],
                 "original connector source")
            need(lift * terms[-1] == -pow(q, P[-1] - P[b]) * (1 << K[b]) * anchors[b][2],
                 "original connector endpoint")
            # epsilon=1/64. Comparisons are exactly exponentiated prices.
            costs[a, b] = Fraction(height) / value**64

    dp = {(0, 0): (Fraction(1), ())}
    for b in range(1, n + 1):
        for m in range(1, b + 1):
            candidates = []
            for a in range(m - 1, b):
                if (a, m - 1) in dp:
                    value, cuts = dp[a, m - 1]
                    candidates.append((value * costs[a, b], cuts + (b,)))
            dp[b, m] = min(candidates)
    if n <= 8:
        for m in range(1, n + 1):
            exhaustive = []
            for middle in combinations(range(1, n), m - 1):
                ends = (0,) + middle + (n,)
                value = prod(costs[a, b] for a, b in zip(ends, ends[1:]))
                exhaustive.append((value, ends[1:]))
            need(dp[n, m] == min(exhaustive), "exact partition optimum at fixed triple count")
    result = []
    for m in range(1, n + 1):
        value, cuts = dp[n, m]
        paid = original**64 * value
        result.append({"triples": m, "cuts": cuts,
                       "D_plus_S_over_64": (log2(paid.numerator) - log2(paid.denominator)) / 64})
    best_count = min(range(1, n + 1), key=lambda m: dp[n, m][0])
    return {"rows": n, "clock": K[-1], "source_bits": anchors[0][2].bit_length(),
            "least_price_count_before_constants": best_count,
            "fixed_count_prices": result}


def main():
    report = {}
    aa, rr = actual(3, 1, 21819, row_limit=2)
    report['seed21819'] = frontier(3, aa, rr)
    need(report['seed21819']['least_price_count_before_constants'] == 1,
         "seed21819 exact unpenalized partition comparison")
    for n in (2, 4, 8, 12):
        ds = [16 + i + isqrt(i) for i in range(n + 1)]
        rows = [(d, 1, dn + 1) for d, dn in zip(ds, ds[1:])]
        D, C, K = compose(3, rows)
        modulus = 1 << (K + 1)
        rho = ((1 << K) - C) * pow(pow(3, D), -1, modulus) % modulus
        aa, rr = actual(3, 1, (1 << ds[0]) * rho - 1, row_limit=n)
        need(rr == rows, "same original integer for every epoch")
        report[f'nonlinear_{n}'] = frontier(3, aa, rr)
        need(report[f'nonlinear_{n}']['least_price_count_before_constants'] == 1,
             "nonlinear exact unpenalized partition comparison")
    for q, sign, seed, n in [(3, -1, 17, 2), (5, 1, 7, 8)]:
        aa, rr = actual(q, sign, seed, row_limit=n)
        report[f'control_{q}_{sign}'] = frontier(q, aa, rr)
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
