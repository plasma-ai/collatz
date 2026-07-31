#!/usr/bin/env python3
"""Stdlib-only verifier for certificates.json."""

from __future__ import annotations

import argparse
import json
from math import gcd, isqrt, prod
from pathlib import Path


def verify_prime(n: int, store: dict[str, dict[str, object]], seen: set[int]) -> None:
    if n in seen:
        return
    node = store[str(n)]
    if n == 2:
        assert node == {"n": "2", "base": True}
        seen.add(n)
        return
    factors = {
        int(q): int(exponent)
        for q, exponent in node["n_minus_1_factors"].items()
    }
    assert n - 1 == prod(q**exponent for q, exponent in factors.items())
    assert n - 1 > isqrt(n)
    for q in factors:
        verify_prime(q, store, seen)
        witness = int(node["witness_by_prime_factor"][str(q)])
        assert pow(witness, n - 1, n) == 1
        assert gcd(pow(witness, (n - 1) // q, n) - 1, n) == 1
    seen.add(n)


def lcm(a: int, b: int) -> int:
    return a // gcd(a, b) * b


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    data = json.loads(args.certificate.read_text())
    store = data["prime_certificate_nodes"]
    seen: set[int] = set()
    for key in store:
        verify_prime(int(key), store, seen)
    assert len(seen) == data["prime_nodes_verified_from_serialized_certificates"]

    for row in data["rows"]:
        m = int(row["m"])
        delta, exponent_sum = 22 * m, 34 * m
        conductor = int(row["conductor"])
        assert conductor == 3**delta - 2**exponent_sum
        local_moduli = []
        omega = 1
        for local in row["local_order_certificates"]:
            p, exponent = int(local["p"]), int(local["a"])
            verify_prime(p, store, seen)
            modulus = p**exponent
            assert modulus == int(local["modulus"])
            local_moduli.append(modulus)
            order = int(local["order"])
            factors = {
                int(q): int(a)
                for q, a in local["order_factors"].items()
            }
            assert order == prod(q**a for q, a in factors.items())
            base = pow(2, exponent_sum, modulus)
            assert pow(base, order, modulus) == 1
            for q in factors:
                verify_prime(q, store, seen)
                assert pow(base, order // q, modulus) != 1
            omega = lcm(omega, order)
        assert prod(local_moduli) == conductor
        assert omega == int(row["global_order_lcm"])
        assert pow(pow(2, exponent_sum, conductor), omega, conductor) == 1
    print(
        "STDLIB CERTIFICATE VERIFICATION PASS: "
        f"{len(data['rows'])} tower rows, {len(seen)} prime nodes"
    )


if __name__ == "__main__":
    main()

