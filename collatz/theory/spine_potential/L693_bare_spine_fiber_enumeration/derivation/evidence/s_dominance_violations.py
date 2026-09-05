#!/usr/bin/env python3
"""Exact S-dominance violations on greedy L(6), and the certified window.

Two legs, both exact standard-library integer / Fraction arithmetic:

  (1) the four recorded violating pairs, each re-derived from 3^K by the
      literal band inequalities (B) and the exact comparison
      0 < 7*2^A - 6*3^K < 2^{A_prev};
  (2) the window certification: every K with
      0 < 7*2^A - 6*3^K < 2^{A-19} yields a CONSECUTIVE greedy pair
      (K-12, K) violating S-dominance -- clauses (a)-(e) by exact
      rational interval arithmetic on rho = 3^K/2^A.

No floating-point value decides any verdict; every check is exit-determining.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F

Q0 = 6
BAND_LO, BAND_HI = F(8, 7), F(7, 6)
VIOLATIONS = [                        # (A_prev, K_prev, A, K)
    (450229, 284063, 450248, 284075),
    (752223, 474600, 752242, 474612),
    (1054217, 665137, 1054236, 665149),
    (1356211, 855674, 1356230, 855686),
]


def height(p3: int) -> int:
    """A with 2^A <= p3 < 2^{A+1}, certified by the sandwich."""
    a = p3.bit_length() - 1
    assert (1 << a) <= p3 < (1 << (a + 1))
    return a


def banded(p3: int, a: int) -> bool:
    """Clause (B) at Q0 = 6, literal."""
    m = 1 << a
    return ((Q0 + 2) * m < (Q0 + 1) * p3) and (Q0 * p3 <= (Q0 + 1) * m)


def leg_violations() -> list[str]:
    bad: list[str] = []
    for a0, k0, a1, k1 in VIOLATIONS:
        p0, p1 = pow(3, k0), pow(3, k1)
        h0, h1 = height(p0), height(p1)
        s1 = 7 * (1 << a1) - 6 * p1
        # every intervening K must fail the band test -- consecutiveness
        interior = []
        p = p0 * 3
        for k in range(k0 + 1, k1):
            if banded(p, height(p)):
                interior.append(k)
            p *= 3
        ok = (h0 == a0 and h1 == a1 and banded(p0, a0) and banded(p1, a1)
              and not interior and a1 - a0 == 19 and 0 < s1 < (1 << a0))
        print(f"pair ({a0},{k0}) -> ({a1},{k1}): Q=6 both ends, A-gap={a1-a0}, "
              f"interior band hits={interior}, S_next bits={s1.bit_length()}, "
              f"0 < S_next < 2^{a0}: {0 < s1 < (1 << a0)}")
        if not ok:
            bad.append(f"violation_{k1}")
    return bad


def normalise(lo: F, hi: F) -> tuple[F, F, int]:
    m = 0
    while lo * 2**m < 1:
        m += 1
    while lo * 2**m >= 2:
        m -= 1
    lo2, hi2 = lo * 2**m, hi * 2**m
    assert 1 <= lo2 < 2 and 1 < hi2 <= 2
    return lo2, hi2, m


def leg_window() -> list[str]:
    bad: list[str] = []
    lo, hi = F(7 * 2**19 - 1, 6 * 2**19), F(7, 6)
    inside = lambda a, b: a > BAND_LO and b <= BAND_HI
    outside = lambda a, b: b <= BAND_LO or a > BAND_HI

    print(f"(a) K banded: rho window ({float(lo):.12f}, {float(hi):.12f}) inside "
          f"the 6-band: {inside(lo, hi)}")
    if not inside(lo, hi):
        bad.append("clause_a")

    r_lo, r_hi = lo * F(2**19, 3**12), hi * F(2**19, 3**12)
    n_lo, n_hi, m = normalise(r_lo, r_hi)
    print(f"(d) A(K)-A(K-12)=19: rho*2^19/3^12 in ({float(r_lo):.12f}, "
          f"{float(r_hi):.12f}), rescaling exponent {m} (must be 0): {m == 0}")
    if m != 0:
        bad.append("clause_d")
    print(f"(b) K-12 banded: normalised interval inside the 6-band: "
          f"{inside(n_lo, n_hi)}")
    if not inside(n_lo, n_hi):
        bad.append("clause_b")

    for j in range(1, 12):
        a, b, _ = normalise(lo / F(3**j), hi / F(3**j))
        ok = outside(a, b)
        print(f"(c) j={j:2d}: rho_(K-{j}) in ({float(a):.9f}, {float(b):.9f}) "
              f"outside the 6-band: {ok}")
        if not ok:
            bad.append(f"clause_c_{j}")

    print("(e) 0 < S_K < 2^{A-19} = 2^{A(K-12)} is the hypothesis itself, "
          "given (d)")
    print(f"(f) window length in rho = {hi - lo} > 0: {hi - lo > 0}")
    if hi - lo <= 0:
        bad.append("clause_f")

    for _, _, a1, k1 in VIOLATIONS:      # each violation satisfies the hypothesis
        rho = F(pow(3, k1), 1 << a1)
        ok = lo < rho < hi
        print(f"    K={k1}: rho inside the certified window: {ok}")
        if not ok:
            bad.append(f"window_membership_{k1}")
    return bad


def main() -> int:
    failures = leg_violations() + leg_window()
    print("four exact violations reproduced and the window certified"
          if not failures else f"FAILURES: {failures}")
    print("DONE deep_violations" if not failures else "FAILED deep_violations")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
