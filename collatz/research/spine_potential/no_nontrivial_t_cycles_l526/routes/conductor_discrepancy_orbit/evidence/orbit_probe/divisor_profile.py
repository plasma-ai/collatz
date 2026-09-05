#!/usr/bin/env python3
"""Exact CRT-divisor window profile from the compressed j=7 pin table."""
from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import time
from pathlib import Path

FACTORS = (19, 29, 17021, 44835377399)
MODULUS = 420491770248316829
WINDOW = 203490


def is_prime_64(n: int) -> bool:
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        s += 1
        d //= 2
    # Deterministic for unsigned 64-bit integers.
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


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--triples-tsv", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--tsv", required=True, type=Path)
    parser.add_argument("--timeout-seconds", type=int, default=1800)
    args = parser.parse_args()
    start = time.monotonic()
    deadline = start + args.timeout_seconds
    assert math.prod(FACTORS) == MODULUS
    assert all(is_prime_64(p) for p in FACTORS)
    with args.triples_tsv.open(newline="") as handle:
        triples = list(csv.DictReader(handle, delimiter="\t"))
    assert len(triples) == 32444
    assert sum(int(row["site_configuration_multiplicity"]) for row in triples) == 7295302

    divisors = []
    for mask in itertools.product((0, 1), repeat=len(FACTORS)):
        if not any(mask):
            continue
        value = math.prod(p for p, take in zip(FACTORS, mask) if take)
        if value > WINDOW:
            divisors.append(value)
    divisors.sort()

    p, q = 485, 306
    dj = (1 << p) - 3**q
    rows = []
    for modulus in divisors:
        assert MODULUS % modulus == 0
        assert math.gcd(dj, modulus) == 1
        twin_pin = 2363 * pow(139, -1, modulus) % modulus
        assert twin_pin == 17
        state_survivors = 0
        weighted_survivors = 0
        zero_pins = 0
        min_positive: int | None = None
        for row in triples:
            pin = int(row["pin_x"]) % modulus
            zero_pins += int(pin == 0)
            if pin:
                min_positive = pin if min_positive is None else min(min_positive, pin)
            if 1 <= pin <= WINDOW:
                state_survivors += 1
                weighted_survivors += int(
                    row["site_configuration_multiplicity"]
                )
        assert min_positive is not None
        rows.append(
            {
                "divisor": modulus,
                "cofactor": MODULUS // modulus,
                "window": WINDOW,
                "state_triple_survivors": state_survivors,
                "weighted_site_survivors": weighted_survivors,
                "zero_pin_state_triples": zero_pins,
                "min_positive_pin": min_positive,
                "twin_17_cycle_pin": twin_pin,
                "total_miss": state_survivors == 0,
            }
        )
        if time.monotonic() > deadline:
            raise TimeoutError("registered timeout reached")
    with args.tsv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    zeros = [row for row in rows if row["total_miss"]]
    result = {
        "status": "pass",
        "arithmetic": "Python exact integers",
        "full_modulus": MODULUS,
        "prime_factors": list(FACTORS),
        "prime_checks": "deterministic Miller-Rabin for uint64",
        "window": WINDOW,
        "divisors_above_window": len(rows),
        "rows": rows,
        "proper_total_miss_divisors": [
            row["divisor"] for row in zeros if row["divisor"] != MODULUS
        ],
        "smallest_total_miss_divisor": min(row["divisor"] for row in zeros),
        "seconds": time.monotonic() - start,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
