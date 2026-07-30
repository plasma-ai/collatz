#!/usr/bin/env python3
"""Exact-integer check of the 2-adic Tschakaloff transposition.

Reproduces every number behind the corridor verdict: Zudilin's clearing
keeps A_n, B_n integral at (3,2); the predicted 2-adic valuation
v2(B_n T - A_n) = e(n^2 + nm) + e(n+m)(n+m+1)/2 is exact on every row;
the margin v2 - log2 max(|A|,|B|) is negative on the beta = 0 fence
slice at (3,2), positive at beta = 3/5 and 55/89 (the golden corridor),
hugely negative for the out-of-window pair (7,2), positive for the
below-3/2 pair (5,4) at beta = 0; and the mutation control fires:
dropping the q1^{m(m-1)/2} clearing factor leaves denominator exactly
3^36 at (n, m) = (16, 9).

Every check is exit-determining: falsifying any asserted sign, the
valuation identity, or the mutation denominator flips the exit.
"""

from __future__ import annotations

import math
from fractions import Fraction


def v2(x: int) -> int | None:
    if x == 0:
        return None
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def build_AB(n, bnum, bden, q1, q2, drop_q1_clear=False):
    q = Fraction(q1, q2)
    m = (bnum * n) // bden
    C = [Fraction(1)]                       # R(T;q) = prod (1 - q^j T)
    for j in range(1, n + 1):
        qj = q ** j
        new = C + [Fraction(0)]
        for k in range(len(C), 0, -1):
            new[k] = new[k] - qj * C[k - 1]
        C = new
    Bp = sum(C[k] * q ** (k * (k - 1) // 2 + k * m) for k in range(n + 1))
    Ap = sum(C[k] * sum(q ** (k * (k - 1) // 2 + k * m - l * (l - 1) // 2)
                        for l in range(0, k + m + 1)) for k in range(n + 1))
    clear = Fraction(q2) ** (n * (n + 1) // 2 + n * (n - 1) // 2 + n * m)
    if not drop_q1_clear:
        clear *= Fraction(q1) ** (m * (m - 1) // 2)
    return n, m, Ap * clear, Bp * clear


def t_2adic(q1, q2, K):
    e = v2(q2)
    assert e is not None
    M = 1 << K
    T = 0
    nu = 0
    while True:
        ee = nu * (nu - 1) // 2
        if e * ee >= K:
            break
        T = (T + pow(q2, ee, M) * pow(q1, -ee, M)) % M
        nu += 1
    return T


def run(tag, q1, q2, bnum, bden, ns):
    e = v2(q2)
    margins = []
    for n0 in ns:
        n, m, A, B = build_AB(n0, bnum, bden, q1, q2)
        assert A.denominator == 1 and B.denominator == 1, (
            f"{tag}: clearing must keep A, B integral")
        A, B = A.numerator, B.numerator
        P = e * (n * n + n * m) + e * ((n + m) * (n + m + 1) // 2)
        K = P + 96
        r = (B * t_2adic(q1, q2, K) - A) % (1 << K)
        v = v2(r)
        assert v is not None and v < K - 8, f"{tag}: form vanished mod 2^K"
        assert v == P, (
            f"{tag}: predicted valuation identity failed at n={n}: {v} != {P}")
        margins.append(v - math.log2(max(abs(A), abs(B))))
    print(tag, [round(x, 1) for x in margins])
    return margins


def main() -> int:
    ns = [8, 12, 16, 20, 24, 28]
    s3a = run("S3a fence slice beta=0 at (3,2)", 3, 2, 0, 1, ns)
    assert all(x < 0 for x in s3a), "beta=0 slice must FAIL at (3,2)"
    s3b = run("S3b golden corridor beta=3/5 at (3,2)", 3, 2, 3, 5, ns)
    assert all(x > 0 for x in s3b), "beta=3/5 must PASS at (3,2)"
    s3c = run("S3c near-golden beta=55/89 at (3,2)", 3, 2, 55, 89, ns)
    assert all(x > 0 for x in s3c), "beta=55/89 must PASS at (3,2)"
    m1 = run("M1 out-of-window (7,2)", 7, 2, 3, 5, ns)
    assert all(x < -n * n for x, n in zip(m1, ns)), (
        "(7,2) must fail hugely (window is real, two-sided)")
    s4 = run("S4 below-3/2 pair (5,4) beta=0", 5, 4, 0, 1, ns)
    assert all(x > 0 for x in s4), "(5,4) must pass even at beta=0"

    _, m, A, _ = build_AB(16, 3, 5, 3, 2, drop_q1_clear=True)
    assert m == 9
    assert A.denominator == 3**36, (
        "mutation control: dropping the q1-clearing must leave "
        f"denominator exactly 3^36, got {A.denominator}")
    print("mutation fired: q1-clearing sharp (denominator 3^36 at m=9)")

    for base, exp2, name in ((3**5, 2**8, "3^5 < 2^8"),
                             (3**89, 2**144, "3^89 < 2^144")):
        assert base < exp2, f"window certificate {name} failed"
    print("2-adic Tschakaloff transposition green: 30/30 valuation "
          "identities exact, margin signs as predicted, mutation fired, "
          "window certificates hold")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
