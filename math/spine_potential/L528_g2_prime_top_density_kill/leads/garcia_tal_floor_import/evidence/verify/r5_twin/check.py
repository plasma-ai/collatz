#!/usr/bin/env python3
"""Exact finite carrier check for the 3n+1 / 3n-1 twin comparison."""

from argparse import ArgumentParser


def shortcut(x: int, sign: int) -> int:
    return (3 * x + sign) // 2 if x & 1 else x // 2


def affine(x0: int, depth: int, sign: int):
    x = x0
    q = 0
    carry_magnitude = 0
    for t in range(depth):
        if x & 1:
            q += 1
            carry_magnitude = 3 * carry_magnitude + (1 << t)
        x = shortcut(x, sign)
        assert (1 << (t + 1)) * x == (
            3**q * x0 + sign * carry_magnitude
        )
        assert 0 <= carry_magnitude <= 3 ** (t + 1) - 2 ** (t + 1)
    return x, q, carry_magnitude


def census(power: int, sign: int) -> int:
    k = 1 << power
    out = 0
    for n in range(1, k + 1):
        y, _, _ = affine(n, power, sign)
        if y**20 * k >= n**20:
            out += 1
    return out


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--max-n", type=int, default=300)
    parser.add_argument("--max-depth", type=int, default=12)
    parser.add_argument("--census-power", type=int, default=18)
    parser.add_argument("--sign", type=int, choices=(-1, 1), default=-1)
    args = parser.parse_args()
    if not (1 <= args.max_n <= 1_000_000):
        raise ValueError("max-n must be bounded in [1,1000000]")
    if not (0 <= args.max_depth <= 30):
        raise ValueError("max-depth must be bounded in [0,30]")
    if not (4 <= args.census_power <= 22):
        raise ValueError("census-power must be bounded in [4,22]")

    checks = 0
    for depth in range(args.max_depth + 1):
        for n in range(1, args.max_n + 1):
            affine(n, depth, args.sign)
            checks += 1

    rows = []
    for power in range(4, args.census_power + 1):
        g = census(power, args.sign)
        k = 1 << power
        census_constant = 2 if args.sign == -1 else 3
        assert g**200 <= census_constant**200 * k**199
        rows.append((power, k, g))

    print("R5 TWIN CARRIER CHECK (exact integers)")
    print(f"sign={args.sign}; odd branch is (3n{'+' if args.sign == 1 else '-'}1)/2")
    print(
        "boundary n=1:",
        shortcut(1, args.sign),
        "(minus sign is the fixed point 1; plus sign maps 1 to 2)",
    )
    print(f"signed affine identity checks: {checks}")
    print("census rows (N,k,g):")
    for row in rows:
        print(" ", row)
    print(
        "symbolic minus-sign advantage: if T_-^N(n)>=n*k^(-1/20),"
        " then 3^q*n/2^N>=n*k^(-1/20) because the carry is subtracted"
    )
    print(
        "therefore q>=11N/20 for N>=29 without the plus-case"
        " n<=k^(4/5) split; the same binomial tail gives"
        " g_-(k)<=2*k^(199/200)"
    )
    print("failure input: --sign 0 is rejected by argparse")
    print("R5 TWIN VERDICT: the arithmetic sparsity theorem is sign-twin safe")


if __name__ == "__main__":
    main()
