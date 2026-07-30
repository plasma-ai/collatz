#!/usr/bin/env python3
"""Exact boundary and identity reproduction for L601.

The verifier computes the closed cylinder residue directly from C_N and O_N,
then compares it with actual integer seeds.  This is independent of the
author's bit-toggling affine lift.  The run includes all-even and
eventually-zero abstract words, even-start integer words, nu=0, and the
standing boundary seeds 2**N-1, 2**N-3, 2**N-5.

It also constructs, using only integer comparisons, the critical positional
word O_N=min{o:3**o>=2**N}.  Along it 1<=P_N<3 while
P_N(1+S_N) grows at least linearly, demonstrating why P_N->infinity is not
the exact divergence condition.

Named failing input: a carry recurrence with the injected term shifted from
2**k to 2**(k+1) is rejected by the cylinder identity.
"""

from __future__ import annotations

import argparse
from fractions import Fraction


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_orbit(seed: int, length: int) -> tuple[list[int], list[int]]:
    word: list[int] = []
    values = [seed]
    x = seed
    for _ in range(length):
        word.append(x & 1)
        x = shortcut_t(x)
        values.append(x)
    return word, values


def prefix_data(word: list[int]) -> list[tuple[int, int, Fraction, Fraction, int]]:
    """Rows (O_N,C_N,S_N,P_N,R_N), N=1..len(word)."""
    odd_count = 0
    carry = 0
    s_value = Fraction(0)
    rows: list[tuple[int, int, Fraction, Fraction, int]] = []
    for k, bit in enumerate(word):
        if bit:
            s_value += Fraction(1 << k, pow(3, odd_count + 1))
        carry = (3 if bit else 1) * carry + (bit << k)
        odd_count += bit
        n_prefix = k + 1
        modulus = 1 << n_prefix
        residue = (
            -carry * pow(pow(3, odd_count, modulus), -1, modulus)
        ) % modulus
        p_value = Fraction(pow(3, odd_count), modulus)
        rows.append((odd_count, carry, s_value, p_value, residue))
    return rows


def check_integer_seed(seed: int, horizon: int) -> None:
    assert seed >= 1
    word, values = parity_orbit(seed, horizon)
    rows = prefix_data(word)
    for n_prefix, (odd_count, carry, s_value, p_value, residue) in enumerate(
        rows, start=1
    ):
        assert carry == pow(3, odd_count) * s_value
        assert (1 << n_prefix) * values[n_prefix] == (
            pow(3, odd_count) * seed + carry
        )
        assert residue == seed % (1 << n_prefix)
        delta = p_value * (1 + s_value)
        assert delta <= values[n_prefix] <= seed * delta


def boundary_suite(max_exponent: int) -> int:
    checked = 0
    for exponent in (16, 32, 64):
        if exponent > max_exponent:
            continue
        for delta in (1, 3, 5):
            seed = (1 << exponent) - delta
            check_integer_seed(seed, exponent + 16)
            checked += 1
            print(
                f"BOUNDARY N={exponent} seed=2^N-{delta}: "
                f"{exponent + 16} exact prefixes checked"
            )

    # w_0=0 and finite expansion: an even positive seed is reconstructed.
    check_integer_seed(6, 32)
    word_6, _ = parity_orbit(6, 32)
    assert word_6[0] == 0
    assert prefix_data(word_6)[-1][-1] == 6
    print("BOUNDARY w0=0: seed 6 reconstructed from 32 prefixes")

    # nu=0 and the all-even tail.
    all_even = [0] * 64
    rows = prefix_data(all_even)
    assert all(row[-1] == 0 for row in rows)
    for n_prefix, row in enumerate(rows, start=1):
        assert row[2] == 0
        assert row[3] == Fraction(1, 1 << n_prefix)
    print("BOUNDARY nu=0: all-even word, DIV*=2^-N, hypothesis rejected")

    # An eventually-zero word with a nonzero prefix has fixed O,C,S and
    # exponentially decaying DIV*.  Its limiting nu=-C/3^O is not zero.
    eventually_zero = [1, 0, 1] + [0] * 61
    rows = prefix_data(eventually_zero)
    odd_count, carry, s_value, p_value, _ = rows[-1]
    assert odd_count == 2 and carry > 0 and s_value > 0
    assert p_value * (1 + s_value) < Fraction(1, 1 << 50)
    print(
        "BOUNDARY eventually-zero: nonzero rational 2-adic seed and "
        "DIV* decays exponentially"
    )

    # Named negative control: the wrong shifted carry fails immediately.
    word, values = parity_orbit(3, 8)
    wrong_carry = 0
    odd_count = 0
    rejected = False
    for k, bit in enumerate(word):
        wrong_carry = (3 if bit else 1) * wrong_carry + (bit << (k + 1))
        odd_count += bit
        if (1 << (k + 1)) * values[k + 1] != pow(3, odd_count) * 3 + wrong_carry:
            rejected = True
            break
    assert rejected
    print("NEGATIVE CONTROL: shifted cylinder carry rejected")
    return checked


def critical_word(length: int) -> list[int]:
    word: list[int] = []
    previous_odd_count = 0
    odd_count = 0
    power3 = 1
    for n_prefix in range(1, length + 1):
        target = 1 << n_prefix
        while power3 < target:
            power3 *= 3
            odd_count += 1
        increment = odd_count - previous_odd_count
        assert increment in (0, 1)
        word.append(increment)
        previous_odd_count = odd_count
    return word


def check_linear_corner(length: int) -> None:
    word = critical_word(length)
    rows = prefix_data(word)
    for n_prefix, (odd_count, _, s_value, p_value, _) in enumerate(rows, start=1):
        assert 1 <= p_value < 3
        # Every odd term is 1/(2 P_{k+1}) > 1/6, and O_N>N/2.
        assert 2 * odd_count >= n_prefix
        assert p_value * (1 + s_value) >= 1 + Fraction(odd_count, 6)
    final = rows[-1]
    print(
        f"LINEAR CORNER N={length}: 1<=P_N<3 throughout; "
        f"O_N={final[0]}; DIV* >= {1 + Fraction(final[0], 6)}"
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--boundary-max-n", type=int, required=True)
    parser.add_argument("--linear-length", type=int, required=True)
    args = parser.parse_args()
    assert 16 <= args.boundary_max_n <= 128
    assert 32 <= args.linear_length <= 2048

    boundary_count = boundary_suite(args.boundary_max_n)
    check_linear_corner(args.linear_length)
    print(
        "L601 INDEPENDENT REPRODUCTION PASS: "
        f"boundary_seeds={boundary_count}, linear_length={args.linear_length}"
    )


if __name__ == "__main__":
    main()
