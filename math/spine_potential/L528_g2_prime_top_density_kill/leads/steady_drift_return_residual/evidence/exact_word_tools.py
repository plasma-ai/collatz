#!/usr/bin/env python3
"""Exact helpers for the placement drivers.

All comparisons involving ``log_2(3)`` or a rational band target are reduced
to integer power comparisons.  Decimal values are reporting only.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Iterable


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def floor_rho(D: int, N: int) -> int:
    """floor(log2(3**D / 2**N)), exactly."""
    return (3**D).bit_length() - 1 - N


def band_lower(D: int, N: int, j: int, c: Fraction) -> bool:
    """Exact test rho_j >= c log2(j+2)."""
    p, q = c.numerator, c.denominator
    return 3 ** (q * D) >= (1 << (q * N)) * (j + 2) ** p


def band_upper_one(D: int, N: int, j: int, c: Fraction) -> bool:
    """Exact test rho_j < c log2(j+2) + 1."""
    p, q = c.numerator, c.denominator
    return 3 ** (q * D) < (1 << (q * N + q)) * (j + 2) ** p


def gap_one_s(j: int, c: Fraction) -> int:
    """Least number s of depth-2 blocks making a j-block gap-one word
    lie above the target.  Here D=j+s and N=2j+s.
    """
    lo, hi = 0, j
    if not band_lower(j + hi, 2 * j + hi, j, c):
        raise ValueError(f"j={j} is before the band construction's tail")
    while lo < hi:
        mid = (lo + hi) // 2
        if band_lower(j + mid, 2 * j + mid, j, c):
            hi = mid
        else:
            lo = mid + 1
    return lo


def gap_one_tail(c: Fraction, j0: int, j1: int) -> tuple[list[tuple[int, int]], list[dict[str, int]]]:
    """Mechanical gap-one depth-{1,2} tail and exact count rows."""
    counts = []
    for j in range(j0, j1 + 1):
        s = gap_one_s(j, c)
        D, N = j + s, 2 * j + s
        if not (band_lower(D, N, j, c) and band_upper_one(D, N, j, c)):
            raise AssertionError("gap-one band certificate failed")
        counts.append({"j": j, "s": s, "D": D, "N": N})
    blocks: list[tuple[int, int]] = []
    for a, b in zip(counts, counts[1:]):
        ds = b["s"] - a["s"]
        if ds not in (0, 1):
            raise AssertionError(f"tail not realizable: delta s={ds}")
        blocks.append((1 + ds, 1))
    return blocks, counts


def mixed_gap_e(j: int, c: Fraction) -> int:
    """Largest number e of gap-2 blocks making the constant-depth-2 word
    lie above target.  Here D=2j and N=3j+e.
    """
    lo, hi = 0, j
    if not band_lower(2 * j, 3 * j + lo, j, c):
        raise ValueError(f"j={j} is before the mixed-gap construction's tail")
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if band_lower(2 * j, 3 * j + mid, j, c):
            lo = mid
        else:
            hi = mid - 1
    return lo


def mixed_gap_tail(c: Fraction, j0: int, j1: int) -> tuple[list[tuple[int, int]], list[dict[str, int]]]:
    counts = []
    for j in range(j0, j1 + 1):
        e = mixed_gap_e(j, c)
        D, N = 2 * j, 3 * j + e
        if not (band_lower(D, N, j, c) and band_upper_one(D, N, j, c)):
            raise AssertionError("mixed-gap band certificate failed")
        counts.append({"j": j, "e": e, "D": D, "N": N})
    blocks: list[tuple[int, int]] = []
    for a, b in zip(counts, counts[1:]):
        de = b["e"] - a["e"]
        if de not in (0, 1):
            raise AssertionError(f"tail not realizable: delta e={de}")
        blocks.append((2, 1 + de))
    return blocks, counts


def parity_word(blocks: Iterable[tuple[int, int]]) -> list[int]:
    bits: list[int] = []
    for d, g in blocks:
        if d < 1 or g < 1:
            raise ValueError("blocks require d,g >= 1")
        bits.extend([1] * d)
        bits.extend([0] * g)
    return bits


def depths_and_pd(bits: list[int]) -> tuple[list[int], list[int]]:
    """Run depth d_k and all suffix-maximal (pd) indices."""
    depth = [0] * len(bits)
    run = 0
    for k in range(len(bits) - 1, -1, -1):
        run = run + 1 if bits[k] else 0
        depth[k] = run
    pd: list[int] = []
    suffix_max: int | None = None
    for k in range(len(bits) - 1, -1, -1):
        score = 3 * depth[k] - 2 * k
        if suffix_max is None or score >= suffix_max:
            pd.append(k)
            suffix_max = score if suffix_max is None else max(suffix_max, score)
    pd.reverse()
    return depth, pd


def block_sums(blocks: Iterable[tuple[int, int]]) -> tuple[list[int], list[int]]:
    D = N = 0
    Ds: list[int] = []
    Ns: list[int] = []
    for d, g in blocks:
        D += d
        N += d + g
        Ds.append(D)
        Ns.append(N)
    return Ds, Ns


def append_parity_block(carry: int, odd_count: int, clock: int, d: int) -> tuple[int, int, int]:
    """Append 1^d 0 to 2^N x_N = 3^O x_0 + carry."""
    for _ in range(d):
        carry = 3 * carry + (1 << clock)
        odd_count += 1
        clock += 1
    clock += 1
    return carry, odd_count, clock


def least_prefix_realizer(carry: int, odd_count: int, clock: int) -> int:
    modulus = 1 << clock
    residue = (-carry * pow(pow(3, odd_count, modulus), -1, modulus)) % modulus
    return residue if residue else modulus


def shortcut_T(x: int) -> int:
    if x <= 0:
        raise ValueError("positive shortcut only")
    return (3 * x + 1) // 2 if x & 1 else x // 2

