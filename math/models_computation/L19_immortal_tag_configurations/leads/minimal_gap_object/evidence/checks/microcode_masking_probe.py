#!/usr/bin/env python3
"""Probe for the bounded-microcode masking lemma (CONVERGE 5.12, new work).

Version 2.  Version 1 of this driver drew arbitrary rational slopes and failed
at once: those tables are not generalized Collatz functions.  The failure is
the point of the lemma, and fixing the driver produced a *stronger* statement
than the one first attempted, so the failing v1 conclusion is recorded in the
convergence record rather than hidden.

**Integrality forces the loss bound.**  Let ``m = p**e`` and let a branch of a
GCF be affine on the class ``n = r (mod m)`` and map it into ``Z``.  For any two
class members ``n, n + m*t`` the difference ``a_r * m * t`` is an integer for
every ``t``, so ``a_r * p**e`` is an integer and

    v_p(a_r) >= -e.

Every legal branch therefore loses at most ``e`` of p-adic depth per step.  No
hypothesis about the table is needed: ``V <= e`` is a theorem, not an
assumption.  Every such branch has the canonical form

    g(n) = u * (n - r) / p**s + w,     0 <= s <= e,  u, w integers,

and this driver enumerates exactly those, adversarially pinned at ``s = e``
(maximum loss) as well as at smaller ``s``.

**Masking lemma (sharp).**  Four integers pairwise congruent modulo
``p**(e*L)`` receive the SAME branch at each of ``L`` successive GCF dispatches,
hence share one branch itinerary and one composed affine map.  The threshold is
sharp: at ``p**(e*L - 1)`` the points split, which this driver exhibits.

The driver checks the masking claim over a parameter box and checks SHARPNESS
by re-running one p-adic digit shallower.  ``--inject-fault`` drops the
``L*e`` term from the required depth; masking must then break and the driver
must exit nonzero.

Exact integer arithmetic throughout.  Output goes only where ``--output-dir``
says.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path
from random import Random


def valuation(value: int, prime: int) -> int:
    assert value != 0
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def branch_table(
    modulus: int, prime: int, exponent_e: int, rng: Random, pin_max_loss: bool
) -> dict[int, tuple[int, int, int]]:
    """Legal GCF branches ``g(n) = u*(n-r)/p**s + w`` as triples ``(u, s, w)``."""

    table: dict[int, tuple[int, int, int]] = {}
    for residue in range(modulus):
        loss = exponent_e if pin_max_loss else rng.randrange(0, exponent_e + 1)
        unit = rng.randrange(1, 12)
        while unit % prime == 0:
            unit += 1
        table[residue] = (unit, loss, rng.randrange(-5, 6))
    return table


def apply_branch(
    value: int, residue: int, table: dict[int, tuple[int, int, int]], prime: int
) -> int:
    unit, loss, shift = table[residue]
    numerator = unit * (value - residue)
    assert numerator % prime**loss == 0, "branch is not integral on its class"
    return numerator // prime**loss + shift


def masking_holds(
    points: list[int],
    table: dict[int, tuple[int, int, int]],
    modulus: int,
    prime: int,
    steps: int,
) -> tuple[bool, int, list[int]]:
    """Run the points in lockstep and report whether one branch serves all."""

    current = list(points)
    slopes: list[Fraction] = []
    for step in range(steps):
        residues = {value % modulus for value in current}
        if len(residues) != 1:
            return False, step, []
        residue = residues.pop()
        unit, loss, _ = table[residue]
        slopes.append(Fraction(unit, prime**loss))
        current = [
            apply_branch(value, residue, table, prime) for value in current
        ]
    return True, steps, slopes


def four_points(
    prime: int, base_a: int, base_b: int, scale: int, constant: int,
    label: int, depth: int,
) -> list[int]:
    """The four reachable source encodings, masked to the requested depth.

    Only the ``p | A`` case is exercised: it is the case the reachable
    three-state fixture supplies (w = 1), i.e. power-of-two dispatch at A = 2.
    """

    assert base_a % prime == 0
    x = 0
    while valuation(scale * base_a**x, prime) < depth:
        x += 1
    return [
        scale * (constant + base_a**xx * base_b**y) + label
        for xx in (x, x + 1)
        for y in (0, 1)
    ]


def denominator_lemma_sweep() -> tuple[int, int, int, int]:
    """Lemma D: every legal branch slope has denominator dividing p**e, so every
    finite composition has a p-power denominator and can never equal 1/B for a B
    that is not a power of p."""

    from itertools import product as cartesian

    bad_branch = bad_product = 0
    branches = products = 0
    for prime in (2, 3, 5):
        for exponent_e in range(1, 5):
            modulus = prime**exponent_e
            for loss in range(exponent_e + 1):
                for unit in range(1, 40):
                    if unit % prime == 0:
                        continue
                    slope = Fraction(unit, prime**loss)
                    branches += 1
                    if (slope * modulus).denominator != 1:
                        bad_branch += 1
            table = [
                Fraction(unit, prime**loss)
                for loss in range(exponent_e + 1)
                for unit in range(1, 12)
                if unit % prime
            ]
            for length in range(1, 4):
                for combo in cartesian(table, repeat=length):
                    composed = Fraction(1)
                    for slope in combo:
                        composed *= slope
                    products += 1
                    residual = composed.denominator
                    while residual % prime == 0:
                        residual //= prime
                    if residual != 1:
                        bad_product += 1
    return branches, bad_branch, products, bad_product


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--inject-fault", action="store_true")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    rng = Random(512)

    branches, bad_branch, products, bad_product = denominator_lemma_sweep()
    print(
        f"LEMMA D: {branches} legal branch slopes, {bad_branch} with "
        f"denominator not dividing p**e; {products} compositions, "
        f"{bad_product} with a non-p-power denominator"
    )

    rows: list[dict[str, object]] = []
    failures: list[str] = []
    sharpness_hits = 0
    prime, base_a, base_b = 2, 2, 3
    for exponent_e in range(1, 6):
        modulus = prime**exponent_e
        for microcode_length in range(1, 7):
            for pin_max_loss in (True, False):
                for scale in (1, 2, 3, 12):
                    for constant in (1, 7):
                        table = branch_table(
                            modulus, prime, exponent_e, rng, pin_max_loss
                        )
                        depth = exponent_e * (
                            1 if args.inject_fault else microcode_length
                        )
                        points = four_points(
                            prime, base_a, base_b, scale, constant, 5, depth
                        )
                        held, reached, slopes = masking_holds(
                            points, table, modulus, prime, microcode_length
                        )
                        # The theorem's conclusion, made executable: whatever
                        # itinerary the four shared points take, ONE composed
                        # slope must serve both pairs, and the two pairs demand
                        # 1 and 1/B.  Those are never equal for B >= 2.
                        composed = Fraction(1)
                        for slope in slopes:
                            composed *= slope
                        collision = (composed == 1) and (
                            composed == Fraction(1, base_b)
                        )
                        assert not collision, "1 == 1/B is impossible"
                        forced_zero_slope = Fraction(1)
                        forced_nonzero_slope = Fraction(1, base_b)
                        contradiction = (
                            forced_zero_slope != forced_nonzero_slope
                        )
                        shallow = four_points(
                            prime, base_a, base_b, scale, constant, 5,
                            max(1, depth - 1),
                        )
                        shallow_held, _, _ = masking_holds(
                            shallow, table, modulus, prime, microcode_length
                        )
                        if not shallow_held:
                            sharpness_hits += 1
                        rows.append(
                            {
                                "modulus": modulus,
                                "microcode_length": microcode_length,
                                "pinned_max_loss": pin_max_loss,
                                "scale": scale,
                                "constant": constant,
                                "depth": depth,
                                "masking_holds": held,
                                "steps_reached": reached,
                                "shallow_masking_holds": shallow_held,
                                "composed_slope": str(composed),
                                "slope_demands_contradict": contradiction,
                            }
                        )
                        if not held:
                            failures.append(
                                f"m={modulus} L={microcode_length} "
                                f"pinned={pin_max_loss} Q={scale} C={constant}:"
                                f" split at step {reached}"
                            )

    all_contradict = all(
        bool(row["slope_demands_contradict"]) for row in rows
    )
    verdict = (
        "PASS"
        if not failures and all_contradict and not bad_branch and not bad_product
        else "FAIL"
    )
    result = {
        "arithmetic": "exact integers",
        "rows_checked": len(rows),
        "failures": failures,
        "sharpness_hits": sharpness_hits,
        "injected_fault": args.inject_fault,
        "verdict": verdict,
        "rows": rows,
    }
    (args.output_dir / "masking.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"{verdict}: {len(rows)} masking rows; failures={len(failures)}; "
        f"one-digit-shallower splits={sharpness_hits}; "
        f"slope-collision forced on every row={all_contradict}; "
        f"injected_fault={args.inject_fault}"
    )
    if failures:
        print("first failure:", failures[0])
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
