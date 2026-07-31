#!/usr/bin/env python3
"""Exact, command-line-bounded toy check of the quantization lemma."""

from __future__ import annotations

import argparse
import itertools
import math


def egcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    d, x, y = egcd(b, a % b)
    return d, y, x - (a // b) * y


def mpow(base: int, exponent: int, modulus: int) -> int:
    if exponent >= 0:
        return pow(base, exponent, modulus)
    return pow(pow(base, -1, modulus), -exponent, modulus)


def generator(k: int, a: int, n: int) -> int:
    d, x, y = egcd(k, a)
    assert d == 1
    g = mpow(2, x, n) * mpow(3, y, n) % n
    assert pow(g, k, n) == 2 % n
    assert pow(g, a, n) == 3 % n
    return g


def cyclic_group(g: int, n: int) -> list[int]:
    out = []
    z = 1
    while z not in out:
        out.append(z)
        z = z * g % n
    assert z == 1
    return out


def free_counts(n: int, gamma: list[int], signs: tuple[int, ...]) -> list[int]:
    counts = [0] * n
    counts[0] = 1
    for eps in signs:
        nxt = [0] * n
        for t, c in enumerate(counts):
            if c:
                for z in gamma:
                    nxt[(t + eps * z) % n] += c
        counts = nxt
    return counts


def carry(word: tuple[int, ...]) -> int:
    qs = [q for q, bit in enumerate(word) if bit]
    k = len(qs)
    return sum(3 ** (k - i - 1) * 2**q for i, q in enumerate(qs))


def rotate(word: tuple[int, ...]) -> tuple[int, ...]:
    return word[1:] + word[:1]


def word_hits(k: int, a: int, n: int) -> set[tuple[int, ...]]:
    hits = set()
    for qs in itertools.combinations(range(a), k):
        w = [0] * a
        for q in qs:
            w[q] = 1
        wt = tuple(w)
        if carry(wt) % n == 0:
            hits.add(wt)
    return hits


def probe_cell(k: int, a: int, orientation: str, max_d: int) -> dict[str, object]:
    signed = 2**a - 3**k
    assert (signed > 0) == (orientation == "forward")
    n = abs(signed)
    assert n > 1 and math.gcd(k, a) == 1
    g = generator(k, a, n)
    gamma = cyclic_group(g, n)

    unit_prefix = 0
    first_nonunit = None
    for d in range(1, max_d + 1):
        gd_unit = math.gcd((pow(g, d, n) - 1) % n, n) == 1
        succinct_unit = math.gcd(n, 2**d - 1, 3**d - 1) == 1
        assert gd_unit == succinct_unit
        if gd_unit and first_nonunit is None:
            unit_prefix = d
        elif first_nonunit is None:
            first_nonunit = d

    free_rows = []
    for signs in ((1, 1, 1, 1), (1, -1, 1, -1)):
        counts = free_counts(n, gamma, signs)
        assert all(counts[t] == counts[g * t % n] for t in range(n))
        assert counts[0] % len(gamma) == 0
        free_rows.append(
            {
                "signs": "".join("+" if e == 1 else "-" for e in signs),
                "F0": counts[0],
                "F0_mod_group_order": counts[0] % len(gamma),
                "orbit_invariance": True,
            }
        )

    hits = word_hits(k, a, n)
    assert all(rotate(w) in hits for w in hits)
    remaining = set(hits)
    periods = []
    while remaining:
        w = min(remaining)
        orb = {w}
        z = rotate(w)
        while z != w:
            orb.add(z)
            z = rotate(z)
        assert len(orb) == a  # coprime weight/length gives full period
        remaining -= orb
        periods.append(len(orb))
    assert len(hits) % a == 0

    # If g^d-1 is a unit through D, directly check target orbit lengths.
    for t in range(1, n):
        z = t
        length = 0
        while True:
            z = g * z % n
            length += 1
            if z == t:
                break
            assert length <= len(gamma)
        assert length > unit_prefix

    return {
        "orientation": orientation,
        "K": k,
        "A": a,
        "N": n,
        "g": g,
        "group_order": len(gamma),
        "checked_d": [1, max_d],
        "unit_prefix": unit_prefix,
        "first_nonunit_d_within_bound": first_nonunit,
        "free_counts": free_rows,
        "admissible_hits": len(hits),
        "rotation_periods": periods,
        "A_divides_hit_count": len(hits) % a == 0,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-D", type=int, required=True)
    parser.add_argument("--max-A", type=int, required=True)
    args = parser.parse_args()
    assert 1 <= args.max_D <= 40
    assert 11 <= args.max_A <= 21
    cells = [(5, 8, "forward"), (8, 13, "forward"), (7, 11, "twin")]
    for k, a, orientation in cells:
        if a <= args.max_A:
            print(probe_cell(k, a, orientation, args.max_D))
    print("PROBE_OK")


if __name__ == "__main__":
    main()
