#!/usr/bin/env python3
"""CONVERGE's own independent re-derivation of the 2.15 attack's load-bearing
numbers.  Nothing here is imported from, or shares a series decomposition
with, the attack engines.

Independence choices, deliberately different from phase_wall.py and
independent_wall_check.py (both of which use ln2 = 2*atanh(1/3) and
ln(3/2) = 2*atanh(1/5) with the same geometric tail):

  ln 2 = 2*atanh(1/5) + 2*atanh(1/7)
  ln 3 = 4*atanh(1/5) + 2*atanh(1/7)

(check: 2*atanh(1/5) = ln(3/2), 2*atanh(1/7) = ln(4/3); their sum is ln 2 and
2*ln(3/2) + ln(4/3) = ln 3.)  A second, code-independent cross-check uses
libmpdec via the decimal module.

The certificate target is restated from scratch, not copied:
  Delta = 2^A - 3^K > 2^(A-74)
  <=> 1 - 2^(-d) > 2^(-74)          with d := A - K*log2(3), 3^K = 2^(A-d)
  <=> 2^d * (1 - 2^(-74)) > 1
  <=> d > -log2(1 - 2^(-74)) =: d_min.
We bound d_min from ABOVE rigorously and d from BELOW rigorously, then compare.
"""

from __future__ import annotations

import decimal
import math
import sys
from fractions import Fraction

A = 325919355854421968365
K = 205632218873398596256

FAIL = 0


def check(name: str, ok: bool, detail: str) -> None:
    global FAIL
    if not ok:
        FAIL += 1
    print(f"[{'OK' if ok else 'FAIL'}] {name}: {detail}")


def atanh_bracket(t: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """Rigorous [lo, hi] for atanh(t), 0 < t < 1.

    atanh(t) = sum_{n>=0} t^(2n+1)/(2n+1).  All terms positive, so the partial
    sum is a lower bound.  The omitted tail is
      sum_{n>=terms} t^(2n+1)/(2n+1) <= t^(2*terms+1)/(2*terms+1) * 1/(1-t^2).
    """
    assert 0 < t < 1
    t2 = t * t
    power = t
    partial = Fraction(0)
    for n in range(terms):
        partial += power / (2 * n + 1)
        power *= t2
    tail = power / (2 * terms + 1) / (1 - t2)
    return partial, partial + tail


def main() -> int:
    # ---------------------------------------------------------------- #
    # 1.  d = A - K*log2(3), by an independent atanh decomposition.
    # ---------------------------------------------------------------- #
    TERMS = 120
    a5_lo, a5_hi = atanh_bracket(Fraction(1, 5), TERMS)
    a7_lo, a7_hi = atanh_bracket(Fraction(1, 7), TERMS)

    ln2_lo, ln2_hi = 2 * a5_lo + 2 * a7_lo, 2 * a5_hi + 2 * a7_hi
    ln3_lo, ln3_hi = 4 * a5_lo + 2 * a7_lo, 4 * a5_hi + 2 * a7_hi

    # sanity: the decomposition reproduces the standard constants
    check(
        "J0 decomposition sanity ln2 ~ 0.693147, ln3 ~ 1.098612",
        abs(float(ln2_lo) - math.log(2)) < 1e-12
        and abs(float(ln3_lo) - math.log(3)) < 1e-12,
        f"ln2={float(ln2_lo):.15f} ln3={float(ln3_lo):.15f}",
    )

    lam_lo = ln3_lo / ln2_hi          # <= log2(3)
    lam_hi = ln3_hi / ln2_lo          # >= log2(3)
    check(
        "J1 log2(3) bracket brackets the float value",
        float(lam_lo) <= math.log2(3) <= float(lam_hi)
        and lam_hi - lam_lo < Fraction(1, 10**80),
        f"width < {float(lam_hi - lam_lo):.3e}",
    )

    d_lo = A - K * lam_hi             # <= d
    d_hi = A - K * lam_lo             # >= d
    check(
        "J2 corner exponent gap d = A - K*log2(3) is positive",
        d_lo > 0,
        f"d in [{float(d_lo):.12e}, {float(d_hi):.12e}], "
        f"bracket width {float(d_hi - d_lo):.3e}",
    )

    # ---------------------------------------------------------------- #
    # 2.  d_min = -log2(1 - 2^-74), bounded from ABOVE rigorously.
    #     For 0 < u < 1:  -ln(1-u) = sum_{j>=1} u^j/j <= u/(1-u).
    #     So d_min = -ln(1-u)/ln2 <= (u/(1-u))/ln2_lo   with u = 2^-74.
    # ---------------------------------------------------------------- #
    u = Fraction(1, 2**74)
    d_min_hi = (u / (1 - u)) / ln2_lo
    check(
        "J3 threshold d_min = -log2(1-2^-74) bounded above",
        d_min_hi > 0,
        f"d_min <= {float(d_min_hi):.12e}",
    )

    delta_ok = d_lo > d_min_hi
    check(
        "J4 INDEPENDENT CERTIFICATE  Delta = 2^A - 3^K > 2^(A-74)",
        delta_ok,
        f"d_lo/d_min_hi = {float(d_lo / d_min_hi):.6f} (needs > 1)",
    )

    # How much slack does the exponent 74 actually have?
    # Delta = 2^A (1 - 2^-d) ~ 2^A * d*ln2, so Delta ~ 2^(A - E) with
    # E = -log2(d*ln2).  Report E to show how tight the "74" is.
    E_approx = -math.log2(float(d_lo) * math.log(2))
    check(
        "J5 tightness of the exponent 74 (informational)",
        True,
        f"Delta ~ 2^(A - {E_approx:.4f}); the certificate needs E < 74",
    )

    # ---------------------------------------------------------------- #
    # 3.  Cross-check d with libmpdec (a different implementation entirely).
    # ---------------------------------------------------------------- #
    decimal.getcontext().prec = 200
    dl3 = decimal.Decimal(3).ln()
    dl2 = decimal.Decimal(2).ln()
    d_dec = decimal.Decimal(A) - decimal.Decimal(K) * (dl3 / dl2)
    agree = abs(d_dec - decimal.Decimal(float(d_lo))) < decimal.Decimal("1e-30")
    check(
        "J6 libmpdec cross-check of d agrees to 1e-30",
        agree,
        f"d(decimal) = {d_dec:.12e}",
    )

    # ---------------------------------------------------------------- #
    # 4.  The weighted-binomial scarcity chain, re-derived from its rule.
    #     C(A,K) <= (1+x)^A / x^K at x = 5/3  =>  C(A,K) <= 2^(3A)/(3^(A-K) 5^K)
    #     Need 3^(A-K) 5^K > 2^(2A+74).
    #     Using 3 > 2^(19/12) and 5 > 2^(37/16): suffices that
    #       (19/12)(A-K) + (37/16)K > 2A + 74, i.e. x48: 76(A-K)+111K > 96A+3552,
    #       i.e. 35K - 20A - 3552 > 0.
    # ---------------------------------------------------------------- #
    check("J7 3^12 > 2^19", 3**12 > 2**19, f"3^12-2^19 = {3**12 - 2**19}")
    check("J8 5^16 > 2^37", 5**16 > 2**37, f"5^16-2^37 = {5**16 - 2**37}")
    margin = 35 * K - 20 * A - 3552
    check(
        "J9 48x-scaled exponent margin 35K-20A-3552 > 0",
        margin > 0 and 76 * (A - K) + 111 * K - (96 * A + 3552) == margin,
        f"margin = {margin}",
    )

    # Fully independent route to the same conclusion: the entropy bound with
    # a DIFFERENT pivot rational than the attack's 1261/2000.
    p = Fraction(63, 100)                     # K/A ~ 0.630953...
    check(
        "J10 K/A > 63/100 exactly",
        100 * K > 63 * A,
        f"100K - 63A = {100 * K - 63 * A}",
    )
    pl_lo, _ = atanh_bracket_log(p, TERMS)
    ql_lo, _ = atanh_bracket_log(1 - p, TERMS)
    H_hi = -(p * pl_lo + (1 - p) * ql_lo) / ln2_lo    # >= H(63/100) in bits
    ent_margin = A * (1 - H_hi) - 74
    check(
        "J11 entropy route: H(63/100) < 1 and A*(1-H) - 74 > 0",
        H_hi < 1 and ent_margin > 0,
        f"H <= {float(H_hi):.9f}; spare bits > {float(ent_margin):.6e}",
    )

    # ---------------------------------------------------------------- #
    # 5.  Balanced-block no-wrap margin, re-derived from the stated rule.
    # ---------------------------------------------------------------- #
    check("J12 3^200 < 2^317 (so log2 3 < 317/200)", 3**200 < 2**317, "exact")
    worst = 200 * ((A + 1) // 2) + 117 * ((K + 1) // 2)
    rhs = 200 * (A - 74)
    check(
        "J13 balanced no-wrap: 200*ceil(A/2) + 117*ceil(K/2) < 200*(A-74)",
        worst < rhs,
        f"scaled margin = {rhs - worst}",
    )

    # ---------------------------------------------------------------- #
    # 6.  Canonical 92-block data, re-derived.
    # ---------------------------------------------------------------- #
    qa, ra = divmod(A, 92)
    qk, rk = divmod(K, 92)
    blocks = [(qa + (i < ra), qk + (i < rk)) for i in range(92)]
    ok = (
        sum(x for x, _ in blocks) == A
        and sum(y for _, y in blocks) == K
        and blocks[-1] == (3542601694069804003, 2235132813841289089)
        and all(1 <= k <= a - 2 for a, k in blocks)
        and len(blocks) - 1 == 91
    )
    check(
        "J14 canonical 92-block partition, admissibility included",
        ok,
        f"pivot={blocks[-1]}, dim={len(blocks) - 1}, (rA,rK)=({ra},{rk})",
    )

    # ---------------------------------------------------------------- #
    # 7.  (7,5) exemplar arithmetic, re-derived from the lead's own numbers.
    # ---------------------------------------------------------------- #
    P0, W, src = 44835377399, 203490, 31939
    avoid = P0 - src * W
    check(
        "J15 (7,5) union bound: P0 - 31939*203490 = 38336110289",
        avoid == 38336110289 and avoid * 1000 > 855 * P0,
        f"avoid = {avoid} ({avoid / P0:.9%} of phases)",
    )

    # ---------------------------------------------------------------- #
    # 8.  ADVERSARIAL: is N really odd and prime to 3?
    # ---------------------------------------------------------------- #
    check(
        "J16 N = 2^A - 3^K is odd and N mod 3 = 2 (units exist)",
        A % 2 == 1 and pow(2, A, 3) == 2,
        f"A odd = {A % 2 == 1}; 2^A mod 3 = {pow(2, A, 3)}",
    )

    print(f"\nchecks_failed={FAIL}")
    print(f"status={'pass' if FAIL == 0 else 'fail'}")
    return 0 if FAIL == 0 else 1


def atanh_bracket_log(x: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """ln(x) for 0 < x, via ln(x) = 2*atanh((x-1)/(x+1)); returns (lo, hi)."""
    if x == 1:
        return Fraction(0), Fraction(0)
    if x < 1:
        lo, hi = atanh_bracket_log(1 / x, terms)
        return -hi, -lo
    lo, hi = atanh_bracket((x - 1) / (x + 1), terms)
    return 2 * lo, 2 * hi


if __name__ == "__main__":
    sys.exit(main())
