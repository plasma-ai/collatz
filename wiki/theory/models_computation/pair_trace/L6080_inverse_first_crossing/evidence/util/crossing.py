"""Exact finite checks for the prefix-free inverse-efficiency bound.

All word lengths and thresholds are explicit. No probability assertion below
is inferred from the finite check; the proof is in the owning claim.
"""

from fractions import Fraction as F
from itertools import product


def require(ok, text):
    if not ok:
        raise RuntimeError(text)


def crossings(d, K, m):
    """All first crossings of clock K with at most m inverse odd steps."""
    stack = [("", 0, F(1))]
    ans = []
    while stack:
        w, k, h = stack.pop()
        if h >= K:
            ans.append((w, k, h))
            continue
        if k == m or h * F(d, 2) ** (m - k) < K:
            continue
        stack.append((w + "0", k, h / 2))
        stack.append((w + "1", k + 1, h * F(d, 2)))
    return ans


def valid(y, w, d, sign):
    for c in w:
        if c == "0":
            y *= 2
        elif (2 * y - sign) % d:
            return False
        else:
            y = (2 * y - sign) // d
    return True


def finite_screen():
    rows = []
    for d, m, theta in ((3, 6, 2), (5, 4, 1)):
        for K in (2, 3, 4, 6, 8):
            ws = crossings(d, F(K), m)
            first_moment = sum((F(1, d**k) for _, k, _ in ws), F(0))
            kraft = sum((h**theta / d**k for _, k, h in ws), F(0))
            require(kraft <= 1, "Kraft mass")
            require(first_moment <= F(1, K**theta), "first-crossing moment")
            counts = []
            for sign in (1, -1):
                count = sum(any(valid(y, w, d, sign) for w, _, _ in ws)
                            for y in range(d**m))
                require(F(count, d**m) <= first_moment, "union bound")
                counts.append(count)
            require(counts[0] == counts[1], "negation conjugacy")
            rows.append(dict(d=d, m=m, K=K, words=len(ws),
                             kraft=str(kraft), first_moment=str(first_moment),
                             hits=counts[0], modulus=d**m,
                             bound=str(F(1, K**theta))))
    return rows
