#!/usr/bin/env python3
"""Exact finite-cylinder checks for the Q1 affine/CRT wall.

Usage:
    python3 q1_crt_wall.py [OUTPUT_JSON]

The optional output path defaults beside this script.  Stdlib only; exact
integers throughout.  Exit 0 means every asserted check passed *and* both
registered mutations were detected.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def constants(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Return (N,D,B) for the exact unrolled block ledger."""
    n = 0
    dsum = 0
    b = 0
    for d in word:
        b = pow(3, d) * b + (1 << (n + d))
        n += d + 1
        dsum += d
    return n, dsum, b


def cylinder(word: tuple[int, ...]) -> tuple[int, int]:
    n, dsum, b = constants(word)
    modulus = 1 << n
    residue = (-b * pow(pow(3, dsum), -1, modulus)) % modulus
    return residue, modulus


def run_blocks(z0: int, word: tuple[int, ...]) -> int:
    z = z0
    for d in word:
        if v2(z) != d:
            raise AssertionError(f"wrong depth: z={z}, got {v2(z)}, want {d}")
        numerator = pow(3, d) * z + (1 << d)
        divisor = 1 << (d + 1)
        if numerator % divisor:
            raise AssertionError("nonintegral block image")
        z = numerator // divisor
    return z


def crt_cylinder_seed(c: int, two_n: int, a: int, q: int) -> int:
    k = ((a - c) * pow(two_n, -1, q)) % q
    z = c + two_n * k
    if z <= 0:
        z += two_n * q
    return z


def requested_residues(q: int) -> list[int]:
    if q <= 343:
        return list(range(q))
    base = {0, 1, 2, 3, q // 3, q // 2, q - 3, q - 2, q - 1}
    x = 17
    for _ in range(24):
        x = (1103515245 * x + 12345) % q
        base.add(x)
    return sorted(base)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("q1_crt_wall_report.json"),
    )
    args = parser.parse_args()

    primes = (5, 7, 11, 13)
    exponents = (1, 2, 3)
    words = [
        w
        for length in range(1, 8)
        for w in itertools.product((2, 3), repeat=length)
    ]

    checks = 0
    crt_cells = 0
    affine_cells = 0
    coefficient_mutant_failures = 0
    crt_mutant_failures = 0
    max_seed_bits = 0

    digest = hashlib.sha256()

    for word in words:
        n, dsum, b = constants(word)
        c, two_n = cylinder(word)

        # Prefix consistency proves the final congruence is the full schedule
        # cylinder rather than a spurious final divisibility class.
        for k in range(1, len(word) + 1):
            ck, mk = cylinder(word[:k])
            if c % mk != ck:
                raise AssertionError("nested cylinder inconsistency")
            checks += 1

        # Literal recurrence on the least positive cylinder representative.
        least = c if c > 0 else two_n
        terminal_least = run_blocks(least, word)
        if (pow(3, dsum) * least + b) != two_n * terminal_least:
            raise AssertionError("unrolled identity failure")
        checks += 1

        for p in primes:
            for m in exponents:
                q = pow(p, m)
                inv_two = pow(two_n, -1, q)
                alpha = (pow(3, dsum, q) * inv_two) % q
                beta = (b * inv_two) % q
                if __import__("math").gcd(alpha, q) != 1:
                    raise AssertionError("affine coefficient is not a unit")

                outputs: set[int] = set()
                residues = requested_residues(q)
                for a in residues:
                    z0 = crt_cylinder_seed(c, two_n, a, q)
                    if z0 % two_n != c or z0 % q != a or z0 <= 0:
                        raise AssertionError("CRT witness failure")
                    z_j = run_blocks(z0, word)
                    predicted = (alpha * a + beta) % q
                    if z_j % q != predicted:
                        raise AssertionError("affine terminal mismatch")
                    outputs.add(predicted)
                    max_seed_bits = max(max_seed_bits, z0.bit_length())
                    crt_cells += 1
                    affine_cells += 1
                    checks += 4

                    # Mutation 1: corrupt the seed coefficient by +1.
                    mutant = (((pow(3, dsum, q) + 1) % q) * inv_two * a + beta) % q
                    if mutant != z_j % q:
                        coefficient_mutant_failures += 1

                    # Mutation 2: use the inverse of 2^(N+1) in the CRT lift
                    # while still stepping by 2^N.  It must fail somewhere.
                    bad_k = ((a - c) * pow((2 * two_n) % q, -1, q)) % q
                    bad_z = c + two_n * bad_k
                    if bad_z % q != a:
                        crt_mutant_failures += 1

                    digest.update(
                        f"{word}|{q}|{a}|{z0}|{z_j}|{predicted}\n".encode()
                    )

                if len(residues) == q and len(outputs) != q:
                    raise AssertionError("affine map failed exhaustive bijection")

    if coefficient_mutant_failures == 0:
        raise AssertionError("coefficient mutation escaped")
    if crt_mutant_failures == 0:
        raise AssertionError("CRT mutation escaped")

    report = {
        "verdict": "PASS",
        "scope": {
            "word_lengths": [1, 7],
            "word_count": len(words),
            "primes": list(primes),
            "exponents": list(exponents),
            "arithmetic": "exact Python integers",
        },
        "checks": checks,
        "crt_cells": crt_cells,
        "affine_cells": affine_cells,
        "max_seed_bits": max_seed_bits,
        "mutations": {
            "coefficient_plus_one_detected": coefficient_mutant_failures,
            "crt_inverse_N_plus_one_detected": crt_mutant_failures,
        },
        "sha256_of_checked_rows": digest.hexdigest(),
        "claim_not_checked": (
            "No finite computation proves the infinite-germ wall or P5; "
            "the driver checks only the stated finite grid."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        f"PASS q1: {checks} checks, {crt_cells} CRT cells, "
        f"mutants {coefficient_mutant_failures}/{crt_mutant_failures} detected"
    )
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

