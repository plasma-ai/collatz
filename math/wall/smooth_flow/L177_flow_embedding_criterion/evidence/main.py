#!/usr/bin/env python3
"""Evidence for L177 (flow-embedding criterion).

The criterion itself is exact mathematics (see _proof.md); this leg
machine-checks everything in the statement that a machine can
decide.

What this checks
----------------
1. HYPOTHESIS CLASS, exact part: the endpoint identities
   f_C(0) = 0, f_C(-1) = -1, f_C'(0) = 1/2, f_C'(-1) = 3/2 as exact
   rational identities through the four symbolic trigonometric
   inputs (cos 0 = 1, sin 0 = 0, cos(-pi) = -1, sin(-pi) = 0; at
   integers sin(pi n) = 0 kills the pi-coefficient term of f_C'
   exactly), cross-checked against the integer identity
   f_C(n) = T(n) via tools.collatz_t.
2. HYPOTHESIS CLASS, certified part (interval arithmetic): the open
   preconditions the criterion consumes for f_C -- inf f_C' on
   [-1, 0] >= 0.303 > 0 (subdivided mean-value bound) and f_C > id
   on (-1, 0) by the three-zone certificate (attracting-end
   contraction RHO < 1, repelling-end expansion GP_END > 1, and a
   positive subdivided bound for f_C - id on the middle zone).
3. RIGIDITY-LEMMA INSTANCES: the commuting maps G = f_C^k
   (k = 1, 2, 3) with one-sided endpoint derivatives 2^(-k) and
   (3/2)^k are exactly the machine-instantiable cases of Lemmas A/B;
   their conclusions -- the clock shift laws s0(f^k(x)) = s0(x) + k
   and s1(f^k(x)) = s1(x) + k -- are checked as certified enclosure
   containments at the basepoint -1/2.
4. CANONICAL-INTERPOLATION FAILURE (the mechanism of the
   corollary): between the basepoint -1/2 and the pin X_HI the two
   clocks advance by certifiably DIFFERENT amounts
   (s0-increment enclosure strictly above the s1-increment
   enclosure), so the s0-canonical interpolation
   F^t = s0^(-1)(s0 + t) -- which any embedding would have to agree
   with by Lemma A -- fails multiplier-faithfulness at the
   repelling end, exactly as the criterion predicts from
   osc(E) > 0.
5. THE COROLLARY'S CONSUMED FLOOR, re-proven from scratch:
   E(X_HI) - E(X_LO) >= 0.00398479854300 > 3.984e-3 > 0 as an exact
   Fraction comparison of fresh certified enclosure endpoints (the
   L171 floor, re-derived here on the same interval layer), which
   is the single certified input the corollary consumes: E is not
   constant, so by the criterion f_C admits no interpolating
   semiflow.

Exact integer/Fraction arithmetic only; interval endpoints are
exact dyadic rationals with documented outward rounding
(util/interval.py); floats appear in display strings only.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~25 s (--quick, one pass at 224 working bits, stop radius
2^-64); the default full mode repeats the whole certified pass at
320 bits with stop radius 2^-96, ~95 s total.
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tools import Checker, collatz_t, evidence_parser

from util import interval
from util.clocks import (
    Clocks,
    f_at_integer,
    f_cf,
    fp,
    fpp,
    inf_mean_value,
    shortcut_t,
)

HALF = Fraction(1, 2)
QUARTER = Fraction(1, 4)

# exact dyadic pins, as in the L171 evidence (inputs, not claims)
X_BASE = Fraction(-1, 2)
X_HI = Fraction(-8451, 32768)
X_LO = Fraction(-201409, 524288)

# the corollary's consumed floor (frozen quotable of L171, PROVEN
# against fresh enclosure endpoints by exact Fraction comparison)
Q_FLOOR = Fraction("0.00398479854300")


def fp_at_integer(n):
    """f_C'(n) as an exact rational: f_C'(x) = 1 - cos(pi x)/2
    + (pi (2x+1)/4) sin(pi x), and at integers sin(pi n) = 0
    exactly (symbolic input), so the pi-carrying term vanishes and
    f_C'(n) = 1 - (-1)^n / 2."""
    return 1 - Fraction(-1 if n % 2 else 1, 2)


def certify(checker, tag, stop_bits, prec_bits):
    """One certified pass: the open preconditions, the iterate
    shift laws, the interpolation-failure margin, and the
    corollary's floor."""
    interval.set_precision(prec_bits)
    clocks = Clocks(stop_bits)

    # -- check 2: the open preconditions of the hypothesis class ----
    checker.check(
        f"{tag} attracting end segment: RHO < 1 and Q_LO > 0 "
        f"(RHO <= {float(clocks.RHO):.6f})",
        clocks.RHO < 1 and clocks.Q_LO > 0)
    checker.check(
        f"{tag} repelling end segment: GP_END > 1 "
        f"(GP_END >= {float(clocks.GP_END):.6f})",
        clocks.GP_END > 1)

    def gap(X):
        return (1 - (2 * X + 1) * interval.cos_pi(X)) * QUARTER

    def gap_prime(X):
        return fp(X) - 1

    mid_inf = inf_mean_value(gap, gap_prime,
                             Fraction(-63, 64), Fraction(-1, 64), 1024)
    checker.check(
        f"{tag} f_C > id on the middle zone "
        f"(inf f_C - id >= {float(mid_inf):.6f} > 0)",
        mid_inf > 0)

    fp_inf = inf_mean_value(fp, fpp, -1, 0, 1024)
    checker.check(
        f"{tag} f_C' > 0 on [-1, 0] with inf >= 0.303 "
        f"(certified inf >= {float(fp_inf):.8f})",
        fp_inf >= Fraction("0.303"))

    # -- clock enclosures at the pins --------------------------------
    points = {}
    for name, x in (("base", X_BASE), ("hi", X_HI), ("lo", X_LO)):
        thin = interval.IV.exact(x)
        points[name] = (clocks.s0(thin), clocks.s1(thin))
    e_hi = points["hi"][0] - points["hi"][1]
    e_lo = points["lo"][0] - points["lo"][1]

    # -- check 3: rigidity-lemma instances G = f^k at the basepoint --
    X = interval.IV.exact(X_BASE)
    for k in (1, 2, 3):
        X = f_cf(X)
        s0_k, s1_k = clocks.s0(X), clocks.s1(X)
        checker.check(
            f"{tag} Lemma A instance G = f^{k} (lambda = 2^-{k}): "
            f"s0(f^{k}(-1/2)) - s0(-1/2) - {k} contains 0",
            (s0_k - points["base"][0] - k).contains(0))
        checker.check(
            f"{tag} Lemma B instance G = f^{k} (mu = (3/2)^{k}): "
            f"s1(f^{k}(-1/2)) - s1(-1/2) - {k} contains 0",
            (s1_k - points["base"][1] - k).contains(0))

    # -- check 4: canonical-interpolation failure --------------------
    d0 = points["hi"][0] - points["base"][0]
    d1 = points["hi"][1] - points["base"][1]
    print(f"  {tag} clock increments -1/2 -> X_HI: "
          f"ds0 in [{float(d0.lo):.12f}, {float(d0.hi):.12f}], "
          f"ds1 in [{float(d1.lo):.12f}, {float(d1.hi):.12f}]")
    checker.check(
        f"{tag} canonical s0-interpolation is not s1-faithful: "
        f"ds0 > ds1 certified (gap >= {float(d0.lo - d1.hi):.2e})",
        d0.lo > d1.hi)

    # -- check 5: the corollary's consumed floor ---------------------
    c_floor = e_hi.lo - e_lo.hi
    checker.check(
        f"{tag} corollary floor: E(X_HI) - E(X_LO) >= "
        f"0.00398479854300 > 3.984e-3 > 0 (E not constant)",
        c_floor >= Q_FLOOR > Fraction("0.003984"))
    print(f"  {tag} verdict chain: osc(E) > 0 certified, so by the "
          f"criterion f_C admits no interpolating semiflow")


def main():
    arguments = evidence_parser(
        "Verify L177: hypothesis-class membership of f_C (exact "
        "endpoint data + certified open preconditions), the "
        "commuting-iterate instances of the rigidity lemmas, the "
        "canonical-interpolation failure, and the corollary's "
        "consumed floor."
    ).parse_args()
    checker = Checker()

    # check 1: exact endpoint identities and integer agreement
    checker.check(
        "exact endpoint values: f_C(0) = 0 and f_C(-1) = -1",
        f_at_integer(0) == 0 and f_at_integer(-1) == -1)
    checker.check(
        "exact endpoint multipliers: f_C'(0) = 1/2 and f_C'(-1) = 3/2",
        fp_at_integer(0) == HALF and fp_at_integer(-1) == Fraction(3, 2))
    agree = (all(f_at_integer(n) == collatz_t(n) for n in range(1, 201))
             and all(f_at_integer(n) == shortcut_t(n)
                     for n in range(-200, 201)))
    checker.check(
        "f_C(n) = T(n) on integers (tools.collatz_t, 1..200; parity "
        "formula, -200..200)", agree)

    # checks 2-5: certified pass (identical claims in both modes;
    # full mode re-proves everything at raised precision)
    certify(checker, "[p224]", stop_bits=64, prec_bits=224)
    if not arguments.quick:
        certify(checker, "[p320]", stop_bits=96, prec_bits=320)

    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
