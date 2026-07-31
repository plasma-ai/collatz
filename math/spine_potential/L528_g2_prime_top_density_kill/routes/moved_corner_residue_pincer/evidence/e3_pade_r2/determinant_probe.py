#!/usr/bin/env python3
"""Exact reproduction of the literal r=2 Padé determinant and domain wall."""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import permutations
from math import comb, lcm
from pathlib import Path


def determinant3(matrix: list[list[Fraction]]) -> Fraction:
    total = Fraction(0)
    for perm in permutations(range(3)):
        inversions = sum(
            perm[i] > perm[j] for i in range(3) for j in range(i + 1, 3)
        )
        term = Fraction((-1) ** inversions)
        for i in range(3):
            term *= matrix[i][perm[i]]
        total += term
    return total


def sigma(alpha1: Fraction, alpha2: Fraction) -> list[Fraction]:
    out = []
    for i in range(3):
        value = Fraction(0)
        for i1 in range(2):
            i2 = i - i1
            if 0 <= i2 <= 1:
                value += (
                    comb(1, i1)
                    * comb(1, i2)
                    * alpha1 ** (1 - i1)
                    * alpha2 ** (1 - i2)
                )
        out.append((-1) ** i * value)
    return out


def raw_pade_matrix(alpha1: Fraction, alpha2: Fraction) -> list[list[Fraction]]:
    """Lemma 4.2 rational A-matrix at m=2,k=1,t=1."""
    alphas = (alpha1, alpha2)
    sigmas = sigma(alpha1, alpha2)
    mk = 2
    rows = []
    for mu in range(3):
        a0_at_minus_one = sum(
            Fraction(comb(i + 1 + mu, 1))
            * sigmas[i]
            * ((-1) ** (mk - i))
            for i in range(mk + 1)
        )
        row = [a0_at_minus_one]
        for alpha in alphas:
            aj_at_minus_one = Fraction(0)
            for n in range(mk + mu):
                coefficient = Fraction(0)
                lower = mk - min(n, mk)
                for i in range(lower, mk + 1):
                    coefficient += (
                        Fraction(comb(i + 1 + mu, 1))
                        * sigmas[i]
                        * alpha ** (n - mk + i)
                        / (n - mk + i + 1)
                    )
                aj_at_minus_one += coefficient * ((-1) ** n)
            row.append(alpha * aj_at_minus_one)
        rows.append(row)
    return rows


def lcm_upto(n: int) -> int:
    value = 1
    for i in range(1, n + 1):
        value = lcm(value, i)
    return value


def v3_integer(n: int) -> int:
    if n == 0:
        raise ValueError("v3(0)")
    n = abs(n)
    count = 0
    while n % 3 == 0:
        n //= 3
        count += 1
    return count


def v3(value: Fraction) -> int:
    return v3_integer(value.numerator) - v3_integer(value.denominator)


def regime_alpha(d: int, g: int) -> Fraction:
    return Fraction(3**d, 2 ** (d + g)) - 1


def determinant_sweep() -> dict[str, object]:
    regimes = [(d, g) for d in range(1, 9) for g in range(1, 9)]
    checked = 0
    ratios = set()
    cleared_ratios = set()
    valuation_values = set()
    sample = None
    for first in regimes:
        alpha1 = regime_alpha(*first)
        valuation_values.add(v3(alpha1))
        for second in regimes:
            if first == second:
                continue
            alpha2 = regime_alpha(*second)
            matrix = raw_pade_matrix(alpha1, alpha2)
            determinant = determinant3(matrix)
            alternant = (alpha1 * alpha2 * (alpha1 - alpha2)) ** 3
            if determinant == 0 or alternant == 0:
                raise AssertionError(f"zero determinant/alternant at {first},{second}")
            ratio = determinant / alternant
            if ratio != Fraction(-1, 24):
                raise AssertionError(f"ratio {ratio} at {first},{second}")
            ratios.add(ratio)

            row_scales = [lcm_upto(2 + mu) for mu in range(3)]
            cleared = [
                [row_scales[i] * entry for entry in matrix[i]]
                for i in range(3)
            ]
            cleared_ratio = determinant3(cleared) / alternant
            if cleared_ratio != -6:
                raise AssertionError(f"cleared ratio {cleared_ratio}")
            cleared_ratios.add(cleared_ratio)
            checked += 1
            if sample is None:
                sample = {
                    "first": list(first),
                    "second": list(second),
                    "alpha1": [alpha1.numerator, alpha1.denominator],
                    "alpha2": [alpha2.numerator, alpha2.denominator],
                    "determinant": [determinant.numerator, determinant.denominator],
                }

    if checked != 4032 or ratios != {Fraction(-1, 24)}:
        raise AssertionError(f"determinant census {checked}, ratios={ratios}")
    if valuation_values != {0}:
        raise AssertionError(f"v3(alpha) values {valuation_values}")

    # Mutation 1: one matrix entry changes; the identity must reject it.
    alpha1 = regime_alpha(1, 1)
    alpha2 = regime_alpha(1, 2)
    matrix = raw_pade_matrix(alpha1, alpha2)
    alternant = (alpha1 * alpha2 * (alpha1 - alpha2)) ** 3
    mutated = [row[:] for row in matrix]
    mutated[0][0] += 1
    mutated_ratio = determinant3(mutated) / alternant
    if mutated_ratio == Fraction(-1, 24):
        raise AssertionError("entry mutation escaped determinant check")

    # Mutation 2: the early misparse cubes only the difference rather than
    # the entire alternant.  It must disagree for this calibration pair.
    wrong_expected = Fraction(-1, 24) * alpha1 * alpha2 * (alpha1 - alpha2) ** 3
    if determinant3(matrix) == wrong_expected:
        raise AssertionError("misparenthesized formula escaped")

    return {
        "regimes": 64,
        "ordered_distinct_pairs": checked,
        "raw_ratio": [-1, 24],
        "denominator_cleared_ratio": [-6, 1],
        "row_scales": [lcm_upto(2 + mu) for mu in range(3)],
        "v3_alpha_values": sorted(valuation_values),
        "sample": sample,
        "mutation_controls": {
            "entry_mutation_ratio": [
                mutated_ratio.numerator,
                mutated_ratio.denominator,
            ],
            "misparenthesized_formula_rejected": True,
        },
    }


def domain_sweep() -> dict[str, object]:
    checks = 0
    exceptions = 0
    alpha_valuations = set()
    t_valuations = set()
    product_valuations = set()
    for d in range(1, 65):
        for g in range(1, 65):
            alpha = regime_alpha(d, g)
            if v3(alpha) != 0:
                raise AssertionError(f"base v3(alpha) at {(d,g)}")
            for s in range(-32, 33):
                scale = Fraction(3**s) if s >= 0 else Fraction(1, 3 ** (-s))
                alpha_s = scale * alpha
                t_s = 1 / scale
                product = alpha_s * t_s
                va, vt, vp = v3(alpha_s), v3(t_s), v3(product)
                alpha_valuations.add(va)
                t_valuations.add(vt)
                product_valuations.add(vp)
                if product != alpha or vp != 0:
                    exceptions += 1
                checks += 1
    if checks != 266_240 or exceptions != 0 or product_valuations != {0}:
        raise AssertionError(
            f"domain census checks={checks}, exceptions={exceptions}, "
            f"product valuations={product_valuations}"
        )
    return {
        "d_range": [1, 64],
        "g_range": [1, 64],
        "s_range": [-32, 32],
        "triples": checks,
        "exceptions": exceptions,
        "v3_alpha_s_range": [min(alpha_valuations), max(alpha_valuations)],
        "v3_t_s_range": [min(t_valuations), max(t_valuations)],
        "v3_product_values": sorted(product_valuations),
        "algebraic_reason": (
            "3^d-2^(d+g) is nonzero modulo 3, so v3(q-1)=0; "
            "v3(alpha_s)+v3(t_s)=s-s=0."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    result = {
        "arithmetic": "exact Python integers and Fraction",
        "source": (
            "Palojarvi-Seppala 2022, Lemmas 4.2 and 5.1, "
            "local corpus PDF"
        ),
        "determinant": determinant_sweep(),
        "domain": domain_sweep(),
        "scope": (
            "Literal Taylor-log Padé transplant only. This kills that analytic "
            "system on the regime family, not an unspecified new staircase "
            "interpolation system."
        ),
    }
    destination = args.output_dir / "results.json"
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "PASS determinant 4032/4032, raw ratio -1/24; "
        "domain 266240/266240 with v3(product)=0; "
        f"output {destination}"
    )


if __name__ == "__main__":
    main()
