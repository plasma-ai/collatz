#!/usr/bin/env python3
"""Certified finite checks for the D4 regularly-varying/capacity probe.

All inequalities that decide PASS/FAIL use fractions.Fraction (including
rigorous logarithm and trigonometric enclosures).  Decimal strings in the JSON
are presentation only.  No third-party package is used.

Rerun (from this directory):
  python3 rv_check.py            # writes output/rv_results.json
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


def require(condition: bool, label: str) -> None:
    if not condition:
        raise RuntimeError(label)


@dataclass(frozen=True)
class Iv:
    lo: Fraction
    hi: Fraction

    def __post_init__(self) -> None:
        if self.lo > self.hi:
            raise ValueError("reversed interval")

    def __add__(self, other: "Iv") -> "Iv":
        return Iv(self.lo + other.lo, self.hi + other.hi)

    def __neg__(self) -> "Iv":
        return Iv(-self.hi, -self.lo)

    def __sub__(self, other: "Iv") -> "Iv":
        return self + (-other)

    def __mul__(self, other: "Iv") -> "Iv":
        products = (
            self.lo * other.lo,
            self.lo * other.hi,
            self.hi * other.lo,
            self.hi * other.hi,
        )
        return Iv(min(products), max(products))

    def reciprocal(self) -> "Iv":
        if self.lo <= 0 <= self.hi:
            raise ZeroDivisionError("interval contains zero")
        return Iv(Fraction(1, 1) / self.hi, Fraction(1, 1) / self.lo)

    def __truediv__(self, other: "Iv") -> "Iv":
        return self * other.reciprocal()

    def pow_nat(self, exponent: int) -> "Iv":
        if exponent < 0:
            raise ValueError("negative exponent")
        if exponent == 0:
            return point(Fraction(1))
        result = point(Fraction(1))
        base = self
        n = exponent
        while n:
            if n & 1:
                result = result * base
            base = base * base
            n >>= 1
        return result


def point(q: Fraction | int) -> Iv:
    value = Fraction(q)
    return Iv(value, value)


def scale(q: Fraction | int, x: Iv) -> Iv:
    return point(Fraction(q)) * x


def pow2(k: int) -> Fraction:
    return Fraction(1 << k, 1) if k >= 0 else Fraction(1, 1 << (-k))


def floor_log2(q: Fraction) -> int:
    if q <= 0:
        raise ValueError("logarithm domain")
    k = q.numerator.bit_length() - q.denominator.bit_length()
    while q < pow2(k):
        k -= 1
    while q >= pow2(k + 1):
        k += 1
    return k


def atanh_nonnegative(u: Fraction, terms: int = 70) -> Iv:
    """Enclose atanh(u), 0 <= u <= 1/3, by a positive series tail."""
    if not (0 <= u <= Fraction(1, 3)):
        raise ValueError(f"atanh reduction outside [0,1/3]: {u}")
    total = Fraction(0)
    power = u
    u2 = u * u
    for k in range(terms):
        total += power / (2 * k + 1)
        power *= u2
    first_denominator = 2 * terms + 1
    tail = power / (first_denominator * (1 - u2))
    return Iv(total, total + tail)


@lru_cache(maxsize=None)
def log_fraction(q: Fraction, terms: int = 70) -> Iv:
    """Rigorous natural-log enclosure using binary range reduction.

    q = 2^k r with 1 <= r < 2, followed by
      log r = 2 atanh((r-1)/(r+1)).
    The atanh argument is at most 1/3, so the exact rational tail is fast.
    """
    if q <= 0:
        raise ValueError("logarithm domain")
    k = floor_log2(q)
    r = q / pow2(k)
    if not (1 <= r < 2):
        raise AssertionError((q, k, r))
    u = (r - 1) / (r + 1)
    logr = scale(2, atanh_nonnegative(u, terms))
    log2 = scale(2, atanh_nonnegative(Fraction(1, 3), terms))
    return logr + scale(k, log2)


def sqrt_fraction(q: Fraction, bits: int = 220) -> Iv:
    """Dyadic enclosure of sqrt(q), decided by exact integer squares."""
    if q < 0:
        raise ValueError("square-root domain")
    scaled_floor = (q.numerator << (2 * bits)) // q.denominator
    m = math.isqrt(scaled_floor)
    denominator = 1 << bits
    lo = Fraction(m, denominator)
    hi = Fraction(m + 1, denominator)
    require(lo * lo <= q < hi * hi, "dyadic square-root bracket")
    return Iv(lo, hi)


def decimal(q: Fraction, digits: int = 28) -> str:
    with localcontext() as ctx:
        ctx.prec = digits
        return str(Decimal(q.numerator) / Decimal(q.denominator))


def report_iv(x: Iv) -> dict[str, str]:
    return {
        "lo": decimal(x.lo),
        "hi": decimal(x.hi),
        "width": decimal(x.hi - x.lo, 12),
    }


def log_corrected_factor(x: int, a: int, future_multiplier: Fraction = Fraction(1)) -> Iv:
    """Enclose R for w(x)=1/(x log(x)^a), optionally jumping at 2x."""
    if x % 3 != 2:
        raise ValueError("x must be gated (2 mod 3)")
    y = (2 * x - 1) // 3
    lx = log_fraction(Fraction(x))
    l2x = log_fraction(Fraction(2 * x))
    ly = log_fraction(Fraction(y))
    first = scale(Fraction(1, 2) * future_multiplier, (lx / l2x).pow_nat(a))
    second = scale(Fraction(x, y), (lx / ly).pow_nat(a))
    return first + second


def power_half_factor(x: int) -> Iv:
    if x % 3 != 2:
        raise ValueError("x must be gated")
    y = (2 * x - 1) // 3
    return sqrt_fraction(Fraction(1, 2)) + sqrt_fraction(Fraction(x, y))


def power_two_factor(x: int) -> Fraction:
    if x % 3 != 2:
        raise ValueError("x must be gated")
    y = (2 * x - 1) // 3
    return Fraction(1, 4) + Fraction(x * x, y * y)


def taylor_sin_at_rational(x: Fraction, terms: int = 45) -> Iv:
    total = Fraction(0)
    term = x
    total += term
    for k in range(1, terms):
        term *= -x * x / ((2 * k) * (2 * k + 1))
        total += term
    remainder = abs(x) ** (2 * terms) / math.factorial(2 * terms)
    return Iv(total - remainder, total + remainder)


def taylor_cos_at_rational(x: Fraction, terms: int = 45) -> Iv:
    total = Fraction(1)
    term = Fraction(1)
    for k in range(1, terms):
        term *= -x * x / ((2 * k - 1) * (2 * k))
        total += term
    remainder = abs(x) ** (2 * terms - 1) / math.factorial(2 * terms - 1)
    return Iv(total - remainder, total + remainder)


def trig_over_interval(x: Iv, which: str) -> Iv:
    midpoint = (x.lo + x.hi) / 2
    radius = (x.hi - x.lo) / 2
    center = (
        taylor_sin_at_rational(midpoint)
        if which == "sin"
        else taylor_cos_at_rational(midpoint)
    )
    # Both sin and cos are globally 1-Lipschitz.
    return Iv(center.lo - radius, center.hi + radius)


def square_lower(x: Iv) -> Fraction:
    if x.lo <= 0 <= x.hi:
        return Fraction(0)
    return min(x.lo * x.lo, x.hi * x.hi)


def smooth_counterexample_certificate() -> dict[str, object]:
    """Prove |H(4)|/2 > C for the smooth normalized counterexample.

    A=log 2, B=log(3/2),
      C=(3/2)B-(1/2)A,
      H=(3/2)∫_{-B}^0 e^(4is)ds-(1/2)∫_0^A e^(4is)ds.
    The inequality lets a positive modulation 1+(1/2)cos(4t+phi)
    reverse the planned second-order sign along a phase subsequence.
    """
    A = log_fraction(Fraction(2))
    B = log_fraction(Fraction(3, 2))
    C = scale(Fraction(3, 2), B) - scale(Fraction(1, 2), A)
    sin4A = trig_over_interval(scale(4, A), "sin")
    cos4A = trig_over_interval(scale(4, A), "cos")
    sin4B = trig_over_interval(scale(4, B), "sin")
    cos4B = trig_over_interval(scale(4, B), "cos")
    real_h = scale(
        Fraction(1, 4),
        scale(Fraction(3, 2), sin4B) - scale(Fraction(1, 2), sin4A),
    )
    imag_h = scale(
        Fraction(1, 4),
        scale(Fraction(3, 2), cos4B - point(1))
        - scale(Fraction(1, 2), point(1) - cos4A),
    )
    h_sq_lower = square_lower(real_h) + square_lower(imag_h)
    rhs_upper = 4 * C.hi * C.hi
    require(C.lo > 0, "counterexample coefficient C is positive")
    require(h_sq_lower > rhs_upper, "|H|/2 exceeds C")
    return {
        "C": report_iv(C),
        "Re_H": report_iv(real_h),
        "Im_H": report_iv(imag_h),
        "H_squared_lower": decimal(h_sq_lower),
        "four_C_squared_upper": decimal(rhs_upper),
        "certified_half_abs_H_gt_C": True,
    }


def rv_sample_checks() -> dict[str, object]:
    rows: list[dict[str, object]] = []
    for exponent in (2, 3):
        for scale_power in range(3, 13):
            x = 10**scale_power + 1  # 10^k+1 == 2 (mod 3)
            factor = log_corrected_factor(x, exponent)
            require(factor.lo > 2, f"log-corrected factor at x={x}, a={exponent}")
            rows.append(
                {
                    "family": f"1/(x log(x)^{exponent})",
                    "x": str(x),
                    "R": report_iv(factor),
                    "certified": "R>2",
                }
            )
    for scale_power in range(3, 13):
        x = 10**scale_power + 1
        below = power_half_factor(x)
        above = power_two_factor(x)
        require(below.hi < 2, f"rho<1 sample below 2 at x={x}")
        require(above > 2, f"rho>1 sample above 2 at x={x}")
        rows.append(
            {
                "family": "x^(-1/2)",
                "x": str(x),
                "R": report_iv(below),
                "certified": "R<2",
            }
        )
        rows.append(
            {
                "family": "x^(-2)",
                "x": str(x),
                "R_exact_decimal": decimal(above),
                "certified": "R>2",
            }
        )
    # Infinite slowly-varying step family:
    # x_n=3*2^(2^n)+2, threshold M_n=2*x_n, jump 1-1/(n+2).
    # The log^-2 base makes it summable; jump sizes tend to zero and
    # thresholds have ratios tending to infinity, so the product is SV.
    n = 8
    x = 3 * (1 << (1 << n)) + 2
    jump = Fraction(n + 1, n + 2)
    lumpy = log_corrected_factor(x, 2, jump)
    require(lumpy.hi < 2, "lumpy witness lies below 2")
    return {
        "rows": rows,
        "lumpy_step_witness": {
            "n": n,
            "x": str(x),
            "x_mod_3": x % 3,
            "future_jump": f"{jump.numerator}/{jump.denominator}",
            "R": report_iv(lumpy),
            "certified": "R<2",
            "family": (
                "L(x)=log(x)^(-2)*product_{M_k<=x}(1-1/(k+2)), "
                "M_k=2*(3*2^(2^k)+2)"
            ),
        },
    }


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError
    return (n & -n).bit_length() - 1


def toy_tree() -> dict[str, object]:
    """Exact small-level calibration on the gated integer backward tree.

    E(x)=2x always; O(x)=(2x-1)/3 iff x=2 mod 3.  Paths, not endpoint
    values, are retained, because words label the tubes.

    The exact target window predicate is not available on the lead card.  We
    therefore report two explicit v2(x+1) proxy counts and test the three
    candidate contents on the stronger family of *all* paths.  Nothing here is
    an inductive tail certificate.
    """
    root = 1_000_001
    require(root % 3 == 2, "toy-tree root lies in the native gate")
    states = [root]
    levels: list[dict[str, object]] = []
    half_lambda = Fraction(97, 50)  # 1.94
    half_local_max = point(Fraction(0))
    log_local_min = None
    for j in range(21):
        vals = [v2(x + 1) for x in states]
        proxy_quarter = (j + 3) // 4
        proxy_recorded = (6637 * j + 9999) // 10000
        max_height = max(states)
        min_height = min(states)

        # All-even path has max_height=2^j*root exactly.  Hence the minimum
        # power-half point weight relative to root is exactly 2^(-j/2).
        power_floor = sqrt_fraction(Fraction(root, max_height))
        power_haar = scale(1 << j, power_floor)

        lr = scale(
            Fraction(root, max_height),
            (log_fraction(Fraction(root)) / log_fraction(Fraction(max_height))).pow_nat(2),
        )
        log_haar = scale(1 << j, lr)

        levels.append(
            {
                "j": j,
                "path_count": len(states),
                "distinct_endpoints": len(set(states)),
                "min_height": str(min_height),
                "max_height": str(max_height),
                "proxy_v2_ge_ceil_j_over_4": sum(v >= proxy_quarter for v in vals),
                "proxy_v2_ge_ceil_0_6637j": sum(v >= proxy_recorded for v in vals),
                "max_v2_x_plus_1": max(vals),
                "power_half_min_weight_over_root": report_iv(power_floor),
                "power_half_min_weight_over_haar": report_iv(power_haar),
                "log2_min_weight_over_root": report_iv(lr),
                "log2_min_weight_over_haar": report_iv(log_haar),
                "maxitive_level_capacity": 1,
            }
        )

        next_states: list[int] = []
        for x in states:
            next_states.append(2 * x)
            if x % 3 == 2:
                gated_half = power_half_factor(x)
                half_local_max = Iv(
                    max(half_local_max.lo, gated_half.lo),
                    max(half_local_max.hi, gated_half.hi),
                )
                gated_log = log_corrected_factor(x, 2)
                if log_local_min is None:
                    log_local_min = gated_log
                else:
                    log_local_min = Iv(
                        min(log_local_min.lo, gated_log.lo),
                        min(log_local_min.hi, gated_log.hi),
                    )
                next_states.append((2 * x - 1) // 3)
        states = next_states

    require(half_local_max.hi < half_lambda, "half-power local cap")
    require(
        log_local_min is not None and log_local_min.lo > 2,
        "logarithmic gauge local factor above 2",
    )
    require(levels[-1]["path_count"] > 1, "toy tree branches")

    # The advertised theta=0.96 lower-floor condition already fails for the
    # power weight at j=1.  Raise the algebraic inequality to the 50th power:
    # (m_j/w(root))^50 >= lambda^(50j)/2^(48j) would be required.
    j = 1
    lhs = Fraction(root, 2 * root) ** 25
    rhs = half_lambda ** (50 * j) / (2 ** (48 * j))
    require(lhs < rhs, "theta=0.96 floor comparison fails")

    return {
        "model": {
            "root": root,
            "even_branch": "E(x)=2x",
            "odd_branch": "O(x)=(2x-1)/3 iff x=2 mod 3",
            "tube_identity": "accepted words are retained with multiplicity",
            "target_gap": (
                "The lead card does not pin the exact Theta/window predicate or "
                "the height-to-tube map; proxy counts are calibration only."
            ),
        },
        "levels": levels,
        "candidate_verdicts": {
            "power_x^-1/2": {
                "sub_duplication": "PASS on visited nodes with lambda=97/50",
                "local_R_max": report_iv(half_local_max),
                "tube_uniformity_theta_24_25": (
                    "FAIL already at j=1 by exact 50th-power comparison"
                ),
                "height_vs_Haar": (
                    "FAIL on all-even tubes: normalized ratio is 2^(j/2), "
                    "not level-uniform"
                ),
                "global_finiteness": "FAIL: sum x^(-1/2) diverges",
            },
            "one_over_x_log2_x": {
                "sub_duplication": "FAIL: every visited gated R has certified R>2",
                "local_R_min": report_iv(log_local_min),
                "tube_uniformity_theta_24_25": "moot after duplication failure",
                "height_vs_Haar": (
                    "FAIL on all-even tubes: ratio=(log root/log(2^j root))^2 "
                    "tends to zero"
                ),
                "global_finiteness": "PASS: integral/series converges",
            },
            "constant_maxitive_capacity": {
                "max_duplication": "PASS trivially with lambda=1",
                "disjoint_splitting": (
                    "FAIL: capacity of every nonempty level family is 1 while "
                    "path_count grows above 1"
                ),
                "tube_count": "FAIL: maxitivity supplies no factor #P_j",
                "height_vs_Haar": "FAIL: capacity/Haar=2^j",
                "global_finiteness": "PASS: capacity(root)=1",
            },
        },
        "exact_power_floor_failure": {
            "j": 1,
            "lhs_decimal": decimal(lhs),
            "rhs_decimal": decimal(rhs),
            "certified_lhs_lt_rhs": True,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).parent / "output" / "rv_results.json",
        help="JSON destination (defaults beside this script)",
    )
    args = parser.parse_args()
    result = {
        "arithmetic": (
            "All decision inequalities use Fraction; logs use range-reduced "
            "atanh series with an exact geometric tail; square roots use "
            "dyadic integer-square enclosures; trig uses rational Taylor "
            "remainders plus a Lipschitz interval lift."
        ),
        "python": sys.version,
        "rv_samples": rv_sample_checks(),
        "smooth_normalized_counterexample": smooth_counterexample_certificate(),
        "capacity_toy": toy_tree(),
        "all_assertions_passed": True,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"wrote output/{args.output.name}")
    print("all exact/interval assertions passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
