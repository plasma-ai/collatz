#!/usr/bin/env python3
"""Disjoint verifier for the frozen theta-phase-certificate subject.

The author engine builds a standard word, performs 1,653 prefix/bisect
queries, and constructs the admissible census by dynamic programming.  This
keeper instead uses only the closed geometric presentation of the 57 states
and exhaustively enumerates all C(59,3) unordered triples.  Its phase leg
compares the frozen display's recorded sign against the hand-derived one as
constants (the derivation is prose in the report, not a keeper computation)
and computes the numeric witness separating the two phases.  It imports no
author code or repository module.

Normal success means that the keeper has reproduced the finite facts and the
exact witness refuting the filed dual identity.  A planted control must make
the same verdict path fail and exits 1.  An ineffective control or an
unexpected internal failure exits 2.  No Python ``assert`` gates a verdict.
"""

from __future__ import annotations

import argparse
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import combinations_with_replacement


P = 44_835_377_399
W = 203_490
DIM = 46
BASE = 33_002_611_711
OVERLAP_BOUND = 1_653
SUPPORT_BOUND = 32_509
PLANTED_PHASE = 2_147_977
EXPECTED_MIN_PIN = 2_147_978

CONTROLS = ("widen-window", "repair-dual-sign", "unsafe-decimal")


def fraction_from_decimal(text: str) -> Fraction:
    """Parse a finite decimal exactly, without a binary float."""
    return Fraction(Decimal(text))


def show_fraction(value: Fraction, places: int = 30) -> str:
    getcontext().prec = places + 12
    out = Decimal(value.numerator) / Decimal(value.denominator)
    return f"{out:.{places}f}"


def geometric_alphabet() -> list[tuple[tuple[int, int], int]]:
    """Build Sigma from beta*G^z, not from the author's standard-word route."""
    u, v = 46, 29  # 41*u - 65*v = 1
    if 41 * u - 65 * v != 1:
        raise RuntimeError("Bezout constants do not solve 41u-65v=1")
    generator = pow(2, u, P) * pow(3, -v, P) % P
    delta = -5
    beta = (
        pow(3, -1, P)
        * pow((pow(generator, delta, P) - 1) % P, -1, P)
    ) % P
    inv2 = pow(2, -1, P)

    states = [
        ((z, +1), beta * pow(generator, z, P) % P)
        for z in range(-22, 7)
    ]
    states.extend(
        ((z, -1), (-beta * pow(generator, z, P) * inv2) % P)
        for z in range(-4, 24)
    )
    return states


def direct_triples(values: list[int]) -> list[int]:
    """Enumerate all 32,509 relaxed state multisets directly."""
    return [
        (BASE + values[i] + values[j] + values[k]) % P
        for i, j, k in combinations_with_replacement(range(len(values)), 3)
    ]


def interval_count(pins: list[int], phase: int, width: int) -> int:
    """Count configurations in phase+{1,...,width} modulo P."""
    return sum(1 for pin in pins if 1 <= (pin - phase) % P <= width)


def distinct_interval_count(pins: list[int], phase: int, width: int) -> int:
    return sum(1 for pin in set(pins) if 1 <= (pin - phase) % P <= width)


def rational_bounds() -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Return tight/coarse Q bounds and the B=1729/1730 boundary values.

    For x=1/160000, m^2 >= 4+5(m-2) for m>=2, hence
      theta(x) <= 1+2x+2x^4/(1-x^5).
    The coarser product bound uses theta(x) <= 1+2x/(1-x).
    """
    x = Fraction(1, 160_000)
    theta_tight = 1 + 2 * x + 2 * x**4 / (1 - x**5)
    theta_coarse = 1 + 2 * x / (1 - x)

    def aggregate(theta_hi: Fraction, per_shift: int) -> Fraction:
        return (
            2 * DIM * per_shift * x
            + SUPPORT_BOUND * (theta_hi**DIM - 1 - 2 * DIM * x)
        )

    tight = aggregate(theta_tight, OVERLAP_BOUND)
    coarse = aggregate(theta_coarse, OVERLAP_BOUND)
    at_1729 = aggregate(theta_tight, 1_729)
    at_1730 = aggregate(theta_tight, 1_730)
    return tight, coarse, at_1729, at_1730


def positive_taylor(exponent: Fraction, terms: int) -> Fraction:
    """A rigorous lower bound for exp(exponent), for exponent > 0."""
    if exponent <= 0 or terms < 1:
        raise ValueError("positive Taylor bound requires exponent>0 and terms>=1")
    total = Fraction(1)
    term = Fraction(1)
    for k in range(1, terms):
        term *= exponent / k
        total += term
    return total


def aggregate_from_x(x: Fraction, per_shift: int) -> Fraction:
    """Coarse product majorant used for the auxiliary threshold checks."""
    theta_hi = 1 + 2 * x / (1 - x)
    return (
        2 * DIM * per_shift * x
        + SUPPORT_BOUND * (theta_hi**DIM - 1 - 2 * DIM * x)
    )


def auxiliary_thresholds() -> tuple[Fraction, Fraction, Fraction, Fraction]:
    # s=9/20: pi/s^2 > 1256/81.  A finite positive Taylor sum is a
    # lower bound for the exponential, hence its reciprocal is an upper x.
    e_low = positive_taylor(Fraction(1256, 81), 200)
    q_low = aggregate_from_x(1 / e_low, SUPPORT_BOUND)

    # s=1/2 with pi>3.14 gives 4*pi>12.56=314/25.
    e_314 = positive_taylor(Fraction(314, 25), 100)
    x_314 = 1 / e_314
    q_3091 = aggregate_from_x(x_314, 3_091)
    q_3092 = aggregate_from_x(x_314, 3_092)

    # The displayed endpoint 0.4588 is 1147/2500 exactly.  Monotonicity in
    # s reduces every smaller s to this endpoint.
    s_endpoint = Fraction(1147, 2500)
    exponent = Fraction(157, 50) / (s_endpoint**2)
    e_endpoint = positive_taylor(exponent, 160)
    q_endpoint = aggregate_from_x(1 / e_endpoint, SUPPORT_BOUND)
    return q_low, q_3091, q_3092, q_endpoint


def run(control: str) -> int:
    states = geometric_alphabet()
    values = [residue for _, residue in states]

    # Pairwise oriented differences are a deliberately different spacing
    # primitive from sorting and inspecting adjacent gaps.
    oriented = [
        (right - left) % P
        for left in values
        for right in values
        if left != right
    ]
    min_gap = min(oriented)

    pins = direct_triples(values)
    unique_pins = set(pins)
    min_positive_pin = min(pin for pin in unique_pins if pin > 0)

    query_width = EXPECTED_MIN_PIN if control == "widen-window" else W
    literal_count = interval_count(pins, 0, query_width)
    positive_count = interval_count(pins, PLANTED_PHASE, W)
    positive_distinct = distinct_interval_count(pins, PLANTED_PHASE, W)
    negative_count = interval_count(pins, -PLANTED_PHASE, W)

    tight, coarse, at_1729, at_1730 = rational_bounds()
    q_low, q_3091, q_3092, q_endpoint = auxiliary_thresholds()
    tight_display = fraction_from_decimal("0.955733278814339005")
    coarse_text = (
        "0.955850174498398738"
        if control == "unsafe-decimal"
        else "0.955850174498398739"
    )
    coarse_display = fraction_from_decimal(coarse_text)

    # With rho(Lambda_r)=P^-1 sum_k e(-kr/P)T(k) and
    # hat(S)(k)=sum_x e(-kx/P), expanding F(x-c-t) gives e(+kt/P).
    # The frozen page files -1 instead.  Its displayed RHS is Q(-t).
    correct_t_sign = +1
    filed_t_sign = +1 if control == "repair-dual-sign" else -1

    checks = [
        ("57-state geometric alphabet", len(states) == 57 == len(set(values)),
         f"states={len(states)} distinct={len(set(values))}"),
        ("exact pairwise cyclic spacing", min_gap == 20_073_029 > W,
         f"min_gap={min_gap} W={W}"),
        ("direct relaxed triple inventory", len(pins) == 32_509,
         f"triples={len(pins)} distinct_residues={len(unique_pins)}"),
        ("literal interval is empty", literal_count == 0,
         f"width={query_width} configurations={literal_count}"),
        ("least positive relaxed pin", min_positive_pin == EXPECTED_MIN_PIN,
         f"least={min_positive_pin}"),
        ("opposite planted phases separate", positive_count == 1
         and positive_distinct == 1 and negative_count == 0,
         f"N_multiset(+t)={positive_count} N_set(+t)={positive_distinct} "
         f"N_multiset(-t)={negative_count}"),
        ("tight printed decimal is a safe upper bound", tight < tight_display,
         f"exact={show_fraction(tight)} display={tight_display}"),
        ("coarse printed decimal is a safe upper bound", coarse < coarse_display,
         f"exact={show_fraction(coarse)} display={coarse_text}"),
        ("1729/1730 exact boundary", at_1729 < 1 <= at_1730,
         f"Q1729={show_fraction(at_1729)} Q1730={show_fraction(at_1730)}"),
        ("s=9/20 decimal is a safe upper bound", q_low < Fraction(5516, 10_000),
         f"exact={show_fraction(q_low)} display=0.5516"),
        ("3091/3092 boundary under pi>3.14", q_3091 < 1 <= q_3092,
         f"Q3091={show_fraction(q_3091)} Q3092={show_fraction(q_3092)}"),
        ("every s<=0.4588 closes by the trivial bound", q_endpoint < 1,
         f"endpoint_upper={show_fraction(q_endpoint)}"),
        ("filed dual phase has the wrong sign", filed_t_sign != correct_t_sign,
         f"filed={filed_t_sign:+d} derived={correct_t_sign:+d}"),
        (
            "exact phase-sign refutation witness",
            filed_t_sign != correct_t_sign
            and positive_distinct >= 1
            and negative_count == 0
            and coarse < 1,
            "t=2147977: Q(t)>=N_set(t)>=1, while the filed RHS is "
            f"Q(-t)<={show_fraction(coarse)}<1",
        ),
    ]

    failed: list[str] = []
    for label, ok, detail in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {label} :: {detail}")
        if not ok:
            failed.append(label)

    expected_failure = {
        "widen-window": "literal interval is empty",
        "repair-dual-sign": "filed dual phase has the wrong sign",
        "unsafe-decimal": "coarse printed decimal is a safe upper bound",
    }

    if control:
        target = expected_failure[control]
        if target not in failed:
            print(f"CONTROL_UNDETECTED {control}: target={target!r}")
            return 2
        # repair-dual-sign necessarily also removes the derived witness; that
        # is the desired verdict flip, not an unrelated failure.
        allowed = {target}
        if control == "repair-dual-sign":
            allowed.add("exact phase-sign refutation witness")
        unexpected = [label for label in failed if label not in allowed]
        if unexpected:
            print(f"CONTROL_INTERNAL_ERROR {control}: unexpected={unexpected}")
            return 2
        print(f"CONTROL_FLIPPED {control}: target={target}")
        return 1

    if failed:
        print(f"LOT3_KEEPER_INTERNAL_FAILURE: {failed}")
        return 2

    print(
        "LOT3_REFUTED_AS_STATED: dual formula uses e(-kt/P), but exact "
        "expansion requires e(+kt/P); witness t=2147977"
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--control", choices=CONTROLS, default="")
    args = parser.parse_args()
    return run(args.control)


if __name__ == "__main__":
    raise SystemExit(main())
