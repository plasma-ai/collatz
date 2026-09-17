#!/usr/bin/env python3
"""Small-domain brute audit independent of the closed-form drivers.

Usage:
    python3 independent_bruteforce.py [OUTPUT_JSON]

This enumerates literal schedules and residue maps rather than trusting the
closed cylinder/decoder construction.  Stdlib only.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path


def v2(n: int) -> int:
    if n <= 0:
        return -1
    return (n & -n).bit_length() - 1


def literal_terminal(z: int, word: tuple[int, ...]) -> int | None:
    for d in word:
        if v2(z) != d:
            return None
        num = pow(3, d) * z + (1 << d)
        den = 1 << (d + 1)
        if num % den:
            return None
        z = num // den
    return z


def ledger(word: tuple[int, ...]) -> tuple[int, int, int]:
    n = dsum = b = 0
    for d in word:
        b = pow(3, d) * b + (1 << (n + d))
        n += d + 1
        dsum += d
    return n, dsum, b


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("independent_bruteforce_report.json"),
    )
    args = parser.parse_args()

    words = [
        w
        for length in range(1, 5)
        for w in itertools.product((2, 3), repeat=length)
    ]
    moduli = (5, 7, 9, 15, 25, 27, 35, 45, 49, 75, 81, 125)
    literal_seed_tests = 0
    unique_cylinders = 0
    odd_map_tests = 0
    image_size_tests = 0

    for word in words:
        n, dsum, b = ledger(word)
        two_n = 1 << n

        # Brute the entire 2^N residue ring using a positive representative.
        good: list[int] = []
        for r in range(two_n):
            z = r if r > 0 else two_n
            if literal_terminal(z, word) is not None:
                good.append(r)
            literal_seed_tests += 1
        if len(good) != 1:
            raise AssertionError(f"literal cylinder not unique: {word}, {good}")
        c = good[0]
        formula_c = (-b * pow(pow(3, dsum), -1, two_n)) % two_n
        if c != formula_c:
            raise AssertionError("closed cylinder differs from brute class")
        unique_cylinders += 1

        for q in moduli:
            # k -> c+2^N k traverses all seed residues modulo q.  Enumerate
            # the literal terminal map and count its image/fibers directly.
            fibres: dict[int, list[int]] = {}
            for k in range(q):
                z0 = c + two_n * k
                if z0 <= 0:
                    z0 += two_n * q
                terminal = literal_terminal(z0, word)
                if terminal is None:
                    raise AssertionError("brute cylinder member lost schedule")
                fibres.setdefault(terminal % q, []).append(z0 % q)
                odd_map_tests += 1

            three_part = 1
            tmp = q
            while tmp % 3 == 0:
                tmp //= 3
                three_part *= 3
            h = tmp
            m = 0
            t3 = three_part
            while t3 > 1:
                t3 //= 3
                m += 1
            expected_image = h * pow(3, max(m - dsum, 0))
            expected_fibre = pow(3, min(m, dsum))
            if len(fibres) != expected_image:
                raise AssertionError("brute terminal image has wrong size")
            if {len(v) for v in fibres.values()} != {expected_fibre}:
                raise AssertionError("brute terminal fibers have wrong size")
            if expected_image * expected_fibre != q:
                raise AssertionError("image/fiber product mismatch")
            image_size_tests += 1

    report = {
        "verdict": "PASS",
        "scope": {
            "word_lengths": [1, 4],
            "word_count": len(words),
            "moduli": list(moduli),
            "method": "literal full residue scans; no imported attack driver",
        },
        "literal_seed_tests": literal_seed_tests,
        "unique_cylinder_tests": unique_cylinders,
        "odd_terminal_map_tests": odd_map_tests,
        "image_size_tests": image_size_tests,
        "claim_not_checked": (
            "The brute audit is finite and does not establish the general "
            "theorems or any infinite-germ exclusion."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        f"PASS independent brute: {literal_seed_tests} literal seeds, "
        f"{odd_map_tests} odd-map points"
    )
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

