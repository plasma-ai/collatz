#!/usr/bin/env python3
"""Bounded exact m=3 kernel/Gauss/CVP probe; standard-library only."""

from __future__ import annotations

import argparse
import json
import math


Vec = tuple[int, int]


def compositions(n: int, parts: int):
    if parts == 1:
        if n >= 1:
            yield (n,)
        return
    for first in range(1, n - parts + 2):
        for tail in compositions(n - first, parts - 1):
            yield (first,) + tail


def norm2(v: Vec) -> int:
    return v[0] * v[0] + v[1] * v[1]


def dot(u: Vec, v: Vec) -> int:
    return u[0] * v[0] + u[1] * v[1]


def nearest_integer(num: int, den: int) -> int:
    """Nearest integer to num/den; half ties away from zero."""
    assert den > 0
    sign = -1 if num < 0 else 1
    q, r = divmod(abs(num), den)
    if 2 * r >= den:
        q += 1
    return sign * q


def gauss_reduce(b1: Vec, b2: Vec) -> tuple[Vec, Vec, tuple[int, ...]]:
    quotients = []
    for _ in range(10_000):
        if norm2(b2) < norm2(b1):
            b1, b2 = b2, b1
        q = nearest_integer(dot(b1, b2), norm2(b1))
        if q == 0:
            assert norm2(b1) <= norm2(b2)
            assert 2 * abs(dot(b1, b2)) <= norm2(b1)
            return b1, b2, tuple(quotients)
        quotients.append(q)
        b2 = (b2[0] - q * b1[0], b2[1] - q * b1[1])
    raise AssertionError("Gauss reduction iteration bound reached")


def is_23_monomial(n: int) -> bool:
    n = abs(n)
    if n == 0:
        return True
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n == 1


def cvp_linf_table(n: int, c1: int, c2: int) -> list[int]:
    """Exact min max(|x|,|y|) for c1*x+c2*y=t mod n, every t."""
    distance: list[int | None] = [None] * n
    remaining = n
    for radius in range(0, n // 2 + 1):
        if radius == 0:
            boundary = [(0, 0)]
        else:
            boundary = []
            for x in range(-radius, radius + 1):
                boundary.append((x, -radius))
                boundary.append((x, radius))
            for y in range(-radius + 1, radius):
                boundary.append((-radius, y))
                boundary.append((radius, y))
        for x, y in boundary:
            t = (c1 * x + c2 * y) % n
            if distance[t] is None:
                distance[t] = radius
                remaining -= 1
        if remaining == 0:
            break
    assert remaining == 0
    return [int(d) for d in distance]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-A", type=int, required=True)
    parser.add_argument("--max-partitions", type=int, required=True)
    args = parser.parse_args()
    assert 11 <= args.max_A <= 20
    assert 1 <= args.max_partitions <= 500

    cells = [(3, 7, "forward"), (4, 9, "forward"),
             (4, 11, "forward"), (7, 11, "twin")]
    rows = []
    class_cvp: dict[tuple[int, int, int, int], dict[str, object]] = {}
    for k, a, orientation in cells:
        if a > args.max_A:
            continue
        signed_delta = 2**a - 3**k
        assert (signed_delta > 0) == (orientation == "forward")
        n = abs(signed_delta)
        for ks in compositions(k, 3):
            for es in compositions(a - k, 3):
                assert len(rows) < args.max_partitions
                a1 = ks[0] + es[0]
                k2 = ks[1]
                c1, c2 = 3**k2, 2**a1
                b1 = (2**a1, -(3**k2))
                b2 = (3 ** (k - k2), -(2 ** (a - a1)))
                assert c1 * b1[0] + c2 * b1[1] == 0
                assert abs(c1 * b2[0] + c2 * b2[1]) == n
                assert abs(b1[0] * b2[1] - b1[1] * b2[0]) == n
                r1, r2, qs = gauss_reduce(b1, b2)
                assert abs(r1[0] * r2[1] - r1[1] * r2[0]) == n
                reduced_monomial = all(
                    is_23_monomial(z) for z in r1 + r2
                )
                row = {
                    "cell": [k, a, orientation],
                    "ks": ks,
                    "es": es,
                    "A1": a1,
                    "k2": k2,
                    "basis": [b1, b2],
                    "reduced_basis": [r1, r2],
                    "gauss_quotients": qs,
                    "reduced_coordinates_all_23_monomial": reduced_monomial,
                }
                rows.append(row)

                key = (k, a, k2, a1)
                if key not in class_cvp:
                    dist = cvp_linf_table(n, c1 % n, c2 % n)
                    assert dist[0] == 0 and all(d > 0 for d in dist[1:])
                    class_cvp[key] = {
                        "cell": [k, a, orientation],
                        "k2": k2,
                        "A1": a1,
                        "phase_0_distance": dist[0],
                        "phase_1_distance": dist[1],
                        "covering_distance": max(dist),
                        "distinct_distances": sorted(set(dist)),
                    }

    train = rows[:20]
    held = rows[20:]
    failures = [r for r in rows if not r["reduced_coordinates_all_23_monomial"]]
    result = {
        "arithmetic": "exact Python integers",
        "metric": "l_infinity for complete coset distance tables",
        "bounds": {"max_A": args.max_A,
                   "max_partitions": args.max_partitions},
        "partitions_tested": len(rows),
        "distinct_kernel_classes": len(class_cvp),
        "explicit_monomial_basis_verified": len(rows),
        "training_rows": len(train),
        "training_monomial_reduction_failures": sum(
            not r["reduced_coordinates_all_23_monomial"] for r in train
        ),
        "heldout_rows": len(held),
        "heldout_monomial_reduction_failures": sum(
            not r["reduced_coordinates_all_23_monomial"] for r in held
        ),
        "total_monomial_reduction_failures": len(failures),
        "first_failure": failures[0] if failures else None,
        "cvp_class_summaries": list(class_cvp.values()),
        "scope": (
            "Falsification concerns only monomial coordinates after Gauss "
            "reduction. The exact unreduced basis and finite 2D CVP remain. "
            "No uniform treatment of the sparse product P or C_3 is tested."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    print("PROBE_OK")


if __name__ == "__main__":
    main()
