#!/usr/bin/env python3
"""C8: independent cylinder witness and hierarchy boundary audit.

The cylinder residue is reconstructed backwards through the parity branches,
not with the author's forward C_A formula.  The witness builder is written
from the card's statement.  ``--negative-control`` changes the odd inverse
branch from ``3x+1`` to ``3x-1``; the exhaustive cylinder bijection must fail.
"""

from __future__ import annotations

import argparse
import math
from fractions import Fraction

from common import Rung


def T(n: int) -> int:
    return (3 * n + 1) // 2 if n & 1 else n // 2


def parity_word(n: int, length: int) -> list[int]:
    out = []
    for _ in range(length):
        out.append(n & 1)
        n = T(n)
    return out


def inverse_prefix(bits: list[int], mutate: bool = False) -> int:
    """Unique seed modulo 2^A, reconstructed from the last branch backward."""
    value = 0
    for width, bit in enumerate(reversed(bits), start=1):
        modulus = 1 << width
        if bit:
            sign = 1 if mutate else -1
            value = (2 * value + sign) * pow(3, -1, modulus) % modulus
        else:
            value = 2 * value % modulus
    return value


def build(prefix: list[int], stages: int):
    word = list(prefix)
    starts = []
    separators = []
    kills = []
    for j in range(1, stages + 1):
        starts.append(len(word))
        word.extend([1] * (j + 2))
        word.append(0)
        p = len(word)
        target_word = parity_word(j - 1, p + 1)
        if target_word[:p] == word[:p]:
            desired = 1 - target_word[p]
            z = 1 if desired else 2
            kill = p
        else:
            z = 1
            kill = next(
                q for q in range(p) if target_word[q] != word[q]
            )
        if z == 2:
            word.append(0)
        starts[-1] = starts[-1]
        separators.append(z)
        kills.append((j - 1, kill))
    # One complete later block supplies a finite future comparison face.
    starts.append(len(word))
    word.extend([1] * (stages + 3))
    word.append(0)
    return word, starts, separators, kills


def depths(word: list[int]) -> list[int]:
    out = [0] * len(word)
    run = 0
    for i in range(len(word) - 1, -1, -1):
        run = run + 1 if word[i] else 0
        out[i] = run
    return out


def audit_witness(prefix: list[int], stages: int, mutate: bool) -> None:
    word, starts, separators, kills = build(prefix, stages)
    assert word[: len(prefix)] == prefix
    assert inverse_prefix(
        word[: len(prefix)], mutate
    ) == inverse_prefix(prefix)

    for n, kill in kills:
        target = parity_word(n, kill + 1)
        assert word[kill] != target[kill]

    # Consecutive run-start scores decrease exactly by 2L_j+2z_j-3.
    scores = []
    for j, start in enumerate(starts[:-1], start=1):
        scores.append(3 * (j + 2) - 2 * start)
    for j, (left, right) in enumerate(zip(scores, scores[1:]), start=1):
        assert left - right == 2 * (j + 2) + 2 * separators[j - 1] - 3
        assert left > right

    v = depths(word)
    eligible = starts[-1]
    suffix = -10**30
    flags = [False] * eligible
    # The next unbuilt run starts no earlier than len(word), giving this
    # exact upper bound for all unbuilt run-start scores.
    future_upper = 3 * (stages + 4) - 2 * len(word)
    for k in range(len(word) - 1, -1, -1):
        if k < eligible:
            score = 3 * v[k] - 2 * k
            flags[k] = score >= max(suffix, future_upper)
        suffix = max(suffix, 3 * v[k] - 2 * k)

    for k in range(len(prefix), eligible):
        if not flags[k]:
            continue
        assert word[k] == 1
        # Identify the containing run and check the card's necessity bound.
        j = max(i for i, start in enumerate(starts, start=1) if start <= k)
        if j >= 2:
            assert 5 * v[k] >= 3 * j + 9 - 2 * separators[j - 1]
    for V in (3, 5, 8, 12):
        cutoff_block = (5 * V - 5) // 3
        if cutoff_block < len(starts):
            cutoff = starts[cutoff_block]
            assert not [
                k
                for k in range(cutoff, eligible)
                if flags[k] and v[k] <= V
            ]

    # DIV*: after block 2 each block multiplier for P is at least 81/64.
    P = Fraction(1)
    ratios = []
    for j, z in enumerate(separators, start=1):
        ratio = Fraction(3 ** (j + 2), 2 ** (j + 2 + z))
        ratios.append(ratio)
        P *= ratio
    assert all(ratio >= Fraction(81, 64) for ratio in ratios[1:])
    assert P > 1


def order_mod_2(d: int) -> int:
    x = 2 % d
    order = 1
    while x != 1:
        x = 2 * x % d
        order += 1
    return order


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()

    # Boundary checks for the corrected hierarchy.
    for rung in (Rung(8, 5), Rung(10, 5), Rung(11, 1)):
        counts = [
            rung.q + int(r < rung.s) for r in range(rung.d)
        ]
        assert sum(counts) == rung.m
        assert set(counts) <= {rung.q, rung.q + 1}
    assert Rung(8, 5).read(197)[0] == 1
    assert Rung(8, 5).read(198)[0] == 14
    assert Rung(8, 5).read(197)[1] == Rung(8, 5).read(198)[1] == 1

    # Gcd-stratum twin criterion: the zero stratum is self-mirrored even
    # when -1 is absent from the unit doubling subgroup.
    assert order_mod_2(13) == 12
    assert pow(2, order_mod_2(13) // 2, 13) == 12
    d = 7153
    order = order_mod_2(d)
    assert order == 1705 and order % 2 == 1
    assert {0} == {(-0) % d}

    prefixes = [
        parity_word(seed, a)
        for seed, a in ((0, 8), (1, 8), (27, 19), (703, 19))
    ]
    for prefix in prefixes:
        audit_witness(prefix, 90, args.negative_control)

    # The independent backward bijection is checked exhaustively at A=8.
    seen = {tuple(parity_word(n, 8)): n for n in range(256)}
    assert len(seen) == 256
    assert all(
        inverse_prefix(list(word), args.negative_control) == n
        for word, n in seen.items()
    )

    # A positioned residue/all-threshold state cannot see the lift.
    rung = Rung(8, 5)
    b0, b1 = 3, 16
    assert b0 % rung.d == b1 % rung.d
    states0 = [
        (-b0 * pow(2, -t, rung.d)) % rung.d for t in range(3, 8)
    ]
    states1 = [
        (-b1 * pow(2, -t, rung.d)) % rung.d for t in range(3, 8)
    ]
    assert states0 == states1

    print(
        "PASS C8 independent witness/hierarchy:",
        len(prefixes),
        "cylinders, 90 diagonal stages each, exhaustive A=8 bijection",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
