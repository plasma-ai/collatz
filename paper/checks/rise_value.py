"""Enclose the largest-rise constant using only integer and rational arithmetic."""

from __future__ import annotations

from fractions import Fraction

# enclosure endpoints printed in the proof, in units of 10^-12
_ENCLOSURES = {
    'F-': (286315396539, 286315396540),
    'B-': (12, 13),
    'F+': (16, 17),
    'B+': (380050696654, 380050696655),
    'ln(4/3)': (287682072451, 287682072452),
    'ln(27/16)': (523248143764, 523248143765),
    'ln(2)': (693147180559, 693147180560),
    'pi_f': (286315396526, 286315396540),
    'pi_3': (380050696637, 380050696655),
    'D_rise': (316140447396, 316140447443),
    'kappa': (436181683396, 436181683484),
}


def _survival(n: int, *, positive: bool) -> tuple[Fraction, Fraction]:
    """Count paths staying on the specified side of zero under both laws."""
    row = [1]
    for i in range(1, n + 1):
        old = row
        row = [
            a + b if (3**k > 2**i) == positive else 0
            for k, (a, b) in enumerate(zip([*old, 0], [0, *old]))
        ]
    fair = Fraction(sum(row), 2**n)
    tilted = Fraction(sum(count * 3**k for k, count in enumerate(row)), 4**n)
    return fair, tilted


def _log_bounds(x: Fraction) -> tuple[Fraction, Fraction]:
    """Enclose ln(x) by the first 20 odd terms and a geometric tail."""
    t = (x - 1) / (x + 1)
    lower = sum(2 * t**i / i for i in range(1, 41, 2))
    return lower, lower + 2 * t**41 / (41 * (1 - t**2))


def _bounds(name: str, lower: Fraction, upper: Fraction) -> tuple[Fraction, Fraction]:
    """Print the endpoints in units of 10^-12 and use only these rounded bounds."""
    assert 0 <= lower <= upper
    scale = 10**12
    lo, hi = lower * scale // 1, -(-upper * scale // 1)
    if name in _ENCLOSURES:
        assert (lo, hi) == _ENCLOSURES[name]
    print(name, lo, hi)
    return Fraction(lo, scale), Fraction(hi, scale)


def main() -> None:
    """Check the survival probabilities and rise constant at depth 512."""
    f_minus, t_minus = _survival(512, positive=False)
    f_plus, t_plus = _survival(512, positive=True)
    print('Depth 512, bounds in units of 10^-12')
    f, f_hi = _bounds('F-', f_minus, f_minus)
    _, t_error = _bounds('B-', t_minus, t_minus)
    _, f_error = _bounds('F+', f_plus, f_plus)
    t, t_hi = _bounds('B+', t_plus, t_plus)
    f, f_hi = _bounds('pi_f', f - t_error, f_hi)
    t, t_hi = _bounds('pi_3', t - f_error, t_hi)
    a, a_hi = _bounds('ln(4/3)', *_log_bounds(Fraction(4, 3)))
    b, b_hi = _bounds('ln(27/16)', *_log_bounds(Fraction(27, 16)))
    c, c_hi = _bounds('ln(2)', *_log_bounds(Fraction(2)))
    _bounds('mu_-', 1 / f_hi, 1 / f)
    _bounds('mean drop', a / (2 * c_hi * f_hi), a_hi / (2 * c * f))
    _bounds('D_rise', 4 * f * t**2 / b_hi, 4 * f_hi * t_hi**2 / b)
    lo = 8 * (f * t) ** 2 / (a_hi * b_hi)
    hi = 8 * (f_hi * t_hi) ** 2 / (a * b)
    lower, upper = _bounds('kappa', c * lo, c_hi * hi)
    assert Fraction(436181683, 10**9) < lower <= upper < Fraction(436181684, 10**9)
    _bounds('median on nonescape', lo, hi)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    main()
