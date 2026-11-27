"""Rational intervals and the algebraic full-tail selector certificate."""

from __future__ import annotations

from collections.abc import Callable
from fractions import Fraction as F


class Interval:
    """A closed interval with exact rational endpoints."""

    def __init__(self, lo: int | F, hi: int | F | None = None) -> None:
        """Retain an ordered rational endpoint pair."""
        self.lo = F(lo)
        self.hi = F(lo if hi is None else hi)
        if self.lo > self.hi:
            raise ValueError('reversed rational interval')

    @staticmethod
    def of(x: Interval | int | F) -> Interval:
        """Embed an exact scalar as a singleton interval."""
        return x if isinstance(x, Interval) else Interval(x)

    def __add__(self, other: Interval | int | F) -> Interval:
        """Enclose the sum."""
        b = Interval.of(other)
        return Interval(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __neg__(self) -> Interval:
        """Reflect the interval through zero."""
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other: Interval | int | F) -> Interval:
        """Enclose the difference."""
        return self + -Interval.of(other)

    def __rsub__(self, other: Interval | int | F) -> Interval:
        """Enclose the reversed difference."""
        return Interval.of(other) + -self

    def __mul__(self, other: Interval | int | F) -> Interval:
        """Enclose all four endpoint products."""
        b = Interval.of(other)
        vals = [x * y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return Interval(min(vals), max(vals))

    __rmul__ = __mul__

    def __truediv__(self, other: Interval | int | F) -> Interval:
        """Divide by an interval separated from zero."""
        b = Interval.of(other)
        if b.lo * b.hi <= 0:
            raise ValueError('interval division includes zero')
        return self * Interval(1 / b.hi, 1 / b.lo)

    def __rtruediv__(self, other: Interval | int | F) -> Interval:
        """Enclose a reversed quotient."""
        return Interval.of(other) / self

    def __pow__(self, k: int) -> Interval:
        """Enclose a nonnegative integer power by repeated products."""
        ans = Interval(1)
        for _ in range(k):
            ans = ans * self
        return ans


class Eisenstein:
    """a+b*omega, where omega^2+omega+1=0, with interval coefficients."""

    def __init__(self, a: Interval | int | F, b: Interval | int | F = 0) -> None:
        """Retain interval coefficients in the basis one, omega."""
        self.a, self.b = Interval.of(a), Interval.of(b)

    @staticmethod
    def of(x: Eisenstein | Interval | int | F) -> Eisenstein:
        """Embed a real interval or scalar in the quadratic algebra."""
        return x if isinstance(x, Eisenstein) else Eisenstein(x)

    def __add__(self, other: Eisenstein | Interval | int | F) -> Eisenstein:
        """Add the two coefficient intervals."""
        z = Eisenstein.of(other)
        return Eisenstein(self.a + z.a, self.b + z.b)

    __radd__ = __add__

    def __neg__(self) -> Eisenstein:
        """Negate both coefficients."""
        return Eisenstein(-self.a, -self.b)

    def __sub__(self, other: Eisenstein | Interval | int | F) -> Eisenstein:
        """Enclose a difference in the quadratic algebra."""
        return self + -Eisenstein.of(other)

    def __rsub__(self, other: Eisenstein | Interval | int | F) -> Eisenstein:
        """Enclose a reversed difference."""
        return Eisenstein.of(other) + -self

    def __mul__(self, other: Eisenstein | Interval | int | F) -> Eisenstein:
        """Multiply with omega squared equal to minus one minus omega."""
        z = Eisenstein.of(other)
        return Eisenstein(
            self.a * z.a - self.b * z.b, self.a * z.b + self.b * z.a - self.b * z.b
        )

    __rmul__ = __mul__

    def __truediv__(self, other: Interval | int | F) -> Eisenstein:
        """Divide both coefficient intervals by a nonzero real interval."""
        return Eisenstein(self.a / other, self.b / other)

    def conjugate(self) -> Eisenstein:
        """Apply complex conjugation to the two coefficients."""
        return Eisenstein(self.a - self.b, -self.b)

    def real(self) -> Interval:
        """Enclose the real part using real omega equal to minus one half."""
        return self.a - self.b / 2


def P(x: F | Interval) -> F | Interval:
    """Evaluate the exact polynomial for the factor constant squared."""
    return x**6 - 7 * x**5 + 6 * x**4 + x**3 + 6 * x**2 - 7 * x + 1


def certify(check: Callable[[str, object], None]) -> None:
    """Check the outer factor and the analytically summed complete excess."""
    lo, hi = F(5938044252, 10**9), F(5938044253, 10**9)
    check('factor root endpoint signs', P(lo) < 0 < P(hi))
    X = Interval(lo, hi)
    derivative = 6 * X**5 - 35 * X**4 + 24 * X**3 + 3 * X**2 + 12 * X - 7
    check('unique root in retained interval', derivative.lo > 0)
    w1 = Eisenstein(2, -1)
    w2 = Eisenstein(0, -1)
    beta1 = Eisenstein(2 * X - 1, 2 - X) / (X**2 - 1)
    beta2 = w2 / X
    beta1_norm2 = (7 * X**2 - 13 * X + 7) / (X**2 - 1) ** 2
    check('zero-free common factor', beta1_norm2.hi < F(1, 4) and (1 / X).hi < F(1, 5))
    k1 = (w1 * Eisenstein(X)) / (X**2 - 1)
    denominator = (
        1 + beta1_norm2 - 1 / X**2 + 2 * (beta1 * beta2.conjugate() * k1).real()
    )
    check('alternating tail denominator positive', denominator.lo > 0)
    A0 = 1 / (X * denominator)
    A1 = k1 * Eisenstein(A0)
    A2 = beta1 * A1 - beta2 * Eisenstein(A0)
    omega_minus_one = Eisenstein(-1, 1)
    alternating_difference = 2 * (omega_minus_one * (A2 - A1)).real()
    row2_difference = 2 * (omega_minus_one * (beta1 * beta1 - beta2 - beta1)).real() / X
    excess = row2_difference - alternating_difference / 2
    check(
        'strict complete selector overrun',
        excess.lo > F(61, 1000) and excess.hi < F(611, 10000),
    )
    x = 5
    for j in range(40):
        check(
            f'actual selector sign {j}', 1 - 2 * (x % 2) == -((-1) ** j) + 2 * (j == 2)
        )
        x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
