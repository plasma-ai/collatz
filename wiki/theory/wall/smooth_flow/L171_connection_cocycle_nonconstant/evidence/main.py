#!/usr/bin/env python3
"""Evidence for L171 (connection cocycle non-constant).

What this checks
----------------
1. INTEGER AGREEMENT: Chamberland's extension
   f_C(x) = x + 1/4 - ((2x+1)/4) cos(pi x) restricts on the
   integers to the shortcut map T -- exact rational identity using
   cos(pi n) = (-1)^n, cross-checked against tools.collatz_t on
   1..200 and against the parity formula on -200..200.
2. PRECONDITIONS (certified interval arithmetic): inf f_C' on
   [-1, 0] is >= 0.303 > 0 (subdivided mean-value evaluation), and
   f_C > id on (-1, 0) by the three-zone certificate: contraction
   RHO < 1 on the attracting end segment, expansion GP_END > 1 on
   the repelling end segment (mirror coordinates), and a subdivided
   positive lower bound for f_C(x) - x = (1 - (2x+1) cos(pi x))/4
   on the middle zone [-63/64, -1/64].
3. END-SEGMENT CONSTANTS: M2 >= sup |f_C''| on the attracting end
   segment and M2G >= sup |g''| on the repelling one (g the mirror
   conjugate), feeding the two telescoped-Koenigs tail lemmas; the
   symmetry f_C''(-1 - x) = f_C''(x) is checked as an enclosure
   overlap smoke.
4. CLOCK ENCLOSURES AT THE PINS: certified enclosures of the two
   Koenigs clocks s0, s1 and the cocycle E = s0 - s1 at the exact
   dyadic pins X_HI = -8451/32768, X_LO = -201409/524288 and the
   basepoint -1/2 (attracting side: forward orbit to the stop
   radius plus explicit tail; repelling side: verified
   interval-Newton pullback to the stop radius plus explicit tail
   -- strict containment N(V) inside V proves existence and
   uniqueness of every backward step).
5. SMOKE TESTS: both clock functional equations
   s(f_C(x)) = s(x) + 1 and E-invariance hold as enclosure
   overlaps at the basepoint.
6. THE CERTIFICATE: the statement's frozen constants re-proven by
   exact Fraction comparison of enclosure endpoints --
   osc(E) >= E(X_HI) - E(X_LO) >= 0.00398479854300 > 3.984e-3,
   the strict dip chain E(X_LO) < E(-1/2) < E(X_HI) with margins
   >= 0.00393744645322 and >= 0.0000473520897855, and the
   both-signs corollary in repelling log-multiplier units,
   log(3/2)(E(-1/2) - E(X_LO)) >= 0.00159649715182 > 0 >
   -0.0000191996202040 >= log(3/2)(E(-1/2) - E(X_HI)).

Exact integer/Fraction arithmetic only; the interval endpoints are
exact dyadic rationals with documented outward rounding
(util/interval.py); no floats anywhere (floats appear in display
strings only). Deterministic. Exit 0 iff all checks pass.

Runtime: ~20 s (--quick); the default full mode re-runs the whole
pin certificate a second time at raised working precision (320
bits, stop radius 2^-96) and re-proves every frozen constant there
too, ~80 s total.
"""

from __future__ import annotations

import os
import sys
from fractions import Fraction
from typing import Any

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from util import interval
from util.interval import IV, hull, log_iv

from tools import Checker, collatz_t, evidence_parser

HALF = Fraction(1, 2)
QUARTER = Fraction(1, 4)


# ---------------------------------------------------------------- maps


def f_cf(X: Any) -> Any:
    """F_C over X in the cancellation-free rewrite f_C(x) = x (1 - cos(pi x)/2) + sin^2(pi x/2)/2 (exactly the literal formula, regrouped by the half-angle identity sin^2(pi x/2) = (1 - cos(pi x))/2; near 0 both summands are O(x)/O(x^2), so thin enclosures stay thin)."""
    return X * (1 - interval.cos_pi(X) * HALF) + interval.sin_pi(X * HALF).sq() * HALF


def fp(X: Any) -> Any:
    """f_C' over X: 1 - cos(pi x)/2 + (pi (2x+1)/4) sin(pi x)."""
    return (
        1
        - interval.cos_pi(X) * HALF
        + (interval.PI * (2 * X + 1) * QUARTER) * interval.sin_pi(X)
    )


def fpp(X: Any) -> Any:
    """f_C'' over X: pi sin(pi x) + (pi^2 (2x+1)/4) cos(pi x)."""
    return interval.PI * interval.sin_pi(X) + (
        interval.PI * interval.PI * (2 * X + 1) * QUARTER
    ) * interval.cos_pi(X)


def g_cf(U: Any) -> Any:
    """G(u) := f_C(u - 1) + 1 over U inside (0, 1), in the cancellation-free rewrite g(u) = u (1 + cos(pi u)/2) + sin^2(pi u/2)/2 (the mirror conjugate: cos(pi(u-1)) = -cos(pi u) exactly); evaluated through cos_pi/sin_pi at -u."""
    return U * (1 + interval.cos_pi(-U) * HALF) + interval.sin_pi(-U * HALF).sq() * HALF


def gp(U: Any) -> Any:
    """g'(u) = f_C'(u - 1) (exact shift)."""
    return fp(U - 1)


def gpp(U: Any) -> Any:
    """g''(u) = f_C''(u - 1) (exact shift)."""
    return fpp(U - 1)


def f_at_integer(n: Any) -> Any:
    """F_C(n) as an exact rational, via cos(pi n) = (-1)^n (one of the four symbolic trigonometric inputs)."""
    return Fraction(n) + QUARTER - Fraction(2 * n + 1, 4) * (-1) ** n


def shortcut_t(n: Any) -> Any:
    """The shortcut map T on the integers: (3n+1)/2 on odd, n/2 on even (the tools definition, stated verbatim so the identity can be checked on negative integers too)."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


# ------------------------------------------------- subdivided bounds


def inf_mean_value(func: Any, dfunc: Any, lo: Any, hi: Any, pieces: Any) -> Any:
    """Certified lower bound of func over [lo, hi]: smallest lower endpoint of the mean-value-form enclosure func(c) + dfunc(piece)(piece - c) over `pieces` adjacent subintervals -- quadratically tight near interior minima."""
    lo, hi = Fraction(lo), Fraction(hi)
    step = (hi - lo) / pieces
    worst = None
    for j in range(pieces):
        piece = IV(lo + j * step, lo + (j + 1) * step)
        c = IV.exact(piece.mid())
        val = (func(c) + dfunc(piece) * (piece - c)).lo
        if worst is None or val < worst:
            worst = val
    if not (worst is not None):
        raise AssertionError('check failed: worst is not None')
    return worst


def sup_abs(func: Any, lo: Any, hi: Any, pieces: Any) -> Any:
    """Certified upper bound of sup |func| over [lo, hi]."""
    lo, hi = Fraction(lo), Fraction(hi)
    step = (hi - lo) / pieces
    best = Fraction(0)
    for j in range(pieces):
        piece = IV(lo + j * step, lo + (j + 1) * step)
        best = max(best, func(piece).abs_hi())
    return best


# ------------------------------------------------ the clock machinery


class Clocks:
    """Certified evaluators of the two Koenigs clocks of f_C on (-1, 0), telescoped to the end segments with explicit tail bounds (the two tail lemmas of _proof.md).

    Attracting end (s0): forward orbit x_k until x_N in
    [-R_STOP, 0); |f(u) - u/2| <= (M2/2) u^2 on the end segment
    gives the per-step ratio window [Q_LO, RHO] with RHO < 1 and
    |tail| <= M2 r / ((1 - RHO)(1 - M2 r)).

    Repelling end (s1): backward orbit u_k (verified interval-Newton
    preimages under g) until u_M in (0, R_STOP]; |g(u) - 3u/2| <=
    (M2G/2) u^2 gives inf g' >= GP_END := 3/2 - M2G R_END > 1 on the
    end segment, backward contraction SIGMA = 1/GP_END < 1, and
    |tail| <= (y/(1-y)) (SIGMA/(1-SIGMA)) with y = (M2G/3) r.
    """

    def __init__(self, stop_bits: Any, end_pieces: Any = 64) -> None:
        """Initialize the instance."""
        self.R_END = Fraction(1, 64)
        self.R_STOP = Fraction(1, 2**stop_bits)
        if not (self.R_STOP <= self.R_END):
            raise AssertionError('check failed: self.R_STOP <= self.R_END')

        self.M2 = sup_abs(fpp, -self.R_END, 0, end_pieces)
        self.RHO = HALF + self.M2 * self.R_END / 2
        self.Q_LO = HALF - self.M2 * self.R_END / 2
        if not (self.RHO < 1):
            raise AssertionError('attracting contraction certificate failed')
        if not (self.Q_LO > 0):
            raise AssertionError('attracting positivity certificate failed')

        self.M2G = sup_abs(gpp, 0, self.R_END, end_pieces)
        self.GP_END = Fraction(3, 2) - self.M2G * self.R_END
        self.SIGMA = 1 / self.GP_END
        if not (self.GP_END > 1):
            raise AssertionError('repelling expansion certificate failed')
        if not ((self.M2G / 3) * self.R_STOP < 1):
            raise AssertionError('check failed: (self.M2G / 3) * self.R_STOP < 1')

        r = self.R_STOP
        t0 = self.M2 * r / ((1 - self.RHO) * (1 - self.M2 * r))
        self.TAIL0 = IV(-t0, t0)
        y = self.M2G * r / 3
        t1 = (y / (1 - y)) * (self.SIGMA / (1 - self.SIGMA))
        self.TAIL1 = IV(-t1, t1)

    # -- attracting side ----------------------------------------------
    def s0(self, X: Any, max_iter: Any = 4000) -> Any:
        """Certified enclosure of s0 over thin X inside (-1, 0): (N log 2 + log(-X_N) + TAIL0) / (-log 2) once X_N is inside the stop segment.

        Every intermediate enclosure must stay in (-1, 0) -- violations raise, nothing is absorbed.
        """
        if not (X.lo > -1 and X.hi < 0):
            raise ValueError('input must be strictly inside (-1, 0)')
        n = 0
        while not X.lo >= -self.R_STOP:
            X = f_cf(X)
            n += 1
            if not (X.lo > -1 and X.hi < 0):
                raise ArithmeticError(f'enclosure left (-1,0) at step {n}')
            if n > max_iter:
                raise ArithmeticError('attracting contraction stalled')
        return (n * interval.LOG2 + log_iv(-X) + self.TAIL0) / (-interval.LOG2)

    # -- repelling side -----------------------------------------------
    @staticmethod
    def _g_seed(target: Any) -> Any:
        """Dyadic Newton approximation of g^{-1}(target) -- candidate SEEDING only, soundness-irrelevant (low-precision series midpoints; the certified containment below is the proof)."""
        pi_mid = interval.PI.mid()
        fbits = interval.PREC_BITS + 8
        v = target * Fraction(2, 3)  # multiplier-exact start
        for _ in range(64):
            # one series evaluation at pi(v-1); the shifts
            # cos(pi v) = -cos(pi(v-1)), sin(pi v) = -sin(pi(v-1))
            # are exact identities
            s1v, c1v = interval.sin_cos_approx(pi_mid * (v - 1), fbits)
            sh = interval.sin_cos_approx(pi_mid * v / 2, fbits)[0]
            gv = v * (1 - c1v / 2) + sh * sh / 2
            gpv = 1 - c1v / 2 + pi_mid * (2 * v - 1) / 4 * s1v
            step = (gv - target) / gpv
            v = interval.round_down(v - step)
            if not 0 < v < 1:
                raise ArithmeticError('Newton seed escaped (0, 1)')
            if abs(step) < Fraction(1, 1 << (interval.PREC_BITS - 16)):
                break
        return v

    def _g_inv(self, U: Any, max_tries: Any = 48) -> Any:
        """Verified enclosure of g^{-1}(U) for U inside (0, 1) by the parametrized interval Newton operator N(V) = m - (g(m) - U) / g'(V), m a point of V: strict containment N(V) inside V with g'(V) > 0 proves that every u in U has exactly one preimage in V and that all those preimages lie in N(V) (existence by the IVT -- without a sign change of g - u across V, monotonicity forces N(V) out of V; uniqueness by strict monotonicity; enclosure by the mean value form).

        The candidate box is seeded by the dyadic Newton above and inflated until verified; two tightening passes follow. Every failure raises.
        """
        v = self._g_seed(U.mid())
        delta = max(U.width() * 2, Fraction(1, 1 << (interval.PREC_BITS - 24)))
        for _ in range(max_tries):
            V = IV(max(v - delta, v / 2), v + delta)
            G = gp(V)
            if G.lo > 0:
                m = IV.exact(V.mid())
                N = m - (g_cf(m) - U) / G
                if N.strictly_inside(V):
                    for _ in range(2):
                        Vr = N.intersect(V)
                        Gr = gp(Vr)
                        if not Gr.lo > 0:
                            break
                        m = IV.exact(Vr.mid())
                        N = (m - (g_cf(m) - U) / Gr).intersect(N)
                        V = Vr
                    if not (N.lo > 0 and N.hi < 1):
                        raise ArithmeticError('preimage left (0, 1)')
                    return N
            delta *= 8
        raise ArithmeticError(f'interval Newton containment failed: {U}')

    def s1(self, X: Any, max_pullback: Any = 8000) -> Any:
        """Certified enclosure of s1 over thin X inside (-1, 0): (M log(3/2) + log(U_M) + TAIL1) / log(3/2) once the backward orbit U_M of U_0 = X + 1 is inside the stop segment."""
        if not (X.lo > -1 and X.hi < 0):
            raise ValueError('input must be strictly inside (-1, 0)')
        U = X + 1
        m = 0
        while not U.hi <= self.R_STOP:
            U = self._g_inv(U)
            m += 1
            if not (U.lo > 0 and U.hi < 1):
                raise ArithmeticError(f'enclosure left (0,1) at pullback {m}')
            if m > max_pullback:
                raise ArithmeticError('backward contraction stalled')
        return (m * interval.LOG32 + log_iv(U) + self.TAIL1) / interval.LOG32


# ---------------------------------------------------------- constants

# exact dyadic pins (inputs, not claims: ANY pins with disjoint
# E-enclosures certify a floor; these sit near the cocycle's argmax /
# argmin along the s0-clock period from the basepoint -1/2)
X_BASE = Fraction(-1, 2)
X_HI = Fraction(-8451, 32768)  # = -270432 / 2^20
X_LO = Fraction(-201409, 524288)  # = -402818 / 2^20

# the statement's frozen constants (floor/ceil-truncated quotables,
# PROVEN against the enclosure endpoints by exact Fraction comparison)
Q_FLOOR = Fraction('0.00398479854300')  # osc floor, time units
Q_MLO = Fraction('0.00393744645322')  # E(-1/2) - E(X_LO)
Q_MHI = Fraction('0.0000473520897855')  # E(X_HI) - E(-1/2)
Q_BRIEF_POS = Fraction('0.00159649715182')  # log(3/2) m_lo
Q_BRIEF_NEG = Fraction('-0.0000191996202040')  # -log(3/2) m_hi


def certify(checker: Checker, tag: Any, stop_bits: Any, prec_bits: Any) -> None:
    """One full certificate pass at the given working precision and stop radius: preconditions, clock enclosures, smokes, and the frozen-constant comparisons."""
    interval.set_precision(prec_bits)
    clocks = Clocks(stop_bits)

    checker.check(
        f'{tag} attracting end segment: RHO < 1 and Q_LO > 0 '
        f'(M2 <= {float(clocks.M2):.6f}, RHO <= {float(clocks.RHO):.6f})',
        clocks.RHO < 1 and clocks.Q_LO > 0,
    )
    checker.check(
        f'{tag} repelling end segment: GP_END > 1 '
        f'(M2G <= {float(clocks.M2G):.6f}, '
        f'GP_END >= {float(clocks.GP_END):.6f})',
        clocks.GP_END > 1,
    )

    # f > id on the middle zone [-63/64, -1/64]: the exact identity
    # f_C(x) - x = (1 - (2x+1) cos(pi x)) / 4
    def gap(X: Any) -> Any:
        return (1 - (2 * X + 1) * interval.cos_pi(X)) * QUARTER

    def gap_prime(X: Any) -> Any:
        return fp(X) - 1

    mid_inf = inf_mean_value(gap, gap_prime, Fraction(-63, 64), Fraction(-1, 64), 1024)
    checker.check(
        f'{tag} f_C > id on the middle zone (inf f_C - id >= {float(mid_inf):.6f} > 0)',
        mid_inf > 0,
    )

    fp_inf = inf_mean_value(fp, fpp, -1, 0, 1024)
    checker.check(
        f"{tag} f_C' > 0 on [-1, 0] with inf >= 0.303 "
        f'(certified inf >= {float(fp_inf):.8f})',
        fp_inf >= Fraction('0.303'),
    )

    # f'' symmetry about -1/2 (smoke): f''(-1 - x) = f''(x)
    probe = IV(Fraction(-3, 16), Fraction(-1, 8))
    sym, sym_mirror = fpp(probe), fpp(-1 - probe)
    checker.check(
        f"{tag} f_C'' symmetry about -1/2 (enclosures overlap)",
        hull(sym, sym_mirror).width() < sym.width() + sym_mirror.width(),
    )

    # clock enclosures at the pins (one s0/s1 evaluation per point)
    points = {}
    for name, x in (('base', X_BASE), ('hi', X_HI), ('lo', X_LO)):
        thin = IV.exact(x)
        points[name] = (clocks.s0(thin), clocks.s1(thin))
    e_base, e_hi, e_lo = (points[k][0] - points[k][1] for k in ('base', 'hi', 'lo'))
    for name, enc in (('E(-1/2)', e_base), ('E(X_HI)', e_hi), ('E(X_LO)', e_lo)):
        print(
            f'  {tag} {name} in [{float(enc.lo):.17f}, '
            f'{float(enc.hi):.17f}] (width ~ {float(enc.width()):.2e})'
        )

    # smokes: functional equations and E-invariance at the basepoint
    x_next = f_cf(IV.exact(X_BASE))
    s0_next, s1_next = clocks.s0(x_next), clocks.s1(x_next)
    checker.check(
        f'{tag} s0 functional equation gap contains 0',
        (s0_next - points['base'][0] - 1).contains(0),
    )
    checker.check(
        f'{tag} s1 functional equation gap contains 0',
        (s1_next - points['base'][1] - 1).contains(0),
    )
    checker.check(
        f'{tag} E invariance gap contains 0', ((s0_next - s1_next) - e_base).contains(0)
    )

    # the certificate: exact Fraction comparisons of endpoints
    c_floor = e_hi.lo - e_lo.hi
    m_lo = e_base.lo - e_lo.hi
    m_hi = e_hi.lo - e_base.hi
    checker.check(
        f'{tag} osc floor: E(X_HI) - E(X_LO) >= 0.00398479854300 > 3.984e-3',
        c_floor >= Q_FLOOR > Fraction('0.003984'),
    )
    checker.check(
        f'{tag} dip chain, low side: E(-1/2) - E(X_LO) >= 0.00393744645322 > 3.93e-3',
        m_lo >= Q_MLO > Fraction('0.00393'),
    )
    checker.check(
        f'{tag} dip chain, high side: E(X_HI) - E(-1/2) >= 0.0000473520897855 > 4.7e-5',
        m_hi >= Q_MHI > Fraction('0.000047'),
    )

    # both-signs corollary in repelling log-multiplier units:
    # E_A(x) := log(3/2) (E(-1/2) - E(x))
    ea_lo_pin = interval.LOG32 * (e_base - e_lo)
    ea_hi_pin = interval.LOG32 * (e_base - e_hi)
    checker.check(
        f'{tag} both signs, positive pin: E_A(X_LO) >= 0.00159649715182 > 0',
        ea_lo_pin.lo >= Q_BRIEF_POS > 0,
    )
    checker.check(
        f'{tag} both signs, negative pin: E_A(X_HI) <= -0.0000191996202040 < 0',
        ea_hi_pin.hi <= Q_BRIEF_NEG < 0,
    )

    # certified pin times on the s0-clock from the basepoint (prose
    # values on the claim page; not statement-load-bearing)
    t_lo = points['lo'][0] - points['base'][0]
    t_hi = points['hi'][0] - points['base'][0]
    print(
        f'  {tag} pin times from -1/2: t(X_LO) ~ {float(t_lo.mid()):.10f},'
        f' t(X_HI) ~ {float(t_hi.mid()):.10f}'
    )


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L171: the connection cocycle E = s0 - s1 of '
        "Chamberland's extension f_C on [-1, 0] is non-constant, "
        'with certified oscillation floor and both-signs dip chain.'
    ).parse_args()
    checker = Checker()

    # leg 1: f_C = T on the integers (exact rational identity)
    agree_pos = all(f_at_integer(n) == collatz_t(n) for n in range(1, 201))
    agree_all = all(f_at_integer(n) == shortcut_t(n) for n in range(-200, 201))
    checker.check(
        'f_C(n) = T(n) on integers (tools.collatz_t, 1..200; '
        'parity formula, -200..200)',
        agree_pos and agree_all,
    )

    # legs 2-6: the certificate pass (identical claims in both modes;
    # full mode re-proves everything at raised precision)
    certify(checker, '[p224]', stop_bits=64, prec_bits=224)
    if not arguments.quick:
        certify(checker, '[p320]', stop_bits=96, prec_bits=320)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
