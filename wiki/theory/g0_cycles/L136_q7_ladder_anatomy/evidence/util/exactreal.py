"""Claim-local certified real arithmetic for the Q7 ladder evidence.

Outward-rounded dyadic intervals at a fixed precision P: a value is
an integer pair (lo, hi) representing [lo * 2^-P, hi * 2^-P], every
operation rounds lo down and hi up, and comparison predicates return
True / False only when the intervals certify them (None means the
precision is exhausted, never a silent guess). Logarithms come from
the atanh series 2*atanh(x) with the explicit geometric tail bound
sum_{i >= j} x^(2i+1)/(2i+1) < x^(2j+1) / ((2j+1)(1 - x^2)); powers
of two split into an exact integer shift and an exp series on the
certified-small fractional part. Integers and Fractions only -- no
floats on any path.
"""

from fractions import Fraction


def require(condition, message):
    """Raise ValueError unless ``condition`` holds.

    Unlike assert, this survives ``python -O``.
    """
    if not condition:
        raise ValueError(message)


__all__ = [
    'Dyad',
    'PrecisionExhausted',
    'atanh2',
    'cf_of_dyad',
    'cf_of_fraction',
    'convergents',
    'exp_small',
    'ln_fraction',
    'ln_of_dyad',
    'min_denominator_in_open',
    'pow2',
]


class PrecisionExhausted(Exception):
    """A certified predicate could not be decided at this precision."""


class Dyad:
    """Outward-rounded dyadic interval [lo, hi] * 2^-P."""

    __slots__ = ('lo', 'hi', 'P')

    def __init__(self, lo, hi, P):
        require(lo <= hi, 'Dyad.__init__: lo <= hi fails')
        self.lo = lo
        self.hi = hi
        self.P = P

    # -- constructors ------------------------------------------------
    @staticmethod
    def from_fraction(value, P):
        value = Fraction(value)
        n, d = value.numerator, value.denominator
        return Dyad((n << P) // d, -((-n << P) // d), P)

    @staticmethod
    def from_int(n, P):
        return Dyad(n << P, n << P, P)

    def _coerce(self, other):
        if isinstance(other, Dyad):
            require(
                other.P == self.P,
                'Dyad._coerce: other.P == self.P fails',
            )
            return other
        if isinstance(other, int):
            return Dyad.from_int(other, self.P)
        return Dyad.from_fraction(other, self.P)

    # -- ring operations ---------------------------------------------
    def __add__(self, other):
        other = self._coerce(other)
        return Dyad(self.lo + other.lo, self.hi + other.hi, self.P)

    def __sub__(self, other):
        other = self._coerce(other)
        return Dyad(self.lo - other.hi, self.hi - other.lo, self.P)

    def __neg__(self):
        return Dyad(-self.hi, -self.lo, self.P)

    def __mul__(self, other):
        other = self._coerce(other)
        products = (self.lo * other.lo, self.lo * other.hi,
                    self.hi * other.lo, self.hi * other.hi)
        lo, hi = min(products), max(products)
        return Dyad(lo >> self.P, -((-hi) >> self.P), self.P)

    def mul_int(self, n):
        lo, hi = self.lo * n, self.hi * n
        if n < 0:
            lo, hi = hi, lo
        return Dyad(lo, hi, self.P)

    def div_int(self, n):
        require(n > 0, 'Dyad.div_int: n > 0 fails')
        return Dyad(self.lo // n, -((-self.hi) // n), self.P)

    def recip(self):
        """1/x for an interval certified strictly positive."""
        if self.lo <= 0:
            raise PrecisionExhausted('recip of non-positive interval')
        one = 1 << (2 * self.P)
        return Dyad(one // self.hi, -((-one) // self.lo), self.P)

    # -- certified predicates ------------------------------------------
    def lt(self, other):
        """Certified strict comparison: True / False / None."""
        other = self._coerce(other)
        if self.hi < other.lo:
            return True
        if self.lo > other.hi:
            return False
        return None

    def gt(self, other):
        return self._coerce(other).lt(self)

    def sign(self):
        if self.lo > 0:
            return 1
        if self.hi < 0:
            return -1
        return None

    def floor_certified(self):
        """floor of the enclosed real, or None if it straddles."""
        lo_floor = self.lo >> self.P
        hi_floor = self.hi >> self.P
        return lo_floor if lo_floor == hi_floor else None

    # -- display (exact integers only; reader convenience) -------------
    def approx_str(self, digits=6):
        mid = self.lo + self.hi  # scale 2^-(P+1)
        negative = mid < 0
        mid = abs(mid)
        if mid == 0:
            return '0'
        exponent10 = 0
        numerator, denominator = mid, 1 << (self.P + 1)
        while numerator < denominator * 10 ** (digits + 1):
            numerator *= 10
            exponent10 -= 1
        quotient = numerator // denominator
        while quotient >= 10 ** (digits + 1):
            quotient //= 10
            exponent10 += 1
        text = str(quotient)
        mantissa = text[0] + '.' + text[1:digits]
        exponent = exponent10 + len(text) - 1
        return ('-' if negative else '') + mantissa + 'e' + str(exponent)


# -- series ----------------------------------------------------------


def atanh2(numerator, denominator, P):
    """2 * atanh(numerator/denominator) as a Dyad, 0 < x < 1."""
    x = Fraction(numerator, denominator)
    require(0 < x < 1, 'atanh2: 0 < x < 1 fails')
    x_squared = Dyad.from_fraction(x * x, P)
    total = Dyad.from_int(0, P)
    term = Dyad.from_fraction(x, P)
    j = 0
    while True:
        total = total + term.div_int(2 * j + 1)
        term = term * x_squared
        j += 1
        if term.hi <= (1 << 12):  # x^(2j+1) < 2^(12-P): tail time
            break
    # tail < x^(2j+1) / ((2j+1)(1 - x^2)), with term.hi * 2^-P an
    # upper bound on x^(2j+1)
    bound = Fraction(term.hi, 1) / ((2 * j + 1) * (1 - x * x))
    total = total + Dyad(0, bound.numerator // bound.denominator + 1, P)
    return total.mul_int(2)


def exp_small(x, P):
    """e^x for a Dyad x certified within [0, 1.6)."""
    require(x.lo >= 0 and x.hi < ((1 << P) * 8) // 5, 'exp_small domain')
    total = Dyad.from_int(1, P)
    term = Dyad.from_int(1, P)
    j = 0
    while True:
        j += 1
        term = (term * x).div_int(j)
        total = total + term
        if term.hi <= (1 << 10):
            break
    # ratio x/(j+1) < 1/2 past j >= 3, so the tail is under 2 terms
    return total + Dyad(0, 2 * term.hi + 1, P)


def pow2(v, ln2, P):
    """2^v for a Dyad v with v.lo >= 0: exact shift + exp series."""
    integer_part = v.lo >> P
    fractional = v - integer_part
    e = exp_small(fractional * ln2, P)
    lo = e.lo << integer_part
    hi = e.hi << integer_part
    return Dyad(lo, hi, P)


def ln_fraction(value, P):
    """ln(value) for a positive Fraction: 2^e normalization + atanh."""
    value = Fraction(value)
    require(value > 0, 'ln_fraction: value > 0 fails')
    e = 0
    while value >= 2:
        value /= 2
        e += 1
    while value < 1:
        value *= 2
        e -= 1
    t = (value - 1) / (value + 1)
    ln2 = atanh2(1, 3, P)
    if t == 0:
        core = Dyad.from_int(0, P)
    else:
        core = atanh2(t.numerator, t.denominator, P)
    return core + ln2.mul_int(e)


def ln_of_dyad(x, P):
    """ln of the real enclosed by a positive Dyad: endpoint union."""
    require(x.lo > 0, 'ln_of_dyad: x.lo > 0 fails')
    lo = ln_fraction(Fraction(x.lo, 1 << P), P)
    hi = ln_fraction(Fraction(x.hi, 1 << P), P)
    return Dyad(lo.lo, hi.hi, P)


# -- continued fractions ----------------------------------------------


def cf_of_dyad(x, max_terms=10 ** 9, q_stop=None):
    """Certified CF terms of the real enclosed by x, with exact
    convergents; stops at floor uncertainty or past q_stop.
    Returns (terms, numerators, denominators)."""
    terms, numerators, denominators = [], [], []
    p_prev, q_prev, p_prev2, q_prev2 = 1, 0, 0, 1
    while len(terms) < max_terms:
        a = x.floor_certified()
        if a is None:
            break
        p = a * p_prev + p_prev2
        q = a * q_prev + q_prev2
        terms.append(a)
        numerators.append(p)
        denominators.append(q)
        p_prev2, q_prev2, p_prev, q_prev = p_prev, q_prev, p, q
        if q_stop is not None and q > q_stop:
            break
        fractional = x - a
        if not fractional.lo > 0:
            break
        x = fractional.recip()
    return terms, numerators, denominators


def cf_of_fraction(value):
    """Exact CF of a rational (canonical form)."""
    value = Fraction(value)
    terms = []
    while True:
        a = value.numerator // value.denominator
        terms.append(a)
        value = value - a
        if value == 0:
            break
        value = 1 / value
    return terms


def convergents(terms):
    """Exact convergent numerators/denominators of a CF term list."""
    numerators, denominators = [], []
    p_prev, q_prev, p_prev2, q_prev2 = 1, 0, 0, 1
    for a in terms:
        p = a * p_prev + p_prev2
        q = a * q_prev + q_prev2
        numerators.append(p)
        denominators.append(q)
        p_prev2, q_prev2, p_prev, q_prev = p_prev, q_prev, p, q
    return numerators, denominators


def min_denominator_in_open(a, b):
    """The unique smallest-denominator rational in the open interval
    (a, b), by the Stern--Brocot descent, exact Fractions."""
    a, b = Fraction(a), Fraction(b)
    require(a < b, 'min_denominator_in_open: a < b fails')
    floor_a = a.numerator // a.denominator
    if a < floor_a + 1 < b:
        return Fraction(floor_a + 1)
    if a == floor_a:
        # (floor_a, b) with b <= floor_a + 1: least q with 1/q < b - a
        gap = b - floor_a
        q = (1 / gap).numerator // (1 / gap).denominator + 1
        return floor_a + Fraction(1, q)
    inner = min_denominator_in_open(1 / (b - floor_a), 1 / (a - floor_a))
    return floor_a + 1 / inner
