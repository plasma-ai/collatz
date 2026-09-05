#!/usr/bin/env python3
"""Probe for Theorem T' (CONVERGE 5.12, new work): the radical fence.

For a modulus-``m`` GCF (``m`` arbitrary, not necessarily a prime power) every
branch slope satisfies ``den(a_r) | m``, so any composition of at most ``L``
branches has denominator dividing ``m**L``.  A bounded-microcode simulation of a
``DECJZ`` on the ``B``-exponent counter forces a composed slope ``1/B``, so
``B | m**L``, i.e. ``rad(B) | rad(m)``.

This driver checks the two mechanical facts the theorem rests on, over
prime-power and composite moduli alike, and searches for a composition equal to
``1/B`` at a modulus whose radical does not contain ``B``'s -- the theorem says
there is none.

``--inject-fault`` admits slopes with denominator ``m+1`` (illegal branches),
which must produce compositions outside ``m**L`` and exit nonzero.

Exact ``Fraction`` arithmetic.  Output goes only where ``--output-dir`` says.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import product
from pathlib import Path

MODULI = (2, 3, 4, 6, 8, 9, 12, 24, 36, 396)
BASES = (3, 5, 7, 11)


def radical(value: int) -> int:
    answer, divisor = 1, 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            answer *= divisor
            while value % divisor == 0:
                value //= divisor
        divisor += 1
    return answer * (value if value > 1 else 1)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--inject-fault", action="store_true")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    bad_denominator = 0
    outside_power = 0
    slopes_checked = 0
    compositions = 0
    realized: list[dict[str, object]] = []
    counterexamples: list[str] = []

    for modulus in MODULI:
        legal = {
            Fraction(numerator, modulus)
            for numerator in range(1, 6 * modulus)
            if numerator % modulus
        } | {Fraction(numerator) for numerator in range(1, 5)}
        if args.inject_fault:
            legal |= {Fraction(1, modulus + 1)}
        for slope in legal:
            slopes_checked += 1
            if (slope * modulus).denominator != 1:
                bad_denominator += 1
        pool = sorted(legal)[:14]
        for length in (1, 2, 3):
            for combo in product(pool, repeat=length):
                composed = Fraction(1)
                for slope in combo:
                    composed *= slope
                compositions += 1
                if modulus**length % composed.denominator != 0:
                    outside_power += 1
                for base in BASES:
                    if composed == Fraction(1, base):
                        realized.append(
                            {"modulus": modulus, "L": length, "B": base}
                        )
                        if radical(modulus) % radical(base) != 0:
                            counterexamples.append(
                                f"m={modulus} L={length} B={base} "
                                f"combo={[str(s) for s in combo]}"
                            )

    verdict = (
        "PASS"
        if not bad_denominator and not outside_power and not counterexamples
        else "FAIL"
    )
    result = {
        "arithmetic": "exact Fraction",
        "slopes_checked": slopes_checked,
        "bad_denominator": bad_denominator,
        "compositions": compositions,
        "outside_m_to_the_L": outside_power,
        "one_over_B_realizations": len(realized),
        "radical_counterexamples": counterexamples,
        "injected_fault": args.inject_fault,
        "verdict": verdict,
    }
    (args.output_dir / "radical_fence.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"{verdict}: {slopes_checked} slopes, {bad_denominator} with "
        f"denominator not dividing m; {compositions} compositions, "
        f"{outside_power} outside m**L; {len(realized)} realizations of 1/B, "
        f"{len(counterexamples)} violating rad(B)|rad(m); "
        f"injected_fault={args.inject_fault}"
    )
    if counterexamples:
        print("first counterexample:", counterexamples[0])
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
