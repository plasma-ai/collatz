#!/usr/bin/env python3
"""Residue-lift attack on frozen section (D), using exact arithmetic only.

The frozen implementations build ``C_N`` forward and solve congruences with
Python's modular inverse.  This checker instead enumerates gap-one depth words
terminal-first, forms ``C_N`` from the closed telescope, and constructs the
least cylinder residue one binary digit at a time.

It checks the *repaired* identity obtained by defining ``L_N`` to be the
minimal admissible exponent.  It also exhibits the statement defect: the frozen
lead only requires ``a_N >= P_N*2**(-L_N)`` and never says that ``L_N`` is
minimal.  Infinitely many larger choices are admissible and can change
``F_N=H_N-L_N`` by arbitrarily many bits.

All arithmetic is Python arbitrary-precision integer or ``Fraction`` arithmetic.
There are no floating-point operations or third-party dependencies.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product


def pow2(exponent: int) -> Fraction:
    """Return 2**exponent exactly, including negative exponents."""
    if exponent >= 0:
        return Fraction(1 << exponent)
    return Fraction(1, 1 << (-exponent))


def least_negative_c_residue(p: int, c: int, width: int) -> int:
    """Solve p*r + c == 0 mod 2**width by setting r's bits successively."""
    assert p > 0 and p % 2 == 1 and width >= 1
    r = 0
    for bit in range(width):
        if ((p * r + c) >> bit) & 1:
            r |= 1 << bit
        assert (p * r + c) % (1 << (bit + 1)) == 0
    assert 0 <= r < 1 << width
    return r


def closed_state(depths: tuple[int, ...], n: int) -> tuple[int, int, int]:
    """Return (D_N,H_N,C_N) from prefix sums and the unrolled gap-one sum."""
    assert 1 <= n < len(depths)
    d_prefix = [0]
    h_prefix = [0]
    for k in range(n):
        d_prefix.append(sum(depths[: k + 1]))
        h_prefix.append((k + 1) + sum(depths[1 : k + 2]))
    d_n, h_n = d_prefix[n], h_prefix[n]
    c_n = sum(
        (1 << h_prefix[k]) * 3 ** (d_n - d_prefix[k + 1])
        for k in range(n)
    )
    return d_n, h_n, c_n


def minimal_l(p: int, a: int) -> int:
    """Minimal nonnegative L satisfying a >= P*2**(-L)."""
    assert p > 0 and a > 0
    value = 0
    while (a << value) < p:
        value += 1
    return value


def terminal_first_words(hops: int):
    """Enumerate depth coordinates in reverse order, then restore word order."""
    for reversed_depths in product((1, 2), repeat=hops + 1):
        yield tuple(reversed(reversed_depths))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--hops", type=int, required=True)
    args = parser.parse_args()
    assert 2 <= args.hops <= 16

    words = states = nested_checks = 0
    floor_shift_mutation_fires = wrong_sign_mutation_fires = 0
    ambiguous_l_checks = 0
    first_ambiguity: tuple[int, ...] | None = None

    for depths in terminal_first_words(args.hops):
        previous_r = None
        previous_h = None
        for n in range(1, args.hops + 1):
            d, h, c = closed_state(depths, n)
            p, q = 3**d, 1 << h
            r = least_negative_c_residue(p, c, h)
            numerator = p * r + c
            a, remainder = divmod(numerator, q)
            assert remainder == 0 and a > 0
            s = Fraction(c, p)
            x = Fraction(q * a, p)
            assert x == r + s

            # The repaired reading: take the *minimal* admissible exponent.
            l_best = minimal_l(p, a)
            f_best = h - l_best
            assert a * (1 << l_best) >= p
            if l_best:
                assert a * (1 << (l_best - 1)) < p
            assert pow2(f_best) <= x < pow2(f_best + 1)

            # Mutation 1: F_best+1 cannot be the floor exponent.
            assert x < pow2(f_best + 1)
            floor_shift_mutation_fires += 1

            # Mutation 2: changing -C to +C changes the cylinder on this
            # positive-carry domain.  It uses the same bit-lift primitive,
            # avoiding a modular-inverse oracle.
            wrong_sign_r = least_negative_c_residue(p, -c, h)
            assert wrong_sign_r != r
            wrong_sign_mutation_fires += 1

            # Literal frozen reading: L is constrained only by the lower
            # bound.  L_best+H is also admissible, but its F differs by H bits,
            # so the displayed "up to one bit" identity is not determined.
            l_loose = l_best + h
            f_loose = h - l_loose
            assert a * (1 << l_loose) >= p
            assert f_best - f_loose == h
            assert x >= pow2(f_loose + h)
            if h > 1:
                assert x >= pow2(f_loose + 2)
                ambiguous_l_checks += 1
                # Preserve a witness on the first hop of the frozen page's
                # live P/Q macro words, whose depth prefix is (1,2).
                if (
                    first_ambiguity is None
                    and n == 1
                    and depths[0] == 1
                    and depths[1] == 2
                ):
                    first_ambiguity = (
                        n,
                        d,
                        h,
                        c,
                        p,
                        q,
                        r,
                        a,
                        l_best,
                        f_best,
                        l_loose,
                        f_loose,
                    )

            # Directly reconstructed residues must nest.  This is the finite
            # residue-class form of the realization/stabilization dichotomy.
            if previous_r is not None:
                assert r % (1 << previous_h) == previous_r
                assert r >= previous_r
                nested_checks += 1
            previous_r, previous_h = r, h
            states += 1
        words += 1

    assert first_ambiguity is not None
    assert floor_shift_mutation_fires == states
    assert wrong_sign_mutation_fires == states
    assert ambiguous_l_checks == states

    # Boundary controls, generated from closed forms rather than an orbit walk.
    # d=g=1 is realized by m_0=1 and rbar_N stabilizes at 1, but S_N is
    # unbounded, showing why section (D)'s bounded-S hypothesis is necessary.
    for n in range(1, args.hops + 1):
        depths = (1,) * (args.hops + 1)
        d, h, c = closed_state(depths, n)
        p, q = 3**d, 1 << h
        assert c == q - p
        assert least_negative_c_residue(p, c, h) == 1

    # d=2,g=1 has 2-adic seed -1: residues are Q_N-1 and escape.  This attacks
    # the positive-vs-negative-integer boundary of "realization".
    for n in range(1, args.hops + 1):
        depths = (2,) * (args.hops + 1)
        d, h, c = closed_state(depths, n)
        p, q = 3**d, 1 << h
        assert least_negative_c_residue(p, c, h) == q - 1

    print(
        "LOT3 REPAIRED IDENTITY PASS by terminal-first bit lifting:",
        f"{words} words, {states} states, {nested_checks} nested residues",
    )
    print(
        "LOT3 MUTATIONS FIRED:",
        f"floor-shift={floor_shift_mutation_fires},",
        f"wrong-sign={wrong_sign_mutation_fires}",
    )
    print(
        "LOT3 STATEMENT COUNTEREXAMPLE (undefined L_N):",
        "n,D,H,C,P,Q,rbar,a,Lbest,Fbest,Lloose,Floose=",
        first_ambiguity,
        "; both L values satisfy the frozen anchored lower bound,",
        "but their F values differ by H>1 bits",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
