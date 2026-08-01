#!/usr/bin/env python3
"""Exact checks for the candidate (VII'') cross-place identity.

All load-bearing arithmetic is integer/Fraction arithmetic.  The optional
output path defaults beside the script.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def v2(n: int) -> int:
    assert n
    n = abs(n)
    out = 0
    while n % 2 == 0:
        out += 1
        n //= 2
    return out


def ones_of_eventual(pre: list[int], per: list[int], count: int) -> list[int]:
    bits = pre + per * count
    return [i for i, bit in enumerate(bits) if bit]


def closed_value(pre: list[int], per: list[int]) -> Fraction:
    """Real/2-adic common closed form when the real period contracts."""
    h_positions = [i for i, bit in enumerate(pre) if bit]
    L = len(pre)
    p_positions = [L + i for i, bit in enumerate(per) if bit]
    b = len(p_positions)
    rho = Fraction(2 ** len(per), 3**b)
    assert rho < 1
    value = sum(
        (Fraction(2**e, 3 ** (q + 1)) for q, e in enumerate(h_positions)),
        Fraction(),
    )
    h = len(h_positions)
    block = sum(
        (
            Fraction(2**e, 3 ** (h + q + 1))
            for q, e in enumerate(p_positions)
        ),
        Fraction(),
    )
    return value + block / (1 - rho)


def partial(es: list[int], p: int) -> tuple[Fraction, int]:
    num = sum(2 ** es[q] * 3 ** (p - q) for q in range(p + 1))
    return Fraction(num, 3 ** (p + 1)), num


def pair(x: Fraction) -> list[int]:
    return [x.numerator, x.denominator]


def main() -> dict[str, object]:
    examples = [
        ("1^inf", [], [1], 1),
        ("0.1^inf", [0], [1], 2),
        ("00.1^inf", [0, 0], [1], 4),
        ("110^inf", [], [1, 1, 0], 5),
    ]
    rows: list[dict[str, object]] = []
    for name, pre, per, expected in examples:
        B = closed_value(pre, per)
        assert B == expected
        es = ones_of_eventual(pre, per, 100)
        checks = []
        valuations = []
        for p in range(0, 20):
            S, Np = partial(es, p)
            T = B - S
            R = Fraction(3 ** (p + 1), 2 ** es[p + 1])
            divisibility_numerator = Np - expected * 3 ** (p + 1)
            divisor = 2 ** es[p + 1]
            assert divisibility_numerator % divisor == 0
            k_direct = divisibility_numerator // divisor
            k_fraction = (B - expected - T) * R
            assert k_fraction.denominator == 1
            assert k_fraction == k_direct
            prod = R * T
            assert prod.denominator == 1 and prod > 0
            assert T >= 1 / R
            checks.append(
                {
                    "p": p,
                    "e_next": es[p + 1],
                    "k": k_direct,
                    "R_times_T": int(prod),
                }
            )
            diff = S - B
            assert diff
            assert diff.denominator % 2 == 1
            valuations.append(v2(diff.numerator))
        assert valuations == sorted(valuations)
        assert valuations[-1] > valuations[0]
        rows.append(
            {
                "word": name,
                "closed_value": pair(B),
                "integer_target": expected,
                "target_orientation": "m=lim positive partial sums; plus-lane seed nu=-m",
                "identity_checks": checks,
                "v2_difference_first_last": [valuations[0], valuations[-1]],
            }
        )

    # One-object identity on a nonperiodic-looking finite exponent sample.
    exponents = [0, 1, 3, 4, 7, 8, 9, 13, 14, 18]
    oo = []
    for p, e in enumerate(exponents):
        R = Fraction(3**p, 2**e)
        bernstein_term = Fraction(2**e, 3 ** (p + 1))
        floor_term = Fraction(1, 3) / R
        assert bernstein_term == floor_term
        oo.append(
            {
                "p": p,
                "e_p": e,
                "R_p": pair(R),
                "common_term": pair(bernstein_term),
            }
        )

    # The period-110 named datum gives the two alternating integral carries.
    p110 = next(row for row in rows if row["word"] == "110^inf")
    carries = sorted({entry["k"] for entry in p110["identity_checks"]})
    products = sorted(
        {entry["R_times_T"] for entry in p110["identity_checks"]}
    )
    assert carries == [-7, -5]
    assert products == [5, 7]

    return {
        "result": "PASS",
        "scope": (
            "finite exact checks supporting the algebraic candidate proof; "
            "no asymptotic claim is inferred from the table"
        ),
        "eventually_periodic_examples": rows,
        "one_object_checks": oo,
        "period_110_named_datum": {
            "carries": carries,
            "R_times_T": products,
        },
        "algebraic_consequences": {
            "exact_limit": "k_p/R_(p+1) -> B-m because T_p -> 0",
            "if_B_ne_m": "|k_p|/R_(p+1) -> |B-m|",
            "exact_criterion": "B=m iff k_p/R_(p+1) -> 0",
            "bounded_carry": "sufficient for B=m, not proved necessary",
        },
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
    print(f"PASS CROSS_PLACE_IDENTITY=PASS output={args.output}")
