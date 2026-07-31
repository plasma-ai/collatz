#!/usr/bin/env python3
"""Independent exact attack on L647's anchor-coordinate mechanisms.

The author's gate enumerates Cartesian products of block letters and checks its
own block recurrence.  This leg instead enumerates binary parity prefixes
starting odd and ending even, run-length decodes them into blocks, constructs
their cylinder minima with an extended-Euclid solver, and runs the actual T map
on those integers.  A second fixed-seed random family supplies long block words.

All arithmetic is stdlib integer/Fraction arithmetic.  The exhaustive and
random bounds are required command-line inputs.
"""

from __future__ import annotations

import argparse
import random
import sys
from fractions import Fraction
from typing import Optional


RANDOM_SEED = 647_2026


def egcd(a: int, b: int):
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def inv(a: int, modulus: int) -> int:
    g, x, _ = egcd(a % modulus, modulus)
    assert g == 1
    return x % modulus


def blocks_to_bits(word):
    bits = []
    for d, g in word:
        assert d >= 1 and g >= 1
        bits.extend([1] * d)
        bits.extend([0] * g)
    return bits


def bits_to_blocks(bits):
    assert bits and bits[0] == 1 and bits[-1] == 0
    out = []
    i = 0
    while i < len(bits):
        d = 0
        while i < len(bits) and bits[i] == 1:
            d += 1
            i += 1
        g = 0
        while i < len(bits) and bits[i] == 0:
            g += 1
            i += 1
        assert d >= 1 and g >= 1
        out.append((d, g))
    assert blocks_to_bits(out) == list(bits)
    return out


def simulate(n: int, bits):
    x = n
    for k, bit in enumerate(bits):
        assert x % 2 == bit, (n, k, bit, x)
        x = (3 * x + 1) // 2 if bit else x // 2
    return x


def direct_carry(bits):
    c = 0
    D = 0
    for elapsed, bit in enumerate(bits):
        if bit:
            c = 3 * c + (1 << elapsed)
            D += 1
    return D, len(bits), c


def audit_word(word, mutate_deposit: bool = False):
    c_block = D_block = N_block = 0
    previous_nm = None
    previous_phi = None
    previous_row = None
    prefix_bits = []
    rows = []
    for j, (d, g) in enumerate(word, 1):
        prefix_bits.extend([1] * d + [0] * g)
        deposit = (1 << N_block) * (3**d - 2**d)
        if mutate_deposit and j == 1:
            deposit += 1
        c_block = 3**d * c_block + deposit
        D_block += d
        N_block += d + g

        D, N, c = direct_carry(prefix_bits)
        assert (D_block, N_block, c_block) == (D, N, c), (
            "deposit",
            j,
            (D_block, N_block, c_block),
            (D, N, c),
        )
        q, M = 3**D, 1 << N

        # Independent congruence solver for the least positive cylinder seed.
        nm = (-c * inv(q, M)) % M
        nm = nm if nm else M
        x = simulate(nm, prefix_bits)
        assert M * x == q * nm + c, ("MASTER", j)

        # Independent congruence solve at the three-power conductor.
        rep = (c * inv(M, q)) % q
        rep = rep if rep else q
        assert rep == x, ("A1-wrap", j, word, rep, x)
        phi_rep = Fraction(rep * M, q)
        phi_storage = nm + Fraction(c, q)
        assert phi_rep == phi_storage, ("Phi-two-ways", j)

        if previous_row is not None:
            q0, M0, c0 = previous_row
            assert (q0 * nm + c0) % M0 == 0, ("nesting", j)
            assert nm >= previous_nm, ("n_min ladder", j, nm, previous_nm)
            assert phi_rep > previous_phi, ("strict Phi", j, phi_rep, previous_phi)
        previous_nm = nm
        previous_phi = phi_rep
        previous_row = (q, M, c)
        rows.append((q, M, c, nm, x, phi_rep))

    # Several actual seeds in the full cylinder must follow the word and obey
    # MASTER; translation by M at the seed is translation by q at the anchor.
    q, M, c, nm, x0, _ = rows[-1]
    all_bits = blocks_to_bits(word)
    for k in (0, 1, 3):
        n = nm + k * M
        x = simulate(n, all_bits)
        assert M * x == q * n + c
        assert x == x0 + k * q
    return len(rows), len(prefix_bits)


def exhaustive_words(max_bits: int):
    for N in range(2, max_bits + 1):
        for middle in range(1 << (N - 2)):
            bits = [1]
            bits.extend((middle >> i) & 1 for i in range(N - 2))
            bits.append(0)
            yield bits_to_blocks(bits)


def random_words(count: int, max_blocks: int):
    rng = random.Random(RANDOM_SEED)
    for _ in range(count):
        length = rng.randint(1, max_blocks)
        yield [(rng.randint(1, 12), rng.randint(1, 12)) for _ in range(length)]


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-exhaustive-bits", type=int, required=True)
    parser.add_argument("--random-words", type=int, required=True)
    parser.add_argument("--max-random-blocks", type=int, required=True)
    parser.add_argument("--mutate-deposit", action="store_true")
    args = parser.parse_args(argv)
    if not 2 <= args.max_exhaustive_bits <= 22:
        parser.error("--max-exhaustive-bits must lie in [2,22]")
    if not 0 <= args.random_words <= 100_000:
        parser.error("--random-words must lie in [0,100000]")
    if not 1 <= args.max_random_blocks <= 100:
        parser.error("--max-random-blocks must lie in [1,100]")

    word_count = prefix_count = bit_count = 0
    try:
        for word in exhaustive_words(args.max_exhaustive_bits):
            prefixes, bits = audit_word(word, args.mutate_deposit)
            word_count += 1
            prefix_count += prefixes
            bit_count += bits
        for word in random_words(args.random_words, args.max_random_blocks):
            prefixes, bits = audit_word(word, args.mutate_deposit)
            word_count += 1
            prefix_count += prefixes
            bit_count += bits
        expected_exhaustive = (1 << (args.max_exhaustive_bits - 1)) - 1
        assert word_count == expected_exhaustive + args.random_words
        print(
            f"PASS independent L647: words={word_count} block_prefixes={prefix_count} "
            f"parity_letters={bit_count}; exhaustive_bits<= {args.max_exhaustive_bits}, "
            f"random_words={args.random_words}, max_random_blocks={args.max_random_blocks}, "
            f"seed={RANDOM_SEED}"
        )
        print(
            "PASS mechanisms: direct T simulation, MASTER, deposit-vs-step carry, "
            "A1 no-wrap, Phi by two congruence solves, nested nondecreasing n_min, "
            "strict Phi, three seeds per terminal cylinder"
        )
        return 0
    except AssertionError as exc:
        print(f"FAIL independent L647 tooth: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
