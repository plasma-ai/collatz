#!/usr/bin/env python3
"""Disjoint formal-word audit of the carry-collapse algebra."""

from __future__ import annotations

import argparse
import itertools
import random
from pathlib import Path


def carry(bits: tuple[int, ...], q: int = 1) -> int:
    """Affine accumulation, not the target's position-sum helper."""
    s = 0
    a = 0
    for bit in bits:
        if bit:
            s = 3 * s + q * (1 << a)
        a += 1
    return s


def position_carry(bits: tuple[int, ...], q: int = 1) -> int:
    k = sum(bits)
    out = 0
    seen = 0
    for pos, bit in enumerate(bits):
        if bit:
            seen += 1
            out += q * pow(3, k - seen) * (1 << pos)
    return out


def decode(k: int, a: int, s: int) -> tuple[int, ...] | None:
    positions: list[int] = []
    rem = s
    for j in range(k):
        if rem <= 0:
            return None
        v = (rem & -rem).bit_length() - 1
        positions.append(v)
        rem -= pow(3, k - j - 1) * (1 << v)
    if rem or positions != sorted(set(positions)) or any(p >= a for p in positions):
        return None
    return tuple(int(i in positions) for i in range(a))


def realized(bits: tuple[int, ...]) -> tuple[int, int]:
    a = len(bits)
    k = sum(bits)
    s = carry(bits)
    modulus = 1 << a
    y = (-s * pow(pow(3, k), -1, modulus)) % modulus
    if y == 0:
        y = modulus
    z = y
    observed = []
    for _ in bits:
        observed.append(z & 1)
        z = (3 * z + 1) // 2 if z & 1 else z // 2
    if tuple(observed) != bits:
        raise AssertionError((bits, tuple(observed), y))
    return y, z


def block_residue(bits: tuple[int, ...], delta: int) -> int:
    inv3 = pow(3, -1, delta)
    u = 2 * inv3 % delta
    total = 0
    even_before = 0
    odd_before = 0
    i = 0
    while i < len(bits):
        if not bits[i]:
            even_before += 1
            i += 1
            continue
        k = 0
        while i < len(bits) and bits[i]:
            k += 1
            i += 1
        total += pow(2, even_before, delta) * pow(u, odd_before, delta) * (
            pow(u, k, delta) - 1
        )
        total %= delta
        odd_before += k
        while i < len(bits) and not bits[i]:
            even_before += 1
            i += 1
    return total


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--page", type=Path, required=True)
    args = ap.parse_args()
    page = args.page.read_text()

    required = [
        r"S(V)=2^{A(V)}z-3^{K(V)}y",
        "The test is sound in the PRE-KILLED direction only.",
        "is *not* a claim of novelty",
        r"-3^{-K}\,S(w)\pmod\Delta",
    ]
    missing = [s for s in required if s not in page]
    if missing:
        print(f"ALGEBRA_FAIL page/prose mismatch: {missing}")
        return 1

    # Exhaust every formal word through length 16. This needs no orbit search.
    seen: dict[tuple[int, int, int], tuple[int, ...]] = {}
    words = 0
    for a in range(1, 17):
        for mask in range(1 << a):
            bits = tuple((mask >> (a - 1 - i)) & 1 for i in range(a))
            s = carry(bits)
            if s != position_carry(bits):
                print("ALGEBRA_FAIL carry routes disagree", bits)
                return 1
            key = (sum(bits), a, s)
            if key in seen and seen[key] != bits:
                print("ALGEBRA_FAIL collision", seen[key], bits, key)
                return 1
            seen[key] = bits
            if sum(bits) and decode(sum(bits), a, s) != bits:
                print("ALGEBRA_FAIL decoder", bits)
                return 1
            words += 1

    rng = random.Random(0xC011A72)
    factor_checks = pair_checks = 0
    factors = []
    for _ in range(1200):
        a = rng.randrange(1, 48)
        bits = tuple(rng.randrange(2) for _ in range(a))
        y, z = realized(bits)
        k = sum(bits)
        s = carry(bits)
        d = (1 << a) - pow(3, k)
        if s != (1 << a) * z - pow(3, k) * y:
            print("ALGEBRA_FAIL collapse", bits, y, z)
            return 1
        factors.append((k, a, s, d, y, z))
        factor_checks += 1

    for _ in range(6000):
        ku, au, su, du, yu, zu = rng.choice(factors)
        kv, av, sv, dv, yv, zv = rng.choice(factors)
        rhs = (
            (1 << (au + av)) * (zv - zu)
            + pow(3, ku + kv) * (yv - yu)
            - (1 << au) * pow(3, kv) * (yv - zu)
            - pow(3, ku) * (1 << av) * (zv - yu)
        )
        if du * sv - su * dv != rhs:
            print("ALGEBRA_FAIL bilinear")
            return 1
        pair_checks += 1

    unit_words = 0
    for k, a in ((5, 8), (7, 11), (8, 13)):
        delta = (1 << a) - pow(3, k)
        unit = -pow(3, -k, delta) % delta
        for pos in itertools.combinations(range(a), k):
            bits = tuple(int(i in pos) for i in range(a))
            if block_residue(bits, delta) != unit * carry(bits) % delta:
                print("ALGEBRA_FAIL coupling unit", k, a, pos)
                return 1
            unit_words += 1

    width = 5_998_557_454_460_927_500_060
    t0 = 11_235_001_691_093_021_257_301
    xstar = 17_233_559_145_553_948_757_361
    n0 = next(n for n in range(1, 100) if 3**n > width)
    a0 = next(n for n in range(1, 100) if 2**n > width)
    modulus = 3**48
    x1 = (-pow(2**30, -1, modulus)) % modulus
    hits = [x1 + j * modulus for j in range((xstar - x1) // modulus + 1) if t0 < x1 + j * modulus <= xstar]
    if (n0, a0, hits) != (46, 73, [15_505_637_205_963_202_947_134]):
        print("ALGEBRA_FAIL terminal exhibit", n0, a0, hits)
        return 1
    z1 = ((1 << 30) * x1 + 1) // modulus
    y1 = (1 << 48) * z1 - 1
    if (z1, y1) != (208_722_497, 58_750_159_982_064_966_828_031):
        print("ALGEBRA_FAIL terminal preimage", z1, y1)
        return 1

    print(
        "ALGEBRA_PASS "
        f"formal_words={words} realized_factors={factor_checks} "
        f"bilinear_pairs={pair_checks} unit_words={unit_words} "
        f"n0={n0} a0={a0} x1={x1}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

