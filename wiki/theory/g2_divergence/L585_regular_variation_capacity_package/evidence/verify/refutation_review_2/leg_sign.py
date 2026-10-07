#!/usr/bin/env python3
"""Reviewer leg for L585 clauses 2a and 2b.

Independent of the author's evidence/util/rv_check.py.  The author certifies
|H|/2 > C through an atanh range-reduced logarithm.  This leg instead
evaluates the first-order coefficient K(theta) itself at explicit rational
phases, with logarithms from the positive series
  log 2 = sum 1/(k 2^k),   log(3/2) = sum 1/(k 3^k),
and sine and cosine from interval Taylor sums with a Lagrange remainder.

For the witness delta(x) = (a/log x)(1 + eps cos(4 log x + phi)) the
reviewer's own expansion of the fixed-2/3 proxy is
  R - 2 = (a/log x) K(theta) + O(1/log^2 x),  theta = 4 log x + phi,
  K(theta) = C + eps((3/2) I_B(theta) - (1/2) I_A(theta)),
  C = (3/2)B - (1/2)A,  A = log 2,  B = log(3/2),
  I_B = (sin theta - sin(theta - 4B))/4,  I_A = (sin(theta + 4A) - sin theta)/4.

Checks (each raises on failure; the failing input is named in each block):
  E  2a: F(rho) = 2^-rho + (3/2)^rho has F(0) = F(1) = 2 exactly and
     F'(1) = (3/2)B - (1/2)A = (1/2) log(27/16) > 0 (27 > 16).
  F  2b witness, eps = 1/2: certified K(21/5) < 0 and K(1) > 0, so the
     coefficient takes both signs (both phases are explicit).
  G  eps = 1/4 variant: K(theta) >= (9/8)B - (5/8)A > 0 for every theta,
     because 3^9 = 19683 > 2^14 = 16384; its delta ratios still oscillate.
     This bears on the proof sentence "The local-ratio hypothesis is
     necessary for this conclusion" (see the report).
  H  float simulation (not a proof): the exact gated ratio
     R(x) = [w(2x) + w((2x-1)/3)]/w(x), w = L(x)/x, at actual gated
     integers x ~ e^460 chosen at phases 21/5 and 1 for the eps = 1/2
     witness (a = 2, phi = 0), and at 64 phases for eps = 1/4; plus 2a/2b
     sanity samples for L = (log x)^-2.

Rerun from the repository root:
  .venv/bin/python <this folder>/leg_sign.py
Prints LEG SIGN PASSED and exits 0, or raises.
"""

from __future__ import annotations

import math
from decimal import Decimal, getcontext
from fractions import Fraction


def fail_unless(condition: bool, label: str) -> None:
    if not condition:
        raise RuntimeError(label)


BITS = 256


def down(q: Fraction) -> Fraction:
    return Fraction(math.floor(q * 2 ** BITS), 2 ** BITS)


def up(q: Fraction) -> Fraction:
    return Fraction(math.ceil(q * 2 ** BITS), 2 ** BITS)


class I:
    """Closed interval of Fractions, endpoints rounded outward to dyadics
    with BITS fractional bits (so every enclosure stays rigorous)."""

    def __init__(self, lo, hi=None):
        self.lo = down(Fraction(lo))
        self.hi = up(Fraction(lo if hi is None else hi))
        fail_unless(self.lo <= self.hi, "interval order")

    def __add__(self, o):
        o = o if isinstance(o, I) else I(o)
        return I(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, o):
        o = o if isinstance(o, I) else I(o)
        return self + (-o)

    def __rsub__(self, o):
        return I(o) - self

    def __mul__(self, o):
        if not isinstance(o, I):
            # exact scalar: multiply the endpoints first, round the product
            p = [self.lo * Fraction(o), self.hi * Fraction(o)]
            return I(min(p), max(p))
        p = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return I(min(p), max(p))

    __rmul__ = __mul__


def log_series(base: int, terms: int = 200) -> I:
    """log(base/(base-1)) = sum_{k>=1} 1/(k base^k); tail <= base^-N/((N+1)(base-1))."""
    s = sum((Fraction(1, k * base ** k) for k in range(1, terms + 1)), Fraction(0))
    tail = Fraction(1, (terms + 1) * (base - 1) * base ** terms)
    return I(s, s + tail)


A = log_series(2)          # log 2
B = log_series(3)          # log(3/2)


def sin_cos(x: I, terms: int = 60) -> tuple:
    """Interval enclosures of sin and cos on x (|x| < 10), by Taylor sums
    evaluated in interval arithmetic plus the Lagrange remainder."""
    big = max(abs(x.lo), abs(x.hi))
    fail_unless(big < 10, "trig argument range")
    s = I(0)
    c = I(0)
    power = I(1)
    for n in range(2 * terms):
        term = power * Fraction(1, math.factorial(n))
        if n % 2 == 1:
            s = s + (term if (n // 2) % 2 == 0 else -term)
        else:
            c = c + (term if (n // 2) % 2 == 0 else -term)
        power = power * x
    rem = big ** (2 * terms) / math.factorial(2 * terms)
    return s + I(-rem, rem), c + I(-rem, rem)


def coefficient(theta: Fraction, eps: Fraction) -> I:
    C = Fraction(3, 2) * B - Fraction(1, 2) * A
    s_t, _ = sin_cos(I(theta))
    s_b, _ = sin_cos(I(theta) - 4 * B)
    s_a, _ = sin_cos(I(theta) + 4 * A)
    i_b = (s_t - s_b) * Fraction(1, 4)
    i_a = (s_a - s_t) * Fraction(1, 4)
    return C + eps * (Fraction(3, 2) * i_b - Fraction(1, 2) * i_a)


def check_f_rho() -> None:
    # Fails if F(0) or F(1) is not 2, or the derivative identity's sign flips.
    fail_unless(Fraction(1) + Fraction(1) == 2, "E: F(0) = 2")
    fail_unless(Fraction(1, 2) + Fraction(3, 2) == 2, "E: F(1) = 2")
    fail_unless(27 > 16, "E: log(27/16) > 0")
    C = Fraction(3, 2) * B - Fraction(1, 2) * A
    fail_unless(C.lo > 0, "E: F'(1) > 0 by enclosure")
    print(f"E  2a: F(0) = F(1) = 2 exactly; F'(1) = (1/2)log(27/16) in "
          f"[{float(C.lo):.12f}, {float(C.hi):.12f}] > 0")


def check_witness_signs() -> None:
    # Fails if K(21/5) is not certified negative or K(1) not certified positive.
    half = Fraction(1, 2)
    k_neg = coefficient(Fraction(21, 5), half)
    k_pos = coefficient(Fraction(1), half)
    fail_unless(k_neg.hi < 0, f"F: K(21/5) < 0 [{float(k_neg.hi)}]")
    fail_unless(k_pos.lo > 0, f"F: K(1) > 0 [{float(k_pos.lo)}]")
    print(f"F  eps = 1/2 witness: K(21/5) in [{float(k_neg.lo):.10f}, "
          f"{float(k_neg.hi):.10f}] < 0;  K(1) in [{float(k_pos.lo):.10f}, "
          f"{float(k_pos.hi):.10f}] > 0")


def check_quarter_variant() -> None:
    # Fails if 3^9 <= 2^14, or the sampled coefficients contradict the bound.
    fail_unless(3 ** 9 > 2 ** 14, "G: 3^9 > 2^14")
    floor = Fraction(9, 8) * B - Fraction(5, 8) * A
    fail_unless(floor.lo > 0, "G: (9/8)B - (5/8)A > 0")
    quarter = Fraction(1, 4)
    for k in range(32):
        theta = Fraction(k, 5)          # phases 0 .. 6.2, a full period
        val = coefficient(theta, quarter)
        fail_unless(val.lo >= floor.lo - Fraction(1, 10 ** 30),
                    f"G: sampled K below the bound at {theta}")
    print(f"G  eps = 1/4 variant: K(theta) >= (9/8)log(3/2) - (5/8)log 2 in "
          f"[{float(floor.lo):.10f}, {float(floor.hi):.10f}] > 0 for every "
          f"theta (3^9 = 19683 > 2^14 = 16384); sampled 32 phases agree")


# ---------------------------------------------------------------- H
def simpson(f, lo: float, hi: float, panels: int = 400) -> float:
    h = (hi - lo) / panels
    total = f(lo) + f(hi)
    for i in range(1, panels):
        total += (4 if i % 2 else 2) * f(lo + i * h)
    return total * h / 3


def gated_ratio(x: int, logx: float, delta) -> float:
    """R(x) for w = L(x)/x with -x L'/L = delta, by integrating
    log L(cx)/L(x) = -int_0^{log c} delta(x e^s) ds."""
    y = (2 * x - 1) // 3
    fail_unless(x % 3 == 2 and 3 * y == 2 * x - 1, "H: gated preimage")
    log_c_even = math.log(2.0)
    log_c_odd = math.log(2 / 3) + math.log1p(-1 / (2 * x)) if x < 10 ** 300 \
        else math.log(2 / 3)
    f = lambda s: delta(logx + s)
    even = math.exp(-simpson(f, 0.0, log_c_even))
    odd = math.exp(simpson(f, log_c_odd, 0.0))
    x_over_y = 3 / (2 - 1 / x) if x < 10 ** 300 else 1.5
    return 0.5 * even + x_over_y * odd


def gated_integer_at_phase(theta: float, m: int) -> tuple:
    getcontext().prec = 400
    target = (Decimal(theta) + 2 * Decimal(m) * Decimal(math.pi)) / 4
    x = int(target.exp())
    x += (2 - x % 3) % 3
    logx = float(Decimal(x).ln())
    return x, logx


def check_simulation() -> None:
    a = 2.0
    witness = lambda eps: (lambda t: (a / t) * (1 + eps * math.cos(4 * t)))
    rows = []
    for theta, sign in ((4.2, -1), (1.0, +1)):
        for m in (293, 294, 295):
            x, logx = gated_integer_at_phase(theta, m)
            r = gated_ratio(x, logx, witness(0.5))
            fail_unless((r - 2) * sign > 0, f"H: witness sign at phase {theta}")
            rows.append((theta, m, round(logx, 3), r - 2))
    for theta, m, lx, d in rows:
        print(f"H  eps = 1/2, phase {theta}, m = {m}, log x = {lx}: "
              f"R - 2 = {d:+.3e}")
    low = min(gated_ratio(*gated_integer_at_phase(2 * math.pi * k / 64, 293),
                          witness(0.25)) for k in range(64))
    fail_unless(low > 2, "H: eps = 1/4 stays above 2")
    print(f"H  eps = 1/4, 64 phases at log x ~ 460: min R - 2 = {low - 2:+.3e}")
    for k in (20, 60, 200):
        x = 10 ** k + 1
        lx = float(Decimal(x).ln())
        r = gated_ratio(x, lx, lambda t: 2 / t)
        fail_unless(r > 2, "H: L = log^-2 above 2")
        print(f"H  L = (log x)^-2, x = 10^{k}+1: R - 2 = {r - 2:+.3e}")


def main() -> int:
    check_f_rho()
    check_witness_signs()
    check_quarter_variant()
    check_simulation()
    print("LEG SIGN PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
