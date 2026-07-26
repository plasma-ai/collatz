"""Certified clock machinery for the smooth-flow family evidence.

Verbatim the machinery proven green in the L171 evidence: the map
f_C and its derivatives in cancellation-free interval form, the
mirror conjugate g at the repelling end, subdivided certified
bounds, and the Clocks class -- certified evaluators of the two
Koenigs clocks s0, s1 with explicit telescoped tail lemmas
(attracting side: forward orbit; repelling side: verified
interval-Newton pullback). Exact Fraction arithmetic with outward
dyadic rounding throughout (util/interval.py); no floats in any
decided value.
"""

from fractions import Fraction

from util import interval
from util.interval import IV, log_iv

HALF = Fraction(1, 2)
QUARTER = Fraction(1, 4)


# ---------------------------------------------------------------- maps

def f_cf(X):
    """f_C over X in the cancellation-free rewrite
    f_C(x) = x (1 - cos(pi x)/2) + sin^2(pi x/2)/2 (exactly the
    literal formula, regrouped by the half-angle identity
    sin^2(pi x/2) = (1 - cos(pi x))/2; near 0 both summands are
    O(x)/O(x^2), so thin enclosures stay thin)."""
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
    """g(u) := f_C(u - 1) + 1 over U inside (0, 1), in the
    cancellation-free rewrite g(u) = u (1 + cos(pi u)/2)
    + sin^2(pi u/2)/2 (the mirror conjugate: cos(pi(u-1)) =
    -cos(pi u) exactly); evaluated through cos_pi/sin_pi at -u."""
    return (U * (1 + interval.cos_pi(-U) * HALF)
            + interval.sin_pi(-U * HALF).sq() * HALF)


def gp(U):
    """g'(u) = f_C'(u - 1) (exact shift)."""
    return fp(U - 1)


def gpp(U):
    """g''(u) = f_C''(u - 1) (exact shift)."""
    return fpp(U - 1)


def f_at_integer(n):
    """f_C(n) as an exact rational, via cos(pi n) = (-1)^n (one of
    the four symbolic trigonometric inputs)."""
    return Fraction(n) + QUARTER - Fraction(2 * n + 1, 4) * (-1) ** n


def shortcut_t(n):
    """The shortcut map T on the integers: (3n+1)/2 on odd, n/2 on
    even (the tools definition, stated verbatim so the identity can
    be checked on negative integers too)."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


# ------------------------------------------------- subdivided bounds

def inf_mean_value(func, dfunc, lo, hi, pieces):
    """Certified lower bound of func over [lo, hi]: smallest lower
    endpoint of the mean-value-form enclosure
    func(c) + dfunc(piece)(piece - c) over `pieces` adjacent
    subintervals -- quadratically tight near interior minima."""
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


# ------------------------------------------------ the clock machinery

class Clocks:
    """Certified evaluators of the two Koenigs clocks of f_C on
    (-1, 0), telescoped to the end segments with explicit tail
    bounds (the two tail lemmas of _proof.md).

    Attracting end (s0): forward orbit x_k until x_N in
    [-R_STOP, 0); |f(u) - u/2| <= (M2/2) u^2 on the end segment
    gives the per-step ratio window [Q_LO, RHO] with RHO < 1 and
    |tail| <= M2 r / ((1 - RHO)(1 - M2 r)).

    Repelling end (s1): backward orbit u_k (verified interval-Newton
    preimages under g) until u_M in (0, R_STOP]; |g(u) - 3u/2| <=
    (M2G/2) u^2 gives inf g' >= GP_END := 3/2 - M2G R_END > 1 on the
    end segment, backward contraction SIGMA = 1/GP_END < 1, and
    |tail| <= (y/(1-y)) (SIGMA/(1-SIGMA)) with y = (M2G/3) r."""

    def __init__(self, stop_bits, end_pieces=64):
        self.R_END = Fraction(1, 64)
        self.R_STOP = Fraction(1, 2 ** stop_bits)
        assert self.R_STOP <= self.R_END

        self.M2 = sup_abs(fpp, -self.R_END, 0, end_pieces)
        self.RHO = HALF + self.M2 * self.R_END / 2
        self.Q_LO = HALF - self.M2 * self.R_END / 2
        assert self.RHO < 1, "attracting contraction certificate failed"
        assert self.Q_LO > 0, "attracting positivity certificate failed"

        self.M2G = sup_abs(gpp, 0, self.R_END, end_pieces)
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

    # -- attracting side ----------------------------------------------
    def s0(self, X, max_iter=4000):
        """Certified enclosure of s0 over thin X inside (-1, 0):
        (N log 2 + log(-X_N) + TAIL0) / (-log 2) once X_N is inside
        the stop segment. Every intermediate enclosure must stay in
        (-1, 0) -- violations raise, nothing is absorbed."""
        if not (X.lo > -1 and X.hi < 0):
            raise ValueError("input must be strictly inside (-1, 0)")
        n = 0
        while not X.lo >= -self.R_STOP:
            X = f_cf(X)
            n += 1
            if not (X.lo > -1 and X.hi < 0):
                raise ArithmeticError(f"enclosure left (-1,0) at step {n}")
            if n > max_iter:
                raise ArithmeticError("attracting contraction stalled")
        return ((n * interval.LOG2 + log_iv(-X) + self.TAIL0)
                / (-interval.LOG2))

    # -- repelling side -----------------------------------------------
    @staticmethod
    def _g_seed(target):
        """Dyadic Newton approximation of g^{-1}(target) -- candidate
        SEEDING only, soundness-irrelevant (low-precision series
        midpoints; the certified containment below is the proof)."""
        pi_mid = interval.PI.mid()
        fbits = interval.PREC_BITS + 8
        v = target * Fraction(2, 3)          # multiplier-exact start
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
                raise ArithmeticError("Newton seed escaped (0, 1)")
            if abs(step) < Fraction(1, 1 << (interval.PREC_BITS - 16)):
                break
        return v

    def _g_inv(self, U, max_tries=48):
        """Verified enclosure of g^{-1}(U) for U inside (0, 1) by the
        parametrized interval Newton operator
        N(V) = m - (g(m) - U) / g'(V), m a point of V: strict
        containment N(V) inside V with g'(V) > 0 proves that every
        u in U has exactly one preimage in V and that all those
        preimages lie in N(V) (existence by the IVT -- without a
        sign change of g - u across V, monotonicity forces N(V) out
        of V; uniqueness by strict monotonicity; enclosure by the
        mean value form). The candidate box is seeded by the dyadic
        Newton above and inflated until verified; two tightening
        passes follow. Every failure raises."""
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
                        raise ArithmeticError("preimage left (0, 1)")
                    return N
            delta *= 8
        raise ArithmeticError(f"interval Newton containment failed: {U}")

    def s1(self, X, max_pullback=8000):
        """Certified enclosure of s1 over thin X inside (-1, 0):
        (M log(3/2) + log(U_M) + TAIL1) / log(3/2) once the backward
        orbit U_M of U_0 = X + 1 is inside the stop segment."""
        if not (X.lo > -1 and X.hi < 0):
            raise ValueError("input must be strictly inside (-1, 0)")
        U = X + 1
        m = 0
        while not U.hi <= self.R_STOP:
            U = self._g_inv(U)
            m += 1
            if not (U.lo > 0 and U.hi < 1):
                raise ArithmeticError(f"enclosure left (0,1) at pullback {m}")
            if m > max_pullback:
                raise ArithmeticError("backward contraction stalled")
        return ((m * interval.LOG32 + log_iv(U) + self.TAIL1)
                / interval.LOG32)

