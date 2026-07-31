#!/usr/bin/env python3
"""Independent exact verifier and refuter for DICHOTOMY.

The pinned shortest-vector code uses Lagrange--Gauss reduction.  This verifier
uses a certified direct residue-box scan: Minkowski's planar bound supplies a
box of radius ``floor(sqrt(q))+1`` and every possible second coordinate in
that box is scanned.  No reduced basis or author table is used.

The script also executes a mutation showing that the pinned thick-phase
driver's ``O(log n)`` sentinel does not test any logarithmic bound.
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import subprocess
import sys
import tempfile
from fractions import Fraction
from math import isqrt
from pathlib import Path
from typing import TypeAlias


Matrix: TypeAlias = tuple[
    tuple[Fraction, Fraction], tuple[Fraction, Fraction]
]
SEEDS = (27, 703, 26623)


def collatz(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def prefix(seed: int) -> list[tuple[int, int, int, int]]:
    """Return (k,a,rho,x) through the first hit of one."""

    rows: list[tuple[int, int, int, int]] = []
    k = a = rho = 0
    x = seed
    while True:
        assert (1 << k) * x == 3**a * seed + rho
        rows.append((k, a, rho, x))
        if x == 1:
            return rows
        if x & 1:
            rho = 3 * rho + (1 << k)
            a += 1
        x = collatz(x)
        k += 1


def mmul(left: Matrix, right: Matrix) -> Matrix:
    return (
        (
            left[0][0] * right[0][0] + left[0][1] * right[1][0],
            left[0][0] * right[0][1] + left[0][1] * right[1][1],
        ),
        (
            left[1][0] * right[0][0] + left[1][1] * right[1][0],
            left[1][0] * right[0][1] + left[1][1] * right[1][1],
        ),
    )


def inverse_upper(matrix: Matrix) -> Matrix:
    a, b = matrix[0]
    assert matrix[1] == (Fraction(0), Fraction(1)) and a
    return ((1 / a, -b / a), (Fraction(0), Fraction(1)))


def g_matrix(k: int, a: int, rho: int) -> Matrix:
    return (
        (Fraction(3**a, 1 << k), Fraction(rho, 1 << k)),
        (Fraction(0), Fraction(1)),
    )


def supported_denominator(value: Fraction, primes: tuple[int, ...]) -> bool:
    denominator = value.denominator
    for prime in primes:
        while denominator % prime == 0:
            denominator //= prime
    return denominator == 1


def gl2_supported(matrix: Matrix, primes: tuple[int, ...]) -> bool:
    inverse = inverse_upper(matrix)
    return all(
        supported_denominator(entry, primes)
        for row in matrix + inverse
        for entry in row
    )


def lambda1_box(residue: int, modulus: int) -> tuple[int, tuple[int, int], int]:
    """Exact sup-norm minimum by a certified direct residue scan.

    The congruence lattice has determinant ``modulus``.  Minkowski's theorem
    applied to a square gives a nonzero vector of sup norm at most
    ``floor(sqrt(modulus))+1``.  Once such a candidate is known, any better
    vector has its y-coordinate in the scanned interval; for each y the two
    least absolute representatives of ``residue*y (mod modulus)`` are tested.
    """

    if modulus == 1:
        return 1, (1, 0), 1
    radius = isqrt(modulus) + 1
    best = modulus
    witness = (modulus, 0)
    tested = 0
    for y in range(-radius, radius + 1):
        canonical = residue * y % modulus
        for x in (canonical, canonical - modulus):
            if x == 0 and y == 0:
                continue
            tested += 1
            norm = max(abs(x), abs(y))
            if norm < best:
                best = norm
                witness = (x, y)
    assert best <= radius
    assert (witness[0] - residue * witness[1]) % modulus == 0
    return best, witness, tested


def assignment_expression(source: str, name: str) -> str:
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign):
            continue
        if any(isinstance(target, ast.Name) and target.id == name for target in node.targets):
            return ast.unparse(node.value)
    raise AssertionError(f"assignment {name!r} not found")


def thick_phase_mutation(source: str) -> dict[str, object]:
    """Make the displayed prediction absurd and require the sentinel to survive."""

    old = "pred=math.log2(seed)/(1-b*math.log2(3)/2)"
    new = "pred=-10**100"
    assert source.count(old) == 1
    mutant = source.replace(old, new)
    with tempfile.TemporaryDirectory(prefix="lot_d_thick_mutation_") as tmp:
        path = Path(tmp) / "mutant.py"
        path.write_text(mutant)
        run = subprocess.run(
            [sys.executable, str(path)],
            check=False,
            capture_output=True,
            text=True,
            timeout=60,
        )
    caught = run.returncode != 0 or "RESULT THICK_PHASE_IS_O_LOG_N" not in run.stdout
    return {
        "mutation": "replace every displayed predicted O(log n) value by -10^100",
        "returncode": run.returncode,
        "sentinel_survived": "RESULT THICK_PHASE_IS_O_LOG_N" in run.stdout,
        "mutation_caught": caught,
        "tail": run.stdout.splitlines()[-4:],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    lead = args.artifact_root / (
        "math/spine_potential/L528_g2_prime_top_density_kill/leads/"
        "hecke_diagonal_path_rigidity"
    )
    receiver = (lead / "receiver_dichotomy.md").read_text()
    draft = (lead / "g1_statement_draft.md").read_text()
    lead_page = (lead / "_index.md").read_text()
    thick_source = (lead / "evidence/thick_phase_length.py").read_text()
    l683 = (
        args.artifact_root
        / "math/spine_potential/L683_garcia_tal_floor/_index.md"
    ).read_text()

    # Source-surface inventory.
    receiver_flat = " ".join(receiver.split())
    draft_flat = " ".join(draft.split())
    assert "Two times `k, j` give the same left coset iff" in receiver_flat
    assert "The path is constant." in receiver_flat
    assert "**G1-D.**" in draft and "G1-D is false" in draft_flat
    assert "## Repaired G1-A" in draft
    for obligation in ("Receiver obligation", "Entropy obligation", "Mass/recurrence obligation"):
        assert obligation in draft
    assert "binds **ONLY** the subexponential-height half" in draft_flat
    assert "e^*=0.5768507" in draft

    reopening = lead_page.split(
        "**Reopening condition (all six required together).**", 1
    )[1].split("## The failed boarding", 1)[0]
    assert all(f"({index})" in reopening for index in range(1, 7))

    # Theorem A and diagonal-collapse algebra, including inverse-prefix order.
    identity: Matrix = (
        (Fraction(1), Fraction(0)),
        (Fraction(0), Fraction(1)),
    )
    a0: Matrix = (
        (Fraction(1, 2), Fraction(0)),
        (Fraction(0), Fraction(1)),
    )
    a1: Matrix = (
        (Fraction(3, 2), Fraction(1, 2)),
        (Fraction(0), Fraction(1)),
    )
    prefix_checks = 0
    right_order_checks = 0
    direct_rows: list[dict[str, object]] = []
    box_cache: dict[tuple[int, int], tuple[int, tuple[int, int], int]] = {}
    for seed in SEEDS:
        accumulated = identity
        inverse_accumulated = identity
        previous: tuple[int, int, int, int] | None = None
        shadow_plus_n = Fraction(seed)
        reciprocal_product = Fraction(seed)
        for k, a, rho, x in prefix(seed):
            matrix = g_matrix(k, a, rho)
            assert matrix == accumulated
            assert gl2_supported(matrix, (2, 3))
            prefix_checks += 1

            # u_k^{-1}g_k=diag(3^a/2^k,1), and 2^k is an S_2 unit.
            unipotent_inverse: Matrix = (
                (Fraction(1), Fraction(-rho, 1 << k)),
                (Fraction(0), Fraction(1)),
            )
            diagonal = mmul(unipotent_inverse, matrix)
            assert diagonal == (
                (Fraction(3**a, 1 << k), Fraction(0)),
                (Fraction(0), Fraction(1)),
            )

            # Direct residue-box reproduction of the right cusp coordinate.
            if a <= 11:
                modulus = 3**a
                key = (x % modulus if modulus > 1 else 0, modulus)
                if key not in box_cache:
                    box_cache[key] = lambda1_box(*key)
                lam, witness, tested = box_cache[key]
                assert (x - (x % modulus)) % modulus == 0
                assert lam <= x
                assert Fraction(lam * lam, modulus) <= Fraction(x * x, modulus)
                direct_rows.append(
                    {
                        "seed": seed,
                        "k": k,
                        "a": a,
                        "x": x,
                        "modulus": modulus,
                        "lambda1": lam,
                        "witness": list(witness),
                        "box_candidates_tested": tested,
                        "mR_squared": str(Fraction(lam * lam, modulus)),
                        "integrality_bound_squared": str(
                            Fraction(x * x, modulus)
                        ),
                    }
                )

            if previous is not None:
                pk, pa, prho, px = previous
                if px & 1:
                    old_shadow = Fraction(prho, 3**pa)
                    new_shadow = Fraction(rho, 3**a)
                    assert new_shadow - old_shadow == (
                        Fraction(seed) + old_shadow
                    ) / (3 * px)
                    reciprocal_product *= 1 + Fraction(1, 3 * px)
                    shadow_plus_n = Fraction(seed) + new_shadow
                    assert reciprocal_product == shadow_plus_n
                else:
                    assert Fraction(rho, 3**a) == Fraction(prho, 3**pa)

            if x != 1:
                generator = a1 if x & 1 else a0
                accumulated = mmul(generator, accumulated)
                inverse_accumulated = mmul(
                    inverse_accumulated, inverse_upper(generator)
                )
                assert inverse_accumulated == inverse_upper(accumulated)
                right_order_checks += 1
            previous = (k, a, rho, x)

    # Internal contradiction: S_3 collapse makes different odd counts equal.
    rows3 = prefix(3)
    k0, a_zero, rho0, _ = rows3[0]
    k1, a_one, rho1, _ = rows3[1]
    g0 = g_matrix(k0, a_zero, rho0)
    g1 = g_matrix(k1, a_one, rho1)
    assert a_zero == 0 and a_one == 1
    assert g0 == identity and gl2_supported(g1, (2, 3))
    same_s3_coset = True  # both representatives are in GL_2(Z[1/6])
    assert same_s3_coset and a_zero != a_one

    # The claimed G1-D "refutation" uses an invalid implication rule.
    # If no n realizes the three antecedents, False => False is true.
    vacuity_truth_table = {
        "antecedent_P": False,
        "dirac_positive_X_entropy_Q": False,
        "P_implies_Q": (not False) or False,
    }
    assert vacuity_truth_table["P_implies_Q"] is True

    # L683 supplies pointwise convergence only, no family-uniform A(n) bound.
    statement = l683.split("statement: |", 1)[1].split("status:", 1)[0]
    statement_flat = " ".join(statement.split())
    assert "sum_p 1/x_p < infinity" in statement_flat
    assert not re.search(r"\buniform\b|\bsupremum\b", statement_flat)

    # Evidence attack: the only exit-determining predicate is last < steps;
    # the displayed predicted logarithmic value is never compared.
    ok_expression = assignment_expression(thick_source, "ok")
    assert ok_expression == "last < steps"
    mutation = thick_phase_mutation(thick_source)
    assert mutation["sentinel_survived"] is True
    assert mutation["mutation_caught"] is False

    result = {
        "verdict": "REFUTATION_FOUND",
        "arithmetic": "Python integers and Fraction; no floating verdicts",
        "disjoint_shortest_vector_method": (
            "certified direct residue-box scan, not Lagrange-Gauss reduction"
        ),
        "prefix_checks": prefix_checks,
        "right_inverse_order_checks": right_order_checks,
        "direct_box_rows": len(direct_rows),
        "direct_box_candidates_tested": sum(
            int(row["box_candidates_tested"]) for row in direct_rows
        ),
        "direct_rows": direct_rows,
        "findings": {
            "same_coset_iff_false_at_S3": {
                "seed": 3,
                "times": [0, 1],
                "odd_counts": [0, 1],
                "g1": [["3/2", "1/2"], ["0", "1"]],
                "both_S3_cosets_identity": same_s3_coset,
            },
            "g1_d_refutation_is_vacuous_without_witness": vacuity_truth_table,
            "strict_O_log_n_not_implied_by_L683": {
                "L683_scope": "A(n)<infinity for each divergent orbit",
                "missing": "a uniform bound on A(n), or on s_k/n, as n varies",
            },
            "thick_phase_checker_decoration": {
                "only_predicate": ok_expression,
                **mutation,
            },
        },
        "mahler_interface_audit": {
            "status": "SUPPORTED, not a finding",
            "source": (
                "Kleinbock--Shi--Tomanov, S-adic version of Minkowski's "
                "geometry of numbers and Mahler's compactness criterion, "
                "Theorem 1.1 and Lemma 4.5, arXiv:1111.0163v5"
            ),
            "use": (
                "content is S-unit invariant and equivalent, up to S-dependent "
                "constants, to the normalized norm used by Mahler"
            ),
        },
        "source_inventory": {
            "six_reopening_conditions": True,
            "three_G1_A_gaps": True,
            "e_star_ceiling_scoped": True,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print("LOT_D_REFUTATION_FOUND")
    print(
        "same S3 coset at seed 3, k=0/1, despite odd counts 0/1: "
        "the page's unrestricted iff is false"
    )
    print("G1-D refutation inference fails under an empty antecedent")
    print("L683 gives no uniform A(n) bound for the claimed strict O(log n)")
    print(
        "thick-phase mutation survived with sentinel: "
        f"{mutation['sentinel_survived']}"
    )
    print(f"direct_box_rows={len(direct_rows)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
