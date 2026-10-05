#!/usr/bin/env python3
"""Weak-duality (Gibbs) certificate for the reconstructed B=2 block alphabet.

The bound certified here is

    theta* := sup { H(p) / Abar(p) : drift(p) >= 0 }  <=  0.3592

over the B = 2 block alphabet, which is STATED here rather than referenced --
the theorem is about exactly this alphabet and no other:

    G       : (tau, A) = (2, 3)                  the word (1,2)
    D1(a)   : (tau, A) = (1, a),     a >= 2      one odd step, valuation a
    D2(a)   : (tau, A) = (2, 1 + a), a >= 3      one ascent then valuation a

with, for a probability vector p on this countable alphabet,

    H(p)     = -sum p_b log2 p_b
    Abar(p)  =  sum p_b A_b
    drift(p) =  sum p_b (tau_b log2 3 - A_b).

WEAK DUALITY.  Fix theta > 0 and lambda >= 0 and put

    Z(theta, lambda) = sum_b 2^(-theta A_b + lambda (tau_b log2 3 - A_b)).

If Z(theta, lambda) <= 1 then every p with Abar(p) < infinity and
drift(p) >= 0 satisfies H(p) <= theta Abar(p), hence theta* <= theta.

Proof.  Write f_b = -theta A_b + lambda drift_b.  By Jensen (equivalently,
nonnegativity of the Kullback-Leibler divergence against the Gibbs measure),

    H(p) + sum_b p_b f_b  =  sum_b p_b log2 (2^(f_b) / p_b)
                          <= log2 sum_b 2^(f_b)  =  log2 Z  <=  0,

so H(p) <= -sum p_b f_b = theta Abar(p) - lambda drift(p) <= theta Abar(p),
using lambda >= 0 and drift(p) >= 0.  QED.

Z has a closed form.  With L = log2 3, s = theta + lambda and t = 2^(-s),

    Z = 2^(-3 theta + lambda (2L - 3))
      + 2^(lambda L)                     t^2 / (1 - t)
      + 2^(-theta + 2 lambda L - lambda) t^3 / (1 - t).

Every term is increasing in L and in t, so substituting rational UPPER bounds
for L and for t yields a rational upper bound for Z.  All bounds below come
from positive-term series with explicit remainders, evaluated in exact
rational arithmetic with directed rounding; the log2(3) bound additionally
carries a one-line integer audit.
"""

from __future__ import annotations

import math
from fractions import Fraction

GRAIN = 10**30  # rounding grain for every directed coarsening
LOG_TERMS = 140
EXP_TERMS = 60


def ceil_to(value: Fraction, grain: int = GRAIN) -> Fraction:
    """Least multiple of ``1/grain`` at or above ``value``."""

    return Fraction(-((-value.numerator * grain) // value.denominator), grain)


def floor_to(value: Fraction, grain: int = GRAIN) -> Fraction:
    """Greatest multiple of ``1/grain`` at or below ``value``."""

    return Fraction((value.numerator * grain) // value.denominator, grain)


def log_bounds(base: int) -> tuple[Fraction, Fraction]:
    """Bounds for ``ln(base/(base-1))`` from ``sum_k 1/(k base^k)``.

    Every term is positive, so the partial sum is a lower bound, and the tail
    is at most ``1/((n+1)(base-1)base^n)``.
    """

    total = Fraction(0)
    for k in range(1, LOG_TERMS + 1):
        total += Fraction(1, k * base**k)
    tail = Fraction(1, (LOG_TERMS + 1) * (base - 1) * base**LOG_TERMS)
    return floor_to(total), ceil_to(total + tail)


def exp_bounds(y: Fraction) -> tuple[Fraction, Fraction]:
    """Bounds for ``exp(y)`` at ``y >= 0`` from the series with a tail bound."""

    if y < 0:
        raise ValueError(("exp_bounds expects y >= 0", y))
    total = Fraction(0)
    term = Fraction(1)
    for k in range(EXP_TERMS + 1):
        if k:
            term = term * y / k
        total += term
    next_term = term * y / (EXP_TERMS + 1)
    if y >= EXP_TERMS + 2:
        raise ValueError(("series tail bound needs y < n+2", y))
    tail = next_term / (1 - y / (EXP_TERMS + 2))
    return floor_to(total), ceil_to(total + tail)


class Constants:
    """Rigorous rational bounds for ln 2, ln 3 and log2 3."""

    def __init__(self) -> None:
        self.ln2_low, self.ln2_high = log_bounds(2)
        ln_three_halves_low, ln_three_halves_high = log_bounds(3)
        self.ln3_low = floor_to(self.ln2_low + ln_three_halves_low)
        self.ln3_high = ceil_to(self.ln2_high + ln_three_halves_high)
        # log2 3 = ln3 / ln2, then coarsened to a denominator small enough for
        # the integer audit 2^numerator >= 3^denominator.
        self.log2_three_high = ceil_to(self.ln3_high / self.ln2_low, 10**6)

    def audit(self) -> bool:
        """Check the log2(3) upper bound by one exact integer inequality."""

        bound = self.log2_three_high
        return 2**bound.numerator >= 3**bound.denominator

    def two_to(self, exponent: Fraction) -> Fraction:
        """Rational upper bound for ``2^exponent`` at any rational exponent."""

        if exponent >= 0:
            _, high = exp_bounds(exponent * self.ln2_high)
            return high
        low, _ = exp_bounds(-exponent * self.ln2_low)
        return ceil_to(1 / low)


def partition_upper(theta: Fraction, lam: Fraction, constants: Constants) -> Fraction | None:
    """Rational upper bound for ``Z(theta, lambda)``; ``None`` if ``t >= 1``."""

    log_three = constants.log2_three_high
    t_high = constants.two_to(-(theta + lam))
    if t_high >= 1:
        return None
    tail = 1 - t_high
    growth = constants.two_to(-3 * theta + lam * (2 * log_three - 3))
    descent_one = constants.two_to(lam * log_three) * t_high**2 / tail
    descent_two = (
        constants.two_to(-theta + 2 * lam * log_three - lam) * t_high**3 / tail
    )
    return ceil_to(growth + descent_one + descent_two)


def partition_float(theta: float, lam: float) -> float:
    """Floating-point ``Z``, for exploration only."""

    log_three = math.log2(3.0)
    t = 2.0 ** (-(theta + lam))
    if t >= 1.0:
        return math.inf
    return (
        2.0 ** (-3 * theta + lam * (2 * log_three - 3))
        + 2.0 ** (lam * log_three) * t**2 / (1 - t)
        + 2.0 ** (-theta + 2 * lam * log_three - lam) * t**3 / (1 - t)
    )


def best_lambda(theta: float) -> tuple[float, float]:
    """Ternary-search the minimizing lambda and return ``(lambda, Z)``."""

    low, high = 0.0, 40.0
    for _ in range(300):
        mid_low = low + (high - low) / 3
        mid_high = high - (high - low) / 3
        if partition_float(theta, mid_low) <= partition_float(theta, mid_high):
            high = mid_high
        else:
            low = mid_low
    lam = (low + high) / 2
    return lam, partition_float(theta, lam)


def saddle_of_truncation(cutoff: int) -> float:
    """The method's saddle value on the alphabet truncated at ``A <= cutoff``.

    Independent of the closed form above: it sums the truncated alphabet term
    by term.  Because every dropped block has positive weight, this is a lower
    bound for the saddle of the full alphabet, so it brackets how much slack
    the target 0.3592 actually has.
    """

    log_three = math.log2(3.0)
    blocks = [(2, 3)]
    blocks += [(1, a) for a in range(2, cutoff + 1)]
    blocks += [(2, 1 + a) for a in range(3, cutoff + 1)]

    def partition(theta: float, lam: float) -> float:
        return sum(
            2.0 ** (-theta * A + lam * (tau * log_three - A)) for tau, A in blocks
        )

    def root(lam: float) -> float:
        low, high = 0.0, 5.0
        for _ in range(200):
            mid = (low + high) / 2
            if partition(mid, lam) > 1.0:
                low = mid
            else:
                high = mid
        return (low + high) / 2

    low, high = 0.0, 40.0
    for _ in range(300):
        mid_low = low + (high - low) / 3
        mid_high = high - (high - low) / 3
        if root(mid_low) <= root(mid_high):
            high = mid_high
        else:
            low = mid_low
    return root((low + high) / 2)


def certify(theta: Fraction, constants: Constants) -> tuple[Fraction, Fraction] | None:
    """Search a rational lambda whose Z upper bound is at most 1."""

    lam_float, _ = best_lambda(float(theta))
    grain = 10**6
    centre = ceil_to(Fraction(lam_float), grain)
    for offset in range(0, 400):
        for signed in ((offset,) if offset == 0 else (offset, -offset)):
            lam = centre + Fraction(signed, grain)
            if lam < 0:
                continue
            bound = partition_upper(theta, lam, constants)
            if bound is not None and bound <= 1:
                return lam, bound
    return None


def main() -> int:
    constants = Constants()
    print("rigorous constants")
    print(
        f"  ln 2  in [{float(constants.ln2_low):.15f}, {float(constants.ln2_high):.15f}]"
    )
    print(
        f"  ln 3  in [{float(constants.ln3_low):.15f}, {float(constants.ln3_high):.15f}]"
    )
    bound = constants.log2_three_high
    print(
        f"  log2 3 <= {bound} = {float(bound):.12f}; integer audit "
        f"2^{bound.numerator} >= 3^{bound.denominator}: {constants.audit()}"
    )

    print("\nfloating-point exploration (not a certificate)")
    for theta in (0.3595, 0.3592, 0.3591, 0.359, 0.3585, 0.358):
        lam, value = best_lambda(theta)
        print(f"  theta={theta:.4f}  best lambda={lam:.6f}  Z={value:.10f}")
    for cutoff in (60, 200, 400):
        print(
            f"  saddle theta of the alphabet truncated at A<={cutoff}: "
            f"{saddle_of_truncation(cutoff):.8f}"
        )

    print("\nrigorous rational certificates (exact arithmetic throughout)")
    certified: list[tuple[Fraction, Fraction, Fraction]] = []
    for theta in (
        Fraction(3592, 10000),
        Fraction(35920, 100000),
        Fraction(35919, 100000),
        Fraction(359195, 1000000),
    ):
        found = certify(theta, constants)
        if found is None:
            print(f"  theta = {theta} = {float(theta):.7f}: no certificate found")
            continue
        lam, value = found
        certified.append((theta, lam, value))
        print(
            f"  theta = {theta} = {float(theta):.7f}  lambda = {lam} = "
            f"{float(lam):.7f}  Z_upper = {float(value):.14f} <= 1  CERTIFIED"
        )

    if not certified:
        print("\nNO CERTIFICATE -- the target is not established by this method")
        return 1
    theta, lam, value = min(certified, key=lambda row: row[0])
    print(
        f"\nSHARPEST CERTIFIED: theta* <= {theta} = {float(theta)}\n"
        f"  witness lambda = {lam}\n"
        f"  Z upper bound  = {value}\n"
        f"                 = {float(value):.15f} <= 1"
    )
    print(
        "  the docket's target 0.3592 follows a fortiori"
        if theta <= Fraction(3592, 10000)
        else "  WARNING: the docket's target 0.3592 is NOT certified"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
