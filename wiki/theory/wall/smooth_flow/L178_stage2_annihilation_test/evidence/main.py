#!/usr/bin/env python3
"""Evidence for L178 (stage-2 annihilation test).

What this checks
----------------
1. EXACT ADMISSIBILITY (statement (0), exact part): the deformation
   term h*(x) sin^2(pi x) vanishes to second order at every integer
   (sin(pi n) = 0 is a symbolic input), so f_h* agrees with f_C --
   and hence with the shortcut map T -- on the integers, with the
   exact endpoint multipliers f_h*'(0) = 1/2, f_h*'(-1) = 3/2;
   checked as exact rational identities, cross-checked against
   tools.collatz_t.
2. CERTIFIED PRECONDITIONS for f_h* (statement (0), open part):
   inf f_h*' > 0 on [-1, 0] (subdivided mean-value bound) and
   f_h* > id on (-1, 0) by the three-zone certificate (per-map
   attracting contraction RHO < 1, repelling expansion GP_END > 1,
   positive subdivided middle-zone bound for f_h* - id).
3. STAGE-1 REGRESSION: the identical parametric machinery at h = 0
   re-proves L171's certified floor and dip-chain inequalities at
   the three exact dyadic pins (consistency of the parametrization;
   the floor itself is CITED from L171's frozen quotables).
4. SMOKES: both clock functional equations s(f_h*(x)) = s(x) + 1
   and E-invariance at the basepoint -1/2, for f_h*.
5. THE KILL (statements (a), (b)): an adaptive interval box cover
   of [-1/2, up(f_h*(-1/2))] (a superset of one full s0-period;
   sup/inf over one period are global by exact f-invariance of
   E_h*), each box enclosed by the mean-value form
   E(m) + E'(box)(box - m) with certified clock-derivative
   enclosures (the tail-factor lemmas of _proof.md), bisected until
   each E-enclosure is narrower than TOL = 2.2e-4; then
   U := max sup-endpoint - min inf-endpoint over boxes as an EXACT
   Fraction, and the decided chain, all exact rational comparisons:
   U <= 0.000249547 (the statement's frozen quotable)
     < 0.00398479854300 (<= osc(E), L171's frozen floor quotable),
   and in brief units log(3/2) U <= 0.000101183 < 0.00159649715182
   (L171's certified positive pin) through outward interval
   multiplication.

Exact integer/Fraction arithmetic only; interval endpoints are
exact dyadic rationals with documented outward rounding
(util/interval.py); floats appear in display strings only.
Deterministic, single process. Exit 0 iff all checks pass.

Runtime: ~65 s (--quick: 96 working bits, cover stop radius 2^-20,
h = 0 pins at 224 bits with stop 2^-64); the default full mode adds
a second pass at 160 bits with cover stop 2^-30 and pins at 320
bits with stop 2^-96, ~6 min total.
"""

from __future__ import annotations

import os
import sys
from fractions import Fraction
from typing import Any

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from util import interval
from util.clocks import (
    ClocksP,
    MapH,
    f_at_integer,
    inf_mean_value,
    shortcut_t,
)
from util.interval import IV

from tools import Checker, collatz_t, evidence_parser

HALF = Fraction(1, 2)
QUARTER = Fraction(1, 4)

# the frozen exact dyadic Chebyshev coefficients of h*
N0 = Fraction(-144658706413, 2**40)
N1 = Fraction(-6973250902, 2**40)
N2 = Fraction(-23341701541, 2**40)
# monomial form in t = 2x + 1 (exact at degree 2: T_2 = 2t^2 - 1)
H_STAR = (N0 - N2, N1, 2 * N2)

# pins (inputs, not claims), as in the L171 evidence
X_BASE = Fraction(-1, 2)
X_HI = Fraction(-8451, 32768)
X_LO = Fraction(-201409, 524288)

# frozen quotables: the kill (this statement) and the consumed
# stage-1 constants (L171's statement), all decided as exact
# Fraction comparisons against certified enclosure endpoints
Q_KILL = Fraction('0.000249547')
Q_KILL_BRIEF = Fraction('0.000101183')
Q_FLOOR = Fraction('0.00398479854300')
Q_MLO = Fraction('0.00393744645322')
Q_MHI = Fraction('0.0000473520897855')
Q_BRIEF_POS = Fraction('0.00159649715182')

TOL_E = Fraction(22, 100000)  # per-box E-enclosure width target
MAX_BOXES = 4000
MIN_BOX_WIDTH = Fraction(1, 2**24)


def fp_at_integer(n: Any) -> Any:
    """F_h'(n) = f_C'(n) = 1 - (-1)^n / 2 exactly: both deformation terms of f_h' carry a factor sin(pi n) = 0 (symbolic input)."""
    return 1 - Fraction(-1 if n % 2 else 1, 2)


def enclose_e_box(clk: Any, X: Any) -> Any:
    """Certified enclosure of E over the box X by the mean-value form E(m) + E'(X)(X - m): thin clock values at the midpoint, certified derivative enclosures over the whole box."""
    m = IV.exact(X.mid())
    s0m = clk.s0(m)
    s1m = clk.s1(m)
    _, s0d = clk.s0(X, deriv=True)
    _, s1d = clk.s1(X, deriv=True)
    return (s0m - s1m) + (s0d - s1d) * (X - m)


def kill_cover(
    clk: Any, lo: Any, hi: Any, checker: Checker, tag: Any, seeds: Any = 224
) -> Any:
    """Adaptive cover of [lo, hi]: bisect until every E-enclosure is narrower than TOL_E; return the exact cover bound U.

    A failed enclosure on a wide box (an orbit enclosure escaping its domain) only triggers bisection -- boxes are accepted solely on a successful certified enclosure -- and the width floor turns persistent failure into a raise.
    """
    step = (Fraction(hi) - Fraction(lo)) / seeds
    stack = [
        IV(Fraction(lo) + j * step, Fraction(lo) + (j + 1) * step) for j in range(seeds)
    ]
    sup_e = None
    inf_e = None
    boxes = 0
    worst = Fraction(0)
    while stack:
        X = stack.pop()
        try:
            enc = enclose_e_box(clk, X)
        except ArithmeticError:
            if X.width() < MIN_BOX_WIDTH:
                raise
            mid = X.mid()
            stack.append(IV(X.lo, mid))
            stack.append(IV(mid, X.hi))
            continue
        if enc.width() > TOL_E:
            if X.width() < MIN_BOX_WIDTH:
                raise ArithmeticError('cover hit the width floor')
            mid = X.mid()
            stack.append(IV(X.lo, mid))
            stack.append(IV(mid, X.hi))
            continue
        boxes += 1
        if boxes > MAX_BOXES:
            raise ArithmeticError('cover exceeded the box budget')
        worst = max(worst, enc.width())
        sup_e = enc.hi if sup_e is None else max(sup_e, enc.hi)
        inf_e = enc.lo if inf_e is None else min(inf_e, enc.lo)
    if sup_e is None or inf_e is None:
        raise AssertionError('cover produced no valid boxes')
    u = sup_e - inf_e
    print(
        f'  {tag} cover: {boxes} boxes over [{float(lo):.6f}, '
        f'{float(hi):.6f}], worst E-enclosure width '
        f'{float(worst):.6e}, U = {float(u):.17e}'
    )
    checker.check(f'{tag} cover completed within budget', boxes <= MAX_BOXES)
    return u


def certify(
    checker: Checker,
    tag: Any,
    prec_bits: Any,
    cover_stop: Any,
    reg_prec: Any,
    reg_stop: Any,
) -> None:
    """One full certified pass: cover, preconditions and smokes at prec_bits working bits and cover stop radius 2^-cover_stop; the stage-1 regression pins at reg_prec bits and stop 2^-reg_stop (the pin quotables carry slack of a few units in the twelfth digit, so they need the deep-tail settings; the cover only needs per-box enclosures below TOL_E)."""
    interval.set_precision(prec_bits)
    mh = MapH(*H_STAR)
    m0 = MapH(0, 0, 0)

    # -- check 2: certified preconditions for f_h* -------------------
    clk = ClocksP(mh, cover_stop)
    if not (
        clk.R_STOP <= clk.R_END
        and (clk.M2G / 3) * clk.R_STOP < 1
        and 2 * clk.M2 * clk.R_STOP < 1
        and Fraction(2, 3) * clk.M2G * clk.R_STOP < 1
    ):
        raise AssertionError('ClocksP stop-radius preconditions failed')
    checker.check(
        f'{tag} f_h* attracting end: RHO < 1 and Q_LO > 0 '
        f'(M2 <= {float(clk.M2):.6f}, RHO <= {float(clk.RHO):.6f})',
        clk.RHO < 1 and clk.Q_LO > 0,
    )
    checker.check(
        f'{tag} f_h* repelling end: GP_END > 1 '
        f'(M2G <= {float(clk.M2G):.6f}, '
        f'GP_END >= {float(clk.GP_END):.6f})',
        clk.GP_END > 1,
    )

    def gap_h(X: Any) -> Any:
        return (1 - (2 * X + 1) * interval.cos_pi(X)) * QUARTER + mh.h(
            X
        ) * interval.sin_pi(X).sq()

    def gap_h_prime(X: Any) -> Any:
        return mh.fp(X) - 1

    mid_inf = inf_mean_value(
        gap_h, gap_h_prime, Fraction(-63, 64), Fraction(-1, 64), 512
    )
    checker.check(
        f'{tag} f_h* > id on the middle zone '
        f'(inf f_h* - id >= {float(mid_inf):.6f} > 0)',
        mid_inf > 0,
    )

    fp_inf = inf_mean_value(mh.fp, mh.fpp, -1, 0, 512)
    checker.check(
        f"{tag} f_h*' > 0 on [-1, 0] (certified inf >= {float(fp_inf):.8f})", fp_inf > 0
    )

    # -- check 3: stage-1 regression at h = 0 (deep pins) ------------
    interval.set_precision(reg_prec)
    reg = ClocksP(m0, reg_stop)
    pts = {}
    for name, x in (('base', X_BASE), ('hi', X_HI), ('lo', X_LO)):
        thin = IV.exact(x)
        pts[name] = (reg.s0(thin), reg.s1(thin))
    e_base, e_hi, e_lo = (pts[k][0] - pts[k][1] for k in ('base', 'hi', 'lo'))
    interval.set_precision(prec_bits)
    checker.check(
        f'{tag} regression (h = 0, p{reg_prec}): floor re-passes '
        f'E(X_HI) - E(X_LO) >= 0.00398479854300',
        e_hi.lo - e_lo.hi >= Q_FLOOR,
    )
    checker.check(
        f'{tag} regression (h = 0, p{reg_prec}): dip chain re-passes '
        f'(margins >= 0.00393744645322, >= 0.0000473520897855)',
        e_base.lo - e_lo.hi >= Q_MLO and e_hi.lo - e_base.hi >= Q_MHI,
    )

    # -- check 4: smokes for f_h* at the basepoint -------------------
    x0 = IV.exact(X_BASE)
    s0_0, s1_0 = clk.s0(x0), clk.s1(x0)
    x1 = mh.f(x0)
    s0_1, s1_1 = clk.s0(x1), clk.s1(x1)
    checker.check(
        f'{tag} f_h* s0 functional equation gap contains 0',
        (s0_1 - s0_0 - 1).contains(0),
    )
    checker.check(
        f'{tag} f_h* s1 functional equation gap contains 0',
        (s1_1 - s1_0 - 1).contains(0),
    )
    checker.check(
        f'{tag} f_h* E invariance gap contains 0',
        ((s0_1 - s1_1) - (s0_0 - s1_0)).contains(0),
    )

    # -- check 5: the kill -------------------------------------------
    hi_end = mh.f(IV.exact(X_BASE)).hi
    u = kill_cover(clk, X_BASE, hi_end, checker, tag)
    checker.check(
        f'{tag} KILL (time units): U <= 0.000249547 '
        f'(exact Fraction comparison; U/floor ~ '
        f'{float(u / Q_FLOOR):.4f})',
        u <= Q_KILL,
    )
    checker.check(
        f'{tag} KILL vs stage-1 floor: 0.000249547 < 0.00398479854300 <= osc(E) (L171)',
        Q_KILL < Q_FLOOR,
    )
    brief = (interval.LOG32 * u).hi
    checker.check(
        f'{tag} KILL (brief units): log(3/2) U <= 0.000101183 '
        f'< 0.00159649715182 (L171 positive pin)',
        brief <= Q_KILL_BRIEF and Q_KILL_BRIEF < Q_BRIEF_POS,
    )


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L178: the quadratic slope-faithful deformation f_h* '
        'has certified connection modulus osc(E_h*) <= 0.000249547, '
        "strictly below L171's certified floor, both unit "
        'conventions.'
    ).parse_args()
    checker = Checker()

    # check 1: exact admissibility (symbolic double zeros)
    mh = MapH(*H_STAR)
    checker.check(
        'exact endpoint values: f_h*(0) = 0 and f_h*(-1) = -1 '
        '(deformation term vanishes: sin(pi n) = 0 symbolically)',
        f_at_integer(0) == 0
        and f_at_integer(-1) == -1
        and mh.h_exact(0) * 0 == 0
        and mh.h_exact(-1) * 0 == 0,
    )
    checker.check(
        "exact endpoint multipliers: f_h*'(0) = 1/2, f_h*'(-1) = 3/2",
        fp_at_integer(0) == HALF and fp_at_integer(-1) == Fraction(3, 2),
    )
    agree = all(f_at_integer(n) == collatz_t(n) for n in range(1, 201)) and all(
        f_at_integer(n) == shortcut_t(n) for n in range(-200, 201)
    )
    checker.check(
        'f_h*(n) = f_C(n) = T(n) on integers (tools.collatz_t, '
        '1..200; parity formula, -200..200)',
        agree,
    )

    # checks 2-5: certified pass (identical claims in both modes;
    # full mode re-proves everything at raised precision)
    certify(checker, '[p96]', prec_bits=96, cover_stop=20, reg_prec=224, reg_stop=64)
    if not arguments.quick:
        certify(
            checker, '[p160]', prec_bits=160, cover_stop=30, reg_prec=320, reg_stop=96
        )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
