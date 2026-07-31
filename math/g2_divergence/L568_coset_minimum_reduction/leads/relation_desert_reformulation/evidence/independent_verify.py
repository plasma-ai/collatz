#!/usr/bin/env python3
"""Stdlib-only verification of the serialized relation-lattice verdicts."""

from __future__ import annotations

import argparse
import hashlib
import json
from math import gcd, isqrt, prod
from pathlib import Path
import time


ROOT = Path(__file__).resolve().parents[5]


def norm2(v: list[int]) -> int:
    return v[0] ** 2 + v[1] ** 2


def relation_holds(v: list[int], modulus: int) -> bool:
    a, b = v
    left = pow(2, abs(a), modulus)
    if a < 0:
        left = pow(left, -1, modulus)
    right = pow(3, abs(b), modulus)
    if b < 0:
        right = pow(right, -1, modulus)
    return left * right % modulus == 1


def is_prime_u64(n: int) -> bool:
    """Deterministic Miller--Rabin on n < 2^64."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    assert n < 1 << 64
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def divisors(n: int) -> list[int]:
    small, large = [], []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            small.append(d)
            if d * d != n:
                large.append(n // d)
    return small + large[::-1]


def crt_pair(r1: int, m1: int, r2: int, m2: int) -> tuple[int, int] | None:
    common = gcd(m1, m2)
    if (r2 - r1) % common:
        return None
    modulus = m1 // common * m2
    reduced = m2 // common
    if reduced == 1:
        return r1 % modulus, modulus
    t = (
        (r2 - r1) // common
        * pow(m1 // common, -1, reduced)
    ) % reduced
    return (r1 + m1 * t) % modulus, modulus


def reproduce_beta_and_order2(
    row: dict[str, object],
) -> tuple[int, int, int]:
    local = []
    for certificate in row["prime_power_log_certificates"]:
        p = int(certificate["p"])
        exponent = int(certificate["exponent"])
        modulus = int(certificate["modulus"])
        group_order = int(certificate["group_order"])
        factors = {
            int(q): int(a)
            for q, a in certificate["group_order_factors"].items()
        }
        generator = int(certificate["primitive_root"])
        x = int(certificate["log_2"])
        y = int(certificate["log_3"])
        assert is_prime_u64(p)
        assert modulus == p**exponent
        assert group_order == (p - 1) * p ** (exponent - 1)
        assert group_order == prod(q**a for q, a in factors.items())
        assert all(is_prime_u64(q) for q in factors)
        assert pow(generator, group_order, modulus) == 1
        assert all(
            pow(generator, group_order // q, modulus) != 1 for q in factors
        )
        assert pow(generator, x, modulus) == 2 % modulus
        assert pow(generator, y, modulus) == 3 % modulus
        local.append((group_order, x, y))

    order2 = 1
    for group_order, x, _ in local:
        local_order = group_order // gcd(group_order, x)
        order2 = order2 // gcd(order2, local_order) * local_order
    found = None
    for beta in divisors(int(row["D"])):
        current: tuple[int, int] | None = (0, 1)
        for group_order, x, y in local:
            common = gcd(x, group_order)
            rhs = (-beta * y) % group_order
            if rhs % common:
                current = None
                break
            reduced = group_order // common
            a0 = (
                (rhs // common)
                * pow(x // common, -1, reduced)
            ) % reduced
            assert current is not None
            current = crt_pair(current[0], current[1], a0, reduced)
            if current is None:
                break
        if current is not None:
            found = (beta, current[0] % order2)
            break
    assert found is not None
    return found[0], found[1], order2


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    result = json.loads(args.input.read_text())
    short_keys = []
    mismatch_keys = []
    for row in result["rows"]:
        modulus = int(row["M"])
        beta, c, order2 = reproduce_beta_and_order2(row)
        assert beta == row["beta"]
        assert c == int(row["c"])
        assert order2 == int(row["order2"])
        u, v = row["gauss_basis"]
        assert relation_holds(u, modulus)
        assert relation_holds(v, modulus)
        assert relation_holds(row["defining_vector"], modulus)
        determinant = abs(u[0] * v[1] - u[1] * v[0])
        assert determinant == int(row["determinant_pair_subgroup"])
        assert determinant == order2 * beta
        assert norm2(u) == int(row["lambda1_sq"])
        assert norm2(v) == int(row["lambda2_sq"])
        assert norm2(u) <= norm2(v)
        # Exact Lagrange--Gauss condition: this certifies successive
        # minima for a rank-two Euclidean lattice.
        assert 2 * abs(u[0] * v[0] + u[1] * v[1]) <= norm2(u)
        defining = row["defining_vector"]
        u_on_line = u[0] * defining[1] == u[1] * defining[0]
        assert u_on_line == row["lambda1_on_defining_line"]
        off = v if u_on_line else u
        assert off == row["shortest_off_line_vector"]
        assert norm2(off) == int(row["shortest_off_line_norm_sq"])
        short = row["S"] ** 2 * norm2(off) <= 1 << (2 * row["D"])
        assert short == row["registered_short_relation_kill"]
        if short:
            short_keys.append([row["L"], row["K"], row["G"], row["M"]])

        actual = [point["r"] for point in row["point_rows"] if not point["actual_holds"]]
        certificate = [
            point["r"]
            for point in row["point_rows"]
            if not point["certificate_holds"]
        ]
        assert actual == row["actual_failure_r"]
        assert certificate == row["certificate_failure_r"]
        exact = bool(actual) == bool(certificate)
        assert exact == row["class_exact_isolation"]
        if not exact:
            mismatch_keys.append([row["L"], row["K"], row["G"], row["M"]])
    assert short_keys == result["short_relation_kill_keys"]
    assert mismatch_keys == result["carveout_class_mismatch_keys"]

    # Mutation tooth: a unit change to the first killing relation must
    # break either congruence or the registered bound certificate.
    killing_row = next(
        row for row in result["rows"] if row["registered_short_relation_kill"]
    )
    mutated = list(killing_row["shortest_off_line_vector"])
    mutated[0] += 1
    mutation_rejected = not relation_holds(mutated, int(killing_row["M"]))
    assert mutation_rejected
    verification = {
        "probe": "independent_relation_lattice_verification",
        "input_sha256": hashlib.sha256(args.input.read_bytes()).hexdigest(),
        "rows_checked": len(result["rows"]),
        "all_basis_relations_and_gauss_certificates_pass": True,
        "short_relation_keys_reproduced": short_keys,
        "carveout_mismatch_keys_reproduced": mismatch_keys,
        "relation_coordinate_mutation_rejected": mutation_rejected,
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(verification, indent=2, sort_keys=True) + "\n")
    print("RESULT " + json.dumps(verification, sort_keys=True))


if __name__ == "__main__":
    main()
