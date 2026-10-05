"""Parametrized certified clock machinery for the deformation family
f_h = f_C + h sin^2(pi x), h an exact dyadic quadratic in t = 2x + 1.

Instantiates, per map, the machinery proven green in the L171
evidence -- cancellation-free interval forms, subdivided certified
bounds, telescoped Koenigs clocks with explicit tail lemmas
(attracting side: forward orbit; repelling side: verified
interval-Newton pullback) -- and adds certified enclosures of the
clock DERIVATIVES via the multiplicative tail-factor lemmas of the
L178 proof page:

    s0'(x) = A_0 prod_{k<N} f'(x_k) / ((-x_N) B_0 log 2),
    s1'(x) = A_1 / (prod_{j<=M} g'(u_j) u_M B_1 log(3/2)),

with |log A_0| <= eps_0 = 2 M2 r / ((1 - RHO)(1 - 2 M2 r)) and
|log A_1| <= eps_1 = (2/3) M2G r SIGMA / ((1 - SIGMA)(1 - (2/3)
M2G r)) at stop radius r, and B_0, B_1 the value-tail factors
exp(TAIL0), exp(TAIL1). All tail factors are enclosed by the exact
rational bounds [1 - e, 1/(1 - e)] containing [exp(-e), exp(e)].

Exact Fraction arithmetic with outward dyadic rounding throughout
(util/interval.py); no floats in any decided value.
"""

from fractions import Fraction

from util import interval
from util.interval import IV, log_iv

HALF = Fraction(1, 2)
QUARTER = Fraction(1, 4)


# ------------------------------------------------------- base map f_C

def f_cf(X):
    """f_C over X in the cancellation-free rewrite
    f_C(x) = x (1 - cos(pi x)/2) + sin^2(pi x/2)/2."""
    return (X * (1 - interval.cos_pi(X) * HALF)
            + interval.sin_pi(X * HALF).sq() * HALF)


def fp(X):
    """f_C' over X: 1 - cos(pi x)/2 + (pi (2x+1)/4) sin(pi x)."""
    return (1 - interval.cos_pi(X) * HALF
            + (interval.PI * (2 * X + 1) * QUARTER) * interval.sin_pi(X))


def fpp(X):
    """f_C'' over X: pi sin(pi x) + (pi^2 (2x+1)/4) cos(pi x)."""
    return (interval.PI * interval.sin_pi(X)
            + (interval.PI * interval.PI * (2 * X + 1) * QUARTER)
            * interval.cos_pi(X))


def g_cf(U):
    """g(u) := f_C(u - 1) + 1 over U inside (0, 1), cancellation-free
    (mirror conjugate; cos(pi(u-1)) = -cos(pi u) exactly)."""
    return (U * (1 + interval.cos_pi(-U) * HALF)
            + interval.sin_pi(-U * HALF).sq() * HALF)


def f_at_integer(n):
    """f_C(n) as an exact rational, via cos(pi n) = (-1)^n."""
    return Fraction(n) + QUARTER - Fraction(2 * n + 1, 4) * (-1 if n % 2 else 1)


def shortcut_t(n):
    """The shortcut map T on the integers."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


# ----------------------------------------------- the deformed family

class MapH:
    """f_h = f_C + h sin^2(pi x) with h(x) = A + B t + C t^2 in the
    exact dyadic affine variable t = 2x + 1 (h quadratic; A, B, C
    exact rationals). h = 0 gives the undeformed instance f_C."""

    def __init__(self, A, B, C):
        self.A, self.B, self.C = Fraction(A), Fraction(B), Fraction(C)

    def h(self, X):
        T = 2 * X + 1
        return self.A + T * (self.B + self.C * T)

    def h_exact(self, x):
        t = 2 * Fraction(x) + 1
        return self.A + t * (self.B + self.C * t)

    def hp(self, X):
        """h'(x) = 2 dh/dt = 2 (B + 2 C t)."""
        return 2 * (self.B + 2 * self.C * (2 * X + 1))

    def hpp(self):
        """h''(x) = 8 C (constant)."""
        return 8 * self.C

    def f(self, X):
        return f_cf(X) + self.h(X) * interval.sin_pi(X).sq()

    def fp(self, X):
        s, c = interval.sin_pi(X), interval.cos_pi(X)
        return (fp(X) + self.hp(X) * s.sq()
                + 2 * interval.PI * self.h(X) * s * c)

    def fpp(self, X):
        s, c = interval.sin_pi(X), interval.cos_pi(X)
        return (fpp(X) + self.hpp() * s.sq()
                + 4 * interval.PI * self.hp(X) * s * c
                + 2 * interval.PI * interval.PI * self.h(X)
                * (c.sq() - s.sq()))

    def g(self, U):
        """g_h(u) = f_h(u - 1) + 1; the deformation term is
        h(u - 1) sin^2(pi (u - 1)) with sin(pi(u - 1)) evaluated
        directly at u - 1 in (-1, 0)."""
        V = U - 1
        return g_cf(U) + self.h(V) * interval.sin_pi(V).sq()

    def gp(self, U):
        return self.fp(U - 1)

    def gpp(self, U):
        return self.fpp(U - 1)


# ------------------------------------------------- subdivided bounds

def inf_mean_value(func, dfunc, lo, hi, pieces):
    """Certified lower bound of func over [lo, hi] by the
    mean-value-form enclosure on adjacent subintervals."""
    lo, hi = Fraction(lo), Fraction(hi)
    step = (hi - lo) / pieces
    worst = None
    for j in range(pieces):
        piece = IV(lo + j * step, lo + (j + 1) * step)
        c = IV.exact(piece.mid())
        val = (func(c) + dfunc(piece) * (piece - c)).lo
        if worst is None or val < worst:
            worst = val
    assert worst is not None
    return worst


def sup_abs(func, lo, hi, pieces):
    """Certified upper bound of sup |func| over [lo, hi]."""
    lo, hi = Fraction(lo), Fraction(hi)
    step = (hi - lo) / pieces
    best = Fraction(0)
    for j in range(pieces):
        piece = IV(lo + j * step, lo + (j + 1) * step)
        best = max(best, func(piece).abs_hi())
    return best


def seed_eval(m, v, pi_lo):
    """Low-precision (64-bit dyadic) midpoint approximations of
    (g_h(v), g_h'(v)) at v in (0, 1) -- Newton SEEDING only,
    soundness-irrelevant (every certified value goes through the
    full-precision interval enclosures)."""
    rd = interval.round_down
    x = v - 1
    s, c = interval.sin_cos_approx(rd(pi_lo * x, 64))
    hx = rd(m.A + (2 * x + 1) * (m.B + m.C * (2 * x + 1)), 64)
    s2 = rd(s * s, 64)
    g = rd(x + QUARTER - (2 * x + 1) * c / 4 + hx * s2, 64) + 1
    gp = rd(1 - c / 2 + pi_lo * (2 * x + 1) * s / 4
            + 2 * (m.B + 2 * m.C * (2 * x + 1)) * s2
            + 2 * pi_lo * hx * s * c, 64)
    return g, gp


def exp_pm(e):
    """Exact rational enclosure of [exp(-e), exp(e)] for a rational
    0 <= e < 1: [1 - e, 1/(1 - e)] (since 1 - e <= exp(-e) and
    exp(e) <= 1/(1 - e) on [0, 1))."""
    e = Fraction(e)
    assert 0 <= e < 1
    return IV(1 - e, 1 / (1 - e))


# ------------------------------------------------ the clock machinery

class ClocksP:
    """Certified evaluators of the two Koenigs clocks of a family
    member f_h on (-1, 0), with optional certified DERIVATIVE
    enclosures (the tail-factor lemmas of the L178 proof page).

    Value tails as in the L171 evidence, per map: attracting
    |tail| <= M2 r / ((1 - RHO)(1 - M2 r)); repelling
    |tail| <= (y/(1-y)) (SIGMA/(1-SIGMA)) with y = (M2G/3) r."""

    def __init__(self, m, stop_bits, end_pieces=64):
        self.m = m
        self.R_END = Fraction(1, 64)
        self.R_STOP = Fraction(1, 2 ** stop_bits)
        assert self.R_STOP <= self.R_END
        self._pi_lo = interval.round_down(interval.PI.mid(), 64)
        self._chain = []

        self.M2 = sup_abs(m.fpp, -self.R_END, 0, end_pieces)
        self.RHO = HALF + self.M2 * self.R_END / 2
        self.Q_LO = HALF - self.M2 * self.R_END / 2
        assert self.RHO < 1, "attracting contraction certificate failed"
        assert self.Q_LO > 0, "attracting positivity certificate failed"

        self.M2G = sup_abs(m.gpp, 0, self.R_END, end_pieces)
        self.GP_END = Fraction(3, 2) - self.M2G * self.R_END
        self.SIGMA = 1 / self.GP_END
        assert self.GP_END > 1, "repelling expansion certificate failed"
        assert (self.M2G / 3) * self.R_STOP < 1

        r = self.R_STOP
        t0 = self.M2 * r / ((1 - self.RHO) * (1 - self.M2 * r))
        self.TAIL0 = IV(-t0, t0)
        y = self.M2G * r / 3
        t1 = (y / (1 - y)) * (self.SIGMA / (1 - self.SIGMA))
        self.TAIL1 = IV(-t1, t1)

        # derivative tail factors (L178 _proof.md, tail-factor lemmas)
        assert 2 * self.M2 * r < 1 and Fraction(2, 3) * self.M2G * r < 1
        eps0 = 2 * self.M2 * r / ((1 - self.RHO) * (1 - 2 * self.M2 * r))
        eps1 = (Fraction(2, 3) * self.M2G * r * self.SIGMA
                / ((1 - self.SIGMA) * (1 - Fraction(2, 3) * self.M2G * r)))
        self.A0 = exp_pm(eps0)
        self.A1 = exp_pm(eps1)
        self.B0 = exp_pm(t0)
        self.B1 = exp_pm(t1)

    # -- attracting side ----------------------------------------------
    def s0(self, X, deriv=False, max_iter=4000):
        """Certified enclosure of s0 over X inside (-1, 0); with
        deriv=True also a certified enclosure of s0' over X (the
        f'(x_k) interval product along the same orbit).

        Boxes of positive width advance by the mean-value form
        f(X) inside f(c) + f'(X)(X - c) at the midpoint c, so the
        orbit-box width scales by sup |f'| <= ~1 per step; the direct
        interval image f(X) would instead grow the width by the sum
        of the expression's partial magnitudes (> 1 near x = -1/2)
        and blow up the f' product."""
        if not (X.lo > -1 and X.hi < 0):
            raise ValueError("input must be strictly inside (-1, 0)")
        n = 0
        prod = IV.exact(Fraction(1))
        while not X.lo >= -self.R_STOP:
            if X.width() > 0:
                fpX = self.m.fp(X)
                if deriv:
                    prod = prod * fpX
                c = IV.exact(X.mid())
                X = self.m.f(c) + fpX * (X - c)
            else:
                if deriv:
                    prod = prod * self.m.fp(X)
                X = self.m.f(X)
            n += 1
            if not (X.lo > -1 and X.hi < 0):
                raise ArithmeticError(f"enclosure left (-1,0) at step {n}")
            if n > max_iter:
                raise ArithmeticError("attracting contraction stalled")
        val = ((n * interval.LOG2 + log_iv(-X) + self.TAIL0)
               / (-interval.LOG2))
        if not deriv:
            return val
        if not prod.lo > 0:
            raise ArithmeticError("f' product lost positivity")
        der = self.A0 * prod / ((-X) * self.B0 * interval.LOG2)
        return val, der

    # -- repelling side -----------------------------------------------
    def _g_seed(self, target, hint=None):
        """Dyadic Newton approximation of g_h^{-1}(target) --
        candidate seeding only, soundness-irrelevant (the certified
        containment below is the proof). Targets above 2^-40 use the
        low-precision seed_eval Newton; deep-tail targets (below the
        64-bit evaluator's relative resolution) fall back to
        full-precision midpoint Newton with a relative stop."""
        v = hint if hint is not None else target * Fraction(2, 3)
        if target >= Fraction(1, 1 << 40):
            v = interval.round_down(v, 64)
            tiny = Fraction(1, 1 << 48)
            for _ in range(60):
                g, gp = seed_eval(self.m, v, self._pi_lo)
                step = (g - target) / gp
                v = interval.round_down(v - step, 64)
                if not 0 < v < 1:
                    raise ArithmeticError("Newton seed escaped (0, 1)")
                if abs(step) < tiny:
                    break
            return v
        for _ in range(60):
            Vm = IV.exact(v)
            step = (self.m.g(Vm).mid() - target) / self.m.gp(Vm).mid()
            v = interval.round_down(v - step)
            if not 0 < v < 1:
                raise ArithmeticError("Newton seed escaped (0, 1)")
            if abs(step) < v * Fraction(1, 1 << 52):
                break
        return v

    def _g_inv(self, U, hint=None, max_tries=48):
        """Verified enclosure of g_h^{-1}(U) for U inside (0, 1) by
        the parametrized interval Newton operator (strict
        containment N(V) inside V with g' > 0 proves existence and
        uniqueness of every preimage; every failure raises). The
        initial radius min(2^-44, v/16) sits above the seed's Newton
        tolerance at every scale; refinement passes run only while
        the enclosure is materially wider than the target's."""
        v = self._g_seed(U.mid(), hint=hint)
        delta = max(U.width() * 2, min(Fraction(1, 1 << 44), v / 16))
        tiny_ref = Fraction(1, 1 << (interval.PREC_BITS - 40))
        for _ in range(max_tries):
            V = IV(max(v - delta, v / 2), v + delta)
            G = self.m.gp(V)
            if G.lo > 0:
                mm = IV.exact(V.mid())
                N = mm - (self.m.g(mm) - U) / G
                if N.strictly_inside(V):
                    for _ in range(2):
                        if N.width() <= U.width() + tiny_ref:
                            break
                        Vr = N.intersect(V)
                        Gr = self.m.gp(Vr)
                        if not Gr.lo > 0:
                            break
                        mm = IV.exact(Vr.mid())
                        N = (mm - (self.m.g(mm) - U) / Gr).intersect(N)
                        V = Vr
                    if not (N.lo > 0 and N.hi < 1):
                        raise ArithmeticError("preimage left (0, 1)")
                    return N
            delta *= 8
        raise ArithmeticError(f"interval Newton containment failed: {U}")

    def s1(self, X, deriv=False, max_pullback=8000):
        """Certified enclosure of s1 over X inside (-1, 0); with
        deriv=True also a certified enclosure of s1' over X (the
        g'(u_j) interval product along the verified pullback). The
        previous call's pullback midpoints seed this call's Newton
        iterations (hints only -- adjacent cover targets have nearby
        preimage chains; soundness is the containment proof)."""
        if not (X.lo > -1 and X.hi < 0):
            raise ValueError("input must be strictly inside (-1, 0)")
        U = X + 1
        n = 0
        prod = IV.exact(Fraction(1))
        prev = self._chain
        mids = []
        while not U.hi <= self.R_STOP:
            U = self._g_inv(U, hint=prev[n] if n < len(prev) else None)
            mids.append(U.mid())
            if deriv:
                prod = prod * self.m.gp(U)
            n += 1
            if not (U.lo > 0 and U.hi < 1):
                raise ArithmeticError(f"enclosure left (0,1) at pullback {n}")
            if n > max_pullback:
                raise ArithmeticError("backward contraction stalled")
        self._chain = mids
        val = ((n * interval.LOG32 + log_iv(U) + self.TAIL1)
               / interval.LOG32)
        if not deriv:
            return val
        if not prod.lo > 0:
            raise ArithmeticError("g' product lost positivity")
        der = self.A1 / (prod * U * self.B1 * interval.LOG32)
        return val, der
