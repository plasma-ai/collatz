#!/usr/bin/env python3
"""Independent exact-integer primitives for the L594 attack legs.

This module imports no author evidence.  It advances directly from one anchor
to the next by the closed form after the complete odd run, rather than stepping
and scanning a pointwise orbit.
"""

from __future__ import annotations

from collections.abc import Iterator
from math import gcd
from typing import NamedTuple


PIN = "70354aa19b6aa4987e52373e1a79f5f6dce4df49"
SKELETON_EXPONENTS = (64, 128, 256, 1024)
SKELETON_OFFSETS = (1, 3, 5)


class Hop(NamedTuple):
    source: int
    target: int
    d: int
    m: int
    g: int
    dp: int
    mp: int


def v2(n: int) -> int:
    """The exponent of 2 in nonzero n."""
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def first_anchor(seed: int) -> int:
    """First odd point: the initial odd point or the end of opening halvings."""
    if seed < 1:
        raise ValueError(seed)
    x = seed
    while x % 2 == 0:
        x //= 2
    return x


def jump_anchor(x: int) -> Hop:
    """Jump one anchor hop without generating intermediate T-orbit points."""
    if x < 1 or x % 2 == 0:
        raise ValueError(f"not a positive odd anchor: {x}")
    d = v2(x + 1)
    m = (x + 1) >> d
    even_exit = 3**d * m - 1
    g = v2(even_exit)
    target = even_exit >> g
    if target % 2 == 0:
        raise AssertionError("halving did not land at an odd point")
    dp = v2(target + 1)
    mp = (target + 1) >> dp
    return Hop(x, target, d, m, g, dp, mp)


def anchor_hops(
    seed: int, *, max_hops: int, require_termination: bool
) -> Iterator[Hop]:
    """Generate at most max_hops direct jumps, optionally requiring a hit of 1."""
    x = first_anchor(seed)
    for _ in range(max_hops):
        if x == 1:
            return
        hop = jump_anchor(x)
        yield hop
        x = hop.target
    if require_termination and x != 1:
        raise RuntimeError(f"anchor-hop cap {max_hops} hit by seed {seed}")


def validate_hop(hop: Hop) -> list[str]:
    """Return exact identity/cofactor failures for one direct hop."""
    errors: list[str] = []
    carry = 2**hop.g - 1
    if hop.mp * 2 ** (hop.dp + hop.g) != 3**hop.d * hop.m + carry:
        errors.append("THEOREM_U")
    if carry % gcd(hop.m, hop.mp):
        errors.append("cofactor")
    if hop.g == 1 and gcd(hop.m, hop.mp) != 1:
        errors.append("gap1_not_coprime")
    return errors


def skeleton_suite() -> tuple[int, int]:
    """Check the standing boundary family for 64 direct hops or until 1."""
    seeds = [
        2**n - off
        for n in SKELETON_EXPONENTS
        for off in SKELETON_OFFSETS
    ]
    hops = 0
    for seed in seeds:
        for hop in anchor_hops(
            seed, max_hops=64, require_termination=False
        ):
            errors = validate_hop(hop)
            if errors:
                raise AssertionError((seed, hop, errors))
            hops += 1
    return len(seeds), hops

