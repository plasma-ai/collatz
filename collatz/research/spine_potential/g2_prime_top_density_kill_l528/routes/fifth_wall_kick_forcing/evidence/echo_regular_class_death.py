#!/usr/bin/env python3
"""Exact finite checks for the regular echo-potential shape-class death.

This is an ATTACK artifact, not a proof of an infinite statement.  It checks
the exact algebra used in ``shape_class_death.md``:

* the self-reference cancellation

      q_j = f_j - b_j + g_j = (R_j + 1) / 2**N_j,

  and q_{j+1} = (q_j + tau_j) / 2**(d_j+1);
* the positive deposit accumulator S_j = B_j / 3**D_j and the bounded
  ghost-passing potential P_j = S_j / (R_j + 1 + S_j);
* the unique common affine echo eigenfunctional (up to scale),
  f - b + g;
* the steering, deposit-free ghost, minus-twin, and high-complexity batteries.

All arithmetic is Python ``int``/``Fraction``.  The optional positional output
path defaults beside this script.  Exit is nonzero on the first accumulated
failure.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path


if hasattr(sys, "set_int_max_str_digits"):
    # The r=5 steering witness has exact ~50k-bit numerators.  It is an
    # intentional certificate, not untrusted decimal input.
    sys.set_int_max_str_digits(0)


FAILURES: list[str] = []
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        FAILURES.append(message)


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    out = 0
    while n % 2 == 0:
        out += 1
        n //= 2
    return out


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def endpoint(x: int, steps: int) -> int:
    for _ in range(steps):
        x = T(x)
    return x


def parity_word(depths: tuple[int, ...] | list[int]) -> list[int]:
    word: list[int] = []
    for depth in depths:
        word.extend([1] * depth)
        word.append(0)
    return word


def least_rep_stream(depths: tuple[int, ...] | list[int]) -> list[int]:
    """Terras bit-lift: canonical raw-seed residue after every T letter."""
    word = parity_word(depths)
    residue = 0
    terminal = 0
    odd_steps = 0
    residues = [0]
    for index, letter in enumerate(word):
        if terminal % 2 != letter:
            residue += 1 << index
            terminal += 3**odd_steps
        if letter:
            terminal = (3 * terminal + 1) // 2
            odd_steps += 1
        else:
            terminal //= 2
        residues.append(residue)
    return residues


def clocks(depths: tuple[int, ...] | list[int]) -> tuple[list[int], list[int]]:
    ns = [0]
    ds = [0]
    for depth in depths:
        ns.append(ns[-1] + depth + 1)
        ds.append(ds[-1] + depth)
    return ns, ds


def fraction_token(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def inspect_word(depths: tuple[int, ...] | list[int], tag: str) -> dict[str, int]:
    """Check every prefix state and every edge of one finite depth word."""
    depths = tuple(depths)
    ns, ds = clocks(depths)
    residues = least_rep_stream(depths)

    # B is the z-coordinate carry: 2^N (y+1) = 3^D (R+1) + B.
    carries = [0]
    deposits: list[Fraction] = []
    for j, depth in enumerate(depths):
        carries.append(3**depth * carries[-1] + (1 << (ns[j] + depth)))
        deposits.append(Fraction(1 << (ns[j] + depth), 3 ** ds[j + 1]))

    zero_edges = 0
    previous_s = Fraction(0)
    for j in range(len(depths) + 1):
        n = ns[j]
        dsum = ds[j]
        residue = residues[n]
        y = endpoint(residue, n)
        carry = carries[j]

        check(
            (1 << n) * (y + 1) == 3**dsum * (residue + 1) + carry,
            f"{tag}: unrolled ledger at prefix {j}",
        )
        f = Fraction(y, 3**dsum)
        b = Fraction(carry, (1 << n) * 3**dsum)
        g = Fraction(1, 3**dsum)
        q = f - b + g
        check(q == Fraction(residue + 1, 1 << n), f"{tag}: q cancellation at {j}")
        check(Fraction(0) < q <= 1, f"{tag}: q range at {j}")

        s = Fraction(carry, 3**dsum)
        check(s == sum(deposits[:j], Fraction(0)), f"{tag}: deposit sum at {j}")
        check(s >= previous_s, f"{tag}: S monotonicity at {j}")
        previous_s = s
        p = s / (Fraction(residue + 1) + s)
        check(Fraction(0) <= p < 1, f"{tag}: normalized deposit range at {j}")

        if j == len(depths):
            continue
        depth = depths[j]
        next_residue = residues[ns[j + 1]]
        lift_numerator = next_residue - residue
        check(lift_numerator % (1 << n) == 0, f"{tag}: integral tau at {j}")
        tau = lift_numerator >> n
        check(0 <= tau < (1 << (depth + 1)), f"{tag}: tau range at {j}")

        next_y = endpoint(next_residue, ns[j + 1])
        next_f = Fraction(next_y, 3 ** ds[j + 1])
        next_b = Fraction(carries[j + 1], (1 << ns[j + 1]) * 3 ** ds[j + 1])
        next_g = Fraction(1, 3 ** ds[j + 1])
        next_q = next_f - next_b + next_g
        check(
            next_q == (q + tau) / (1 << (depth + 1)),
            f"{tag}: kicked q recurrence at {j}",
        )
        if tau == 0:
            zero_edges += 1
            check(next_q < q, f"{tag}: strict q contraction at zero edge {j}")
            next_s = Fraction(carries[j + 1], 3 ** ds[j + 1])
            next_p_same_seed = next_s / (Fraction(residue + 1) + next_s)
            check(next_p_same_seed > p, f"{tag}: strict P drift at zero edge {j}")

    # Mutation tooth: move the first deposit one binary place.  It must break
    # the literal unrolled identity at the first block.
    if depths:
        depth = depths[0]
        n1, d1 = ns[1], ds[1]
        r1 = residues[n1]
        y1 = endpoint(r1, n1)
        bad_b1 = 1 << (depth + 1)
        check(
            (1 << n1) * (y1 + 1) != 3**d1 * (r1 + 1) + bad_b1,
            f"{tag}: shifted-deposit mutation escaped",
        )

    return {"blocks": len(depths), "zero_lift_edges": zero_edges}


def de_bruijn_binary(order: int) -> list[int]:
    """A binary de Bruijn cycle B(2, order), standard recursive algorithm."""
    alphabet = 2
    a = [0] * (alphabet * order)
    sequence: list[int] = []

    def db(t: int, p: int) -> None:
        if t > order:
            if order % p == 0:
                sequence.extend(a[1 : p + 1])
            return
        a[t] = a[t - p]
        db(t + 1, p)
        for j in range(a[t - p] + 1, alphabet):
            a[t] = j
            db(t + 1, t)

    db(1, 1)
    return sequence


def affine_classification() -> dict[str, object]:
    """Exact common-left-eigenvector classification for (f,b,g)."""
    # For L=A f+C b+E g to obey L'=L/2^(d+1) on both d=2 and d=3
    # zero-lift transitions, the g coefficients give these two rows.
    row2 = (5, 4, -1)
    row3 = (19, 8, -11)
    cross = (
        row2[1] * row3[2] - row2[2] * row3[1],
        row2[2] * row3[0] - row2[0] * row3[2],
        row2[0] * row3[1] - row2[1] * row3[0],
    )
    check(cross == (-36, 36, -36), "affine classification cross product")
    primitive = tuple(-x // 36 for x in cross)
    check(primitive == (1, -1, 1), "affine primitive vector")
    for row in (row2, row3):
        check(sum(x * y for x, y in zip(row, primitive)) == 0, "affine null check")
    mutated = (1, -1, 0)
    check(
        any(sum(x * y for x, y in zip(row, mutated)) != 0 for row in (row2, row3)),
        "affine mutation escaped",
    )
    return {"rows": [row2, row3], "cross": cross, "primitive": primitive}


def steering_battery() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for r in range(1, 6):
        j = (1 << (3 * r - 1)) - 1
        terminal = (9 ** (j + 2) - 25) // 4
        check(v2(terminal + 4) == 3 * r, f"steering r={r}: valuation formula")
        z = terminal
        for k in range(r):
            check(v2(z) == 2, f"steering r={r}: zero-run depth at {k}")
            z = (9 * z + 4) // 8
        check(v2(z) != 2, f"steering r={r}: run did not end")

        raw_seed = 12 * 8**j - 5
        n = 3 * j + 4  # J depth-2 blocks, then one depth-3 block.
        q_start = Fraction(raw_seed + 1, 1 << n)
        q_end = q_start / 8**r
        check(q_end < q_start, f"steering r={r}: q did not contract")
        rows.append(
            {
                "r": r,
                "J": j,
                "terminal_v2_z_plus_4": v2(terminal + 4),
                "q_start_num_bits": q_start.numerator.bit_length(),
                "q_start_den_bits": q_start.denominator.bit_length(),
                "q_end_num_bits": q_end.numerator.bit_length(),
                "q_end_den_bits": q_end.denominator.bit_length(),
                "q_end_over_q_start": fraction_token(q_end / q_start),
            }
        )
    return rows


def ghost_battery(depths: list[int]) -> dict[str, object]:
    # With the affine +1 deposit removed, B and therefore S and P are exactly
    # zero from the first transition onward: strong vanishing, not failure.
    b = 0
    dsum = 0
    values = []
    for depth in depths:
        b = 3**depth * b  # no + 2^(N+d) term
        dsum += depth
        s = Fraction(b, 3**dsum)
        values.append(s)
        check(s == 0, "ghost: deposit potential did not vanish")
    return {"blocks": len(depths), "all_values_zero": all(x == 0 for x in values)}


def twin_battery(blocks: int = 64) -> dict[str, object]:
    z = 4
    r = Fraction(8, 9)
    last_p = Fraction(0)
    for j in range(1, blocks + 1):
        check(v2(z) == 2, f"twin: left alphabet at {j}")
        z = (9 * z - 4) // 8
        check(z == 4, f"twin: z=4 not fixed at {j}")
        s_minus = -4 * (1 - r**j)
        p_minus = s_minus / (4 + s_minus)
        check(p_minus == 1 - Fraction(9, 8) ** j, f"twin: signed P formula at {j}")
        check(p_minus < last_p, f"twin: signed P not decreasing at {j}")
        last_p = p_minus
    check(last_p < -1000, "twin: changed-sign potential did not expose unbounded NO-arm")
    return {
        "blocks": blocks,
        "fixed_point": z,
        "last_signed_p": fraction_token(last_p),
        "verdict": "NO-arm: plus positivity/boundedness does not transport",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("echo_regular_class_death.json"),
    )
    args = parser.parse_args()

    word_rows: list[dict[str, object]] = []
    for length in range(1, 9):
        for bits in product((0, 1), repeat=length):
            depths = tuple(2 + bit for bit in bits)
            stats = inspect_word(depths, f"exhaustive-{length}-{''.join(map(str, bits))}")
            word_rows.append({"family": "exhaustive", "length": length, **stats})

    cycle = de_bruijn_binary(8)
    high_bits = cycle + cycle[:7]
    factors = {tuple(high_bits[i : i + 8]) for i in range(len(cycle))}
    check(len(cycle) == 256, "de Bruijn cycle length")
    check(len(factors) == 256, "de Bruijn factor coverage")
    high_depths = [2 + bit for bit in high_bits]
    high_stats = inspect_word(high_depths, "debruijn-order-8")

    classification = affine_classification()
    steering = steering_battery()
    ghost = ghost_battery(high_depths)
    twin = twin_battery()

    # The raw deposit weights have a uniform geometric ratio <= 8/9.
    for next_depth in (2, 3):
        ratio = Fraction(2 ** (next_depth + 1), 3**next_depth)
        check(ratio <= Fraction(8, 9), f"deposit ratio d={next_depth}")

    report = {
        "arithmetic": "exact Python int/Fraction",
        "checks": CHECKS,
        "failures": FAILURES,
        "affine_classification": classification,
        "exhaustive_words": {
            "max_length": 8,
            "word_count": sum(1 << length for length in range(1, 9)),
            "block_prefix_checks": sum(row["blocks"] for row in word_rows),
            "zero_lift_edges": sum(row["zero_lift_edges"] for row in word_rows),
        },
        "high_complexity": {
            "construction": "binary de Bruijn cycle of order 8, linearized",
            "blocks": len(high_depths),
            "distinct_length_8_factors": len(factors),
            **high_stats,
        },
        "steering": steering,
        "ghost": ghost,
        "twin": twin,
    }
    canonical = json.dumps(report, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(canonical, encoding="utf-8")
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    print(f"checks={CHECKS} failures={len(FAILURES)} sha256={digest}")
    print(f"output={args.output}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
