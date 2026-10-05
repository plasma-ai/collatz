#!/usr/bin/env python3
"""Exact audit for the growing-run truncate/periodize counterexample.

This is supporting computation, not a proof of the infinite construction.
The proof is in GROWING_RUN_PERIODIZATION_COUNTEREXAMPLE.md.  All
load-bearing comparisons here use integers or Fraction.  The optional output
path defaults beside this script, as required by the ATTACK contract.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def block(j: int) -> dict[str, object]:
    d, g = 2 * j, j
    rho = Fraction(2 ** (d + g), 3**d)
    a = 1 - Fraction(2**d, 3**d)
    fixed = a / (1 - rho)
    return {"j": j, "d": d, "g": g, "rho": rho, "a": a, "fixed": fixed}


def frac_pair(x: Fraction) -> list[int]:
    return [x.numerator, x.denominator]


def main() -> dict[str, object]:
    # Universal exact inequality used in the Liouville estimate.
    c = 3 * Fraction(8, 9) ** 12
    assert c < Fraction(3, 4)
    assert 4 * Fraction(3, 4) ** 8 < 1
    assert 4 * 8**12 < 9**12

    blocks = [block(j) for j in range(2, 21)]
    for b in blocks:
        j = int(b["j"])
        assert b["rho"] == Fraction(8, 9) ** j
        assert b["a"] == 1 - Fraction(4, 9) ** j
        assert b["rho"] < 1
        # Anchor score and next-anchor clearance formulas.
        assert -6 * j < 0
        assert 6 - 6 * j < 0
        assert 4 * j > 0
    for left, right in zip(blocks, blocks[1:]):
        assert left["fixed"] > right["fixed"]
    assert blocks[0]["fixed"] == Fraction(65, 17)
    assert blocks[0]["fixed"] < 4

    # First stages of the recursive word.  We never materialize its bits.
    h = 0
    rows: list[dict[str, object]] = []
    for j in range(2, 8):
        H = h + 2 * j
        N = 12 * H
        exponent = j * H
        # The universal exact comparison avoids constructing enormous powers.
        assert exponent >= 8
        # Since 0 < 3/4 < 1 and exponent >= 8, the already checked
        # 4*(3/4)^8 < 1 is the exact monotonic upper bound.  Do not construct
        # (3/4)^exponent: later recursive exponents are intentionally huge.
        # q < 3^H follows from 0 < 3^(2j)-2^(3j) < 3^(2j).
        period_factor = 3 ** (2 * j) - 2 ** (3 * j)
        assert 0 < period_factor < 3 ** (2 * j)
        rows.append(
            {
                "j": j,
                "h_preperiod_ones": h,
                "H_description_ones": H,
                "N_repetitions": N,
                "jH": exponent,
                "period_denominator_factor": period_factor,
                "same_stage_anchor_score_delta": -6 * j,
                "transition_anchor_score_delta": 6 - 6 * j,
                "clearance_lower_bound": 4 * j,
            }
        )
        h = h + 2 * j * N

    # A small direct affine check of equation (5): two A_j copies are peeled
    # both by recurrence and by the closed geometric expression.
    direct_checks: list[dict[str, object]] = []
    for j in range(2, 7):
        b = block(j)
        a, rho, fixed = b["a"], b["rho"], b["fixed"]
        arbitrary_tail = Fraction(1, 1)
        peeled = a + rho * (a + rho * arbitrary_tail)
        closed = a * (1 + rho) + rho**2 * arbitrary_tail
        assert peeled == closed
        periodic_peeled = a * (1 + rho) + rho**2 * fixed
        assert periodic_peeled == fixed
        direct_checks.append(
            {
                "j": j,
                "rho": frac_pair(rho),
                "a": frac_pair(a),
                "fixed": frac_pair(fixed),
                "two_block_arbitrary_tail": frac_pair(peeled),
            }
        )

    # Independently reduce the first two approximants and compare them with
    # the exact proxy obtained by replacing the post-stage tail by
    # A_(j+1)^infinity.  This checks the signed factor and the raw-denominator
    # divisibility without materializing the bit word.
    offset = Fraction()
    contraction = Fraction(1)
    h = 0
    proxy_checks: list[dict[str, object]] = []
    for j in (2, 3):
        a, rho, fixed = (
            blocks[j - 2]["a"],
            blocks[j - 2]["rho"],
            blocks[j - 2]["fixed"],
        )
        next_fixed = blocks[j - 1]["fixed"]
        H = h + 2 * j
        N = 12 * H
        approximant = offset + contraction * fixed
        proxy = offset + contraction * (
            fixed + rho**N * (next_fixed - fixed)
        )
        error = approximant - proxy
        factored = contraction * rho**N * (fixed - next_fixed)
        assert error == factored > 0
        assert error < 4 * rho**N
        raw_denominator = 3**h * (3 ** (2 * j) - 2 ** (3 * j))
        assert raw_denominator % approximant.denominator == 0
        assert approximant.denominator < 3**H
        assert 4 * rho**N < Fraction(1, 3 ** (j * H))
        assert Fraction(1, 3 ** (j * H)) < Fraction(
            1, approximant.denominator**j
        )
        proxy_checks.append(
            {
                "j": j,
                "reduced_denominator": approximant.denominator,
                "raw_denominator": raw_denominator,
                "error_numerator_bits": error.numerator.bit_length(),
                "error_denominator_bits": error.denominator.bit_length(),
                "signed_factor_equal": True,
                "liouville_inequality": True,
            }
        )
        stage_contraction = rho**N
        offset += contraction * (1 - stage_contraction) * fixed
        contraction *= stage_contraction
        h += 2 * j * N

    return {
        "result": "PASS",
        "claim_scope": (
            "exact finite audit supporting a candidate disproof of the "
            "literal d_i->infinity truncate-and-periodize closure"
        ),
        "universal_constants": {
            "c_equals_3_times_8_over_9_pow_12": frac_pair(c),
            "c_lt_3_over_4": True,
            "4_times_3_over_4_pow_8": frac_pair(4 * Fraction(3, 4) ** 8),
            "F_2": frac_pair(blocks[0]["fixed"]),
        },
        "stage_rows": rows,
        "fixed_point_sample": [
            {
                "j": int(b["j"]),
                "rho": frac_pair(b["rho"]),
                "fixed": frac_pair(b["fixed"]),
            }
            for b in blocks[:8]
        ],
        "direct_affine_checks": direct_checks,
        "exact_proxy_checks": proxy_checks,
        "limitations": [
            "finite checks do not prove the infinite construction",
            "no positive-integer realization is asserted",
            "no 2-adic integrality is asserted",
            "strict increase at every individual run is not asserted",
        ],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_suffix(".json"),
    )
    args = parser.parse_args()
    result = main()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if json.loads(args.output.read_text(encoding="utf-8")) != result:
        raise SystemExit("FAIL output read-back")
    print(
        "PASS GROWING_RUN_PERIODIZATION_COUNTEREXAMPLE=PASS "
        f"output={args.output}"
    )
