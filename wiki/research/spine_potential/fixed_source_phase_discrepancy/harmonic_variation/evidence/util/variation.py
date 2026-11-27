"""Exact binomial-tail payment from outward coefficient intervals.

The executable entry point recomputes its inputs. budget() is also usable on
the exact rows just computed by the two streamed certificates.
"""

from fractions import Fraction as F
from math import comb


def budget(row):
    n = row["n"]
    s = row["scale"]
    lo = [
        F(row["coefficient_lower"][k], s * comb(n, k) * 2 ** (n - k))
        for k in range(n + 1)
    ]
    hi = [
        F(row["coefficient_upper"][k], s * comb(n, k) * 2 ** (n - k))
        for k in range(n + 1)
    ]
    tails = [
        F(sum((comb(n, j) * 6 ** (n - j) for j in range(k + 1, n + 1))), 7**n)
        for k in range(n)
    ]
    lower = sum((tails[k] * max(F(0), lo[k + 1] - hi[k]) for k in range(n)), F(0))
    upper = sum((tails[k] * max(F(0), hi[k + 1] - lo[k]) for k in range(n)), F(0))
    if not F(0) < lower <= upper < F(1, 8):
        raise ValueError("Failed exact obligation: F(0) < lower <= upper < F(1, 8)")
    if not F(841, 1000) ** 4 > F(1, 2):
        raise ValueError("Failed exact obligation: F(841, 1000) ** 4 > F(1, 2)")
    if not F(1107, 1000) ** 4 > F(3, 2):
        raise ValueError("Failed exact obligation: F(1107, 1000) ** 4 > F(3, 2)")
    if not (F(841, 1000) + F(1107, 1000)) / 2 == F(487, 500):
        raise ValueError(
            "Failed exact obligation: (F(841, 1000) + F(1107, 1000)) / 2 == F(487, 500)"
        )
    if not F(4, 3) ** 4 > 3:
        raise ValueError("Failed exact obligation: F(4, 3) ** 4 > 3")
    return dict(n=n, variation_lower=str(lower), variation_upper=str(upper))
