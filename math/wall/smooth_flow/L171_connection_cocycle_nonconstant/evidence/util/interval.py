"""Exact dyadic-rational interval arithmetic with certified
elementary enclosures, for the smooth-flow certificates.

Endpoints are `fractions.Fraction`; every arithmetic operation
rounds outward to dyadic endpoints with denominator 2**PREC_BITS
(floor on the lower endpoint, ceil on the upper), so denominators
stay bounded and every enclosure is a true superset of the exact
result. No floats participate in any certified value anywhere in
this module.

Elementary enclosures provided
------------------------------
- PI: pi by Machin's formula pi = 16 atan(1/5) - 4 atan(1/239),
  each arctangent an alternating series with strictly decreasing
  terms, remainder bounded by the first omitted term.
- cos_pi(X), sin_pi(X) for intervals X inside [-1, 0]: the phase
  t = pi x ranges over [-pi, 0], where cos is increasing and sin is
  unimodal with its minimum -1 at t = -pi/2 and no interior
  maximum; endpoint Taylor evaluations (both series alternate with
  strictly decreasing term magnitudes from the k = 1 term on,
  because t^2 < 12 here) plus those two monotonicity facts give the
  range enclosure. Endpoint phases may spill just past -pi by the
  width of the PI enclosure; the spill is absorbed soundly (cos >=
  -1 always, and sin has no critical point other than t = -pi/2 in
  the spilled range, so endpoint maxima still dominate).
- log(Y) for positive intervals: log is increasing; each endpoint
  is normalized to m * 2^e with m in [3/4, 3/2), and log m is
  evaluated by the atanh series log m = 2 atanh((m-1)/(m+1)) with
  |z| = |m-1|/(m+1) <= 1/3 and the geometric tail bound
  |R_K| <= |z|^(2K+1) / ((2K+1)(1 - z^2)).
- LOG2, LOG32: log 2 = 2 atanh(1/3), log(3/2) = 2 atanh(1/5).

Series are evaluated in integer fixed point at PREC_BITS + 36
fraction bits with directed truncation; each step loses at most one
scaled unit, the losses are added outward per term, and the
analytic tail bound is added outward at the end, so every returned
bracket is certified.

`set_precision(bits)` switches the working precision and recomputes
the module constants (PI, LOG2, LOG32); read them through the
module (interval.PI, ...) so the rebinding is visible.
"""

from fractions import Fraction

PREC_BITS = 224          # outward dyadic rounding of all endpoints
_F = PREC_BITS + 36      # fixed-point fraction bits for series


def floor_div(a, b):
    """Exact floor of a/b for integers, b > 0."""
    return a // b


def ceil_div(a, b):
    """Exact ceil of a/b for integers, b > 0."""
    return -((-a) // b)


def round_down(x, bits=None):
    """Largest dyadic multiple of 2^-bits that is <= x."""
    bits = PREC_BITS if bits is None else bits
    x = Fraction(x)
    return Fraction(floor_div(x.numerator << bits, x.denominator), 1 << bits)


def round_up(x, bits=None):
    """Smallest dyadic multiple of 2^-bits that is >= x."""
    bits = PREC_BITS if bits is None else bits
    x = Fraction(x)
    return Fraction(ceil_div(x.numerator << bits, x.denominator), 1 << bits)


class IV:
    """Closed interval [lo, hi] with exact Fraction endpoints."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None, rounded=False):
        if hi is None:
            hi = lo
        lo, hi = Fraction(lo), Fraction(hi)
        if not rounded:
            lo, hi = round_down(lo), round_up(hi)
        if lo > hi:
            raise ValueError(f"inverted interval [{lo}, {hi}]")
        self.lo, self.hi = lo, hi

    # -- constructors ------------------------------------------------
    @staticmethod
    def exact(x):
        """Thin interval at a value (outward-rounded if x is not a
        representable dyadic, which is still a valid enclosure)."""
        return IV(x, x)

    # -- queries -----------------------------------------------------
    def width(self):
        return self.hi - self.lo

    def mid(self):
        """A dyadic point inside the interval (not a certified
        center; used for mean-value centers and Newton seeds)."""
        return round_down((self.lo + self.hi) / 2)

    def contains(self, x):
        x = Fraction(x)
        return self.lo <= x <= self.hi

    def strictly_inside(self, other):
        """True iff self is contained in the interior of other."""
        return other.lo < self.lo and self.hi < other.hi

    def __repr__(self):
        return f"IV({float(self.lo)!r}, {float(self.hi)!r})"

    # -- arithmetic (outward-rounded) ---------------------------------
    def __neg__(self):
        return IV(-self.hi, -self.lo, rounded=True)

    def __add__(self, other):
        other = other if isinstance(other, IV) else IV.exact(other)
        return IV(round_down(self.lo + other.lo),
                  round_up(self.hi + other.hi), rounded=True)

    __radd__ = __add__

    def __sub__(self, other):
        other = other if isinstance(other, IV) else IV.exact(other)
        return IV(round_down(self.lo - other.hi),
                  round_up(self.hi - other.lo), rounded=True)

    def __rsub__(self, other):
        return IV.exact(other) - self

    def __mul__(self, other):
        other = other if isinstance(other, IV) else IV.exact(other)
        products = (self.lo * other.lo, self.lo * other.hi,
                    self.hi * other.lo, self.hi * other.hi)
        return IV(round_down(min(products)),
                  round_up(max(products)), rounded=True)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = other if isinstance(other, IV) else IV.exact(other)
        if other.lo <= 0 <= other.hi:
            raise ZeroDivisionError(f"division by interval {other}")
        quotients = (self.lo / other.lo, self.lo / other.hi,
                     self.hi / other.lo, self.hi / other.hi)
        return IV(round_down(min(quotients)),
                  round_up(max(quotients)), rounded=True)

    def __rtruediv__(self, other):
        return IV.exact(other) / self

    def sq(self):
        """Enclosure of x^2 over the interval (tight at 0)."""
        if self.lo >= 0:
            return IV(round_down(self.lo * self.lo),
                      round_up(self.hi * self.hi), rounded=True)
        if self.hi <= 0:
            return IV(round_down(self.hi * self.hi),
                      round_up(self.lo * self.lo), rounded=True)
        m = max(-self.lo, self.hi)
        return IV(0, round_up(m * m), rounded=True)

    def abs_hi(self):
        """Exact sup |x| over the interval."""
        return max(-self.lo, self.hi)

    def intersect(self, other):
        """Intersection (raises on emptiness -- callers treat an
        empty intersection as a certificate failure)."""
        lo, hi = max(self.lo, other.lo), min(self.hi, other.hi)
        if lo > hi:
            raise ArithmeticError("empty interval intersection")
        return IV(lo, hi, rounded=True)


def hull(a, b):
    """Smallest interval containing both."""
    return IV(min(a.lo, b.lo), max(a.hi, b.hi), rounded=True)


# ---------------------------------------------------------------------
# fixed-point series cores (integers scaled by 2^_F, directed errors)
# ---------------------------------------------------------------------

def _atan_recip_fixed(x):
    """Bracket of atan(1/x) * 2^_F for an integer x >= 2, via the
    alternating series sum_k (-1)^k / ((2k+1) x^(2k+1)): terms are
    strictly decreasing, so the truncation error is bounded by the
    first omitted term; each fixed-point division truncates toward
    zero, losing at most one scaled unit per term."""
    total_lo = total_hi = 0
    x2 = x * x
    k = 0
    power = x  # x^(2k+1)
    while True:
        term = floor_div(1 << _F, (2 * k + 1) * power)  # <= exact term
        if k % 2 == 0:
            total_lo += term
            total_hi += term + 1
        else:
            total_lo -= term + 1
            total_hi -= term
        if term == 0:
            break
        k += 1
        power *= x2
    # the first omitted exact term is below one scaled unit
    return total_lo - 1, total_hi + 1


def _sin_cos_fixed(t, fbits):
    """Certified fixed-point brackets of (sin t, cos t) at an exact
    Fraction t with t^2 < 12 (all callers stay within |t| <= 3.2).

    Both Taylor series at 0 alternate with strictly decreasing term
    magnitudes from the k = 1 term on (the term ratio is
    t^2 / ((2k+1+shift)(2k+2+shift)) < 1 for k >= 1 exactly when
    t^2 < 12), so after every term has been added the remaining tail
    is below one scaled unit at loop exit. Terms are generated by
    exact rational recurrence and truncated to fixed point, losing
    at most one scaled unit per term, added outward."""
    t2 = t * t
    if t2 >= 12:
        raise ValueError(f"phase out of certified range: t = {t}")
    num, den = t2.numerator, t2.denominator

    def series(shift):
        s_num, s_den = 1, 1              # exact current term (times t2^k)
        total_lo = total_hi = 0
        k = 0
        while True:
            term = floor_div(s_num << fbits, s_den)  # <= exact term
            if k % 2 == 0:
                total_lo += term
                total_hi += term + 1
            else:
                total_lo -= term + 1
                total_hi -= term
            if term == 0 and k >= 1:
                break
            k += 1
            s_num *= num
            s_den *= den * (2 * k - 1 + shift) * (2 * k + shift)
        return total_lo - 1, total_hi + 1

    sin_lo, sin_hi = series(1)           # sin t = t * this series
    cos_lo, cos_hi = series(0)
    scale = Fraction(1, 1 << fbits)
    sin_iv = IV.exact(t) * IV(sin_lo * scale, sin_hi * scale)
    cos_iv = IV(cos_lo * scale, cos_hi * scale)
    return sin_iv, cos_iv


def _sin_at(t):
    return _sin_cos_fixed(t, _F)[0]


def _cos_at(t):
    return _sin_cos_fixed(t, _F)[1]


def sin_cos_approx(t, fbits=64):
    """Low-precision midpoint approximations of (sin t, cos t) at an
    exact Fraction t -- Newton SEEDING only, soundness-irrelevant
    (every certified value goes through the full-precision
    enclosures)."""
    s, c = _sin_cos_fixed(Fraction(t), fbits)
    return s.mid(), c.mid()


def _phase(x_endpoint):
    """Enclosure of pi * x for an exact endpoint x in [-1, 0]."""
    return PI * IV.exact(x_endpoint)


def cos_pi(X):
    """Certified enclosure of cos(pi x) over an interval X inside
    [-1, 0]. On the phase range [-pi, 0] the cosine is increasing;
    an endpoint phase can spill below -pi by at most the PI
    enclosure width, where cos >= -1 absorbs the spill."""
    if not (X.lo >= -1 and X.hi <= 0):
        raise ValueError(f"cos_pi domain is [-1, 0]: {X}")
    t_lo = _phase(X.lo)
    t_hi = _phase(X.hi)
    if t_lo.lo <= -PI.lo:
        lo = Fraction(-1)              # may spill past -pi: cos >= -1
    else:
        lo = _cos_at(t_lo.lo).lo       # cos increasing on [-pi, 0]
    if t_hi.hi >= 0:
        hi = Fraction(1)               # right edge at phase 0: cos <= 1
    else:
        hi = _cos_at(t_hi.hi).hi
    return IV(max(lo, Fraction(-1)), min(hi, Fraction(1)))


def sin_pi(X):
    """Certified enclosure of sin(pi x) over an interval X inside
    [-1, 0]. On the (possibly spilled) phase range the only interior
    critical point of sin is the minimum -1 at t = -pi/2, so the
    maximum over any phase subinterval is attained at an endpoint,
    and the minimum is -1 whenever the phase range can contain
    -pi/2 and an endpoint value otherwise."""
    if not (X.lo >= -1 and X.hi <= 0):
        raise ValueError(f"sin_pi domain is [-1, 0]: {X}")
    t1 = _phase(X.lo).lo               # leftmost possible phase
    t2 = _phase(X.hi).hi               # rightmost possible phase
    s1 = _sin_at(t1)
    s2 = _sin_at(t2)
    hi = max(s1.hi, s2.hi)
    if t1 <= -PI.lo / 2 and t2 >= -PI.hi / 2:
        lo = Fraction(-1)              # phase range may contain -pi/2
    else:
        lo = min(s1.lo, s2.lo)
    return IV(max(lo, Fraction(-1)), min(hi, Fraction(1)))


# ---------------------------------------------------------------------
# logarithms
# ---------------------------------------------------------------------

def _atanh_fixed(z):
    """Certified fixed-point bracket of atanh(z) for an exact
    Fraction z with |z| <= 1/2: sum z^(2k+1)/(2k+1) with the
    geometric tail bound |R_K| <= |z|^(2K+1) / ((2K+1)(1 - z^2))
    <= (4/3) |z|^(2K+1) / (2K+1)."""
    if not abs(z) <= Fraction(1, 2):
        raise ValueError(f"atanh argument out of range: {z}")
    num, den = z.numerator, z.denominator
    n2, d2 = num * num, den * den
    total_lo = total_hi = 0
    k = 0
    p_num, p_den = num, den            # z^(2k+1)
    while True:
        scaled_num = p_num << _F
        term_lo = floor_div(scaled_num, p_den * (2 * k + 1))
        term_hi = ceil_div(scaled_num, p_den * (2 * k + 1))
        total_lo += term_lo
        total_hi += term_hi
        if max(abs(term_lo), abs(term_hi)) <= 1:
            break
        k += 1
        p_num *= n2
        p_den *= d2
    # tail: |R| <= (4/3) * |first omitted exact term| <= (4/3) * 2 units
    return total_lo - 3, total_hi + 3


def _atanh_iv(z):
    lo, hi = _atanh_fixed(Fraction(z))
    scale = Fraction(1, 1 << _F)
    return IV(lo * scale, hi * scale)


def _log_at(y):
    """Certified enclosure of log y at an exact Fraction y > 0, by
    binary normalization y = m 2^e with m in [3/4, 3/2)."""
    y = Fraction(y)
    if y <= 0:
        raise ValueError("log of a nonpositive value")
    e = 0
    while y >= Fraction(3, 2):
        y /= 2
        e += 1
    while y < Fraction(3, 4):
        y *= 2
        e -= 1
    z = (y - 1) / (y + 1)                # |z| <= 1/5 on [3/4, 3/2)
    return 2 * _atanh_iv(z) + e * LOG2


def log_iv(Y):
    """Certified enclosure of log over a positive interval (log is
    increasing, so endpoint evaluations bound the range)."""
    if Y.lo <= 0:
        raise ValueError(f"log over nonpositive interval {Y}")
    return IV(_log_at(Y.lo).lo, _log_at(Y.hi).hi, rounded=True)


# ---------------------------------------------------------------------
# module constants (recomputed by set_precision)
# ---------------------------------------------------------------------

def _pi_iv():
    a5_lo, a5_hi = _atan_recip_fixed(5)
    a239_lo, a239_hi = _atan_recip_fixed(239)
    scale = Fraction(1, 1 << _F)
    return IV((16 * a5_lo - 4 * a239_hi) * scale,
              (16 * a5_hi - 4 * a239_lo) * scale)


def set_precision(bits):
    """Set the working precision and recompute the enclosed
    constants. Read PI/LOG2/LOG32 through the module afterwards."""
    global PREC_BITS, _F, PI, LOG2, LOG32
    PREC_BITS = bits
    _F = bits + 36
    PI = _pi_iv()
    LOG2 = 2 * _atanh_iv(Fraction(1, 3))
    LOG32 = 2 * _atanh_iv(Fraction(1, 5))


PI = _pi_iv()
LOG2 = 2 * _atanh_iv(Fraction(1, 3))
LOG32 = 2 * _atanh_iv(Fraction(1, 5))
