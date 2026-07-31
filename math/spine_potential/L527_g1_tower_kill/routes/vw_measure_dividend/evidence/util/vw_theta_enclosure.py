#!/usr/bin/env python3
"""Exact-rational checks for the VW theta dividend."""

from fractions import Fraction
from math import isqrt
from pathlib import Path


def atanh_log_interval(n: int, terms: int = 80) -> tuple[Fraction, Fraction]:
    """Bound log(n) by the positive atanh series, entirely in Q."""
    x = Fraction(n - 1, n + 1)
    total = Fraction(0)
    power = x
    for k in range(terms):
        total += power / (2 * k + 1)
        power *= x * x
    lo = 2 * total
    # Tail <= 2*x^(2m+1)/((2m+1)*(1-x^2)).
    hi = lo + 2 * power / ((2 * terms + 1) * (1 - x * x))
    return lo, hi


def convergents(x: Fraction) -> list[Fraction]:
    out: list[Fraction] = []
    p0, p1, q0, q1 = 0, 1, 1, 0
    while x.denominator != 1:
        a = x.numerator // x.denominator
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
        out.append(Fraction(p1, q1))
        x = 1 / (x - a)
    a = x.numerator
    out.append(Fraction(a * p1 + p0, a * q1 + q0))
    return out


def cf_bracket(lo: Fraction, hi: Fraction) -> tuple[Fraction, Fraction]:
    """Return consecutive CF convergents enclosing [lo, hi]."""
    cs = convergents((lo + hi) / 2)
    best: tuple[Fraction, Fraction] | None = None
    for a, b in zip(cs, cs[1:]):
        left, right = sorted((a, b))
        if left <= lo and hi <= right:
            best = left, right
    if best is None:
        raise AssertionError("precision insufficient for a CF enclosure")
    return best


def sqrt_cf_bracket(d: int, steps: int = 40) -> tuple[Fraction, Fraction]:
    """Bracket sqrt(d) by consecutive convergents of its periodic CF."""
    a0 = isqrt(d)
    m, den, a = 0, 1, a0
    p0, p1, q0, q1 = 0, 1, 1, 0
    cs: list[Fraction] = []
    for _ in range(steps):
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
        cs.append(Fraction(p1, q1))
        if len(cs) >= 2:
            left, right = sorted(cs[-2:])
            if left * left < d < right * right and right - left < Fraction(1, 10**30):
                return left, right
        m = den * a - m
        den = (d - m * m) // den
        a = (a0 + m) // den
    raise AssertionError("sqrt CF enclosure did not converge")


def dec(q: Fraction, places: int = 12) -> str:
    sign = "-" if q < 0 else ""
    q = abs(q)
    whole, rem = divmod(q.numerator, q.denominator)
    digits = []
    for _ in range(places):
        rem *= 10
        digit, rem = divmod(rem, q.denominator)
        digits.append(str(digit))
    return f"{sign}{whole}." + "".join(digits)


ln2_lo, ln2_hi = atanh_log_interval(2)
ln3_lo, ln3_hi = atanh_log_interval(3)
ratio_raw_lo, ratio_raw_hi = ln2_lo / ln3_hi, ln2_hi / ln3_lo
ratio_lo, ratio_hi = cf_bracket(ratio_raw_lo, ratio_raw_hi)

lines = [
    "VW theta exact-rational probe",
    f"log2/log3 CF enclosure: {ratio_lo} < r < {ratio_hi}",
    f"decimal display: ({dec(ratio_lo)}, {dec(ratio_hi)})",
]


def check_case(label: str, ell: int, gamma_factor: Fraction, d: int,
               theta_lo_target: Fraction, theta_hi_target: Fraction) -> None:
    a = 2 * ell
    b_lo, b_hi = sqrt_cf_bracket(d)
    gamma_lo = 1 - gamma_factor * ratio_hi
    gamma_hi = 1 - gamma_factor * ratio_lo
    cap_lo = Fraction(a + 1, a) - b_hi / a
    cap_hi = Fraction(a + 1, a) - b_lo / a
    assert gamma_hi < cap_lo

    numerator_lo = a - 1 + b_lo
    numerator_hi = a - 1 + b_hi
    denominator_lo = 2 - gamma_hi * (a + 1 + b_hi)
    denominator_hi = 2 - gamma_lo * (a + 1 + b_lo)
    assert 0 < denominator_lo <= denominator_hi
    theta_lo = numerator_lo / denominator_hi
    theta_hi = numerator_hi / denominator_lo
    assert theta_lo_target < theta_lo < theta_hi < theta_hi_target

    lines.extend([
        "",
        label,
        f"sqrt({d}) CF enclosure: {b_lo} < sqrt({d}) < {b_hi}",
        f"gamma enclosure: ({gamma_lo}, {gamma_hi})",
        f"Gamma enclosure: ({cap_lo}, {cap_hi})",
        f"PASS gamma < Gamma, certified by upper(gamma) < lower(Gamma)",
        f"theta enclosure: ({theta_lo}, {theta_hi})",
        f"decimal display: ({dec(theta_lo)}, {dec(theta_hi)})",
        f"PASS {theta_lo_target} < theta < {theta_hi_target}",
    ])


# The source-page certificates, checked literally.
assert 2**8 > 3**5
assert 16 * 5 < 9**2
lines.append("PASS source certificates: 2^8 > 3^5 and 16*5 < 9^2")
check_case("(a) l=1, sigma=0", 1, Fraction(1), 5, Fraction(47), Fraction(49))
check_case("(b) l=2, sigma=0, (c,h)=(2,1)", 2, Fraction(3, 2), 17,
           Fraction(9, 2), Fraction(49, 10))

corridor = 1 - 1 / (1 + Fraction(471, 100))
constant_gap = 1 - 1 / (1 + Fraction(48))
assert Fraction(82, 100) < corridor < Fraction(83, 100)
assert Fraction(9795, 10000) < constant_gap < Fraction(9797, 10000)
lines.extend([
    "",
    "(c) ceiling conversion (epsilon suppressed at the displayed theta)",
    f"theta=4.71: 1-1/(1+theta) = {corridor} = {dec(corridor)}",
    "PASS value lies in (0.82, 0.83), so 0.825K is the rounded reading",
    f"theta=48: 1-1/(1+theta) = {constant_gap} = {dec(constant_gap)}",
    "PASS value lies in (0.9795, 0.9797), i.e. approximately 0.9796",
    "",
    "CHECKS=7 FAILURES=0",
])

output = "\n".join(lines) + "\n"
Path(__file__).with_name("output.txt").write_text(output)
print(output, end="")
