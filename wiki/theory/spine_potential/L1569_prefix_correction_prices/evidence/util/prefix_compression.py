"""Exact first tests of rational prefix correction; no infinite-source inference."""

from fractions import Fraction as F
from functools import reduce
from math import gcd
from pathlib import Path
import json
import random
import sys

SHARED = Path(__file__).resolve().parents[3] / "L1568_rudin_shapiro_source_exclusion/evidence"
sys.path.insert(0, str(SHARED))
from util import rs_basis as b, rs_check as c

from tools import Checker

CHECKER = Checker(quiet=True)
CHECKS = 0


def check(condition, label):
    global CHECKS
    CHECKS += 1
    if not CHECKER.check(label, condition):
        raise RuntimeError(label)


def trim(p):
    p = list(p)
    while p and not p[-1]:
        p.pop()
    return p


def primitive(row):
    g = reduce(gcd, (abs(x) for p in row for x in p), 0)
    check(g != 0, "nonzero polynomial row")
    row = [trim([x // g for x in p]) for p in row]
    first = next(x for p in row for x in p if x)
    return row if first > 0 else [[-x for x in p] for p in row]


def discrepancy(row, series, k):
    a, den = row
    return (a[k] if k < len(a) else 0) - sum(
        den[j] * series[k - j] for j in range(min(k + 1, len(den)))
    )


def rowkey(row, shift):
    ds = [len(row[0]) - 1 if row[0] else -10**6,
          len(row[1]) - 1 + shift if row[1] else -10**6]
    return max(ds), max(i for i in range(2) if ds[i] == max(ds))


def basis(series, shift):
    rows = [[[1], []], [[], [1]]]
    for k in range(len(series)):
        ds = [discrepancy(row, series, k) for row in rows]
        candidates = [i for i in range(2) if ds[i]]
        check(bool(candidates), "contact functional is onto")
        pivot = min(candidates, key=lambda i: rowkey(rows[i], shift))
        other = 1 - pivot
        if ds[other]:
            rows[other] = primitive([
                b.add(b.scale(rows[other][j], ds[pivot]),
                      b.scale(rows[pivot][j], -ds[other])) for j in range(2)
            ])
        rows[pivot] = [[0] + p if p else [] for p in rows[pivot]]
    for row in rows:
        check(all(discrepancy(row, series, k) == 0 for k in range(len(series))),
              "complete formal contact")
    determinant = trim(b.add(b.mul(rows[0][0], rows[1][1]),
                             b.scale(b.mul(rows[0][1], rows[1][0]), -1)))
    check(len(determinant) == len(series) + 1 and all(x == 0 for x in determinant[:-1]),
          "rational approximant module determinant is a nonzero multiple of X^N")
    check(sum(rowkey(row, shift)[0] for row in rows) == len(series) + shift,
          "full shifted degree sum")
    return rows


P = [
    [[-2, 0, -2], [1, 0, 0, -1], [1, 0, 0, 1]],
    [[-2, 0, -2, 8], [2, -1, -1, -2], [0, -1, 1]],
]


def ceil_digits(p, q, y, n):
    out = []
    for _ in range(n):
        digit = y % 2
        check(q == 2 and (p * y + (p - q) * digit) % q == 0,
              "genuine control source remains integral")
        out.append(digit)
        y = (p * y + (p - q) * digit) // q
    return out


def run():
    rows_out = []
    literal = []
    rng = random.Random(103)
    for t in (2, 4, 8):
        n = t.bit_length() - 1
        N = 11 * t
        signs = {
            "dense_flip": [-b.rs(j) for j in range(N)],
            "single_final": [b.rs(j) if j < N - 1 else -b.rs(j) for j in range(N)],
            "random": [rng.choice((-1, 1)) for _ in range(N)],
            "ceil_3_2_source1": [2 * x - 1 for x in ceil_digits(3, 2, 1, N)],
            "constant": [1] * N,
        }
        for label, actual in signs.items():
            E = [actual[j] - b.rs(j) for j in range(N)]
            approximants = basis(E, t - 1)
            for p, q in [(3, 2), (9, 8), (243, 128), (2187, 2048)]:
                beta, W = F(q, p), F(q, p)**t
                M = c.Aiter(beta, n)
                kept = [[c.val(poly, W) for poly in row] for row in P]
                digits = [(s + 1) // 2 for s in actual]
                y = 1 if label == "ceil_3_2_source1" and p == 3 else c.source(p, q, digits)
                states = c.trajectory(p, q, digits, y)
                base = c.matmul([[p * (2 * y + 1), p - q, 0]], M)[0]
                L = len(trim(E)) - 1
                if L >= t:
                    h = list(base)
                    h[0] += (p - q) * c.val(E, beta)
                    determinant = c.det([h] + kept)
                    check(determinant.denominator == p**(L + 6 * t),
                          "exact literal odd conductor, no cancellation")
                    literal.append(dict(p=p,q=q,t=t,label=label,L=L,
                                        conductor_exponent=L+6*t))
                for index, (A, B) in enumerate(approximants):
                    if not B:
                        continue
                    a, den = c.val(A, beta), c.val(B, beta)
                    h = [den * x for x in base]
                    h[0] += (p - q) * a
                    determinant = c.det([h] + kept)
                    deg = max(len(A)-1, len(B)-1+t-1)
                    D = deg + 6 * t
                    integer = determinant * p**D
                    check(integer.denominator == 1, "rational correction full conductor")
                    if integer:
                        check(c.v2(integer) >= N * c.v2(q), "rational correction whole contact")
                    height = sum(abs(x) for x in A) + sum(abs(x) for x in B)
                    price = 320 * (y + 1) * height * p**(D + 1)
                    check(abs(integer) <= price, "full coefficient height paid")
                    if integer:
                        check(price >= q**N, "nonzero integer costs its divisibility")
                    # Sign positivity is checked only for this finite source.
                    rows_out.append(dict(p=p,q=q,t=t,label=label,index=index,
                                         source_bits=y.bit_length(),degrees=[len(A)-1,len(B)-1],
                                         shifted_degree=deg,clear_degree=D,
                                         coefficient_height_bits=height.bit_length(),
                                         denominator_zero=(den==0),minor_zero=(integer==0),
                                         v2=None if not integer else c.v2(integer),
                                         source_value_sign=(h[0]+h[1]+h[2]>0)-(h[0]+h[1]+h[2]<0),
                                         raw_degree_margin=(q**N > p**(D+1)),
                                         full_price_margin=(q**N > price)))
    return dict(checks=CHECKS, imported_checks=c.CHECKS,literal_cases=literal,rows=rows_out)


if __name__ == "__main__":
    result = run()
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(checks=result['checks'], imported_checks=result['imported_checks'],
                          literal_cases=len(result['literal_cases']), rows=len(result['rows']),
                          zero_minors=sum(r['minor_zero'] for r in result['rows']),
                          raw_margins=sum(r['raw_degree_margin'] for r in result['rows']))))
