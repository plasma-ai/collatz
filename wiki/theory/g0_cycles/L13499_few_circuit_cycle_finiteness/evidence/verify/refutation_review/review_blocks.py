#!/usr/bin/env python3
"""Reviewer leg 1: the bookkeeping of Sections 2 and 4, built from the word side.

Route. The author follows an orbit forward and reads its runs off. This leg
goes the other way: it prescribes the run depths d_0..d_(r-1) and the gaps
G_0..G_(r-2), writes the parity word 1^d_0 0^G_0 1^d_1 ... 0^G_(r-2) 1^d_(r-1) 0,
and inverts it 2-adically: the starts whose first L = len(word) parities are
the word form one residue class modulo 2^L, found bit by bit. Several members
of the class are then followed forward by T, and the runs and gaps read off
must equal the prescription. Only then are the identities and bounds checked,
in exact integer arithmetic, from the prescribed data.

Checked per block: (H); the partial sums (P) and the total 2^N a_(r-1);
N = sum G + D - d_0; the size bounds sum G <= D + log2 z - 1 (exit >= 2),
N < 2D + h, log2 a_(r-1) <= h + bD, (M); the product of the parts of Z prime
to 6 is at most a_0 prod B_i; Z_0 odd and the total has 2-adic order N; and
the strict cancellation of Section 4, D - h < N - log2(a_0 prod B_i), as
2^D a_0 prod B_i < 2^N (z + 1).

It also checks the rational control: the cycle of the word 1^k 0 1 0^(n-k-2)
has first depth k (2-adically) but z + 1 < 4, so (F3) fails there.
"""

import itertools
import sys
from fractions import Fraction
from math import prod


def step(x: int) -> int:
    """Return T(x)."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    """Return the 2-adic order of the nonzero integer n."""
    return (n & -n).bit_length() - 1


def word_of(depths: list[int], gaps: list[int]) -> list[int]:
    """Return the parity word of r runs with these depths and gaps, closed by one 0."""
    word: list[int] = []
    for i, d in enumerate(depths):
        word += [1] * d
        word += [0] * (gaps[i] if i < len(gaps) else 1)
    return word


def class_of(word: list[int]) -> tuple[int, int]:
    """Return (c, L): the starts with these first L parities are c mod 2^L.

    Invariant: x = T^j(c) for the current c. Adding 2^j to c keeps the first
    j parities and adds 3^(ones so far) to T^j(c), which flips its parity.
    """
    c = x = ones = 0
    for j, bit in enumerate(word):
        if (x & 1) != bit:
            c += 1 << j
            x += 3**ones
        x = step(x)
        ones += bit
    return c, len(word)


def read_runs(z: int, r: int) -> tuple[list[int], list[int], list[int]]:
    """Follow T from z; return the starts, depths and gaps of its first r runs."""
    starts, depths, gaps = [], [], []
    x = z
    while True:
        starts.append(x)
        d = 0
        while x & 1:
            x = step(x)
            d += 1
        depths.append(d)
        if len(depths) == r:
            return starts, depths, gaps
        g = 0
        while not x & 1:
            x = step(x)
            g += 1
        gaps.append(g)


def part_prime_to_6(n: int) -> int:
    """Return the part of n > 0 prime to 6."""
    n >>= v2(n)
    while n % 3 == 0:
        n //= 3
    return n


def check_block(z: int, depths: list[int], gaps: list[int]) -> list[str]:
    """Return the list of failed checks for the block of r runs from z."""
    fails = []
    r = len(depths)
    starts, got_d, got_g = read_runs(z, r)
    if got_d != depths or got_g != gaps:
        return ["word not realized"]
    a = [(s + 1) >> d for s, d in zip(starts, depths)]
    if any(((s + 1) & ((1 << d) - 1)) or not t & 1 for s, d, t in zip(starts, depths, a)):
        fails.append("bank")
    B = [(1 << g) - 1 for g in gaps]
    for i in range(r - 1):
        if (1 << (gaps[i] + depths[i + 1])) * a[i + 1] != 3 ** depths[i] * a[i] + B[i]:
            fails.append("H")
    L = [gaps[i] + depths[i + 1] for i in range(r - 1)]
    S = [sum(L[:i]) for i in range(r)]
    e = [sum(depths[i : r - 1]) for i in range(r)]
    Z = [3 ** e[0] * a[0]] + [(1 << S[i]) * 3 ** e[i + 1] * B[i] for i in range(r - 1)]
    run = 0
    for i in range(r):
        run += Z[i]
        if run != (1 << S[i]) * 3 ** e[i] * a[i]:
            fails.append("P")
    N, D = S[r - 1], sum(depths)
    total = sum(Z)
    if total != (1 << N) * a[r - 1] or v2(total) != N:
        fails.append("total")
    if N != sum(gaps) + D - depths[0]:
        fails.append("N")
    if not Z[0] & 1:
        fails.append("Z0 odd")
    # sum G <= D + log2 z - 1, since the walk ends at an exit >= 2
    if (1 << (sum(gaps) + 1)) > (1 << D) * z:
        fails.append("F5 gaps")
    # N < 2D + h
    if not (1 << N) < (1 << (2 * D)) * (z + 1):
        fails.append("N size")
    # log2 a_(r-1) <= h + b D, b = log2(3/2)
    if (1 << D) * a[r - 1] > 3**D * (z + 1):
        fails.append("a_last size")
    # (M): log2 max Z < 2h + (2 + b) D, and 2^((2+b)D) = 2^D 3^D
    if not max(Z) < (z + 1) ** 2 * (1 << D) * 3**D:
        fails.append("M")
    if prod(part_prime_to_6(t) for t in Z) > a[0] * prod(B):
        fails.append("prime-to-6 product")
    # Section 4: D - h < N - log2(a_0 prod B_i)
    if not (1 << D) * a[0] * prod(B) < (1 << N) * (z + 1):
        fails.append("cancellation")
    return fails


def patterns():
    """Yield (depths, gaps) of the prescribed blocks."""
    for r, top in ((2, 6), (3, 4), (4, 3), (6, 2)):
        for dg in itertools.product(range(1, top + 1), repeat=2 * r - 1):
            yield list(dg[:r]), list(dg[r:])
    for r in (2, 3):
        for d in (1, 30, 60):
            for g in (20, 40, 80):
                yield [d] * r, [g] * (r - 1)
    yield [60, 1, 1, 60], [80, 1, 80]


def rational_control() -> tuple[int, int]:
    """Return (hits, bad) for the rational cycles of 1^k 0 1 0^(n-k-2)."""
    hits = bad = 0
    for k in range(3, 41):
        K = k + 1
        n = (3**K).bit_length() + 1
        word = [1] * k + [0, 1] + [0] * (n - k - 2)
        # fixed point of the affine map T^n restricted to this word
        A, c = Fraction(1), Fraction(0)
        for bit in word:
            A, c = (3 * A / 2, (3 * c + 1) / 2) if bit else (A / 2, c / 2)
        z = c / (1 - A)
        x = z
        for bit in word:
            bad += not (x.denominator & 1 and (x.numerator & 1) == bit and x > 0)
            x = (3 * x + 1) / 2 if bit else x / 2
        bad += x != z
        depth = v2((z + 1).numerator)
        hits += 1
        # (F3) would need 2^depth <= z + 1; here depth = k while z + 1 < 4
        bad += not (depth == k and z + 1 < 4 and 2**depth > z + 1)
    return hits, bad


def wrong_toll_holds(z: int, depths: list[int], gaps: list[int]) -> bool:
    """Return whether (H) holds with the wrong toll 2^G: the leg's failing input."""
    starts, _, _ = read_runs(z, len(depths))
    a = [(s + 1) >> d for s, d in zip(starts, depths)]
    return all((1 << (gaps[i] + depths[i + 1])) * a[i + 1] == 3 ** depths[i] * a[i] + (1 << gaps[i])
               for i in range(len(gaps)))


def main() -> int:
    blocks = failed = wrong = 0
    for depths, gaps in patterns():
        c, L = class_of(word_of(depths, gaps))
        for t in range(3):
            z = c + t * (1 << L)
            blocks += 1
            fails = check_block(z, depths, gaps)
            if fails:
                failed += 1
                print("FAIL", depths, gaps, z, fails)
            wrong += wrong_toll_holds(z, depths, gaps)
    print(f"blocks built from prescribed words and checked: {blocks}, failed: {failed}")
    print(f"negative control: blocks on which (H) holds with toll 2^G instead: {wrong}")
    hits, bad = rational_control()
    print(f"rational control: {hits} cycles with first depth k and z + 1 < 4, bad: {bad}")
    return 0 if failed == 0 and bad == 0 and wrong == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
