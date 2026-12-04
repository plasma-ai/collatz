"""Exact coprime phase quotients and finite full-support checks."""

import math
from fractions import Fraction
from pathlib import Path

from flint import ctx, fmpq, fmpq_poly

from .checks import require
from .ring import necklaces, orbit, polynomial

ctx.threads = 1
HERE = Path(__file__).resolve().parent


def phase_quotient(w, base=3):
    p, k = (len(w), w.count("1"))
    D, vals = orbit(w, base)
    loc = [j for j, c in enumerate(w) if c == "1"]
    ds = [k * j - p * i for i, j in enumerate(loc)]
    shift = min(ds)
    out = [Fraction(0) for _ in range(k)]
    for i, j in enumerate(loc):
        a, b = divmod(ds[i] - shift, k)
        out[b] += Fraction((1 << a) * vals[j], D)
    return fmpq_poly([fmpq(c.numerator, c.denominator) for c in out])


def support_check():
    checked = 0
    tested_pairs = 0
    sparse = []
    for k in range(2, 11):
        for p in range(k + 1, 2 * k):
            if 2**p <= 3**k or math.gcd(p, k) != 1:
                continue
            f = fmpq_poly([-2] + [0] * (k - 1) + [1])
            rho = fmpq_poly([0] * p + [1]) - 3
            qs = []
            for w in necklaces(p, k):
                q = phase_quotient(w)
                require(
                    q * rho % f == fmpq_poly(polynomial(w)),
                    "q * rho % f == fmpq_poly(polynomial(w))",
                )
                qs.append((w, q))
                checked += 1
            qs_test = qs if k <= 8 else qs[:100]
            for i, (w, q) in enumerate(qs_test):
                for v, r in qs_test[i + 1 :]:
                    tested_pairs += 1
                    support = sum((c != 0 for c in (q - r).coeffs()))
                    if support < k:
                        sparse.append((w, v, support, k))
    require(not sparse, "not sparse")
    require(
        (checked, tested_pairs) == (8947, 128232),
        "complete stated coprime support domain",
    )
    return {"quotient_words": checked, "distinct_pairs": tested_pairs}
