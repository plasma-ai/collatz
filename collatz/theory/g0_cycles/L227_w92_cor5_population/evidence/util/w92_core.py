"""Exact-interval machinery shared by the W92* crown claims (m = 92).

Outward-rounded interval arithmetic on ``fractions.Fraction`` with
certified elementary enclosures (ln 2, ln 3, delta = log2(3), dyadic
powers of two) and order predicates that RAISE on straddle -- no floats
anywhere on a claim-bearing path.  Everything is deterministic; the
working precision is the ``bits`` parameter carried by a ``W92`` context
(default ``BITS = 500``; evidence reruns at 700 as a stability check).

This module is claim-local by design: each W92* claim folder carries a
byte-identical ``evidence/util/w92_core.py`` so that every claim's
``evidence/main.py`` is standalone-runnable.  The shared ``tools``
package supplies the harness and the two integer-exact primitives this
module builds on (``sign_log2_form`` for exact sign decisions against
log2(3), ``log2_enclosure`` for its certified dyadic enclosure).

Constants of record for the m = 92 corner cell live at the bottom
(``Q43``, ``P43``, ``X0``, ``X_STAR``, ...); every claim's evidence
re-derives its published enclosures against them.
"""

from fractions import Fraction

from tools import log2_enclosure, sign_log2_form

#: default working precision in fractional bits (stability rerun: 700)
BITS = 500


class Straddle(ArithmeticError):
    """An order predicate could not be decided: the enclosures overlap.

    Raised instead of returning a guess -- a straddle means the working
    precision cannot separate the two sides, and a silent answer would
    carry no certificate.  Callers escalate precision or fail loudly.
    """


# ------ outward rounding to a dyadic grid


def round_down(x, bits):
    """Largest multiple of 2^-bits at or below ``x`` (exact floor)."""
    scaled = Fraction(x) * (1 << bits)
    return Fraction(scaled.numerator // scaled.denominator, 1 << bits)


def round_up(x, bits):
    """Smallest multiple of 2^-bits at or above ``x`` (exact ceiling)."""
    scaled = Fraction(x) * (1 << bits)
    return Fraction(-((-scaled.numerator) // scaled.denominator), 1 << bits)


class IV:
    """A closed interval [lo, hi] of Fractions containing the true value.

    Arithmetic is exact on the endpoints followed by OUTWARD rounding to
    the dyadic grid 2^-bits (kept per-interval), so the true value never
    escapes and denominators never blow up.  Comparisons are certified:
    ``lt``/``le``/``gt``/``ge`` answer only when the enclosures separate
    and raise :class:`Straddle` otherwise.
    """

    __slots__ = ('lo', 'hi', 'bits')

    def __init__(self, lo, hi, bits=BITS, rounded=False):
        lo = Fraction(lo)
        hi = Fraction(hi)
        if lo > hi:
            raise ValueError(f'Empty interval: lo={lo} > hi={hi}.')
        if not rounded:
            lo = round_down(lo, bits)
            hi = round_up(hi, bits)
        self.lo = lo
        self.hi = hi
        self.bits = bits

    # ---- constructors

    @classmethod
    def exact(cls, x, bits=BITS):
        """The point interval [x, x] (kept exact; x must be rational)."""
        x = Fraction(x)
        interval = cls.__new__(cls)
        interval.lo = x
        interval.hi = x
        interval.bits = bits
        return interval

    # ---- shape

    def width(self):
        return self.hi - self.lo

    def __repr__(self):
        return f'IV[{self.lo}, {self.hi}]'

    # ---- ring operations (exact endpoints, outward-rounded result)

    def __add__(self, other):
        other = _as_iv(other, self.bits)
        return IV(self.lo + other.lo, self.hi + other.hi, self.bits)

    __radd__ = __add__

    def __neg__(self):
        interval = IV.__new__(IV)
        interval.lo = -self.hi
        interval.hi = -self.lo
        interval.bits = self.bits
        return interval

    def __sub__(self, other):
        return self + (-_as_iv(other, self.bits))

    def __rsub__(self, other):
        return _as_iv(other, self.bits) + (-self)

    def __mul__(self, other):
        other = _as_iv(other, self.bits)
        products = (
            self.lo * other.lo,
            self.lo * other.hi,
            self.hi * other.lo,
            self.hi * other.hi,
        )
        return IV(min(products), max(products), self.bits)

    __rmul__ = __mul__

    def recip(self):
        """1/self; requires the interval to exclude zero."""
        if self.lo <= 0 <= self.hi:
            raise ZeroDivisionError(f'Interval contains zero: {self!r}.')
        return IV(1 / self.hi, 1 / self.lo, self.bits)

    def __truediv__(self, other):
        return self * _as_iv(other, self.bits).recip()

    def __rtruediv__(self, other):
        return _as_iv(other, self.bits) * self.recip()

    def __pow__(self, n):
        """Integer power by binary exponentiation (n >= 0)."""
        if not isinstance(n, int) or n < 0:
            raise ValueError(f'Only non-negative integer powers, got {n!r}.')
        result = IV.exact(1, self.bits)
        base = self
        while n:
            if n & 1:
                result = result * base
            base = base * base if n > 1 else base
            n >>= 1
        return result

    # ---- certified order predicates (raise on straddle)

    def lt(self, other):
        """Certified ``self < other`` (True/False, or Straddle)."""
        other = _as_iv(other, self.bits)
        if self.hi < other.lo:
            return True
        if other.hi <= self.lo:
            return False
        raise Straddle(f'{self!r} vs {other!r} cannot be ordered.')

    def gt(self, other):
        return _as_iv(other, self.bits).lt(self)

    def le(self, other):
        """Certified ``self <= other``."""
        other = _as_iv(other, self.bits)
        if self.hi <= other.lo:
            return True
        if other.hi < self.lo:
            return False
        raise Straddle(f'{self!r} vs {other!r} cannot be ordered.')

    def ge(self, other):
        return _as_iv(other, self.bits).le(self)


def _as_iv(x, bits):
    """Coerce a rational to a point interval; pass intervals through."""
    if isinstance(x, IV):
        return x
    return IV.exact(x, bits)


def iv_floor(a):
    """The exact integer floor of the enclosed value; Straddle if unpinned."""
    lo = a.lo.numerator // a.lo.denominator
    hi = a.hi.numerator // a.hi.denominator
    if lo != hi:
        raise Straddle(f'floor undecided across {a!r}.')
    return lo


def iv_ceil(a):
    """The exact integer ceiling of the enclosed value; Straddle if unpinned."""
    lo = -((-a.lo.numerator) // a.lo.denominator)
    hi = -((-a.hi.numerator) // a.hi.denominator)
    if lo != hi:
        raise Straddle(f'ceil undecided across {a!r}.')
    return lo


# ------ certified elementary enclosures


def atanh_iv(x, bits):
    """Enclosure of atanh(x) for rational 0 < x < 1 by its power series.

    Partial sum of x^(2k+1)/(2k+1) with the geometric tail bound
    x^(2N+1)/(2N+1) * 1/(1 - x^2) added to the upper endpoint.
    """
    x = Fraction(x)
    if not 0 < x < 1:
        raise ValueError(f'atanh series domain is 0 < x < 1, got {x!r}.')
    x_squared = x * x
    term = x
    total = Fraction(0)
    k = 0
    # run until the raw term drops below the target grid
    threshold = Fraction(1, 1 << (bits + 8))
    while term >= threshold:
        total += term / (2 * k + 1)
        term *= x_squared
        k += 1
    tail = (term / (2 * k + 1)) / (1 - x_squared)
    return IV(total, total + tail, bits)


def ln2_iv(bits):
    """Certified enclosure of ln 2 = 2 atanh(1/3)."""
    return atanh_iv(Fraction(1, 3), bits) * 2


def ln3_iv(bits):
    """Certified enclosure of ln 3 = ln 2 + 2 atanh(1/5)."""
    return ln2_iv(bits) + atanh_iv(Fraction(1, 5), bits) * 2


def delta_iv(bits):
    """Certified enclosure of delta = log2(3), from the shared tools layer."""
    lo, hi = log2_enclosure(3, bits)
    interval = IV.__new__(IV)
    interval.lo = lo
    interval.hi = hi
    interval.bits = bits
    return interval


def sqrt_iv(a, bits):
    """Certified sqrt of a non-negative interval via integer isqrt."""
    if a.lo < 0:
        raise ValueError(f'sqrt domain error: {a!r}.')
    scale = 1 << (2 * bits)
    lo_scaled = (a.lo.numerator * scale) // a.lo.denominator
    hi_scaled = -((-a.hi.numerator * scale) // a.hi.denominator)
    root_lo = _isqrt(lo_scaled)
    root_hi = _isqrt(hi_scaled)
    if root_hi * root_hi < hi_scaled:
        root_hi += 1
    interval = IV.__new__(IV)
    interval.lo = Fraction(root_lo, 1 << bits)
    interval.hi = Fraction(root_hi, 1 << bits)
    interval.bits = bits
    return interval


def _isqrt(n):
    """Integer square root (floor); Newton on int, no floats."""
    if n < 0:
        raise ValueError('isqrt of a negative integer.')
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


class Pow2Ladder:
    """Enclosures of 2^(2^-i), i = 1..depth, by iterated certified sqrt.

    ``frac(f)`` multiplies the ladder rungs selected by the binary
    digits of a dyadic f in [0, 1) to enclose 2^f; ``at(y)`` encloses
    2^y for any interval y by splitting integer and fractional parts
    outward at each endpoint.
    """

    def __init__(self, bits):
        self.bits = bits
        rungs = []
        rung = sqrt_iv(IV.exact(2, bits), bits)
        for _ in range(bits):
            rungs.append(rung)
            rung = sqrt_iv(rung, bits)
        self.rungs = rungs

    def frac(self, f):
        """Enclosure of 2^f for dyadic f = t/2^bits in [0, 1)."""
        if not 0 <= f < 1:
            raise ValueError(f'frac expects f in [0, 1), got {f!r}.')
        t = f.numerator * (1 << self.bits) // f.denominator
        result = IV.exact(1, self.bits)
        for i in range(1, self.bits + 1):
            if t & (1 << (self.bits - i)):
                result = result * self.rungs[i - 1]
        return result

    def _endpoint(self, x, upper):
        """Certified one-sided bound of 2^x at a rational endpoint."""
        grid = round_up(x, self.bits) if upper else round_down(x, self.bits)
        floor_part = grid.numerator // grid.denominator
        frac_part = grid - floor_part
        enclosure = self.frac(frac_part)
        bound = enclosure.hi if upper else enclosure.lo
        if floor_part >= 0:
            return bound * (1 << floor_part)
        return bound / (1 << -floor_part)

    def at(self, y):
        """Enclosure of 2^y for an interval y."""
        y = _as_iv(y, self.bits)
        return IV(
            self._endpoint(y.lo, upper=False),
            self._endpoint(y.hi, upper=True),
            self.bits,
        )


# ------ decimal formatting and print-target checks (integer math only)


def parse_dec(text):
    """Parse a decimal/scientific literal into an exact Fraction."""
    mantissa, _, exponent = text.partition('e')
    exponent = int(exponent) if exponent else 0
    sign = -1 if mantissa.startswith('-') else 1
    mantissa = mantissa.lstrip('+-')
    whole, _, part = mantissa.partition('.')
    digits = int((whole or '0') + part)
    return sign * Fraction(digits, 1) * Fraction(10) ** (exponent - len(part))


def sci_digits(a, sig):
    """Round the enclosed value to ``sig`` significant decimal digits.

    Returns ``(digits, exponent)`` with ``digits`` an integer of exactly
    ``sig`` digits and the value ~ digits * 10^exponent, certified: both
    endpoints round (half-up) to the same digit block, else Straddle.
    Positive values only.
    """
    if a.lo <= 0:
        raise ValueError(f'sci_digits expects a positive enclosure: {a!r}.')

    def half_up(x, exponent):
        scaled = x / Fraction(10) ** exponent
        return (scaled.numerator * 2 + scaled.denominator) // (
            2 * scaled.denominator
        )

    exponent = _ilog10(a.lo) - sig + 1
    lo_digits = half_up(a.lo, exponent)
    hi_digits = half_up(a.hi, exponent)
    # a carry can push the block to sig+1 digits (e.g. 999.6 -> 1000)
    if lo_digits >= 10**sig:
        exponent += 1
        lo_digits = half_up(a.lo, exponent)
        hi_digits = half_up(a.hi, exponent)
    if lo_digits != hi_digits:
        raise Straddle(f'{sig}-digit rounding undecided across {a!r}.')
    return lo_digits, exponent


def matches_print(a, text):
    """Certified: the enclosure rounds exactly to the printed literal.

    The print's significant-digit count sets the rounding precision;
    e.g. ``matches_print(iv, '1.28410754e-22')`` demands all 9 digits.
    """
    mantissa = text.partition('e')[0].lstrip('+-').replace('.', '')
    sig = len(mantissa.lstrip('0'))
    digits, exponent = sci_digits(a, sig)
    return Fraction(digits, 1) * Fraction(10) ** exponent == parse_dec(text)


def _ilog10(x):
    """floor(log10(x)) for a positive Fraction, by integer scaling."""
    if x <= 0:
        raise ValueError('ilog10 of a non-positive value.')
    estimate = len(str(x.numerator // x.denominator)) - 1 if x >= 1 else None
    if estimate is None:
        estimate = -(len(str(x.denominator // x.numerator)) + 1)
    while Fraction(10) ** estimate > x:
        estimate -= 1
    while Fraction(10) ** (estimate + 1) <= x:
        estimate += 1
    return estimate


# ------ the W92 context: delta, ln2, ln3, CF convergents, eps, Lambda


class W92:
    """Shared certified context for the m = 92 wedge computations.

    Bundles the elementary enclosures at one working precision with the
    continued-fraction convergents of delta and the wedge functionals
    (eps, Lambda, wsum).  Construction certifies the convergent chain
    through index 47 by exact integer power comparisons -- no step of
    the chain rests on the enclosure alone.
    """

    def __init__(self, bits=BITS, convergents=48):
        self.bits = bits
        self.delta = delta_iv(bits)
        self.ln2 = ln2_iv(bits)
        self.ln3 = ln3_iv(bits)
        self.pow2 = Pow2Ladder(bits)
        # consistency: log2(3) from tools agrees with ln3/ln2
        ratio = self.ln3 / self.ln2
        if ratio.hi < self.delta.lo or self.delta.hi < ratio.lo:
            raise AssertionError('delta enclosures disagree: ln3/ln2 vs tools.')
        self.convergents = self._certified_convergents(convergents)

    # ---- continued fraction of delta

    def _certified_convergents(self, count):
        """CF convergents (p_j, q_j) of delta, j = 0..count-1, certified.

        Terms are extracted from the interval remainders (floor raises
        on straddle, so an unpinned term cannot slip through), then the
        chain is certified: unimodularity at every step exactly, and
        the alternating sign of p_j - q_j delta -- by integer power
        comparison (the sign of p - q log2(3) is the sign of 2^p - 3^q)
        while q_j is small enough to exponentiate, by the certified
        enclosure of p_j - q_j delta (which must separate from zero)
        beyond that.
        """
        terms = []
        remainder = self.delta
        for _ in range(count):
            term = iv_floor(remainder)
            terms.append(term)
            fractional = remainder - term
            if fractional.lo <= 0:
                raise Straddle('CF remainder lost positivity; raise bits.')
            remainder = fractional.recip()
        pairs = []
        p_prev, q_prev = 1, 0
        p_curr, q_curr = terms[0], 1
        pairs.append((p_curr, q_curr))
        for j in range(1, count):
            p_next = terms[j] * p_curr + p_prev
            q_next = terms[j] * q_curr + q_prev
            pairs.append((p_next, q_next))
            p_prev, q_prev, p_curr, q_curr = p_curr, q_curr, p_next, q_next
        # certify: unimodularity and alternating signs, exactly
        for j in range(1, len(pairs)):
            p_hi, q_hi = pairs[j]
            p_lo, q_lo = pairs[j - 1]
            if p_hi * q_lo - p_lo * q_hi != (-1) ** (j - 1):
                raise AssertionError(f'Unimodularity fails at index {j}.')
        for j, (p, q) in enumerate(pairs):
            expected = 1 if j % 2 else -1
            if q <= 4096:
                sign = sign_log2_form(p, -q)
            else:
                error = IV.exact(p, self.bits) - self.delta * q
                if error.hi < 0:
                    sign = -1
                elif error.lo > 0:
                    sign = 1
                else:
                    raise Straddle(f'Convergent sign unpinned at index {j}.')
            if sign != expected:
                raise AssertionError(f'Convergent sign fails at index {j}.')
        return pairs

    def s_j(self, j):
        """Enclosure of p_j - q_j delta (signed convergent error)."""
        p, q = self.convergents[j]
        return IV.exact(p, self.bits) - self.delta * q

    # ---- wedge functionals

    def ceil_k_delta(self, k):
        """The exact integer ceil(k delta) (certified by non-straddle)."""
        return iv_ceil(self.delta * k)

    def eps(self, k):
        """Enclosure of eps(k) = ceil(k delta) - k delta, in (0, 1)."""
        return IV.exact(self.ceil_k_delta(k), self.bits) - self.delta * k

    def lam(self, k):
        """Enclosure of Lambda(k) = eps(k) ln 2."""
        return self.eps(k) * self.ln2

    def wsum(self, k, m2, cheap_threshold=200):
        """Enclosure of wsum(k, m2) = sum_{l=1..m2} 1/(2^{v_l} - 1).

        v_l = (l/92) k (delta - 1) / (delta^l - 1).  Terms whose
        exponent provably exceeds ``cheap_threshold`` are enclosed by
        [0, 1/(2^floor(v_lo) - 1)] without a fractional power -- v_l
        decreases as l grows, so only the tail l ~ m2 (which dominates
        the sum) needs the certified 2^v ladder.
        """
        delta_minus_1 = self.delta - 1
        total = IV.exact(0, self.bits)
        power = IV.exact(1, self.bits)
        for l in range(1, m2 + 1):
            power = power * self.delta
            v_l = (delta_minus_1 * k) * Fraction(l, 92) / (power - 1)
            floor_lo = v_l.lo.numerator // v_l.lo.denominator
            if floor_lo >= cheap_threshold:
                # capped: 2^-(2 bits) already vanishes at the working grid
                exponent = min(floor_lo, 2 * self.bits)
                bound = Fraction(1, (1 << exponent) - 1)
                total = total + IV(0, bound, self.bits)
            else:
                two_pow = self.pow2.at(v_l)
                total = total + (two_pow - 1).recip()
        return total

    def v_l(self, k, l):
        """Enclosure of the single width exponent v_l at length l."""
        power = self.delta**l
        return (self.delta - 1) * k * Fraction(l, 92) / (power - 1)


# ------ integer constants of record (m = 92 corner cell)

#: cycle length under scrutiny
M = 92

#: Barina verified floor (C2): every nontrivial 3n+1 cycle element exceeds it
X0 = 2**71 - 1

#: the corner cell: q' = q_43, p' = p_43 (CF convergents of log2(3))
Q43 = 205632218873398596256
P43 = 325919355854421968365

#: neighbouring convergents (certified in W92.convergents)
Q42 = 127940101513462006853
P42 = 202780263237295321099
Q44 = 7736332199829210068325
P44 = 12261796429850908150604

#: the closing floor price of Corollary 7 (ceil-enclosure exact)
X_STAR = 17233559145553948757361

#: number of even steps at the corner: L = P43 - Q43
L_CORNER = P43 - Q43
