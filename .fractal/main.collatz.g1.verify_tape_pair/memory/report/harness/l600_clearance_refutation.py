#!/usr/bin/env python3
"""Exact constructive refutation of L600 THEOREM 2(3)'s clearance stability.

Fix H=2 and w=(1,0), whose THEOREM-1 residue is q0=1 mod 4.  For each
requested depth r, prescribe the longer parity prefix

    1, 0, 0, 1^r, 0.

The closed cylinder formula constructs its y residue, and bitwise Hensel
lifting constructs q mod 2^K with f(q)=y mod 2^K.  Therefore q=1+4t belongs
to the original H=2 family.  Adding any multiple of 2^K to q preserves the
prefix and makes t arbitrarily large.

The original anchor at time 0 has depth 1 and exit e=1.  The prescribed
anchor at absolute time 3 has depth r, so L577(B)'s exact formula gives

    Q_0 >= 3*r - 2*(3-1) = 3*r - 4.

These lower bounds are unbounded on representatives with arbitrarily large t,
contradicting the claimed eventual constancy.  The named failing input is a
flip of q's top residue bit; the prefix checker must reject it.
"""

from __future__ import annotations

import argparse


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_word(x: int, length: int) -> tuple[int, ...]:
    out: list[int] = []
    for _ in range(length):
        out.append(x & 1)
        x = shortcut_t(x)
    return tuple(out)


def v2(x: int) -> int:
    assert x > 0
    return (x & -x).bit_length() - 1


def cylinder_residue(word: tuple[int, ...]) -> int:
    carry = 0
    odd_count = 0
    for k, bit in enumerate(word):
        carry = (3 if bit else 1) * carry + (bit << k)
        odd_count += bit
    modulus = 1 << len(word)
    return (-carry * pow(pow(3, odd_count, modulus), -1, modulus)) % modulus


def f_mod(q: int, bits: int) -> int:
    lifted_modulus = 1 << (bits + 3)
    numerator_residue = (pow(9, q, lifted_modulus) - 1) % lifted_modulus
    assert numerator_residue % 8 == 0
    return numerator_residue // 8


def hensel_q(target: int, bits: int) -> int:
    q = 0
    for bit_index in range(bits):
        width = bit_index + 1
        modulus = 1 << width
        matches = [
            candidate
            for candidate in (q, q + (1 << bit_index))
            if f_mod(candidate, width) == target % modulus
        ]
        assert len(matches) == 1
        q = matches[0]
    return q


def check_depth(depth: int) -> tuple[int, int]:
    word = (1, 0, 0) + (1,) * depth + (0,)
    bits = len(word)
    y_residue = cylinder_residue(word)
    q = hensel_q(y_residue, bits)

    assert q % 4 == 1  # the fixed H=2 class q0=1 mod 4
    assert f_mod(q, bits) == y_residue
    assert parity_word(y_residue, bits) == word

    x = y_residue
    for _ in range(3):
        x = shortcut_t(x)
    assert v2(x + 1) == depth

    # Every q+s*2^bits remains in the same family and realizes this prefix.
    q_next = q + (1 << bits)
    assert q_next % 4 == 1
    assert f_mod(q_next, bits) == y_residue

    # Named failing input: the other top-bit lift cannot realize the prefix.
    wrong_q = q ^ (1 << (bits - 1))
    assert f_mod(wrong_q, bits) != y_residue

    lower_bound = 3 * depth - 4
    t_residue = (q - 1) // 4
    t_step = 1 << (bits - 2)
    print(
        f"depth={depth:3d} K={bits:3d} q(mod 2^K)={q} "
        f"t={t_residue}+s*{t_step} (s>=0), Q0>={lower_bound}"
    )
    return lower_bound, t_step


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-depth", type=int, required=True)
    args = parser.parse_args()
    assert 4 <= args.max_depth <= 256

    depths: list[int] = []
    depth = 4
    while depth <= args.max_depth:
        depths.append(depth)
        depth *= 2
    if depths[-1] != args.max_depth:
        depths.append(args.max_depth)

    bounds = [check_depth(depth)[0] for depth in depths]
    assert all(a < b for a, b in zip(bounds, bounds[1:]))
    print("NEGATIVE CONTROL: flipped q residue bit rejected at every depth")
    print(
        "L600 CLEARANCE REFUTATION PASS: "
        f"largest certified lower bound Q0>={bounds[-1]}, "
        "and q+s*2^K makes t arbitrarily large"
    )


if __name__ == "__main__":
    main()
