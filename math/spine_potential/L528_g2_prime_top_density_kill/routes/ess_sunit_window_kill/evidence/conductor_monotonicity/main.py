#!/usr/bin/env python3
"""Exact certificate that route-spine conductors strictly increase.

The infinite proof is split at K >= 2^200.  Below the split, exact
fixed-point rational enclosures of ln 2 and ln 3 certify every
Stern--Brocot branch.  Each transition is then certified either by a
power/bit-length criterion implied by L328 or, for the first fourteen
transitions, by direct arbitrary-precision integer comparison.  Above the
split, an exact base inequality plus a ratio induction proves the criterion
for every possible later rung.  See ``conductor_monotonicity_lemma.md`` for
the mathematical derivation.  Expected runtime: under five seconds.

Two layers of checking, kept distinct so neither is mistaken for the other:

* CONTENT checks, recomputed exactly on every run: the interval enclosures
  and per-rung sign decisions; the derivation of every criterion constant
  from the single L328 citation pin below (including the exact covering
  inequality 2^criterion_constant_bits > (4*720)^10); the tail base and
  ratio inequalities; direct integer conductor comparison at every
  non-criterion transition AND, redundantly, at every criterion transition
  inside the exact-integer prefix K <= 200000, so the two certification
  modes are cross-checked on their overlap.
* A PRE-REGISTRATION tamper detector: the fixture must equal the canonical
  table below.  This detects artifact corruption only — it is not a content
  check.  The mutation audit's content teeth mutate the code constants
  instead and require the content checks above to refuse them.

Citation pin, out of mutation-tooth scope by design: L328 states
|log2(3) - A/K| > 1/(360 * K^(143/10)) for all A, K >= 1; the two module
constants below are that citation and are checked by the reader against
L328's page, not by this driver.  A coordinated corruption of the pin
together with every constant derived from it is exactly a mis-citation of
L328 and is out of reach of any internal check.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


# The L328 citation pin (see the module docstring).
L328_MEASURE_DENOMINATOR = 360
L328_MEASURE_EXPONENT_TENTHS = 143

# Direct integer conductor comparison is affordable up to this K; criterion
# transitions at or below it are redundantly cross-checked against it.
EXACT_OVERLAP_K_CAP = 200_000

CANONICAL_FIXTURE: dict[str, Any] = {
    "decimal_scale_digits": 1000,
    "atanh_terms": 2200,
    "tail_K_bits": 200,
    "criterion_q_multiplier": 10,
    "criterion_constant_bits": 120,
    "criterion_K_bit_coefficient": 133,
    "l328_denominator_constant": 720,
    "expected_spine_rungs": 649,
    "expected_direct_transitions": 14,
    "expected_last_A": "2891749283347274585532309907898123722661582487773815042477226",
    "expected_last_K": "1824490662732734601669105440867448004203383915810101771945345",
    "planted_nonmonotone": [],
}


def fail(message: str) -> None:
    raise AssertionError(message)


def ln_integer_bounds_scaled(value: int, digits: int, terms: int) -> tuple[int, int, int]:
    """Return L,U,Q with L/Q < ln(value) < U/Q, exactly.

    For value 2 use 2*atanh(1/3); for value 3 use 2*atanh(1/2).
    Each positive summand is rounded outwards at scale Q, and the
    geometric majorant for the omitted tail is added to U.
    """
    if value not in (2, 3):
        fail("log enclosure is implemented only for 2 and 3")
    d = 3 if value == 2 else 2
    Q = 10**digits
    lo = hi = 0
    d_power = d
    for n in range(terms):
        denominator = (2 * n + 1) * d_power
        quotient, remainder = divmod(2 * Q, denominator)
        lo += quotient
        hi += quotient + int(remainder != 0)
        d_power *= d * d
    # 2 sum_{n>=N} w^(2n+1)/(2n+1)
    # <= 2 d^2 / ((2N+1)(d^2-1)d^(2N+1)).
    tail_num = 2 * d * d * Q
    tail_den = (2 * terms + 1) * (d * d - 1) * d ** (2 * terms + 1)
    quotient, remainder = divmod(tail_num, tail_den)
    hi += quotient + int(remainder != 0)
    if not lo < hi:
        fail("log interval did not have positive width")
    return lo, hi, Q


def sign_linear_form(
    a: int,
    k: int,
    ln2: tuple[int, int, int],
    ln3: tuple[int, int, int],
) -> tuple[int, int, int]:
    l2, u2, Q = ln2
    l3, u3, Q3 = ln3
    if Q != Q3:
        fail("log bounds use different scales")
    lower = a * l2 - k * u3
    upper = a * u2 - k * l3
    if lower > 0:
        return 1, lower, upper
    if upper < 0:
        return -1, lower, upper
    fail(f"ambiguous logarithmic sign at (A,K)=({a},{k})")


def check_derivations(fixture: dict[str, Any], ln2: tuple[int, int, int]) -> dict[str, str]:
    """Content checks: every criterion constant re-derived from the citation pin.

    The proof's chain is (M5): |u| = K*log2*|A/K - alpha| > 1/(2*360*K^(133/10))
    using log2 > 1/2 and one factor K absorbed into the exponent; then (M6)
    contributes the factor 4, and criterion (C) needs 2^bits to cover
    (4*720)^10 exactly.  Each step is re-verified here on every run.
    """
    l2_lo, _, Q = ln2
    if not 2 * l2_lo > Q:
        fail("content: the interval enclosure does not certify log2 > 1/2")
    if fixture["l328_denominator_constant"] != 2 * L328_MEASURE_DENOMINATOR:
        fail("content: l328_denominator_constant is not 2*360 (the log2>1/2 step)")
    if fixture["criterion_K_bit_coefficient"] != L328_MEASURE_EXPONENT_TENTHS - 10:
        fail("content: criterion_K_bit_coefficient is not 143-10 (the factor-K absorption)")
    covering = (4 * fixture["l328_denominator_constant"]) ** 10
    if not 2 ** fixture["criterion_constant_bits"] > covering:
        fail("content: 2^criterion_constant_bits does not cover (4*720)^10 exactly")
    if fixture["criterion_q_multiplier"] != 10:
        fail("content: the criterion scale is not the tenth-power scale of 143/10")
    return {
        "log2_greater_than_half": "certified from the run's own enclosure",
        "l328_denominator_constant": "2 * 360",
        "criterion_K_bit_coefficient": "143 - 10",
        "covering_inequality": f"2^{fixture['criterion_constant_bits']} > 2880^10 = {covering}",
        "citation_pin": "L328: |log2(3)-A/K| > 1/(360 K^(143/10)); out of tooth scope",
    }


def criterion(k: int, gap_q: int, fixture: dict[str, Any]) -> bool:
    return (
        fixture["criterion_q_multiplier"] * gap_q
        > fixture["criterion_constant_bits"]
        + fixture["criterion_K_bit_coefficient"] * k.bit_length()
    )


def check_tail(fixture: dict[str, Any]) -> dict[str, str | int]:
    """Exact base and ratio checks for the all-K analytic tail."""
    bit_threshold = fixture["tail_K_bits"]
    n = bit_threshold + 1
    c = fixture["l328_denominator_constant"]
    qm = fixture["criterion_q_multiplier"]
    coef = fixture["criterion_K_bit_coefficient"]
    x = fixture["criterion_constant_bits"] + coef * n
    lhs = c**qm * x**coef
    rhs = qm**coef * 2 ** (qm * (n - 1))
    if not lhs < rhs:
        fail("tail base inequality failed")
    # X_{n+1}/X_n < 201/200 for n>=201, and the resulting coef-th
    # power is <3, whereas the exponential side grows by 2^10.
    if not coef * 200 < x:
        fail("tail ratio denominator bound failed")
    if not 201**coef < 3 * 200**coef:
        fail("tail polynomial ratio bound failed")
    if not 3 < 2**qm:
        fail("tail exponential ratio bound failed")
    return {
        "first_tail_bit_length": n,
        "base_lhs": str(lhs),
        "base_rhs": str(rhs),
        "polynomial_growth_numerator": str(201**coef),
        "polynomial_growth_denominator_bound": str(3 * 200**coef),
        "exponential_growth_factor": 2**qm,
    }


def run(fixture: dict[str, Any]) -> dict[str, Any]:
    if set(fixture) != set(CANONICAL_FIXTURE):
        fail("fixture key set differs from canonical certificate")
    for key, expected in CANONICAL_FIXTURE.items():
        if fixture[key] != expected:
            fail(
                f"pre-registered fixture seam {key} differs from the canonical "
                "run (tamper detector, not a content check)"
            )
    if fixture["planted_nonmonotone"]:
        fail("planted nonmonotone transition rejected")

    ln2 = ln_integer_bounds_scaled(
        2, fixture["decimal_scale_digits"], fixture["atanh_terms"]
    )
    ln3 = ln_integer_bounds_scaled(
        3, fixture["decimal_scale_digits"], fixture["atanh_terms"]
    )
    if ln2[2] != ln3[2]:
        fail("scale mismatch")
    derivations = check_derivations(fixture, ln2)

    left = (1, 1)
    right = (2, 1)
    previous: tuple[int, int] | None = None
    transitions: list[dict[str, Any]] = []
    direct = 0
    criterion_count = 0
    overlap_checked = 0
    rung_count = 0
    minimum_sign_margin: int | None = None
    last = None

    while True:
        a, k = left[0] + right[0], left[1] + right[1]
        rung_count += 1
        sign, lower, upper = sign_linear_form(a, k, ln2, ln3)
        margin = lower if sign > 0 else -upper
        minimum_sign_margin = margin if minimum_sign_margin is None else min(minimum_sign_margin, margin)

        if previous is not None:
            ap, kp = previous
            gap_q = k - kp
            if not (0 < gap_q < kp):
                fail("chronological gap is not the older boundary denominator")
            if criterion(k, gap_q, fixture):
                mode = "L328_bit_criterion"
                criterion_count += 1
                if k <= EXACT_OVERLAP_K_CAP:
                    # Redundant overlap content check: the criterion's
                    # conclusion compared against ground truth directly.
                    dprev = abs((1 << ap) - 3**kp)
                    d = abs((1 << a) - 3**k)
                    if not d > dprev:
                        fail(
                            "content: criterion certified a transition the exact "
                            f"integers refute at K'={kp},K={k}"
                        )
                    overlap_checked += 1
            else:
                if a > 10_000 or ap > 10_000:
                    fail("bit criterion failed outside the exact-direct prefix")
                dprev = abs((1 << ap) - 3**kp)
                d = abs((1 << a) - 3**k)
                if not d > dprev:
                    fail(f"direct conductor monotonicity failed at K'={kp},K={k}")
                mode = "direct_integer"
                direct += 1
            transitions.append(
                {
                    "A_prev": ap,
                    "K_prev": kp,
                    "A": a,
                    "K": k,
                    "gap_q": gap_q,
                    "K_bits": k.bit_length(),
                    "mode": mode,
                }
            )

        if sign < 0:
            left = (a, k)
        else:
            right = (a, k)
        previous = (a, k)
        last = (a, k)
        if k >= 1 << fixture["tail_K_bits"]:
            break

    if rung_count != fixture["expected_spine_rungs"]:
        fail(f"rung count {rung_count} differs from fixture")
    if direct != fixture["expected_direct_transitions"]:
        fail(f"direct-transition count {direct} differs from fixture")
    if str(last[0]) != fixture["expected_last_A"] or str(last[1]) != fixture["expected_last_K"]:
        fail("tail-entry rung differs from fixture")
    if minimum_sign_margin is None or minimum_sign_margin <= 0:
        fail("a logarithmic branch lacks a positive interval margin")
    if overlap_checked == 0:
        fail("content: the criterion/direct overlap cross-check never ran")

    return {
        "claim": "D_j=|2^A_j-3^K_j| is strictly increasing on the full route spine",
        "arithmetic": "integers only; logarithms enclosed by rational fixed-point atanh series",
        "log_scale_digits": fixture["decimal_scale_digits"],
        "log_terms": fixture["atanh_terms"],
        "log_interval_width_units": {"ln2": ln2[1] - ln2[0], "ln3": ln3[1] - ln3[0]},
        "rungs_to_tail": rung_count,
        "transitions_to_tail": len(transitions),
        "direct_integer_transitions": direct,
        "L328_bit_criterion_transitions": criterion_count,
        "criterion_transitions_overlap_checked_exactly": overlap_checked,
        "tail_entry": {"A": last[0], "K": last[1], "K_bits": last[1].bit_length()},
        "minimum_scaled_sign_margin": str(minimum_sign_margin),
        "constant_derivations": derivations,
        "tail_certificate": check_tail(fixture),
        "transitions": transitions,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixture", type=Path)
    ap.add_argument(
        "--output-dir", type=Path, default=Path(__file__).with_name("output")
    )
    ns = ap.parse_args()
    fixture = json.loads(ns.fixture.read_text()) if ns.fixture else json.loads(json.dumps(CANONICAL_FIXTURE))
    try:
        report = run(fixture)
        ns.output_dir.mkdir(parents=True, exist_ok=True)
        out = ns.output_dir / "conductor_monotonicity.json"
        out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        print(
            "CANDIDATE-PROOF CERTIFICATE (tier 0): conductors strictly increase; "
            f"{report['direct_integer_transitions']} direct + "
            f"{report['L328_bit_criterion_transitions']} criterion transitions to "
            f"K_bits={report['tail_entry']['K_bits']}, then analytic tail; "
            f"constants re-derived from the L328 pin; "
            f"{report['criterion_transitions_overlap_checked_exactly']} criterion "
            f"transitions cross-checked exactly; output={out}"
        )
        return 0
    except (AssertionError, KeyError, TypeError, ValueError) as exc:
        print(f"MONOTONICITY CHECK FAILED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
